"""Build A3 benchmark inputs: 10 real-source bundles (A3b) + 32 controlled mutants (A3c).

Writes only ``input/`` and ``meta.json``. Labels are written by hand in ``labels/``
from protocol/benchmark_protocol.md; this script never writes or reads labels and
does not import ``src/bev`` (rule code).

Every measured value below is copied from a hashed source file; the locator is in
the evidence record. Run with system python from research/bess_evidence_validation:
    python tools/build_a3_cases.py
"""
from __future__ import annotations

import copy
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CASES = ROOT / "cases"

PINS = {
    "bto": "c4bcc82580861e18d08a6e3bebe893caf4c8c314",
    "bdo": "not_pinned_mvp",
    "battinfo": "not_pinned_mvp",
    "qudt": "iris_verified_2026-10-28",
}
UNIT_IRI = {"Ah": "unit:A-HR", "mAh": "unit:MilliA-HR", "V": "unit:V", "kWh": "unit:KiloW-HR", "Wh": "unit:W-HR", "kg": "unit:KiloGM"}
QK = {"charge": "quantitykind:ElectricCharge", "voltage": "quantitykind:Voltage", "energy": "quantitykind:Energy"}

SHA = {
    "lecu_a123": "sha256:134a5c2beeafa8c8c9de080b760aa9662985b7032b1ec374cb33265294d09e9d",
    "severson_mat": "sha256:3487db505ad08b6c805f41dd0560e73b54077c76aca04f706f06e2356ccf7845",
    "oxford_readme": "sha256:f04c8bdae97e98632b9daeaa7c71631990dbf5ecbf38711347fc470baefc0def",
    "oxford_mat": "sha256:a8f0b928f4ea77d7ba98b97194b78cc77336f2338fee8b57573d043f0cf26781",
    "oxford_example": "sha256:144cdf5aec7467bcce5445e132495e8477f4e08d9963c221d8ba5d7970a7a97d",
    "isu_readme": "sha256:46fb983297a4590c9fa3274172fbfe60a23e19242ecae21f2fee9fa424c85a57",
    "isu_summary": "sha256:f233ed175178f5d8652184fc3ebdb247226173d8241bbd5e0d4f3982eebc8c6e",
    "byd": "sha256:c3de612d4595cab0c43170e315f88dc43589670e08ce84b9337999ba4d16735d",
}


def claim(cid, subject, qk, qdef, value, unit, assertion, ctx, ev, use="descriptive"):
    return {
        "claimId": cid, "subject": subject, "quantityKind": QK[qk], "quantityDefinition": qdef,
        "rawValue": value, "rawUnitText": unit, "unitIri": UNIT_IRI[unit],
        "assertionType": assertion, "claimUse": use, "contextId": ctx, "sourceEvidence": list(ev),
    }


def ctx(cid, subject, method, policy, **axes):
    return {"contextId": cid, "subject": subject, "method": method, **axes, "policyId": policy}


def group(gid, subject, qk, qdef, claim_ids, policy):
    return {"groupId": gid, "subject": subject, "quantityKind": QK[qk], "quantityDefinition": qdef,
            "claimIds": list(claim_ids), "policyId": policy}


def policy(pid, axes, tol=None, value_tol=0.02):
    return {"policyId": pid, "requiredAxes": list(axes), "tolerances": tol or {}, "valueToleranceRelative": value_tol}


def asset(aid, level, part_of, ev):
    return {"assetId": aid, "level": level, "partOf": part_of, "sourceEvidence": list(ev)}


def bundle(assets, claims, contexts, evidence, groups, policies):
    return {"assets": assets, "claims": claims, "contexts": contexts, "evidence": evidence,
            "comparison_groups": groups, "policies": policies}


# --- shared evidence -------------------------------------------------------------

def ev_lecu(subject):
    return {"evidenceId": "ev-a123-datasheet", "type": "SourceDocument",
            "publisher": "A123 Systems (transcribed by Lecu et al., batterykG annotator A1)",
            "document": "A123 APR18650M1A datasheet MD100009 (c) 2009; transcription v2/data/lecu/claims/a123_apr18650m1a.yaml",
            "revision": "MD100009", "sourceLocator": "datasheet p.1; yaml claims[0..1], claims[7..8]",
            "hash": SHA["lecu_a123"], "appliesToSubject": subject,
            "licenceNote": "facts only; transcription MIT (Lecu 2026); datasheet not redistributed"}


