# W0.4 — Benchmark & freeze protocol v2

**Ngày:** 30/10/2026  
**Phiên bản:** rev.4 — sau hai vòng review độc lập  
**Review:** `v2/reviews/W0.4/review_a_methodology.md`, `review_b_feasibility.md`, `review_a_round2.md`, `review_b_round2.md`  
**Trạng thái:** Proposed; binding target có điều kiện G0.5; chưa có test set  
**Liên quan:** `plan/v2/04_DATA_EVALUATION.md`, `plan/v2/05_GATES_RISKS_REPRO.md`, `v2/decisions/DEC-V2-001-scope.md`

**Mục đích:** chốt đơn vị, target, cách chia, gán nhãn, đóng băng và đánh giá benchmark v2 trước khi mở W6.

---

## 0. Revision log — đối chiếu hai review

| Vấn đề review nêu | Cách sửa rev.3 |
|---|---|
| Opportunity universe không đóng; negative claim mơ hồ; focus R05/R06 chưa định nghĩa | §1.1–§1.3: bảng applicability, focus ID canonical, `opportunities.json`, finding tuple có status; negative claim = claim có 0 finding |
| Real measured chỉ là “đọc từ record”, có thể 0 finding thật | §2.2: real measured phải là cặp claim–measurement độc lập; real finding bắt buộc `source_native`; target ≥15 pair/≥10 finding/≥5 consistent; ≥4 real bundle |
| 0 real measured hiện tại; Lecu/Severson có thể trùng campaign | §2.4 và §4.1: inventory theo campaign; Lecu/Severson là một campaign; cần campaign thứ hai; target chỉ có hiệu lực sau G0.5 |
| 10 synthetic không phủ 18 error bundle; reconstructed bị gọi natural | §3.1: ma trận origin × stratum; §3.2: `errorProvenance = source_native/authored/mutation`; không gọi authored là natural |
| Contingency 12 bundle không thỏa 8 stratum × 2 split | §2.3: internal 16 bundle/64 claim/48 finding/24 negative, 8 dev/8 test, 2 bundle/stratum |
| IAA 20 finding + 10 negative là case-control; 12h không đủ | §7: sample 60 opportunity (30 finding + 30 non-finding) có trọng số; raw/weighted agreement + PABAK/AC1; κ secondary; 30–32h |
| B3 hơn vì nhiều rule; B0′ treo; Lecu baseline khác subset | §9: B0′ định nghĩa; B3-S2 equal-rule control; primary contrast B3 vs B2; Lecu common subset và hold-out theo cell |
| Freeze thiếu JCS/code/pin/salt/attestation | §8: RFC 8785 JCS, hash meta/code/lockfile/all pins, salt commit–reveal, attestation tách payload, verifier W5.1 |
| 04/05/DEC còn số cũ | Đã đồng bộ 04, 05, 00, 03, DEC-V2-001 theo target binding 20/80/60 |
| Vòng 2: real finding có thể toàn authored; origin 4+4 sai; schema cặp chưa đóng; IAA prevalence thấp; freeze schema hở | Rev.4: real finding bắt buộc source_native; 15 pair/10 finding/5 consistent; ma trận 5 origin sửa 3+5; schema claimIds/groupId/not_applicable/errorType; IAA 60 opportunity 30/30 có trọng số; freezeType/pins/environment; gate pilot 3+3 |

---

## 1. Đơn vị và cách đếm

| Đơn vị | Định nghĩa |
|---|---|
| Bundle | Dossier gồm assets, claims, evidence, contexts, policies, comparison groups |
| Claim | Assertion có subject, quantity, value, context, evidence |
| Opportunity | Một cặp `(claim, rule)` hoặc `(claim pair, rule)` thuộc universe áp dụng được, có nhãn kỳ vọng |
| Finding | Assessment có status khác `consistent_with_checked_rules` |
| Positive claim | Claim có ≥1 finding trong universe của nó |
| Negative claim | Claim có 0 finding trong toàn bộ universe của nó |
| Expected finding | Finding được gán nhãn, khóa `(ruleId, ruleVersion, focusType, focusId, status)` |

### 1.1. Status và finding

Bốn status finding: `consistent_with_checked_rules`, `inconsistent`, `insufficient_evidence`, `not_comparable`. Opportunity có thêm `not_applicable` cho R06 khi R05 không comparable; `not_applicable` không phải finding và không tính vào negative claim.

Một assessment có thể có nhiều check fail; finding được đếm ở mức assessment, không phải mức check. `checkId` nằm trong `witness` để trace, không phải khóa matching. Lý do: R01/R02 có thể fail nhiều field trong cùng một assessment; tách theo check sẽ làm precision phụ thuộc cách chia check.

