# Nhánh nghiên cứu: Evidence-Aware Validation cho structured battery claim bundle

> **Trang này mô tả bản MVP ngày 28/10/2026, giữ làm lịch sử.** Hiện trạng ở [STATUS.md gốc](../../STATUS.md), lệnh chạy ở [README gốc](../../README.md), kết quả ở [báo cáo](report/FINAL_REPORT_DRAFT.md). Dự án đã dùng Git từ 11/11.

**Mã nhánh:** `BEV-BESS`  
**Trạng thái:** Plan v1.0 đã qua 2 critic + 2 Q1-style reviewer; **pre-gate implementation snapshot** 28/10/2026; G0/G1 chưa đóng, external validation còn mở  
**Ngày mở nhánh:** 28/10/2026  
**Chủ sở hữu:** Project 3 — hướng ontology tích hợp bằng chứng thử nghiệm cho hồ sơ BESS  
**Mốc:** 31/12/2026

> Đây là nhánh nghiên cứu độc lập bằng thư mục. Repository hiện **không phải Git repository**, nên không có Git branch theo nghĩa kỹ thuật. Mọi thay đổi của nhánh nằm dưới thư mục này; baseline `research/bto_reproduction/`, dữ liệu gốc và báo cáo cũ không bị sửa.

## 1. Câu hỏi trung tâm

Làm thế nào kiểm tra một **structured battery claim bundle** không chỉ ở cấu trúc, mà còn ở:

1. phát biểu nói về **đúng đối tượng/cấp** nào;
2. đại lượng, đơn vị và **định nghĩa tham số** có đúng nghĩa;
3. hai phát biểu có **đủ điều kiện để so sánh**;
4. bằng chứng hiện có có **đủ mạnh** cho loại claim/use;
5. kết luận có **truy vết và giải thích** được.

Kết quả không phải “pin đúng hay sai”, mà là finding/assessment trong phạm vi rule đã công bố:

- `consistent_with_checked_rules`
- `inconsistent`
- `insufficient_evidence`
- `not_comparable`

## 2. Phạm vi một câu

Xây dựng **application profile bằng chứng** tối thiểu trên BTO + BDO/BattINFO, một **rule engine 6 rule MVP** (8 rule target), một **evaluation suite 8 bundle/30 claim/20 finding MVP**, và một báo cáo đánh giá descriptive có thể tái lập — **không** xây ontology BESS vạn năng, digital twin, SoH/RUL hay chứng nhận an toàn.

## 3. Đối tượng chính xác

Đề tài kiểm tra **claim bundle có cấu trúc do con người mã hóa**, có source locator. Đề tài **không** kiểm tra trực tiếp PDF/HTML và **không** tuyên bố ingestion/OCR/LLM extraction. Một source-locator audit nhỏ được thực hiện để đo traceability.

Profile hiện là **local `urn:bev:` vocabulary + 21-term crosswalk**, chưa import BTO/BattINFO/BDO; không claim mapping precision.

Nếu sau này thêm ingestion/LLM, đó là nghiên cứu riêng.

## 4. Quan hệ với các nhánh hiện có

| Thành phần | Vai trò | Quy tắc |
|---|---|---|
| `research/bto_reproduction/` | Baseline BTO, pilot Oxford | Chỉ đọc; không sửa |
| `ke_hoach/SCOPE_VA_PLAN_PROJECT3_2026-10-07.md` | Scope Project 3 hiện hành | Ghi rõ phần thay thế khi xung đột |
| `external/bto/` | Upstream BTO khóa commit | Không sửa |
| `external/data_src/oxford_v1/` | Cell data | Không suy pack/BESS |
| BYD datasheet | Published stack | Không gọi measured |
| de la Vega 2025 | Pack dataset CC BY 4.0 | EV pack, không BESS |
| CIRPASS-2/BPO/BatteryPass | Tham chiếu | Không trộn vào core |

## 5. Cấu trúc

```text
research/bess_evidence_validation/
├── README.md
├── STATUS.md
├── LICENSES.md
├── CHANGELOG.md
├── MANIFEST.sha256
├── plan/
│   ├── 00_MASTER_PLAN.md
│   ├── 01_SCOPE_RESEARCH_DESIGN.md
│   ├── 02_EVIDENCE_MODEL_ARCHITECTURE.md
│   ├── 03_DATA_BENCHMARK_EVALUATION.md
│   ├── 04_WBS_EXECUTION.md
│   ├── 05_GOVERNANCE_RISK_REPRODUCIBILITY.md
│   ├── 06_REVIEW_AND_CHANGE_LOG.md
│   ├── 07_ONE_PAGE_BRIEF.md
│   ├── 08_POST_PROJECT_ROADMAP.md
│   └── archive/v0.1/
├── protocol/                 # CQ, rule, evidence, source matrix
├── schema/                   # JSON Schema
├── profile/                  # TTL profile + mapping
├── shapes/                   # SHACL structural shapes
├── src/bev/                  # rule engine, CLI, RDF export
├── cases/{dev,test}/         # 8 input bundles + labels
├── tests/                    # unittest
├── results/                  # E1/E2, per-case, audit, manifest
├── report/                   # MVP report + error analysis
├── bench/                    # implementation snapshot
├── tools/                    # case builder + audit
├── reviews/
│   ├── round1/
│   ├── round2/
│   └── briefs/
├── literature/
├── decisions/
├── run.py
├── run_all.py
└── requirements.lock.txt
```

## 6. Quy mô MVP và target

| Mức | Rule | Bundle | Claim | Finding |
|---|---:|---:|---:|---:|
| MVP bắt buộc | 6 | 8 | 30 | 20 |
| **MVP đã chạy** | **6** | **8** | **48** | **24** (20 test + 4 dev) |
| Target | 8 | 12 | 48 | 30 |
| Preferred | 8 | 16 | 72 | 42 |

