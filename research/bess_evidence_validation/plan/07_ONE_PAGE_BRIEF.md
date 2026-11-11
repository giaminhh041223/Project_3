# 07 — One-page brief

**Nhánh:** `BEV-BESS`  
**Tên:** Evidence-Aware Validation of Structured Battery Technical Claims  
**Bản:** v1.0, 28/10/2026  
**Mốc:** 31/12/2026

## Vấn đề

Một claim bundle có thể đúng cú pháp nhưng vẫn sai cấp đối tượng, sai loại bằng chứng, sai định nghĩa đại lượng, khác điều kiện đo hoặc thiếu provenance. Đưa dữ liệu vào RDF không giải quyết các vấn đề này.

## Câu hỏi

> Phát biểu này có đúng đối tượng, đúng đại lượng/định nghĩa, đủ điều kiện so sánh và đủ bằng chứng không?

## Đối tượng chính xác

**Structured claim bundle** do con người mã hóa, có source locator. Không phải ingestion PDF/LLM. Có source-locator audit nhỏ.

## Đóng góp

1. Application profile BTO–BattINFO/BDO cho claim/evidence/context.
2. Assessment algebra: coverage, outcome, comparability → bốn status.
3. Rule engine 6 rule MVP (8 target).
4. Evaluation suite 8 bundle/30 claim/20 finding MVP.
5. So sánh descriptive B0/B0′/B1/B2/B3, minh bạch giới hạn.

## Không phải

- Không ontology BESS vạn năng.
- Không chứng nhận an toàn/hiệu năng.
- Không SoH/RUL/EMS/digital twin.
- Không LLM extraction/oracle.
- Không tuyên bố “first” sau Lecu 2026/CIRPASS-2.

## MVP

| Hạng mục | Mức |
|---|---|
| Rule | 6: fields, unit/definition, entity, evidence, comparability, conflict |
| Bundle | 8: 4 dev + 4 test |
| Claim | 30 |
| Finding | 20 |
| Negative claim | 12–16 |
| Thời lượng | 128h / 9 tuần |
| Report | 23/12, final 31/12 |

## Target (chỉ sau G3a)

- 8 rule: tách provenance/context.
- 12 bundle/48 claim/30 finding.
- External Lecu/CIRPASS nếu dùng được.
- +25–30h, cần 17–18h/tuần.

## Dữ liệu

- BYD HVS 5.1: published stack.
- Oxford V1: reported cell.
- de la Vega 2025: reported EV pack, CC BY 4.0.
- Pylontech: candidate module, chỉ facts nếu verify.
- BTO pilot: method evidence.
- Lecu/CIRPASS: external check/mapping.

## Gate

| Gate | Ngày | Điều kiện |
|---|---|---|
| G0 | 31/10 | Plan v1.0, 4 review |
| G1 | 07/11 | CQ/rule/source matrix |
| G2 | 21/11 | 6 rule chạy 3 bundle |
| G3a | 24/11 | Pilot 4 bundle |
| G3 | 01/12 | Freeze 4 test/20 finding |
| G4 | 08/12 | E1/E2/code freeze |
| G5 | 15/12 | Analysis |
| G6 | 23/12 | Report/package |
| G7 | 31/12 | Final |

## Go/no-go

**Go:** 8 bundle/20 finding, 6 rule, RDF round-trip, labels review, clean replay.

**Descope:** de la Vega fail → 6 bundle; <8 bundle → case study; B3 ≤ B0′ → báo cáo trung thực.

**No-go:** labels từ validator, licence không rõ, không tái lập, sửa test.

## Rủi ro số 1

Lecu 2026 đã làm provenance-aware claim reconciliation cho cell. Đề tài phải định vị là **resource + evaluation suite nhỏ**, không phải method paper; nếu không, novelty không đủ.

## Việc 72 giờ tới

1. Chốt CQ/rule 6 MVP.
2. Lập source–claim–rule matrix.
3. Kiểm de la Vega/Pylontech/Lecu.
4. Viết JSON Schema + 3 example bundle.
5. Chốt B0′ 6 check và lịch freeze.
