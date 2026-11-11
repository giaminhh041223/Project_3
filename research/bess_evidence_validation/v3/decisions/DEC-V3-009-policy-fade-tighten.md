# DEC-V3-009 — Siết dung sai tương đối của fade rule (10% → 5%)

**Ngày:** 01/11/2026  
**Trạng thái:** **Approved by owner 01/11/2026** — sửa POL‑V3‑001 (fade), hiệu lực ngay; các ngưỡng khác giữ nguyên.  
**Căn cứ:** benchmark V4 (12 bundle/54 claim) — 2 claim `inconsistent` bị engine trả `consistent` vì `measured + 5 điểm %` vẫn nằm trong 10% tương đối khi fade lớn (b‑02, b‑05).  
**Liên quan:** `DEC-V3-008` (duyệt POL‑V3‑001), `v3/reviews/V4/review_v4.md` §6.

---

## 1. Thay đổi

| Tham số | Cũ | Mới |
|---|---|---|
| `fade.relativeTolerance` | 0,10 | **0,05** |

- Giữ nguyên `fade.absoluteTolerancePctPoints = 1,0` và logic **OR** (abs ≤ 1,0 **hoặc** rel ≤ 5%).
- Giữ nguyên comparability (rate 10%, T ±2 °C) và conflict (1,0 điểm %).

## 2. Lý do

- Với fade ~40–60%, 5 điểm % chỉ là 8–12% tương đối; ngưỡng 10% khiến sai khác 5 điểm % được coi là "khớp" — quá rộng so với ngưỡng tuyệt đối 1,0 điểm %.
- 5% tương đối vẫn đủ rộng cho sai số làm tròn/dung sai đo (fade 20% → 1 điểm %), nhưng không nuốt sai khác 5 điểm % ở fade lớn.
- Thay đổi **trước khi chốt kết quả benchmark**, không dựa trên việc "chọn ngưỡng cho đẹp": lỗi được phát hiện bởi nhãn tác giả độc lập với engine, và cả hai chiều (giữ/siết) đều được công bố trong review V4.

## 3. Hệ quả

- Policy version `1.1.0`; mọi trace mới ghi `policyId = POL-V3-001` + `policyVersion`.
- Chạy lại toàn bộ benchmark; kết quả mới ghi đè `v3/results/coverage/` kèm ghi chú phiên bản policy.
- 116 test regression phải pass lại; nếu test cũ phụ thuộc 10% thì sửa test theo policy mới, không sửa policy để test pass.

## 4. Ký

| Vai trò | Tên | Ngày | Chữ ký |
|---|---|---|---|
| Owner | Chủ dự án (R) — xác nhận qua phiên làm việc | 01/11/2026 | đã xác nhận (phiên 01/11/2026) |
| Advisor (nếu có) | — không có advisor | — | — |

**Đã ký bởi owner ngày 01/11/2026.**