MVP 6 rule:

1. R01 `CLAIM-FIELDS`
2. R02 `UNIT-DEFINITION`
3. R03 `ENTITY-SCOPE`
4. R04 `EVIDENCE-ADEQUACY`
5. R05 `COMPARABILITY`
6. R06 `CONFLICT`

Target tách R07 `PROVENANCE` và R08 `CONTEXT`.

## 7. Nguyên tắc bất biến

1. **Không trộn mức bằng chứng:** published/measured/derived khác nhau.
2. **Không suy diễn cấp:** cell → module → pack → BESS chỉ khi có bằng chứng.
3. **Khác không phải mâu thuẫn:** phải qua comparability.
4. **Không giấu bất định:** thiếu dữ liệu → `insufficient_evidence`.
5. **OWL cho nghĩa; rule tất định cho ràng buộc.**
6. **Không sửa dữ liệu để khớp kết quả.**
7. **Không tuyên bố novelty trước khảo sát.**
8. **Không gọi kết quả là chứng nhận.**
9. **Không dùng LLM làm oracle/labels.**
10. **Không tái phân phối tài liệu restricted.**

## 8. Review đã hoàn tất

| Vòng | Vai trò | File |
|---|---|---|
| 1 | Critic A — methodology/novelty | `reviews/round1/critic_a_methodology.md` |
| 1 | Critic B — feasibility/data | `reviews/round1/critic_b_feasibility.md` |
| 2 | Q1 Reviewer 1 — theory/method | `reviews/round2/q1_reviewer_1_method.md` |
| 2 | Q1 Reviewer 2 — systems/data/repro | `reviews/round2/q1_reviewer_2_systems.md` |

Kết luận review: **major revision có điều kiện**; plan v1.0 đã hạ claim và thu hẹp MVP thay vì giữ scope quá lớn.

## 9. Điều kiện go/no-go

**Go MVP nếu:**

- 8 bundle/48 claim/24 finding do tác giả gán nhãn;
- 6 rule chạy end-to-end;
- RDF export + SHACL structural check chạy;
- labels tách input;
- clean replay trong venv hiện tại thành công;
- licence/hash đầy đủ.

**Không gọi “validated”** cho đến khi có independent human reviewer và external validation.

**Descope nếu:**

- de la Vega không dùng được → 6 bundle, R05/R06 synthetic-only;
- Pylontech không có datasheet gốc → bỏ module;
- <8 bundle → case study 6 bundle/16 finding;
- B3 ≤ B0′ → báo cáo trung thực.

## 10. Tình trạng triển khai — 28/10/2026

Đã có:

- 6 rule + CLI + JSON Schema + profile TTL + SHACL shapes.
- 8 bundle/48 claim/24 finding; test 20 finding.
- 29/29 unit/integration test pass.
- B3 test micro-F1 1.0000; B0 0.1818; B0′ 0.3333; B1 0.7500; B2 0.8571.
- RDF export + SHACL conforms trên B-001.
- Source-locator self-audit 10/10; leakage audit: 0 duplicate ID, 23 claim occurrences across 3 near-duplicate groups; test shares BYD base (not independent).
- Report + error analysis + run manifest.

Chưa làm:

- independent reviewer/second rater;
- de la Vega/Pylontech/Lecu/CIRPASS external checks;
- full JSON→RDF→JSON round-trip;
- uncertainty/temporal rules;
- clean replay trên máy/venv hoàn toàn mới.

**Cảnh báo:** B3 F1=1.0 là trên fixture có kiểm soát, không phải external validation.

## 11. Quickstart

```powershell
& 'D:\Project_3\.venv-bto\Scripts\python.exe' -m unittest discover -s tests -v
& 'D:\Project_3\.venv-bto\Scripts\python.exe' run_all.py
& 'D:\Project_3\.venv-bto\Scripts\python.exe' run.py validate --bundle cases/dev/B-001/input --out results/check_B001 --profile B3
```

Kết quả chính:

- `results/E1/benchmark.json`
- `results/E2/benchmark.json`
- `results/SUMMARY.md`
- `results/leakage_audit.json`
- `report/MVP_REPORT.md`
- `report/ERROR_ANALYSIS.md`

## 12. Đọc nhanh

- Đề tài/novelty: `plan/00_MASTER_PLAN.md`.
- RQ/CQ/mẫu: `plan/01_SCOPE_RESEARCH_DESIGN.md`.
- Mô hình/rule/status: `plan/02_EVIDENCE_MODEL_ARCHITECTURE.md`.
- Dữ liệu/evaluation: `plan/03_DATA_BENCHMARK_EVALUATION.md`.
- Task/giờ/gate: `plan/04_WBS_EXECUTION.md`.
- Rủi ro/tái lập: `plan/05_GOVERNANCE_RISK_REPRODUCIBILITY.md`.
- [Task status](file:///D:/Project_3/research/bess_evidence_validation/TASK_STATUS.md)
- [MVP report](file:///D:/Project_3/research/bess_evidence_validation/report/MVP_REPORT.md)
- [Architecture comparison](file:///D:/Project_3/research/bess_evidence_validation/report/ARCHITECTURE_COMPARISON.md)
- [Review/response](file:///D:/Project_3/research/bess_evidence_validation/plan/06_REVIEW_AND_CHANGE_LOG.md)
- [Roadmap sau 31/12](file:///D:/Project_3/research/bess_evidence_validation/plan/08_POST_PROJECT_ROADMAP.md).
- [Upgrade plan v2 + v3](file:///D:/Project_3/research/bess_evidence_validation/plan/v2/README.md).
