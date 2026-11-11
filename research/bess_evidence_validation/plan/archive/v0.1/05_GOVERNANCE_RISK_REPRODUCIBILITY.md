# 05 — Governance, rủi ro và tái lập

**Trạng thái:** Draft v0.1  
**Mục đích:** bảo đảm nhánh nghiên cứu có thể kiểm toán, tái lập, bảo vệ trước phản biện và không overclaim.

---

## 1. Nguyên tắc quản trị

1. **Một nguồn sự thật cho mỗi artefact:** plan, protocol, rule, case, oracle, kết quả.
2. **Mọi thay đổi có dấu vết:** ngày, người, lý do, version.
3. **Không sửa sau freeze:** nếu buộc phải sửa, tạo version mới và báo cáo deviation.
4. **Không trộn kế hoạch với kết quả:** tài liệu phải ghi rõ “planned”, “implemented”, “evaluated”.
5. **Không dùng số liệu chưa kiểm:** mọi bảng kết quả phải sinh từ output có hash.
6. **Không giấu kết quả âm:** báo cáo cả trường hợp baseline tốt hơn.
7. **Không đưa bí mật vào gói:** không đọc/không trích xuất file API key hoặc credentials.

---

## 2. Quản trị phiên bản

### 2.1. Đối tượng version

| Đối tượng | Quy ước | Ví dụ |
|---|---|---|
| Plan | `vMAJOR.MINOR` | `v1.0` sau review |
| Profile | `bev-0.1.0` | breaking change tăng minor trước 1.0 |
| Rule | `R07@0.1.0` | mỗi rule có version riêng |
| Case | `C-001@1` | sửa input/oracle phải tăng |
| Oracle | `oracle-2026-12-05` | freeze hash |
| Kết quả | `run-YYYYMMDD-HHMM` | run manifest |
| Package | `BEV-BESS-2026-12-31` | hash toàn gói |

### 2.2. Vì repository không phải Git

Hiện tại `D:\Project_3` không phải Git repository. Trong phạm vi nhánh:

- Dùng `MANIFEST.sha256` cho toàn bộ artefact quan trọng.
- Lưu `CHANGELOG.md` theo ngày/version.
- Tạo snapshot ZIP ở các gate G0, G3, G4, G6, G7.
- Không tự ý khởi tạo Git hoặc đẩy dữ liệu lên remote; nếu muốn, phải có quyết định riêng.
- Không dựa vào “lịch sử file” của hệ điều hành; luôn có manifest.

### 2.3. Quy tắc sửa

- Trước freeze: sửa được, nhưng phải ghi `CHANGELOG.md`.
- Sau test freeze: chỉ sửa lỗi implementation chặn; không sửa rule/oracle/test.
- Sau code freeze: chỉ sửa blocker; mọi sửa phải có `DEC-xxx`.
- Không “dọn” output hoặc xóa case bất lợi.

---

## 3. Quản trị dữ liệu

### 3.1. Phân loại

| Loại | Ví dụ | Lưu trong gói công khai? |
|---|---|---|
| Public metadata/derived facts | Thông số datasheet, hash, locator | Có, kèm attribution |
| Public raw data có licence | Oxford MAT mẫu | Chỉ khi licence cho phép; giữ attribution |
| Restricted source | BYD PDF, tài liệu không rõ licence | Không tái phân phối; chỉ locator/hash |
| Synthetic | Case sinh có kiểm soát | Có, ghi synthetic |
| Internal | Ghi chú, API key, dữ liệu cá nhân | Không |

### 3.2. Quy tắc licence

- BYD: không mặc định có quyền tái phân phối PDF; chỉ dùng fact/trích dẫn ngắn và locator.
- Oxford: ODbL 1.0 / DbCL 1.0; giữ DOI và attribution.
- BTO: CC BY 4.0; giữ attribution và commit.
- CIRPASS-2/BPO/BatteryPass: kiểm licence riêng trước khi trích dẫn hoặc tái sử dụng; không đưa draft ontology vào gói nếu chưa rõ.
- Synthetic data: đề xuất CC BY 4.0 cho dữ liệu, MIT cho code; chốt với advisor trước khi công bố.
- Không dùng licence của code cho dữ liệu hoặc ngược lại.

### 3.3. Lưu trữ và backup

