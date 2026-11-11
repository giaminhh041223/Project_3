"""Build the MVP input bundles.

This script writes ONLY input/ and meta.json. Expected assessments are authored
separately in labels/ so the validator cannot read them.
"""
from __future__ import annotations

from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
CASES = ROOT / "cases"


def write_json(path: Path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def write_bundle(split, bundle_id, meta, assets, claims, evidence, contexts, policies, groups):
    root = CASES / split / bundle_id
    inp = root / "input"
    manifest = {
        "bundleId": bundle_id,
        "profileVersion": "bev-1.0.0",
        "ontologyPins": {
            "bto": "c4bcc82580861e18d08a6e3bebe893caf4c8c314",
            "bdo": "not_pinned_mvp",
            "battinfo": "not_pinned_mvp",
            "qudt": "iris_verified_2026-10-28",
        },
        "notes": "MVP structured claim bundle; labels are outside input/.",
    }
    write_json(inp / "manifest.json", manifest)
    write_json(inp / "assets.json", assets)
    write_json(inp / "claims.json", claims)
    write_json(inp / "evidence.json", evidence)
    write_json(inp / "contexts.json", contexts)
    write_json(inp / "policies.json", policies)
    write_json(inp / "comparison_groups.json", groups)
    write_json(root / "meta.json", meta)


def c(
    claim_id,
    subject,
    quantity_kind,
    quantity_definition,
    raw_value,
    raw_unit,
    unit_iri,
    assertion_type,
    claim_use,
    context_id,
    evidence,
):
    return {
        "claimId": claim_id,
        "subject": subject,
        "quantityKind": quantity_kind,
        "quantityDefinition": quantity_definition,
        "rawValue": raw_value,
        "rawUnitText": raw_unit,
        "unitIri": unit_iri,
        "assertionType": assertion_type,
        "claimUse": claim_use,
        "contextId": context_id,
        "sourceEvidence": evidence,
    }


def base_byd():
    assets = [
        {
            "assetId": "asset:byd-hvs-5.1",
            "level": "stack",
            "partOf": None,
            "sourceEvidence": ["ev-byd-datasheet"],
        },
        {
            "assetId": "asset:byd-hvs-module",
            "level": "module",
            "partOf": "asset:byd-hvs-5.1",
            "sourceEvidence": ["ev-byd-datasheet"],
        },
    ]
    evidence = [
        {
            "evidenceId": "ev-byd-datasheet",
            "type": "SourceDocument",
            "publisher": "BYD",
            "document": "Battery-Box Premium HVS BCU2.0 Datasheet",
            "revision": "V1.0",
            "sourceLocator": "p.2, table: technical parameters",
            "hash": "sha256:c3de612d4595cab0c43170e315f88dc43589670e08ce84b9337999ba4d16735d",
            "appliesToSubject": "asset:byd-hvs-5.1",
            "licenceNote": "public access; no PDF redistribution assumed",
        },
        {
            "evidenceId": "ev-byd-module-datasheet",
            "type": "SourceDocument",
            "publisher": "BYD",
            "document": "Battery-Box Premium HVS BCU2.0 Datasheet",
            "revision": "V1.0",
            "sourceLocator": "p.2, module HVS parameters",
            "hash": "sha256:c3de612d4595cab0c43170e315f88dc43589670e08ce84b9337999ba4d16735d",
            "appliesToSubject": "asset:byd-hvs-module",
            "licenceNote": "public access; no PDF redistribution assumed",
        }
    ]
    contexts = [
        {
            "contextId": "ctx-byd-energy",
            "subject": "asset:byd-hvs-5.1",
            "method": "datasheet",
            "temperatureC": 25,
            "cRate": 0.2,
            "socWindow": "100%DOD",
            "policyId": "policy-byd-energy",
        },
        {
            "contextId": "ctx-byd-general",
            "subject": "asset:byd-hvs-5.1",
            "method": "datasheet",
            "policyId": "policy-general",
        },
        {
            "contextId": "ctx-byd-module",
            "subject": "asset:byd-hvs-module",
            "method": "datasheet",
            "policyId": "policy-general",
        },
    ]
    policies = [
        {
            "policyId": "policy-byd-energy",
            "requiredAxes": ["temperatureC", "cRate", "socWindow"],
            "tolerances": {"temperatureC": 2.0, "cRate": 0.05},
            "valueToleranceRelative": 0.02,
        },
        {
            "policyId": "policy-general",
            "requiredAxes": [],
            "tolerances": {},
            "valueToleranceRelative": 0.02,
        },
    ]
    return assets, evidence, contexts, policies


def base_oxford():
    assets = [
        {
            "assetId": "asset:oxford-cell-group",
            "level": "cell",
            "partOf": None,
            "sourceEvidence": ["ev-oxford-readme"],
        }
    ]
    evidence = [
        {
            "evidenceId": "ev-oxford-readme",
            "type": "SourceDocument",
            "publisher": "University of Oxford",
            "document": "Oxford Battery Degradation Dataset 1 Readme.txt",
            "revision": "June 2017",
            "sourceLocator": "Test subjects: 8 x Kokam CO LTD, SLPB533459H4, 740mAh",
            "hash": "sha256:f04c8bdae97e98632b9daeaa7c71631990dbf5ecbf38711347fc470baefc0def",
            "appliesToSubject": "asset:oxford-cell-group",
            "licenceNote": "ODbL 1.0 / DbCL 1.0; cite DOI and Birkl 2017",
        },
        {
            "evidenceId": "ev-oxford-mat",
            "type": "MeasurementRecord",
            "testId": "oxford-v1:ExampleDC_C1:ch:839",
            "subject": "asset:oxford-cell-group",
            "method": "ExampleDC 2C constant-current charge",
            "source": "MAT",
            "sourceLocator": "ExampleDC_C1.ch[839]",
            "hash": "sha256:144cdf5aec7467bcce5445e132495e8477f4e08d9963c221d8ba5d7970a7a97d",
            "appliesToSubject": "asset:oxford-cell-group",
            "licenceNote": "ODbL 1.0 / DbCL 1.0",
        },
    ]
    contexts = [
        {
            "contextId": "ctx-oxford-example",
            "subject": "asset:oxford-cell-group",
            "method": "ExampleDC 2C constant-current charge",
            "temperatureC": 40,
            "cRate": 2.0,
            "socWindow": "charge branch",
            "policyId": "policy-general",
        },
        {
            "contextId": "ctx-oxford-study",
            "subject": "asset:oxford-cell-group",
            "method": "study",
            "temperatureC": 40,
            "policyId": "policy-general",
        },
    ]
    policies = [
        {
            "policyId": "policy-general",
            "requiredAxes": [],
            "tolerances": {},
            "valueToleranceRelative": 0.02,
        }
    ]
    return assets, evidence, contexts, policies


def main() -> None:
    # B-001 — BYD published stack, valid
    assets, evidence, contexts, policies = base_byd()
    claims = [
        c("byd-stack-usable-energy", "asset:byd-hvs-5.1", "quantitykind:Energy", "usable", 5.12, "kWh", "unit:KiloW-HR", "published", "descriptive", "ctx-byd-energy", ["ev-byd-datasheet"]),
        c("byd-stack-nominal-voltage", "asset:byd-hvs-5.1", "quantitykind:Voltage", "nominal", 204.8, "V", "unit:V", "published", "descriptive", "ctx-byd-general", ["ev-byd-datasheet"]),
        c("byd-stack-max-current", "asset:byd-hvs-5.1", "quantitykind:ElectricCurrent", "limit", 25, "A", "unit:A", "published", "descriptive", "ctx-byd-general", ["ev-byd-datasheet"]),
        c("byd-stack-mass", "asset:byd-hvs-5.1", "quantitykind:Mass", "nominal", 91, "kg", "unit:KiloGM", "published", "descriptive", "ctx-byd-general", ["ev-byd-datasheet"]),
        c("byd-module-usable-energy", "asset:byd-hvs-module", "quantitykind:Energy", "usable", 2.56, "kWh", "unit:KiloW-HR", "published", "descriptive", "ctx-byd-module", ["ev-byd-module-datasheet"]),
        c("byd-module-nominal-voltage", "asset:byd-hvs-module", "quantitykind:Voltage", "nominal", 102.4, "V", "unit:V", "published", "descriptive", "ctx-byd-module", ["ev-byd-module-datasheet"]),
    ]
    write_bundle("dev", "B-001", {"caseId": "B-001", "bundleId": "B-001", "origin": "real", "stratum": "valid", "split": "dev", "familyId": "byd-hvs-5.1", "labeler": "author", "independentReview": False}, assets, claims, evidence, contexts, policies, [])

    # B-002 — Oxford reported cell, valid
    assets, evidence, contexts, policies = base_oxford()
    claims = [
        c("ox-study-capacity", "asset:oxford-cell-group", "quantitykind:ElectricCharge", "test-reference", 740, "mAh", "unit:MilliA-HR", "published", "descriptive", "ctx-oxford-study", ["ev-oxford-readme"]),
        c("ox-branch-charge", "asset:oxford-cell-group", "quantitykind:ElectricCharge", "test-reference", 345.193, "mAh", "unit:MilliA-HR", "measured", "descriptive", "ctx-oxford-example", ["ev-oxford-mat"]),
        c("ox-voltage", "asset:oxford-cell-group", "quantitykind:Voltage", "test-reference", 4.19986, "V", "unit:V", "measured", "descriptive", "ctx-oxford-example", ["ev-oxford-mat"]),
        c("ox-current", "asset:oxford-cell-group", "quantitykind:ElectricCurrent", "test-reference", 1482.74, "mA", "unit:MilliA", "measured", "descriptive", "ctx-oxford-example", ["ev-oxford-mat"]),
        c("ox-temperature", "asset:oxford-cell-group", "quantitykind:Temperature", "test-reference", 40.663, "°C", "unit:DEG_C", "measured", "descriptive", "ctx-oxford-example", ["ev-oxford-mat"]),
    ]
    write_bundle("dev", "B-002", {"caseId": "B-002", "bundleId": "B-002", "origin": "real", "stratum": "valid", "split": "dev", "familyId": "oxford-v1", "labeler": "author", "independentReview": False}, assets, claims, evidence, contexts, policies, [])

    # B-003 — BTO separator reconstructed, valid
    assets = [
        {
            "assetId": "asset:bto-separator-sample",
            "level": "sample",
            "partOf": None,
            "sourceEvidence": ["ev-bto-paper"],
        }
    ]
    evidence = [
        {
            "evidenceId": "ev-bto-paper",
            "type": "SourceDocument",
            "publisher": "Computers in Industry / BTO",
            "document": "Battery testing ontology: An EMMO-based semantic framework",
            "revision": "2025; BTO commit c4bcc825",
            "sourceLocator": "separator high-voltage use case; Figures 9-11",
            "hash": "sha256:82c34c7d36167e8fb7c8eec670659d67dc6850ccedaef17c11284c9bc87cd4ea",
            "appliesToSubject": "asset:bto-separator-sample",
            "licenceNote": "CC BY 4.0",
        }
    ]
    contexts = [
        {
            "contextId": "ctx-bto-separator",
            "subject": "asset:bto-separator-sample",
            "method": "separator high-voltage test",
            "temperatureC": 15,
            "relativeHumidity": 65,
            "policyId": "policy-general",
        }
    ]
    policies = [
        {
            "policyId": "policy-general",
            "requiredAxes": [],
            "tolerances": {},
            "valueToleranceRelative": 0.02,
        }
    ]
    claims = [
        c("bto-separator-thickness", "asset:bto-separator-sample", "quantitykind:Length", "test-reference", 23, "um", "unit:MicroM", "published", "descriptive", "ctx-bto-separator", ["ev-bto-paper"]),
        c("bto-separator-width", "asset:bto-separator-sample", "quantitykind:Length", "test-reference", 70, "mm", "unit:MilliM", "published", "descriptive", "ctx-bto-separator", ["ev-bto-paper"]),
        c("bto-separator-length", "asset:bto-separator-sample", "quantitykind:Length", "test-reference", 50, "mm", "unit:MilliM", "published", "descriptive", "ctx-bto-separator", ["ev-bto-paper"]),
        c("bto-ambient-temperature", "asset:bto-separator-sample", "quantitykind:Temperature", "test-reference", 15, "°C", "unit:DEG_C", "published", "descriptive", "ctx-bto-separator", ["ev-bto-paper"]),
        c("bto-relative-humidity", "asset:bto-separator-sample", "quantitykind:RelativeHumidity", "test-reference", 65, "%", "unit:PERCENT", "published", "descriptive", "ctx-bto-separator", ["ev-bto-paper"]),
    ]
    write_bundle("dev", "B-003", {"caseId": "B-003", "bundleId": "B-003", "origin": "reconstructed", "stratum": "valid", "split": "dev", "familyId": "bto-separator", "labeler": "author", "independentReview": False}, assets, claims, evidence, contexts, policies, [])

    # B-004 — reconstructed evidence-insufficiency case
    assets, evidence, contexts, policies = base_byd()
    ox_assets, ox_evidence, ox_contexts, ox_policies = base_oxford()
    assets += ox_assets
    evidence += ox_evidence
    contexts += ox_contexts
    known_policy_ids = {p["policyId"] for p in policies}
    policies += [p for p in ox_policies if p["policyId"] not in known_policy_ids]
    claims = [
        c("dev-measured-with-datasheet", "asset:byd-hvs-5.1", "quantitykind:Energy", "usable", 5.12, "kWh", "unit:KiloW-HR", "measured", "descriptive", "ctx-byd-energy", ["ev-byd-datasheet"]),
        c("dev-no-evidence", "asset:byd-hvs-5.1", "quantitykind:Energy", "usable", 5.12, "kWh", "unit:KiloW-HR", "published", "descriptive", "ctx-byd-energy", []),
        c("dev-scope-mismatch", "asset:byd-hvs-5.1", "quantitykind:Energy", "usable", 5.12, "kWh", "unit:KiloW-HR", "published", "descriptive", "ctx-byd-energy", ["ev-oxford-mat"]),
        c("dev-quality-unqualified", "asset:byd-hvs-5.1", "quantitykind:Energy", "usable", 5.12, "kWh", "unit:KiloW-HR", "measured", "quality-qualified", "ctx-byd-energy", ["ev-oxford-mat"]),
    ]
    write_bundle("dev", "B-004", {"caseId": "B-004", "bundleId": "B-004", "origin": "reconstructed", "stratum": "evidence", "split": "dev", "familyId": "byd-evidence-errors", "labeler": "author", "independentReview": False}, assets, claims, evidence, contexts, policies, [])

    # T-001 — unit/definition errors
    assets, evidence, contexts, policies = base_byd()
    claims = [
        c("t1-energy-wrong-unit", "asset:byd-hvs-5.1", "quantitykind:Energy", "usable", 5.12, "A", "unit:A", "published", "descriptive", "ctx-byd-energy", ["ev-byd-datasheet"]),
        c("t1-definition-invalid", "asset:byd-hvs-5.1", "quantitykind:Energy", "measured", 5.12, "kWh", "unit:KiloW-HR", "published", "descriptive", "ctx-byd-energy", ["ev-byd-datasheet"]),
        c("t1-missing-quantity", "asset:byd-hvs-5.1", None, "usable", 5.12, "kWh", "unit:KiloW-HR", "published", "descriptive", "ctx-byd-energy", ["ev-byd-datasheet"]),
        c("t1-valid-energy", "asset:byd-hvs-5.1", "quantitykind:Energy", "usable", 5.12, "kWh", "unit:KiloW-HR", "published", "descriptive", "ctx-byd-energy", ["ev-byd-datasheet"]),
        c("t1-valid-voltage", "asset:byd-hvs-5.1", "quantitykind:Voltage", "nominal", 204.8, "V", "unit:V", "published", "descriptive", "ctx-byd-general", ["ev-byd-datasheet"]),
        c("t1-valid-mass", "asset:byd-hvs-5.1", "quantitykind:Mass", "nominal", 91, "kg", "unit:KiloGM", "published", "descriptive", "ctx-byd-general", ["ev-byd-datasheet"]),
    ]
    write_bundle("test", "T-001", {"caseId": "T-001", "bundleId": "T-001", "origin": "synthetic", "stratum": "unit", "split": "test", "familyId": "byd-unit-errors", "labeler": "author", "independentReview": False}, assets, claims, evidence, contexts, policies, [])

    # T-002 — entity errors
    assets = [
        {"assetId": "asset:byd-hvs-5.1", "level": "stack", "partOf": None, "sourceEvidence": []},
        {"assetId": "asset:oxford-cell-group", "level": "cell", "partOf": None, "sourceEvidence": []},
        {"assetId": "asset:bad-module", "level": "module", "partOf": "asset:oxford-cell-group", "sourceEvidence": []},
        {"assetId": "asset:bad-pack", "level": "pack", "partOf": "asset:missing", "sourceEvidence": []},
        {"assetId": "asset:bad-level", "level": "battery", "partOf": None, "sourceEvidence": []},
        {"assetId": "asset:cycle-a", "level": "module", "partOf": "asset:cycle-b", "sourceEvidence": []},
        {"assetId": "asset:cycle-b", "level": "pack", "partOf": "asset:cycle-a", "sourceEvidence": []},
        {"assetId": "asset:good-module", "level": "module", "partOf": "asset:byd-hvs-5.1", "sourceEvidence": []},
    ]
    evidence = [
        {
            "evidenceId": "ev-generic-doc",
            "type": "SourceDocument",
            "publisher": "Synthetic fixture",
            "document": "Generic source",
            "revision": "1",
            "sourceLocator": "synthetic:fixture",
            "hash": "sha256:synthetic",
        }
    ]
    contexts = [
        {"contextId": "ctx-gen", "method": "fixture", "policyId": "policy-general"}
    ]
    policies = [{"policyId": "policy-general", "requiredAxes": [], "tolerances": {}, "valueToleranceRelative": 0.02}]
    claims = [
        c("t2-bad-module", "asset:bad-module", "quantitykind:Energy", "usable", 2.56, "kWh", "unit:KiloW-HR", "published", "descriptive", "ctx-gen", ["ev-generic-doc"]),
        c("t2-missing-subject", "asset:missing", "quantitykind:Energy", "usable", 5.12, "kWh", "unit:KiloW-HR", "published", "descriptive", "ctx-gen", ["ev-generic-doc"]),
        c("t2-bad-pack", "asset:bad-pack", "quantitykind:Energy", "usable", 5.12, "kWh", "unit:KiloW-HR", "published", "descriptive", "ctx-gen", ["ev-generic-doc"]),
        c("t2-bad-level", "asset:bad-level", "quantitykind:Energy", "usable", 5.12, "kWh", "unit:KiloW-HR", "published", "descriptive", "ctx-gen", ["ev-generic-doc"]),
        c("t2-cycle", "asset:cycle-a", "quantitykind:Energy", "usable", 5.12, "kWh", "unit:KiloW-HR", "published", "descriptive", "ctx-gen", ["ev-generic-doc"]),
        c("t2-valid-module", "asset:good-module", "quantitykind:Energy", "usable", 2.56, "kWh", "unit:KiloW-HR", "published", "descriptive", "ctx-gen", ["ev-generic-doc"]),
    ]
    write_bundle("test", "T-002", {"caseId": "T-002", "bundleId": "T-002", "origin": "synthetic", "stratum": "entity", "split": "test", "familyId": "byd-entity-errors", "labeler": "author", "independentReview": False}, assets, claims, evidence, contexts, policies, [])

    # T-003 — comparability and two R04 cases
    assets, evidence, contexts, policies = base_byd()
    contexts = [
        {"contextId": "c1", "subject": "asset:byd-hvs-5.1", "method": "datasheet", "temperatureC": 25, "cRate": 0.2, "socWindow": "100%DOD", "policyId": "policy-temp-crate"},
        {"contextId": "c2", "subject": "asset:byd-hvs-5.1", "method": "datasheet", "temperatureC": 15, "cRate": 0.2, "socWindow": "100%DOD", "policyId": "policy-temp-crate"},
        {"contextId": "c3", "subject": "asset:byd-hvs-5.1", "method": "datasheet", "temperatureC": 25, "cRate": 0.2, "socWindow": "100%DOD", "policyId": "policy-temp-crate"},
        {"contextId": "c4", "subject": "asset:byd-hvs-5.1", "method": "datasheet", "temperatureC": 25, "cRate": None, "socWindow": "100%DOD", "policyId": "policy-temp-crate"},
        {"contextId": "c5", "subject": "asset:byd-hvs-5.1", "method": "test", "temperatureC": 25, "cRate": 0.2, "socWindow": "100%DOD", "policyId": "policy-method"},
        {"contextId": "c6", "subject": "asset:byd-hvs-5.1", "method": "datasheet", "temperatureC": 25, "cRate": 0.2, "socWindow": "100%DOD", "policyId": "policy-method"},
        {"contextId": "c7", "subject": "asset:byd-hvs-5.1", "method": "datasheet", "policyId": "policy-general"},
        {"contextId": "c8", "subject": "asset:byd-hvs-5.1", "method": "datasheet", "policyId": "policy-general"},
    ]
    policies = [
        {"policyId": "policy-temp-crate", "requiredAxes": ["temperatureC", "cRate", "socWindow", "method"], "tolerances": {"temperatureC": 2.0, "cRate": 0.05}, "valueToleranceRelative": 0.02},
        {"policyId": "policy-method", "requiredAxes": ["method"], "tolerances": {}, "valueToleranceRelative": 0.02},
        {"policyId": "policy-general", "requiredAxes": [], "tolerances": {}, "valueToleranceRelative": 0.02},
    ]
    evidence = evidence + [
        {
            "evidenceId": "ev-generic-measure",
            "type": "MeasurementRecord",
            "testId": "synthetic:measure",
            "subject": "asset:byd-hvs-5.1",
            "method": "fixture",
            "source": "Synthetic",
            "sourceLocator": "synthetic:measure",
            "hash": "sha256:synthetic",
            "appliesToSubject": "asset:byd-hvs-5.1",
        }
    ]
    claims = [
        c("t3-a", "asset:byd-hvs-5.1", "quantitykind:Energy", "usable", 5.12, "kWh", "unit:KiloW-HR", "published", "descriptive", "c1", ["ev-byd-datasheet"]),
        c("t3-b", "asset:byd-hvs-5.1", "quantitykind:Energy", "usable", 5.12, "kWh", "unit:KiloW-HR", "published", "descriptive", "c2", ["ev-byd-datasheet"]),
        c("t3-c", "asset:byd-hvs-5.1", "quantitykind:Energy", "usable", 5.12, "kWh", "unit:KiloW-HR", "published", "descriptive", "c3", ["ev-byd-datasheet"]),
        c("t3-d", "asset:byd-hvs-5.1", "quantitykind:Energy", "usable", 5.12, "kWh", "unit:KiloW-HR", "published", "descriptive", "c4", ["ev-byd-datasheet"]),
        c("t3-e", "asset:byd-hvs-5.1", "quantitykind:Energy", "usable", 5.12, "kWh", "unit:KiloW-HR", "published", "descriptive", "c5", ["ev-byd-datasheet"]),
        c("t3-f", "asset:byd-hvs-5.1", "quantitykind:Energy", "usable", 5.12, "kWh", "unit:KiloW-HR", "published", "descriptive", "c6", ["ev-byd-datasheet"]),
        c("t3-missing-evidence", "asset:byd-hvs-5.1", "quantitykind:Energy", "usable", 5.12, "kWh", "unit:KiloW-HR", "published", "descriptive", "c7", []),
        c("t3-measured-doc", "asset:byd-hvs-5.1", "quantitykind:Energy", "usable", 5.12, "kWh", "unit:KiloW-HR", "measured", "descriptive", "c8", ["ev-byd-datasheet"]),
    ]
    groups = [
        {"groupId": "CG-temp", "subject": "asset:byd-hvs-5.1", "quantityKind": "quantitykind:Energy", "quantityDefinition": "usable", "claimIds": ["t3-a", "t3-b"], "policyId": "policy-temp-crate"},
        {"groupId": "CG-missing", "subject": "asset:byd-hvs-5.1", "quantityKind": "quantitykind:Energy", "quantityDefinition": "usable", "claimIds": ["t3-c", "t3-d"], "policyId": "policy-temp-crate"},
        {"groupId": "CG-method", "subject": "asset:byd-hvs-5.1", "quantityKind": "quantitykind:Energy", "quantityDefinition": "usable", "claimIds": ["t3-e", "t3-f"], "policyId": "policy-method"},
    ]
    write_bundle("test", "T-003", {"caseId": "T-003", "bundleId": "T-003", "origin": "synthetic", "stratum": "comparability", "split": "test", "familyId": "byd-comparability-errors", "labeler": "author", "independentReview": False}, assets, claims, evidence, contexts, policies, groups)

    # T-004 — conflict and evidence errors
    assets, evidence, contexts, policies = base_byd()
    contexts = [
        {"contextId": "c-same-1", "subject": "asset:byd-hvs-5.1", "method": "datasheet", "temperatureC": 25, "cRate": 0.2, "socWindow": "100%DOD", "policyId": "policy-energy"},
        {"contextId": "c-same-2", "subject": "asset:byd-hvs-5.1", "method": "datasheet", "temperatureC": 25, "cRate": 0.2, "socWindow": "100%DOD", "policyId": "policy-energy"},
        {"contextId": "c-quality", "subject": "asset:byd-hvs-5.1", "method": "test", "temperatureC": 25, "cRate": 0.2, "socWindow": "100%DOD", "policyId": "policy-energy"},
    ]
    policies = [
        {"policyId": "policy-energy", "requiredAxes": ["temperatureC", "cRate", "socWindow", "method"], "tolerances": {"temperatureC": 2.0, "cRate": 0.05}, "valueToleranceRelative": 0.02}
    ]
    evidence = evidence + [
        {
            "evidenceId": "ev-generic-measure",
            "type": "MeasurementRecord",
            "testId": "synthetic:measure",
            "subject": "asset:byd-hvs-5.1",
            "method": "fixture",
            "source": "Synthetic",
            "sourceLocator": "synthetic:measure",
            "hash": "sha256:synthetic",
            "appliesToSubject": "asset:byd-hvs-5.1",
        }
    ]
    claims = [
        c("t4-a", "asset:byd-hvs-5.1", "quantitykind:Energy", "usable", 5.12, "kWh", "unit:KiloW-HR", "published", "descriptive", "c-same-1", ["ev-byd-datasheet"]),
        c("t4-b", "asset:byd-hvs-5.1", "quantitykind:Energy", "usable", 5.0, "kWh", "unit:KiloW-HR", "published", "descriptive", "c-same-1", ["ev-byd-datasheet"]),
        c("t4-c", "asset:byd-hvs-5.1", "quantitykind:Energy", "usable", 5.12, "kWh", "unit:KiloW-HR", "published", "descriptive", "c-same-2", ["ev-byd-datasheet"]),
        c("t4-d", "asset:byd-hvs-5.1", "quantitykind:Energy", "usable", 5.11, "kWh", "unit:KiloW-HR", "published", "descriptive", "c-same-2", ["ev-byd-datasheet"]),
        c("t4-quality", "asset:byd-hvs-5.1", "quantitykind:Energy", "usable", 5.12, "kWh", "unit:KiloW-HR", "measured", "quality-qualified", "c-quality", ["ev-generic-measure"]),
        c("t4-no-context", "asset:byd-hvs-5.1", "quantitykind:Energy", "usable", 5.12, "kWh", "unit:KiloW-HR", "published", "descriptive", None, ["ev-byd-datasheet"]),
        c("t4-bad-value", "asset:byd-hvs-5.1", "quantitykind:Energy", "usable", "five", "kWh", "unit:KiloW-HR", "published", "descriptive", "c-same-1", ["ev-byd-datasheet"]),
        c("t4-missing-evidence", "asset:byd-hvs-5.1", "quantitykind:Energy", "usable", 5.12, "kWh", "unit:KiloW-HR", "published", "descriptive", "c-same-1", ["ev-missing"]),
    ]
    groups = [
        {"groupId": "CG-conflict", "subject": "asset:byd-hvs-5.1", "quantityKind": "quantitykind:Energy", "quantityDefinition": "usable", "claimIds": ["t4-a", "t4-b"], "policyId": "policy-energy"},
        {"groupId": "CG-within", "subject": "asset:byd-hvs-5.1", "quantityKind": "quantitykind:Energy", "quantityDefinition": "usable", "claimIds": ["t4-c", "t4-d"], "policyId": "policy-energy"},
    ]
    write_bundle("test", "T-004", {"caseId": "T-004", "bundleId": "T-004", "origin": "synthetic", "stratum": "conflict", "split": "test", "familyId": "byd-conflict-errors", "labeler": "author", "independentReview": False}, assets, claims, evidence, contexts, policies, groups)


if __name__ == "__main__":
    main()
