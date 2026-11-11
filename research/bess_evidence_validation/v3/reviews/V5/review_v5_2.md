# V5.2 — Ablation: D1 vs D2 và stage-aware vs stage-blind

**Ngày:** 01/11/2026  
**Trạng thái:** **Done — Proposed.** Kết quả **âm tính** trên benchmark hiện tại, đã ghi rõ nguyên nhân và đề xuất sửa benchmark.  
**Artefact:** `v3/bench/ablation_v3.py`, `v3/results/ablation/{ablation.json,ablation.md}`; policy v1.1.0.

## 1. D1 vs D2 (Severson per-cycle, 24 claim)

- Đổi SoH sang D1 (`Q/1,1 Ah`), giữ nguyên claim, chạy lại fade rule: **0/24 claim đổi trạng thái**.
- **Nguyên nhân toán học:** fade theo % là **tỉ lệ**, nên nhân tử không đổi (D1 và D2 chỉ khác hằng số chuẩn hoá) → `(Q0−Qk)/Q0` không đổi. D1/D2 chỉ đổi **ngưỡng EOL/stage** và **số chu kỳ EOL**, không đổi fade % giữa hai mốc.
- Hệ quả: muốn ablation D1/D2 có ý nghĩa phải dùng **claim cycle-life/EOL** (ví dụ "EOL tại chu kỳ X"), nơi chênh lệch D1↔D2 tới 35 chu kỳ như spike đã chỉ ra — benchmark hiện chưa có claim loại này.
- Giới hạn: D1 chỉ có nghĩa khi 1,1 Ah là dung lượng danh định (Severson); không áp cho Oxford/ISU.

## 2. Stage-aware vs stage-blind (66 cặp record)

- Bỏ yêu cầu `requireStageOverlap`: **0/66 cặp đổi trạng thái**.
- Nguyên nhân: các trajectory dài (Severson tới EOL; ISU 30 RPT đầu) đều phủ **BOL và MOL**, nên cặp nào cũng giao stage; trục stage không bao giờ là yếu tố quyết định.
- Hệ quả: benchmark hiện **không kiểm được** giá trị của stage-aware comparability. Cần bổ sung cặp **BOL-only vs EOL-only** (ví dụ RPT đầu đời vs RPT cuối đời của hai cell khác nhau) để trục này có tác dụng.

## 3. Kết luận

- Ablation trung thực: **hai trục hiện không tạo khác biệt**; đây là khuyến nghị sửa **V4.2 benchmark rev.2** (thêm claim EOL/cycle-life + cặp stage-disjoint), không phải bằng chứng rule sai.
- Không sửa policy hay rule trong bước này; mọi thay đổi benchmark phải freeze lại (`FRZ-V3-002`) trước khi báo cáo số mới.
- Chưa có IAA; không gọi validated.