- Bản gốc: giữ trong thư mục hiện có, không sửa.
- Bản làm việc: `research/bess_evidence_validation/`.
- Backup: snapshot ZIP ở các gate, lưu ngoài thư mục làm việc nếu có ổ phụ.
- Không backup file API key.
- Kiểm tra hash trước khi dùng lại dữ liệu.

### 3.4. Nguồn và locator

Mỗi source phải có:

- `sourceId`;
- title/publisher;
- URL/DOI;
- ngày truy cập;
- version/revision;
- hash nếu tải được;
- cấp đối tượng;
- loại bằng chứng;
- licence/evidence;
- trường thiếu.

Không dùng “theo tài liệu” mà không có locator.

---

## 4. Risk register

| ID | Rủi ro | Likelihood | Impact | Trigger | Giảm thiểu | Owner |
|---|---|---|---|---|---|---|
| R1 | Trùng ý tưởng evidence-carrying validation | Cao | Cao | Reviewer nêu Fierro 2026 | Định vị ở domain semantics/comparability/benchmark; so sánh trực tiếp | R + Q |
| R2 | Không có dữ liệu pack/BESS đo thật | Cao | Cao | Chỉ có datasheet + cell | Giữ claim dossier-level; ghi rõ; không suy diễn | R |
| R3 | Ontology version drift | Cao | Cao | Import/namespace khác | Pin commit; manifest; compatibility test | R |
| R4 | Rule tùy tiện, không có căn cứ | Trung bình | Cao | Reviewer hỏi “vì sao 2 °C?” | Source/expert decision; policy registry; boundary test | R + A |
| R5 | Oracle bị circular | Trung bình | Cao | Expected sinh từ validator | Oracle viết tay; reviewer 30%; leakage audit | R + IR |
| R6 | Benchmark synthetic quá nhiều | Cao | Trung bình | > 65% synthetic | Ít nhất 8 case real; báo cáo riêng; thêm nguồn thứ hai | R |
| R7 | Scope creep sang BESS/EMS/passport | Cao | Cao | Task mới ngoài CQ | Gate freeze; backlog; chỉ một nhánh mở rộng | R |
| R8 | Trễ deadline | Trung bình | Cao | Gate trễ > 5 ngày | Descope D1/D2; cắt optional | R |
| R9 | Licence không cho tái phân phối | Trung bình | Cao | PDF không open | Chỉ locator/hash; package exclude | R |
| R10 | Dependency hỏng/không cài lại được | Trung bình | Cao | Clean run fail | Lockfile; vendor wheel nếu cần; test sớm | R |
| R11 | AI hỗ trợ tạo lỗi/ảo giác | Trung bình | Cao | Code/doc không kiểm | R review 100%; test; không dùng AI làm oracle | R |
| R12 | Reviewer/advisor không có thời gian | Trung bình | Trung bình | Không phản hồi | Lịch sớm; review async; ghi single-rater | R |
| R13 | Kết quả không cải thiện | Trung bình | Trung bình | B3 ≤ B0 | Báo cáo trung thực; phân tích; không tune test | R |
| R14 | Leakage dev/test | Thấp | Cao | Near-duplicate | Hash/family split; audit | R |
| R15 | Không có Git history | Cao | Trung bình | Mất file/khó diff | Manifest, snapshot, changelog | R |
| R16 | Bị yêu cầu chứng nhận an toàn | Trung bình | Cao | Stakeholder hiểu nhầm | Disclaimer; scope statement; review | R + A |

### 4.1. Rủi ro cao nhất

**R1 — novelty.** Nếu reviewer cho rằng evidence-carrying validation đã giải quyết bài toán, đề tài vẫn có thể đứng ở:

- domain-specific evidence adequacy;
- comparability policy;
- bốn trạng thái;
- benchmark BESS;
- empirical evaluation.

Không được trả lời bằng cách tuyên bố “chưa ai làm” khi chưa có systematic search.

**R2 — dữ liệu.** Nếu chỉ có cell + datasheet, kết luận tối đa là:

> “Validator kiểm tra tính nhất quán của hồ sơ công bố và metadata thử cell; không xác thực hiệu năng pack/BESS.”

---

## 5. Quality gates

### G0 — Plan

- 2 critic + 2 Q1 review xong.
- Mọi comment có response.
- Plan v1.0 không còn mâu thuẫn scope.
- Advisor xác nhận hoặc ghi điều kiện.

### G1 — Protocol

