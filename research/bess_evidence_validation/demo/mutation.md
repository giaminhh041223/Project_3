# Hold-out mutation demo

`tools/mutate_cases.py` tạo `cases/holdout/H-001` từ B-001, chỉ ghi input, **không ghi labels**.

Hai operator:

1. `invalid_quantity_definition` — đổi `usable` thành `measured` (enum không hợp lệ).
2. `value_shift` — tăng raw value 3% để tạo ứng viên conflict.

Case holdout không được đưa vào benchmark; nó chỉ kiểm tra generator/hold-out path độc lập với test labels.

```powershell
& 'D:\Project_3\.venv-bto\Scripts\python.exe' tools/mutate_cases.py
```
