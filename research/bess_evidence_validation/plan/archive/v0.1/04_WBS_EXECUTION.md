# 04 — WBS thực thi chi tiết

**Trạng thái:** Draft v0.1  
**Mốc cuối:** 31/12/2026  
**Ngân sách lõi:** khoảng 123 giờ  
**Ngân sách mở rộng:** khoảng 22 giờ  
**Tổng nếu làm đầy đủ:** khoảng 145 giờ  
**Nhịp thực tế:** trung bình 14–16 giờ/tuần trong 9 tuần

> Nếu chỉ có 10–12 giờ/tuần, phải áp dụng descope ở mục 12. Kế hoạch 123 giờ lõi không thể hoàn thành với 10 giờ/tuần nếu vẫn giữ 48–60 case và báo cáo đầy đủ.

---

## 1. Vai trò

| Mã | Vai trò | Trách nhiệm |
|---|---|---|
| **R** | Researcher / người thực hiện chính | Viết protocol, code, case, phân tích, báo cáo |
| **A** | Advisor / domain reviewer | Duyệt CQ, rule, dữ liệu, kết quả; adjudication |
| **IR** | Independent reviewer | Kiểm oracle/rule/benchmark; không viết code chính |
| **AR** | AI research assistant (hỗ trợ) | Draft, kiểm lỗi, tìm tài liệu, tạo test; R chịu trách nhiệm cuối |
| **Q** | Q1-style reviewer | Phản biện novelty/validity/reproducibility ở vòng 2 |

Mọi task có owner **R**, trừ khi ghi rõ. A/IR chỉ duyệt, không được tính là người thực hiện chính.

---

## 2. Definition of Done chung

Một task chỉ được đánh dấu hoàn thành khi:

1. Có artefact thực trong đúng thư mục.
2. Artefact có version/ngày.
3. Có cách kiểm tra (test, script, checklist hoặc review note).
4. Không có placeholder chưa ghi rõ `TBD`.
5. Không sửa baseline BTO hoặc dữ liệu gốc.
6. Có hash/manifest nếu là file dữ liệu hoặc output.
7. Được R tự kiểm và A/IR duyệt nếu task là gate.

---

## 3. Phase 0 — Khóa nhánh và quản trị (4h)

**Thời gian:** 28–31/10/2026  
**Mục tiêu:** biến thư mục nghiên cứu thành một nhánh có ranh giới, vai trò và bằng chứng thay đổi.

| ID | Task | Owner | h | Dependency | Output | Acceptance |
|---|---|---|---:|---|---|---|
| P0.1 | Tạo branch manifest và baseline diff | R | 1 | — | `branch_manifest.yaml` | Liệt kê file/thư mục thuộc nhánh; xác nhận không sửa baseline |
| P0.2 | Lập RACI, cadence tuần, risk log | R | 1 | P0.1 | `governance/raci.md`, `risk_log.md` | Có owner cho mọi work package; có lịch review |
| P0.3 | Chốt plan v1.0 sau review | R + AR | 1 | Review vòng 2 | `plan/00..05` v1.0 | Mọi review comment có response hoặc lý do bác bỏ |
| P0.4 | Advisor scope checkpoint | A | 1 | P0.3 | `decisions/DEC-001-scope.md` | A xác nhận phạm vi hoặc ghi điều kiện |

**Gate G0:** plan v1.0, scope checkpoint, risk log tồn tại.

---

## 4. Phase 1 — Protocol, CQ và rule register (12h)

**Thời gian:** 01–07/11/2026  
**Mục tiêu:** khóa câu hỏi, rule, evidence policy và kế hoạch đo trước khi code.

