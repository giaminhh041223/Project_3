# Comparability policy — MVP

## Nguyên tắc

- Không có default tolerance toàn cục.
- Trục bắt buộc được khai báo theo policy, không theo claim.
- Thiếu trục bắt buộc → `insufficient_evidence`.
- Có trục nhưng mismatch ngoài tolerance → `not_comparable`.
- Tất cả trục bắt buộc khớp → `comparable`; R06 mới được chạy.
- Không dùng transitivity/group comparability.

## Policies dùng trong MVP

| Policy | Required axes | Tolerance |
|---|---|---|
| `policy-byd-energy` | temperatureC, cRate, socWindow | T ±2 °C; C-rate ±0.05 |
| `policy-temp-crate` | temperatureC, cRate, socWindow, method | T ±2 °C; C-rate ±0.05 |
| `policy-method` | method | exact |
| `policy-general` | none | không dùng cho R05 |

## Ví dụ

- 25 °C vs 15 °C với policy ±2 °C → `not_comparable`.
- 25 °C vs 25 °C nhưng thiếu cRate → `insufficient_evidence`.
- datasheet vs test method với policy method exact → `not_comparable`.
- 5.12 vs 5.0 kWh trong cùng context, value tolerance 2% → `inconsistent` ở R06.
- 5.12 vs 5.11 kWh trong cùng context → `consistent` ở R06.

## Giới hạn

- Chưa có uncertainty propagation.
- Chưa có temporal/age window.
- Chưa có group/transitivity.
- Tolerance hiện là policy/fixture, chưa phải tiêu chuẩn miền được chuyên gia phê duyệt.
