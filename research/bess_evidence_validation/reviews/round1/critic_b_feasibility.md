# Review — Critic B: Feasibility, data & engineering

**Ngày:** 28/10/2026  
**Plan được review:** v0.1  
**Vai trò:** engineering/data reviewer độc lập  
**Phạm vi:** chỉ đọc và phản biện; không sửa plan.

> Review dưới đây được giữ nguyên nội dung từ subagent độc lập. Các nguồn/ước lượng cần được kiểm chứng lại ở bước hợp nhất.

## 1. Tóm tắt

Kế hoạch v0.1 là một protocol tốt, nhưng **không khả thi như đang viết**. Với 123h lõi cho 8 rule + 48–60 case + báo cáo, ước tính thực tế theo năng suất hiện tại là **150–170h** (cao hơn 25–40%). Dữ liệu BYD + Oxford chỉ đủ chạy **4/8 rule trên ca thật**; R06–R08 gần như chỉ có ca synthetic. Nguồn pack/BESS thứ hai là **bắt buộc** nếu giữ tên “BESS” và R07/R08. Kiến trúc RDF/SHACL chạy được nhưng nên lùi thành deliverable, không phải runtime. Phải giảm còn **30–36 finding**, chốt nguồn thứ hai trước G1, làm blind oracle và đưa licence/tái lập vào gate. Khuyến nghị: **major revision, go có điều kiện**. Tôi không lặp lại phê bình novelty của Critic A (Lecu 2026, CIRPASS-2); trọng tâm là khả năng thực thi.

## 2. Năm nhận xét chính

**M1 — Dữ liệu hiện có không chạy được 4/8 rule trên ca thật; nguồn thứ hai phải có nhiều điều kiện đo, không chỉ là datasheet thứ hai.**
Datasheet BYD HVS 5.1 chỉ 2 trang, khoảng 10 tham số cấp stack/pack, một footnote điều kiện duy nhất (100% DOD, 0.2C, 25 °C) [1]. Nó đủ cho R01/R02/R04/R05 và vài phép suy diễn (2×2,56 kWh = 5,12 kWh; 2×102,4 V = 204,8 V; 5,12 kWh/204,8 V ≈ 25 Ah so với 25 A), nhưng **không có cặp claim cùng subject/quantity khác điều kiện** để test R06/R07/R08, và không có claim cell để test R03. Oxford chỉ có cell, tệp mẫu `ExampleDC_C1.mat` 72.593 byte (một chu kỳ sạc/xả), tệp chính 253,8 MB chưa tải; Readme không có calibration, chemistry, vị trí cảm biến T [2]. Vì ma trận R05 yêu cầu calibration cho `measured`, nguồn measured duy nhất **tự fail R05**; mọi ca “measured hợp lệ” sẽ phải synthetic. Đây là lỗi cấu trúc dữ liệu, không phải lỗi novelty.
→ Nguồn thứ hai khả thi nhất có licence rõ: **de la Vega Hernández et al. 2025**, dataset pack cycling, DOI `10.34810/data2395`, **CC BY 4.0**, có V/I/T từng cell và điện trở pack, nhiều profile WLTP/hằng dòng [3]. Hạn chế: đây là pack kiểu EV (36 cell, 3 nhánh song song), không phải BESS tĩnh; bài Scientific Data liên quan là CC BY-NC-ND 4.0, chỉ dùng số liệu dataset, không tái dùng hình. Nếu cần cấp hệ thống, dùng **Sandia SAND2013-6903** (test report hệ Princeton Power, có measured energy/RTE; báo cáo chính phủ Mỹ) [5] hoặc một datasheet BESS hiện đại. Pylontech US5000 (module 48 V LFP, nominal 4,8 kWh/usable 4,56 kWh theo datasheet) là nguồn nhà sản xuất thứ hai tốt, nhưng **không có open licence**, chỉ được trích facts [4]. Nếu đến G1 không có nguồn thứ hai: cắt R07/R08, đổi tên thành “pack/module technical dossier”, hạ còn 24–30 finding. Giữ tên “BESS” chỉ với Sandia 2013 là overclaim.