- 6 CQ, 8 rule lõi, evidence matrix.
- Case protocol/split.
- Metric/analysis plan.
- Source/licence checklist.

### G2 — Model/validator alpha

- Profile parse.
- 8 rule chạy.
- 3 bundle demo.
- Không lỗi chặn.
- Trace đầy đủ trường tối thiểu.

### G3 — Benchmark freeze

- 48–60 case (tối thiểu 40).
- Oracle tách, review.
- Không leakage.
- Hash/freeze.
- Baseline chạy.

### G4 — Experiment freeze

- E1/E2 chạy.
- Run manifest.
- Code freeze.
- Không sửa test.

### G5 — Analysis

- Bảng chính/by-stratum.
- CI/effect size.
- Error analysis.
- Limitations.

### G6 — Report/package

- Báo cáo khớp số.
- Clean replay.
- Licence/manifest.
- Advisor review.

### G7 — Final

- Clean run lần cuối.
- Checklist nộp.
- Hash gói.
- Backlog sau 31/12.

---

## 6. Kiểm soát thay đổi

### 6.1. Change request

Mỗi thay đổi sau G1 phải có:

```yaml
changeId: CR-001
date: 2026-11-...
requestedBy: R
description: "..."
reason: "..."
affected: [rule, case, oracle, report]
impact: "..."
decision: accepted | rejected | deferred
approvedBy: A
```

### 6.2. Loại thay đổi

- **Editorial:** không ảnh hưởng kết quả; ghi changelog.
- **Implementation:** sửa bug, không đổi semantics; test lại.
- **Semantic:** đổi rule/status/policy; phải version mới và chạy lại.
- **Benchmark:** đổi case/oracle; phải freeze mới và báo cáo.
- **Scope:** thêm/bớt CQ/rule; cần A duyệt.

### 6.3. Không được làm

- Sửa oracle để khớp output.
- Xóa case khó.
- Đổi metric sau khi xem kết quả.
- Đổi tolerance để tăng F1.
- Gộp finding để che false positive.
- Gọi single-rater là inter-rater.

---

## 7. Tái lập

### 7.1. Yêu cầu tối thiểu

- `requirements.lock.txt` có version chính xác.
- Python version ghi trong README.
- Không cần mạng sau cài dependency.
- Không cần API key/GPU cho core.
- Tất cả case input/oracle có hash.
- Có script `run_all` và `verify_hashes`.
- Có expected summary.
- Có hướng dẫn troubleshooting.

### 7.2. Clean-run protocol

1. Tạo VM/venv mới.
2. Cài từ lock.
3. Chạy `pytest`.
4. Chạy `bev validate` trên 3 bundle mẫu.
5. Chạy benchmark test.
6. So hash output với expected.
7. Lưu log, không sửa output.
8. Nếu fail, ghi lỗi và môi trường; không “chạy lại đến khi pass”.

### 7.3. Determinism

- Sắp xếp finding theo `caseId`, `claimId`, `ruleId`.
- Không dùng timestamp trong hash.
- Random seed cố định cho generator.
- Không phụ thuộc thứ tự file hệ điều hành.
- Canonical JSON (sort keys, UTF-8).

### 7.4. Artefact hash

```text
MANIFEST.sha256
├── profile/bev.ttl
├── shapes/structural.ttl
├── schema/bundle.schema.json
├── rules/*.py
├── cases/test/**
├── oracle/test/**
├── results/E1/**
└── package/**
```

---

## 8. Review protocol

### 8.1. Vòng 1 — Critic

Hai critic độc lập:

- **Critic A — methodology/novelty:** RQ, construct, gap, novelty, validity.
- **Critic B — feasibility/engineering/data:** scope, data, benchmark, reproducibility, timeline.

Mỗi critic:

- đọc toàn bộ plan;
- tìm nguồn độc lập;
- ghi vấn đề theo severity;
- đề xuất sửa cụ thể;
- không sửa plan.

### 8.2. Vòng 2 — Q1-style reviewer

Hai reviewer:

- **Reviewer 1 — lý thuyết/phương pháp:** novelty, formal model, evaluation, claims.
- **Reviewer 2 — hệ thống/dữ liệu/tái lập:** architecture, benchmark, data validity, reproducibility, ethics.

Mỗi review phải có:

