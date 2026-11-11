# 06 — Review và change log

**Trạng thái:** Draft v0.1 — đang chờ phản biện  
**Ngày mở:** 28/10/2026  
**Quy tắc:** mọi comment của reviewer được giữ nguyên trong `reviews/`; tài liệu này chỉ ghi quyết định xử lý, không xóa comment.

---

## 1. Lịch sử phiên bản plan

| Version | Ngày | Thay đổi chính | Người thực hiện | Trạng thái |
|---|---|---|---|---|
| v0.1 | 28/10/2026 | Tạo master plan + 5 tài liệu chuyên đề | Main agent | Chờ review vòng 1 |

---

## 2. Self-audit trước review

Các điểm dưới đây được ghi nhận trước khi gửi reviewer; không phải kết luận cuối.

### 2.1. Điểm mạnh

- Tách rõ `published`/`measured`/`derived`.
- Tách `not_comparable` khỏi `inconsistent`.
- Có baseline structural-only và ablation.
- Có oracle tách khỏi input.
- Có điều kiện descope và no-go.
- Có yêu cầu tái lập, hash, manifest.
- Định vị novelty không dựa vào “first”.

### 2.2. Điểm yếu đã biết

| ID | Vấn đề | Mức độ | Hướng xử lý dự kiến |
|---|---|---|---|
| SA1 | Chưa có systematic literature search đầy đủ | Cao | Reviewer vòng 1/2 tìm; cập nhật `literature/` |
| SA2 | Có thể trùng một phần Fierro 2026 | Cao | So sánh trực tiếp; nhấn domain semantics/benchmark |
| SA3 | Chỉ có một nguồn pack công bố | Cao | P1.7 sàng nguồn thứ hai; nếu không có, giảm claim |
| SA4 | Phần lớn case dự kiến synthetic | Cao | Tăng real/reconstructed nếu được; báo cáo riêng |
| SA5 | RQ4/expert review có thể quá tham | Trung bình | Để optional; nếu thiếu reviewer, hạ claim |
| SA6 | 123h lõi có thể lạc quan | Cao | Buffer + descope D1/D2; theo dõi giờ thực |
| SA7 | Chưa có formal semantics đầy đủ cho bốn trạng thái | Cao | Bổ sung định nghĩa hình thức ở v0.2 |
| SA8 | Chưa kiểm tra licence QUDT/CIRPASS | Trung bình | Checklist P1.8 |
| SA9 | Chưa có baseline JSON để tách hiệu ứng RDF | Trung bình | Xem xét thêm B-JSON nếu reviewer yêu cầu |
| SA10 | Chưa có power analysis | Trung bình | Không hứa suy luận population; báo cáo CI |
| SA11 | Tên “BESS” rộng hơn dữ liệu thực | Cao | Cân nhắc “battery technical dossier” ở title |
| SA12 | `not_comparable` có thể bị dùng quá rộng | Trung bình | Định nghĩa theo policy, không theo cảm tính |

---

## 3. Review vòng 1 — Critic độc lập

### 3.1. Critic A — Methodology/novelty

- File review: `reviews/round1/critic_a_methodology.md`
- Trạng thái: chờ chạy
- Câu hỏi chính: gap, novelty, RQ, construct, evaluation, claim.

### 3.2. Critic B — Feasibility/data/engineering

- File review: `reviews/round1/critic_b_feasibility.md`
- Trạng thái: chờ chạy
- Câu hỏi chính: dữ liệu, benchmark, timeline, architecture, licence, tái lập.

### 3.3. Response matrix vòng 1

| Comment ID | Reviewer | Severity | Tóm tắt | Quyết định | Thay đổi | Ghi chú |
|---|---|---|---|---|---|---|
| — | — | — | Chờ review | — | — | — |

---

## 4. Review vòng 2 — Q1-style

### 4.1. Reviewer 1 — Theory/method

- File review: `reviews/round2/q1_reviewer_1_method.md`
- Trạng thái: chờ chạy

### 4.2. Reviewer 2 — Systems/data/reproducibility

- File review: `reviews/round2/q1_reviewer_2_systems.md`
- Trạng thái: chờ chạy

### 4.3. Response matrix vòng 2

| Comment ID | Reviewer | Severity | Tóm tắt | Quyết định | Thay đổi | Ghi chú |
|---|---|---|---|---|---|---|
| — | — | — | Chờ review | — | — | — |

---

## 5. Quyết định kiến trúc

| ID | Ngày | Quyết định | Lý do | Trạng thái |
|---|---|---|---|---|
| ADR-001 | 28/10/2026 | Dùng thư mục độc lập thay Git branch | Repo hiện không phải Git repository | Accepted |
| ADR-002 | 28/10/2026 | Không dùng reasoner consistency làm kết luận dossier | Baseline BTO cho thấy khác biệt owlrl/HermiT | Accepted |
| ADR-003 | 28/10/2026 | Lưu raw/unit text, không dùng chung EMMO unit individual | Tránh inverse-functional conflict | Accepted |
| ADR-004 | 28/10/2026 | Bốn trạng thái, không ép dossier thành một nhãn | Phân biệt thiếu bằng chứng/không so sánh | Accepted |
| ADR-005 | 28/10/2026 | LLM ngoài core | Giảm rủi ro và giữ đánh giá tất định | Accepted |

---

## 6. Deviation log

| ID | Ngày | Kế hoạch gốc | Thay đổi | Lý do | Ảnh hưởng | Duyệt |
|---|---|---|---|---|---|---|
| — | — | — | — | — | — | — |

---

## 7. Câu hỏi mở cần reviewer/advisor trả lời

1. Novelty có đủ mạnh nếu bỏ yếu tố “evidence-carrying” và chỉ giữ comparability/evidence adequacy?
2. Bốn trạng thái có cần formal semantics chặt hơn không?
3. Có nên thêm baseline JSON để kiểm soát hiệu ứng biểu diễn RDF?
4. Có nên đổi tên từ “BESS” sang “battery technical dossier” để tránh overclaim?
5. 60 case synthetic có đủ cho benchmark, hay cần ít nhất 50% real/reconstructed?
6. Có nên bắt buộc nguồn pack thứ hai trước G3?
7. Có nên bỏ RQ4/expert review khỏi phạm vi 31/12 và chuyển sang sau?
8. Có nên công bố benchmark trước method paper?
