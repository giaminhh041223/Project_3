// Headless check with Protégé 5.6.5's own OWL API + XML catalog parser: loads protege/bto_protege_wrapper.ttl
// offline (catalog is the only IRI mapper, so an unmapped import shows as MISSING instead of a web fetch).
// --hermit also asks HermiT 1.4.3 (Protégé's plugin) whether the closure is consistent; --explain adds up to 5
// justifications via owlexplanation 2.0.1 (inside Protégé's explanation-workbench plugin).
// Usage: java -Xmx8G -cp <dir with Protégé jars>/* ProtegeCheck.java <wrapper.ttl> [--hermit] [--explain]
import java.io.File;
import org.protege.xmlcatalog.CatalogUtilities;
import org.protege.xmlcatalog.owlapi.XMLCatalogIRIMapper;
import org.semanticweb.owlapi.apibinding.OWLManager;
import org.semanticweb.owlapi.io.FileDocumentSource;
import org.semanticweb.owlapi.io.RDFParserMetaData;
import org.semanticweb.owlapi.io.RDFTriple;
import org.semanticweb.owlapi.model.*;
import org.semanticweb.owlapi.reasoner.OWLReasoner;

public class ProtegeCheck {
    public static void main(String[] args) throws Exception {
        File wrapper = new File(args[0]).getAbsoluteFile();
        OWLOntologyManager m = OWLManager.createOWLOntologyManager();
        m.getIRIMappers().clear();
        m.getIRIMappers().add(new XMLCatalogIRIMapper(
                CatalogUtilities.parseDocument(new File(wrapper.getParentFile(), "catalog-v001.xml").toURI().toURL())));
        m.addMissingImportListener(e -> System.out.println("MISSING " + e.getImportedOntologyURI()
                + " <- " + e.getCreationException().getClass().getSimpleName()));
        OWLOntology o = m.loadOntologyFromOntologyDocument(new FileDocumentSource(wrapper),
                new OWLOntologyLoaderConfiguration().setMissingImportHandlingStrategy(MissingImportHandlingStrategy.SILENT));
        int axioms = 0;
        for (OWLOntology x : o.getImportsClosure()) {
            axioms += x.getAxiomCount();
            System.out.println(m.getOntologyDocumentIRI(x) + "  " + x.getOntologyID());
            // triples OWL API could not map to OWL 2 DL axioms: they carry no meaning for HermiT
            java.util.Set<RDFTriple> unparsed = ((RDFParserMetaData) m.getOntologyFormat(x).getOntologyLoaderMetaData()).getUnparsedTriples();
            unparsed.stream().limit(30).forEach(t -> System.out.println("    UNPARSED " + t));
        }
        System.out.println("closure: " + o.getImportsClosure().size() + " ontologies, " + axioms + " axioms");
        java.util.List<String> flags = java.util.Arrays.asList(args);
        if (flags.contains("--hermit") || flags.contains("--explain")) {
            long t = System.currentTimeMillis();
            OWLReasoner r = new org.semanticweb.HermiT.ReasonerFactory().createReasoner(o);
            boolean consistent = r.isConsistent();
            System.out.println("HermiT isConsistent = " + consistent + " (" + (System.currentTimeMillis() - t) / 1000 + " s)");
            // what Protégé's Explain button shows: minimal axiom sets (justifications) entailing owl:Thing ⊑ owl:Nothing
            if (!consistent && flags.contains("--explain")) {
                OWLDataFactory df = m.getOWLDataFactory();
                new org.semanticweb.owl.explanation.impl.blackbox.checker.InconsistentOntologyExplanationGeneratorFactory(
                        new org.semanticweb.HermiT.ReasonerFactory(), 600_000)
                        .createExplanationGenerator(o.getAxioms(org.semanticweb.owlapi.model.parameters.Imports.INCLUDED))
                        .getExplanations(df.getOWLSubClassOfAxiom(df.getOWLThing(), df.getOWLNothing()), 5)
                        .forEach(e -> { System.out.println("JUSTIFICATION (" + e.getSize() + " axioms)");
                                        e.getAxioms().forEach(a -> System.out.println("    " + a)); });
            }
        }
    }
}
