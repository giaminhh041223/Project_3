# Review — Q1 Reviewer 2: Systems, data & reproducibility

**Ngày:** 28/10/2026  
**Plan:** v0.2  
**Vai trò:** Q1-style systems/data/reproducibility reviewer  
**Khuyến nghị:** Major revision — go có điều kiện.

> Review được giữ nguyên từ subagent độc lập. Đây là mô phỏng học thuật, không phải quyết định biên tập.

## 1. Tóm tắt và recommendation

v0.2 sửa đúng nhiều lỗi v0.1: đơn vị bundle/claim/finding, bốn status là phép chiếu ba trục, JSON-first một engine, B0′, labels ngoài input, adjudicated labels, licence theo file. Tuy nhiên, plan vẫn là một resource + empirical study đòi 8 rule, 8–16 bundle, 5 baseline, 2 external check và một profile ontology trong 133h — trong khi dữ liệu thật chỉ đủ cho một phần R06–R08, ontology có nguy cơ decorative, licence và clean replay chưa đóng.

Không reject vì niche còn: profile dossier nhiều cấp + benchmark có negative/insufficient/non-comparable vẫn đáng làm. Nhưng không thể go với ngân sách và cam kết hiện tại. Điều kiện go: (a) re-level lịch và descope; (b) lập ma trận source–claim–rule và xử lý de la Vega; (c) freeze profile/benchmark/repro trước test.

## 2. Điểm mạnh

- Đơn vị phân tích rõ, không gọi 48–72 claim là “case”; tách `assertionType`/`claimStrength`, không roll-up dossier thành một nhãn.
- B0′ là ý đúng để kiểm soát confound “nhiều rule hơn”; blind input, labels ngoài `input/`, hold-out operator, split theo `familyId`.
- Pilot T15/T16 trung thực: 139 triple/1 record/6 dòng, 3 negative check, term pinning, không biến `q` thành capacity; `data_sources.csv` có hash/locator/licence.
- Licence được nhận diện đúng ở mức khái quát: Oxford ODbL/DbCL, BYD không open licence, de la Vega CC BY 4.0, CIRPASS Apache 2.0.

## 3. Major comments

**M1 — 133h và lịch 9 tuần không khớp.** P3 (22h, 15–28/11) + P4 (16h, 18–24/11) = 38h trong W3–W4, nhưng bảng tuần 04 §13 chỉ cấp 15h/tuần (30h); tải thực 19h/tuần, vượt nhịp 14–16h. P4.1 lại bắt đầu 18/11 trước gate G2 21/11. Các việc bị đánh giá thấp: P5.3 review 100% real/30% synthetic trong 2h; P6.3 B-CIRPASS 3h cho 86 attribute; P8.4 clean replay 3h. Ước thực 162–192h, thiếu 30–60h. D1 tiết kiệm 20–25h vẫn không đủ cho 10–12h/tuần (99h capacity). Phải re-level hoặc descope xuống 6 bundle/6 rule/20 finding.

**M2 — Ma trận dữ liệu–rule chưa có; R06–R08 phần lớn không có case thật.** BYD chỉ là declared stack; Oxford chỉ có một `ExampleDC` và 740 mAh từ Readme; de la Vega là **một** pack EV 36 cell NCR18650B, capacity **không tabulated** mà phải suy từ Coulomb counting; Pylontech chưa có datasheet gốc/hash. Vì vậy R01–R05 và R03 có case thật; R06–R08 chủ yếu reconstructed/synthetic. Với floor 8 bundle, “6 real” + “synthetic ≤50%” mâu thuẫn; BTO pilot là separator/method, không phải cell/pack. Nếu de la Vega không derive được capacity, R08 thật biến mất; khi đó phải hạ claim hoặc bỏ R07/R08 khỏi case thật. Cần bảng source–claim–rule ở G1.

**M3 — 8–10 test bundle/20–30 finding quá nhỏ cho thống kê đã cam kết.** 20–30 finding chia 6 stratum = 3–5/stratum; IAA 20–25% = 4–8 unit; McNemar có ít cặp discordant. Bootstrap 10.000 lần không tạo thêm thông tin. Nên tăng test lên 16–24 bundle, hoặc bỏ suy luận thống kê, chỉ báo count/CI mô tả và pre-register metric. Đồng thời sửa mâu thuẫn: 00 §8 Go đòi 30 finding, 04 header floor 20; 00 §7 G3 nói 12–16 test, 04 G3 nói 8–10; 00 §7 G3a nói pilot 8–10, 04 P4.1 nói 4–6 dev. Định nghĩa “negative claim” là subset hay bổ sung.