| ID | Task | Owner | h | Dependency | Output | Acceptance |
|---|---|---|---:|---|---|---|
| P1.1 | Chốt 6 CQ và output schema | R | 2 | G0 | `protocol/cq_register.csv` | Mỗi CQ có output, rule, case, test; ECQ1–ECQ5 là lõi |
| P1.2 | Chốt rule register 8 lõi + 2 mở rộng | R + A | 2 | P1.1 | `protocol/rule_register.csv` | Mỗi rule có type, severity, source, status, positive/negative test |
| P1.3 | Chốt evidence adequacy matrix | R | 2 | P1.2 | `protocol/evidence_matrix.md` | Phân biệt published/measured/derived; không có confidence tùy ý |
| P1.4 | Chốt context signature và policy khung | R | 2 | P1.2 | `protocol/comparability_policy.md` | Không có default tolerance vô căn cứ; unknown xử lý rõ |
| P1.5 | Chốt case protocol, phân tầng, split | R | 2 | P1.1 | `protocol/case_protocol.md` | Có 40/48/60; family split; freeze 05/12 |
| P1.6 | Chốt metric, baseline, analysis plan | R | 2 | P1.3–P1.5 | `protocol/analysis_plan.md` | Primary/secondary rõ; có CI; không đổi sau test |
| P1.7 | Cập nhật source manifest, sàng nguồn pack thứ hai | R | 2 | P1.4 | `protocol/sources_v2.csv` | Có licence, hash, cấp đối tượng; nguồn thứ hai quyết định go/no-go |
| P1.8 | Checklist licence/đạo đức | R | 1 | P1.7 | `protocol/data_ethics.md` | Không tái phân phối restricted; consent nếu có reviewer |

**Gate G1:** A duyệt CQ, rule, evidence matrix và case protocol trước khi viết code.

---

## 5. Phase 2 — Application profile và model (18h)

**Thời gian:** 08–21/11/2026  
**Mục tiêu:** có profile chạy được, mapping có nguồn, shape structural và fixture âm.

| ID | Task | Owner | h | Dependency | Output | Acceptance |
|---|---|---|---:|---|---|---|
| P2.1 | Chốt namespace/version lock | R | 1 | G1 | `profile/manifest.yaml` | Pin BTO/BattINFO/EMMO/QUDT; draft IRI ghi rõ |
| P2.2 | Viết profile TTL v0.1 | R | 4 | P2.1 | `profile/bev.ttl` | Parse được; class/property tối thiểu; không equivalentClass tùy tiện |
| P2.3 | Mapping BTO/BattINFO/QUDT | R | 3 | P2.2 | `profile/mapping.csv` | Mỗi mapping có source, target, version, test |
| P2.4 | Đặc tả bundle YAML + JSON schema | R | 3 | P2.2 | `schema/bundle.schema.json` | Validate được claim/evidence/context; lỗi có đường dẫn |
| P2.5 | Viết SHACL R01/R04 | R | 3 | P2.2, P2.4 | `shapes/structural.ttl` | Target đúng; có test pass/fail |
| P2.6 | Tạo ví dụ BYD/Oxford + fixture âm | R | 3 | P2.4 | `examples/`, `fixtures/negative/` | Có ít nhất 3 lỗi structural/provenance bị bắt |
| P2.7 | Model review và adjudication | A + IR | 1 | P2.2–P2.6 | `reviews/model_review.md` | Bất đồng mapping/policy được ghi và quyết định |

**Gate G2a:** profile parse, bundle schema pass, SHACL bắt đúng fixture âm.

---

## 6. Phase 3 — Validator alpha (26h)

**Thời gian:** 15/11–05/12/2026, chồng lấn với Phase 2  
**Mục tiêu:** chạy end-to-end trên bundle, sinh finding có trace cho 8 rule lõi.

| ID | Task | Owner | h | Dependency | Output | Acceptance |
|---|---|---|---:|---|---|---|
| P3.1 | Ingest bundle + RDF builder | R | 4 | G2a | `src/bev/ingest`, `model/builder.py` | Input immutable; deterministic RDF; không mạng |
| P3.2 | Finding schema và report renderer | R | 2 | P3.1 | `report/finding.py`, `render.py` | JSON schema; Markdown report; traceHash |
| P3.3 | Implement R02 + R03 | R | 4 | P3.1 | `rules/r02_units.py`, `r03_entity.py` | Unit dimension và entity level có test |
| P3.4 | Implement R05 + R06 | R | 4 | P3.1 | `rules/r05_evidence.py`, `r06_context.py` | Evidence adequacy/context missing trả đúng status |
| P3.5 | Implement R07 + R08 | R | 5 | P3.4 | `rules/r07_comparability.py`, `r08_conflict.py` | not_comparable ≠ inconsistent; tolerance policy |
| P3.6 | CLI `validate` và `benchmark` | R | 2 | P3.2–P3.5 | `src/bev/cli.py` | Exit code đúng; output thư mục; không sửa input |
| P3.7 | Unit + integration tests | R | 4 | P3.3–P3.6 | `tests/` | Mỗi rule có positive/negative/boundary; golden hash |
| P3.8 | Alpha demo trên 3 bundle | R | 1 | P3.7 | `demo/alpha.md` | BYD, Oxford, negative fixture chạy được |

