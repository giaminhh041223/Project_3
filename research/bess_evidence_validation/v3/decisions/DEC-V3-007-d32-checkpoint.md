# DEC-V3-007 — Mở rộng D3-2 cho trajectory checkpoint

**Ngày:** 01/11/2026  
**Trạng thái:** **Approved by owner 01/11/2026** (chọn phương án A khi đóng gate V2).  
**Sửa:** D3-2 trong `DEC-V3-002` (chu kỳ tham chiếu) — **chỉ thêm nhánh checkpoint**, không đổi nhánh per-cycle.  
**Căn cứ:** `v3/reviews/V2/review_v2.md` §5; dữ liệu Tier A hiện có là checkpoint (Oxford characterization mỗi 100 chu kỳ, ISU RPT mỗi 7 ngày).

---

## 1. Quyết định

D3-2 được áp dụng theo **hai nhánh**, phân biệt bằng trường `trajectoryKind` và `referenceCycle.method`:

| `trajectoryKind` | `referenceCycle.method` | `Q_ref` |
|---|---|---|
| `per-cycle` | `mean-3-cycles` | trung bình 3 chu kỳ hợp lệ đầu tiên (không đổi) |
| `checkpoint` | `first-checkpoint` | capacity tại **checkpoint hợp lệ đầu tiên** (trạng thái tươi), ghi rõ `checkpointIndex`/`cycle` |

Ràng buộc:

1. Không trộn hai nhánh trong một trajectory; không đổi `method` sau khi đã xem outcome.
2. `first-checkpoint` chỉ dùng khi dữ liệu là phép đo tham chiếu định kỳ (RPT/characterization), **không** dùng cho chuỗi per-cycle.
3. So sánh giữa hai nhánh (per-cycle vs checkpoint) vẫn là `not_comparable` nếu không khai báo/hiệu chỉnh rate–T (D3-6).
4. D1 (Q/1,1 Ah) không đổi; checkpoint không được dùng D1 trừ khi đối chiếu trực tiếp `cycle_life`.
5. Mọi record phải khai báo `trajectoryKind`, `referenceCycle.method`, và `definitionId = DEC-V3-002` (định nghĩa gốc) + `amendmentId = DEC-V3-007` nếu dùng nhánh checkpoint.

## 2. Hệ quả

- Oxford (Tier A, 8 cell) và ISU RPT (Tier A, 251 cell) **trở thành trajectory hợp lệ** với `first-checkpoint`.
- Severson vẫn per-cycle Tier B, `mean-3-cycles`.
- Gate V2 có thể đóng: model hỗ trợ cả hai nhánh, có fixture dương/âm cho cả hai.
- Không thay đổi D3-1, D3-3…D3-8; không mở RQ3.2.

## 3. Điều kiện xem lại

Nếu sau này có dữ liệu per-cycle Tier A, hoặc nếu việc so sánh checkpoint–per-cycle trở thành câu hỏi chính, phải mở DEC mới; không tự đổi `method` trong rule.

## 4. Ký

| Vai trò | Tên | Ngày | Chữ ký |
|---|---|---|---|
| Owner | Chủ dự án (R) — xác nhận qua phiên làm việc | 01/11/2026 | đã xác nhận (phiên 01/11/2026) |
| Advisor (nếu có) | — không có advisor | — | — |

**Đã ký bởi owner ngày 01/11/2026.**
