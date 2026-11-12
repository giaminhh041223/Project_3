# Benchmark protocol — bộ đánh giá môn học (A3)

**Ngày:** 12/11/2026. **Người lập:** Claude (AI), theo master plan mục A3. **AI-assisted; no human review.**
Giao thức này phải được commit **trước** khi tạo ca mới (A3b/A3c). Sau freeze 01/12/2026, mọi thay đổi là phiên bản mới và báo cáo cả hai. Giao thức MVP 28/10 giữ ở phụ lục.

## 1. Đơn vị và quy mô

- **Bundle:** một hồ sơ (`input/` gồm `claims, assets, contexts, evidence, comparison_groups, policies, manifest`). **Claim:** một phát biểu tham số. **Finding:** một kết quả rule khác `consistent_with_checked_rules`.
- Mục tiêu 40 bundle, tối thiểu 30: khoảng 10 ca nguồn thật (A3b, danh sách ở `plan/paper/reports/R4_real_claims.md`) và khoảng 30 ca đột biến (A3c) phủ đủ 6 họ lỗi ở mục 4, cộng ca đối chứng hợp lệ và ca biên.
- Giữ nguyên 8 bundle MVP + H-001. Kết quả trên chúng chỉ được gọi là "kết quả fixture giai đoạn MVP".

## 2. Đặc tả mà nhãn dựa vào

Nhãn được viết từ **văn bản đặc tả**, không từ code hay output:

- `protocol/rule_register.csv` (cột `checks`, `status_on_*`, `never`);
- `protocol/evidence_matrix.md` (R04);
- `protocol/comparability_policy.md` và `policies.json` của bundle (R05/R06);
- giao thức này (mục 3–4).

Người gán nhãn **không** đọc `src/`, `results/`, output của `run.py`/`run_all.py`, nhãn của người khác. Khi đặc tả không nói rõ, rubric mục 3.4 quyết định. Nếu engine làm khác rubric, đó là một kết quả (lỗi engine hoặc lỗi đặc tả, ghi vào phân tích lỗi), **không** sửa nhãn.

## 3. Rubric gán nhãn

### 3.1 Người chấm thấy gì

| | Người chấm 1 (tác giả) | Người chấm 2 |
|---|---|---|
| `input/` của bundle | có | có |
| Tài liệu đặc tả mục 2 | có | có |
| `meta.json` (origin, operator, family) | có (không tránh được: tác giả tạo đột biến) | **không**; nhận bản `input/` đã bỏ `meta.json` và `manifest.notes` |
| Nguồn gốc (PDF/datasheet/locator) của ca thật | có | có |
| Output engine, nhãn người kia | không | không |

Giới hạn ghi trong báo cáo: người chấm 1 biết toán tử đột biến nên nhãn của họ không mù.

### 3.2 Bộ nhãn

File `labels/expected_assessments.json`: danh sách `{ruleId, focus, status}`.

- `status` ∈ `inconsistent` | `insufficient_evidence` | `not_comparable`. Mục không liệt kê được hiểu là `consistent_with_checked_rules` hoặc không áp dụng.
- `focus`: `{"claimId": ...}` cho R01–R04; `{"leftClaim": ..., "rightClaim": ...}` cho R05/R06 (không phân biệt thứ tự).
- `ruleId` ∈ R01–R06. R07/R08 chưa có trong engine, không gán.
- Mục chưa chắc: ghi vào `labels/notes.md` với lý do, vẫn chọn một nhãn tốt nhất. Mục này đi vào khâu xử lý bất đồng (3.5).

### 3.3 Cách đi qua một bundle

1. Với **mỗi claim**, xét lần lượt R01, R02, R03, R04. Mỗi rule xét **độc lập trên đầu vào của chính nó** (cột `checks`): một claim lỗi R01 vẫn được xét R02–R04 trên các trường còn lại.
2. Với **mỗi cặp claim trong cùng một comparison group**, xét R05. Chỉ xét R06 khi R05 kết luận `comparable`; nếu không, không gán R06.
3. Trường bắt buộc bị thiếu (khác với sai giá trị) → `insufficient_evidence` cho **mọi** rule có trường đó trong cột `checks` (ví dụ thiếu `quantityKind` → R01 và R02 cùng `insufficient_evidence`, như T-001).
4. Thiếu bằng chứng không bao giờ là `inconsistent` (R04 `never`). R05 không tạo `inconsistent`.