**Gate G2:** validator alpha chạy 3 bundle; không có lỗi chặn; output có đủ 8 rule.

---

## 7. Phase 4 — Pilot 20 case và khóa rule (14h)

**Thời gian:** 22/11–07/12/2026  
**Mục tiêu:** tìm lỗi rule/oracle trên dev set trước khi mở test.

| ID | Task | Owner | h | Dependency | Output | Acceptance |
|---|---|---|---:|---|---|---|
| P4.1 | Viết generator/mutation template độc lập | R | 3 | G2 | `bench/generator/` | Không import validator; mutation có seed/ID |
| P4.2 | Tạo 20 dev case | R | 3 | P4.1 | `cases/dev/` | Đủ 5 nhóm; input/oracle tách |
| P4.3 | Viết oracle + review 30% | R + IR | 3 | P4.2 | `oracle/dev`, `reviews/oracle_pilot.md` | 100% rule được kiểm; bất đồng ghi lại |
| P4.4 | Chạy B0–B3 trên pilot | R | 2 | P4.3 | `results/pilot/` | Cùng input; run manifest; output thô |
| P4.5 | Phân tích lỗi, sửa implementation, khóa profile/rule | R | 3 | P4.4 | `results/pilot/error_analysis.md`, `profile/v1.0` | Không sửa test; mọi sửa rule có version |

**Gate G3a:** pilot hoàn thành; nếu oracle disagreement > 20% thì chưa được mở test.

---

## 8. Phase 5 — Benchmark và đóng băng test (12h)

**Thời gian:** 29/11–07/12/2026  
**Mục tiêu:** có test set 48–60 case, oracle khóa, split không leakage.

| ID | Task | Owner | h | Dependency | Output | Acceptance |
|---|---|---|---:|---|---|---|
| P5.1 | Mở rộng lên 48–60 case | R | 4 | G3a | `cases/test/` | Đủ phân tầng; ít nhất 40 case nếu descope |
| P5.2 | Audit phân tầng và leakage | R | 2 | P5.1 | `bench/audit.json` | Không trùng hash/near-duplicate giữa dev/test |
| P5.3 | Review oracle test + licence/source | IR + R | 2 | P5.1 | `reviews/oracle_test.md` | 100% real/reconstructed được kiểm; licence note |
| P5.4 | Đóng băng test/oracle | R | 1 | P5.2–P5.3 | `bench/freeze_2026-12-05.json` | Hash, ngày, người duyệt; không sửa sau |
| P5.5 | Kiểm baseline B0–B3 conform | R | 2 | P5.4 | `results/baseline_check/` | Cùng rule, cùng split; output tái lập |
| P5.6 | Gate review benchmark | A + IR | 1 | P5.5 | `decisions/DEC-003-benchmark-freeze.md` | Chấp nhận hoặc descope rõ |

**Gate G3:** test/oracle đóng băng 05/12/2026; nếu trễ, dời tối đa 07/12 và ghi deviation.

---

## 9. Phase 6 — Thí nghiệm chính và ablation (10h)

**Thời gian:** 06–12/12/2026  
**Mục tiêu:** chạy E1/E2, lưu bằng chứng thô, khóa code.

| ID | Task | Owner | h | Dependency | Output | Acceptance |
|---|---|---|---:|---|---|---|
| P6.1 | Chạy E1 trên test set | R | 1 | G3 | `results/E1/` | B0–B3 hoàn tất; run manifest |
| P6.2 | Chạy E2 ablation | R | 2 | P6.1 | `results/E2/` | B3 bỏ comparability/evidence/trace |
| P6.3 | Chạy sensitivity tolerance | R | 1 | P6.2 | `results/E2/sensitivity.csv` | Ít nhất 3 mức; không chọn sau khi xem test |
| P6.4 | Tính metric + CI | R | 3 | P6.1–P6.3 | `results/metrics/` | Finding/status/CI; script tái chạy |
| P6.5 | Run manifest + lưu output thô | R | 2 | P6.4 | `results/manifests/` | Hash input/output; command line đầy đủ |
| P6.6 | Code freeze | R | 1 | P6.5 | `decisions/DEC-004-code-freeze.md` | Tag/version; không sửa code trừ bug chặn |

**Gate G4:** code freeze 12/12/2026; kết quả E1/E2 đủ để phân tích.

---

## 10. Phase 7 — Phân tích và kiểm chứng kết quả (10h)

