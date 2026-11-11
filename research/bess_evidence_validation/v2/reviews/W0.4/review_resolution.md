# W0.4 — Review resolution (rev.4)

**Ngày:** 30/10/2026  
**Bản:** `v2/protocol/benchmark_protocol_v2.md` rev.4  
**Trạng thái W0.4:** **Done — Proposed (spec), conditional** (closure check A/B: CLOSE); không phải target approved, không freeze-ready.

## 1. Kết quả review

| Vòng | Review A | Review B |
|---|---|---|
| 1 | MAJOR | MAJOR |
| 2 | MAJOR | MAJOR |

Hai vòng đều không chấp nhận target/benchmark là đã sẵn sàng. Rev.4 chỉ giải quyết các lỗi thiết kế; dữ liệu, người và tooling vẫn là gate.

## 2. Đối chiếu điều kiện vòng 2

| Điều kiện vòng 2 | Cách xử lý rev.4 | Trạng thái |
|---|---|---|
| Opportunity universe đóng; schema cặp; R06 blocked | §1.3: R06 universe = mọi cặp; R05 không comparable → `not_applicable`; enumerator độc lập + `universeHash`; schema `claimIds`, `comparisonGroupId`, `errorType`, provenance bắt buộc, `not_applicable` | Đã sửa spec/schema; enumerator code chưa viết (W1/W4) |
| Real measured independence; source_native floor | §2.2: claim + measurement độc lập; real finding bắt buộc `source_native`; target 15 pair/10 finding/5 consistent; authored trên pair chuyển reconstructed | Đã sửa spec; 0 pair hiện có |
| Target/origin audit; 3+5 | §3.2 ma trận 5 origin (4/1/2/4/9); 9 non-synthetic error = 3 real + 2 published + 4 reconstructed; §3.3 claim origin 15/1/10/24/30; §1.4 `stratum/errorType`; valid 6 claim/6 negative, structural 12 claim/4 negative | Đã sửa; arithmetic audit pass sau khi valid +2 claim và structural −2 claim |
| IAA prevalence/κ | §7: 60 opportunity (30 finding + 30 non-finding), trọng số `N_h/n_h`, raw/weighted + PABAK/AC1, κ secondary; 30h min/32h plan; internal 32 opp gọi label audit | Đã sửa spec; chưa có rater tên |
| B3-S2/B0′/Lecu score được | B3-S2 = B2 + 2 placebo rule cùng input; B0′ mapping S01–S06 → rule/focus; Lecu Mode A (case) / Mode B (held-out cell + labels độc lập) | Đã sửa spec; B3-S2/B0′ chưa implement |
| Freeze payload/pins/freezeType/split cluster | §8.1 định nghĩa `payloadHash`; §8.2 split theo `sourceRecordId`; §8.3 `freezeType`, pins array, environment, opportunitiesHash, attestation signature; schema conditional target/internal; W5.8 10h `freeze.py` | Đã sửa spec/schema; tool chưa viết |
| G0.5 gate/task cycle | G0.5a 3 pair pilot; G0.5b 3 pair campaign 2; W6.1 10 pair; W6.2 5 pair; W0.6 8h chỉ feasibility, không đòi 10 pair trước gate | Đã sửa 03/05/00/DEC; ngày 14/11 và 28/11 vẫn là mục tiêu, chưa xác nhận |
| CSV/pair register | `data_register.csv` quote toàn bộ, 22 cột; `pair_register.csv` header 0 row; `source_campaign`/`claim_pair_status`; README 0 pair | Đã sửa; 9 nguồn vẫn pending/hash thiếu |
| Cross-doc numbers | 00/03/04/05/DEC dùng 20/80/60/30, 15 pair, 10 source_native, 5 consistent; range cũ ghi rõ planning ceiling | Đã sửa; TASK_STATUS cập nhật W0.4 |
| Freeze tooling | W5.8 10h; W6.7 2h chỉ chạy; schema mới; archive v1 freeze | Tool chưa có; W0.4 chỉ spec |
| Closure check A/B | Cả hai CLOSE sau khi sửa valid 6 claim, structural 12 claim, origin 15/1/10/24/30, primaryOrigin, IAA 14 bundle, G6/04 sync | Đóng W0.4 ở mức Proposed (spec), conditional |

## 3. Điều vẫn chưa đóng

1. **0 real measured pair**; Oxford chỉ `source_recorded`; Lecu/Severson chưa licence/hash; campaign 2 chưa tải.
2. **Chưa có second rater tên**; IAA chưa thể chạy.
3. **Opportunity enumerator chưa viết**; labels chưa có.
4. **B3-S2/B0′ mapping chưa implement**.
5. **`freeze.py` chưa viết**; mới có schema/spec.
6. **G0/G0.5 chưa đóng**; W1–W6 chưa mở.

## 4. Trạng thái đóng W0.4

W0.4 được đóng ở mức:

> **Done — Proposed (spec), conditional**: protocol rev.4 + hai schema + review log đã có; target binding và điều kiện G0.5 đã rõ; nhưng chưa có dữ liệu/người/tool để gọi approved, freeze-ready hoặc validated.

Không được dùng W0.4 để:
- gọi v2 là real-data validation;
- mở W6;
- claim target 20/80/60 đã đạt;
- claim IAA/reliability.

## 5. Việc tiếp theo

- W0.5: risk/decision log (2 review độc lập).
- G0.5a: Lecu licence + 3 pair pilot + second rater + 30h (mục tiêu 14/11/2026).
- G0.5b: campaign 2 + 3 pair + external checks (mục tiêu 28/11/2026).
- Nếu gate không đóng: giữ internal contingency 16 bundle; không mở target.
