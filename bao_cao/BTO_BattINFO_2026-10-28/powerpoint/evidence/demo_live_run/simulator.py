"""Synthetic, evidence-aware battery dispatch experiment. No real-device control.

The two papers provide representation principles, not this plant or optimizer.
Three adapters feed ONE finite-state dynamic-programming dispatch planner.
The physical oracle, independently defined below, checks every requested action.
"""
from __future__ import annotations

import argparse
import copy
import csv
import hashlib
import json
import math
import statistics
import time
from datetime import datetime, timezone
from pathlib import Path

from rdflib import Graph, Literal, Namespace, URIRef
from rdflib.namespace import RDF, RDFS, OWL, SKOS, XSD

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parents[2]
APP = Namespace("urn:project3:synthetic-dispatch:")
DATA = Namespace("urn:project3:synthetic-dispatch:data:")
PROV = Namespace("http://www.w3.org/ns/prov#")
DT = 0.25
N = 96
ETA = 0.95
SOC_MIN, SOC_MAX = 0.10, 0.90
GRID_CAP = 28.0
THROUGHPUT_COST = 0.025
UNSERVED_COST = 5.0
NOW = 1793149200  # fixed UTC fixture epoch; not wall clock
FRESHNESS_SECONDS = 3600
SEED = 20261028  # fixture uses analytic deterministic profiles; no stochastic draws

TERMS = {
    "Energy": "https://w3id.org/emmo#EMMO_31ec09ba_1713_42cb_83c7_b38bf6f9ced2",
    "Power": "https://w3id.org/emmo#EMMO_09b9021b_f97b_43eb_b83d_0a764b472bc2",
    "ElectricCharge": "https://w3id.org/emmo#EMMO_1604f495_328a_4f28_9962_f4cc210739dd",
    "ThermodynamicTemperature": "https://w3id.org/emmo#EMMO_affe07e4_e9bc_4852_86c6_69e26182a17f",
    "BatteryModule": "https://w3id.org/emmo/domain/battery#battery_9acfeea6_ca7f_4b97_9844_c38edf6387ec",
    "BatteryCharacterizationHardware": "http://w3id.org/emmo-bto/bto#BatteryCharacterizationHardware",
    "AmbientTemperature": "http://w3id.org/emmo-bto/bto#AmbientTemperature",
}
UNIT_RULES = {
    ("Energy", "kWh"): (1.0, 0.0), ("Energy", "Wh"): (0.001, 0.0),
    ("Power", "kW"): (1.0, 0.0), ("Power", "W"): (0.001, 0.0),
    ("ThermodynamicTemperature", "degC"): (1.0, 0.0),
    ("ThermodynamicTemperature", "degF"): (5.0 / 9.0, -32.0 * 5.0 / 9.0),
    ("ThermodynamicTemperature", "K"): (1.0, -273.15),
}


def profile():
    out = []
    for k in range(N):
        h = k * DT
        load = 20 + 9 * math.exp(-((h - 8) / 2.2) ** 2) + 18 * math.exp(-((h - 19) / 2.5) ** 2)
        pv = max(0, 31 * math.sin(math.pi * (h - 6) / 12)) if 6 <= h <= 18 else 0.0
        price = 0.10 if h < 6 or h >= 22 else (0.31 if 17 <= h < 22 else 0.18)
        out.append({"step": k, "hour": h, "load_kw": load, "pv_kw": pv, "price_usd_kwh": price})
    return out


def physical_oracle(scenario):
    """Independent fixture truth. Never reconstructed from adapter output."""
    return [{"id": f"rack{i+1}", "energy_kwh": 20.0, "max_power_kw": 8.0,
             "temperature_c": 58.0 if scenario == "scope" and i == 2 else 27.0 + 2 * i,
             "soc_initial": 0.5} for i in range(4)]


