"""Small RDF export used for vocabulary/profile fidelity checks."""
from __future__ import annotations

from pathlib import Path
from decimal import Decimal
from typing import Any
import json
import re

from rdflib import Graph, Literal, Namespace, RDF, URIRef, XSD
from rdflib.namespace import DCTERMS, RDFS

from .model import Bundle

BEV = Namespace("urn:bev:")
QUDT_Q = "https://qudt.org/vocab/quantitykind/"
QUDT_U = "https://qudt.org/vocab/unit/"
PROV = Namespace("http://www.w3.org/ns/prov#")


def _iri(base: str, value: str | None) -> URIRef | None:
    if not value:
        return None
    if value.startswith(("http://", "https://", "urn:")):
        return URIRef(value)
    name = value.replace("#", "/").split("/")[-1].split(":")[-1]
    return URIRef(base + name)


def _literal(value: Any) -> Literal | None:
    if value is None:
        return None
    if isinstance(value, bool):
        return Literal(value)
    if isinstance(value, (int, float)):
        return Literal(Decimal(str(value)))
    return Literal(str(value))


def export_bundle(bundle: Bundle, out_path: str | Path, result: dict | None = None) -> Path:
    graph = Graph()
    graph.bind("bev", BEV)
    graph.bind("dcterms", DCTERMS)
    graph.bind("prov", PROV)
    graph.bind("qudtq", Namespace(QUDT_Q))
    graph.bind("qudtu", Namespace(QUDT_U))

    ontology = URIRef("urn:bev:ontology")
    graph.add((ontology, RDF.type, URIRef("http://www.w3.org/2002/07/owl#Ontology")))
    graph.add((ontology, RDFS.label, Literal("BEV-BESS MVP profile export")))
    graph.add((ontology, DCTERMS.hasVersion, Literal(bundle.manifest.get("profileVersion", "unknown"))))

    for asset in bundle.assets.values():
        node = URIRef(f"urn:bev:asset:{asset.asset_id}")
        graph.add((node, RDF.type, BEV.Asset))
        graph.add((node, DCTERMS.identifier, Literal(asset.asset_id)))
        if asset.level:
            graph.add((node, BEV.entityLevel, Literal(asset.level)))
        if asset.part_of:
            graph.add((node, BEV.partOf, URIRef(f"urn:bev:asset:{asset.part_of}")))
        for evidence_id in asset.source_evidence:
            graph.add((node, BEV.sourceEvidence, URIRef(f"urn:bev:evidence:{evidence_id}")))

    for context in bundle.contexts.values():
        node = URIRef(f"urn:bev:context:{context.context_id}")
        graph.add((node, RDF.type, BEV.ComparisonContext))
        for key, value in (
            ("subject", context.subject),
            ("method", context.method),
            ("socWindow", context.soc_window),
            ("voltageWindow", context.voltage_window),
            ("policyId", context.policy_id),
        ):
            if value is not None:
                graph.add((node, BEV[key], Literal(value)))
        for key, value in (
            ("temperatureC", context.temperature_c),
            ("cRate", context.c_rate),
            ("relativeHumidity", context.relative_humidity),
        ):
            if value is not None:
                graph.add((node, BEV[key], _literal(value)))

    for evidence in bundle.evidence.values():
        node = URIRef(f"urn:bev:evidence:{evidence.evidence_id}")
        graph.add((node, RDF.type, BEV.EvidenceItem))
        graph.add((node, BEV.evidenceType, Literal(evidence.type)))
        for key, value in (
            ("publisher", evidence.publisher),
            ("document", evidence.document),
            ("revision", evidence.revision),
            ("sourceLocator", evidence.source_locator),
            ("hash", evidence.hash),
            ("testId", evidence.test_id),
            ("subject", evidence.subject),
            ("method", evidence.method),
            ("source", evidence.source),
            ("appliesToSubject", evidence.applies_to_subject),
            ("equipment", evidence.equipment),
            ("calibration", evidence.calibration),
            ("sample", evidence.sample),
            ("formula", evidence.formula),
        ):
            if value is not None:
                graph.add((node, BEV[key], Literal(value)))
        for item in evidence.inputs:
            graph.add((node, BEV.input, Literal(item)))
        for item in evidence.units:
            graph.add((node, BEV.unit, Literal(item)))

    for policy in bundle.policies.values():
        node = URIRef(f"urn:bev:policy:{policy.policy_id}")
        graph.add((node, RDF.type, BEV.ComparisonPolicy))
        for axis in policy.required_axes:
            graph.add((node, BEV.requiredAxis, Literal(axis)))
        graph.add((node, BEV.toleranceJson, Literal(json.dumps(policy.tolerances, sort_keys=True))))
        graph.add((node, BEV.valueToleranceRelative, Literal(policy.value_tolerance_relative)))

    for group in bundle.comparison_groups:
        node = URIRef(f"urn:bev:group:{group.group_id}")
        graph.add((node, RDF.type, BEV.ComparisonGroup))
        graph.add((node, BEV.subject, URIRef(f"urn:bev:asset:{group.subject}")))
        graph.add((node, BEV.quantityKind, URIRef(QUDT_Q + group.quantity_kind.split(":")[-1])))
        graph.add((node, BEV.quantityDefinition, Literal(group.quantity_definition)))
        graph.add((node, BEV.policyId, Literal(group.policy_id)))
        for claim_id in group.claim_ids:
            graph.add((node, BEV.claim, URIRef(f"urn:bev:claim:{claim_id}")))

    for claim in bundle.claims.values():
        node = URIRef(f"urn:bev:claim:{claim.claim_id}")
        graph.add((node, RDF.type, BEV.TechnicalClaim))
        graph.add((node, DCTERMS.identifier, Literal(claim.claim_id)))
        if claim.subject:
            graph.add((node, BEV.subject, URIRef(f"urn:bev:asset:{claim.subject}")))
        quantity = _iri(QUDT_Q, claim.quantity_kind)
        if quantity:
            graph.add((node, BEV.quantityKind, quantity))
        if claim.quantity_definition:
            graph.add((node, BEV.quantityDefinition, Literal(claim.quantity_definition)))
        raw_literal = _literal(claim.raw_value)
        if raw_literal is not None:
            graph.add((node, BEV.rawValue, raw_literal))
        if claim.raw_unit_text:
            graph.add((node, BEV.rawUnitText, Literal(claim.raw_unit_text)))
        unit = _iri(QUDT_U, claim.unit_iri)
        if unit:
            graph.add((node, BEV.unitIri, unit))
        for key, value in (
            ("assertionType", claim.assertion_type),
            ("claimUse", claim.claim_use),
        ):
            if value:
                graph.add((node, BEV[key], Literal(value)))
        if claim.context_id:
            graph.add((node, BEV.context, URIRef(f"urn:bev:context:{claim.context_id}")))
        for evidence_id in claim.source_evidence:
            graph.add((node, BEV.sourceEvidence, URIRef(f"urn:bev:evidence:{evidence_id}")))

    if result is not None:
        for assessment in result["assessments"]:
            safe_id = re.sub(r"[^A-Za-z0-9_.-]", "_", assessment["assessmentId"])
            node = URIRef("urn:bev:assessment:" + safe_id)
            graph.add((node, RDF.type, BEV.Assessment))
            graph.add((node, BEV.assessmentId, Literal(assessment["assessmentId"])))
            graph.add((node, BEV.ruleId, Literal(assessment["ruleId"])))
            graph.add((node, BEV.status, Literal(assessment["status"])))
            graph.add((node, BEV.coverage, Literal(assessment["coverage"])))
            graph.add((node, BEV.assessmentHash, Literal(assessment.get("assessmentHash", ""))))
            for key in ("outcome", "comparability", "policyId"):
                if assessment.get(key) is not None:
                    graph.add((node, BEV[key], Literal(assessment[key])))
            for missing in assessment.get("missing", []):
                graph.add((node, BEV.missing, Literal(missing)))
            for evidence_id in assessment.get("evidence", []):
                graph.add((node, BEV.sourceEvidence, URIRef(f"urn:bev:evidence:{evidence_id}")))
            if assessment.get("checks"):
                graph.add((node, BEV.checksJson, Literal(json.dumps(assessment["checks"], ensure_ascii=False))))
            focus = assessment.get("focus", {})
            if focus.get("claimId"):
                graph.add((node, BEV.focusClaim, URIRef(f"urn:bev:claim:{focus['claimId']}")))
            if focus.get("leftClaim"):
                graph.add((node, BEV.leftClaim, URIRef(f"urn:bev:claim:{focus['leftClaim']}")))
            if focus.get("rightClaim"):
                graph.add((node, BEV.rightClaim, URIRef(f"urn:bev:claim:{focus['rightClaim']}")))

    path = Path(out_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    graph.serialize(destination=str(path), format="turtle")
    return path
