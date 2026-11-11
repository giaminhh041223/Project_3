# W0.4 — Review B vòng 2 (feasibility/reproducibility)

**Ngày:** 30/10/2026  
**Bản được review:** rev.3  
**Verdict:** **MAJOR**

## Bảng lỗi vòng 1

| Lỗi | Trạng thái | Bằng chứng |
|---|---|---|
| A-M1 opportunity/negative/finding | ĐÓNG MỘT PHẦN | schema/focus/status có; `claimId` đơn cho R05/R06, thiếu uniqueness |
| A-M2 IAA | ĐÓNG MỘT PHẦN | random/PABAK/28h; 40–60 với 2/bundle=40; trigger 20 finding không đạt; chưa tên rater |
| A-M3 target/contingency/sync | ĐÓNG MỘT PHẦN | internal 16 đúng; G6 thiếu cap; 03 còn range; 8h IAA vs 28h |
| A-M4 real measured/family/origin | ĐÓNG MỘT PHẦN | pair/origin matrix có; G0.5b vẫn de la Vega; thiếu pair register |
| A-M5 baseline | ĐÃ ĐÓNG (spec) | B0′/B3-S2/primary contrast; B3-S2 chưa implement đã ghi |
| A-M6 freeze | ĐÓNG MỘT PHẦN | JCS/salt/attestation spec; tooling W5.1 sai; schema thiếu field |
| B-M1 inventory 4/1/not 10 | ĐÃ ĐÓNG | 0 pair; 4 bundle/16–20 claim; target conditional |
| B-M2 G0.5a/b | ĐÓNG MỘT PHẦN | điều kiện đo được hơn; W6.1/W6.2 phụ thuộc gate; G0.5b không owner |
| B-M3 0 real finding | ĐÓNG MỘT PHẦN | ≥10 real finding thêm; không pilot yield; 9 pair → 10 finding |
| B-M4 10 synthetic/18 error | ĐÓNG MỘT PHẦN | errorProvenance; text 4+4 sai, matrix 3+5 |
| B-M5 contingency 12 | ĐÓNG MỘT PHẦN | 16 thay 12; thiếu bảng claim/negative/origin theo stratum |
| B-M6 12h | ĐÓNG MỘT PHẦN | 24/28h; 60 opp cần 30h; W6.5 8h author labels |
| B-M7 freeze tooling | CHƯA ĐÓNG | không freeze.py; W5.1 RDF ABox; W6.7 2h; old freeze 01/12 |
| B-M8 cross-doc numbers | ĐÓNG MỘT PHẦN | 04/05/DEC 20/80/60; 03 range; G6 thiếu; TASK_STATUS stale |

## Major findings mới

### M1 — Gate–task cycle, ngưỡng gate lệch target, ngày không khả thi

`05 §1` G0.5a đòi 10 pair; `03 W0.6` chỉ 8h và acceptance “Lecu licence+1 claim”; `W6.1` 8h “10 pair pilot” lại Dep G0.5a. G0.5b đòi ≥4 pair campaign 2; `W6.2` 6h Dep G0.5a/G0.5b; `TASK_STATUS` G0.5b chỉ ghi de la Vega/Pylontech/CIRPASS. Không task nào sở hữu pair trước gate. Ngưỡng 10+4=14 > target 10: dataset 6+4=10 đạt target nhưng fail G0.5a; 10+1=11 đạt target nhưng fail G0.5b. 14/11 với 8h/10 pair không khả thi; 28/11 với 0 download/0 licence cũng không.

**Sửa:** W0.6 24h (3 pair 14/11, 10 pair 15/12), W0.7 16h campaign 2 (hash 30/11, 4 pair 15/12), bỏ Dep W6.1/W6.2; đổi gate 6+4=10 hoặc target 14. Với 246h W1–W6.7, freeze 28/02 cần 16,4h/tuần nếu start 14/11, 18,9h nếu 28/11, 29h nếu trượt 01/2027; 31/01 không khả thi.

### M2 — Freeze chỉ là spec, tooling và schema chưa đóng

`protocol §8.4` nói `freeze.py` là deliverable W5.1; `03 W5.1` là RDF ABox 6h; không có `freeze.py`; `W6.7` 2h chỉ output JSON. `freeze_manifest.schema.json` thiếu `realMeasuredFindings`, `syntheticBundles`, `nonSyntheticBundles`, `realReconstructedClaims`, `campaignCount`, `opportunitiesHash`; `sourceCampaigns.minItems=0`. `bench/freeze_2026-10-28.json` vẫn `plannedFinalFreeze: 2026-12-01`, không JCS/salt.

**Sửa:** W5.8 10h cho `freeze.py build/verify` + JCS vectors + dry-run 8 bundle v1; thêm field schema; archive file cũ; W0.4 chỉ “spec proposed”.

### M3 — Sai số học origin×stratum, internal và real finding

