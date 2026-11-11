"""Minimal RDF round-trip loader for the MVP profile export."""
from __future__ import annotations

from pathlib import Path
import json
from decimal import Decimal

from rdflib import Graph, Literal, Namespace, RDF, URIRef

from .model import Asset, Bundle, Claim, ComparisonGroup, Context, Evidence, Policy

BEV = Namespace("urn:bev:")


def _local(value, prefix: str) -> str | None:
    if value is None:
        return None
    text = str(value)
    markers = (f"urn:bev:{prefix}:", f"{prefix}:")
    changed = True
    while changed:
        changed = False
        for marker in markers:
            if text.startswith(marker):
                text = text[len(marker):]
                changed = True
    return text


def _asset_id(value) -> str | None:
    local = _local(value, "asset")
    return f"asset:{local}" if local else None


def _value(value):
    if value is None:
        return None
    if isinstance(value, Literal):
        py = value.toPython()
        if isinstance(py, Decimal):
            return float(py)
        return py
    return str(value)


def load_bundle(path: str | Path, manifest: dict) -> Bundle:
    graph = Graph()
    graph.parse(str(path), format="turtle")

    assets = {}
    for node in graph.subjects(RDF.type, BEV.Asset):
        level = next(graph.objects(node, BEV.entityLevel), None)
        part_of = next(graph.objects(node, BEV.partOf), None)
        assets[_asset_id(node)] = Asset(
            asset_id=_asset_id(node),
            level=str(level) if level is not None else None,
            part_of=_asset_id(part_of) if part_of is not None else None,
            source_evidence=[_local(x, "evidence") for x in graph.objects(node, BEV.sourceEvidence)],
        )

    contexts = {}
    for node in graph.subjects(RDF.type, BEV.ComparisonContext):
        contexts[_local(node, "context")] = Context(
            context_id=_local(node, "context"),
            subject=_asset_id(next(graph.objects(node, BEV.subject), None)),
            method=str(next(graph.objects(node, BEV.method), "")) or None,
            temperature_c=_value(next(graph.objects(node, BEV.temperatureC), None)),
            c_rate=_value(next(graph.objects(node, BEV.cRate), None)),
            soc_window=str(next(graph.objects(node, BEV.socWindow), "")) or None,
            voltage_window=str(next(graph.objects(node, BEV.voltageWindow), "")) or None,
            relative_humidity=_value(next(graph.objects(node, BEV.relativeHumidity), None)),
            policy_id=str(next(graph.objects(node, BEV.policyId), "")) or None,
        )

    evidence = {}
    for node in graph.subjects(RDF.type, BEV.EvidenceItem):
        evidence[_local(node, "evidence")] = Evidence(
            evidence_id=_local(node, "evidence"),
            type=str(next(graph.objects(node, BEV.evidenceType), "")),
            publisher=str(next(graph.objects(node, BEV.publisher), "")) or None,
            document=str(next(graph.objects(node, BEV.document), "")) or None,
            revision=str(next(graph.objects(node, BEV.revision), "")) or None,
            source_locator=str(next(graph.objects(node, BEV.sourceLocator), "")) or None,
            hash=str(next(graph.objects(node, BEV.hash), "")) or None,
            test_id=str(next(graph.objects(node, BEV.testId), "")) or None,
            subject=_asset_id(next(graph.objects(node, BEV.subject), None)),
            method=str(next(graph.objects(node, BEV.method), "")) or None,
            source=str(next(graph.objects(node, BEV.source), "")) or None,
            calibration=str(next(graph.objects(node, BEV.calibration), "")) or None,
            equipment=str(next(graph.objects(node, BEV.equipment), "")) or None,
            sample=str(next(graph.objects(node, BEV.sample), "")) or None,
            formula=str(next(graph.objects(node, BEV.formula), "")) or None,
            inputs=[str(x) for x in graph.objects(node, BEV.input)],
            units=[str(x) for x in graph.objects(node, BEV.unit)],
            applies_to_subject=_asset_id(next(graph.objects(node, BEV.appliesToSubject), None)),
        )

    policies = {}
    for node in graph.subjects(RDF.type, BEV.ComparisonPolicy):
        pid = _local(node, "policy")
        tolerances = {}
        raw_tol = next(graph.objects(node, BEV.toleranceJson), None)
        if raw_tol:
            tolerances = json.loads(str(raw_tol))
        value_tol = next(graph.objects(node, BEV.valueToleranceRelative), None)
        policies[pid] = Policy(
            policy_id=pid,
            required_axes=[str(x) for x in graph.objects(node, BEV.requiredAxis)],
            tolerances=tolerances,
            value_tolerance_relative=float(_value(value_tol)) if value_tol is not None else 0.02,
        )

    groups = []
    for node in graph.subjects(RDF.type, BEV.ComparisonGroup):
        quantity = next(graph.objects(node, BEV.quantityKind), None)
        groups.append(
            ComparisonGroup(
                group_id=_local(node, "group"),
                subject=_asset_id(next(graph.objects(node, BEV.subject), None)),
                quantity_kind=str(quantity) if quantity is not None else "",
                quantity_definition=str(next(graph.objects(node, BEV.quantityDefinition), "")),
                claim_ids=[_local(x, "claim") for x in graph.objects(node, BEV.claim)],
                policy_id=str(next(graph.objects(node, BEV.policyId), "")),
            )
        )

    claims = {}
    for node in graph.subjects(RDF.type, BEV.TechnicalClaim):
        subject = next(graph.objects(node, BEV.subject), None)
        quantity = next(graph.objects(node, BEV.quantityKind), None)
        unit = next(graph.objects(node, BEV.unitIri), None)
        context = next(graph.objects(node, BEV.context), None)
        raw_value = next(graph.objects(node, BEV.rawValue), None)
        claims[_local(node, "claim")] = Claim(
            claim_id=_local(node, "claim"),
            subject=_asset_id(subject) if subject is not None else None,
            quantity_kind=str(quantity) if quantity is not None else None,
            quantity_definition=str(next(graph.objects(node, BEV.quantityDefinition), "")) or None,
            raw_value=_value(raw_value),
            raw_unit_text=str(next(graph.objects(node, BEV.rawUnitText), "")) or None,
            unit_iri=str(unit) if unit is not None else None,
            assertion_type=str(next(graph.objects(node, BEV.assertionType), "")) or None,
            claim_use=str(next(graph.objects(node, BEV.claimUse), "")) or None,
            context_id=_local(context, "context") if context is not None else None,
            source_evidence=[_local(x, "evidence") for x in graph.objects(node, BEV.sourceEvidence)],
        )

    return Bundle(
        path=Path(path).parent,
        manifest=manifest,
        assets=assets,
        claims=claims,
        evidence=evidence,
        contexts=contexts,
        policies=policies,
        comparison_groups=groups,
    )


