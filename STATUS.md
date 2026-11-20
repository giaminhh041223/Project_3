# Hiện trạng Project 3 ngày 28 tháng 10 năm 2026

## Đã thực hiện và có đầu ra

- Scope và timeline hiện hành: `ke_hoach/SCOPE_VA_PLAN_PROJECT3_2026-10-07.md`.
- Clone kho BTO ở `external/bto`, commit `c4bcc82580861e18d08a6e3bebe893caf4c8c314`. Không thay dữ liệu upstream.
- Môi trường riêng `.venv-bto`, các gói khóa trong `research/bto_reproduction/requirements.lock.txt`. Cài lại từ lock và `pip check` đã thành công.
- Parse 52/52 tệp TTL ở root và ontologies. Danh mục hash/imports: `research/bto_reproduction/results/source_inventory.json`.
- Chạy 15 lần truy vấn (3 truy vấn × 5 cấu hình), lưu CSV/JSON và chế độ suy luận.
- T01 đã xác nhận đầu vào của năm cấu hình ngày 07/10: 52 hash nguồn và các hash truy vấn khớp manifest; 15 cặp JSON/CSV khớp số dòng và cột trong bảng tổng hợp. Ghi chép: [baseline T01](research/bto_reproduction/GHI_CHEP_GIAI_DOAN.md). Chưa xác nhận tái lập đầy đủ bài báo.
- T02 đã lập [bảng 11 CQ](research/bto_reproduction/cq_register.csv) ngày 07/10, giữ nguyên nhãn phạm vi của bài: 8 Yes, 3 No (CQ6/CQ9/CQ11). Ghi chú riêng phần bao phủ hạn chế của CQ1/CQ10 và dữ liệu cá thể còn thiếu; chưa coi đây là bộ CQ đã kiểm thử đạt. Xem [ghi chép T02](research/bto_reproduction/GHI_CHEP_GIAI_DOAN.md).
- T03 đã lần theo use case separator và lập sơ đồ 11 cá thể/12 cạnh asserted có trong A/B, kèm bằng chứng Turtle và bảng 12 restriction ở schema. Phân biệt phần hiệu chuẩn, mẫu raw/prepared, tham số đo và metadata chưa có đầy đủ trong cá thể. Xem [ghi chép T03](research/bto_reproduction/GHI_CHEP_GIAI_DOAN.md); chưa chứng minh hồ sơ thử nghiệm đầy đủ.
- T04 đã lập [paper_expected.json](research/bto_reproduction/paper_expected.json) ngày 07/10 từ ảnh gốc Hình 9–11, gồm 17 dòng/65 ô; giữ 6 ô trống, 1 tên bị cắt và 1 ô có codepoint đơn vị chưa rõ. Đã audit query/PREFIX và kiểm tra cú pháp; không thay baseline hoặc suy ra RDF term đầy đủ từ ảnh.
- T05 đã lập ma trận phiên bản/imports ngày 08/10 trong [ghi chép T05](research/bto_reproduction/GHI_CHEP_GIAI_DOAN.md). Parse lại 52/52 TTL và đối chiếu hash/metadata với inventory: khớp. Phân biệt README, ontology/version IRI, versionInfo và năm cấu hình đã chạy; chưa nạp imports hoặc chạy lại query.
- T06 đã lập [danh mục 3 nguồn](research/bto_reproduction/data_sources.csv) ngày 08/10: Oxford V1, metadata Battery Archive/SNL và BYD HVS BCU2.0 V1.0. Đã tải/đọc PDF BYD 2 trang, chọn cấu hình HVS 5.1 làm hồ sơ stack/pack tham chiếu và ghi hash. Xem [ghi chép T06](research/bto_reproduction/GHI_CHEP_GIAI_DOAN.md).
- Báo cáo tuần [14/10](bao_cao/BTO/2026-10-14_bao_cao_tuan.md) (kỳ 07–13/10) đã lập; chưa có ghi nhận đã nộp.
- T08 ngày 16/10: [import manifest](research/bto_reproduction/results/t08_import_manifest.json) cho B có 52 mục/47 tệp. Mỗi tệp ghi repo/commit/SHA-256; nhánh được khóa theo ngày thay đổi cuối của B (2024-06-05).
  - Khớp: 48 mục đúng ontology IRI hoặc versionIRI.
  - Chưa khớp: 3 mục có tệp nhưng khác IRI, 1 mục thiếu (chemicalsubstance 0.4.0-beta).
  - Closure không định nghĩa 26 thuật ngữ CHAMEO namespace cũ mà B dùng.
  - Script [import_closure.py](research/bto_reproduction/import_closure.py).