### 1.2. Focus ID canonical

| Rule | focusType | focusId |
|---|---|---|
| R01, R02, R03, R04 | `claim` | `claimId` |
| R05 | `comparison_pair` | `groupId + "|" + min(leftClaimId, rightClaimId) + "|" + max(...)` |
| R06 | `comparison_pair` | như R05 |

Engine phải xuất focus canonical, không phụ thuộc thứ tự claim trong file. Nếu engine xuất focus khác canonical, chuẩn hóa trước khi matching và ghi log.

### 1.3. Opportunity universe

`labels/opportunities.json` liệt kê **mọi** opportunity áp dụng được, kể cả negative. Không có file này thì không tính được precision/FP. Schema: `v2/schema/opportunities.schema.json`.

| Rule | Universe |
|---|---|
| R01 | Mọi claim |
| R02 | Mọi claim |
| R03 | Mọi claim |
| R04 | Mọi claim |
| R05 | Mọi cặp không thứ tự trong một `comparison_groups` đã khai báo |
| R06 | Mọi cặp trong `comparison_groups`; nếu R05 kỳ vọng không `consistent_with_checked_rules`, R06 kỳ vọng `not_applicable` |

`not_applicable` là nhãn opportunity, **không** phải status finding. Validator xuất R06 trên cặp `not_applicable` bị tính out-of-universe prediction (FP riêng). Cách này giữ universe R06 độc lập với output validator; R05 label sai vẫn là lỗi label, không làm thay đổi universe.

Opportunity phải được sinh bởi một **enumerator độc lập** từ `input/` (W1/W4), không phải từ validator. Enumerator ghi:

- `claimCount`;
- `opportunityCount`;
- `universeHash`;
- `enumeratorVersion`.

Author đối chiếu enumerator với labels; lệch key/count phải adjudicate trước freeze. `opportunities.json` không unique `opportunityId` hoặc thiếu opportunity bị coi là label invalid, freeze fail.

Ví dụ:

```json
{
  "schemaVersion": "bev-opportunity-1.0",
  "bundleId": "C-001",
  "labelVersion": 1,
  "rulesVersion": "2.0.0",
  "enumeratorVersion": "1.0.0",
  "claimCount": 4,
  "opportunityCount": 17,
  "universeHash": "sha256:...",
  "opportunities": [
    {
      "opportunityId": "C-001:CL1:R01",
      "claimId": "CL1",
      "ruleId": "R01",
      "focusType": "claim",
      "focusId": "CL1",
      "expectedStatus": "consistent_with_checked_rules",
      "errorType": null,
      "errorProvenance": null,
      "rationale": "Đủ trường bắt buộc; không có lỗi."
    },
    {
      "opportunityId": "C-001:CL2:R02",
      "claimId": "CL2",
      "ruleId": "R02",
      "focusType": "claim",
      "focusId": "CL2",
      "expectedStatus": "inconsistent",
      "errorType": "unit",
      "errorProvenance": "authored",
      "rationale": "mAh gán cho quantity kind energy."
    },
    {
      "opportunityId": "C-001:G1:CL1:CL2:R06",
      "claimIds": ["CL1", "CL2"],
      "comparisonGroupId": "G1",
      "ruleId": "R06",
      "focusType": "comparison_pair",
      "focusId": "G1|CL1|CL2",
      "expectedStatus": "not_applicable",
      "errorType": null,
      "errorProvenance": null,
      "rationale": "R05 not_comparable; R06 không áp dụng."
    }
  ]
}
```

`labels/expected_assessments.json` là tập con derive từ opportunities, chỉ chứa finding; hai file phải cùng hash trong freeze. Author tạo labels trước khi chạy validator.

### 1.4. Status precedence và errorType

Nếu một assessment có nhiều check fail, engine chọn một status theo precedence:

`inconsistent` > `not_comparable` > `insufficient_evidence` > `consistent_with_checked_rules`.

Mỗi opportunity finding có thêm:

- `errorType`: `structural | unit | entity | evidence | comparability | conflict | insufficient`;
- `stratum`: lấy từ `meta.json` của bundle, dùng để audit 60 finding theo 8 stratum;
- `errorProvenance`: xem §3.4.

`errorType` là nhãn audit, không thay `ruleId`; nó cho phép kiểm tra phân bố finding mà không suy từ tên rule.

---

## 2. Target binding và contingency

### 2.1. Target

