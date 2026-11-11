# W0.3 — Review resolution

**Ngày:** 31/10/2026  
**Verdict cuối:** **Done — inventory, không phải verified data**  
**Điều kiện giữ trạng thái:** register là source of truth; mọi thay đổi nguồn phải cập nhật CSV + hash, không sửa tay ngoài file.

## 1. Đối chiếu review

| Vấn đề | Cách xử lý | Trạng thái |
|---|---|---|
| CSV lệch field, thiếu hash/retrievedAt/allowed_for_release | Rewrite 22 dòng × 22 cột; quote-aware; `file_sha256`, `retrieved_at`, `allowed_for_release` | Đã sửa |
| Licence evidence yếu (Lecu, HUST/Attia/SNL) | Ghi `pending`/`unknown` thay vì suy đoán; `license_evidence` trỏ nguồn đã đọc | Đã sửa |
| BTO separator bị gắn CC BY của paper | Đổi thành `method-only`; licence paper tách khỏi dữ liệu | Đã sửa |
| Thiếu BTO/BattINFO stack components | Thêm BDO 0.18.6/0.21, EDO 0.31.1/0.39, CHAMEO, EMMO, QUDT; cột `stack` | Đã sửa |
| Pending lẫn vào core/baseline | `access_status` + `usage_decision` tách verified/pending/partial/facts-only/reference-only | Đã sửa |
| 0 real measured nhưng WBS giả định có | Ghi rõ 0 usable measured; `pair_register.csv` 17 cột/0 dòng | Đã sửa |
| G0.5a/b không encode vào WBS | G0.5a trước W6; G0.5b trước W2.2/W6.4/W7.2 | Đã sửa |
| 31/12 bị hiểu là real validation | Chỉ v1 final + W0 protocol/pins/register | Đã sửa |

## 2. Giới hạn còn lại

- 0 real measured pair; Oxford chỉ là 1 record `real_source_recorded`.
- Lecu/Severson, HUST, Attia, SNL, de la Vega: chưa licence/hash → không dùng làm target.
- BYD/Pylontech: `real_published`, không phải measured; không có pack/BESS log.
- `pair_register.csv` rỗng là trạng thái đúng, không phải thiếu việc.

## 3. Không được gọi

- Không gọi W0.3 là “data available”, “verified dataset”, “external validity”.
- Không dùng inventory để suy ra benchmark khả thi; target 20/80/60 vẫn phụ thuộc G0.5a/b.

## 4. Điều kiện mở lại

- Có nguồn mới được verify (licence + hash + locator) → thêm dòng, không sửa dòng cũ.
- Campaign thay đổi hoặc licence bị thu hồi → cập nhật `usage_decision` và `allowed_for_release`.
- Mỗi lần đổi phải chạy lại kiểm tra 22 cột và ghi ngày.
