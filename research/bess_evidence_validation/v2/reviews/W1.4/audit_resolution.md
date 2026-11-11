# W1.4 — Audit resolution after EDO/BDO pin

**Ngày:** 31/10/2026  
**Trạng thái:** AI audit technical; **IR người vẫn cần**. G1 chưa đóng.

| Finding | Xử lý | Trạng thái |
|---|---|---|
| F1 BDO Battery thiếu upper EDO/CHAMEO | Pin EDO 0.39 dependencies/reference/modules; W1.2 rev.2 copy class ancestors; Battery parent defined | Resolved ở subset; W1.2 cần re-review |
| F2 2 cạnh BTO→legacy-BDO không row | `bridge_mapping_v2.csv` 3 row (Battery/BatteryMeasurement/TimeSeries), status needs_review | Rows added; IR review |
| F3 Fixture→OutputCable rejected | Bỏ khỏi `mapping_v2.csv`; giữ seeAlso annotation | Resolved removal |
| F4 4 EDO bridge deferred | EDO 0.39 candidates defined; mapping vẫn deferred/needs_review, chưa accepted | Partially resolved |
| F4b 6 file pin là import stub | 7 file EDO 0.39 mới pin; `verify_pins.py` 57 file 0 fail; W0.2 ghi stub vs term | Pins fixed; W0.2 update |
| F5 VoltageSource→ReferenceSample | Giữ needs_review, không accepted | Open semantic decision |
| F6 legacy labels | Bridge rows dùng legacy label; ghi derived-from-IRI | Partially |
| F7 definition source comment | Ghi rõ cột definition là source comment | Documented |

## Còn mở

- IR người ký W1.4.
- W1.2 rev.2 re-review (1982 triple/116 restriction/28 dangling).
- 28 dangling refs và 5 mapping needs_review.
- W1.3 mapping 49 row + 3 bridge rows; verify 0 fail nhưng audit decisions chưa IR.

Không gọi G1/W1.4 đã đóng.
