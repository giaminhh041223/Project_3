# DEC-V2-007 — Provisional W2.1/W3.1 while G1 is open

**Ngày:** 31/10/2026  
**Trạng thái:** Accepted — project owner; provisional only  
**Liên quan:** `v2/TASK_STATUS.md`, `v2/reviews/W1.4/audit_pack.md`, `plan/v2/03_WORK_PACKAGES.md`

---

## 1. Quyết định

Trong lúc W1.4 chờ IR/AI audit, cho phép làm **W2.1 (CellModel/CellInstance)** và **W3.1 (claim schema v2)** ở chế độ **provisional**:

- Chỉ tạo model/schema/test, không tuyên bố G1 pass.
- Không mở W2.2 (module/pack/stack) vì cần G0.5b.
- Không mở W6/W7; không dùng real data.
- Mọi artefact ghi `provisional=true` hoặc trạng thái “Provisional”.
- Khi G1 đóng, review lại W2.1/W3.1 trước khi dùng trong engine.

## 2. Lý do

- W1.1–W1.3, W1.5–W1.7 đã Done — Proposed.
- W1.4 audit cần IR; AI audit chỉ là pre-screen.
- W2.1/W3.1 là schema/model độc lập, không cần dữ liệu thật, có thể làm trước để giảm critical path.

## 3. Giới hạn

- Không gọi G1/G2/G3 đã đóng.
- Không dùng W2.1/W3.1 để claim v2 implemented/validated.
- Không mở W2.2 khi G0.5b chưa có.
- Không thay human IR trong W1.4.
- Nếu W1.4 audit phát hiện mapping sai, W2.1/W3.1 phải sửa theo.

## 4. Hệ quả

- W2.1/W3.1 được mở provisional.
- W2.2/W3.2 trở đi chỉ mở sau khi G1 và dependency tương ứng đóng.
- TASK_STATUS ghi rõ provisional.