def load_assessments(path: str | Path) -> list[dict]:
    """Load assessment records exported by rdf_export.export_bundle."""
    graph = Graph()
    graph.parse(str(path), format="turtle")
    assessments = []
    for node in graph.subjects(RDF.type, BEV.Assessment):
        focus = {}
        claim = next(graph.objects(node, BEV.focusClaim), None)
        left = next(graph.objects(node, BEV.leftClaim), None)
        right = next(graph.objects(node, BEV.rightClaim), None)
        if claim is not None:
            focus["claimId"] = _local(claim, "claim")
        if left is not None:
            focus["leftClaim"] = _local(left, "claim")
        if right is not None:
            focus["rightClaim"] = _local(right, "claim")
        assessment = {
            "assessmentId": str(next(graph.objects(node, BEV.assessmentId), "")),
            "ruleId": str(next(graph.objects(node, BEV.ruleId), "")),
            "status": str(next(graph.objects(node, BEV.status), "")),
            "coverage": str(next(graph.objects(node, BEV.coverage), "")),
            "outcome": str(next(graph.objects(node, BEV.outcome), "")) or None,
            "comparability": str(next(graph.objects(node, BEV.comparability), "")) or None,
            "policyId": str(next(graph.objects(node, BEV.policyId), "")) or None,
            "assessmentHash": str(next(graph.objects(node, BEV.assessmentHash), "")) or None,
            "focus": focus,
            "missing": [str(x) for x in graph.objects(node, BEV.missing)],
            "checksJson": str(next(graph.objects(node, BEV.checksJson), "")) or None,
        }
        assessments.append(assessment)
    return assessments