**Thời gian:** 13–19/12/2026  
**Mục tiêu:** biến output thành kết luận có giới hạn, có phân tích lỗi.

| ID | Task | Owner | h | Dependency | Output | Acceptance |
|---|---|---|---:|---|---|---|
| P7.1 | Hợp nhất bảng main/by-stratum | R | 2 | G4 | `analysis/main_tables.md` | Số khớp output; có n |
| P7.2 | CI, effect size, McNemar | R | 2 | P7.1 | `analysis/statistics.md` | Báo cáo CI; không p-hacking |
| P7.3 | Phân tích lỗi 20–30 finding | R | 2 | P7.1 | `analysis/error_analysis.md` | Có taxonomy ER1–ER8; ví dụ ẩn danh |
| P7.4 | Bảng/hình kết quả | R | 2 | P7.1–P7.3 | `analysis/figures/` | Hình có n, baseline, CI |
| P7.5 | Viết validity/limitations | R | 1 | P7.2–P7.4 | `analysis/limitations.md` | Không suy rộng quá 60 case |
| P7.6 | Review kết quả với A/IR | A + IR | 1 | P7.5 | `decisions/DEC-005-results.md` | Chấp nhận số hoặc yêu cầu chạy lại |

**Gate G5:** kết quả và limitations được duyệt 19/12/2026.

---

## 11. Phase 8 — Báo cáo và gói tái lập (13h)

**Thời gian:** 20–26/12/2026  
**Mục tiêu:** bàn giao báo cáo + gói chạy lại, không chỉ slide.

| ID | Task | Owner | h | Dependency | Output | Acceptance |
|---|---|---|---:|---|---|---|
| P8.1 | Outline báo cáo + mapping RQ→bằng chứng | R | 1 | G5 | `report/outline.md` | Mỗi RQ có bảng/hình/section |
| P8.2 | Viết Methods + Results | R | 5 | P8.1 | `report/draft.md` | Số khớp artefact; có bảng chính |
| P8.3 | Viết Discussion + Limitations | R | 2 | P8.2 | `report/draft.md` | Nêu rõ không chứng nhận an toàn |
| P8.4 | Viết reproduction README/scripts | R | 2 | P8.2 | `package/README.md`, scripts | Máy sạch chạy được theo lệnh |
| P8.5 | Clean replay | R | 1 | P8.4 | `package/replay_log.txt` | Cài từ lock; chạy benchmark; hash khớp |
| P8.6 | Đóng gói + advisor review | R + A | 2 | P8.5 | `package.zip`, `decisions/DEC-006-report.md` | Có manifest; A review xong |

**Gate G6:** report candidate + package clean-run 26/12/2026.

---

## 12. Phase 9 — Final QA và bàn giao (4h)

**Thời gian:** 27–31/12/2026

| ID | Task | Owner | h | Dependency | Output | Acceptance |
|---|---|---|---:|---|---|---|
| P9.1 | Chạy lại từ đầu trên package | R | 1 | G6 | `final/replay.txt` | Không dùng cache; hash khớp |
| P9.2 | Sửa blocker cuối | R | 1 | P9.1 | `final/fixes.md` | Chỉ sửa blocker; ghi version |
| P9.3 | Checklist nộp + hash gói cuối | R | 1 | P9.2 | `final/SUBMISSION_CHECKLIST.md` | Đủ báo cáo, code, data manifest, licence |
| P9.4 | Lưu trữ + backlog sau 31/12 | R | 1 | P9.3 | `final/POST_PROJECT_BACKLOG.md` | Có hướng phát triển, không trộn scope |

**Gate G7:** gói cuối hoàn tất 31/12/2026.

---

## 13. Lịch tuần

| Tuần | Ngày | Trọng tâm | Giờ lõi | Gate |
|---|---|---:|---:|---|
| W0 | 28–31/10 | P0 khóa nhánh | 4 | G0 |
| W1 | 01–07/11 | P1 protocol/CQ/rule | 12 | G1 |
| W2 | 08–14/11 | P2 profile phần 1 | 10 | — |
| W3 | 15–21/11 | P2 phần 2 + P3 bắt đầu | 15 | G2a |
| W4 | 22–28/11 | P3 validator + P4 bắt đầu | 16 | — |
| W5 | 29/11–05/12 | P3 hoàn tất + P4/P5 | 16 | G3a/G3 |
| W6 | 06–12/12 | P6 thí nghiệm + freeze | 15 | G4 |
| W7 | 13–19/12 | P7 phân tích | 12 | G5 |
| W8 | 20–26/12 | P8 báo cáo/package | 15 | G6 |
| W9 | 27–31/12 | P9 QA/bàn giao | 5 | G7 |