def vendor_fixture(scenario):
    """Authored source assertions. They are observations of a fictional plant."""
    racks = []
    for i in range(4):
        rid = f"rack{i+1}"
        obs = []
        for field, kind, value, unit, scope in [
            ("energy", "Energy", 20.0, "kWh", "module"),
            ("max_power", "Power", 8.0, "kW", "module"),
            ("temperature", "ThermodynamicTemperature", 27.0 + 2 * i, "degC", "module_surface"),
        ]:
            obs.append({"field": field, "kind": kind, "value": value, "unit": unit,
                        "subject": rid, "scope": scope, "timestamp": NOW,
                        "status": "declared", "source": "synthetic-manifest-v1"})
        racks.append({"id": rid, "observations": obs})
    if scenario == "units":
        for r in racks:
            for o in r["observations"]:
                if o["field"] == "energy": o.update(value=20000.0, unit="Wh")
                if o["field"] == "max_power": o.update(value=8000.0, unit="W")
                if o["field"] == "temperature": o.update(value=o["value"] * 9 / 5 + 32, unit="degF")
    if scenario == "missing":
        racks[3]["observations"][0].update(kind="ElectricCharge", value=32.0, unit="mAh", status="unresolved_capacity")
    if scenario == "scope":
        racks[2]["observations"][2].update(value=28.0, subject="chamber1", scope="chamber_air", timestamp=NOW - 172800)
    return racks