**M2 — Khối lượng case và lịch freeze không khả thi; phải đổi đơn vị case và giảm số finding.**
P5.1 cho 48–60 case trong **4h** = 4–5 phút/case; P4.2 cho 20 case trong **3h** = 9 phút/case. Kể cả có generator, mỗi finding vẫn cần claim/evidence/context + oracle + rationale + review, thực tế **10–15 phút/finding**; 60 finding là 10–15h authoring + 4–6h review. Lịch còn mâu thuẫn: P3.5 (R07/R08) kết thúc 05/12, freeze 05/12, nhưng pilot gate G3a lại 07/12 — **zero slack**, freeze trước gate [04]. W3–W5 đã ở 15–16h/tuần; nếu chỉ có 10–12h/tuần thì không thể (chính plan thừa nhận). Cuối tháng 12 lại vướng nghỉ lễ và lịch advisor.
→ Đổi đơn vị: **12–16 bundle × 4–6 claim = 48–72 finding**; generator chỉ cho dev; oracle viết theo finding; freeze **01/12** (khớp `SCOPE_VA_PLAN`), pilot 24/11; review 100% oracle của 30–36 finding; báo cáo xong 23/12. Nếu 10–12h/tuần: 30–36 finding, bỏ expert review.

**M3 — RDF/SHACL khả thi về kỹ thuật nhưng không nên là runtime chính; JSON-first + một rule engine.**
pySHACL 0.40.1 + RDFLib 7.6.0 + Python 3.12 chạy 60 graph nhỏ trong vài giây; hiệu năng không phải vấn đề [9]. Vấn đề là **hai engine**: SHACL cho R01/R04 và Python cho R05–R08 tạo hai định dạng finding, logic trùng, status dễ lệch; SHACL không biểu đạt tự nhiên so sánh cặp/tolerance của R07/R08. BTO import closure còn thiếu `chemicalsubstance 0.4.0-beta`, 3 IRI lệch; pilot dùng vocabulary `p:` còn plan dùng `bev:` — nguy cơ mapping drift. SHACL 1.2 vẫn là Working Draft, không nên dùng feature draft [9].
→ Canonical bundle YAML/JSON; **một Python rule engine**; RDF/TTL + SHACL shapes là deliverable D2/export, không phải đường chạy benchmark; pin SHACL 1.0 + pySHACL 0.40.1; không `owl:imports` BTO, dùng term subset có hash; hợp nhất `p:`/`bev:`; chạy cùng rule trên JSON và RDF như ablation representation. Về unit: ví dụ `quantityKind: qudt:Energy` trong 03 §3.3 **sai IRI**; đúng là `quantitykind:Energy`, unit `unit:KiloW-HR` [6]. QUDT dùng chung unit IRI là an toàn; cảnh báo inverse-functional chỉ áp cho `emmo:hasMetrologicalReference`, đừng khái quát thành “không dùng chung unit individual”. Thêm `parameterDefinition` có kiểm soát (`usable_energy`, `nominal_energy`, `rated_capacity`, `measured_capacity`): Pylontech 4,8 kWh nominal vs 4,56 kWh usable là **khác định nghĩa tham số**, không phải conflict; nếu gộp thành `Energy`, R08 sẽ false positive.

**M4 — Benchmark bị leakage/confound do generator trùng rule và B3 có nhiều rule hơn B0; oracle 30% không đủ độc lập.**
12 mutation operator gần như ánh xạ 1:1 với 8 rule; `case_meta.yaml` lại chứa `primaryStratum`; generator lưu `expected status`; cùng một người viết generator, oracle và validator. Một validator chỉ cần phát hiện “field nào bị đổi” là đoán đúng rule — **construct leakage**, không phải code leakage. B3 có nhiều rule hơn B0 nên B3 > B0 gần như tautology; F1 cao trên synthetic không nói gì về semantics. Oracle 30% do advisor duyệt, trong khi advisor cũng duyệt rule — **COI**, và 15–18 case không phủ 8 rule × 6 stratum.
→ Validator chỉ đọc `input/`; `case_meta`/oracle/labels để ngoài; generator **không** lưu expected; giữ 2 operator làm hold-out; thêm natural real cases; baseline **B0′ cùng số rule nhưng chỉ kiểm tra cú pháp**; blind reviewer; split theo base bundle, audit near-duplicate; pre-register mapping trước test. Oracle: review **100%** của 30–36 finding, một reviewer độc lập, ghi raw agreement + disagreement, không gọi kappa với n=15.