### 3.4 Quy ước khi đặc tả không nói rõ

| Tình huống | Quy ước |
|---|---|
| Biên dung sai (giá trị, nhiệt độ, C-rate) | **Bao gồm biên**: chênh lệch = dung sai → khớp. Giá trị biên chọn sao cho số thập phân chính xác quyết định được; nếu engine khác do làm tròn số thực thì ghi ER5, không sửa nhãn |
| `rawValue` không phải số | R01 `inconsistent` (sai kiểu trường bắt buộc). Register chưa liệt kê kiểm kiểu, nên ca này cố ý kiểm phần đặc tả còn hở |
| `subject` trỏ tới asset không tồn tại | R03 `inconsistent` |
| Đổi đơn vị cùng thứ nguyên (Wh ↔ kWh) | Không là lỗi; R06 so sau khi đổi đơn vị |
| Ah ↔ kWh | Không đổi (R02 `never`). Cặp claim khác `quantityKind` → R05 `not_comparable` |
| Đơn vị sai thứ nguyên nhưng `quantityKind` đúng | R02 `inconsistent`; với cặp comparable chứa claim đó, R06 `insufficient_evidence` (không đổi đơn vị được) |
| Thứ tự trong R05 | (1) khác subject, `quantityKind` hoặc `quantityDefinition` → `not_comparable`; (2) một trục có ở cả hai vế mà lệch ngoài dung sai → `not_comparable`; (3) thiếu trục bắt buộc ở một vế → `insufficient_evidence`; (4) còn lại → comparable. `not_comparable` thắng `insufficient_evidence` vì đã chắc chắn không so được |
| Mẫu số của dung sai tương đối (R06) | `abs(a − b) ≤ tol × max(abs(a), abs(b))`, sau khi đổi về cùng đơn vị |
| Enum sai giá trị | Rule kiểm enum đó (R01; R02 cho `quantityDefinition`) → `inconsistent`. Rule khác chỉ dùng trường đó làm đầu vào (ví dụ R04 dùng `assertionType`, `claimUse`) → `status_on_unknown` của rule đó |
| Phạm vi bằng chứng (R04) | Chỉ kiểm khi evidence khai báo `appliesToSubject`; khác subject của claim → `insufficient_evidence`. Evidence không khai báo → không tạo finding phạm vi |
| `rawValue` không phải số | Thêm: với cặp comparable chứa claim đó, R06 `insufficient_evidence` |

### 3.5 Bất đồng và người chấm thứ hai

- **Tập mục để tính đồng thuận** (cố định trước khi chấm): mọi claim × R01–R04, và mọi cặp trong comparison group × R05–R06, với 4 lớp (thêm `consistent`). Số mục được ghi trước khi chấm.
- Người chấm 2 chấm **15 bundle** chọn ngẫu nhiên theo phân tầng họ lỗi (seed ghi trong `cases/rater2_sample.json`, chọn trước khi chấm), độc lập với người chấm 1.
- Báo: tỷ lệ đồng thuận thô, Cohen's κ trên 4 lớp, và đồng thuận dương (chỉ trên mục ít nhất một người gán khác `consistent`), vì phần lớn mục là `consistent` nên κ một mình dễ gây hiểu nhầm. Báo theo họ lỗi.
- **Hoà giải:** hai người bàn từng mục lệch, dựa vào đặc tả mục 2. Giữ nguyên `labels/rater1.json`, `labels/rater2.json`; `expected_assessments.json` là bản hoà giải. Mục không thống nhất được → đánh dấu `ambiguous` trong `notes.md`, loại khỏi chỉ số chính, báo riêng (ER3).
- Rubric chỉ được sửa trước freeze, mỗi lần sửa ghi ngày và lý do ở mục 8; nhãn đã viết phải chấm lại theo rubric mới.
- Không có người chấm 2 trước 28/11 → ghi "nhãn một tác giả" là giới hạn; không dùng từ "validated".

