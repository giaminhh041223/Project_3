# TASK STATUS — v2 implementation

**Ngày:** 30/10/2026; cập nhật 01/11/2026 (W1.2 rev.5 + G1c theo DEC-V3-003); 12/11/2026 (W1.2 rev.6 đóng phần kỹ thuật)
**Nguyên tắc:** task chỉ Done khi có artefact + review độc lập; G0/G0.5 chưa đóng.

## W0 — Governance

| ID | Task | Status | Evidence |
|---|---|---|---|
| W0.1 | Scope/non-goals | **Done — Proposed** | `v2/decisions/DEC-V2-001-scope.md`; reviews W0.1 |
| W0.2 | Pin BTO/BattINFO/BDO/QUDT | **Done — pinned stacks** | `v2/tbox/ontology_pins.json`; 50 file verify; reviews W0.2 |
| W0.3 | Data/licence register | **Done — inventory** | `v2/data/data_register.csv`; `pair_register.csv` (3 pair); 22 dòng; reviews W0.3 |
| W0.4 | Benchmark/freeze protocol v2 | **Done — Proposed (spec), conditional** | `v2/protocol/benchmark_protocol_v2.md` rev.4; 2 schema; reviews W0.4 vòng 1/2 + closure |
| W0.5 | Risk/decision log | **Done — Proposed** | `v2/decisions/RISK_REGISTER_V2.md` (18 risk); `DECISION_LOG.md`; DEC-V2-002/003/004; reviews W0.5 + closure |
| W0.6 | Data/people feasibility | **Done — Feasibility (data GO, people NO-GO), self-audited; review pending** | 3 A123 pair; Severson CC BY; 2 source_native; no rater; DEC-V2-006 |

## Gate

| Gate | Status |
|---|---|
| G0 | **Closed — self-approved 31/10/2026** (project owner; independent advisor absent) |
| G0.5a | **Blocked — data GO, people NO-GO**: 3 pair + Severson CC BY; thiếu second rater/30h |
| G0.5b | **Blocked — 3 candidate SNL; raw/licence/full overlap chưa có** |
| G1 | **Closed — conditional (G1c)** theo `DEC-V3-003` | W1.5–W1.7 done; W1.2 rev.5 có coverage verifier (AI-assisted, chưa phải IR người) nhưng còn 7 gap version + 1 import thiếu (`chemical-substance/0.15.0/dependencies`); W1.4 AI-assisted audit xong, IR để **IR-D1/IR-D4**; 44/50 row accepted, 6 row open; A3/A4 chưa xử lý → BDO `Battery` và 2 cạnh BTO→legacy-BDO chưa có đường lên EMMO/CHAMEO, W2.2/W1.6 chỉ dùng được phần path đã accepted. Mọi kết luận gắn nhãn "AI-assisted technical review; no human IR" |
| G2–G8 | Chưa mở |

## W1 — Ontology inheritance

| ID | Task | Status | Evidence |
|---|---|---|---|
| W1.1 | BTO subset snapshot | **Done — Proposed** | `tbox/bto_subset.ttl` 711 triple; 32/32 restriction; review closure |
| W1.2 | BattINFO/BDO subset | **Done — Proposed (rev.6, kiểm bằng verifier; AI-assisted; no human review/IR)** | rev.6 (12/11/2026): `battinfo_bdo_subset.ttl` 2818 triple/212 class/135 restriction (135/135 resolved, 0 dangling)/26 seed; `bto_subset.ttl` 711 triple/32 restriction; `import_coverage.json` 47 import = 21 mapped + 1 other-stack + 5 alias_exact + 5 alias_version + 15 absent; `mapping_v2.csv` 49 dòng. Lệnh: `verify_imports/verify_mapping/verify_subsets/verify_pins` Failures 0, 52 test v2 pass. Sửa 12/11: manifest và TTL ngày 11/11 sinh trước lần sửa builder cuối → sinh lại bằng `build_subsets.py` + `build_mapping.py`; sắp xếp `legacyEquivalenceDemoted` để manifest tất định; baseline hash ghi lại có chủ đích. Bản rev.5 cũ: 1982 triple/116 restriction (`reviews/W1.2/review_coverage_rev5.md`) |
| W1.3 | Mapping exact IRI 30–50 term | **Done — Proposed (AI audit trả lại 6 row open + A2/A4/A6/A7)** | `mapping_v2.csv` 50 row (45 exact +5 bridge); `verify_mapping.py` 0 fail; sha post-audit `52151329…` (pre-audit `bd571abc…`); review columns do AI-assisted audit điền |
| W1.4 | Mapping audit độc lập | **IR-DEFERRED (IR-D1) — AI-assisted technical audit complete; không tính IR** | `v2/reviews/W1.4/mapping_review.md`; `audit_sheet.csv` 50/50 row; `audit_findings.json`; `audit_check.py`; decisions 44 accepted / 5 needs_review / 1 rejected; 10 MAJOR-MINOR findings + A1–A9; `mapping_v2.csv` review_status accepted 44 / needs_review 2 / deferred 4, reviewer ghi rõ "not human IR"; `verify_mapping.py` 0 fail; defer theo `DEC-V3-003` §4 |
| W1.5 | CQ register v2 (8 CQ) | **Done — Proposed** | `v2/cq/cq_v2.csv`; verify 0 fail; review closure |
| W1.6 | SHACL shapes v2 | **Done — Proposed** | `v2/shapes/v2.ttl`; pySHACL valid/invalid pass; review closure |
| W1.7 | Regression v1→v2 | **Done — Proposed** | 29/29 v1 tests; SHACL runtime log; review closure |

