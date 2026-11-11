# W0.4 — Review A (methodology, độc lập)

**Ngày:** 30/10/2026  
**Bản được review:** `v2/protocol/benchmark_protocol_v2.md` rev.2  
**Verdict:** **MAJOR** — các cột 20/60/30 cộng đúng, nhưng đơn vị nhãn/IAA chưa đóng và 04/05 chưa đồng bộ; rev.2 chưa thể freeze.

## Major findings

### M1. Opportunity và negative claim không đóng; finding không định kiểu

**Vị trí:** §1 dòng 30–33; §2 dòng 46; §7.1 dòng 221; §10.1 dòng 300.

“Negative claim” chỉ nói claim không có finding, nhưng một claim có thể positive với R01 và negative với R05. Không có `opportunities.json` liệt kê mọi cặp `(claim, rule, focus)` applicable với nhãn `finding/no_finding/not_applicable`. Vì vậy mẫu số precision/FPR không xác định; dự đoán trên opportunity không nhãn không biết TP hay FP. “Finding = assessment không consistent” gộp `inconsistent/insufficient_evidence/not_comparable`; `focusId` không định nghĩa cho R05 group, R06 pair, R01 nhiều field; matching bỏ status nên sai status vẫn TP.

**Sửa:** schema opportunity đóng cho từng bundle; finding là tuple `(ruleId, ruleVersion, focusType, focusId, checkId, status)`; primary strict F1 gồm status; detection-only và status confusion báo riêng; negative claim = mọi opportunity applicable `no_finding`; quy định multi-finding trong cùng rule/claim.

### M2. IAA chọn mẫu theo outcome; κ không diễn giải được

**Vị trí:** §7.1 dòng 221–225; §7.2 dòng 231; §7.3 dòng 242.

20 finding + 10 negative là case-control, làm prevalence giả tạo; κ phụ thuộc prevalence, n≥30/≥10 mỗi lớp không đủ. Nếu κ theo 4 status, 10/lớp cần n≥40; nếu κ nhị phân thì không đo status. “κ<0,6 adjudicate” trùng và mâu thuẫn §7.3 (mọi disagreement real/reconstructed phải adjudicate). Chưa định nghĩa rater nhận bundle hay danh sách finding; nếu nhận danh sách thì mất mù. 12 giờ cho 100% real/reconstructed + 30% synthetic + 20 finding + adjudication khó khả thi.

**Sửa:** sample opportunity ngẫu nhiên, stratified theo bundle/rule/status với trọng số; primary raw agreement + PABAK/AC1 + CI; κ chỉ secondary kèm prevalence; n mỗi stratum; tách reviewer/rater; pilot giờ/claim và budget gồm adjudication.

### M3. Số học target/strata và contingency; 04/05 chưa đồng bộ

**Vị trí:** §2 bảng; §2.2; §3 bảng; 04 §4.1 dòng 92–104; 05 G6 dòng 19, §3 dòng 73–77.

20 bundle/60 finding/30 negative cộng đúng, nhưng 80 claim không có cột stratum/positive nên không audit được phân bố; “1,2 finding/positive” chỉ đúng tổng. Contingency 12 bundle không thể thỏa “mỗi 8 stratum có mặt ở cả dev/test” (cần ≥16); 48 claim/36 finding/30 negative chỉ khả thi nếu đúng 18 positive ×2 finding, không nêu. 04 vẫn 20–30/80–120/60–100/30–40, split theo source/claim family, IAA 20–30%, bootstrap 10k; 05 còn “40 cases” và “60+ opportunities”, cho phép pass yếu hơn protocol.

**Sửa:** thêm cột claim positive/negative và origin theo stratum; contingency nêu rõ merge stratum/waive split rule và negative count; cập nhật 04/05 theo protocol, xóa “case”/40, thống nhất 2k paired bootstrap.

### M4. Real measured/family/origin chưa được gate và chưa phủ stratum

**Vị trí:** §2 dòng 48–51; §4.1 dòng 109–114; §5 meta; `data_register.csv`.

Target ≥10 từ ≥2 family nhưng G0.5a chỉ 10 claim Lecu (một family, dựa Severson); G0.5b không phải family measured thứ hai; Lecu/Severson/Attia có thể trùng record. Data register 0 usable; Oxford 1 record; de la Vega capacity derived. `origin` singular per bundle trong khi target theo claim; không yêu cầu real measured ở evidence/comparability/conflict, nên RQ2.2 có thể chỉ test synthetic/reconstructed. Synthetic ≤10 và real ≥4 khả thi về số nhưng không bảo đảm real phủ stratum; mutation family một bên có thể xung đột nếu stratum có nhiều synthetic cùng family.