| Hạng mục | Target | Ghi chú |
|---|---:|---|
| Bundle | 20 | 8 dev / 12 test |
| Claim | 80 | 50 positive + 30 negative |
| Expected finding | 60 | trung bình 1,2 finding/positive claim |
| Real measured pair | ≥15 | 10 từ campaign Severson/Lecu + 5 từ campaign thứ hai |
| Real measured finding | ≥10 | **source_native**, trên real measured pair, trải ≥3 error stratum |
| Real measured consistent pair | ≥5 | cặp claim–measurement khớp, dùng kiểm false inconsistency |
| Real measured bundle | ≥4 | valid + provenance + comparability + conflict |
| Non-synthetic bundle | ≥10 | real measured/real source/published/reconstructed |
| Synthetic bundle | ≤10 | target thực tế 9 |
| Real + reconstructed claim | ≥20 | không tính synthetic |

“Expected finding” không phải “finding opportunity”. Opportunity gồm cả negative; finding chỉ là status khác consistent.

### 2.2. Real measured pair — định nghĩa

Một **real measured pair** gồm:

1. một claim có giá trị được công bố/khẳng định, với `claimLocator`;
2. một measurement record độc lập, với `measurementLocator` (file + index/branch) và SHA-256;
3. claim và measurement đến từ **hai nguồn/tài liệu độc lập**; measurement không được derive từ claim, claim không được copy từ chính measurement đó;
4. cùng quantity kind, subject/campaign và context đủ để so sánh; nếu context khác, chỉ dùng cho comparability, không dùng cho discrepancy trực tiếp.

Phân loại claim:

| Origin | Nghĩa | Tính vào real measured pair? |
|---|---|---|
| `real_measured_pair` | Claim + measurement độc lập | Có |
| `real_source_recorded` | Giá trị đọc từ record, không có claim độc lập | Không |
| `real_published` | Datasheet/bài báo, không có measurement | Không |
| `reconstructed` | Fact công khai tổ chức lại | Không |
| `synthetic` | Mutation/negative nhân tạo | Không |

**Real measured finding** chỉ được gán `errorProvenance=source_native`: claim nguồn và measurement thực sự lệch/thiếu. Nếu author sửa claim để tạo mismatch, claim không còn là `real_measured_pair`; nó chuyển thành `reconstructed` + `authored`. Vì vậy không thể đạt target real measured finding bằng lỗi cài.

Oxford ExampleDC hiện là `real_source_recorded`, **không** phải pair. Inventory hiện tại có **0 real measured pair**; target chỉ có hiệu lực sau G0.5.

### 2.3. Contingency nội bộ

Nếu G0.5a/b không đóng:

| Hạng mục | Internal |
|---|---:|
| Bundle | 16 |
| Claim | 64 |
| Expected finding | 48 |
| Negative claim | 24 |
| Synthetic bundle | 8 |
| Reconstructed bundle | 8 |
| Real measured pair | 0 |
| Dev/Test | 8/8 |
| Bundle/stratum | 2 |

Internal dùng 1 dev + 1 test mỗi stratum, không có real data; nhãn author-adjudicated nếu không có second rater. Internal **không** phải target thứ hai, không được gọi external validity; G6 fail.

| Stratum | Bundle | Finding | Negative | Positive | Claim |
|---|---:|---:|---:|---:|---:|
| valid | 2 | 0 | 5 | 0 | 5 |
| structural | 2 | 8 | 3 | 7 | 10 |
| unit | 2 | 6 | 3 | 5 | 8 |
| entity | 2 | 8 | 3 | 7 | 10 |
| provenance | 2 | 10 | 2 | 8 | 10 |
| comparability | 2 | 8 | 2 | 7 | 9 |
| conflict | 2 | 5 | 2 | 4 | 6 |
| insufficient | 2 | 3 | 4 | 2 | 6 |
| **Tổng** | **16** | **48** | **24** | **40** | **64** |

Internal origin: 8 reconstructed bundle + 8 synthetic bundle; 0 real measured.

### 2.4. Trạng thái nguồn hiện tại

Tính đến 30/10/2026:

- 0 real measured pair đã verify.
- Oxford: 1 record, 5 reading, `real_source_recorded`; tối đa là negative/valid, không đủ pair.
- BYD: facts-only; BTO separator: method-only.
- Lecu/Severson: 1 campaign, 103 claim/124 cell; chưa licence/hash.
- HUST/Attia/SNL/de la Vega: chưa tải; là ứng viên campaign thứ hai.

Ước lượng dựng được từ inventory hiện tại: khoảng 4 bundle/16–20 claim, 0 pair. Vì vậy target 20/80/60 chỉ là **binding sau G0.5**, không phải cam kết hiện có.

### 2.5. Gate và thời gian

