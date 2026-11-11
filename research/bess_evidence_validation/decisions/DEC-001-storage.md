# DEC-001 — Lưu trữ branch

**Ngày:** 28/10/2026  
**Trạng thái:** Accepted  
**Bối cảnh:** `D:\Project_3` không phải Git repository; cần lưu vết cho branch nghiên cứu.

## Quyết định

- Dùng thư mục độc lập `research/bess_evidence_validation/` làm branch nghiên cứu.
- Không tự khởi tạo Git/remote khi chưa có xác nhận.
- Dùng `MANIFEST.sha256`, snapshot JSON và ZIP package để kiểm tra tính toàn vẹn.
- Baseline `research/bto_reproduction/` chỉ đọc.

## Hệ quả

- Không có Git diff/rollback tự động.
- Mọi thay đổi lớn phải tạo snapshot/hash mới.
- Nếu người dùng đồng ý, có thể `git init` cục bộ sau mà không ảnh hưởng dữ liệu.