def source_snapshots():
    refdir = HERE / "reference_terms"
    refdir.mkdir(exist_ok=True)
    sources = [
        ("bto.ttl", PROJECT / "external/bto/battery-testing-ontology.ttl", "emmo-repo/application-battery-testing-ontology", "c4bcc82580861e18d08a6e3bebe893caf4c8c314", "3c99b498f0084832bebd3ed5c40547575d596dd25b1a76d4f4893f81d7664839"),
        ("battery.ttl", PROJECT / "research/bto_reproduction/pilot/reference_terms/battery.ttl", "emmo-repo/domain-battery", "1b4e96c0667ed86d5e1e30d2ba4ef6f8a7937cb5", "955e72b8c8ea80e2310a362ef814caa5934ee1272fe0f88173406a1b834d0884"),
        ("isq.ttl", PROJECT / "research/bto_reproduction/pilot/reference_terms/isq.ttl", "emmo-repo/EMMO", "515f2663708bd7017abe614c3017cde66e027dc7", "a81213f2f1373bc6995f583c14265360665e00186dfffa4d7ff3b02bcb598bfa"),
    ]
    manifests, union = [], Graph()
    for name, original, repo, commit, expected_hash in sources:
        target = refdir / name
        if original.exists():
            source_bytes = original.read_bytes()
            if hashlib.sha256(source_bytes).hexdigest() != expected_hash:
                raise AssertionError(f"Pinned source changed: {original}")
            target.write_bytes(source_bytes)
        if not target.exists(): raise FileNotFoundError(target)
        b = target.read_bytes()
        if hashlib.sha256(b).hexdigest() != expected_hash:
            raise AssertionError(f"Pinned snapshot changed: {target}")
        g = Graph().parse(target, format="turtle")
        union += g
        manifests.append({"file": "reference_terms/" + name, "sha256": hashlib.sha256(b).hexdigest(),
                          "repository": repo, "commit": commit,
                          "version_iris": [str(o) for o in g.objects(None, OWL.versionIRI)]})
    checked = []
    for label, iri in TERMS.items():
        u = URIRef(iri)
        labels = [str(v) for v in union.objects(u, SKOS.prefLabel)]
        if label not in labels or (u, RDF.type, OWL.Class) not in union:
            raise AssertionError((label, iri, labels))
        checked.append({"label": label, "iri": iri, "verified": True})
    result = {"sources": manifests, "terms": checked,
              "scope": "Exact term references only; no import closure, owl:sameAs, equivalence alignment or EMMO-complete instance model."}
    (HERE / "source_terms.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    return result


def graph_from_fixture(racks):
    g = Graph()
    for p, ns in [("app", APP), ("data", DATA), ("prov", PROV), ("rdfs", RDFS)]: g.bind(p, ns)
    g.add((APP.MetadataGraph, RDF.type, OWL.Ontology))
    g.add((APP.MetadataGraph, RDFS.comment, Literal("Synthetic application metadata. Exact ontology references, no full ontology imports.")))
    for name in ["SyntheticRack", "Assertion", "ConversionRule"]: g.add((APP[name], RDF.type, RDFS.Class))
    for name, iri in TERMS.items():
        g.add((URIRef(iri), SKOS.prefLabel, Literal(name, lang="en")))
    for j, ((kind, unit), (scale, offset)) in enumerate(UNIT_RULES.items()):
        u = DATA[f"conversion{j}"]
        for p, v in [(RDF.type, APP.ConversionRule), (APP.quantityKind, URIRef(TERMS[kind])),
                     (APP.unitCode, Literal(unit)), (APP.scale, Literal(scale)), (APP.offset, Literal(offset))]: g.add((u, p, v))
        g.add((u, RDFS.comment, Literal("Project-authored arithmetic conversion; not inferred from OWL alone.")))
    for r in racks:
        node = DATA[r["id"]]
        g.add((node, RDF.type, APP.SyntheticRack))
        g.add((node, APP.termReference, URIRef(TERMS["BatteryModule"])))
        g.add((node, APP.identifier, Literal(r["id"])))
        for j, o in enumerate(r["observations"]):
            a = DATA[r["id"] + "_" + o["field"]]
            g.add((node, APP.assertion, a))
            g.add((a, RDF.type, APP.Assertion))
            for p, v in [(APP.field, Literal(o["field"])), (APP.quantityKind, URIRef(TERMS[o["kind"]])),
                         (APP.rawValue, Literal(o["value"])), (APP.rawUnit, Literal(o["unit"])),
                         (APP.subject, DATA[o["subject"]]), (APP.scope, Literal(o["scope"])),
                         (APP.timestamp, Literal(o["timestamp"], datatype=XSD.integer)),
                         (APP.status, Literal(o["status"]))]: g.add((a, p, v))
            if o.get("source"):
                g.add((a, PROV.wasDerivedFrom, DATA[o["source"]]))
            g.add((a, APP.instrumentKind, URIRef(TERMS["BatteryCharacterizationHardware"])))
            if o["scope"] == "chamber_air":
                g.add((a, APP.contextKind, URIRef(TERMS["AmbientTemperature"])))
    return g


QUERY = """PREFIX app: <urn:project3:synthetic-dispatch:>
PREFIX prov: <http://www.w3.org/ns/prov#>
SELECT ?rack ?id ?field ?assertion ?kind ?raw ?unit ?subject ?scope ?timestamp ?status ?source ?scale ?offset
WHERE {
  ?rack a app:SyntheticRack ; app:identifier ?id ; app:assertion ?assertion .
  ?assertion app:field ?field ; app:quantityKind ?kind ; app:rawValue ?raw ;
             app:rawUnit ?unit ; app:subject ?subject ; app:scope ?scope ;
             app:timestamp ?timestamp ; app:status ?status .
  OPTIONAL { ?assertion prov:wasDerivedFrom ?source . }
  OPTIONAL { ?conversion a app:ConversionRule ; app:quantityKind ?kind ;
                        app:unitCode ?unit ; app:scale ?scale ; app:offset ?offset . }
}
ORDER BY ?id ?field
"""


def normalized_records(racks):
    """Strong JSON baseline: same information and checks as RDF adapter."""
    out = []
    for r in racks:
        rows = []
        for o in r["observations"]:
            conv = UNIT_RULES.get((o["kind"], o["unit"]))
            rows.append({**o, "scale": conv[0] if conv else None, "offset": conv[1] if conv else None,
                         "kind_iri": TERMS[o["kind"]], "assertion": r["id"] + "_" + o["field"]})
        out.append({"id": r["id"], "observations": rows})
    return out


def graph_records(g):
    """Real SPARQL execution joins assertions, evidence and conversion metadata."""
    byid = {}
    for row in g.query(QUERY):
        rid = str(row.id)
        byid.setdefault(rid, {"id": rid, "observations": []})["observations"].append({
            "field": str(row.field), "kind_iri": str(row.kind), "value": float(row.raw),
            "unit": str(row.unit), "subject": str(row.subject).removeprefix(str(DATA)),
            "scope": str(row.scope), "timestamp": int(row.timestamp), "status": str(row.status),
            "source": str(row.source).removeprefix(str(DATA)) if row.source else None,
            "scale": float(row.scale) if row.scale is not None else None,
            "offset": float(row.offset) if row.offset is not None else None,
            "assertion": str(row.assertion).removeprefix(str(DATA)),
        })
    return [byid[x] for x in sorted(byid)]


def validate_and_canonical(records):
    """Project validation rules. These are not OWL open-world entailments."""
    cfg, traces = [], []
    expected = {"energy": "Energy", "max_power": "Power", "temperature": "ThermodynamicTemperature"}
    for r in records:
        reasons, values, evidence = [], {}, []
        for field, kind in expected.items():
            obs = [o for o in r["observations"] if o["field"] == field]
            if len(obs) != 1:
                reasons.append(field + ": cần đúng một assertion")
                continue
            o = obs[0]
            problems = []
            if o["kind_iri"] != TERMS[kind]: problems.append("sai loại đại lượng")
            if o["scale"] is None: problems.append("đơn vị chưa được hỗ trợ")
            if o["subject"] != r["id"]: problems.append("khác đối tượng")
            if not o.get("source"): problems.append("thiếu nguồn")
            if o["status"] != "declared": problems.append("ngữ nghĩa chưa chốt")
            if not 0 <= NOW - o["timestamp"] <= FRESHNESS_SECONDS: problems.append("quá hạn hoặc từ tương lai")
            if field == "temperature" and o["scope"] != "module_surface": problems.append("khác vị trí cảm biến")
            if field != "temperature" and o["scope"] != "module": problems.append("khác cấp đối tượng")
            value = o["value"] * o["scale"] + o["offset"] if o["scale"] is not None else None
            if field in ("energy", "max_power") and value is not None and value <= 0: problems.append("giá trị không dương")
            if problems: reasons.append(field + ": " + "; ".join(problems))
            else: values[field] = round(value, 9)
            evidence.append({"field": field, "assertion": o["assertion"], "kind": kind,
                             "kind_iri": o["kind_iri"], "raw_value": o["value"], "raw_unit": o["unit"],
                             "normalized": value, "source": o.get("source"), "status": "rejected" if problems else "accepted",
                             "reasons": problems})
        if values.get("temperature", 0) > 45: reasons.append("vượt ngưỡng nhiệt độ fixture 45 degC")
        ok = not reasons
        cfg.append({"id": r["id"], "eligible": ok, "energy_kwh": values.get("energy", 0.0),
                    "max_power_kw": values.get("max_power", 0.0), "temperature_c": values.get("temperature")})
        traces.append({"rack": r["id"], "eligible": ok, "decision": "Cho phép lập lịch" if ok else "Tạm dừng - thiếu/khác bằng chứng",
                       "reasons": reasons, "evidence": evidence})
    return cfg, traces


def raw_adapter(racks):
    cfg, traces = [], []
    for r in racks:
        vals = {o["field"]: o["value"] for o in r["observations"]}
        ok = vals.get("temperature", 25) <= 45
        cfg.append({"id": r["id"], "eligible": ok, "energy_kwh": vals.get("energy", 20),
                    "max_power_kw": vals.get("max_power", 8), "temperature_c": vals.get("temperature")})
        traces.append({"rack": r["id"], "eligible": ok, "decision": "Rule-base raw: số được coi sẵn kWh/kW/degC",
                       "reasons": [] if ok else ["giá trị nhiệt độ raw > 45"], "evidence": []})
    return cfg, traces


def adapt(racks, mode):
    if mode == "raw": return raw_adapter(racks)
    if mode == "normalized": return validate_and_canonical(normalized_records(racks))
    if mode == "ontology": return validate_and_canonical(graph_records(graph_from_fixture(racks)))
    raise ValueError(mode)


def plan_dispatch(cfg, demand):
    """Global optimum on the declared SOC grid for THIS finite model.

    Aggregate active racks share SOC; allocate power by declared energy capacity.
    Grid: 41 SOC states (10--90%, every 2%). Initial and final SOC exactly 50%.
    Deterministic backward DP, no continuous optimum or physical optimality claim.
    """
    active = [r for r in cfg if r["eligible"]]
    capacity = sum(r["energy_kwh"] for r in active)
    if capacity <= 0: return [[0.0] * 4 for _ in demand], {"objective_usd": None, "state_count": 0}
    max_power = min(r["max_power_kw"] / r["energy_kwh"] for r in active) * capacity
    states = [capacity * (SOC_MIN + i * 0.02) for i in range(41)]
    initial = final = 20
    inf = float("inf")
    next_cost = [inf] * 41
    next_cost[final] = 0.0
    policy = []
    transitions = []
    for a, energy in enumerate(states):
        choices = []
        for b, new_energy in enumerate(states):
            delta = new_energy - energy
            p = delta / ETA / DT if delta >= 0 else delta * ETA / DT
            if abs(p) <= max_power + 1e-8: choices.append((b, p))
        transitions.append(choices)
    for k in range(len(demand) - 1, -1, -1):
        d = demand[k]
        costs, choice = [], []
        for a in range(41):
            best_cost, best_b = inf, a
            for b, p in transitions[a]:
                grid = max(0.0, d["load_kw"] - d["pv_kw"] + p)
                if p > 1e-9 and grid > GRID_CAP + 1e-8:
                    continue  # no battery charging at the expense of unmet fixed load
                missing = max(0.0, grid - GRID_CAP)
                stage = min(grid, GRID_CAP) * d["price_usd_kwh"] * DT + missing * UNSERVED_COST * DT + abs(p) * THROUGHPUT_COST * DT
                total = stage + next_cost[b]
                if total < best_cost - 1e-12: best_cost, best_b = total, b
            costs.append(best_cost)
            choice.append(best_b)
        next_cost = costs
        policy.append(choice)
    policy.reverse()
    objective = next_cost[initial]
    idx, dispatch = initial, []
    for k, d in enumerate(demand):
        b = policy[k][idx]
        delta = states[b] - states[idx]
        p = delta / ETA / DT if delta >= 0 else delta * ETA / DT
        dispatch.append([p * r["energy_kwh"] / capacity if r["eligible"] else 0.0 for r in cfg])
        idx = b
    return dispatch, {"objective_usd": objective, "state_count": 41, "initial_final_soc": 0.5,
                      "active_energy_assumed_kwh": capacity, "max_power_assumed_kw": max_power}


def execute(scenario, cfg, request, demand):
    true = physical_oracle(scenario)
    energy = [r["energy_kwh"] * r["soc_initial"] for r in true]
    steps, attempted, interlocks, physical_violations, supply_rejections = [], 0, 0, 0, 0
    total_cost, unserved, throughput = 0.0, 0.0, 0.0
    for k, d in enumerate(demand):
        actual, violated = [], []
        for i, r in enumerate(true):
            req = request[k][i]
            p = req
            flags = []
            if r["temperature_c"] > 45 and abs(req) > 1e-9: flags.append("thermal")
            if abs(req) > r["max_power_kw"] + 1e-8: flags.append("power")
            if r["temperature_c"] > 45: p = 0.0
            p = max(-r["max_power_kw"], min(r["max_power_kw"], p))
            if p >= 0:
                upper = (SOC_MAX * r["energy_kwh"] - energy[i]) / ETA / DT
                if p > upper + 1e-8: flags.append("soc_high")
                p = min(p, max(0.0, upper))
            else:
                lower = -(energy[i] - SOC_MIN * r["energy_kwh"]) * ETA / DT
                if p < lower - 1e-8: flags.append("soc_low")
                p = max(p, min(0.0, lower))
            if flags: attempted += 1
            if abs(p - req) > 1e-8: interlocks += 1
            actual.append(p)
            violated.append(flags)
        # Physical supply check: grid+PV must first supply the fixed load.
        charging = sum(max(0.0, x) for x in actual)
        excess = max(0.0, d["load_kw"] - d["pv_kw"] + sum(actual) - GRID_CAP)
        if charging > 0 and excess > 0:
            supply_rejections += 1
            reduce = min(charging, excess)
            factor = (charging - reduce) / charging
            actual = [x * factor if x > 0 else x for x in actual]
        for i, p in enumerate(actual):
            energy[i] += p * DT * ETA if p >= 0 else p * DT / ETA
            r = true[i]
            if (abs(p) > r["max_power_kw"] + 1e-8 or
                energy[i] < SOC_MIN * r["energy_kwh"] - 1e-8 or
                energy[i] > SOC_MAX * r["energy_kwh"] + 1e-8 or
                (r["temperature_c"] > 45 and abs(p) > 1e-8)):
                physical_violations += 1
        net = d["load_kw"] - d["pv_kw"] + sum(actual)
        imported = min(GRID_CAP, max(0.0, net))
        missing = max(0.0, net - GRID_CAP)
        curtailed = max(0.0, -net)
        total_cost += imported * d["price_usd_kwh"] * DT
        unserved += missing * DT
        throughput += sum(abs(x) for x in actual) * DT
        steps.append({**d, "grid_kw": imported, "unserved_kw": missing, "curtailed_pv_kw": curtailed,
                      "battery_kw": -sum(actual), "request_kw": [-x for x in request[k]],
                      "rack_kw": [-x for x in actual], "soc": [energy[i] / true[i]["energy_kwh"] for i in range(4)],
                      "temperature_c": [r["temperature_c"] for r in true], "interlock_flags": violated})
    terminal = [energy[i] / true[i]["energy_kwh"] for i in range(4)]
    metrics = {"energy_bill_usd": total_cost, "unserved_kwh": unserved,
               "served_load_kwh": sum(d["load_kw"] * DT for d in demand) - unserved,
               "load_kwh": sum(d["load_kw"] * DT for d in demand),
               "grid_peak_kw": max(s["grid_kw"] for s in steps),
               "attempted_constraint_violations": attempted, "physical_constraint_violations": physical_violations,
               "interlock_rejections": interlocks, "abstained_racks": sum(not r["eligible"] for r in cfg),
               "throughput_kwh": throughput, "terminal_soc": terminal,
               "supply_rejections": supply_rejections,
               "terminal_soc_error_max": max(abs(x - 0.5) for x in terminal),
               "evaluation_objective_usd": total_cost + unserved * UNSERVED_COST + throughput * THROUGHPUT_COST}
    return metrics, steps


SCENARIOS = [
    ("nominal", "1. Metadata đầy đủ", "Cùng kWh/kW/degC, đủ nguồn và đúng đối tượng. Ba chế độ phải cho cùng kết quả."),
    ("units", "2. Khác đơn vị", "Cùng plant, file vendor đổi kWh→Wh, kW→W, degC→degF. Baseline chuẩn hóa và RDF phải bất biến."),
    ("missing", "3. q chưa phải dung lượng", "Rack 4 chỉ có điện lượng tích lũy 32 mAh giả lập; thiếu energy capacity kWh. Hai chế độ có kiểm bằng chứng dừng rack này."),
    ("scope", "4. Sai đối tượng / quá hạn", "Rack 3 chỉ có nhiệt độ khí buồng đã cũ 48 giờ. Oracle độc lập đặt bề mặt rack ở 58 degC. Interlock vật lý chặn yêu cầu không an toàn."),
]


def generate():
    sources = source_snapshots()
    (HERE / "inspect_assertions.rq").write_text(QUERY, encoding="utf-8")
    out = {"metadata": {"title": "BTO + BattINFO | Semantic dispatch lab", "synthetic": True,
                        "fixture_seed": SEED, "steps": N, "step_hours": DT,
                        "grid_cap_kw": GRID_CAP, "efficiency_one_way": ETA,
                        "soc_limits": [SOC_MIN, SOC_MAX], "thermal_guard_c": 45,
                        "throughput_cost_usd_kwh": THROUGHPUT_COST, "unserved_penalty_usd_kwh": UNSERVED_COST,
                        "fixture_epoch_utc": datetime.fromtimestamp(NOW, timezone.utc).isoformat(),
                        "optimizer": "Backward dynamic programming; 41 aggregate SOC states; initial/final 50%; same code for all adapters.",
                        "claim_boundary": "Synthetic extension; no physical BESS validation, paper control-policy reproduction, full EMMO/OWL reasoning or universal ontology advantage.",
                        "timing_scope": "Median of 5 adapter runs incl. RDF graph creation/SPARQL, excluding source-term verification and optimizer; wall-clock sample, hardware-dependent."},
           "source_terms": sources, "scenarios": []}
    demand = profile()
    flat = []
    for sid, title, desc in SCENARIOS:
        racks = vendor_fixture(sid)
        graph_from_fixture(racks).serialize(HERE / f"fixture_{sid}.ttl", format="turtle")
        item = {"id": sid, "title": title, "description": desc, "vendor": racks, "modes": {}}
        for mode in ["raw", "normalized", "ontology"]:
            timings = []
            for _ in range(5):
                t0 = time.perf_counter()
                cfg, trace = adapt(racks, mode)
                timings.append((time.perf_counter() - t0) * 1000)
            t0 = time.perf_counter()
            request, plan = plan_dispatch(cfg, demand)
            plan_ms = (time.perf_counter() - t0) * 1000
            metrics, steps = execute(sid, cfg, request, demand)
            metrics["adapter_median_ms"] = statistics.median(timings)
            metrics["planner_ms"] = plan_ms
            item["modes"][mode] = {"metrics": metrics, "plan": plan, "canonical": cfg, "trace": trace, "steps": steps}
            flat.append({"scenario": sid, "mode": mode, **{k: v for k, v in metrics.items() if not isinstance(v, list)}})
        out["scenarios"].append(item)
    (HERE / "results.json").write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    (HERE / "results.js").write_text("window.LAB_RESULTS = " + json.dumps(out, ensure_ascii=False, separators=(",", ":")) + ";\n", encoding="utf-8")
    with (HERE / "metrics.csv").open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(flat[0]))
        w.writeheader(); w.writerows(flat)
    print(json.dumps({"scenarios": len(out["scenarios"]), "runs": len(flat), "steps_each": N,
                      "summary": flat}, ensure_ascii=False, indent=2))
    return out


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.parse_args()
    generate()