- G0.5a (14/11/2026): Lecu licence + **3 claim-vs-measurement pilot pair** có hai locator/hash + second rater có tên + 30h ngân sách IAA.
- G0.5b (28/11/2026): campaign đo độc lập thứ hai + **3 pilot pair** có hash + de la Vega/Pylontech/CIRPASS check.
- W6.1 mở rộng lên 10 pair Lecu; W6.2 mở rộng lên 5 pair campaign 2; tổng 15 pair.
- Không chạy test/freeze trước khi G0.5 đóng.
- Freeze sớm nhất 31/01/2027; working assumption 28/02/2027.
- 31/12/2026 chỉ giao v1 final + W0 protocol/pins/register; không claim v2 empirical trong 2026.

---

## 3. Phân tầng và origin

### 3.1. Bảng target

| Stratum | Bundle | Finding | Negative claim | Positive claim | Tổng claim | Dev/Test |
|---|---:|---:|---:|---:|---:|---:|
| valid | 2 | 0 | 6 | 0 | 6 | 1/1 |
| structural | 3 | 10 | 4 | 8 | 12 | 1/2 |
| unit/quantity | 3 | 8 | 6 | 7 | 13 | 1/2 |
| entity | 3 | 10 | 5 | 8 | 13 | 1/2 |
| evidence/provenance | 3 | 12 | 4 | 10 | 14 | 1/2 |
| comparability | 2 | 10 | 3 | 8 | 11 | 1/1 |
| conflict | 2 | 6 | 2 | 5 | 7 | 1/1 |
| insufficient/abstention | 2 | 4 | 0 | 4 | 4 | 1/1 |
| **Tổng** | **20** | **60** | **30** | **50** | **80** | **8/12** |

`mixed` chỉ là `secondaryTag`; không phải stratum.

### 3.2. Ma trận origin × stratum

| Stratum | Real measured | Real source | Real published | Reconstructed | Synthetic | Tổng |
|---|---:|---:|---:|---:|---:|---:|
| valid | 1 | 1 | 0 | 0 | 0 | 2 |
| structural | 0 | 0 | 1 | 1 | 1 | 3 |
| unit | 0 | 0 | 0 | 1 | 2 | 3 |
| entity | 0 | 0 | 1 | 0 | 2 | 3 |
| provenance | 1 | 0 | 0 | 1 | 1 | 3 |
| comparability | 1 | 0 | 0 | 0 | 1 | 2 |
| conflict | 1 | 0 | 0 | 0 | 1 | 2 |
| insufficient | 0 | 0 | 0 | 1 | 1 | 2 |
| **Tổng** | **4** | **1** | **2** | **4** | **9** | **20** |

- 4 real measured bundle nằm ở valid, provenance, comparability, conflict.
- 10 real measured finding nằm ở provenance 4, comparability 3, conflict 3.
- 5 real measured consistent pair nằm trong valid real bundle.
- 9 synthetic bundle; 11 non-synthetic bundle.
- 9 error bundle non-synthetic: 3 real measured + 2 real published + 4 reconstructed.
- Không gọi lỗi do author cài trong bundle reconstructed/real published là “natural”.

### 3.3. Claim origin

| Origin | Claim | Positive | Negative |
|---|---:|---:|---:|
| real_measured_pair | 15 | 10 | 5 |
| real_source_recorded | 1 | 0 | 1 |
| real_published | 10 | 4 | 6 |
| reconstructed | 24 | 14 | 10 |
| synthetic | 30 | 22 | 8 |
| **Tổng** | **80** | **50** | **30** |

- Real + reconstructed claim = 15 + 1 + 10 + 24 = 50 ≥20.
- Real measured pair 15 = 10 finding +5 consistent.
- Valid real measured bundle chứa 5 consistent pair; valid real source bundle chứa 1 claim.
- Synthetic claim 30 nằm trong 9 synthetic bundle; synthetic bundle ≤10.

### 3.4. Error provenance

Mỗi expected finding có `errorProvenance`:

| Giá trị | Nghĩa | Ràng buộc |
|---|---|---|
| `source_native` | Nguồn gốc đã có mâu thuẫn/thiếu/không rõ; dự án không tạo lỗi | Bắt buộc cho real measured finding |
| `authored` | Author cài mismatch/omission vào bundle từ dữ liệu thật/reconstructed | Không dùng trên real measured pair |
| `mutation` | Synthetic operator tạo lỗi | Chỉ synthetic |

`labels/natural_errors.md` liệt kê source-native finding kèm locator. Nếu <10 source-native finding:

- không đạt target real measured finding;
- không lập subgroup “natural vs injected”;
- chỉ báo count và mô tả;
- không dùng từ “natural error rate”.

---

## 4. Nguồn dữ liệu và điều kiện

### 4.1. Campaign, không phải paper

“Source family” được thay bằng **measurement campaign**:

| Campaign | Quy mô | Ứng viên pair | Trạng thái |
|---|---|---:|---|
| Oxford | 1 record mẫu | 0 (source_recorded) | partial |
| Severson/Lecu | 124 cell/103 claim | 10 target (3 pilot) | pending licence/hash |
| HUST | 77 cell | ≥5 target (3 pilot) | pending |
| Attia | 45 cell | ≥5 target (3 pilot) | pending; audit overlap |
| SNL | 30 cell | ≥5 target (3 pilot) | pending |
| de la Vega | EV pack | ≥2 derived | pending; không phải BESS; không dùng làm gate chính |

- Lecu và Severson **cùng một campaign**; không được đếm là hai family.
- Cần ≥2 campaign độc lập, không dùng chung cell/record.
- Trước freeze phải audit cell ID/record overlap; nếu overlap, gộp campaign và báo.

### 4.2. Điều kiện dùng real measured

Mỗi pair phải có:

1. claim locator + measurement locator;
2. SHA-256 cho file measurement và file claim (nếu file);
3. method/conditions;
4. đơn vị gốc và quy đổi (nếu có);
5. licence cho phép dùng và mức được phân phối.

Thiếu một điều kiện → không tính vào target; có thể dùng làm reconstructed.

### 4.3. Real published/reconstructed/synthetic

- Datasheet/BYD/Pylontech: `real_published`; không phải measured.
- Reconstructed: fact công khai tổ chức thành dossier; locator từng fact; không nâng thành measured.
- Synthetic: mutation có `operatorId`/`seed`, không dùng external validity, không chung code path với validator.

### 4.4. Lecu — chống circular

- Nếu claim Lecu là case, Lecu-style baseline không chạy trên claim/cell đó.
- Nếu muốn so sánh Lecu-style, held-out phải theo **cell/record**, không chỉ theo claim; cell ID phải không xuất hiện trong case set.
- Không dùng output Lecu làm labels.
- Nếu không tách được theo cell/record → bỏ Lecu khỏi E3, chỉ thảo luận kiến trúc.

### 4.5. CIRPASS

- Chỉ structural/mapping.
- Không có gold finding mapping → không tính precision/recall finding.
- Chỉ báo mapping coverage và kết quả adjudication 5 attribute (G0.5b); nếu không đủ, bỏ khỏi metric định lượng.

---

## 5. Bundle schema

```text
cases/v2/C-001/
├── input/
│   ├── manifest.json
│   ├── assets.json
│   ├── claims.json
│   ├── evidence.json
│   ├── contexts.json
│   ├── policies.json
│   └── comparison_groups.json
├── labels/
│   ├── opportunities.json
│   ├── expected_assessments.json
│   ├── rationale.md
│   ├── natural_errors.md
│   └── adjudication.md
└── meta.json
```

`meta.json`:

```yaml
bundleId: C-001
familyId: byd-hvs-5.1
sourceCampaign: BYD
sourceRecordIds: []
primaryOrigin: real_measured | real_source_recorded | real_published | reconstructed | synthetic
claimOrigins:
  real_measured_pair: 0
  real_source_recorded: 0
  real_published: 0
  reconstructed: 0
  synthetic: 0
primaryStratum: valid | structural | unit | entity | provenance | comparability | conflict | insufficient
secondaryTags: []
split: dev | test
realMeasuredPairs: 0
realMeasuredFindings: 0
negativeClaims: 0
expectedFindings: 0
errorProvenanceCounts:
  source_native: 0
  authored: 0
  mutation: 0
mutationOperatorId: null
mutationSeed: null
labelsVersion: 1
reviewStatus: author | independently_reviewed | adjudicated
```

- `primaryOrigin` là origin của đa số claim; hòa → chọn mức bằng chứng thấp hơn. Target synthetic đếm theo `primaryOrigin`.
- Mỗi claim có `origin` riêng.
- Validator chỉ đọc `input/`; `meta.json` và `labels/` ngoài input.
- v1 `origin: real` phải migrate sang một trong các giá trị trên; không giữ enum cũ.

---

## 6. Split và leakage

### 6.1. Quy tắc

- Target: 8 dev/12 test; mỗi stratum có ≥1 mỗi bên.
- Internal: 8 dev/8 test; 1/1 mỗi stratum.
- Gán theo **cluster `sourceRecordId`**: `SHA-256(clusterId + ":" + salt)`, sắp xếp trong stratum; salt commit–reveal (§8).
- Mọi bundle/claim cùng `sourceRecordId` vào cùng split; nếu cluster trải stratum, ghi imbalance.
- Mutation family giữ một bên.
- Không dùng test để chỉnh rule/profile/label.
- Stratum <2 bundle: đặt 1 dev, báo gap; không giả vờ đủ hai bên.

### 6.2. Campaign overlap