- summary;
- major comments;
- minor comments;
- novelty assessment;
- reproducibility assessment;
- recommendation (accept/minor/major/reject) mang tính mô phỏng, không phải quyết định thật.

### 8.3. Response matrix

Mỗi comment có ID, severity, quyết định:

- accepted;
- partially accepted;
- rejected with reason;
- deferred with condition.

Không xóa comment. Không trả lời chung chung.

---

## 9. Đạo đức nghiên cứu và công bố

### 9.1. Tính trung thực

- Không tuyên bố “first” nếu chưa systematic search.
- Không gọi synthetic là real.
- Không gọi datasheet là measured.
- Không gọi validator là chứng nhận.
- Không giấu kết quả âm.
- Không dùng LLM làm oracle.

### 9.2. AI disclosure

Nếu dùng AI hỗ trợ:

- ghi rõ công cụ trong acknowledgements/methods;
- không dùng để tạo nhãn oracle;
- R kiểm tra toàn bộ code/nội dung;
- không đưa dữ liệu restricted vào prompt.

### 9.3. Authorship

- Chốt authorship và CRediT với advisor trước khi viết bản thảo.
- Không tự thêm/xóa tác giả.
- Ghi đóng góp: conceptualization, methodology, software, validation, data curation, writing, supervision.

### 9.4. Công bố

Hướng công bố sau 31/12/2026 (không bắt buộc trong kỳ):

1. **Resource/benchmark paper:** application profile + benchmark + reproducibility package.
2. **Method paper:** comparability-aware evidence validation + evaluation.
3. **Applied paper:** case study hồ sơ BESS/battery passport.

Không salami slicing. Nếu dùng cùng dữ liệu, phải nêu rõ quan hệ giữa các bản thảo.

### 9.5. Pre-registration

Có thể đăng ký protocol nội bộ hoặc OSF nếu advisor đồng ý. Không upload dữ liệu restricted. Nếu không đăng ký, vẫn phải đóng băng protocol/test trong repo.

---

## 10. Bảo mật

- Không đọc hoặc trích xuất `opencode-zen-api-key.txt`.
- Không đưa file credential vào package.
- Không ghi API key vào log.
- Không gọi mạng trong test core.
- Nếu dùng API LLM sau này: dùng biến môi trường, không hard-code, có budget cap.
- Không upload PDF/dữ liệu restricted lên dịch vụ ngoài khi chưa được phép.

---

## 11. Kế hoạch dự phòng

| Tình huống | Hành động |
|---|---|
| Không có nguồn pack thứ hai | Giữ BYD; giảm external validity; báo cáo |
| Không có 48 case | Dùng 40; gọi exploratory benchmark |
| Oracle bất đồng cao | Sửa rubric; pilot lại; không mở test |
| B3 không hơn B0 | Báo cáo; phân tích; không đổi test |
| Không có reviewer thứ hai | Single-rater; ghi rõ |
| Không kịp báo cáo | Ưu tiên D1–D5 + P8; bỏ optional |
| Dependency hỏng | Pin version; vendor wheel; ghi môi trường |
| File bị mất | Khôi phục snapshot; kiểm hash; ghi incident |

---

## 12. Checklist trước khi gọi “hoàn thành”

- [ ] 4 review đã lưu, có response.
- [ ] Plan v1.0 không mâu thuẫn.
- [ ] CQ/rule/evidence matrix có version.
- [ ] Test freeze có hash/ngày.
- [ ] Oracle không nằm trong input.
- [ ] Không leakage.
- [ ] 8 rule có test.
- [ ] Full validator chạy offline.
- [ ] Metrics có CI.
- [ ] Error analysis có ví dụ.
- [ ] Limitations nêu rõ cấp dữ liệu.
- [ ] Clean replay pass.
- [ ] Licence/attribution đầy đủ.
- [ ] Không có API key/credentials trong gói.
- [ ] Báo cáo không overclaim.

---

## 13. Câu hỏi cho reviewer

1. Risk register đã bao phủ rủi ro novelty và dữ liệu chưa?
2. Quality gate có thực sự chặn scope creep không?
3. Clean-run protocol có đủ để tái lập không?
4. Có nên bắt buộc pre-registration nội bộ trước G3?
5. Cách xử lý AI disclosure đã phù hợp chưa?
6. Có nên công bố benchmark trước bài method để tránh overlap?
7. Nếu không có Git, manifest/snapshot có đủ không?
