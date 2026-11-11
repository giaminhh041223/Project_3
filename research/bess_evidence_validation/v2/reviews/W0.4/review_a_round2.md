# W0.4 — Review A vòng 2 (methodology)

**Ngày:** 30/10/2026  
**Bản được review:** rev.3  
**Verdict:** **MAJOR**

## Bảng lỗi vòng 1

| Lỗi | Trạng thái | Lý do |
|---|---|---|
| A-M1 opportunity/negative/finding | ĐÓNG MỘT PHẦN | Có `opportunities.json`, focus canonical, status; nhưng thiếu enumerator/reconciliation, schema không biểu diễn cặp, `errorProvenance` không bắt buộc, không có precedence status. |
| A-M2 IAA case-control/κ | ĐÓNG MỘT PHẦN | Bỏ case-control, thêm PABAK/AC1; nhưng 2/bundle không phải mẫu xác suất, prevalence thấp, κ khó đạt ≥10/lớp. |
| A-M3 target/strata/04-05 | ĐÓNG MỘT PHẦN | 20/80/60/30 và 04/05 synced; nhưng finding không có stratum, “4 real+4 reconstructed” sai (3+5), origin taxonomy lệch. |
| A-M4 real measured/family | ĐÓNG MỘT PHẦN | Campaign ≥2, ≥4 real bundle, matrix; nhưng Lecu/Severson independence, 10 real finding có thể toàn authored, de la Vega derived. |
| A-M5 baseline/metrics | ĐÓNG MỘT PHẦN | B3-S2/B0′ có tên; nhưng B3-S2 không score được/không kiểm soát information access; Lecu subset mâu thuẫn. |
| A-M6 freeze | ĐÓNG MỘT PHẦN | JCS/pins/salt/attestation; nhưng payloadHash/pin list/target-internal/timestamp còn hở. |
| B-M1/M2 inventory/gates | ĐÃ ĐÓNG | §2.4 thừa nhận 0 pair, 4 bundle/16–20 claim; G0.5a/b có ngày, 2 measured record, campaign 2, rater. |
| B-M3/M4 real finding/natural | ĐÓNG MỘT PHẦN | Thêm ≥10 real finding/errorProvenance; nhưng không source_native, 4+4, real≠natural. |
| B-M5 contingency | ĐÃ ĐÓNG | 16/64/48/24 đúng: 40 positive, 1,2 finding/positive, 8/8, 2/stratum. |
| B-M6 12h IAA | ĐÓNG MỘT PHẦN | 24/28h; worst-case 30h; internal 2/bundle×16=32<40. |
| B-M7 freeze tooling | ĐÓNG MỘT PHẦN | Spec + W5.1; tool chưa có, schema gaps. |
| B-M8 cross-file | ĐÃ ĐÓNG | 04/05/DEC synced; 05 G6 thiếu ≥10 non-synthetic là minor. |

## Major findings mới

### M1. Universe/schema/R06 chưa đóng

§1.2–1.3, `opportunities.schema.json`. R06 universe là tập con của R05 có status `consistent`; đây là universe phụ thuộc nhãn, không phải applicability. Validator đúng khi abstain R06 trên cặp R05 `not_comparable` bị tính out-of-universe FP; nếu R05 label sai, denominator R06 sai. Strict F1 key có status là đúng, nhưng schema không biểu diễn cặp: `claimId` đơn, thiếu `claimIds`/`groupId`; `focusId` ghép `|` không escape; không unique; `errorProvenance` không required ở nhánh finding; status không giới hạn theo rule. Một claim có nhiều finding trong cùng rule: protocol ngụ ý 1/(rule,focus) nhưng schema không cấm và không có precedence. Không có enumerator/reconciliation: thiếu opportunity không phát hiện được. Negative claim = 0 finding cộng đúng 30/80, nhưng không phải mẫu số negative opportunity (30 claim × 4 rule = 120 opportunity, chưa có target).

**Sửa:** enumerator từ claims+comparison_groups, `universe.json`/đối chiếu; R06 all-pairs + `blocked`; schema `claimIds` 2/`groupId`, required provenance, unique, per-rule status, precedence.

### M2. Real measured independence/quá mức

§2.2, §3.2, §4.1, §4.4. 10 real finding/10 pair có thể toàn `authored`/`mutation` trên measurement thật; nếu `authored` sửa claim thì cặp không còn là real measured pair theo §2.2. Không có sàn `source_native` hay cặp consistent, nên “real-data validation” vẫn có thể chỉ là lỗi cài. Lecu/Severson cùng campaign; 103 claim/124 cell chưa chứng minh từng cặp cùng subject/independent: nếu claim là claim hãng và measurement là cell Severson khác, §2.2(3) chỉ cho comparability, không discrepancy; nếu claim rút từ measurement, vi phạm §2.2(4). Chưa có crosswalk/independence test.