def ev_sev(idx, channel, policy_text, subject):
    return {"evidenceId": f"ev-sev-c{idx}", "type": "MeasurementRecord",
            "testId": f"severson-2018-02-20:cell{idx}:ch{channel}:cycle1", "subject": subject,
            "method": f"Severson 2019 cycling, charge policy {policy_text}, cycle 1 discharge capacity",
            "source": "Severson et al. 2019, batch 2018-02-20 (MAT)",
            "sourceLocator": f"2018-02-20_batchdata_updated_struct_errorcorrect.mat#batch/summary[{idx}]/QDischarge[0]",
            "hash": SHA["severson_mat"], "appliesToSubject": subject, "licenceNote": "CC BY 4.0"}


def ev_ox_readme(subject):
    return {"evidenceId": "ev-oxford-readme", "type": "SourceDocument", "publisher": "University of Oxford",
            "document": "Oxford Battery Degradation Dataset 1 Readme.txt", "revision": "June 2017",
            "sourceLocator": "line 34 'Test subjects: 8 x Kokam CO LTD, SLPB533459H4, 740mAh'; line 36 chamber 40 degC; line 39 1-C = 740 mA",
            "hash": SHA["oxford_readme"], "appliesToSubject": subject, "licenceNote": "ODbL 1.0 / DbCL 1.0"}


def ev_ox_cell(n, subject):
    return {"evidenceId": f"ev-ox-cell{n}-cyc0", "type": "MeasurementRecord",
            "testId": f"oxford-v1:Cell{n}:cyc0000:C1dc", "subject": subject,
            "method": "1C discharge characterisation (740 mA), char cycle 0",
            "source": "Oxford_Battery_Degradation_Dataset_1.mat",
            "sourceLocator": f"Cell{n}.cyc0000.C1dc final q; extracted row cell={n},char_cycle=0 in v3/data/oxford_rpt_capacity.csv",
            "hash": SHA["oxford_mat"], "appliesToSubject": subject, "licenceNote": "ODbL 1.0 / DbCL 1.0"}


def ev_herle(subject):
    return {"evidenceId": "ev-herle-table1", "type": "SourceDocument",
            "publisher": "Herle et al. (secondary; cites Kokam datasheet)", "document": "arXiv:2111.15348",
            "revision": "as accessed 2026-11-11 (R4 report)", "sourceLocator": "Table 1, Kokam SLPB533459H4 nominal capacity",
            "hash": None, "appliesToSubject": subject,
            "licenceNote": "fact only; provenance of value unclear (may copy the Oxford readme)"}


def ev_isu_readme(subject):
    return {"evidenceId": "ev-isu-readme", "type": "SourceDocument", "publisher": "ISU / ILCC",
            "document": "ISU-ILCC dataset README_V2.0.pdf", "revision": "V2.0",
            "sourceLocator": "p.2 §3.1 Cell specification (rated 250 mAh; 3.0-4.2 V); p.2 §3.2 incubators 30 C",
            "hash": SHA["isu_readme"], "appliesToSubject": subject, "licenceNote": "CC BY 4.0"}


def ev_isu_cell(cell, subject):
    return {"evidenceId": f"ev-isu-{cell.lower()}", "type": "MeasurementRecord",
            "testId": f"isu-ilcc:{cell}:RPT-week0", "subject": subject,
            "method": "RPT C/5 CC discharge after CC/CV charge, week 0",
            "source": "ISU-ILCC RPT JSON",
            "sourceLocator": f"{cell}.json capacity_discharge_C_5[Week 0]; extracted row {cell} cap_first_ah in v3/data/isu_rpt_summary.csv",
            "hash": SHA["isu_summary"], "appliesToSubject": subject, "licenceNote": "CC BY 4.0"}


def ev_byd(eid, subject, locator):
    return {"evidenceId": eid, "type": "SourceDocument", "publisher": "BYD",
            "document": "Battery-Box Premium HVS BCU2.0 Datasheet", "revision": "V1.0", "sourceLocator": locator,
            "hash": SHA["byd"], "appliesToSubject": subject, "licenceNote": "public access; no PDF redistribution"}


