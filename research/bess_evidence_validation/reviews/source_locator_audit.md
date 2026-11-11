# Source-locator audit — MVP

**Ngày:** 28/10/2026  
**Người thực hiện:** author self-audit  
**Độc lập:** không; đây không phải independent annotation study.

Mục đích: kiểm tra 10 claim thuộc bundle real/reconstructed có locator mở đúng đoạn/bảng/hàng chứa giá trị. Không kiểm tra OCR/ingestion vì MVP không có ingestion.

| # | Claim | Source | Locator audited | Kết quả | Ghi chú |
|---|---|---|---|---|---|
| 1 | `byd-stack-usable-energy` | BYD datasheet V1.0 | p.2, technical parameters | correct | 5.12 kWh, 100% DOD/0.2C/25 °C |
| 2 | `byd-stack-nominal-voltage` | BYD datasheet V1.0 | p.2, technical parameters | correct | 204.8 V |
| 3 | `byd-stack-max-current` | BYD datasheet V1.0 | p.2, technical parameters | correct | 25 A |
| 4 | `byd-stack-mass` | BYD datasheet V1.0 | p.2, technical parameters | correct | 91 kg |
| 5 | `byd-module-usable-energy` | BYD datasheet V1.0 | p.2, module HVS parameters | correct | 2.56 kWh |
| 6 | `byd-module-nominal-voltage` | BYD datasheet V1.0 | p.2, module HVS parameters | correct | 102.4 V |
| 7 | `ox-study-capacity` | Oxford Readme.txt | Test subjects line | correct | 740 mAh is README-declared, not measured |
| 8 | `ox-branch-charge` | ExampleDC_C1.mat | `ch.q[839]` | correct | 345.193 mAh accumulated branch charge |
| 9 | `ox-voltage` | ExampleDC_C1.mat | `ch.v[839]` | correct | 4.19986 V |
| 10 | `ox-temperature` | ExampleDC_C1.mat | `ch.T[839]` | correct | 40.663 °C; sensor basis unresolved |

## Kết luận

- 10/10 locator kiểm được ở mức source-to-claim.
- Không có claim nào được xác nhận là phép đo độc lập của pack/BESS.
- Audit này không chứng minh annotation đầy đủ, không đo inter-annotator agreement, và không thay thế ingestion study.
- `ox-study-capacity` giữ `published`/`test-reference`, không nâng thành measured/rated.
