# Comparability policy v2 — W0.6 A123 pilot

**Ngày:** 31/10/2026  
**Phạm vi:** 3 pair A123 APR18650M1A trong W0.6; không phải policy cho toàn benchmark.  
**Liên quan:** `v2/protocol/benchmark_protocol_v2.md` §1–3; `DEC-V2-006`.

---

## 1. Nguyên tắc

- Không so sánh giá trị nếu definition hoặc context khác mà không ghi rõ.
- `not_comparable` là finding hợp lệ; không ép thành `inconsistent`.
- `source_native` chỉ dùng khi claim/measurement nguồn thực sự lệch/thiếu; không do author sửa.
- Tolerance phải chốt trước khi xem kết quả; policy này chốt trước khi ghi pair.
- Không dùng SoC/SoH; không suy cell→pack.

## 2. Policy theo quantity

| Quantity | Claim | Measurement | Điều kiện bắt buộc | Tolerance | Nếu thiếu |
|---|---|---|---|---|---|
| Capacity | nominal/rated capacity Ah | QDischarge cycle 1, Ah | C-rate, temperature, charge regime, cutoff | ±2% relative nếu cùng điều kiện | descriptive-only nếu claim không nêu; không quality-qualified |
| Voltage | nominal voltage V | mean discharge voltage V | định nghĩa nominal vs average, C-rate, temperature | ±2% chỉ khi cùng định nghĩa | `not_comparable` nếu nominal vs average |
| Cycle life | cycles đến EOL | cycle_life field, cycles | discharge C-rate, charge regime, temperature, DOD, EOL threshold | ±2% cycle count nếu cùng điều kiện | `not_comparable` nếu thiếu bất kỳ trục |

## 3. Áp dụng cho 3 pair

### Pair 1 — capacity

- Claim: 1.1 Ah, không nêu điều kiện.
- Measurement: 1.1000807 Ah, QDischarge cycle 1, 4C discharge, 30 °C chamber, fast-charge 5.2C(58%)-4C.
- Kết luận: **consistent_with_checked_rules** ở mức descriptive; sai khác 0.0073% < 2%.
- Không gọi quality-qualified vì claim thiếu C-rate/temperature.

### Pair 2 — voltage

- Claim: 3.3 V nominal, không nêu điều kiện.
- Measurement: 2.8113698 V, mean V khi I < −0.1 A, cycle 1, 4C discharge.
- Kết luận: **not_comparable** vì nominal voltage ≠ average discharge voltage; sai khác 14.8% không được gọi inconsistent.
- `errorType=comparability`, `errorProvenance=source_native`.

### Pair 3 — cycle life

- Claim: 1.000 cycles, 5C discharge, 100% DOD; charge regime/temperature/EOL không nêu.
- Measurement: 477 cycles, cycle_life theo 80% nominal (0.88 Ah), 4C discharge, 30 °C, fast-charge.
- Kết luận: **not_comparable** vì khác C-rate, charge regime, temperature, EOL; không gọi inconsistent dù 477 < 1.000.
- `errorType=comparability`, `errorProvenance=source_native`.

## 4. Hệ quả

- 3 pair có 1 consistent, 2 source_native not_comparable; đủ để test pipeline, **không** đủ target 15 pair/10 source_native.
- Không được dùng 3 pair này để claim external validity.
- Nếu W6 dùng lại, phải review policy và pair trong label/adjudication.