SPEC = policy("policy-spec", ["method"])
SEV = policy("policy-severson", ["method"])
MEAS = policy("policy-meas", ["method", "cRate", "temperatureC"], {"cRate": 0.05, "temperatureC": 2.0})
GENERAL = policy("policy-general", [])
BYD_ENERGY = policy("policy-byd-energy", ["temperatureC", "cRate", "socWindow"], {"temperatureC": 2.0, "cRate": 0.05})

# --- A3b real-source bundles -----------------------------------------------------


def r001():
    s = "asset:a123-sev-cell0"
    ds = "manufacturer datasheet"
    return bundle(
        [asset(s, "cell", None, ["ev-sev-c0"])],
        [claim("r1-nom-cap", s, "charge", "nominal", 1.1, "Ah", "published", "ctx-ds", ["ev-a123-datasheet"]),
         claim("r1-nom-volt", s, "voltage", "nominal", 3.3, "V", "published", "ctx-ds", ["ev-a123-datasheet"]),
         claim("r1-charge-volt", s, "voltage", "limit", 3.6, "V", "published", "ctx-ds-25", ["ev-a123-datasheet"]),
         claim("r1-cutoff-volt", s, "voltage", "limit", 2.0, "V", "published", "ctx-ds-25", ["ev-a123-datasheet"]),
         claim("r1-meas-cap", s, "charge", "test-reference", 1.1000807, "Ah", "measured", "ctx-sev", ["ev-sev-c0"])],
        [ctx("ctx-ds", s, ds, "policy-severson"),
         ctx("ctx-ds-25", s, ds, "policy-severson", temperatureC=25),
         ctx("ctx-sev", s, "Severson 2019 cycling, charge policy 5.2C(58%)-4C, cycle 1", "policy-severson")],
        [ev_lecu(s), ev_sev(0, 48, "5.2C(58%)-4C", s)],
        [group("CG-capacity", s, "charge", "nominal", ["r1-nom-cap", "r1-meas-cap"], "policy-severson")],
        [SEV],
    )


SEV_P58 = [(0, 48, 1.1000807), (20, 68, 1.0973283), (25, 73, 1.0981549)]


def r002():
    s = "asset:a123-sev-policy-5.2C58-4C"
    m = "Severson 2019 cycling, charge policy 5.2C(58%)-4C, cycle 1"
    claims = [claim(f"sev-c{i}", s, "charge", "test-reference", q, "Ah", "measured", "ctx-sev-p58", [f"ev-sev-c{i}"])
              for i, _, q in SEV_P58]
    return bundle(
        [asset(s, "cell", None, [f"ev-sev-c{i}" for i, _, _ in SEV_P58])],
        claims,
        [ctx("ctx-sev-p58", s, m, "policy-severson")],
        [ev_sev(i, ch, "5.2C(58%)-4C", s) for i, ch, _ in SEV_P58],
        [group("CG-p58", s, "charge", "test-reference", [c["claimId"] for c in claims], "policy-severson")],
        [SEV],
    )


def r003():
    s = "asset:oxford-cell-group"
    spec = "manufacturer specification (as cited)"
    return bundle(
        [asset(s, "cell", None, ["ev-oxford-readme"])],
        [claim("ox-readme-nom", s, "charge", "nominal", 740, "mAh", "published", "ctx-spec-readme", ["ev-oxford-readme"]),
         claim("ox-herle-nom", s, "charge", "nominal", 740, "mAh", "published", "ctx-spec-herle", ["ev-herle-table1"]),
         claim("ox-c1-cap", s, "charge", "test-reference", 739.111, "mAh", "measured", "ctx-ox-1c", ["ev-ox-cell1-cyc0"])],
        [ctx("ctx-spec-readme", s, spec, "policy-spec"),
         ctx("ctx-spec-herle", s, spec, "policy-spec"),
         ctx("ctx-ox-1c", s, "1C discharge characterisation, char cycle 0", "policy-meas", cRate=1.0, temperatureC=40)],
        [ev_ox_readme(s), ev_herle(s), ev_ox_cell(1, s)],
        [group("CG-nominal", s, "charge", "nominal", ["ox-readme-nom", "ox-herle-nom"], "policy-spec"),
         group("CG-nominal-vs-measured", s, "charge", "nominal", ["ox-readme-nom", "ox-c1-cap"], "policy-meas")],
        [SPEC, MEAS],
    )


OX_CELLS = [(1, 739.111), (2, 734.819), (3, 735.12)]