**M4 — JSON-first có nguy cơ làm ontology decorative; round-trip chưa đủ.** Mọi rule chạy trên field JSON (`subjectLevel`, `parameterDefinition`, `unitIri`); TTL/SHACL chỉ export. Round-trip JSON→RDF→JSON hiện chỉ kiểm serialization, không kiểm semantic fidelity: không có test author bundle bằng BTO/BattINFO/QUDT rồi re-run rule, không có mapping precision/recall, không có denominator cho “term reuse”, không có ablation JSON-only vs RDF-backed. Cần ít nhất một bundle RDF-authored, round-trip cả input lẫn finding (hoặc nói rõ chỉ input), và test mất mát Decimal, language tag, missing reason, policy ID, thứ tự. Nếu không, RQ1 chỉ là JSON Schema + bảng vocabulary.

**M5 — Licence/redistribution mixed-source chưa đóng.** Oxford là ODbL 1.0 + DbCL 1.0 (DataCite chỉ ghi ODC-ODbL); ODbL có share-alike, nên bundle/label chứa extracted Oxford data không thể tự relicense CC BY 4.0. de la Vega dataset CC BY 4.0 nhưng bài Scientific Data CC BY-NC-ND 4.0, dataset 1.3 GB; BYD/Pylontech không có open licence, chỉ facts + locator/hash; QUDT CC BY 4.0 nhưng UCUM components theo Regenstrief; CIRPASS Apache 2.0 + NOTICE. “All input public” trong 03 §14 xung đột với “không tái phân phối PDF” trong 05 §3.2. Cần `LICENSES.md` per-file, ma trận compatibility, quyết định locator-only + excerpt hay ODbL-compatible release; không dùng lại hình bài de la Vega.

**M6 — Labels/IAA và baseline ngoài chưa đủ độc lập.** 20–25% của 20–30 finding = 4–8 unit; Krippendorff α trên 4–8 unit không ổn định; advisor duyệt rule không phải reviewer độc lập. Status là projection của 3 trục, nhưng label hiện chỉ ở status, nên bất đồng `not_comparable` vs `insufficient_evidence` không được giải thích. Cần label theo trục, review 100% test bởi người không duyệt rule, hoặc ghi single-rater và bỏ claim reliability. B0′ chưa có mapping rule→check và coverage; B-CIRPASS 3h không đủ cho 86 attribute/DPP projection, và CIRPASS chỉ kiểm presence nên không so finding-level với B3 được; B-LECU chỉ conceptual. Nếu cả hai external baseline fail, Go không nên đòi external baseline.

## 4. Minor comments

**m1 — Repro/dependency/local Git.** `.venv-bto` là Python 3.12.14, có rdflib 7.6.0/pyshacl 0.40.1 nhưng không có SciPy/NumPy/pyyaml/jsonschema/pytest; lock baseline chỉ 8 package RDF. Pilot đọc MAT bằng SciPy 1.14.1 + NumPy 2.4.6 trên Python 3.13, trong khi SciPy 1.14.1 yêu cầu NumPy <2.3. Phải pin Python 3.12 + NumPy <2.3 + SciPy tương thích, test W2; 03 §14 ghi W6, 05 §7.2 ghi W3 — thống nhất. Repo chưa Git; `git init` trong nhánh, `.gitignore` credential/PDF/venv, tag G0/G3/G4/G6; không init ở thư mục cha.

**m2 — `parameterDefinition` trùng `assertionType`.** Enum có `measured`/`derived` trong cả hai; bỏ khỏi `parameterDefinition`, chỉ giữ `nominal`/`rated`/`usable`/`limit`/`test-reference`; nếu không R08 có thể coi measured vs derived là khác definition và bỏ sót conflict.

**m3 — Thiếu `assets`/`partOf`.** R03 chỉ kiểm `subjectLevel` tự khai, nên dossier sai có thể pass. Thêm `assets.yaml` với level/partOf/source và cross-check.

