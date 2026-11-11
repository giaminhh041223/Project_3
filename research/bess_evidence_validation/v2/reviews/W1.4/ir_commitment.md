# W1.4 — IR commitment & scope

**Ngày:** 31/10/2026  
**Trạng thái:** AI-assisted technical audit **đã hoàn tất** (xem `mapping_review.md`, `audit_sheet.csv`, `audit_findings.json`); **IR người vẫn chưa có tên/COI/chữ ký** → W1.4 **chưa Done**, G1 **chưa đóng**. AI không ký thay IR.
**Việc còn lại của IR người:** (1) xác nhận 6 row ngoài `accepted` (1 rejected, 5 needs_review); (2) quyết 4 điểm bất đồng §6 của `mapping_review.md`; (3) ký `ir_commitment.md` §1 và overlay `reviewer=<tên>` lên `audit_sheet.csv`.

## 1. Thông tin IR

| Trường | Giá trị |
|---|---|
| Họ tên | ____________________ |
| Đơn vị | ____________________ |
| Vai trò | Independent reviewer (mapping) |
| COI | Không là author/advisor đã duyệt rule; ghi rõ nếu có |
| Thời gian cam kết | ~8h |
| Ngày bắt đầu / hoàn tất | ____ / ____ |
| Chữ ký | ____________________ |

## 2. Phạm vi

- Input: `v2/tbox/mapping_v2.csv` 50 row; `mapping_manifest.json`; `audit_sheet.csv`; `audit_pack.md`.
- Kiểm tối thiểu 29 row: 100% alias/bridge/semantic-flag + ≥30% asserted.
- Quyết định mỗi row: `accepted | needs_review | rejected`.
- Kiểm 3 BTO legacy BDO bridge chưa map, 4 EDO deferred, 4 semantic flag, 5 cạnh BDO→EDO gap.
- Không dùng AI làm người ký; AI chỉ pre-screen.

## 3. Output

- `v2/reviews/W1.4/audit_sheet.csv` đã điền.
- `v2/reviews/W1.4/audit_report.md` có precision/coverage, disagreement, gap, signature/date.
- Cập nhật `mapping_v2.csv` review_status/reviewer/review_notes sau audit.

## 4. Điều kiện G1

- W1.4 audit report có chữ ký IR.
- W1.5/W1.6/W1.7 đã Done — Proposed.
- Không có accepted row thiếu evidence.
- G1 chỉ đóng sau khi các điều kiện trên thỏa; W2 chưa mở trước G1.
