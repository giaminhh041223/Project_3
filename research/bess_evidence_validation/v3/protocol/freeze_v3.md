# Freeze protocol v3.0 — kế thừa v2 §8, khác biệt cho trajectory/stage

**Ngày:** 01/11/2026  
**Trạng thái:** **Spec — output V0.4; CHƯA freeze.** Không có `freezeId`, không có salt, không có ngày freeze. V4 chưa mở.  
**Căn cứ:** `v2/protocol/benchmark_protocol_v2.md` §6, §8 (JCS/salt/verifier/cluster split); `v3/decisions/DEC-V3-002-definitions-freeze.md`; `plan/v3/00_SCOPE.md` §2, §7, §8; `plan/v3/01_WBS.md` V0.4, V4.4  
**Liên quan:** `v3/data/register_v3.csv`; `v3/decisions/RISK_REGISTER_V3.md` (RK-V3-02/03/04/08)

---

## 1. Mục đích và giới hạn

File này chốt **cách** freeze benchmark v3 khi V4 mở: cái gì đã cố định từ V0, cái gì còn để mở, và các khác biệt bắt buộc so với v2. Đây là **spec**, không phải biên bản freeze: chưa có bundle, chưa có nhãn, chưa có split, chưa có salt.

Ba giới hạn phải đọc trước:

1. **Không có ngày freeze.** V4 chưa mở vì còn chờ G0.5b (campaign độc lập thứ hai) và dữ liệu BMS nếu RQ3.2 mở (`00_SCOPE` §5). Đặt ngày bây giờ sẽ là cam kết rỗng.
2. **Không có salt.** Salt chỉ được sinh khi freeze thật; sinh sớm rồi để đó là giảm tính commit–reveal.
3. **Không mượn mốc của v2.** Các mốc "sớm nhất 31/01/2027 / working 28/02/2027" trong `benchmark_protocol_v2.md` §2.5 là của **v2**, không phải của v3. v3 không kế thừa ngày.

---

## 2. Kế thừa nguyên trạng từ v2 §8

| Cơ chế | Quy định v2 được kế thừa | Áp dụng cho v3 |
|---|---|---|
| Canonical hash | JSON dùng **RFC 8785 JCS**, SHA-256; non-JSON hash raw bytes; không tự định nghĩa "sort key" bằng `json.dumps` | Giữ nguyên; `definitionsHash` của `DEC-V3-002` cũng tính bằng JCS |
| `payloadHash` | SHA-256 của JCS object `{files, metaFiles, opportunitiesHash, labelsHash, pins, targetCounts, split}` | Giữ nguyên, thêm `definitionsHash`, `clusterUnit`, `policyStrata`, `stageRuleVersion` |
| Phạm vi hash | Toàn bộ `input/`, `labels/`, `meta.json`; source code + lockfile + environment; container digest nếu có; **từng** ontology pin + import closure; rule/profile version | Giữ nguyên; v3 hash thêm `context_v3` (có `socBasis`, `socWindowAchieved`) |
| Salt commit–reveal | Salt 32 byte; ghi `SHA-256(salt)` + timestamp + người ghi vào DEC **trước** khi gán split; split tính bằng `SHA-256(clusterId + ":" + salt)`; manifest reveal sau | Giữ nguyên, với `clusterId` = cell (§3.1) |
| Verifier | `freeze.py build/verify` là deliverable W5.8 của v2, có JCS test vector, salt template, dry-run; verifier kiểm conditional chứ không chỉ schema | v3 phải có verifier tương thích **trước** khi freeze; không freeze bằng script tự viết ngoài luồng |
| Attestation | Tách khỏi `payloadHash`; có timestamp/timezone; thiếu reviewer thì `reviewer: null`, `signature: null` + ghi limitation | Giữ nguyên; v3 thêm trường `stageLabelsFromFrozenDefinition: true` |
| Custodian | Test labels giữ bởi custodian (advisor/IR) hoặc niêm phong hash; không có custodian → self-attestation, ghi rõ không tamper-evident | Giữ nguyên; nếu chưa có người, phải ghi rõ trong manifest |
| Sau freeze | Chỉ sửa blocker; mọi thay đổi test/label tạo freeze mới + deviation log | Giữ nguyên |
| Leakage | Hash input/label; exact/normalized signature; near-duplicate; label/oracle không nằm trong `input/`; test bundle không được tham chiếu trong dev rationale | Giữ nguyên, thêm kiểm tra cell (§8) |

---

## 3. Khác biệt bắt buộc của v3

### 3.1. Split theo **cell**, không theo chu kỳ (chống pseudoreplication)

