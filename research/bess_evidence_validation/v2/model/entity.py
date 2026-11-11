"""W2.1 entity model: CellModel vs CellInstance (provisional).

CellModel is not a bev:Asset and has no asset level. CellInstance is a cell-level
asset. Module/pack/stack are W2.2 and deliberately not modelled here.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import Any

FORM_FACTORS = {"pouch", "cylindrical", "prismatic"}


def _text(value: str, name: str) -> None:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{name} must be a non-empty string")
    if value != value.strip():
        raise ValueError(f"{name} must not have leading/trailing whitespace")


def _positive(value: float | None, name: str) -> None:
    if value is None:
        return
    if not isinstance(value, (int, float)) or isinstance(value, bool):
        raise ValueError(f"{name} must be numeric")
    if not math.isfinite(value) or value <= 0:
        raise ValueError(f"{name} must be finite and > 0")


@dataclass(frozen=True)
class CellModel:
    model_id: str
    manufacturer: str
    part_number: str
    chemistry: str | None = None
    form_factor: str | None = None
    nominal_capacity_ah: float | None = None
    nominal_voltage_v: float | None = None
    source_evidence: tuple[str, ...] = field(default_factory=tuple)

    def __post_init__(self) -> None:
        _text(self.model_id, "model_id")
        _text(self.manufacturer, "manufacturer")
        _text(self.part_number, "part_number")
        if self.form_factor is not None and self.form_factor not in FORM_FACTORS:
            raise ValueError(f"invalid form_factor: {self.form_factor}")
        _positive(self.nominal_capacity_ah, "nominal_capacity_ah")
        _positive(self.nominal_voltage_v, "nominal_voltage_v")

    @property
    def entity_kind(self) -> str:
        return "model"

    def to_dict(self) -> dict[str, Any]:
        return {
            "modelId": self.model_id,
            "entityKind": self.entity_kind,
            "manufacturer": self.manufacturer,
            "partNumber": self.part_number,
            "chemistry": self.chemistry,
            "formFactor": self.form_factor,
            "nominalCapacityAh": self.nominal_capacity_ah,
            "nominalVoltageV": self.nominal_voltage_v,
            "sourceEvidence": list(self.source_evidence),
        }


@dataclass(frozen=True)
class CellInstance:
    instance_id: str
    cell_model_id: str
    serial: str | None = None
    lot: str | None = None
    source_evidence: tuple[str, ...] = field(default_factory=tuple)

    def __post_init__(self) -> None:
        _text(self.instance_id, "instance_id")
        _text(self.cell_model_id, "cell_model_id")
        if self.instance_id == self.cell_model_id:
            raise ValueError("CellInstance id must differ from CellModel id")

    @property
    def entity_kind(self) -> str:
        return "instance"

    @property
    def level(self) -> str:
        return "cell"

    def to_dict(self) -> dict[str, Any]:
        return {
            "instanceId": self.instance_id,
            "entityKind": self.entity_kind,
            "entityLevel": self.level,
            "cellModelId": self.cell_model_id,
            "serial": self.serial,
            "lot": self.lot,
            "sourceEvidence": list(self.source_evidence),
        }


def link_instance(instance: CellInstance, model: CellModel) -> CellInstance:
    """Check that an instance points to the supplied model; never infers model."""
    if instance.cell_model_id != model.model_id:
        raise ValueError(
            f"instance {instance.instance_id} points to {instance.cell_model_id}, not {model.model_id}"
        )
    return instance


def assert_not_same_entity(model: CellModel, instance: CellInstance) -> None:
    if not isinstance(model, CellModel) or not isinstance(instance, CellInstance):
        raise TypeError("expected CellModel and CellInstance")
    if model.model_id == instance.instance_id:
        raise ValueError("CellModel and CellInstance must not share the same identifier")