## W2 — Entity hierarchy (provisional)

| ID | Task | Status | Evidence |
|---|---|---|---|
| W2.1 | CellModel/CellInstance | **Done — Provisional (DEC-V2-007)** | `v2/model/entity.py`; 8 entity test; review closure |
| W2.2 | Module/Pack/Stack/BESS | **Blocked** | cần W2.1 + G0.5b |
| W2.3–W2.6 | Topology/no-cross-level/fixtures/audit | **Blocked** | chờ W2.2 |

## W3 — Claim/evidence (provisional)

| ID | Task | Status | Evidence |
|---|---|---|---|
| W3.1 | Claim schema v2 | **Done — Provisional (DEC-V2-007)** | `v2/schema/claim_v2.json`; 13 schema test; review closure |
| W3.2 | Measurement/Test/SourceRef | **Done — Provisional (DEC-V2-008)** | `measurement_v2.json`; 10 test; review closure |
| W3.3 | CellInstance separation | **Done — Provisional (covered by W2.1)** | `v2/model/entity.py`; serial/lot optional; không tạo file trùng |
| W3.4 | DerivedClaim | **Done — Provisional (DEC-V2-010)** | `v2/model/derived.py`; 10 test; review closure |
| W3.5 | PROV mapping | **Done — Provisional (DEC-V2-011)** | `v2/profile/prov_mapping.ttl`; 3 test; review closure |
| W3.6 | Evidence adequacy | **Done — Provisional (DEC-V2-012)** | `v2/rules/evidence_v2.py`; 8 test; review closure |
| W3.7 | Evidence tests/fixtures | **Blocked** | cần decision/G1 |

## W4–W8

Chưa bắt đầu; W4 chờ G3; W5 chờ G4; W6 chờ G5 + G0.5a/b; W7/W8 chờ G6/G7.

## Kết luận

G0 đã đóng bằng self-approval của chủ dự án. W1.1/W1.3/W1.5/W1.6/W1.7 Done — Proposed; W1.2 rev.5 (EDO 0.39 pin, 1982 triple) **Done — Proposed ở mức kỹ thuật**: thay kiểm hard-code bằng coverage dẫn xuất từ upstream — 47 import = 13 mapped + 1 other-stack + 11 alias_exact + 7 alias_version + 15 absent có lý do; 28 dangling ref phân loại (1 datatype + 12 EMMO core + 15 EMMO domain); còn 7 gap version + 1 import thiếu trước G1, và **chưa có IR người**. W1.4 AI audit xong nhưng **không phải IR**; F1/F4b đã xử lý bằng pin EDO, F2 có `bridge_mapping_v2.csv`, F3 Fixture removed; F5/28 dangling refs/IR vẫn mở → G1 đóng **có điều kiện** (G1c, `DEC-V3-003`), IR để ở sổ IR-deferred (IR-D1/IR-D4), không gọi là đã review độc lập. W2.1/W3.1/W3.2/W3.3/W3.4/W3.5/W3.6 Done — Provisional (DEC-V2-007/008/010/011/012); 52 test v2 pass. W2.2 blocked G0.5b; W3.7 cần decision/G1. W0.6 data-side GO (3 A123 pair, Severson CC BY, 2 source_native), people-side NO-GO (thiếu rater/30h); W6 không mở. v2 chưa có real-data validation; không được gọi implemented/validated/approved ngoài phạm vi G0 scope.