**Sửa:** định nghĩa independence (khác source/lab/claim trước measurement), ≥X cặp consistent + ≥Y source_native, tách authored; nếu Lecu không đạt, dùng HUST/Attia/SNL; bỏ de la Vega khỏi gate measured.

### M3. Target không audit được; 4+4 sai

Các tổng 20/60/30/50/80, 4/6/10, 16/64/48/24 cộng đúng; 10 real finding 4/3/3 khả thi số học nhưng dồn vào 3 real bundle (valid 0 finding), không có sàn cặp consistent. §2.1/§3.1–3.2/§5: finding key không có `stratum`/`errorType`, nên 60 finding chia 8 stratum không kiểm được. Câu “8 error bundle còn lại = 4 real + 4 reconstructed” sai: real valid có 0 finding, nên chỉ 3 real error + 5 reconstructed (matrix §3.2 đúng 3+5). `real_source_recorded` (Oxford) không có trong `primaryOrigin`, không ở non-synthetic, không cột matrix; “real+reconstructed claim ≥20” không tính được.

**Sửa:** thêm stratum/errorType vào finding; origin per claim; `primaryOrigin` đủ 5; sửa 3+5; bảng claim theo origin.

### M4. IAA không đủ reliability

§7.1–7.2. 2/bundle là quota, không phải mẫu xác suất của opportunity; xác suất 2/N_b, N_b khác nhau; raw agreement là bundle-weighted. 60 finding/≥320 opportunity → prevalence ≤19%; mẫu 40–60 chỉ ~7–11 finding; ngưỡng “<20 → 60” vẫn không đạt; κ khó có ≥10/lớp. 28h = 22–30h, worst-case 30h; internal 2/bundle×16=32<40.

**Sửa:** PPS/stratified theo status/rule, oversample finding có trọng số, báo prevalence/design effect; n mỗi lớp; pilot timing; nếu không đủ, gọi label audit, không claim reliability.

### M5. Baseline chưa score/kiểm soát

§9. B3-S2 = B2 + “duplicate claim ID” + “missing context ref”; hai check ngoài R01–R06, không ruleId/focus/status nên không score được trên strict F1; “missing context” trùng B0′; B3-S2 không dùng evidence nên không kiểm soát information access. B0′ 6 check không định nghĩa status/ruleId; B3 vs B2 là composite (mỗi stratum thêm rule khác). Lecu “common subset không lấy từ Lecu” mâu thuẫn “hold-out theo cell”; label held-out chưa định nghĩa.

**Sửa:** B3-S2 = B2 + 2 placebo evidence rule cùng input, map R04/R06; B0′ output mapping; primary contrast per-rule; Lecu subset/cell + labels hoặc bỏ quantitative. CIRPASS structural nhất quán.

### M6. Freeze/split còn hở

§6.1, §8.1–8.3, `freeze_manifest.schema.json`. `payloadHash` không định nghĩa (files array hay concat?); `pinsHash` opaque, không danh sách pin; schema cho target-invalid (`sourceCampaigns: []`, `realMeasuredPairs: 0`, `files` 1 item, split không cộng `bundleCount`), không phân biệt target/internal; thiếu container/env; salt commitment không timestamp/signature; bundle set có thể chọn sau commitment; split salt trong stratum có thể tách cùng record rồi freeze fail, không fallback.

**Sửa:** payload JCS per-file/per-pin; `freezeType` + conditional; env/container; commitment signed/TSA; split theo record cluster trước. Attestation tách payload đúng nhưng chưa ký.

## Minor findings

- §1.1: một assessment fail nhiều check nhưng chỉ một status; không precedence inconsistent/insufficient/not_comparable → matching status mơ hồ.
- `witness` optional/untyped; không checkId/evidence/context; trace completeness không audit.
- `focusId` dùng `|`, claim ID không pattern; `opportunityId` không unique.
- 05 G0.5b đưa de la Vega (EV pack, derived) vào ≥4 pair; 05 G6 thiếu ≥10 non-synthetic; 04 §11 “real-data validation” có thể pass với authored real finding.
- 04 E4/§12 còn coverage–lifetime; scope risk; `freezeId` không revision, `reviewer: null`.
- 03 header còn 20–30/80–120/60–100 cạnh binding target; cần ghi non-binding.

## Kết luận

Không thể đóng W0.4 như “rev.3 accepted” hay “target approved”. Có thể đóng ở mức “protocol proposed, conditional” **chỉ như checkpoint chuyển W0.5/G0.5**, nếu rev.4/gate ghi tối thiểu:

1. enumerator + schema cặp/provenance/status + R06 blocked;
2. independence real pair + source_native floor + Lecu crosswalk;
3. stratum/origin audit + 3+5;
4. IAA PPS/stratified + budget 30–32h hoặc downgrade;
5. B3-S2/B0′/Lecu score được;
6. freeze payload/pins/freezeType/split cluster.

Thiếu 6 điều này: giữ open, không mở W6.