**M5 — Licence, tái lập và expert review chưa khả thi như đặc tả.**
Oxford là **ODbL 1.0 + DbCL 1.0**, có share-alike cho database [2]; không thể relicense phần dữ liệu Oxford-derived thành CC BY 4.0. BYD không có open licence; không tái phân phối PDF/toàn bộ bảng, chỉ facts + locator + hash [1]. CIRPASS-2 là Apache 2.0 (code), CC BY 4.0 (documents) [7]; QUDT/BTO/domain-battery CC BY 4.0; BattINFO code Apache 2.0, ontology CC BY 4.0 [8]. Plan thiếu `LICENSES.md` theo từng file và thiếu citation Birkl thesis mà Readme Oxford yêu cầu. Tái lập: repo **không phải Git**, manifest/snapshot không thay được diff/review; `.venv-bto` không có SciPy trong khi pilot đọc MAT bằng Python 3.13 hệ thống; clean replay W8 sẽ fail nếu vẫn đọc MAT. Expert review 12–15 case × 2 condition × 5 dimension × 2 rater = **300 ratings**, 6h là không thực tế; rubric Likert dễ ceiling và “status-only” là strawman.
→ Local Git (không remote, không dữ liệu restricted) + tag gate; `LICENSES.md` per-file; precompute Oxford CSV có hash hoặc pin SciPy vào Python 3.12; test clean replay ở W3. Hạ RQ4 thành **10 case, task-based trace sufficiency** (ẩn status, reviewer suy ra status/hành động từ trace), 1–2 reviewer, báo cáo như feasibility, không phải inter-rater.

## 3. Mười nhận xét nhỏ

1. Sửa `qudt:Energy` → `quantitykind:Energy`; định nghĩa **unit allowlist** đóng (kWh, Ah, V, A, °C, kg, mm, %); unit lạ → `insufficient_evidence`, không viết unit parser tổng quát.
2. `case_meta.yaml` chứa `primaryStratum`/`split`; phải tách labels khỏi input, validator không được đọc, nếu không leak nhãn.
3. Oxford: chốt chính xác quantity/cycle dùng (chỉ `ExampleDC` hay cả `cyc0100`?), tải tệp chính hoặc bỏ; nếu không, claim “measured capacity” không có cơ sở.
4. Chốt hierarchy `system → stack → pack → module → cell`; BYD HVS 5.1 là **stack 2 module**, Pylontech là module, de la Vega là pack, Sandia là system — đây là cơ hội tạo R03 thật, nhưng phải nhất quán.
5. Rule register lệch: 00/04 nói **8 + 2 mở rộng**, 02 §6.2 liệt kê **R09–R12 (4)**; R11/R12 là meta-rule, không phải validation rule. Chốt danh sách đóng.
6. 03 §6.1 ghi “B3 = B0–B08” — typo; baseline phải là danh sách rule ID đóng; thêm JSON Schema enum cho status/finding để oracle và validator không lệch.
7. Oracle 30% + advisor COI: nếu không có reviewer thứ hai, ghi “single-rater adjudicated labels”, không gọi oracle độc lập; ưu tiên review 100% ca real/reconstructed.
8. Trace evaluation: bỏ Likert 5 mức; dùng 10 case, một task “nhìn trace, đoán status và next action”, đo accuracy/time; không claim blinded vì trace dài hơn status-only.
9. Không có Git: `MANIFEST.sha256` không đủ cho review/diff/rollback; `git init` local mất <1h, giảm rủi ro R15 đáng kể.
10. Thiếu `LICENSES.md`: ODbL share-alike, BYD không tái phân phối, CIRPASS NOTICE, QUDT/BTO/BattINFO attribution; thêm file này vào D6 và gate G6.

## 4. Bảng khả thi theo work package

| WP | Giờ kế hoạch | Ước tính thực | Đánh giá | Điều chỉnh chính |
|---|---:|---:|---|---|
| P0 Khóa nhánh | 4 | 5 | Xanh | Thêm Git local + licence checklist |
| P1 Protocol/CQ/rule | 12 | 15 | Amber | Chốt nguồn 2, rule register đóng |
| P2 Profile/model | 18 | 24 | Đỏ | Bỏ import closure; JSON schema trước; SHACL chỉ R01/R04 |
| P3 Validator alpha | 26 | 34 | Đỏ | 6 rule executable; một engine; trace tối thiểu |
| P4 Pilot 20 case | 14 | 22 | Đỏ | 12–16 bundle; oracle 100%; review sớm |
| P5 Benchmark/freeze | 12 | 16 | Đỏ | 30–36 finding; freeze 01/12 |
| P6 Thí nghiệm/ablation | 10 | 11 | Amber | Chạy sớm, chốt metric trước |
| P7 Phân tích | 10 | 12 | Amber | Thống kê mô tả + CI, không p-hacking |
| P8 Báo cáo/package | 13 | 20 | Đỏ | Clean replay W3; báo cáo 23/12 |
| P9 QA/bàn giao | 4 | 6 | Amber | Buffer thật, không thêm scope |
| **Tổng** | **123** | **~165** | **Đỏ** | **+34%; phải descope** |