`§3.2` viết 8 error bundle non-synthetic = 4 real + 4 reconstructed; matrix cho real error=3 (valid real có 0 finding), reconstructed error=5. 10 pair/4 real bundle: 1 valid 0 finding ⇒ 9 pair phải sinh 10 finding (1,11/pair); không định nghĩa `realMeasuredFindings`, không có pilot yield. Internal 16/64/48/24: 2 bundle/stratum ×4 claim=8 claim; nếu 24 negative chia đều 3/stratum thì valid có 5 positive + 0 finding, trái định nghĩa; muốn valid 0 finding phải 8 negative, khi đó 16 negative chia 7 stratum, không đều. 8 synthetic/8 reconstructed với 2/stratum dễ đặt 1 synthetic vào valid, trái matrix synthetic valid=0. Inventory chỉ 4 non-synthetic; internal cần 8 reconstructed ⇒ 4 mới.

**Sửa:** sửa 3+5; bảng internal theo stratum; G0.5a' ≥3 finding/≥2 error stratum; dự phòng 12–14 pair.

### M4 — IAA và ngân sách author

40–60 opportunity, 2/bundle ×20=40; 60 cần 3/bundle. Universe ~320 claim opportunity + pair; 60 finding ~15–18% prevalence; random 40–60 chỉ ~7–11 finding, nên trigger “<20 finding” gần như luôn đúng và 60 vẫn <20. 24h chỉ best case (13 bundle ×45′ = 9,75h + 40×10′ = 6,7h + 2h + 3h = 21,5h); 60 opp ×15′ = 15h ⇒ 30h. Chưa có tên second rater; W0.6 chỉ “advisor/IR xác nhận”. W6.5 8h cho 80 claim/60 finding = 6 phút/claim; W6.6 28h.

**Sửa:** 3/bundle hoặc 80–100 opp; trigger ≥8 finding; rater độc lập tên +14–16h by 14/11; W6.5 32h, W6.6 32h.

### M5 — Data register không phải pair-level; CSV lỗi

CSV 22 header nhưng dòng 12/14 có 24/23 field do comma không quote; README “22 dòng/22 cột” sai. Không có `claim_locator`, `measurement_locator`, `pair_id`, `verified_pair_count`. 10/22 dòng có file+SHA khớp (8 TTL + BYD + Oxford ExampleDC); 2 directory-level; 1 pilot manifest; 9 không path/hash (Lecu, Severson, HUST, Attia, SNL, de la Vega, Pylontech, CIRPASS, BatteryPass). 7 dòng `evidence_type` chứa `measured` nhưng không phải pair (Oxford, Lecu, Severson, HUST, Attia, SNL, de la Vega). Base path là `D:\Project_3`, không phải package root; Oxford chỉ 1 cell. `source_campaign` Lecu/Severson đều `severson` — đúng; de la Vega `candidate_pending_derived` — đúng trong CSV, nhưng `05 G0.5b` vẫn xếp de la Vega vào ≥4 pair, trái `§2.2`.

**Sửa:** quote CSV; `pair_register.csv` với 2 locator/SHA/status; ghi base path; 9 dòng pending; bỏ claim 22×22.

## Minor findings

- `03` header vẫn in 20–30/80–120/60–100 cạnh binding target; revision log nói đã bỏ. 04/05/00 cũng còn “planning ceiling”. Cần ghi “non-binding, không dùng G6” hoặc xóa.
- `v2/TASK_STATUS` còn “W0.4 Pending/chưa file riêng” dù protocol đã có; G0.5b thiếu campaign 2; W1 chờ G0.5a khác `03` G0.
- `opportunities.schema.json` buộc `claimId` đơn cho R05/R06; thiếu uniqueness; không có `checkId` trong khóa.
- `evidence_type` CSV có `claim+measured`, `reconstructed`, `structural` ngoài enum `04 §3`.
- `freeze_manifest` example 20/80/60/10/hust chưa ghi “EXAMPLE”; dễ đọc như target đã đạt. `05 G6` thiếu synthetic ≤10, non-synthetic ≥10, ≥20 real+reconstructed; có thể pass 16 synthetic + 4 real.
- `04 §9` đã 2.000 bootstrap, `05` bỏ “40 cases”, single-rater bị G6 fail — các điểm này đã đồng bộ.

## Kết luận

Không thể đóng W0.4 như “rev.3 accepted” hay “target approved”. Có thể đóng ở mức “protocol proposed, conditional” nếu rev.4/gate ghi:

1. Một bảng target + G6 khớp: 20/80/60/30; ≥15 pair/≥2 campaign; ≥4 real bundle; ≥10 source_native real finding; ≥5 consistent; ≥10 non-synthetic; ≤10 synthetic; ≥20 real+reconstructed; thêm `realMeasuredFindings`.
2. `pair_register.csv` 0-row + schema 2 locator/SHA/status; CSV quote; base path; 9 dòng pending không hash.
3. Gate contract có owner/giờ/ngày: W0.6 8h (3 pair 14/11), W6.1 10 pair, W6.2 5 pair; second rater tên +30h; bỏ Dep W6.1/W6.2.
4. Freeze artifact: W5.8 10h `freeze.py build/verify` + JCS vectors + dry-run 8 v1 + schema field + salt commitment template; archive `bench/freeze_2026-10-28.json`.
5. Budget 328h; W6.5 16h, W6.6 30h; freeze 28/02/2027; 31/12 chỉ W0/v1.
6. Trạng thái W0.4: “Done — Proposed (spec), conditional”; không “Approved”, không “freeze-ready”.

Thiếu các artifact trên: giữ Pending/Proposed; G0.5 chưa đóng.