Tổng lõi: 120 giờ theo lịch (làm tròn; ước lượng task 123 giờ, chênh 3 giờ nằm trong buffer).

**Buffer:** 12 giờ nằm rải giữa các tuần, không dùng để thêm scope. Nếu không dùng, có thể dành cho expert review hoặc clean replay.

---

## 14. Đường descope

### Nếu chỉ có 10–12 giờ/tuần

Chọn **một** trong hai:

**D1 — Giảm benchmark, giữ lõi method**
- 40 case thay vì 60.
- Bỏ ECQ6.
- Bỏ expert review.
- Giữ 8 rule, B0–B3, báo cáo.
- Tiết kiệm khoảng 18–22h.

**D2 — Giảm rule, giữ case**
- Giữ 40 case.
- Bỏ R09/R10.
- Giữ 6 rule lõi.
- Bỏ ablation sensitivity.
- Tiết kiệm khoảng 16h.

### Không được cắt

- oracle tách khỏi input;
- test freeze;
- clean replay;
- findings có evidence/missing;
- báo cáo giới hạn;
- không sửa baseline BTO.

### Cắt theo thứ tự ưu tiên

1. LLM demo (nếu có).
2. Expert review.
3. Nguồn pack thứ hai.
4. Số case 60 → 48 → 40.
5. Rule mở rộng R09/R10.
6. ECQ6.
7. Sensitivity analysis.

---

## 15. Công việc mở rộng có điều kiện

| ID | Task | h | Điều kiện | Output |
|---|---|---:|---|---|
| O1 | Expert review 12–15 case | 6 | Có 2 reviewer | `analysis/expert_review.md` |
| O2 | Thêm nguồn pack thứ hai | 4 | Nguồn hợp lệ, licence rõ | case real/reconstructed mới |
| O3 | R09 cross-level scaling | 3 | Có claim pack dựa cell | rule + test |
| O4 | R10 normalization trace | 3 | Có nhu cầu đổi đơn vị | rule + test |
| O5 | LLM explanation demo | 6 | Lõi xong, có budget API | demo + evaluation phụ |

Không bắt đầu O3–O5 trước G4.

---

## 16. Critical path

```text
G0 → P1.1 → P1.2 → P1.3/P1.4 → P2.2 → P2.4 → P3.1 → P3.3–P3.5
   → P4.2 → P4.3 → P4.5 → P5.1 → P5.4 → P6.1 → P6.4
   → P7.1 → P7.2 → P8.2 → P8.5 → P9.1 → G7
```

Bất kỳ trễ nào ở P1.2 (rule), P2.2 (profile) hoặc P3.5 (comparability) đều ăn trực tiếp vào test freeze. Nếu trễ:

- trễ 1–2 ngày: dùng buffer;
- trễ 3–5 ngày: giảm case 60 → 48;
- trễ > 5 ngày: áp dụng D1, bỏ expert review và ECQ6.

---

## 17. Checklist bàn giao từng phase

### Sau P1

- [ ] CQ register có 6 dòng, mỗi dòng có test.
- [ ] Rule register có 8 lõi + 2 mở rộng.
- [ ] Evidence matrix có 3 loại claim.
- [ ] Analysis plan có primary metric và CI.
- [ ] Nguồn thứ hai đã quyết định.

### Sau P2

- [ ] Profile parse.
- [ ] Bundle schema pass.
- [ ] SHACL bắt 3 lỗi structural.
- [ ] Mapping có version.
- [ ] Không dùng unit individual dùng chung.

### Sau P3

- [ ] 8 rule lõi chạy.
- [ ] not_comparable không bị đổi thành inconsistent.
- [ ] Mỗi finding có trace.
- [ ] CLI chạy offline.
- [ ] Test pass.

### Sau P5

- [ ] 48–60 case.
- [ ] Oracle tách.
- [ ] Test hash/freeze.
- [ ] Không leakage.
- [ ] Baseline chạy.

### Sau P7

- [ ] Bảng chính.
- [ ] CI.
- [ ] Error analysis.
- [ ] Limitations.
- [ ] Kết quả thô lưu.

### Sau P9

- [ ] Clean replay.
- [ ] Manifest/hash.
- [ ] Báo cáo.
- [ ] Licence.
- [ ] Backlog sau 31/12.