- T09 ngày 16/10: [snapshot_scan.py](research/bto_reproduction/snapshot_scan.py) quét 9 commit × 2 bộ × 4 chế độ.
  - Hình 11 7/6 là artefact luật gộp literal khác language tag của owlrl RDFS (đã chứng minh); RDFS strict và OWL RL đều 6/6.
  - Hình 10 khớp 7/8. Không thấy fA trong 9 snapshot đã khảo sát; query rộng lấy HardwareType1 từ dữ liệu B, còn nguyên nhân ảnh tác giả không có dòng này chưa rõ.
  - C+A 1 dòng do root đổi namespace CHAMEO ở commit `135c2bf`.
- T10 ngày 16/10: không có Stardog SL. Chọn owlrl RDFS (baseline cũ), RDFS strict literals (chính) và OWL RL (kiểm tra chéo), gọi là đối chiếu chức năng. Chạy B + tập imports T08 (33.666 triple): Hình 10/11 không đổi ở asserted/RDFS/strict; Hình 9 thêm 1 dòng chỉ ở owlrl RDFS do `"C"@en` của EMMO. OWL RL trên tập imports (khoảng 44 phút) trả 3/11/6 dòng, khớp lần lượt 3/3, 7/8, 6/6 expected. Hai dòng Hình 10 thêm so với B do suy luận gộp Length1/Width1 dùng chung một cá thể đơn vị; cập nhật kiểm tra HermiT được tách theo cấu hình ở T13.
- T11 ngày 16/10: ORA trả HTTP 200. Đã đọc Readme Oxford gốc (đối tượng, thiết bị, điều kiện, trường/đơn vị, ODbL/DbCL) và cập nhật DS01.
  - `ExampleDC_C1.mat` và `Readme.txt` đã tải vào `external/data_src/oxford_v1/` (mỗi tệp một thư mục), có SHA-256.
  - [inspect_mat.py](research/bto_reproduction/inspect_mat.py) đọc cấu trúc: `.ch`/`.dc` với `t, v, q, T, i` khớp Readme. Tích phân dòng khớp `q` dưới 0,15 %, xác nhận s/mA/mAh.
  - Chốt hướng 2: cell Oxford + hồ sơ pack BYD riêng, không có phép đo pack/BESS.