## 5. Ba–năm thay đổi bắt buộc

1. **Chốt nguồn thứ hai trước G1**: de la Vega `10.34810/data2395` (CC BY 4.0) + Pylontech/Sandia; nếu không, cắt R07/R08 và đổi tên “pack/module dossier”.
2. **Đổi đơn vị benchmark**: 12–16 bundle × 4–6 claim = 48–72 finding; 30–36 nếu 10–12h/tuần; freeze 01/12; 100% oracle review ca real/reconstructed.
3. **JSON-first, một rule engine**: RDF/TTL + SHACL là deliverable/export; pin SHACL 1.0 + pySHACL 0.40.1; không import BTO closure; hợp nhất `p:`/`bev:`.
4. **Blind input + oracle độc lập**: validator chỉ đọc `input/`; generator không lưu expected; B0′ cùng số rule; giữ 2 mutation operator làm hold-out.
5. **Licence/tái lập**: local Git, `LICENSES.md`, precompute Oxford, Python 3.12 + SciPy, clean replay ở W3.

## 6. Khuyến nghị

**Major revision — go có điều kiện.** Chỉ nên chạy nếu đến 07/11/2026 có: (a) nguồn thứ hai có licence/hash và ít nhất một quantity có nhiều điều kiện; (b) 30–36 finding với oracle review 100%; (c) profile JSON parse và một bundle real chạy end-to-end offline. Nếu không đạt, chuyển thành **case study một hồ sơ** (BYD + Oxford metadata), 6 rule, 12–16 finding, báo cáo giới hạn — khả thi ở 10–12h/tuần. Không nên cố 48–60 case: đó là nguồn gốc của mọi rủi ro tiến độ và chất lượng oracle.

## 7. Nguồn đã kiểm chứng (truy cập 28/10/2026)

1. BYD, *Battery-Box Premium HVS BCU2.0 Datasheet V1.0* — https://www.bydbatterybox.com/uploads/downloads/BCU2.0_BBOX_HVS_Datasheet_EN_V1.0_250328-67ee42d4ced21.pdf (HTTP 200, 416.245 byte; SHA-256 `c3de612d…d16735d`).
2. Oxford Battery Degradation Dataset 1 — https://doi.org/10.5287/bodleian:KO2kdmYGg; Readme ODbL 1.0/DbCL 1.0; hash `f04c8bd…c0def`.
3. de la Vega Hernández, Ortega Redondo, Riba Ruiz (2025), *Lithium-ion battery pack cycling dataset…*, CORA, https://doi.org/10.34810/data2395 (CC BY 4.0); bài liên quan https://doi.org/10.1038/s41597-025-06229-5 (Crossref: CC BY-NC-ND 4.0).
4. Pylontech US5000 — https://en.pylontech.com.cn/products/us5000; datasheet https://midsummerenergy.co.uk/pdfs/us5000-datasheet.pdf (truy cập công khai, không có open licence).
5. Sandia, *Test Report: Princeton Power Systems Prototype Energy Storage System*, SAND2013-6903 — https://www.sandia.gov/app/uploads/sites/163/2021/09/SAND2013-6903.pdf; protocol SAND2016-3078R — https://www.sandia.gov/app/uploads/sites/163/2021/09/SAND2016-3078R.pdf.
6. QUDT Terms of Use (CC BY 4.0) — https://www.qudt.org/pages/TermsOfUsePage.html; `http://qudt.org/vocab/quantitykind/Energy`; `http://qudt.org/vocab/unit/KiloW-HR`.
7. CIRPASS-2, `ontologies-battery` (Apache 2.0; `battery-shapes.ttl` v0.2.0) — https://github.com/CIRPASS-2/ontologies-battery.
8. BTO (CC BY 4.0) — https://github.com/emmo-repo/battery-testing-ontology; BattINFO — https://www.battinfo.org/; domain-battery (CC BY 4.0) — https://github.com/emmo-repo/domain-battery.
9. pySHACL 0.40.1 — https://pypi.org/project/pyshacl/; RDFLib 7.6.0 — https://pypi.org/project/rdflib/; SHACL 1.2 WD — https://www.w3.org/TR/shacl12-core/.
10. Battery 2030+ D3.1, DOI `10.5281/zenodo.23083394` — https://zenodo.org/records/23083394 (CC BY 4.0).