- Family-disjoint chỉ khả thi nếu ≥5 campaign độc lập và mỗi stratum vẫn có mặt hai bên.
- Với 2–4 campaign, không claim family-disjoint; audit `sourceCampaign × split`; báo số bundle/claim trùng campaign; ghi limitation.
- Cell/record ID trùng giữa hai split → fail freeze.

### 6.3. Leakage audit

- Hash input/label.
- Exact claim signature: `(subjectId, quantityKind, value, unit, contextId)`.
- Normalized signature: cùng quantity/unit sau quy đổi, cùng context.
- Near-duplicate: cùng `sourceRecordId`, cùng normalized signature, hoặc cùng mutation family. Không dùng fuzzy threshold chưa định nghĩa.
- Báo tổng claim occurrence, số nhóm, kích thước nhóm lớn nhất.
- Label/oracle không có trong `input/`.
- Test bundle không được tham chiếu trong dev rationale.

---

## 7. Labels và IAA

### 7.1. Quy trình

1. Author tạo `opportunities.json` từ protocol, không chạy validator.
2. Enumerator độc lập sinh universe; đối chiếu key/count với labels.
3. Sinh `expected_assessments.json` từ opportunities; kiểm tra cùng hash logic.
4. Independent reviewer kiểm 100% bundle real/reconstructed và ≥30% bundle synthetic.
5. Second rater double-annotate **60 opportunity**: 30 expected finding + 30 expected non-finding, chọn ngẫu nhiên trong stratum/rule, trải ≥5 stratum; ghi trọng số `N_h/n_h`.
6. Rater không xem nhãn author; nhận bundle input + rule protocol, không nhận danh sách finding của author.
7. Báo raw exact agreement + weighted agreement + 95% CI (bootstrap theo bundle); báo prevalence thật của universe.
8. Báo PABAK/AC1 (chance-corrected) như secondary; báo design effect do stratified sampling.
9. Cohen's κ chỉ báo nếu n≥40 opportunity và mỗi lớp finding/no-finding ≥10; kèm prevalence. 4-class κ chỉ nếu mỗi status ≥10; nếu không, không báo.
10. Mọi disagreement trên real/reconstructed phải adjudicate; synthetic disagreement ảnh hưởng rule semantics cũng adjudicate; ghi `adjudication.md`.
11. Không dùng LLM làm final label; LLM chỉ pre-screen, human xác nhận.

### 7.2. Ngân sách

- Tối thiểu 30h, kế hoạch 32h:
  - training 2h;
  - review 14 bundle × 40–50 phút ≈ 9,3–11,7h (11 real/reconstructed + 3 synthetic = 14);
  - double annotation 60 opportunity ≈ 10–12h;
  - adjudication 3–5h;
  - buffer 2h.
- Second rater độc lập với author; advisor không làm rater nếu đã duyệt rule (COI).
- Internal 16 bundle: 32 opportunity (2/bundle); gọi **label audit**, không claim reliability/IAA.
- Không có second rater:
  - gọi “author-adjudicated labels”;
  - không IAA/reliability;
  - không benchmark validated;
  - G6 fail.
- Reviewer chỉ kiểm tra, không double-annotate: đó là review, không phải IAA.

### 7.3. Adjudication

- Real/reconstructed: 100% disagreement.
- Synthetic: disagreement ảnh hưởng status/rule; typo thì log.
- Lý do tham chiếu protocol/rule, không tham chiếu output validator.

---

## 8. Freeze

Freeze trước khi xem bất kỳ test outcome nào.

### 8.1. Canonical hash

- JSON: RFC 8785 JSON Canonicalization Scheme (JCS), SHA-256.
- Non-JSON: SHA-256 raw bytes.
- Không tự định nghĩa “sort key” bằng `json.dumps`; W5.8 dùng thư viện JCS và test vector.
- `payloadHash` = SHA-256 của JCS object:
  `{files, metaFiles, opportunitiesHash, labelsHash, pins, targetCounts, split}`.
- Hash gồm:
  - toàn bộ `input/`, `labels/`, `meta.json`;
  - source code + lockfile + environment (OS/Python/deps); nếu không có Git, hash source tree manifest;
  - container image digest nếu dùng;
  - danh sách **từng** ontology pin + import closure (BTO, BattINFO, BDO 0.18.6/0.21, EDO 0.31.1/0.39, CHAMEO, EMMO, QUDT), không chỉ một `pinsHash` opaque;
  - rule/profile version.

### 8.2. Salt commit–reveal

1. W5.8 sinh salt 32 byte; ghi `SHA-256(salt)` + timestamp + người ghi vào `DEC-V2-00x-freeze-salt.md` **trước** khi gán split.
2. Split gán theo **cluster `sourceRecordId`**, không theo bundle: mọi bundle cùng record vào cùng split; hash `SHA-256(clusterId + ":" + salt)`; nếu cluster trải nhiều stratum, ghi imbalance.
3. Nếu split làm trùng record/cell hai bên → freeze fail, không tự sửa salt.
4. Freeze manifest reveal salt; người ngoài kiểm commitment.