- Báo cáo tuần [20/10](bao_cao/BTO/2026-10-20_bao_cao_tuan.md) lập ngày 16/10, chưa nộp.
- Ngày 17/10: [hướng dẫn HermiT](research/bto_reproduction/protege/HUONG_DAN_HERMIT.md) ghi B nguyên trạng + catalog có `isConsistent=true` nhưng 16 triple B không dịch thành axiom logic, còn thiếu chemicalsubstance. Cấu hình riêng thêm 15 khai báo kiểu có [raw log `isConsistent=false`, justification 9 axiom](research/bto_reproduction/results/protege_typed_hermit_explain.txt). Không gán kết quả typed cho B nguyên trạng; coherence chưa kiểm.
- T13 ngày 24/10: đã chốt [báo cáo baseline](research/bto_reproduction/GHI_CHEP_GIAI_DOAN.md#t13--chốt-báo-cáo-baseline-bto-24102026), có ma trận B/tập imports × ba chế độ, bốn trạng thái bằng chứng, phạm vi CQ, cách chạy lại và hash artefact. Đã kiểm 224/240 record query trong JSON/CSV (240 chứa lại 224), 49 blob/bản sao imports và 110 tệp được giữ nguyên. Hoàn thành báo cáo baseline, chưa tái lập đầy đủ.

- T14 ngày 24/10: đã lập [mapping thiết kế 8 nhóm trường Oxford](research/bto_reproduction/GHI_CHEP_GIAI_DOAN.md#t14--chọn-thuật-ngữ-cho-một-bản-ghi-oxford-24102026), có IRI/định nghĩa/version/hash nguồn. Chọn 6 nhóm cho pilot ở mức thiết kế; F03 (740 mAh) chưa đủ căn cứ gán RatedCapacity, F08 (T) giữ raw và chưa chốt lớp Celsius/vị trí cảm biến. Đơn vị tra đúng commit EMMO beta7, chưa nạp module vào baseline. Giữ nguyên 113 tệp nguồn/nghiên cứu; chưa tạo TTL pilot hoặc kiểm coherence mapping.

- T15 ngày 28/10: [pilot RDF](research/bto_reproduction/pilot/README.md) riêng, 139 triple/1 record/6 dòng query khớp expected. Có 5 số đọc MAT cùng index và 1 phát biểu capacity riêng từ README, source hash/locator; kiểm 9 class IRI từ 5 source snapshots. Ba negative checks trên graph copy bị từ chối; đây chưa phải validator BESS hoặc benchmark. [Report](research/bto_reproduction/pilot/results/verification.json).
- T16 ngày 28/10: replay mới B + RDFS strict bằng file local khớp 3/3, 7/8, 6/6 expected; output giữ riêng. Có [báo cáo giai đoạn](bao_cao/BTO/2026-10-28_bao_cao_tuan.md) và gói `bao_cao/BTO/Project3_BTO_pilot_2026-10-28.zip`, hướng dẫn/manifest kiểm hash; hoàn thành muộn một ngày so với 27/10. Chưa gửi/nộp báo cáo thay người dùng.

## Nhánh BEV-BESS (bổ sung 01/11/2026 — không thay các mục BTO ở trên)

Nhánh `research/bess_evidence_validation/` chạy song song, không sửa baseline `research/bto_reproduction/`.

- **v1/MVP (28/10):** 6 rule, 8 bundle/48 claim/24 finding; 29/29 test; B3 micro-F1 1.0 **trên fixture**, không phải external validation.
- **v2 (30/10–01/11):** G0 self-approved 31/10; W1.1/W1.3/W1.5–W1.7 Done — Proposed. W1.2 rev.5 (01/11) thay verifier hard-code bằng coverage dẫn xuất từ upstream: 47 import = 13 mapped + 1 other-stack + 11 alias_exact + 7 alias_version + 15 absent có lý do; 28 dangling ref phân loại; `verify_imports.py` có mutation test. 52 test v2 pass, 5 verifier Failures 0. **G1 đóng có điều kiện (G1c)** theo DEC-V3-003 vì không bố trí được IR người; IR ghi nợ (IR-D1/IR-D4), mọi kết luận gắn nhãn "no human IR". G0.5a people NO-GO, G0.5b NO-GO.
- **v3 (31/10–01/11):** **DEC-V3-001/002 đã được owner ký 01/11/2026**; **V1–V4 đã xong ở mức kỹ thuật**: V1 subset/pin 15 term + mapping 16 dòng + SHACL 4 shape + 6 CQ; V2 trajectory hai nhánh per-cycle/checkpoint (DEC-V3-007), 10 fixture, 17 test; V3 rule engine 4 rule + trace, policy POL-V3-001 đã duyệt (DEC-V3-008) và siết fade 10%→5% (DEC-V3-009), **116 test OK**; V4 benchmark **12 bundle / 54 claim / 36 finding / 18 negative**, freeze FRZ-V3-001 (8 dev/4 test, 0 overlap), coverage **54/54** với **nhãn author-adjudicated, không IAA**. Dữ liệu Tier A: Oxford 8 cell + ISU-ILCC 251 cell (RPT C/5, C/2). `DEC-V3-005` đóng RQ3.2; spike 47 cell chỉ là bằng chứng khả thi, **không phải benchmark/validation**.
- **Còn chờ người:** gửi email SNL (tuỳ chọn, ISU đã thay vai trò campaign 2); IR vẫn defer; baseline hash `v2/` đã có. `DEC‑V3‑005` (đóng RQ3.2) và `DEC‑V3‑006` (SoC audit) đã ký 01/11/2026.
- **Giới hạn chung:** chưa có real-data validation, chưa có pair đo thật, chưa được gọi implemented/validated/approved ngoài phạm vi đã ghi.

## Cập nhật 11/11/2026 (audit và phản biện bằng AI, không có review của người)

- **Số liệu v3 ở mục trên đã lỗi thời.** Không dùng "54/54", "116 test", "V1–V4 đã xong": review 01/11 đã rút các tuyên bố này; `v3/bench/` ngừng dùng làm bằng chứng ([lý do](research/bess_evidence_validation/v3/bench/README.md)).
- **Lỗi parse ISU đã sửa:** 40/251 cell từng sai; RPT/cell median 19, fade C/5 median 52,79%. Chi tiết: [v3/TASK_STATUS.md](research/bess_evidence_validation/v3/TASK_STATUS.md).
- **Git đã khởi tạo ở gốc dự án** (`.gitignore` loại `external/`, venv, `*.mat`, zip/pdf/pptx; `.gitattributes` tắt chuyển đổi EOL để giữ các manifest SHA-256).
- **Môi trường v2/v3:** `.venv-bev` (Python 3.13) theo `research/bess_evidence_validation/requirements.v3.lock.txt`; `.venv-bto` chỉ dùng cho tái lập BTO và v1.
- **Nhánh paper:** [kế hoạch](research/bess_evidence_validation/plan/paper/PAPER_PLAN_2026-11-11.md) — nghiên cứu độ nhạy định nghĩa cấp cell, tách khỏi sản phẩm môn học.
- **Còn dở:** `v2/tbox` (W1.2 rev.6 ngày 11/11): `verify_subsets.py` báo 2 lỗi, hash baseline v2 lệch 17 file, chưa cập nhật `v2/TASK_STATUS.md`.
- **Chưa có** báo cáo tuần 03/11 và 10/11; chưa báo cáo nào được gửi giảng viên.

## Cập nhật 12/11/2026 (AI-assisted; no human review)

- 12/11/2026 — A0 xong: manifest/TTL `v2/tbox` ngày 11/11 sinh trước lần sửa builder cuối; sinh lại bằng `build_subsets.py` + `build_mapping.py` (BDO subset 2818 triple/135 restriction, 0 dangling), sắp xếp `legacyEquivalenceDemoted` cho manifest tất định, ghi lại baseline hash v2 có chủ đích. Kiểm: 4 verifier `v2/tbox` và 4 verifier v3 Failures 0; test 29/52/43 pass; `hash_baseline.py --verify` changed=0. Owner xác nhận phiên sửa 11/11 đã dừng.
- 12/11/2026 — B1a một nửa: đã đọc toàn văn Preger 2026 (JEECS, CC BY): chỉ xét capacity vs energy trên 12 dataset (gồm Oxford, Severson 124 cell), reference/ngưỡng 80% cố định, không so nhiễu cell lặp, không CI. Trục energy bị chiếm; phân rã nhiều trục còn mở, tiêu chí dừng không kích hoạt. Chi tiết: [R1 §7](research/bess_evidence_validation/plan/paper/reports/R1_lecu_positioning.md). Còn chờ toàn văn Lecu.
- 12/11/2026 — A2: chốt phạm vi môn học trong [README gốc](README.md): sản phẩm = engine v1 + phần v2 đã xong; bằng chứng đo cấp cell + hồ sơ pack BYD chỉ ở mức công bố; v3 là chương use case mở rộng cấp cell; LLM chỉ làm nếu giảng viên yêu cầu. Chờ giảng viên xác nhận. Owner bỏ qua báo cáo tuần nên phạm vi chưa được nêu trong báo cáo 17/11.
- 12/11/2026 — A3a: viết [giao thức + rubric](research/bess_evidence_validation/protocol/benchmark_protocol.md) (AI-assisted; no human review): người chấm thấy gì, bộ nhãn, quy ước biên (bao gồm biên), xử lý bất đồng + κ trên tập mục cố định, bảng 20 toán tử đột biến + 3 đối chứng + 4 ca biên → finding kỳ vọng, chia dev/test theo family, thứ tự commit. Đã đối chiếu tay: rubric khớp 8 bộ nhãn MVP. Phải commit trước khi tạo ca A3b/A3c.
- 12/11/2026 — A3b–A3e: thêm 5 quy ước rubric (`04c36ec`) trước khi có ca; dựng 10 bundle nguồn thật + 32 đột biến bằng `tools/build_a3_cases.py` (input `81b6b69`), nhãn tay 74 finding kỳ vọng (`50b55fe`), freeze `bench/freeze_2026-11-12_a3.json` (`4324cfc`), rồi bản r2 chỉ sửa harness lọc ca MVP. Rò rỉ dev↔test trong bộ A3: 0 (`tools/audit_cases.py`). A3d: chưa có người chấm thứ hai → giới hạn "nhãn một tác giả (AI), không mù với code engine"; mẫu 15 ca đã chọn trước (`cases/rater2_sample.json`).
- 12/11/2026 — A4: `python tools/run_e1.py`. A3 test (22 bundle, 42 finding): B3 khớp 42/42; B2 F1 0,800; B1 0,353; B0′ 0,133; bỏ R05 0,473. **Không trích B3 = 1,0 như bằng chứng engine đúng**: người gán nhãn duy nhất là AI đã đọc code engine. Lỗi thật tìm thấy ở dev: R01 bỏ qua khoá `sourceEvidence` bị xoá (ER13), loader từ chối trùng `claimId` thay vì tạo finding (ER14); thêm giới hạn ER15–ER20 ([phân tích lỗi](research/bess_evidence_validation/report/ERROR_ANALYSIS.md)). Không sửa engine sau freeze.
- 12/11/2026 — Owner yêu cầu sửa ER13/ER14 → engine rules 1.1.0, freeze r3 (`bench/freeze_2026-11-12_a3_r3.json`): R01 bắt khoá `sourceEvidence` vắng, trùng `claimId` thành finding R01 thay vì lỗi nạp. A3 test và MVP test không đổi; A3 dev B3 29→32/32 (sửa sau khi đã xem dev, không phải bằng chứng). Test hồi quy thay test cũ, vẫn 29/52/43 pass. Chi tiết: [phân tích lỗi A.4](research/bess_evidence_validation/report/ERROR_ANALYSIS.md).
- 13/11/2026 — A3d chuẩn bị: `tools/rater2.py` tạo gói chấm mù (15 ca đổi tên P01–P15, bỏ meta/nhãn; bảng đối chiếu tên giữ riêng) và tính đồng thuận thô, κ, đồng thuận dương trên tập 272 mục cố định; tự kiểm bằng nhãn người chấm 1 cho κ = 1. Vẫn chưa có người chấm.
- 13/11/2026 — A7: [bản thảo báo cáo cuối](research/bess_evidence_validation/report/FINAL_REPORT_DRAFT.md) (AI viết, chưa người đọc). Số chương 7 tính lại bằng `report/cell_extension_numbers.py`: khớp master plan mục 2, trừ ngưỡng EOL 0,85↔0,80 trên Severson = 27 chu kỳ theo D1 (mẫu số danh định) và 26 theo D2 (trung bình 3 chu kỳ đầu) — master plan chỉ ghi 26. Không dùng số SoC (RQ3.2 ngoài phạm vi).
- 13/11/2026 — Owner chọn định dạng báo cáo cuối: docx. Markdown giữ làm nguồn duy nhất; `report/build_docx.py` dựng `.docx` (A4, Times New Roman, có số trang); đã render qua LibreOffice và kiểm 8 trang. File `.docx` không đưa vào git (`*.docx` bị ignore), dựng lại bằng lệnh.
- 13/11/2026 — B1c: `plan/paper/data/isu_group_conditions.csv` — 63 nhóm (không có G15) × C-rate sạc/xả × DoD trung bình, trích từ README_V2.0.pdf Phụ lục A1 (SHA kiểm trước); tập nhóm khớp 251 cell của `v3/data/isu_rpt_summary.csv`. Nguồn là README của dataset, không phải arXiv 2307.08382.
- 12/11/2026 — A5: `python demo.py` mở 3 hồ sơ mẫu (R-001, R-008, MT-12), chạy B3, in finding kèm rule ID, lý do, locator bằng chứng; chạy được trên `.venv-bev` và `.venv-bto`.

## Cập nhật 14/11/2026 (AI-assisted; no human review)

- 14/11/2026 — Kiểm trạng thái đầu phiên: test 29/52/43 pass, 7 verifier `Failures: 0`, `hash_baseline.py --verify` changed=0.
- 14/11/2026 — B1a xong: đọc toàn văn Lecu 2026 trên trang HTML của MDPI (mở được qua link DOI; nội dung ô bảng và số trong công thức nội dòng không trích được). Lecu đã có cờ comparability cho claim↔đo (thiếu một điều kiện là không so được) và đã công bố đúng kết luận dự kiến của case study E6 trên A123; abstention của họ chỉ ở đầu dự đoán cycle life. Phụ lục A của họ đã báo danh định so với đo ban đầu (46/124 cell chạm ngưỡng) và độ nhạy ước lượng trên 124 cell Severson. Phân rã nhiều trục trên nhiều dataset và phép so với nhiễu cell lặp còn mở. Chi tiết: [R1 §8](research/bess_evidence_validation/plan/paper/reports/R1_lecu_positioning.md). Dừng hay tiếp nhánh paper, giữ hay bỏ E6: owner quyết.
- 14/11/2026 — B1d: bộ đọc Severson từ raw là bước `extract` của `plan/paper/explore/severson_axes.py` (kiểm SHA-256 rồi mới đọc). Chạy lại hôm nay: 131 cell (84 của batch 1+2, 47 của batch 2018-02-20); 47 cell khớp `v3_spike/out/cells_summary.csv` trên 26.904 điểm (lệch tối đa 5e-8 Ah); `cycle_life` của dataset tái lập 43/43 và 39/39 trong 1 chu kỳ. **File batch 3 (`2018-04-12`) trên máy bị tải thiếu** (2.828.333.508 byte, HDF5 cần khoảng 3,24 GB): h5py không mở được, và SHA từng ghi trong script là của file thiếu nên đã gỡ. Bộ 124 cell chưa dựng được cho tới khi owner tải lại.
- 14/11/2026 — B1b: [`admissible_sources.csv`](research/bess_evidence_validation/plan/paper/admissible_sources.csv), 59 dòng nguồn cho 28 mức thuộc 3 nhóm trục, mỗi dòng ghi mức kiểm (FT đọc toàn văn, LOCAL file trên máy, WF qua công cụ tóm tắt trang, SN chỉ trích đoạn tìm kiếm). `python plan/paper/data/count_admissible.py`: 16/28 mức có ≥2 nguồn độc lập (57%; đếm chặt chỉ FT/LOCAL: 14/28 = 50%); nhóm ước lượng 1/7. **Chưa đạt 70% của cổng G2.** Điểm mới: bài mô tả ISU (arXiv 2307.08382, đọc qua công cụ tóm tắt) tự dùng EOL = 80% dung lượng định mức, nên mẫu số danh định là định nghĩa đã công bố trên ISU. Không đọc được Quy định EU 2023/1542 trên EUR-Lex.
- 14/11/2026 — B2: [`PREREG_DRAFT.md`](research/bess_evidence_validation/plan/paper/PREREG_DRAFT.md) — bản NHÁP, chưa freeze: khai báo phần đã nhìn trước, H1–H4, dữ liệu dev/xác nhận, tập định nghĩa core/extended, thước đo, bootstrap theo cụm, ngưỡng G4 giữ nguyên theo PAPER_PLAN. Làm sớm hơn lịch 16–31/12 vì nhánh A đang trước tiến độ. Số thăm dò trên Severson (không trích): các trục ngoài ngưỡng EOL nhỏ hơn nhiều so với nhiễu cell lặp, nên cổng G4 phụ thuộc ISU và Oxford.
- 14/11/2026 — Chưa làm: A1 và báo cáo tuần (owner đã bỏ qua), A3d (chờ người chấm thứ hai, hạn 28/11), A6 (chờ owner/giảng viên, hạn 24/11), A8 (lịch 29/12, sau khi báo cáo cuối được người đọc), G2 (chờ chuyên gia pin).

## Cập nhật 15/11/2026 (AI-assisted; no human review)

- 15/11/2026 — A8 chạy thử (lần cuối vẫn để 29/12): clone mới commit `01779c5` vào `.tmp/a8_clean`, tạo 2 venv mới từ 2 lock file (Python 3.12.14 cho lock BTO/v1, 3.13.0 cho `requirements.v3.lock.txt`); `pip freeze` khớp đúng lock, `pip check` sạch. Trong bản clone: test 29 (cả hai venv)/52/43 pass; 7 verifier `Failures: 0`; `run_all.py`, `tools/audit_cases.py`, `tools/run_e1.py`, `report/cell_extension_numbers.py`, `demo.py` chạy được; kết quả `results/` trùng bản trong cây làm việc, chỉ lệch commit và giờ chạy; số chương 7 khớp (47/39/2/35/27/26; ISU 251, 2–80, 19, 52,79; Oxford 8, 519).
- 15/11/2026 — Lỗi tái lập tìm thấy và sửa: (1) `v2/results/G0.5_feasibility.md` có trong baseline hash v2 nhưng bị `.gitignore` (`results/`) nên bản clone báo `missing=1`; đã `git add -f` (chưa commit). (2) `report/build_docx.py` cần python-docx và `plan/paper/data/extract_isu_conditions.py` cần PyMuPDF, cả hai không có trong lock; đã ghi rõ ở mục 9 báo cáo và docstring, không thêm vào lock.
- 15/11/2026 — Gói nộp: `tools/build_submission.py <out.zip>` gói mọi file git theo dõi của `research/bess_evidence_validation` và `research/bto_reproduction`, cộng `results/` vừa dựng và file `.docx`; ghi `MANIFEST.sha256` và `PACKAGE_INFO.txt` trong zip; không kèm dữ liệu thô. Bản chạy thử: 1177 file, 5,4 MB; giải nén, kiểm manifest 0 lệch, xoá `results/` rồi chạy lại: 29/52/43 test pass, hash v2 0 lệch, `results/SUMMARY.md` và kết quả E1 trùng từng byte. File zip ở `.tmp/a8_clean/`, không đưa vào git.
- 15/11/2026 — B1b thêm nguồn: Paulson et al. (Argonne, OSTI 1880134, đọc toàn văn: 80% danh định), Xue et al. arXiv:2503.13558 (80% ban đầu, right-censoring), UL-Purdue trên Battery Archive (dừng ở 10/15/20% fade). Dòng "Battery Archive dùng 85% ban đầu" của R2 **không khớp** trang hiện tại (SNL ghi 80%), đã hạ thành UNVERIFIED. Đếm: 18/28 mức = 64% (đếm chặt 14/28 = 50%); vẫn dưới 70% của G2. Còn thiếu nguồn: `mean_first_k`, `max_early_cycles`, `sustained_k_below`, ngưỡng 0,85 và 0,75, và phần lớn nhóm ước lượng.
- 19/11/2026 — Owner quyết định bỏ người chấm thứ hai (A3d): nhãn bộ đánh giá là nhãn một người gán, ghi là giới hạn; không tính κ.
- 19/11/2026 — Nhánh B: khảo sát [R5](research/bess_evidence_validation/plan/paper/reports/R5_stage_soc_survey.md) về độ nhạy định nghĩa theo giai đoạn và chế độ (chạy trên tài khoản Claude thứ hai; 3 trích dẫn đã đối chiếu Crossref). Owner quyết định theo khuyến nghị: thêm H5 (theo giai đoạn) và H6 (theo chế độ) vào `PREREG_DRAFT.md` ở dạng mô tả và thăm dò, không thuộc cổng G4, kèm trục định nghĩa knee ≥ 2 phương pháp; bỏ phần định nghĩa SoC (giữ DEC-V3-005 và quy tắc 12); hoãn lão hoá lưu trữ ở SoC cao.
- 19/11/2026 — Nhánh B, ba việc trước freeze: (1) bài trích Preger 2026 (5) và Lecu 2026 (1) qua OpenAlex và Semantic Scholar (Google Scholar chặn CAPTCHA); bài liên quan duy nhất là Dubarry et al. 2026, *Joule* (capacity so với energy theo chế độ), phải trích, tiêu chí dừng không kích hoạt; (2) thêm nguồn 4 phương pháp knee vào `admissible_sources.csv` nhóm `stratification`, đếm riêng (G2 vẫn 18/28 = 64%, chặt 14/28 = 50%); điểm cắt tầng và tham số làm trơn mới là đề xuất, chờ chuyên gia; (3) giấy phép dữ liệu Severson: CC BY 4.0 (data.matr.io).
- 20/11/2026 — Nhánh B: kế hoạch hoàn chỉnh của hướng giai đoạn/chế độ ở [RESEARCH_DIRECTION_2026-11-19.md](research/bess_evidence_validation/plan/paper/RESEARCH_DIRECTION_2026-11-19.md) (không thay PREREG/PAPER_PLAN); bản đề xuất cho giảng viên `bao_cao/BTO/2026-11-20_de_xuat_huong_nghien_cuu.md` (+ .docx, 13 trang, render LibreOffice), hình ở `bao_cao/BTO/hinh_de_xuat_2026-11-20/`. Hợp tác với anh Võ Duy Thanh chỉ là đề xuất chờ giảng viên, không vào bản đăng ký. Chưa có người duyệt.

## Đang cần xử lý

- Hình 10: fA và HardwareType1 không tái lập được từ artefact công khai. Giả thuyết về DB tác giả, ảnh cắt hoặc Stardog chưa kiểm chứng được. Không sửa đơn vị hay xóa dòng để ép 8 dòng.
- Import closure chưa hoàn chỉnh:
  - 3 mục khác IRI và 1 mục thiếu;
  - redirect w3id lịch sử chưa kiểm chứng;
  - closure chứa đồng thời EMMO beta5 và beta7 khác namespace.
  
  Xem [G1](research/bto_reproduction/GAPS.md).
- Chưa chạy Stardog SL, OOPS/FOOPS lại hoặc kiểm coherence toàn bộ lớp; pySHACL đã cài nhưng chưa có shapes mở rộng. HermiT đã có kết quả giới hạn theo hai cấu hình, không đồng nghĩa kiểm đầy đủ mọi tiên đề của B.
- B nguyên trạng/typed overlay được OWL API đọc khác nhau; kết quả nhất quán và bất nhất phải giữ theo cấu hình. Chưa có raw log nguyên trạng riêng trong results; raw log typed có 9 axiom, không sửa B. Xem [G5](research/bto_reproduction/GAPS.md) và kết luận T13.
- Dữ liệu Oxford: chemistry, CV trong sạc lão hóa (tệp mẫu chỉ có CC), `T` là nhiệt độ cell hay buồng, và định dạng ngày bắt đầu vẫn chưa rõ. Tệp chính 253,8 MB chưa tải; cần hỏi trước nếu T15 dùng.
  - Datasheet BYD là thông số công bố; không có phép đo pack/BESS.
- T14: README chỉ nêu 740 mAh, chưa đủ điều kiện nhận là manufacturer-rated; `q` là điện lượng tích lũy của nhánh, không tự làm capacity/SoH. Chú giải Celsius của beta7 có điểm cần review. File prefix units khai báo version IRI khác đường dẫn tệp; dùng đúng IRI header, không sửa theo suy đoán.

## Chưa triển khai

- Ontology BESS tích hợp, validator hồ sơ (SHACL/context/evidence), benchmark/oracle và LLM. T15 mới kiểm một record metadata bằng query/negative checks; chưa triển khai instance model EMMO đầy đủ hoặc chứng nhận coherence mapping.
- Dữ liệu thử nghiệm pack/BESS hoặc log vận hành thực tế: chưa có nguồn.
- Xác nhận giảng viên duyệt CQ, quy tắc, mức tái lập hoặc đóng góp học thuật.

## Tiến độ và ưu tiên tới 03 tháng 11

Checklist giai đoạn đầu: **14/16 task hoàn thành theo phạm vi**, T07/T12 còn khâu nộp/xác nhận dù nội dung báo cáo đã có. 87,5% là tỷ lệ checkbox giai đoạn đầu, không phải tiến độ toàn Project 3. Kế hoạch cả kỳ còn 10 mốc sau 27/10 tới 31/12; mốc 27/10 còn thiếu module BESS tích hợp, sơ đồ hiện tại mới là thiết kế tham chiếu.

1. Chốt 4–6 CQ mở rộng, output/status mong đợi và dữ liệu/rule cần cho từng CQ; nhờ giảng viên review trước khi tăng code/LLM.
2. Thiết kế assertion/context/evidence và một hồ sơ BYD riêng, giữ cell Oxford không có serial và không nối thành phần vật lý không có nguồn.
3. Chuẩn bị rubric/oracle và baseline JSON dùng cùng dữ liệu/rule, sau đó mới triển khai SHACL/validator. Bảo toàn gaps RatedCapacity/T, imports và sai khác BTO.