- `clusterId` của v3 = **cell**: `sourceCampaign + ":" + cellId` (với Severson: batch + cell index/channel). Mọi bundle, claim, evidence, nhãn của cùng một cell phải nằm **cùng một split**.
- **Cấm** dùng chu kỳ làm đơn vị split, kể cả khi một cell có hàng trăm/hàng nghìn chu kỳ. Chu kỳ trong một cell là **repeated measures**, không phải mẫu độc lập; 26.904 dòng summary của spike đến từ 47 cell, không phải 26.904 mẫu.
- Split tính bằng `SHA-256(clusterId + ":" + salt)`, sắp xếp trong stratum; hai bên phải có **0 cell trùng**. Nếu cell trùng hai bên → freeze fail, không tự sửa salt.
- Quan hệ với v2: v2 §8.2 đã yêu cầu split theo cluster `sourceRecordId`; v3 **làm rõ** cluster đó là cell và **cấm** cách làm "mỗi chu kỳ một dòng test". Đây là làm rõ, không phải mâu thuẫn.

### 3.2. Strata theo **policy label**, không pool 20 policy

- Dữ liệu Severson có **20 nhãn policy** khác nhau, mỗi policy 1–vài cell (`v3_spike/README.md` §1). Vì vậy:
  - Mọi báo cáo mô tả phải **tách theo policy**, có `n` cell từng policy.
  - **Không** gộp 20 policy thành một quần thể rồi báo "tuổi thọ trung bình", "fade trung bình của dataset", hay so sánh policy này với policy kia khi `n = 1`.
  - Nếu buộc phải có số tổng hợp, phải khai báo là **cell-weighted** hoặc **policy-weighted**, nêu rõ trọng số, và không dùng nó để suy nhân quả protocol.
- Policy stratum là **trục dữ liệu**, độc lập với **error stratum** của benchmark (valid/structural/unit/entity/provenance/comparability/conflict/insufficient — kế thừa v2 §3.1). Không thay thế nhau: finding vẫn phân tầng theo error stratum; split/reporting phân tầng theo policy.
- Policy có 1 cell: đặt **nguyên cell** vào một bên, ghi imbalance; **không** xé chu kỳ để có mặt hai bên; **không** gộp policy để cân bằng giả.
- Policy label **không** được dùng để suy stage (xem §6) và không được dùng làm feature mà không khai báo + ablation, vì policy gắn chặt với `cycle_life` (confounding, RK-V3-03).

### 3.3. Freeze trước khi chạy outcome

- Thứ tự bắt buộc: pre-register định nghĩa + rule version → sinh salt + commitment → gán split → verify 0 overlap → build manifest → verify → attestation → **sau đó** mới chạy outcome.
- Không ai được xem test outcome, nhãn test, hay kết quả rule trên test trước freeze. `attestation.testOutcomeViewedBeforeFreeze` phải là `false`; nếu `true`, freeze invalid.
- Nhãn stage phải được tính **chỉ** từ định nghĩa đã freeze (D3-1…D3-4, D3-6…D3-8) + reference cycle; không được tính lại sau khi xem kết quả.

### 3.4. Định nghĩa đã freeze từ V0 — không chờ V4

`DEC-V3-002` đã chốt D3-1…D3-8 (D3-5: nghĩa vụ biểu diễn; tham số phương pháp ở V1). Vì vậy khi V4 mở, **không** được thương lượng lại định nghĩa theo kết quả; chỉ được supersede bằng DEC trước V1 (xem `DEC-V3-002` §5).

### 3.5. Context v3 phải hash cả cửa sổ SOC thực đạt

- `context_v3` bắt buộc có `socBasis` (D3-8) và `socWindowAchieved` (D3-6), tách khỏi nominal C-rate. Context thiếu một trong hai → evidence invalid, không được đưa vào freeze.
- Lý do: ở EOL, 3/4 cell trong spike mất bước chuyển rate và chạm 3,6 V khi mới 19–46% SoC; "fast charge" khi đó không còn là protocol thiết kế. Freeze một context chỉ có nominal C-rate sẽ hash một mô tả sai.

---

## 4. Cái gì **được freeze ở V0**