def r004():
    s = "asset:oxford-cell-group"
    claims = [claim(f"ox-c{n}", s, "charge", "test-reference", q, "mAh", "measured", "ctx-ox-1c", [f"ev-ox-cell{n}-cyc0"])
              for n, q in OX_CELLS]
    return bundle(
        [asset(s, "cell", None, ["ev-oxford-readme"])],
        claims,
        [ctx("ctx-ox-1c", s, "1C discharge characterisation, char cycle 0", "policy-meas", cRate=1.0, temperatureC=40)],
        [ev_ox_readme(s)] + [ev_ox_cell(n, s) for n, _ in OX_CELLS],
        [group("CG-cells", s, "charge", "test-reference", [c["claimId"] for c in claims], "policy-meas")],
        [MEAS],
    )


def r005():
    s = "asset:oxford-cell-group"
    example = {"evidenceId": "ev-oxford-example", "type": "MeasurementRecord",
               "testId": "oxford-v1:ExampleDC_C1:ch:839", "subject": s,
               "method": "ExampleDC 2C constant-current charge", "source": "ExampleDC_C1.mat",
               "sourceLocator": "ExampleDC_C1.ch[839] (q)", "hash": SHA["oxford_example"],
               "appliesToSubject": s, "licenceNote": "ODbL 1.0 / DbCL 1.0"}
    return bundle(
        [asset(s, "cell", None, ["ev-oxford-readme"])],
        [claim("ox-c1-cap", s, "charge", "test-reference", 739.111, "mAh", "measured", "ctx-ox-1c", ["ev-ox-cell1-cyc0"]),
         claim("ox-example-charge", s, "charge", "test-reference", 345.193, "mAh", "measured", "ctx-ox-example", ["ev-oxford-example"])],
        [ctx("ctx-ox-1c", s, "1C discharge characterisation, char cycle 0", "policy-meas", cRate=1.0, temperatureC=40),
         ctx("ctx-ox-example", s, "ExampleDC 2C constant-current charge", "policy-meas", cRate=2.0, temperatureC=40)],
        [ev_ox_readme(s), ev_ox_cell(1, s), example],
        [group("CG-charge", s, "charge", "test-reference", ["ox-c1-cap", "ox-example-charge"], "policy-meas")],
        [MEAS],
    )


def r006():
    s = "asset:isu-g10c1"
    rd = "dataset readme (cell specification)"
    return bundle(
        [asset(s, "cell", None, ["ev-isu-readme"])],
        [claim("isu-rated-cap", s, "charge", "rated", 250, "mAh", "published", "ctx-isu-readme", ["ev-isu-readme"]),
         claim("isu-volt-upper", s, "voltage", "limit", 4.2, "V", "published", "ctx-isu-readme", ["ev-isu-readme"]),
         claim("isu-volt-lower", s, "voltage", "limit", 3.0, "V", "published", "ctx-isu-readme", ["ev-isu-readme"]),
         claim("isu-g10c1-cap", s, "charge", "test-reference", 0.2827, "Ah", "measured", "ctx-isu-rpt", ["ev-isu-g10c1"])],
        [ctx("ctx-isu-readme", s, rd, "policy-meas"),
         ctx("ctx-isu-rpt", s, "RPT C/5 CC discharge, week 0", "policy-meas", cRate=0.2, temperatureC=30)],
        [ev_isu_readme(s), ev_isu_cell("G10C1", s)],
        [group("CG-rated-vs-measured", s, "charge", "rated", ["isu-rated-cap", "isu-g10c1-cap"], "policy-meas")],
        [MEAS],
    )


ISU_CELLS = [("G10C1", 0.2827), ("G10C2", 0.285), ("G10C3", 0.2848)]


def r007():
    s = "asset:isu-group10-cells"
    claims = [claim(f"isu-{c.lower()}-cap", s, "charge", "test-reference", q, "Ah", "measured", "ctx-isu-rpt", [f"ev-isu-{c.lower()}"])
              for c, q in ISU_CELLS]
    return bundle(
        [asset(s, "cell", None, ["ev-isu-readme"])],
        claims,
        [ctx("ctx-isu-rpt", s, "RPT C/5 CC discharge, week 0", "policy-meas", cRate=0.2, temperatureC=30)],
        [ev_isu_readme(s)] + [ev_isu_cell(c, s) for c, _ in ISU_CELLS],
        [group("CG-group10", s, "charge", "test-reference", [c["claimId"] for c in claims], "policy-meas")],
        [MEAS],
    )


