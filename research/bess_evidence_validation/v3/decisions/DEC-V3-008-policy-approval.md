# DEC-V3-008 — Duyệt rule policy POL-V3-001

**Ngày:** 01/11/2026  
**Trạng thái:** **Approved by owner 01/11/2026** — POL‑V3‑001 từ `provisional` → `approved`; gate V3 đóng ở mức kỹ thuật.  
**Phạm vi:** tolerance của rule engine v3 (V3.1–V3.3). Không sửa D3‑1…D3‑8; không mở RQ3.2.  
**Căn cứ:** `v3/reviews/V3/review_v3.md`; WBS V3.2 ("tolerance khai báo trước"); 116 test regression.

---

## 1. Giá trị được duyệt

| Nhóm | Tham số | Giá trị | Dùng ở |
|---|---|---|---|
| Comparability | `rateRelativeTolerance` | **0,10** (10% tương đối) | V3.1 |
| Comparability | `temperatureToleranceC` | **±2,0 °C** | V3.1 |
| Comparability | `requireSameReferenceMethod` | **true** | V3.1 |
| Comparability | `requireStageOverlap` | **true** | V3.1 |
| Comparability | `tierMismatchComparable` | **true** (ghi nhận, không chặn) | V3.1 |
| Fade | `absoluteTolerancePctPoints` | **1,0 điểm %** | V3.2 |
| Fade | `relativeTolerance` | **0,10** | V3.2 |
| Conflict | `absoluteTolerancePctPoints` | **1,0 điểm %** | V3.3 |

## 2. Lý do chọn

- Rate 10%: phân biệt được "5.2C" và "4.8C" (khác ~8%) nhưng tách "1C" khỏi "4C"; không gộp các protocol khác nhau.
- Nhiệt độ ±2 °C: rộng hơn sai số buồng (Oxford 39,5–42,9 °C; ISU 30 °C), hẹp hơn khác biệt 15 °C vs 25 °C của SNL.
- Fade 1,0 điểm % hoặc 10%: cùng bậc với sai khác D1/D2 (median 2 chu kỳ, tối đa 35 chu kỳ ≈ vài điểm %) nên không che mất khác biệt định nghĩa.
- Conflict cùng ngưỡng fade để hai claim "consistent" không mâu thuẫn âm thầm.

## 3. Hệ quả

- Engine dùng đúng các ngưỡng này; mọi trace ghi `policyId = POL-V3-001`.
- Đổi bất kỳ ngưỡng nào phải: tạo DEC mới → sửa `policy_v3.json` → chạy lại 116 test + ghi trace mới. Không được sửa policy để hợp thức hoá một kết quả cụ thể (RK‑V3‑01).
- Gate V3 đóng ở mức kỹ thuật; chưa có benchmark (V4) và chưa có IAA người.

## 4. Ký

| Vai trò | Tên | Ngày | Chữ ký |
|---|---|---|---|
| Owner | Chủ dự án (R) — xác nhận qua phiên làm việc | 01/11/2026 | đã xác nhận (phiên 01/11/2026) |
| Advisor (nếu có) | — không có advisor | — | — |

**Đã ký bởi owner ngày 01/11/2026.**
