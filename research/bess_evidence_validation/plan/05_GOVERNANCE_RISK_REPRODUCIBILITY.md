# 05 — Governance, rủi ro và tái lập v1.0

**Trạng thái:** Chốt sau 4 review  
**Mục đích:** quản trị nhánh MVP 6 rule/8 bundle/20 finding, bảo đảm tái lập và không overclaim.

---

## 1. Nguyên tắc

1. Mỗi artefact có nguồn/version.
2. Thay đổi có ngày/người/lý do.
3. Không sửa sau freeze nếu không có change request.
4. Không trộn planned/implemented/evaluated.
5. Không dùng số chưa kiểm.
6. Không giấu kết quả âm.
7. Không credential/restricted data trong gói.
8. Không gọi labels là oracle độc lập nếu single-rater.

---

## 2. Version/lưu trữ

| Đối tượng | Version |
|---|---|
| Plan | `v1.0` |
| Profile | `bev-1.0.0` |
| Rule | `R04@1.0.0` |
| Bundle | `B-001@1` |
| Labels | `labels-2026-12-01` |
| Run | `run-YYYYMMDD-HHMM` |
| Package | `BEV-BESS-2026-12-31` |

### 2.1. Git

Repo hiện không phải Git. Reviewer khuyến nghị local Git.

- **Đề xuất** `git init` trong nhánh nếu người dùng đồng ý; không remote, không restricted data.
- Chưa tự khởi tạo.
- Nếu không Git: `MANIFEST.sha256`, `CHANGELOG.md`, snapshot G0/G3/G4/G6/G7.
- `.gitignore`: `.venv*`, `__pycache__`, `*.pdf` restricted, API key, output tạm.

### 2.2. Freeze

- Test/labels: 01/12.
- Code: 08/12.
- Report: 23/12.
- Final: 31/12.

---

## 3. Dữ liệu/licence

| Nguồn | Dùng | Licence | Chia sẻ |
|---|---|---|---|
| BYD HVS 5.1 | facts | public access, no open licence | locator/hash, không PDF |
| Pylontech US5000 | facts candidate | không rõ | facts, verify datasheet gốc |
| Oxford V1 | data | ODbL 1.0 + DbCL 1.0 | attribution; derivative ODbL |
| de la Vega 2025 | data | CC BY 4.0 dataset; article CC BY-NC-ND | dataset excerpt/hash; không hình |
| BTO | ontology | CC BY 4.0 | attribution |
| BDO/BattINFO | ontology | CC BY 4.0/Apache 2.0 | attribution/NOTICE |
| QUDT | ontology | CC BY 4.0; UCUM | attribution |
| CIRPASS-2 | shapes | Apache 2.0 | NOTICE; draft |
| Lecu 2026 | external | CC BY 4.0; code license verify | chỉ nếu license cho phép |

- `LICENSES.md` per-file.
- Không trộn CC BY với Oxford-derived nếu không tương thích; tách bundle/labels.
- Không nhúng 253,8 MB Oxford/1,3 GB de la Vega.
- Không dùng hình article de la Vega.
- Nếu không rõ licence, chỉ locator/hash/facts.

---

## 4. Risk register

| ID | Rủi ro | L | I | Giảm thiểu |
|---|---|---|---|---|
| R1 | Trùng Lecu/CIRPASS | Cao | Cao | Resource positioning; external check; no first |
| R2 | Claim bundle ≠ dossier | Cao | Cao | Đổi tên; source-locator audit; không claim ingestion |
| R3 | 128h vẫn tight | Cao | Cao | MVP 6/8/20; target optional; D1 |
| R4 | de la Vega không dùng được | Cao | Cao | G1 quyết định; 6 bundle synthetic-only; hạ claim R06 |
| R5 | Ontology decorative | Cao | Cao | RDF-authored bundle; round-trip; mapping precision |
| R6 | Labels circular/COI | Cao | Cao | Blind input; 100% real review; raw agreement; disclose |
| R7 | Synthetic quá nhiều | Cao | Trung bình | ≥4 real/reconstructed; ≤50%; báo riêng |
| R8 | External check fail | Trung bình | Trung bình | Ghi lý do; không claim external validity |
| R9 | Licence mixed | Trung bình | Cao | `LICENSES.md`; tách Oxford; locator-only |
| R10 | Python/SciPy fail | Trung bình | Cao | Python 3.12; NumPy<2.3; clean replay W2 |
| R11 | AI hallucination | Trung bình | Cao | R review 100%; test; no AI labels |
| R12 | Reviewer unavailable | Trung bình | Trung bình | Single-rater; no reliability claim |
| R13 | Timeline slip | Cao | Cao | D1; freeze 01/12; report 23/12 |
| R14 | Leakage | Thấp | Cao | Family split; near-duplicate; hold-out |
| R15 | Storage loss | Trung bình | Trung bình | Local Git/snapshot/manifest |
| R16 | Overclaim BESS | Cao | Cao | Structured claim bundle; limitations |

### 4.1. R1 — Lecu

Lecu 2026 đã làm provenance-aware claim reconciliation cho cell. Đề tài chỉ đứng nếu:

- profile nhiều cấp + rule-level assessment;
- evaluation suite có negative/insufficient/non-comparable;
- external check nếu làm được;
- không claim “first”.

### 4.2. R2 — Annotation

Đề tài validate bundle có cấu trúc, không validate PDF. Nếu báo cáo nói “dossier validation” mà không có ingestion study, đó là overclaim.