| Hạng mục | Giá trị / quy tắc | Nguồn |
|---|---|---|
| D3-1…D3-4, D3-6…D3-8 | Đúng `DEC-V3-002` §3 | `DEC-V3-002` |
| Ngưỡng stage | BOL > 0,90; MOL 0,80–0,90; EOL < 0,80; biên 0,90 và 0,80 thuộc MOL | `DEC-V3-002` D3-4 |
| Quy tắc stage | Chỉ từ SoH đã freeze + reference cycle; **cấm** `cycle_life`, charge time, protocol label, outcome | `DEC-V3-002` D3-4; `00_SCOPE` §10 RK-V3-02 |
| Knee | Chỉ `knee_observed` + method + params; cấm cơ chế; tham số chốt ở V1 | `DEC-V3-002` D3-5 |
| Comparability | Khớp hoặc hiệu chỉnh có công bố; thiếu → `not_comparable`; bắt buộc `socWindowAchieved` | `DEC-V3-002` D3-6 |
| Evidence tối thiểu | summary + RPT; EIS chỉ cho claim điện trở | `DEC-V3-002` D3-7 |
| SOC basis | Khai báo cả nhãn protocol (dung lượng tham chiếu cố định) và SoC tái tạo (% dung lượng chu kỳ) + cơ sở C-rate | `DEC-V3-002` D3-8 |
| Đơn vị split | `clusterId` = cell; cấm split theo chu kỳ | §3.1 |
| Strata dữ liệu | Policy label; không pool 20 policy | §3.2 |
| Register dữ liệu | `v3/data/register_v3.csv`: hash/locator/licence/status từng nguồn; mọi dòng `has_bms_ground_truth=no` | register V0.2 |

Đây là freeze **phương pháp**, không phải freeze benchmark. V0 **không** phát hành `freezeId`.

---

## 5. Cái gì **chưa freeze** (và vì sao)

| Hạng mục | Trạng thái | Điều kiện chốt |
|---|---|---|
| Salt + commitment | **Chưa tạo**; không có `SHA-256(salt)` nào được ghi | Khi V4 mở, sau khi definitions hash được chốt |
| Ngày freeze | **Chưa đặt**; V4 chưa mở | Sau G0.5b (+ BMS nếu RQ3.2), khi có campaign 2 |
| Bundle/claim/finding counts | **Chưa chốt**; WBS V4.2 ghi "provisional 12 bundle / 48 claim / 36 finding / 18 negative" — là ước lượng lập kế hoạch, **không phải** target đã freeze | V4.2 sau khi có dữ liệu |
| Tập test + nhãn | Chưa tồn tại | V4.2–V4.3 |
| Custodian / second rater | Chưa có tên | V4.3 |
| Ontology pins + closure | Chưa pin cho term lão hóa | V1.1–V1.3 |
| Rule/profile version | Chưa có engine v3 | V3 |
| Code/lockfile/environment hash | Chưa có | V3–V4 |
| Error stratum của benchmark | Kế thừa khung v2 §3.1, nhưng chưa gán bundle v3 | V4.2 |

Không được suy "đã freeze" từ việc file này tồn tại. Trạng thái đúng là: **spec đã có, freeze chưa có**.

---

## 6. Ràng buộc cứng khi gán nhãn stage

1. **Đầu vào hợp lệ duy nhất:** `SoH_k` tính từ D3-1/D3-2 với `definitionId` + `referenceCycle` đã khai báo, và `Q_ref` lấy từ đúng các chu kỳ đã ghi.
2. **Cấm** dùng `cycle_life` (kể cả EOL80 của dataset) làm nhãn stage, làm nhãn MOL/EOL, hoặc làm feature gián tiếp (ví dụ "cell này sắp EOL vì `cycle_life` = 400").
3. **Cấm** dùng charge time, nhiệt độ, hay policy label làm nhãn stage. Charge time trôi +7,40 phút BOL→EOL trong spike nhưng bị nhiễu bởi chính dung lượng, nên chỉ là tín hiệu mô tả, không phải nhãn.
4. **Cấm** dùng kết quả rule/outcome để gán lại stage (stage leakage).
5. Chu kỳ chuyển stage = chu kỳ **đầu tiên** vượt ngưỡng theo chiều suy giảm; phải ghi cả `sohAtTransition` và `cycleAtTransition`; nếu trajectory không chạm ngưỡng trong dữ liệu → ghi `stage_not_reached` + `data_truncated=true`, không nội suy.
6. Thiếu `referenceCycle` hoặc thiếu `definitionId` → **`insufficient_evidence`**, không mặc định D1/D2, không mặc định cycle 1.
7. Nhãn stage phải tái lập được từ `cells_summary` đã hash; audit V4.3 kiểm 100% nhãn, đối chiếu ngược ra chu kỳ gốc.

---

## 7. Freeze manifest v3 — schema dự thảo (không phải bản đã đạt)