def r008():
    st, mod = "asset:byd-hvs-5.1", "asset:byd-hvs-module"
    derivation = {"evidenceId": "ev-byd-derivation", "type": "DerivationRecord",
                  "formula": "E_stack_usable = 2 * E_module_usable (HVS 5.1 = 2 x HVS module)",
                  "inputs": ["byd-module-usable-energy"], "units": ["kWh"],
                  "sourceLocator": "derived from datasheet p.2 module parameters", "appliesToSubject": st}
    return bundle(
        [asset(st, "stack", None, ["ev-byd-datasheet"]), asset(mod, "module", st, ["ev-byd-datasheet"])],
        [claim("byd-stack-usable-energy", st, "energy", "usable", 5.12, "kWh", "published", "ctx-byd-energy", ["ev-byd-datasheet"]),
         claim("byd-stack-usable-energy-derived", st, "energy", "usable", 5.12, "kWh", "derived", "ctx-byd-derived", ["ev-byd-derivation"]),
         claim("byd-module-usable-energy", mod, "energy", "usable", 2.56, "kWh", "published", "ctx-byd-module", ["ev-byd-module-datasheet"]),
         claim("byd-stack-nominal-voltage", st, "voltage", "nominal", 204.8, "V", "published", "ctx-byd-general", ["ev-byd-datasheet"])],
        [ctx("ctx-byd-energy", st, "datasheet", "policy-byd-energy", temperatureC=25, cRate=0.2, socWindow="100%DOD"),
         ctx("ctx-byd-derived", st, "derived: 2 x module usable energy", "policy-byd-energy"),
         ctx("ctx-byd-module", mod, "datasheet", "policy-general"),
         ctx("ctx-byd-general", st, "datasheet", "policy-general")],
        [ev_byd("ev-byd-datasheet", st, "p.2, table: technical parameters"),
         ev_byd("ev-byd-module-datasheet", mod, "p.2, module HVS parameters"), derivation],
        [group("CG-stack-energy", st, "energy", "usable", ["byd-stack-usable-energy", "byd-stack-usable-energy-derived"], "policy-byd-energy")],
        [BYD_ENERGY, GENERAL],
    )


def r009():
    s = "asset:a123-sev-batch-2018-02-20"
    return bundle(
        [asset(s, "cell", None, ["ev-sev-c0", "ev-sev-c34"])],
        [claim("sev-c0", s, "charge", "test-reference", 1.1000807, "Ah", "measured", "ctx-sev-p58", ["ev-sev-c0"]),
         claim("sev-c34", s, "charge", "test-reference", 1.0663866, "Ah", "measured", "ctx-sev-p26", ["ev-sev-c34"])],
        [ctx("ctx-sev-p58", s, "Severson 2019 cycling, charge policy 5.2C(58%)-4C, cycle 1", "policy-severson"),
         ctx("ctx-sev-p26", s, "Severson 2019 cycling, charge policy 5.6C(26%)-4.5C-newstructure, cycle 1", "policy-severson")],
        [ev_sev(0, 48, "5.2C(58%)-4C", s), ev_sev(34, 82, "5.6C(26%)-4.5C-newstructure", s)],
        [group("CG-batch", s, "charge", "test-reference", ["sev-c0", "sev-c34"], "policy-severson")],
        [SEV],
    )


def r010():
    s = "asset:oxford-cell-group"
    return bundle(
        [asset(s, "cell", None, ["ev-oxford-readme"])],
        [claim("ox-readme-nom", s, "charge", "nominal", 740, "mAh", "published", "ctx-spec", ["ev-oxford-readme"]),
         claim("ox-c1-cap-qualified", s, "charge", "test-reference", 739.111, "mAh", "measured", "ctx-ox-1c",
               ["ev-ox-cell1-cyc0"], use="quality-qualified")],
        [ctx("ctx-spec", s, "manufacturer specification (as cited)", "policy-spec"),
         ctx("ctx-ox-1c", s, "1C discharge characterisation, char cycle 0", "policy-meas", cRate=1.0, temperatureC=40)],
        [ev_ox_readme(s), ev_ox_cell(1, s)],
        [],
        [SPEC, MEAS],
    )