**m4 — Thiếu `uncertainty`; R06 policy toàn cục.** R08 chỉ tolerance; thêm uncertainty optional và nói rõ tolerance là proxy. R06 nên policy theo quantity/parameter, không theo claim, để không over-flag mass/dimensions.

**m5 — R05 qualified branch không có case thật.** Không nguồn nào có calibration; báo rõ rule nào chỉ có synthetic, không claim adequacy depth. 740 mAh Oxford phải là `published`/`declared`, không `measured`.

**m6 — Generator/natural error.** 2 hold-out operator chỉ 1–2 case; không có natural error; báo riêng real/reconstructed/synthetic; near-duplicate audit trên claim, không chỉ file hash.

**m7 — RQ4 nên bỏ.** 8–10 case, 1–2 reviewer, status-only dễ là strawman; nếu trace chứa status thì task trivial. Bỏ RQ4 hoặc đổi thành qualitative walkthrough, không accuracy/time.

**m8 — Metadata/version chưa pin.** de la Vega phải pin V3 (2025-10-15)/hash/file list; CIRPASS shapes là 0.2.0 DRAFT created 2026-08-28, modified 2026-10-06 (không phải 2/9), README ontology v0.4.0 DRAFT; Pylontech 4.8/4.56 chỉ thấy nguồn phân phối, cần datasheet gốc/hash; QUDT pin version.

**m9 — Package chưa đủ tái sử dụng.** Chưa có DOI/CITATION.cff; script Windows-only; không CI/container; không được nhúng 253,8 MB Oxford/1,3 GB de la Vega; dùng excerpt + hash; test Linux/Windows.

**m10 — Metric/semantics nhỏ.** “Term reuse” cần denominator và term list; “CQ coverage” là design property, không phải empirical result. Bảng projection 02 §5.4 chưa phủ `pass+unknown`; R01 “thiếu field → insufficient” cần biện luận vì dossier malformed không hẳn là thiếu bằng chứng.

## 5. Feasibility table

| Phase | Kế hoạch | Ước reviewer | Đánh giá | Lý do |
|---|---:|---:|---|---|
| P0 | 5 | 5–6 | Xanh | Git/licence |
| P1 | 14 | 16–18 | Amber | source check, rule register |
| P2 | 16 | 22–26 | Đỏ | profile TTL, schema, round-trip, SHACL |
| P3 | 22 | 28–32 | Đỏ | 8 rule, comparability, pair logic, tests |
| P4 | 16 | 20–24 | Đỏ | 4–6 bundle + labels + review |
| P5 | 14 | 18–22 | Đỏ | 8–10 test + labels + freeze |
| P6 | 14 | 18–22 | Đỏ | B-CIRPASS, E4, metrics |
| P7 | 12 | 12–14 | Amber | analysis |
| P8 | 15 | 18–22 | Đỏ | report + clean replay |
| P9 | 5 | 5–6 | Amber | QA |
| **Tổng** | **133** | **162–192** | **Đỏ** | thiếu 30–60h |

## 6. Data/licence/benchmark/reproducibility

| Nguồn | Đã kiểm | Claim dùng được | Redistribution |
|---|---|---|---|
| BYD HVS 5.1 | V1.0, 2 trang, SHA-256 `c3de…35d`; stack 2 module, 5,12 kWh/204,8 V; 25 °C/0,2C | R01/R02/R04/R05 declared, R03 stack/module; không R06–R08 thật | Không open licence; facts + locator/hash |
| Oxford | DOI `10.5287/bodleian:KO2kdmYGg`; DataCite ODC-ODbL v1, 2017; Readme ODbL+DbCL; 8 cell 740 mAh, MPG-205, 40 °C; chỉ ExampleDC | R01/R02/R04/R05 reported, R03 cell; không capacity/qualified | ODbL share-alike; DOI + Birkl thesis |
| de la Vega | DOI `10.34810/data2395`, CORA V3, CC BY 4.0; 412 parquet ~1,3 GB; 1 pack EV 36 NCR18650B, 5–60 °C; capacity derived, không tabulated; bài CC BY-NC-ND | R03/R05/R06; R07/R08 chỉ sau R10 derive | Dataset CC BY 4.0; article no figures; excerpt/hash |
| Pylontech US5000 | 48 V LFP, 4,8/4,56 kWh từ nguồn phân phối; chưa datasheet gốc/hash | Module nominal vs usable nếu verify | Không open licence; facts only |
| CIRPASS/QUDT | Shapes 0.2.0 DRAFT, 86/100, presence-only; Apache 2.0; QUDT CC BY 4.0/UCUM | B-CIRPASS structural; unit IRI | Apache NOTICE; QUDT attribution |

