# DEC-V2-006 — G0.5 feasibility: data GO, people NO-GO

**Ngày:** 31/10/2026  
**Trạng thái:** Recorded — G0.5a blocked bởi rater; G0.5b blocked bởi campaign 2  
**Liên quan:** `v2/results/G0.5_feasibility.md`, `DEC-V2-004-downgrade-rule.md`

---

## 1. Quyết định

- **G0.5a data side: GO** — Lecu paper CC BY, code/claims MIT, Severson CC BY, 3 pair A123 verified, 2 source_native.
- **G0.5a people side: NO-GO** — chưa có second rater/COI/30h.
- **G0.5b: NO-GO** — có 3 candidate SNL, nhưng raw/licence/full overlap chưa có.
- **W0.6:** Done — Feasibility (data GO, people NO-GO), self-audited; review pending.
- Không mở W6; không target benchmark.

## 2. Đã có

- Lecu paper CC BY 4.0; code/claims repo MIT; 3 claim YAML có hash.
- Severson CC BY 4.0; 3 MAT file (2018-02-20, varcharge, initialdata) có hash.
- 3 pair A123 capacity/voltage/cycle-life với 2 locator + independence statement.
- 3 candidate SNL LFP; 0 exact overlap cho 3 cell chọn; raw/licence pending.
- 2 source_native `not_comparable` (Severson).
- Policy comparability capacity/voltage/cycle-life.

## 3. Chưa có

- Second rater/COI/30h.
- Campaign 2 raw + licence/DOI + 3 pair + 0 cell overlap (candidate SNL đã có; raw pending).
- de la Vega/Pylontech/CIRPASS verification.
- Independent review của W0.6.

## 4. Điều kiện đảo ngược

G0.5a GO khi có second rater/COI/30h và review 3 pair/policy.
G0.5b GO khi có campaign 2 raw + licence/DOI + 3 pair + 0 overlap + external checks.
Nếu không, giữ internal theo DEC-V2-004.

## 5. Hệ quả

- W6 vẫn đóng.
- W1.1/W1.2 có thể tiếp tục (không phụ thuộc G0.5).
- Không được gọi v2 là real-data validation.
- 3 pair không đủ target 15 pair/10 source_native.
