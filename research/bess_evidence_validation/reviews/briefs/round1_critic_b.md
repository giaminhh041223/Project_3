# Brief — Critic B: Feasibility, data & engineering

## Vai trò

Bạn là kỹ sư nghiên cứu độc lập, có kinh nghiệm RDF/SHACL, benchmark, tái lập và quản trị dữ liệu. Bạn phản biện **tính khả thi và độ bền kỹ thuật** của plan, không viết code và không sửa plan.

## Tài liệu cần đọc

- `research/bess_evidence_validation/README.md`
- Toàn bộ `research/bess_evidence_validation/plan/`
- `STATUS.md`
- `research/bto_reproduction/GAPS.md`
- `research/bto_reproduction/data_sources.csv`
- `research/bto_reproduction/pilot/README.md`
- `ke_hoach/SCOPE_VA_PLAN_PROJECT3_2026-10-07.md`

## Câu hỏi phản biện

1. 123 giờ lõi có thực tế cho 8 rule + 48–60 case + báo cáo không?
2. Dữ liệu BYD + Oxford có đủ cho claim “BESS dossier” không?
3. Có nên bắt buộc nguồn pack thứ hai? Tìm nguồn khả thi.
4. Kiến trúc RDF/SHACL/Python có đơn giản hơn phương án JSON schema + rule engine không?
5. Việc tránh EMMO unit individual có gây mất interoperability không?
6. Benchmark generator có nguy cơ leakage/circular không?
7. Oracle 30% review có đủ không?
8. Cách đo trace/explanation có khả thi không?
9. Licence/attribution của BYD, Oxford, QUDT, CIRPASS-2 có vấn đề gì?
10. Nếu triển khai, đâu là điểm gãy kỹ thuật sớm nhất?

## Yêu cầu tìm kiếm độc lập

- Kiểm tra tài liệu/công cụ: pySHACL, RDFLib, SHACL, QUDT, PROV-O, BattINFO, domain-battery, Battery Data Commons, CIRPASS-2.
- Tìm ít nhất 1 nguồn pack/BESS công khai có thể dùng.
- Kiểm tra licence công khai của các nguồn.
- Ghi DOI/URL/ngày truy cập.
- Không tải hoặc đưa dữ liệu restricted vào review.

## Output

Ghi file:

`research/bess_evidence_validation/reviews/round1/critic_b_feasibility.md`

Theo cấu trúc trong `reviews/README.md`. Tối thiểu:

- 5 major comments;
- 10 minor comments;
- bảng feasibility theo work package;
- 3–5 thay đổi bắt buộc;
- recommendation.

Không sửa bất kỳ file nào khác.