### 8.3. Freeze manifest

Ví dụ dưới đây là **schema example, không phải target đã đạt**:

```json
{
  "freezeId": "v2-YYYY-MM-DD",
  "revision": 1,
  "freezeType": "target",
  "createdAt": "2027-02-28T00:00:00Z",
  "schemaVersion": "bev-freeze-1.0",
  "bundleCount": 20,
  "claimCount": 80,
  "findingCount": 60,
  "negativeClaimCount": 30,
  "realMeasuredPairs": 15,
  "realMeasuredFindings": 10,
  "realMeasuredConsistentPairs": 5,
  "realMeasuredBundles": 4,
  "campaignCount": 2,
  "syntheticBundles": 9,
  "nonSyntheticBundles": 11,
  "realReconstructedClaims": 50,
  "sourceCampaigns": ["severson", "hust"],
  "split": {"dev": 8, "test": 12},
  "saltCommitment": "...",
  "saltCommitmentRecordedAt": "2027-01-15T00:00:00Z",
  "saltRevealed": "...",
  "payloadHash": "...",
  "codeHash": "...",
  "lockfileHash": "...",
  "environment": {"os": "...", "python": "...", "containerDigest": null},
  "opportunitiesHash": "...",
  "pins": [
    {"id": "BTO", "version": "c4bcc825", "sha256": "..."},
    {"id": "QUDT", "version": "3.5.3", "sha256": "..."}
  ],
  "pinsHash": "...",
  "files": [{"path": "cases/v2/C-001/input/claims.json", "sha256": "..."}],
  "attestation": {
    "author": "R",
    "reviewer": null,
    "testOutcomeViewedBeforeFreeze": false,
    "statement": "...",
    "timestamp": "...",
    "signature": null
  }
}
```

- `attestation` tách khỏi `payloadHash`; không hash attestation vào payload.
- Có timestamp/timezone; không có reviewer/second rater thì `reviewer: null`, `signature: null` và ghi limitation.
- `freezeType=target` yêu cầu target §2.1; `freezeType=internal` yêu cầu internal §2.3. Verifier kiểm conditional, không chỉ schema.
- Split `dev + test` phải cộng `bundleCount`; verifier kiểm.

### 8.4. Kiểm soát test

- Test labels được giữ bởi custodian (advisor/IR) hoặc niêm phong hash; author không mở trước freeze.
- Không có custodian: self-attestation, ghi rõ không tamper-evident.
- `freeze.py build/verify` là deliverable **W5.8** (10h), gồm JCS test vector, salt commitment template, dry-run trên 8 bundle v1. W0.4 chỉ chốt spec; chưa có tool thì không chạy test.
- Schema manifest: `v2/schema/freeze_manifest.schema.json`.
- Sau freeze: chỉ sửa blocker; mọi thay đổi test/label tạo freeze mới + deviation log.

---

## 9. Baselines

| Baseline | Vai trò | Giới hạn |
|---|---|---|
| B0 | minimal structural (required fields/datatype) | không finding-level đầy đủ |
| B0′ (B0P-S6) | 6 structural checks: required fields, datatype, unit syntax, subject present, source present, context present | claim-level |
| B1 | B0′ + R02/R03 | entity/quantity |
| B2 | B1 + R05 | comparability |
| B3 | B2 + R04/R06 | full evidence-aware |
| B3-S2 | B2 + 2 **placebo rule** luôn trả `consistent` (R04P/R06P), cùng input access và cùng số rule với B3 | equal-rule-count placebo; không có evidence semantics |
| Lecu-style | claim/measurement + conditions + coverage gate | Mode A: Lecu là case → không chạy Lecu baseline; Mode B: held-out cell/record cho baseline, case từ campaign khác |
| CIRPASS | structural DPP mapping | không P/R finding; chỉ coverage + adjudication |

B0′ mapping để score được:

| Structural check | Rule/focus chuẩn hóa |
|---|---|
| S01 required fields | R01 / claim |
| S02 datatype | R01 / claim |
| S03 unit syntax | R02 / claim |
| S04 subject present | R03 / claim |
| S05 source present | R04 / claim |
| S06 context present | R04 / claim |

Nếu nhiều S-check cùng rule/focus, lấy status xấu nhất theo precedence §1.4; không nhân đôi finding.

Nguyên tắc:

- Cùng input/split/labels.
- Primary contrast pre-specified: B3 vs B2 trên evidence/comparability/conflict stratum, strict F1.
- B3 vs B3-S2 là placebo kiểm tra rule-count: B3-S2 có cùng số rule nhưng không có evidence semantics; nếu B3-S2 chưa implement, mọi so sánh B3 với baseline ít rule hơn chỉ là descriptive, không claim causal.
- B3 vs B0/B0′ descriptive.
- Lecu Mode A/B như bảng; không dùng output Lecu làm labels; Mode B phải có label độc lập cho held-out cell.
- CIRPASS không finding-level.
- Trace tách khỏi F1: B3−trace chỉ báo trace completeness, không kỳ vọng đổi finding.
- Không dùng output Lecu làm labels.

---

## 10. Metrics

### 10.1. Primary

- **Strict finding F1**: matching `(ruleId, ruleVersion, focusType, focusId, status)`.
- **Detection-only F1**: bỏ status khỏi khóa; báo riêng.
- **Status confusion matrix**: 4×4.
- Missed finding rate.
- Wrong inconsistent share.
- Not-comparable accuracy.
- Trace completeness: rule, focus, evidence, context, witness.

Out-of-universe prediction:

- tính là FP;
- báo riêng `outOfUniversePredictions`;
- nếu >5% predicted finding, freeze review phải điều tra rule applicability.

### 10.2. Secondary

- Mapping precision/coverage (BTO/BattINFO/BDO).
- Coverage distribution.
- Risk–coverage/AURC: coverage = tỷ lệ evidence/context axis bắt buộc có mặt; risk = (missed finding + false inconsistency)/retained; báo điểm rời rạc, không nội suy nếu thiếu.
- Real claim-vs-measurement discrepancy (chỉ pair).
- Runtime.
- IAA (nếu có second rater).

### 10.3. Subgroup

- origin: real_measured_pair / real_source_recorded / real_published / reconstructed / synthetic;
- level: cell/module/pack/stack;
- rule;
- sourceCampaign;
- errorProvenance: source_native/authored/mutation.

Subgroup chỉ báo descriptive + CI; không p-value trừ khi pre-specify và BH FDR. Không subgroup natural nếu <10 source_native finding.

### 10.4. CI

- Paired bootstrap theo bundle, ≥2.000 lần, 95% CI.
- Family/campaign sensitivity chỉ khi ≥5 campaign; với 2 campaign, không báo cluster CI theo campaign.
- Không p-hack; primary contrast đã chốt trước freeze.

---

## 11. Experiments

| ID | Nội dung | Điều kiện |
|---|---|---|
| E1 | Main: B0, B0′, B1, B2, B3, B3-S2; primary contrast B3 vs B2 | target đạt; nếu không, internal only |
| E2 | Per-rule leave-one-out R04/R05/R06 | cùng test set; trace tách riêng |
| E3 | External Lecu/CIRPASS | Lecu hold-out theo cell + licence; CIRPASS structural |
| E4 | Abstention risk–coverage | coverage đủ dải |
| E5 | Human review/IAA | 60 opportunity (30/30); second rater |
| E6 | Clean replay | package + hash + verifier |

---

## 12. Stop/downgrade rules

- <15 real measured pair hoặc <10 real measured finding (source_native) hoặc <5 consistent pair hoặc <2 campaign hoặc <4 real measured bundle → không chạy target; internal only; G6 fail.
- Không có second rater → author-adjudicated; không IAA; G6 fail.
- Lecu licence/data không có → bỏ Lecu khỏi case và E3.
- Không tách được Lecu case/baseline theo cell → bỏ Lecu baseline.
- CIRPASS mapping không đủ → bỏ khỏi metric định lượng.
- Freeze/tooling/verify fail → không chạy test.
- B3-S2 không implement → không claim rule-count causal.
- <10 source-native finding → không subgroup natural; chỉ báo count.
- Test/label đổi sau freeze → freeze mới + deviation log.
- Coverage confound không kiểm soát → không dùng coverage làm selection/lifetime.

---

## 13. Kết luận

Benchmark v2 chỉ hợp lệ nếu:

- opportunity universe đóng, focus canonical, status được matching;
- target 20/80/60/30 có ≥15 real measured pair từ ≥2 campaign, ≥10 real finding source_native, ≥5 consistent pair, ≥4 real bundle;
- synthetic ≤10 và error provenance được ghi;
- split 8/12, campaign overlap được audit;
- human labels/IAA đúng 30–32h, hoặc downgrade rõ;
- freeze JCS + hash đầy đủ + salt commit–reveal trước outcome;
- Lecu không circular, CIRPASS chỉ structural;
- B3-S2 kiểm soát rule-count;
- package tái lập.

Nếu bất kỳ điều kiện nào không đạt, kết quả chỉ được gọi là **internal implementation check**.