---

## 5. Quality gates

### G0 — Plan (31/10)

- 4 review/response.
- Plan v1.0.
- Advisor checkpoint.
- Licence draft.

### G1 — Protocol (07/11)

- 6 CQ, 6 MVP rule.
- Source–claim–rule matrix.
- B0′ 6 checks.
- External feasibility decision.

### G2 — Profile/engine (21/11)

- Schema/profile parse.
- RDF-authored bundle round-trip.
- 6 rule chạy 3 bundle.
- Assessment schema.

### G3a — Pilot (24/11)

- 4 dev bundle.
- Labels review.
- Error analysis.
- Rule freeze.

### G3 — Test freeze (01/12)

- 4 test bundle/20 finding.
- Labels review.
- Leakage audit.
- Hash.

### G4 — Code freeze (08/12)

- E1/E2.
- External feasibility.
- Metrics.
- Hash.

### G5 — Analysis (15/12)

- Tables/CI/error.
- Limitations.
- Review.

### G6 — Report/package (23/12)

- Report.
- Clean replay.
- Licence.
- Advisor review.

### G7 — Final (31/12)

- Final replay.
- Checklist/hash.
- Backlog.

---

## 6. Change control

Mỗi thay đổi sau G1:

```yaml
changeId: CR-001
date: ...
description: ...
reason: ...
affected: [rule, labels, report]
impact: ...
decision: accepted|rejected|deferred
approvedBy: A
```

Loại:
- editorial → changelog;
- implementation → test lại;
- semantic → version mới, chạy lại;
- label/test → freeze mới;
- scope → A duyệt.

Không:
- sửa labels khớp output;
- xóa bundle khó;
- đổi metric sau test;
- đổi tolerance tăng F1;
- gộp assessment che false positive;
- gọi single-rater là inter-rater.

---

## 7. Tái lập

### 7.1. Dependency

- Python 3.12.
- `rdflib==7.6.0`, `pyshacl==0.40.1` optional.
- `pyyaml`, `jsonschema`, `pytest`.
- Nếu đọc MAT: SciPy compatible + NumPy<2.3.
- `requirements.lock.txt`.
- Không mạng sau cài.
- Không API key/GPU.

### 7.2. Clean replay

- W2: cài lock, chạy 3 bundle.
- W8: full benchmark.
- Venv mới.
- So hash.
- Ghi Python/OS/dependency.

### 7.3. Determinism

- Sort theo bundle/claim/rule.
- Canonical JSON.
- Không timestamp trong hash.
- Seed cố định.
- Không phụ thuộc thứ tự file.

### 7.4. Manifest

```text
MANIFEST.sha256
├── profile/
├── schema/
├── rules/
├── cases/test/
├── labels/test/
├── results/E1/
└── package/
```

---

## 8. Review protocol

### Vòng 1

Critic A/B đã chạy; lưu `reviews/round1/`.

### Vòng 2

Q1 reviewer 1/2 đã chạy; lưu `reviews/round2/`.

### Vòng 3

Plan v1.0 final; không cần review mới trừ khi advisor yêu cầu.

Mọi comment có:
- accepted;
- partially accepted;
- rejected with reason;
- deferred with condition.

---

## 9. Đạo đức/công bố

- Không “first”.
- Không synthetic → real.
- Không datasheet → measured.
- Không validator → chứng nhận.
- Không giấu kết quả âm.
- Không LLM làm labels.
- AI disclosure.
- Authorship/CRediT với advisor.
- Resource/applied paper trước method paper.
- Không salami slicing.
- Pre-registration nội bộ nếu advisor đồng ý.

---

## 10. Bảo mật

- Không đọc `opencode-zen-api-key.txt`.
- Không credential trong log/package.
- Không upload restricted PDF/data.
- API LLM (nếu có) dùng env var/cap.
- Không mạng trong test core.

---

## 11. Fallback

| Tình huống | Hành động |
|---|---|
| de la Vega fail | 6 bundle; R05/R06 synthetic; hạ claim |
| Pylontech fail | Bỏ module; dùng BYD/Oxford |
| <8 bundle | Case study 6 bundle/16 finding |
| B3 ≤ B0′ | Báo cáo; không tăng test |
| No second reviewer | Single-rater; no reliability |
| External fail | Ghi lý do |
| Dependency fail | Pin/vendor; clean replay sớm |
| No Git | Snapshot/manifest; local Git proposal |

---

## 12. Checklist

- [ ] 4 review + response.
- [ ] Plan v1.0.
- [ ] 6 CQ/6 rule.
- [ ] Source–claim–rule matrix.
- [ ] 8 bundle/20 finding.
- [ ] Labels review.
- [ ] Source-locator audit.
- [ ] Leakage audit.
- [ ] RDF round-trip.
- [ ] 6 rule tests.
- [ ] Clean replay W2/W8.
- [ ] External feasibility.
- [ ] Metrics/CI.
- [ ] Error analysis.
- [ ] Limitations.
- [ ] `LICENSES.md`.
- [ ] Không credential.
- [ ] Không overclaim.

---

## 13. Câu hỏi cho advisor

1. Local Git có cần?
2. 128h/6 rule/8 bundle có chấp nhận?
3. de la Vega/Pylontech có dùng?
4. Single-rater labels có chấp nhận?
5. External check có bắt buộc?
6. Resource paper trước method paper?
