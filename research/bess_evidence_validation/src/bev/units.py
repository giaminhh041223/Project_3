"""Quantity/unit allowlist and deterministic conversions for the MVP."""
from __future__ import annotations

from .model import Claim

# canonical unit -> factor to canonical value
QUANTITY_UNITS: dict[str, dict[str, float]] = {
    "Energy": {"kWh": 1.0, "Wh": 0.001, "MWh": 1000.0, "mWh": 1e-6},
    "ElectricCharge": {"Ah": 1000.0, "mAh": 1.0},
    "Voltage": {"V": 1.0, "mV": 0.001},
    "ElectricPotential": {"V": 1.0, "mV": 0.001},
    "ElectricCurrent": {"A": 1000.0, "mA": 1.0},
    "Temperature": {"°C": 1.0, "K": 1.0},
    "Mass": {"kg": 1.0, "g": 0.001},
    "Length": {"mm": 1.0, "um": 0.001, "m": 1000.0},
    "RelativeHumidity": {"%": 1.0},
    "Power": {"W": 1.0, "kW": 1000.0},
    "Resistance": {"Ω": 1.0, "mΩ": 0.001, "MΩ": 1e6},
}

UNIT_IRI_ALIASES = {
    "KiloW-HR": "kWh",
    "W-HR": "Wh",
    "MegaW-HR": "MWh",
    "MilliW-HR": "mWh",
    "A-HR": "Ah",
    "MilliA-HR": "mAh",
    "V": "V",
    "MilliV": "mV",
    "A": "A",
    "MilliA": "mA",
    "DEG_C": "°C",
    "K": "K",
    "KiloGM": "kg",
    "GM": "g",
    "MilliM": "mm",
    "MicroM": "um",
    "M": "m",
    "PERCENT": "%",
    "W": "W",
    "KiloW": "kW",
    "OHM": "Ω",
    "MilliOHM": "mΩ",
    "MegaOHM": "MΩ",
}

RAW_UNIT_ALIASES = {
    "kwh": "kWh",
    "wh": "Wh",
    "mwh": "mWh",
    "ah": "Ah",
    "mah": "mAh",
    "v": "V",
    "mv": "mV",
    "a": "A",
    "ma": "mA",
    "°c": "°C",
    "degc": "°C",
    "k": "K",
    "kg": "kg",
    "g": "g",
    "mm": "mm",
    "um": "um",
    "µm": "um",
    "m": "m",
    "%": "%",
    "w": "W",
    "kw": "kW",
    "ω": "Ω",
    "ohm": "Ω",
    "mω": "mΩ",
    "mohm": "mΩ",
}


# A leading "M" is mega, never milli. Mega forms not listed here stay unrecognized.
MEGA_UNIT_ALIASES = {"mwh": "MWh", "mω": "MΩ", "mohm": "MΩ"}


def short_name(value: str | None) -> str | None:
    if not value:
        return None
    return value.replace("#", "/").split("/")[-1].split(":")[-1]


def quantity_key(claim: Claim) -> str | None:
    return short_name(claim.quantity_kind)


def resolve_unit(claim: Claim) -> tuple[str | None, bool]:
    """Return (canonical unit, recognized)."""
    if claim.unit_iri:
        name = short_name(claim.unit_iri)
        if name in UNIT_IRI_ALIASES:
            return UNIT_IRI_ALIASES[name], True
    raw = (claim.raw_unit_text or "").strip()
    if not raw:
        return None, False
    key = raw_unit_key(raw)
    if key:
        return key, True
    return raw, False


def raw_unit_key(text: str | None) -> str | None:
    if not text:
        return None
    text = text.strip()
    aliases = MEGA_UNIT_ALIASES if text.startswith("M") else RAW_UNIT_ALIASES
    return aliases.get(text.lower())


def unit_compatible(claim: Claim) -> tuple[bool, str | None, str | None]:
    """Return (compatible, quantity_key, unit_key)."""
    qkey = quantity_key(claim)
    if not qkey or qkey not in QUANTITY_UNITS:
        return False, qkey, None
    unit, recognized = resolve_unit(claim)
    if not unit:
        return False, qkey, None
    if not recognized:
        return False, qkey, None
    return unit in QUANTITY_UNITS[qkey], qkey, unit


def canonical_value(claim: Claim) -> float | None:
    """Convert to canonical unit. Returns None if not safely convertible."""
    if not isinstance(claim.raw_value, (int, float)) or isinstance(claim.raw_value, bool):
        return None
    qkey = quantity_key(claim)
    if not qkey or qkey not in QUANTITY_UNITS:
        return None
    unit, recognized = resolve_unit(claim)
    if not recognized or unit not in QUANTITY_UNITS[qkey]:
        return None
    if qkey == "Temperature" and unit == "K":
        # Do not silently convert absolute K to °C; caller must use same unit.
        return None
    return float(claim.raw_value) * QUANTITY_UNITS[qkey][unit]