```json
{
  "freezeId": null,
  "schemaVersion": "bev-freeze-3.0-draft",
  "revision": 0,
  "freezeType": null,
  "createdAt": null,
  "definitionsHash": null,
  "definitionIds": ["D3-1", "D3-2", "D3-3", "D3-4", "D3-5", "D3-6", "D3-7", "D3-8"],
  "clusterUnit": "cell",
  "clusterIdPattern": "sourceCampaign:cellId",
  "splitRule": "SHA-256(clusterId + ':' + salt)",
  "policyStrata": [],
  "errorStrata": [],
  "saltCommitment": null,
  "saltCommitmentRecordedAt": null,
  "saltRevealed": null,
  "bundleCount": null,
  "claimCount": null,
  "findingCount": null,
  "negativeClaimCount": null,
  "campaignCount": null,
  "split": null,
  "pins": [],
  "pinsHash": null,
  "codeHash": null,
  "lockfileHash": null,
  "environment": null,
  "files": [],
  "payloadHash": null,
  "attestation": {
    "author": "R",
    "reviewer": null,
    "testOutcomeViewedBeforeFreeze": null,
    "stageLabelsFromFrozenDefinition": null,
    "timestamp": null,
    "signature": null
  }
}
```

Mọi trường `null`/`[]` ở trên là **chưa có**, không phải "mặc định hợp lệ". Verifier phải từ chối manifest có `null` ở `freezeId`, `createdAt`, `definitionsHash`, `saltCommitment`, `payloadHash`.

---

## 8. Trình tự freeze khi V4 mở

1. Chốt `definitionsHash` từ `DEC-V3-002` (JCS) + rule/profile version.
2. Sinh salt 32 byte; ghi `SHA-256(salt)` + timestamp + người ghi vào DEC freeze-salt **trước** khi gán split.
3. Gán split theo `clusterId` = cell trong từng policy stratum; ghi imbalance.
4. Audit: 0 cell trùng hai bên; 0 claim/evidence cùng cell khác split; 0 nhãn lấy từ `cycle_life`.
5. Build manifest: hash toàn bộ input/labels/meta, code/lockfile/environment, từng pin + closure, `definitionsHash`, `payloadHash`.
6. Chạy verifier: kiểm schema + conditional + split cộng đúng + `testOutcomeViewedBeforeFreeze=false`.
7. Attestation (tách payload) + giao test labels cho custodian.
8. Reveal salt; người ngoài kiểm commitment.
9. Chỉ sau bước 8 mới chạy outcome.

---

## 9. Leakage audit v3 (bổ sung cho v2 §6.3)

- **Cell overlap:** tập `cellId` dev ∩ test = ∅; nếu khác rỗng → freeze fail.
- **Record overlap:** cùng `sourceRecordId` (campaign + cell) không được ở hai split, kể cả khác bundle.
- **Cycle-level leakage:** không có chu kỳ nào của một cell xuất hiện ở split còn lại; mọi near-duplicate theo `(cellId, cycle)` bị cấm.
- **Label leakage:** `labels/` và `meta.json` không nằm trong `input/`; test bundle không được tham chiếu trong dev rationale.
- **Stage leakage:** không nhãn stage nào được tính từ `cycle_life`, charge time, policy label hay outcome; audit bằng cách tính lại từ `cells_summary` đã hash.
- **Protocol leakage:** policy label có thể dùng để chia stratum và báo cáo, nhưng nếu dùng làm feature/model input phải khai báo trước freeze + ablation; không được để policy "dự báo" stage rồi gọi là stage model.
- **Signature:** exact `(subjectId, quantityKind, value, unit, contextId)`; normalized sau quy đổi; near-duplicate theo cell + normalized signature. Không dùng fuzzy threshold chưa định nghĩa.

---

## 10. Stop rules liên quan freeze v3

- Không có campaign 2 → V4 chỉ là case study 1 campaign; **không** gọi benchmark, không freeze target.
- Nếu không nguồn nào có RPT → theo D3-7, claim cần RPT trả `insufficient_evidence`; owner phải quyết bằng DEC trước khi freeze, không được nới ngầm.
- Không có verifier tương thích → không freeze, không chạy test.
- Không có custodian → self-attestation, ghi rõ không tamper-evident; không gọi freeze là độc lập.
- Có cell trùng hai split → freeze fail; không sửa salt để "chữa".
- Test/label đổi sau freeze → freeze mới + deviation log; không "vá" tại chỗ.

---

## 11. Liên kết

- `v3/decisions/DEC-V3-002-definitions-freeze.md` — định nghĩa đã freeze.
- `v3/data/register_v3.csv` — nguồn, hash, licence, trạng thái.
- `v3/decisions/RISK_REGISTER_V3.md` — RK-V3-02/03/04/08 là các risk protocol này phải chặn.
- `v2/protocol/benchmark_protocol_v2.md` §6, §8 — cơ chế gốc được kế thừa.
- `plan/v3/01_WBS.md` V4.4 — nơi freeze thật sẽ được thực thi.
