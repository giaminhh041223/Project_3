# DEC-V3-006 — Mở "SoC reconstruction audit" (không phải RQ3.2)

**Ngày:** 01/11/2026  
**Trạng thái:** **Approved by owner 01/11/2026** — mở audit hẹp, không mở lại RQ3.2.  
**Liên quan:** `DEC-V3-005` (RQ3.2 đóng); `v3/data/register_v3.csv` (Oxford Tier A); `v3/analysis/EVIDENCE_DEPTH_v3.md` §4.  
**Không sửa:** D3-1…D3-8; v2.

---

## 1. Câu hỏi (hẹp, trả lời được bằng dữ liệu hiện có)

Khi suy SoC trong một chu kỳ xả bằng cách **tra OCV**, sai khác so với **coulomb count** là bao nhiêu, và sai khác đó thay đổi thế nào theo tuổi cell?

Đây là **audit sai khác giữa hai phương pháp tái tạo**, không phải kiểm SoC đo: không có BMS, không có ground truth, không mở RQ3.2.

## 2. Dữ liệu

- Oxford Battery Degradation Dataset 1 (Tier A): mỗi characterization có **C1dc** (xả 1C tới 2,7 V) và **OCVdc** (pseudo‑OCV 40 mA) trên **cùng cell, cùng thời điểm**.
- Chọn 3 characterization/cell (đầu, giữa, cuối) × 8 cell = 24 điểm đo; ghi rõ chu kỳ.

## 3. Phương pháp (chốt trước khi chạy)

1. `SoC_cc(t) = |q_dc(t)| / max|q_dc|` trong C1dc — biên chu kỳ xác định (đầy → cạn), nên dùng làm tham chiếu nội chu kỳ.
2. Đường OCV: từ OCVdc, lấy `SoC = |q|/max|q|`, nội suy `V → SoC` (đơn điệu, gộp điểm trùng V bằng trung bình).
3. Với mỗi mẫu C1dc: `SoC_ocv = interp(V)`, `Δ = SoC_ocv − SoC_cc` (điểm %).
4. Báo cáo **median |Δ|**, **p90 |Δ|**, **max |Δ|**; thêm **khoảng cách điện áp tại SoC 50%** (`V_1C − V_OCV`) để giải thích.
5. Không hiệu chỉnh, không fit, không chọn ngưỡng theo kết quả.

## 4. Không được claim

- Không gọi Δ là "sai số SoC" hay "độ chính xác estimator"; chỉ gọi là **sai khác giữa OCV-lookup và coulomb count**.
- Không suy cho EV/BMS/pack; không đưa SoC vào claim v3; không thay D3-7.
- Không dùng kết quả để mở RQ3.2.

## 5. Deliverable

- Script `v3/analysis/soc_reconstruction_audit.py` (tái lập, kiểm hash dataset).
- Bảng `v3/data/oxford_soc_audit.csv` (24 dòng) + tóm tắt trong báo cáo.
- Một mục "negative/limited result" nếu Δ lớn tới mức phương pháp OCV-lookup không dùng được trong cycling.

## 6. Điều kiện dừng

Nếu Δ bị chi phối hoàn toàn bởi polarization tới mức không tách được khỏi sai khác phương pháp → ghi **negative result**, dừng, không mở rộng.

## 7. Ký

| Vai trò | Tên | Ngày | Chữ ký |
|---|---|---|---|
| Owner | Chủ dự án (R) — xác nhận qua phiên làm việc | 01/11/2026 | đã xác nhận (phiên 01/11/2026) |
| Advisor (nếu có) | — không có advisor | — | — |

**Đã ký bởi owner ngày 01/11/2026.** Audit này **không** mở lại RQ3.2.
