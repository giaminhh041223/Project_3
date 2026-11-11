# DEC-V3-005 — Đóng RQ3.2 (SoH/SoC ước lượng) trong phạm vi đồ án

**Ngày:** 01/11/2026  
**Trạng thái:** **Approved by owner 01/11/2026 — RQ3.2 đóng trong phạm vi đồ án.**  
**Phạm vi:** RQ3.2 của v3.0 (`plan/v3/00_SCOPE.md` §1); không ảnh hưởng RQ3.1, không sửa v2.  
**Căn cứ:** `v3/analysis/EVIDENCE_DEPTH_v3.md` §4; `v3/data/register_v3.csv` (10/10 `has_bms_ground_truth=no`); danh sách study BatteryArchive (CALCE, HNEI, ISU‑ILCC, ORNL, Oxford, SNL, UL‑PUR, MICH — tất cả lab cycling); `DEC-V2-001-scope.md` §35.

---

## 1. Vấn đề

RQ3.2 hỏi: *SoH/SoC **ước lượng** có thể được validate không, với điều kiện dữ liệu nào — và khi nào phải từ chối?* Điều kiện đã ghi trong scope là **BMS/charger + ground truth**. Tính đến 01/11/2026:

- **0/9 nguồn** trong register có BMS/charger hoặc SoC đo;
- toàn bộ nguồn công khai đã kiểm là **lab cycling** (cycler + buồng nhiệt), không có log xe/hệ thống;
- SoC trong Severson/Oxford chỉ là **đại lượng tái tạo** từ coulomb count, không có ground truth để kiểm sai số tích lũy.

Giữ RQ3.2 mở trong tình trạng này nghĩa là hoặc (a) không làm gì, hoặc (b) làm rồi gọi tái tạo là "ước lượng" — cả hai đều không trung thực.

## 2. Quyết định

1. **Đóng RQ3.2** trong phạm vi đồ án đến hết 31/12/2026. Không có claim, rule, shape hay benchmark nào của v3 được sinh ra cho SoC/SoH **ước lượng**.
2. **Cấm** dùng SoC tái tạo (coulomb count) như SoC đo, cấm suy SoC/SoH cho module/pack/BESS, cấm gọi kết quả reconstruction là "estimate validated".
3. Mọi claim loại SoC/SoH ước lượng trong v3 phải trả `insufficient_evidence` — không có ngoại lệ.
4. Ghi vào báo cáo: RQ3.2 là **future work**, kèm điều kiện mở lại ở §3.

## 3. Điều kiện mở lại (phải có đủ)

| # | Điều kiện | Vì sao |
|---|---|---|
| 1 | Log BMS/charger có timestamp, dòng, áp, nhiệt, SoC hiển thị | Không có thì không có "estimate" để so |
| 2 | Phép đo dung lượng độc lập (RPT/capacity check) cùng cell, khai báo rate/T | Ground truth cho SoH |
| 3 | Protocol kiểm sai số (đồng bộ thời gian, nhiệt độ, sai số cảm biến) | Nếu không, sai số estimator không tách được khỏi sai số log |
| 4 | Một `DEC-V3-00x` mới của owner | Không tự mở lại bằng miệng |

## 4. Thay thế hẹp (không bắt buộc, không phải RQ3.2)

Có thể làm một **"SoC reconstruction audit"** trên dữ liệu hiện có: dùng pseudo‑OCV của Oxford để kiểm sai số của tái tạo coulomb count, ghi rõ đây là **audit phương pháp tái tạo**, không phải validate SoC. Nếu owner muốn, tách thành `DEC-V3-006`; **không** tính vào RQ3.2 và không tạo claim SoC.

## 5. Hệ quả

- v3 chỉ còn **RQ3.1** (claim suy giảm từ evidence chuỗi) — vẫn đủ cho V1–V3.
- Báo cáo có mục "RQ3.2 — closed by data unavailability", tránh bị đọc là bỏ sót.
- Không thay đổi D3-1…D3-8; không sửa v2.

## 6. Ký

| Vai trò | Tên | Ngày | Chữ ký |
|---|---|---|---|
| Owner | Chủ dự án (R) — xác nhận qua phiên làm việc | 01/11/2026 | đã xác nhận (phiên 01/11/2026) |
| Advisor (nếu có) | — không có advisor | — | — |

**Đã ký bởi owner ngày 01/11/2026.** RQ3.2 đóng; mọi claim SoC/SoH ước lượng trong v3 phải trả `insufficient_evidence`. Audit thay thế hẹp nằm ở `DEC-V3-006` (không tính là RQ3.2).