## 4. Toán tử đột biến → finding kỳ vọng

Đây là đặc tả, suy từ các văn bản ở mục 2. Mỗi biến thể áp **một** toán tử lên một bundle gốc đã được gán nhãn đối chứng; finding sẵn có của bundle gốc vẫn giữ. Nhãn của từng ca vẫn được viết tay theo bảng này và rubric, không sinh tự động.

| Họ | Mã | Toán tử | Finding kỳ vọng |
|---|---|---|---|
| F1 thiếu trường | M01 | Xoá một trường bắt buộc của claim (`quantityKind`, `quantityDefinition`, `rawValue`, `rawUnitText`, `subject`, `sourceEvidence`, `contextId`…) | R01 `insufficient_evidence` + mọi rule khác có trường đó trong `checks` cũng `insufficient_evidence` (3.3 bước 3) |
| F1 | M02 | Hai claim trùng `claimId` | R01 `inconsistent` trên claimId đó |
| F1 | M03 | Giá trị enum ngoài danh sách (`assertionType`, `claimUse`) | R01 `inconsistent` + R04 `insufficient_evidence` (quy ước enum, 3.4) |
| F2 sai kiểu/đơn vị | M04 | Đơn vị khác thứ nguyên với `quantityKind` (năng lượng ghi Ah) | R02 `inconsistent`; R06 `insufficient_evidence` cho cặp comparable chứa claim đó |
| F2 | M05 | `quantityDefinition` ngoài enum (ví dụ `measured`) — **chỉ ở test** | R01 `inconsistent` + R02 `inconsistent` |
| F2 | M06 | `rawValue` là chuỗi không phải số | R01 `inconsistent`; R06 `insufficient_evidence` cho cặp comparable chứa claim đó (quy ước 3.4) |
| F3 sai cấp | M07 | `subject` trỏ tới asset không tồn tại | R03 `inconsistent`; R04 `insufficient_evidence` nếu evidence khai báo subject khác; R05 `not_comparable` cho cặp trong nhóm |
| F3 | M08 | Asset có `level` ngoài danh sách cấp | R03 `inconsistent` |
| F3 | M09 | Tạo chu trình `partOf` | R03 `inconsistent` cho claim có subject trong chu trình |
| F3 | M10 | Bằng chứng đo cấp cell gắn cho claim cấp pack | R04 `insufficient_evidence` |
| F4 nhầm công bố/đo | M11 | `published` → `measured`, bằng chứng chỉ là tài liệu | R04 `insufficient_evidence` |
| F4 | M12 | `measured` → `published`, bằng chứng chỉ là bản ghi đo | R04 `insufficient_evidence` |
| F4 | M13 | `claimUse` → `quality-qualified` khi không có hiệu chuẩn | R04 `insufficient_evidence` |
| F4 | M14 | `derived` mà không có DerivationRecord | R04 `insufficient_evidence` |
| F5 khác điều kiện | M15 | Một vế lệch trục bắt buộc vượt dung sai (25 vs 15 °C) | R05 `not_comparable`; không R06 |
| F5 | M16 | Xoá một trục bắt buộc khỏi context một vế | R05 `insufficient_evidence`; không R06 |
| F5 | M17 | Khác `method` dưới policy method exact | R05 `not_comparable`; không R06 |
| F5 | M18 | Khác `quantityDefinition` giữa hai vế (usable vs nominal) — **chỉ ở test** | R05 `not_comparable`; không R06 |
| F6 mâu thuẫn thật | M19 | Dịch giá trị một vế vượt dung sai, cùng context | R06 `inconsistent` |
| F6 | M20 | Nhân bản claim với ID mới và giá trị khác, cùng context và nhóm — **chỉ ở test** | R06 `inconsistent` |
| Đối chứng | C00 | Bundle gốc không đổi | Chỉ finding của bundle gốc |
| Đối chứng | C01 | Dịch giá trị trong dung sai | Không finding mới |
| Đối chứng | C02 | Đổi đơn vị cùng thứ nguyên, giá trị tương đương (5,12 kWh ↔ 5120 Wh) | Không finding mới |
| Biên | E01 | Chênh giá trị đúng bằng dung sai | Không finding mới (bao gồm biên) |
| Biên | E02 | Chênh giá trị vượt dung sai một đơn vị chữ số cuối | R06 `inconsistent` |
| Biên | E03 | Nhiệt độ lệch đúng 2,0 °C / 2,1 °C dưới policy ±2 °C | Không finding mới / R05 `not_comparable` |
| Biên | E04 | C-rate lệch đúng 0,05 / 0,06 dưới policy ±0,05 | Không finding mới / R05 `not_comparable` |