REAL = {
    # case: (builder, split, familyId)
    "R-001": (r001, "test", "a123-severson"),
    "R-002": (r002, "test", "a123-severson"),
    "R-003": (r003, "dev", "oxford-real"),
    "R-004": (r004, "dev", "oxford-real"),
    "R-005": (r005, "dev", "oxford-real"),
    "R-006": (r006, "dev", "isu-real"),
    "R-007": (r007, "dev", "isu-real"),
    "R-008": (r008, "test", "byd-real"),
    "R-009": (r009, "test", "a123-severson"),
    "R-010": (r010, "dev", "oxford-real"),
}

# --- A3c mutation operators (input edits only) -------------------------------------


def _claim(b, cid):
    return next(c for c in b["claims"] if c["claimId"] == cid)


def _ctx(b, cid):
    return next(c for c in b["contexts"] if c["contextId"] == cid)


def _fork_context(b, claim_id, new_id, **changes):
    """Give one claim its own copy of its context, then edit the copy."""
    c = _claim(b, claim_id)
    new = copy.deepcopy(_ctx(b, c["contextId"]))
    new["contextId"] = new_id
    for k, v in changes.items():
        if v is None:
            new.pop(k, None)
        else:
            new[k] = v
    b["contexts"].append(new)
    c["contextId"] = new_id


def m_delete_field(cid, field):
    def op(b):
        _claim(b, cid).pop(field)
    return op


def m_duplicate_claim(cid):
    def op(b):
        b["claims"].append(copy.deepcopy(_claim(b, cid)))
    return op


def m_set(cid, **changes):
    def op(b):
        c = _claim(b, cid)
        for k, v in changes.items():
            c[k] = v
            if k == "rawUnitText":
                c["unitIri"] = UNIT_IRI[v]
    return op


def m_fork_context(cid, new_id, **changes):
    def op(b):
        _fork_context(b, cid, new_id, **changes)
    return op


def m_set_asset(aid, **changes):
    def op(b):
        next(a for a in b["assets"] if a["assetId"] == aid).update(changes)
    return op


def m_add_claim_to_group(src_cid, new_cid, gid, ctx_id=None, ctx_changes=None, **changes):
    def op(b):
        new = copy.deepcopy(_claim(b, src_cid))
        new["claimId"] = new_cid
        new.update(changes)
        b["claims"].append(new)
        next(g for g in b["comparison_groups"] if g["groupId"] == gid)["claimIds"].append(new_cid)
        if ctx_id:
            _fork_context(b, new_cid, ctx_id, **(ctx_changes or {}))
    return op


