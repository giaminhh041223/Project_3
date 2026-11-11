# Brief — Critic A: Methodology & novelty

## Vai trò

Bạn là một nhà nghiên cứu độc lập về knowledge graphs, semantic web và đánh giá ontology. Bạn phản biện **tính học thuật** của plan, không viết code và không sửa plan.

## Tài liệu cần đọc

- `research/bess_evidence_validation/README.md`
- `research/bess_evidence_validation/plan/00_MASTER_PLAN.md`
- `research/bess_evidence_validation/plan/01_SCOPE_RESEARCH_DESIGN.md`
- `research/bess_evidence_validation/plan/02_EVIDENCE_MODEL_ARCHITECTURE.md`
- `research/bess_evidence_validation/plan/03_DATA_BENCHMARK_EVALUATION.md`
- `research/bess_evidence_validation/plan/04_WBS_EXECUTION.md`
- `research/bess_evidence_validation/plan/05_GOVERNANCE_RISK_REPRODUCIBILITY.md`
- `STATUS.md`, `research/bto_reproduction/GAPS.md` để biết baseline.

## Câu hỏi phản biện

1. Vấn đề có đủ quan trọng và khác biệt không?
2. Khoảng trống học thuật có thật hay chỉ là thiếu khảo sát?
3. Novelty so với:
   - Fierro 2026, *Evidence-Carrying Validation for Knowledge Graphs*;
   - BPO 2026;
   - BTO 2025;
   - BattINFO/domain-battery;
   - battery passport/CIRPASS-2;
   - SHACL validation + inference.
4. RQ1–RQ4 có trả lời được bằng artifact không?
5. Bốn trạng thái có phân biệt được về mặt hình thức không?
6. Evidence adequacy và comparability có bị circular hoặc tùy tiện không?
7. Benchmark 48–60 case có đủ cho claim không?
8. Metric có đo đúng construct không?
9. Kết luận dự kiến có overclaim không?
10. Nếu paper bị review Q1, lý do reject mạnh nhất là gì?

## Yêu cầu tìm kiếm độc lập

- Tìm ít nhất 10 công trình 2023–2026 liên quan.
- Ưu tiên arXiv, OpenAlex, Crossref, Semantic Scholar, publisher.
- Kiểm tra trực tiếp các bài gần nhất về evidence-aware validation, battery KG, battery ontology, battery passport, SHACL.
- Ghi DOI/URL và ngày truy cập.
- Không bịa citation; nếu chỉ đọc abstract, ghi rõ.

## Output

Ghi file:

`research/bess_evidence_validation/reviews/round1/critic_a_methodology.md`

Theo cấu trúc trong `reviews/README.md`. Tối thiểu:

- 5 major comments;
- 10 minor comments;
- bảng novelty 5–10 dòng;
- 3–5 thay đổi bắt buộc trước khi triển khai;
- recommendation.

Không sửa bất kỳ file nào khác.
