# Literature và scoping search

**Ngày:** 28/10/2026  
**Mục đích:** lưu nguồn, vai trò và mức kiểm chứng cho plan v1.0. Đây là **scoping search**, không phải systematic review đầy đủ.

## 1. Câu hỏi tìm kiếm

1. Battery testing ontology / BattINFO / BDO và validation.
2. Provenance-aware battery knowledge graph; claim vs measurement.
3. Comparability/abstention trong battery data.
4. SHACL validation + inference/explanation.
5. Battery passport/CIRPASS-2/DPP validation.
6. Mutation-based testing/evaluation của knowledge graph.
7. Battery Data Commons/metadata registry.

## 2. Nguồn tìm

- Google Scholar/WebSearch.
- OpenAlex API.
- Crossref API.
- arXiv.
- GitHub repo/README.
- Publisher abstract/HTML khi truy cập được.

## 3. Tiêu chí

**Include:**
- 2022–2026, ưu tiên 2024–2026.
- Ontology/KG/SHACL/provenance/battery data/passport.
- Có DOI/URL kiểm chứng.
- Có liên quan trực tiếp đến claim/evidence/comparability/validation.

**Exclude:**
- Không có nguồn kiểm chứng.
- Chỉ quảng cáo sản phẩm.
- Battery chemistry không liên quan đến data semantics.
- Bài không truy cập được và không có abstract/metadata đủ.

## 4. Quy ước mức kiểm chứng

- `full`: đọc toàn văn.
- `partial`: đọc abstract + phần methods/results.
- `abstract`: chỉ abstract/metadata.
- `repo`: README/code/file.
- `snippet`: search snippet/metadata, chưa đọc full.

Không dùng citation mà không có DOI/URL.

## 5. Kết quả

Xem `source_matrix.csv`. Các nguồn quan trọng:

- Lecu et al. 2026 — đối thủ trực tiếp.
- Fierro 2026 — evidence-carrying validation.
- CIRPASS-2 shapes — structural baseline.
- BTO 2025 — method/evidence.
- BattINFO/BDO — vocabulary.
- de la Vega 2025 — pack dataset.
- BDC 2026 — data registry.
- BPO 2026 — production traceability.
- DP-AWB 2026 — passport assessment.
- Mutation-based KG testing 2026 — test methodology.

## 6. Giới hạn

- Không có systematic search protocol với 2 reviewer screening.
- Không đọc full nhiều bài do paywall.
- Không thể kết luận “chưa có ai làm” tuyệt đối.
- Mọi tuyên bố novelty phải dùng “trong phạm vi khảo sát này”.

## 7. Việc tiếp theo

- Trước G1: cập nhật source matrix, kiểm Lecu code/data, de la Vega files, Pylontech datasheet.
- Trước G6: kiểm citation/quyền trích dẫn.
- Sau 31/12: chạy systematic/scoping review đầy đủ nếu chuẩn bị bản thảo Q1.