**Sửa:** family theo campaign/record gốc, không theo paper; gate ≥2 family độc lập + ≥4 real bundle; origin per claim, bundle `mixed` nếu hỗn hợp; ma trận origin × stratum với minimum real/reconstructed ở evidence/comparability/conflict; de la Vega là `derived`.

### M5. Baseline confound và metrics chưa kiểm soát

**Vị trí:** §9 dòng 286–292; §10.1 dòng 300; §10.3 dòng 323; §11 E2.

B3 vs B0/B2 khác số rule; “báo confound” không phải control. B0P-S6 “cùng check-count với B0′” nhưng B0′ không định nghĩa/không có trong bảng; 04 E1 thiếu B0. Lecu baseline chỉ trên bundle không Lecu → khác test subset; held-out theo claim vẫn có thể chung cell/record. CIRPASS “mapping precision” không có gold mapping. “B3 − trace” không thể ảnh hưởng F1. Bootstrap không nói paired; 2k vs 10k; family sensitivity chỉ khi ≥5 family, target ≥2 nên gần như không có cluster CI; nhiều subgroup không multiplicity.

**Sửa:** equal-rule-count control (B3 thay evidence rule bằng structural rule cùng số), per-rule incremental, precision at fixed recall; crosswalk B0P-S6; common subset cho mọi baseline + Lecu-only riêng; hold out cell/record; CIRPASS gold/IAA hoặc bỏ quantitative; tách trace ablation; paired bootstrap, pre-specify một primary contrast và multiplicity.

### M6. Freeze chưa tái lập/tamper-evident

**Vị trí:** §8.1 dòng 256–263.

Canonical JSON không đủ đặc tả (số, Unicode, array, duplicate key, escaping); không có JCS. Chỉ hash `input/` và `labels/`, không hash `meta.json`, code commit, lockfile, container; “ontology pin hash” số ít trong khi có BTO/BDO 0.21/BDO 0.18.6/BattINFO/EDO/CHAMEO/EMMO/QUDT. Salt không được pre-commit; IAA status nằm trong manifest hash tạo circular order; attestation không ký; không kiểm soát truy cập test.

**Sửa:** RFC 8785 JCS + raw-byte hash cho non-JSON; hash meta/code/container/all ontology pins/import closure; commit-reveal salt; tách immutable payload khỏi attestation; signed tag/timestamp; runner log; verifier script.

## Minor findings

- `focusId`, `witness`, rubric trace completeness, ngưỡng near-duplicate chưa định nghĩa; claim signature chỉ exact.
- `familyId` vs `sourceFamily`; `real_published` không được tính rõ trong “real+reconstructed”.
- B3−provenance vs R01–R06: R07 không có trong inventory; B0′ dangling.
- Abstention: engine deterministic không có confidence score; risk–coverage/AURC chưa định nghĩa; coverage metric mơ hồ; lifetime/SoH trong §12/E4 trái scope.
- Data register: de la Vega ghi `measured` nhưng capacity derived; article CC-BY-NC-ND.
- Freeze thiếu timestamp/timezone, schema/version manifest; 04 §11 hạ “real-data validation” xuống 20 claim, dễ overclaim.

## Đã sửa đúng

- Target duy nhất 20/60/30 và bảng strata 8/12; mỗi stratum hai bên khả thi trên giấy.
- Contingency/downgrade rõ; real measured 4 điều kiện; synthetic ≤10; family overlap audit; Lecu anti-circular; CIRPASS structural; human label/no LLM oracle; author-adjudicated downgrade.

## Câu hỏi buộc trả lời

1. Opportunity universe có đóng không, và `focusId` cho R05/R06 là gì?
2. Finding gồm những status nào; status mismatch tính TP/FP thế nào?
3. IAA sample lấy từ opportunity hay finding; n mỗi stratum và tổng giờ gồm adjudication?
4. Hai family độc lập nào, theo campaign gốc, cung cấp ≥10 real measured; gate nào xác nhận family thứ hai? Lecu và Severson có bị tính trùng?
5. Evidence/comparability/conflict có ≥1 real measured bundle không, hay RQ2.2 chỉ test synthetic?
6. Equal-rule-count control cho B3 là gì; Lecu-style chạy trên common subset nào; CIRPASS gold mapping ở đâu?
7. Salt được pre-commit thế nào; freeze gồm hash code/container/ontology nào; ai verify trước test?