## 7. Ba must-fix trước v1.0

**MF1 — Re-level và chốt dữ liệu trước G1.** Lập bảng source–claim–rule; nếu de la Vega không derive được capacity hoặc Pylontech không có datasheet gốc, cắt R07/R08 khỏi real, hạ còn 8 bundle/6 rule/20 finding. Nếu giữ 133h, cắt RQ4/E4/B-CIRPASS và 16→12 bundle. Acceptance: bảng giờ theo tuần không vượt 16h; mọi rule có ít nhất 1 case thật hoặc ghi rõ synthetic.

**MF2 — Làm ontology không decorative và khóa benchmark protocol.** Một bundle RDF-authored, round-trip input+finding, mapping precision/recall, B0′ mapping rule→check, label theo 3 trục, B-CIRPASS attribute-level hoặc bỏ. Acceptance: cùng input → cùng finding hash; có ablation JSON-only vs RDF-backed; báo raw agreement và n, không gọi α với n<10.

**MF3 — Đóng licence và reproducibility.** `LICENSES.md` per-file + ma trận compatibility; pin Python 3.12/NumPy<2.3/SciPy; local Git trong nhánh + `.gitignore`; package loại trừ PDF/credential/253,8 MB/1,3 GB; clean replay W2 và W8. Acceptance: venv mới cài lock chạy 3 bundle, hash khớp, không có restricted file.

## 8. Nguồn đã kiểm chứng (truy cập 28/10/2026)

1. de la Vega dataset, CORA V3, CC BY 4.0: https://doi.org/10.34810/data2395 (412 parquet, ~1,3 GB; capacity check có file nhưng không tabulated capacity).
2. de la Vega et al., *Scientific Data* (2025), CC BY-NC-ND 4.0: https://doi.org/10.1038/s41597-025-06229-5; PMC12706042 (một pack 36 cell; capacity derived).
3. Oxford dataset: https://doi.org/10.5287/bodleian:KO2kdmYGg; DataCite API (ODC-ODbL, v1, 2017); Readme ODbL 1.0/DbCL 1.0.
4. BYD datasheet V1.0: https://www.bydbatterybox.com/uploads/downloads/BCU2.0_BBOX_HVS_Datasheet_EN_V1.0_250328-67ee42d4ced21.pdf; hash trong `D:\Project_3\research\bto_reproduction\data_sources.csv`.
5. CIRPASS-2: https://github.com/CIRPASS-2/ontologies-battery; `SHACL Shapes/battery-shapes.ttl` v0.2.0 DRAFT; `LICENSE.txt` Apache 2.0.
6. QUDT: https://www.qudt.org/pages/TermsOfUsePage.html; http://qudt.org/vocab/quantitykind/Energy; http://qudt.org/vocab/unit/KiloW-HR.
7. SciPy 1.14.1: https://pypi.org/pypi/scipy/1.14.1/json (requires Python ≥3.10, NumPy <2,3).
8. BTO: https://github.com/emmo-repo/battery-testing-ontology (CC BY 4.0).
9. Lecu et al.: https://doi.org/10.3390/batteries12080314 (CC BY 4.0; code/data còn phải kiểm).
10. Pylontech 4,8/4,56 kWh: nguồn phân phối, ví dụ https://kitoffgrid.com/en/batteries/650-pylontech-us-5000-48kwh-li-ion-battery-48v.html — **chưa phải datasheet gốc**, chỉ dùng để cảnh báo.

**Mức kiểm chứng:** đã kiểm DOI/CORA/DataCite/GitHub/SciPy; chưa chạy code Lecu, chưa kiểm full CIRPASS shapes, chưa tải de la Vega.