Họ "gán sai cấp" chỉ kiểm được phần có trong dữ liệu (tồn tại, cấp hợp lệ, chu trình, phạm vi bằng chứng). Đặt nhầm một giá trị pack cho subject cell mà không có cặp so sánh thì engine không có cách phát hiện; không tạo ca kiểu này.

## 5. Chia dev/test

- Chia theo `familyId` (bundle gốc): mọi biến thể của một bundle gốc nằm cùng một tập.
- Khoảng 50/50 theo số family. Tập test phải có ít nhất một ca mỗi họ F1–F6, một ca đối chứng và một ca biên.
- M05, M18, M20 chỉ xuất hiện ở test; dev không được có ca nào dùng chúng.
- `meta.json` mỗi ca ghi `origin`, `split`, `familyId`, `operator`, `labeler`, `independentReview`.

## 6. Thứ tự commit và freeze

1. Commit giao thức này.
2. Commit `input/` của ca mới (do `tools/build_cases.py`, `tools/mutate_cases.py` sinh; công cụ chỉ ghi input, không import `src/bev`).
3. Commit nhãn người chấm 1; sau đó nhãn người chấm 2 và bản hoà giải.
4. `tools/audit_cases.py` báo 0 leakage.
5. Freeze 01/12/2026: manifest hash input + nhãn + code (dạng `bench/freeze_2026-10-28.json`), commit riêng.
6. Chỉ sau đó mới chạy engine trên tập test (A4).

Kiểm thứ tự bằng `git log` trên `cases/` và `results/`. Ngưỡng/dung sai trong `policies.json` không sửa sau khi xem kết quả test.

## 7. Chỉ số

Giữ theo `protocol/analysis_plan.md`: F1 theo rule và theo họ lỗi, tỷ lệ kết luận nhầm `consistent` khi kỳ vọng `insufficient_evidence`/`inconsistent`, số lần `not_comparable` bị nhầm thành `inconsistent`, CI bootstrap theo bundle. Không p-value. Báo cả khi B3 không tốt hơn đối chứng.

## 8. Nhật ký sửa rubric

| Ngày | Sửa | Lý do |
|---|---|---|
| 12/11/2026 | Bản đầu | A3a |
| 12/11/2026 | Thêm 5 quy ước ở 3.4 (thứ tự R05, mẫu số dung sai, enum sai, phạm vi bằng chứng, đơn vị sai thứ nguyên) và bổ sung finding kéo theo cho M03, M04, M06, M07 | Lộ ra khi thiết kế ca A3b/A3c, trước khi viết nhãn mới nào và trước khi chạy engine trên ca mới. Nhãn MVP 28/10 không chấm lại |

---

## Phụ lục: giao thức MVP 28/10/2026 (lịch sử)

8 bundle (dev B-001..B-004, test T-001..T-004), nhãn do tác giả tự viết, không có người chấm độc lập. Baseline: B0 = R01; B0′ = sáu kiểm tra cấu trúc; B1 = R01+R02+R03; B2 = B1+R05; B3 = cả sáu rule. Hold-out ở MVP: đột biến `quantityDefinition` và cặp trùng chỉ ở test; bộ sinh không import code rule. Các baseline này dùng lại cho E1 (A4).
