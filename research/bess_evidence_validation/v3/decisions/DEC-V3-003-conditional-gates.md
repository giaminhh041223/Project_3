# DEC-V3-003 — Gate có điều kiện khi không bố trí được IR người

**Ngày:** 01/11/2026  
**Trạng thái:** **Approved by owner 01/11/2026** (chỉ đạo trong phiên: "các task IR đang không bố trí được người review độc lập thì tạm bỏ qua và gate có điều kiện để tiếp tục hoàn thành")  
**Phạm vi:** các task cần **independent reviewer (IR) người** trong v2 và v3; **không** áp dụng cho second rater/nhãn IAA của G6, không áp dụng cho advisor.  
**Căn cứ:** `v2/TASK_STATUS.md` (G1 mở vì W1.4 chưa có IR), `v3/TASK_STATUS.md` (V0.3 cần review độc lập), `plan/v3/01_WBS.md` V1.3 (audit mapping cần IR).

---

## 1. Quyết định

Khi **không có IR người** trong thời hạn của đồ án, các gate phụ thuộc IR được đóng **có điều kiện**, không đóng tuyệt đối:

| Gate | Trạng thái mới | Điều kiện |
|---|---|---|
| v2 **G1** (ontology/mapping) | **Closed — conditional (G1c)** | các verifier kỹ thuật pass; mapping/coverage có artefact; 7 gap version + 1 import thiếu được ghi, không giấu; mọi kết luận gắn nhãn "AI-assisted, no human IR" |
| v3 **V0** | **Closed — conditional (V0c)** | DEC-V3-001/002 đã ký; register + risk + freeze protocol có artefact; risk register chưa review người → gắn nhãn |
| v3 **V1.3** (audit mapping) | **IR-DEFERRED** | được làm ở mức technical audit; không được gọi là "mapping approved"; phải có bảng IR-deferred |
| v2 **G3/G6**, IAA nhãn | **Không đổi** | vẫn cần người; DEC này **không** miễn second rater hay nhãn người |

**Không** đóng có điều kiện cho: G0.5a (people NO-GO), G0.5b (campaign 2), G6 (nhãn/IAA), bất kỳ gate nào cần dữ liệu BMS.

## 2. Điều kiện kèm theo (bắt buộc)

1. **Nhãn trung thực:** mọi artefact/gate đóng theo DEC này phải ghi `reviewLevel: AI-assisted technical review; no human IR`. Không được viết "approved", "validated", "independent review passed".
2. **Không dùng để công bố:** kết quả dưới G1c/V0c chỉ dùng nội bộ và cho báo cáo tiến độ; nếu nộp báo cáo khoa học hoặc gửi ra ngoài, phải có IR trước.
3. **Không nới dữ liệu:** giữ nguyên luật licence/hash/locator; không dùng nguồn chưa xác minh licence làm measurement.
4. **Không đổi định nghĩa sau outcome:** các định nghĩa D3-1…D3-8 vẫn chỉ được sửa bằng DEC trước V1 (DEC-V3-002 §5).
5. **Đăng ký IR-deferred:** mọi mục defer phải nằm trong bảng §4, có ID, artefact, điều kiện mở lại.

## 3. Hệ quả

- v2 được mở W2/W3 phần không phụ thuộc dữ liệu; W2.2 vẫn chặn bởi G0.5b; W6 vẫn chặn bởi G6.
- v3 được mở V1 (V1.1 pin stub, V1.2 mapping, V1.4 SHACL, V1.5 CQ) với V1.3 ở mức technical audit.
- **Không** thay đổi kết luận của bất kỳ review kỹ thuật nào; chỉ thay điều kiện đóng gate.

## 4. Sổ IR-deferred (mở lại khi có người)

| ID | Gate/task | Artefact cần IR | Trạng thái | Điều kiện mở lại |
|---|---|---|---|---|
| IR-D1 | v2 W1.4 / G1 | `v2/reviews/W1.4/mapping_review.md`, `audit_sheet.csv` (44 accepted/…) | Deferred | có IR người ký từng row hoặc overlay `reviewer=<tên>` |
| IR-D2 | v3 V0.3 | `v3/decisions/RISK_REGISTER_V3.md` | Deferred | IR review 8 risk + close condition |
| IR-D3 | v3 V1.3 | `v3/reviews/mapping_review_v3.md` (chưa tạo) | Deferred | IR audit ≥30% asserted + 100% alias/bridge |
| IR-D4 | v2 G1 (import gap) | `v2/tbox/import_coverage.json` (7 gap version + 1 thiếu) | Deferred | IR/owner quyết pin thêm hay chấp nhận alias |

**Mở lại bắt buộc khi:** có IR người; hoặc trước khi nộp báo cáo khoa học/gửi ra ngoài; hoặc trước G6/G8. Khi mở lại, nếu IR không đồng ý, gate **re-open** và artefact bị sửa theo kết luận IR; mọi claim đã công bố trước đó phải ghi rõ là provisional.

## 5. Rủi ro được chấp nhận

- Rủi ro chính: lỗi mapping/định nghĩa không được phát hiện bởi người → giảm thiểu bằng verifier máy, self-test, và nhãn "no human IR".
- Rủi ro thứ hai: trượt mốc nếu chờ IR → DEC này đánh đổi **tiến độ** lấy **mức chắc chắn**, có ghi nhận; không đánh đổi dữ liệu/đạo đức.
- Đã thêm `RK-V3-09` (IR deferred) vào `RISK_REGISTER_V3.md`.

## 6. Ký

| Vai trò | Tên | Ngày | Chữ ký |
|---|---|---|---|
| Owner | Chủ dự án (R) — xác nhận qua phiên làm việc | 01/11/2026 | đã xác nhận (phiên 01/11/2026) |
| Advisor (nếu có) | — không có advisor | — | — |

**Đã ký bởi owner ngày 01/11/2026.** Không thay thế IR người; chỉ cho phép đóng gate có điều kiện và ghi nợ IR trong §4.
