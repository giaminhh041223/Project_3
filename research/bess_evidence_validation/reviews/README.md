# Review protocol

## Mục đích

Lưu vết phản biện độc lập cho plan `BEV-BESS`, giống quy trình review của một bài báo Q1 nhưng áp dụng cho **research plan**, không phải bản thảo hoàn chỉnh.

## Nguyên tắc

1. Reviewer chỉ đọc và phản biện; **không sửa** plan, code, case hoặc oracle.
2. Mỗi reviewer ghi review vào đúng file được giao.
3. Mọi nhận định về “đã có ai làm” phải có nguồn kiểm chứng được (DOI/URL/arXiv).
4. Không chấp nhận nhận xét chung chung; phải chỉ tài liệu/dòng/task.
5. Reviewer phải phân biệt:
   - lỗi nghiêm trọng (must-fix);
   - vấn đề nên sửa (should-fix);
   - góp ý (nice-to-have).
6. Reviewer phải nêu rõ điều gì **không thể** kết luận từ plan/artefact.
7. Không dùng LLM hoặc tìm kiếm để tạo citation giả; nếu không xác minh được, ghi “chưa xác minh”.

## Cấu trúc review bắt buộc

```markdown
# Review — <vai trò>

## 1. Tóm tắt
## 2. Đánh giá tổng quát
## 3. Điểm mạnh
## 4. Major comments (M1..Mn)
## 5. Minor comments (m1..mn)
## 6. Kiểm tra novelty / tài liệu
## 7. Kiểm tra phương pháp / dữ liệu / tái lập
## 8. Rủi ro nếu triển khai
## 9. Khuyến nghị
## 10. Câu hỏi cho tác giả
## 11. Nguồn đã kiểm chứng
```

## Phân loại khuyến nghị

- **Strong accept**: có thể triển khai ngay.
- **Minor revision**: sửa nhỏ, không đổi thiết kế lõi.
- **Major revision**: phải đổi phạm vi/phương pháp/benchmark.
- **Reject/redesign**: giả thuyết hoặc thiết kế không đứng vững.

Đây là mô phỏng học thuật, không phải quyết định của tạp chí thật.

## Lưu ý về dữ liệu và bí mật

- Không đọc file API key/credentials.
- Không upload PDF/dữ liệu restricted lên dịch vụ ngoài.
- Không sửa baseline `research/bto_reproduction/`.
- Không tạo case/oracle mới trong review; chỉ đề xuất.

## Vòng 3 — Implementation review

- `reviews/implementation/code_rules_review.md`
- `reviews/implementation/research_claims_review.md`

Đây là review độc lập của subagent trên code/results; không phải human domain reviewer.
