# DEC-V3-001 — v3.0 scope: aging-aware claim validation

**Ngày:** 31/10/2026; ghi nhận chỉ đạo 01/11/2026  
**Trạng thái:** **Approved by owner 01/11/2026 — V0/V1 được mở; advisor vắng (không có)**  
**Người đề xuất:** R  
**Phạm vi:** v3.0, chạy song song v2 nhưng không sửa `v2/`  
**Căn cứ:** yêu cầu owner 31/10/2026; `plan/v3/00_SCOPE.md`; spike `v3_spike/README.md`; `DEC-V2-001` §35

---

## 1. Quyết định

Mở v3.0 ở phạm vi **aging-aware claim validation**, ưu tiên RQ3.1:

- **RQ3.1:** kiểm chứng claim suy giảm (capacity trajectory, cycle life, knee, SoH@cycle N) từ evidence chuỗi, với 4 trạng thái và không suy cell→pack.
- **RQ3.2 (conditional):** chỉ mở SoH/SoC **ước lượng** khi có BMS/charger + ground truth; nếu không, đóng.

Đây là **ngoại lệ có kiểm soát** so với `DEC-V2-001` §35: v3 được phép chạy V0–V3 song song trước v2 G6, nhưng **không** thay thế v2, không sửa file v2, không dùng v3 để claim v2 đã validated. V4 vẫn chờ G0.5b + dữ liệu BMS.

## 2. Đơn vị và giới hạn

- Claim v3 là trajectory/stage claim, không phải claim một điểm.
- Evidence là chuỗi cycle-level + reference performance test, có locator/hash.
- Giữ 4 trạng thái v2: `consistent / inconsistent / not_comparable / insufficient`.
- Không gán LLI/LAM/SEI nếu thiếu evidence loại.
- Không suy module/pack/BESS từ cell.
- Không sửa `v2/schema`, `v2/shapes`, `v2/rules`, `v2/benchmark`, `mapping_v2.csv` ngoài action đã có owner/IR.

## 3. Điều kiện dữ liệu

| Điều kiện | Hiện tại | Chặn |
|---|---|---|
| Trajectory cell-level có locator/hash | Có: Severson 47 cell, CC BY 4.0 | — |
| ≥2 campaign độc lập | Chưa (G0.5b) | V4/generalization |
| BMS/charger + ground truth cho SoC | Chưa | RQ3.2 |
| Metadata cell đầy đủ | Một phần | V2 fixtures |
| Ontology term lão hóa có nguồn | Chưa; EDO stub đã được pin thêm nhưng term lão hóa chưa audit | V1 |

## 4. Gate

| Gate | Điều kiện |
|---|---|
| V0 | D3-1…D3-4, D3-6…D3-8 freeze; data register v3; DEC-V3-001/002 ký |
| V1 | Ontology mở rộng pin + audit IR người + SHACL/CQ v3 |
| V2 | Trajectory/stage model + fixtures; không cell→pack |
| V3 | Engine + regression + abstention; chưa benchmark |
| V4 | Benchmark freeze + IAA người; chờ G0.5b + BMS nếu RQ3.2 |
| V5 | External + ablation + draft |

## 5. Không thuộc v3

- Estimator production/RUL, tích hợp BMS, chứng nhận.
- Chẩn đoán cơ chế lão hóa không evidence.
- Sửa trực tiếp v2.
- Gọi spike là validation/benchmark.

## 6. Ký

| Vai trò | Tên | Ngày | Chữ ký |
|---|---|---|---|
| Owner | Chủ dự án (R) — xác nhận qua phiên làm việc | 01/11/2026 | đã xác nhận (phiên 01/11/2026) |
| Advisor (nếu có) | — không có advisor | — | — |

**Đã ký bởi owner ngày 01/11/2026** (xác nhận qua phiên làm việc). Ký DEC này **không** cho phép gọi v3 là validated/approved học thuật, không thay IR người cho V0.3/V1.3, và không mở V4 (vẫn chờ G0.5b + dữ liệu BMS). Advisor không có nên cột advisor để trống, không suy diễn là đã xác nhận.

## 7. Ghi nhận chỉ đạo 01/11/2026

- Nguồn: yêu cầu trực tiếp của owner trong phiên làm việc ngày 01/11/2026.
- Hiệu lực: mở V0 (V0.1–V0.4) và V1 (sau khi DEC-V3-002 ký) để tạo artefact; v2 tiếp tục W1.2/W3, không sửa nội dung v2 ngoài phạm vi task.
- Không có hiệu lực: mở V4–V5, gọi v3 là benchmark/validation, hoặc dùng v3 để claim v2 đã validated.
- Còn thiếu: advisor (không có); IR người cho V0.3/V1.3 (đã defer bằng DEC-V3-003).
