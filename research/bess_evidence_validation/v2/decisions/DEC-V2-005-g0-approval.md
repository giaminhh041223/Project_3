# DEC-V2-005 — G0 approval (self-approved)

**Ngày:** 31/10/2026  
**Người duyệt:** chủ dự án, xác nhận qua phiên làm việc  
**Trạng thái:** G0 closed — self-approved; independent advisor vẫn chưa có  
**Liên quan:** `DEC-V2-001-scope.md`, `v2/TASK_STATUS.md`, `plan/v2/03_WORK_PACKAGES.md`

---

## 1. Điều kiện đã xác nhận

| Điều kiện | Xác nhận |
|---|---|
| v2 là inheritance + real-data validation, không phải dự án mới; giữ non-goals | Có |
| v1.0 là regression baseline | Có |
| SoH/SoC thuộc v3; không đưa estimator vào v2 | Có |
| Giữ gate G0/G0.5; không mở W1–W6 trước gate tương ứng | Có |

## 2. Quyền dữ liệu

- Được tải/đọc Lecu/Severson ở local để kiểm feasibility và tạo pair.
- Phải ghi licence, DOI, hash; không tái phân phối nếu licence không cho.
- Chưa có licence data đầy đủ; mọi pair phải qua G0.5a.
- Campaign 2 (HUST/Attia/SNL) chưa được cấp quyền tải; G0.5b vẫn mở.

## 3. Người chấm

- Chưa có second rater độc lập.
- G0.5a chưa đóng; G6 chưa thể đóng.
- Không dùng AI thay IAA.
- Nếu không có rater, nhãn chỉ là author-adjudicated; G6 fail.

## 4. Quyết định

1. G0 được đóng để mở **W1.1/W1.2**.
2. W0.6 được phép chạy **partial**: licence/hash Lecu/Severson + pair pilot; chưa thể Done vì thiếu rater/campaign 2.
3. W6 vẫn bị chặn bởi G0.5a/b.
4. Không có tuyên bố approved/validated cho v2; G0 chỉ là scope gate.

## 5. Giới hạn

Đây là **self-approval** của chủ dự án, không phải independent advisor review. Các review độc lập W0.1–W0.5 vẫn giữ giá trị kỹ thuật, nhưng không thay thế advisor/IR cho G0.5a/G6.

## 6. Hệ quả

- W1.1 và W1.2 được mở.
- W0.6 partial được mở, không chặn W1.
- G0.5a/b, G6 vẫn mở.