# case: (base, split, operator code, stratum, op)
MUTANTS = {
    # dev (bases: oxford-real, isu-real)
    "MD-01": ("R-003", "dev", "M01", "F1", m_delete_field("ox-herle-nom", "sourceEvidence")),
    "MD-02": ("R-006", "dev", "M02", "F1", m_duplicate_claim("isu-volt-upper")),
    "MD-03": ("R-007", "dev", "M03", "F1", m_set("isu-g10c2-cap", assertionType="estimated")),
    "MD-04": ("R-004", "dev", "M04", "F2", m_set("ox-c1", rawUnitText="Wh")),
    "MD-05": ("R-006", "dev", "M07", "F3", m_set("isu-volt-upper", subject="asset:isu-missing")),
    "MD-06": ("R-006", "dev", "M08", "F3", m_set_asset("asset:isu-g10c1", level="rack")),
    "MD-07": ("R-003", "dev", "M11", "F4", m_set("ox-readme-nom", assertionType="measured")),
    "MD-08": ("R-004", "dev", "M15", "F5", m_fork_context("ox-c3", "ctx-ox-1c-50c", temperatureC=50)),
    "MD-09": ("R-007", "dev", "M16", "F5", m_fork_context("isu-g10c3-cap", "ctx-isu-rpt-norate", cRate=None)),
    "MD-10": ("R-004", "dev", "M19", "F6", m_set("ox-c2", rawValue=771.56)),
    "MD-11": ("R-007", "dev", "C01", "control", m_set("isu-g10c2-cap", rawValue=0.2855)),
    "MD-12": ("R-004", "dev", "E01", "boundary", m_set("ox-c2", rawValue=724.32878)),
    "MD-13": ("R-004", "dev", "E03a", "boundary", m_fork_context("ox-c3", "ctx-ox-1c-42c", temperatureC=42.0)),
    "MD-14": ("R-004", "dev", "E03b", "boundary", m_fork_context("ox-c3", "ctx-ox-1c-42p1c", temperatureC=42.1)),
    # test (bases: a123-severson, byd-real)
    "MT-01": ("R-002", "test", "M01", "F1", m_delete_field("sev-c25", "contextId")),
    "MT-02": ("R-002", "test", "M04", "F2", m_set("sev-c20", rawUnitText="Wh")),
    "MT-03": ("R-001", "test", "M05", "F2", m_set("r1-nom-volt", quantityDefinition="measured")),
    "MT-04": ("R-002", "test", "M06", "F2", m_set("sev-c25", rawValue="approx. 1.1")),
    "MT-05": ("R-008", "test", "M09", "F3", m_set_asset("asset:byd-hvs-5.1", partOf="asset:byd-hvs-module")),
    "MT-06": ("R-008", "test", "M10", "F3", m_set("byd-stack-nominal-voltage", sourceEvidence=["ev-byd-module-datasheet"])),
    "MT-07": ("R-001", "test", "M12", "F4", m_set("r1-meas-cap", assertionType="published")),
    "MT-08": ("R-002", "test", "M13", "F4", m_set("sev-c0", claimUse="quality-qualified")),
    "MT-09": ("R-008", "test", "M14", "F4", m_set("byd-stack-usable-energy-derived", sourceEvidence=["ev-byd-datasheet"])),
    "MT-10": ("R-002", "test", "M17", "F5", m_fork_context("sev-c20", "ctx-other-lab", method="independent lab test, 1C discharge")),
    "MT-11": ("R-002", "test", "M18", "F5", m_set("sev-c25", quantityDefinition="rated")),
    "MT-12": ("R-002", "test", "M19", "F6", m_set("sev-c20", rawValue=1.0424619)),
    "MT-13": ("R-002", "test", "M20", "F6", m_add_claim_to_group("sev-c0", "sev-c0-dup", "CG-p58", rawValue=1.15)),
    "MT-14": ("R-002", "test", "C01", "control", m_set("sev-c20", rawValue=1.098)),
    "MT-15": ("R-002", "test", "C02", "control", m_set("sev-c25", rawValue=1098.1549, rawUnitText="mAh")),
    "MT-16": ("R-002", "test", "E02", "boundary", m_set("sev-c20", rawValue=1.078079)),
    "MT-17": ("R-008", "test", "E04a", "boundary",
              m_add_claim_to_group("byd-stack-usable-energy", "byd-stack-usable-energy-b", "CG-stack-energy",
                                   ctx_id="ctx-byd-energy-b", ctx_changes={"cRate": 0.25})),
    "MT-18": ("R-008", "test", "E04b", "boundary",
              m_add_claim_to_group("byd-stack-usable-energy", "byd-stack-usable-energy-b", "CG-stack-energy",
                                   ctx_id="ctx-byd-energy-b", ctx_changes={"cRate": 0.26})),
}


def write_case(case_id, split, b, meta):
    out = CASES / split / case_id
    if out.exists():
        shutil.rmtree(out)
    (out / "input").mkdir(parents=True)
    (out / "labels").mkdir()
    for name, data in b.items():
        (out / "input" / f"{name}.json").write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    manifest = {"bundleId": case_id, "profileVersion": "bev-1.0.0", "ontologyPins": PINS,
                "notes": "A3 bundle; labels are outside input/."}
    (out / "input" / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (out / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main() -> None:
    real = {}
    for case_id, (build, split, family) in REAL.items():
        real[case_id] = build()
        write_case(case_id, split, copy.deepcopy(real[case_id]), {
            "caseId": case_id, "bundleId": case_id, "origin": "real", "stratum": "real-source", "split": split,
            "familyId": family, "baseCase": None, "operator": None,
            "labeler": "claude-ai-author", "independentReview": False})
    for case_id, (base, split, code, stratum, op) in MUTANTS.items():
        _, base_split, family = REAL[base]
        assert base_split == split, (case_id, base)  # mutants stay in their base family's split
        b = copy.deepcopy(real[base])
        op(b)
        write_case(case_id, split, b, {
            "caseId": case_id, "bundleId": case_id, "origin": "synthetic-mutation", "stratum": stratum, "split": split,
            "familyId": family, "baseCase": base, "operator": code,
            "labeler": "claude-ai-author", "independentReview": False})
    print(f"wrote {len(REAL)} real + {len(MUTANTS)} mutant bundles under {CASES}")


if __name__ == "__main__":
    main()
