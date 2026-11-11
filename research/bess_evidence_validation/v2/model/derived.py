"""W3.4 DerivedClaim model (provisional).

A derived claim must expose its inputs, algorithm/version, source evidence and
optional uncertainty. No SoC/SoH/RUL estimator quantity is allowed in v2.
"""

from __future__ import annotations

import math
import re
from dataclasses import dataclass, field
from typing import Any

FORBIDDEN = {"soc", "soh", "rul", "stateofcharge", "stateofhealth"}


def _text(value: str, name: str) -> None:
    if not isinstance(value, str) or not value.strip() or value != value.strip():
        raise ValueError(f"{name} must be a clean non-empty string")


def _tuple_text(values: tuple[str, ...], name: str, minimum: int = 1) -> None:
    if not isinstance(values, tuple) or len(values) < minimum:
        raise ValueError(f"{name} must have at least {minimum} item(s)")
    for value in values:
        _text(value, name)


@dataclass(frozen=True)
class DerivedClaim:
    claim_id: str
    subject: str
    quantity_kind: str
    quantity_definition: str
    value: float
    unit: str
    context_id: str
    source_evidence: tuple[str, ...]
    derived_from: tuple[str, ...]
    algorithm: str
    algorithm_version: str
    inputs: tuple[str, ...]
    claim_use: str = "comparison"
    origin: str = "reconstructed"
    uncertainty_value: float | None = None
    uncertainty_unit: str | None = None

    def __post_init__(self) -> None:
        _text(self.claim_id, "claim_id")
        _text(self.subject, "subject")
        _text(self.quantity_kind, "quantity_kind")
        _text(self.quantity_definition, "quantity_definition")
        _text(self.unit, "unit")
        _text(self.context_id, "context_id")
        _text(self.algorithm, "algorithm")
        _text(self.algorithm_version, "algorithm_version")
        _tuple_text(self.source_evidence, "source_evidence")
        _tuple_text(self.derived_from, "derived_from")
        _tuple_text(self.inputs, "inputs")
        if self.claim_use not in {"descriptive", "comparison", "quality-qualified"}:
            raise ValueError(f"invalid claim_use: {self.claim_use}")
        if self.origin not in {"real_measured_pair", "real_source_recorded", "real_published", "reconstructed", "synthetic"}:
            raise ValueError(f"invalid origin: {self.origin}")
        if self.quantity_definition not in {"nominal", "rated", "usable", "limit", "test-reference"}:
            raise ValueError(f"invalid quantity_definition: {self.quantity_definition}")
        if not isinstance(self.value, (int, float)) or isinstance(self.value, bool) or not math.isfinite(self.value):
            raise ValueError("value must be finite numeric")
        if self.uncertainty_value is not None:
            if not isinstance(self.uncertainty_value, (int, float)) or isinstance(self.uncertainty_value, bool) or not math.isfinite(self.uncertainty_value) or self.uncertainty_value < 0:
                raise ValueError("uncertainty_value must be finite and >= 0")
            _text(self.uncertainty_unit or "", "uncertainty_unit")
        elif self.uncertainty_unit:
            raise ValueError("uncertainty_unit requires uncertainty_value")
        local = re.split(r"[#/:]", self.quantity_kind)[-1]
        normalized = re.sub(r"[^a-z0-9]", "", local.lower())
        if normalized in FORBIDDEN:
            raise ValueError("SoC/SoH/RUL quantity is out of v2 scope")

    @property
    def assertion_type(self) -> str:
        return "derived"

    def to_dict(self) -> dict[str, Any]:
        result = {
            "claimId": self.claim_id,
            "subject": self.subject,
            "quantityKind": self.quantity_kind,
            "quantityDefinition": self.quantity_definition,
            "rawValue": self.value,
            "rawUnitText": self.unit,
            "assertionType": self.assertion_type,
            "claimUse": self.claim_use,
            "contextId": self.context_id,
            "sourceEvidence": list(self.source_evidence),
            "origin": self.origin,
            "derivedFrom": list(self.derived_from),
            "algorithm": self.algorithm,
            "algorithmVersion": self.algorithm_version,
            "inputs": list(self.inputs),
        }
        if self.uncertainty_value is not None:
            result["uncertainty"] = {"value": self.uncertainty_value, "unit": self.uncertainty_unit}
        return result
