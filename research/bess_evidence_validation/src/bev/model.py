"""Canonical bundle model for the BEV-BESS MVP.

The engine consumes JSON only. YAML is intentionally not required at MVP.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any
import json


def _load_json(path: Path, default: Any = None) -> Any:
    if not path.exists():
        if default is not None:
            return default
        raise FileNotFoundError(path)
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def _index_unique(items: list[dict], key: str) -> dict:
    indexed = {}
    for item in items:
        value = item.get(key)
        if value is None:
            raise ValueError(f"missing {key}")
        if value in indexed:
            raise ValueError(f"duplicate {key}: {value}")
        indexed[value] = item
    return indexed


@dataclass
class Asset:
    asset_id: str
    level: str | None
    part_of: str | None = None
    source_evidence: list[str] = field(default_factory=list)

    @classmethod
    def from_dict(cls, data: dict) -> "Asset":
        return cls(
            asset_id=data["assetId"],
            level=data.get("level"),
            part_of=data.get("partOf"),
            source_evidence=list(data.get("sourceEvidence", [])),
        )


@dataclass
class Evidence:
    evidence_id: str
    type: str
    publisher: str | None = None
    document: str | None = None
    revision: str | None = None
    source_locator: str | None = None
    hash: str | None = None
    test_id: str | None = None
    subject: str | None = None
    method: str | None = None
    source: str | None = None
    conditions: dict | None = None
    calibration: str | None = None
    equipment: str | None = None
    sample: str | None = None
    formula: str | None = None
    inputs: list[str] = field(default_factory=list)
    units: list[str] = field(default_factory=list)
    applies_to_subject: str | None = None

    @classmethod
    def from_dict(cls, data: dict) -> "Evidence":
        return cls(
            evidence_id=data["evidenceId"],
            type=data["type"],
            publisher=data.get("publisher"),
            document=data.get("document"),
            revision=data.get("revision"),
            source_locator=data.get("sourceLocator"),
            hash=data.get("hash"),
            test_id=data.get("testId"),
            subject=data.get("subject"),
            method=data.get("method"),
            source=data.get("source"),
            conditions=data.get("conditions"),
            calibration=data.get("calibration"),
            equipment=data.get("equipment"),
            sample=data.get("sample"),
            formula=data.get("formula"),
            inputs=list(data.get("inputs", [])),
            units=list(data.get("units", [])),
            applies_to_subject=data.get("appliesToSubject"),
        )


@dataclass
class Context:
    context_id: str
    subject: str | None = None
    method: str | None = None
    temperature_c: float | None = None
    c_rate: float | None = None
    soc_window: str | None = None
    voltage_window: str | None = None
    relative_humidity: float | None = None
    policy_id: str | None = None

    @classmethod
    def from_dict(cls, data: dict) -> "Context":
        return cls(
            context_id=data["contextId"],
            subject=data.get("subject"),
            method=data.get("method"),
            temperature_c=data.get("temperatureC"),
            c_rate=data.get("cRate"),
            soc_window=data.get("socWindow"),
            voltage_window=data.get("voltageWindow"),
            relative_humidity=data.get("relativeHumidity"),
            policy_id=data.get("policyId"),
        )


@dataclass
class Policy:
    policy_id: str
    required_axes: list[str] = field(default_factory=list)
    tolerances: dict[str, float] = field(default_factory=dict)
    value_tolerance_relative: float = 0.02

    @classmethod
    def from_dict(cls, data: dict) -> "Policy":
        return cls(
            policy_id=data["policyId"],
            required_axes=list(data.get("requiredAxes", [])),
            tolerances=dict(data.get("tolerances", {})),
            value_tolerance_relative=float(data.get("valueToleranceRelative", 0.02)),
        )


@dataclass
class Claim:
    claim_id: str
    subject: str | None
    quantity_kind: str | None
    quantity_definition: str | None
    raw_value: Any
    raw_unit_text: str | None
    assertion_type: str | None
    claim_use: str | None
    context_id: str | None
    source_evidence: list[str] = field(default_factory=list)
    unit_iri: str | None = None
    uncertainty: dict | None = None
    derived_from: list[str] = field(default_factory=list)
    source_evidence_declared: bool = True  # False when the key is absent (R01 missing), not merely []

    @classmethod
    def from_dict(cls, data: dict) -> "Claim":
        return cls(
            claim_id=data.get("claimId"),
            subject=data.get("subject"),
            quantity_kind=data.get("quantityKind"),
            quantity_definition=data.get("quantityDefinition"),
            raw_value=data.get("rawValue"),
            raw_unit_text=data.get("rawUnitText"),
            assertion_type=data.get("assertionType"),
            claim_use=data.get("claimUse"),
            context_id=data.get("contextId"),
            source_evidence=list(data.get("sourceEvidence", [])),
            unit_iri=data.get("unitIri"),
            uncertainty=data.get("uncertainty"),
            derived_from=list(data.get("derivedFrom", [])),
            source_evidence_declared="sourceEvidence" in data,
        )


@dataclass
class ComparisonGroup:
    group_id: str
    subject: str
    quantity_kind: str
    quantity_definition: str
    claim_ids: list[str]
    policy_id: str

    @classmethod
    def from_dict(cls, data: dict) -> "ComparisonGroup":
        return cls(
            group_id=data["groupId"],
            subject=data["subject"],
            quantity_kind=data["quantityKind"],
            quantity_definition=data["quantityDefinition"],
            claim_ids=list(data["claimIds"]),
            policy_id=data["policyId"],
        )


@dataclass
class Bundle:
    path: Path
    manifest: dict
    assets: dict[str, Asset]
    claims: dict[str, Claim]
    evidence: dict[str, Evidence]
    contexts: dict[str, Context]
    policies: dict[str, Policy]
    comparison_groups: list[ComparisonGroup]
    duplicate_claim_ids: list[str] = field(default_factory=list)  # R01 finding, not a load error

    @property
    def bundle_id(self) -> str:
        return self.manifest["bundleId"]

    @classmethod
    def load(cls, path: str | Path) -> "Bundle":
        root = Path(path)
        manifest = _load_json(root / "manifest.json")
        assets_raw = _load_json(root / "assets.json", [])
        claims_raw = _load_json(root / "claims.json", [])
        evidence_raw = _load_json(root / "evidence.json", [])
        contexts_raw = _load_json(root / "contexts.json", [])
        policies_raw = _load_json(root / "policies.json", [])
        assets = {
            key: Asset.from_dict(item)
            for key, item in _index_unique(assets_raw, "assetId").items()
        }
        # Duplicate claimIds keep the first claim and become an R01 finding (rule_register R01 "duplicate ID").
        claims: dict[str, Claim] = {}
        duplicate_claim_ids: list[str] = []
        for item in claims_raw:
            if item.get("claimId") is None:
                raise ValueError("missing claimId")
            if item["claimId"] in claims:
                duplicate_claim_ids.append(item["claimId"])
            else:
                claims[item["claimId"]] = Claim.from_dict(item)
        evidence = {
            key: Evidence.from_dict(item)
            for key, item in _index_unique(evidence_raw, "evidenceId").items()
        }
        contexts = {
            key: Context.from_dict(item)
            for key, item in _index_unique(contexts_raw, "contextId").items()
        }
        policies = {
            key: Policy.from_dict(item)
            for key, item in _index_unique(policies_raw, "policyId").items()
        }
        groups = [
            ComparisonGroup.from_dict(item)
            for item in _load_json(root / "comparison_groups.json", [])
        ]
        return cls(
            path=root,
            manifest=manifest,
            assets=assets,
            claims=claims,
            evidence=evidence,
            contexts=contexts,
            policies=policies,
            comparison_groups=groups,
            duplicate_claim_ids=sorted(set(duplicate_claim_ids)),
        )
