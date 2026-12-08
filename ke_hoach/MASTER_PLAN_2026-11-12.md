# Master plan bàn giao — Project 3 (12/11/2026 → 31/12/2026 và nhánh paper 2027)

Tài liệu này để một phiên Claude mới (Opus 5.5) tiếp quản mà không cần lịch sử hội thoại. Nó thay cho mọi kế hoạch cũ ở chỗ nào hai bên mâu thuẫn; các kế hoạch cũ trong `ke_hoach/` và `research/bess_evidence_validation/plan/` giữ làm lịch sử.

**Người lập:** Claude (AI), sau khi rà soát toàn bộ thư mục, chạy lại test, và điều phối 6 subagent nghiên cứu/phản biện. **Không có review của người** cho bất kỳ nội dung nào ở đây.

---

## 0. Bắt đầu một phiên làm việc

1. Đọc file này (mục 1–5 bắt buộc), rồi `STATUS.md` ở gốc.
2. Chạy kiểm tra trạng thái (mục 3.3). Nếu test không còn 126 pass hoặc `git status` không sạch, tìm hiểu trước khi làm tiếp.
3. Lấy việc đầu tiên chưa đánh dấu trong checklist mục 9, theo đúng thứ tự.
4. Cuối phiên: đánh dấu checklist trong file này, thêm một mục ngày tháng vào `STATUS.md`, báo owner những gì đã kiểm chứng và chưa kiểm chứng, rồi **hỏi** owner trước khi commit.

**Cảnh báo quan trọng nhất:** các file trạng thái cũ trong repo (đặc biệt `v3/TASK_STATUS.md` phần dưới banner, `v2/TASK_STATUS.md`, `research/bess_evidence_validation/STATUS.md`) nhiều lần ghi "Done" cho thứ chưa đạt. Luôn chạy lại lệnh kiểm chứng trước khi tin một con số.

---

## 1. Bối cảnh

- **Owner:** một sinh viên, làm 10–15 giờ/tuần, báo cáo giảng viên vào thứ Ba hằng tuần. Công việc trước 11/11 do một công cụ AI khác thực hiện.
- **Hai nhánh, hai mục tiêu khác nhau:**

| | Nhánh A — môn học | Nhánh B — paper journal |
|---|---|---|
| Đề tài | Ontology tích hợp bằng chứng thử nghiệm để kiểm tra tính nhất quán hồ sơ kỹ thuật BESS | Độ nhạy của EOL và kết luận claim suy giảm pin theo lựa chọn định nghĩa (cấp cell, đa dataset) |
| Hạn | **31/12/2026** (cứng) | Nộp sớm nhất tháng 3–4/2027 |
| Code | `research/bto_reproduction/`, `research/bess_evidence_validation/` (v1 ở gốc nhánh, `v2/`) | `research/bess_evidence_validation/v3/`, `plan/paper/` |
| Ưu tiên giờ trước 31/12 | ≥ 2/3 | ≤ 1/3 (25–35 giờ tổng) |

- **Giả định chưa được owner xác nhận bằng lời:** nhánh A giữ đề tài BESS gốc; nhánh v3 là phần owner muốn đào sâu thành paper. Nếu owner nói khác, sửa mục này trước.
- Phạm vi gốc của môn học: `ke_hoach/SCOPE_VA_PLAN_PROJECT3_2026-10-07.md`. Kế hoạch paper chi tiết: `research/bess_evidence_validation/plan/paper/PAPER_PLAN_2026-11-11.md`.

---

## 2. Trạng thái đã kiểm chứng (12/11/2026)

**Git:** repo ở `D:\Project_3`, nhánh `main`, 2 commit (`ada2b5b` mốc ban đầu, `e40fcfd` sửa G1), working tree sạch, không có remote.

**Đã có và chạy được:**

| Thành phần | Trạng thái kiểm chứng |
|---|---|
| Tái lập BTO (E0) | Hình 9/10/11 khớp 3/3, 7/8, 6/6 expected ở chế độ RDFS strict; gap ghi ở `research/bto_reproduction/GAPS.md`. Đủ dùng, **không đào thêm**. |
| Engine v1 | 6 rule R01–R06, 5 CQ (ECQ1–5) + ECQ6 tuỳ chọn, 8 bundle (4 dev, 4 test) + 1 holdout, baseline B0/B0P/B1/B2/B3 và ablation; 31 test pass (từ 08/12). F1 = 1,0 chỉ trên fixture tự dựng. |
| v2 | Schema claim/measurement, entity cell, derived, PROV, evidence adequacy; 52 test pass. Phân cấp Module/Pack/BESS (W2.2) **chưa làm**. |
| v3 | Model trajectory/stage, 4 rule lão hóa, SHACL, 6 CQ; 43 test pass. Benchmark đã **ngừng dùng** (`v3/bench/README.md`). |
| Dữ liệu | Oxford 8 cell, ISU-ILCC 251 cell (parser đã sửa 11/11), Severson (raw `.mat` đọc được bằng h5py), NASA 4 cell (giấy phép chưa rõ, không dùng). |
| Môi trường | `.venv-bev` + `requirements.v3.lock.txt`: 126 test pass (từ 08/12). |

**Đang dở hoặc sai:**

- `v2/tbox` bị sửa dở ngày 11/11 (W1.2 rev.6): `verify_subsets.py` báo 2 lỗi, `v2/tools/hash_baseline.py --verify` báo lệch 17 file, `v2/TASK_STATUS.md` chưa cập nhật. Trạng thái dở này **đã nằm trong commit mốc**, nên không hoàn nguyên bằng git được; chỉ sửa tới.
- Chưa có báo cáo tuần 03/11 và 10/11. Các báo cáo 14/10, 20/10, 28/10 ghi "chưa nộp". Chưa có phản hồi nào của giảng viên trong repo.
- Chưa có nhãn độc lập hay người chấm thứ hai ở bất kỳ bộ đánh giá nào.
- Chưa có lớp LLM, chưa có báo cáo cuối kỳ.

**Số liệu không được trích ở bất kỳ đâu:** 54/54, 52/54, 48/48, 0,875 (như accuracy); "D1↔D2 đổi EOL 2/6 cell"; "EOL 4/4"; ablation 0/24 và 0/66; "116 test"; mọi số ISU ghi trước 11/11 (median RPT 17, fade 51,05%); số NASA; "mapping validated".

**Số liệu dùng được (đã chạy lại):** Severson, 39 cell chạm EOL: đổi mẫu số SoH làm lệch EOL trung vị 2 chu kỳ, tối đa 35; ngưỡng EOL 0,85 so với 0,80 lệch trung vị 26 chu kỳ. ISU: 251 cell, RPT 2–80, median 19, fade C/5 median 52,79%. Oxford: 8 cell, 519 dòng characterization; SoC audit lệch median 3,34–11,31 điểm %.

---

## 3. Môi trường và lệnh

### 3.1 Python

| Việc | Interpreter |
|---|---|
| v2, v3, paper | `D:\Project_3\.venv-bev\Scripts\python.exe` (Python 3.13) |
| Tái lập BTO, v1 | `D:\Project_3\.venv-bto\Scripts\python.exe` (Python 3.12; thiếu jsonschema) |

Tạo lại venv: `python -m venv .venv-bev`, rồi cài theo `research/bess_evidence_validation/requirements.v3.lock.txt`.

### 3.2 Bẫy của sandbox (đã gặp, đã có cách xử lý)

- `pip` chỉ chạy khi đặt `TMP`, `TEMP`, `TMPDIR` = `D:\Project_3\.tmp` và thêm `--no-cache-dir --only-binary :all:`. Thiếu một trong hai thì báo "No usable temporary directory" hoặc treo.
- Python của venv **không ghi được** ra ngoài `D:\Project_3\.tmp` và chính venv. Script cần ghi file kết quả vào repo thì chạy bằng `python` hệ thống, hoặc cho ghi vào `.tmp` rồi chép bằng bash.
- `find` trên toàn `D:\Project_3` rất chậm (`external/` 1,4 GB, file `.mat` 1,9 GB). Dùng `git status`, `git diff`, Glob, Grep.
- Script dữ liệu đọc biến `BEV_DATA_ROOT`; đặt bằng `D:\Project_3`.

### 3.3 Lệnh kiểm chứng (chạy từ `research/bess_evidence_validation`)

Đặt `TMP=TEMP=TMPDIR=D:\Project_3\.tmp` trước; thiếu thì 5 test RDF/SHACL của v1 lỗi "No usable temporary directory".

```bash
python -m unittest discover -s tests -p "test_*.py"       # 31
python -m unittest discover -s v2/tests -p "test_*.py"    # 52
python -m unittest discover -s v3/tests -p "test_*.py"    # 43
python v2/tbox/verify_imports.py      # Failures: 0
python v2/tbox/verify_mapping.py      # Failures: 0
python v2/tbox/verify_subsets.py      # Failures: 0 (A0 xong 12/11)
python v3/tbox/verify_v3_subset.py    # Failures: 0
python v3/tbox/verify_mapping_v3.py   # Failures: 0
python v3/shapes/verify_shapes_v3.py  # Failures: 0
python v3/cq/verify_cq_v3.py          # Failures: 0
python v2/tools/hash_baseline.py --verify   # changed=0 (A0 xong 12/11)
python run_all.py                     # tái lập MVP v1: validation, benchmark, ablation, RDF
python tools/run_e1.py                # E1 trên bộ A3, kiểm hash freeze r4
python tools/run_cq.py                # câu hỏi năng lực 21/22 và thời gian chạy
```

---

## 4. Quy tắc bắt buộc

1. **Không gửi, nộp hay liên hệ giảng viên thay owner.** Báo cáo chỉ lưu vào `bao_cao/BTO/`.
2. **Không đọc file chứa API key hoặc credential.**
3. **Chỉ đọc:** `external/` (upstream BTO, dataset thô), `research/bto_reproduction/` (baseline đã chốt), mọi file dữ liệu thô. Không sửa upstream để ép kết quả khớp.
4. **`v2/` có hash baseline.** Trước và sau khi sửa phải chạy `hash_baseline.py --verify`; chỉ cập nhật baseline có chủ đích và ghi lý do.
5. **Nhãn đánh giá không bao giờ sinh từ output của engine hay từ công thức của rule.** Nhãn phải được viết và commit trước lần chạy đánh giá.
6. **Không tinh chỉnh ngưỡng sau khi xem kết quả** trên tập test. Mọi sửa sau freeze là phiên bản mới, báo cáo cả hai.
7. **Từ ngữ:** không viết "validated", "approved", "đã duyệt", "đã kiểm chứng độc lập" khi chưa có người làm việc đó. Review do AI làm phải ghi "AI-assisted; no human review".
8. **Không suy diễn** cell → module/pack/BESS; không tự điền dữ liệu, đơn vị, nguồn còn thiếu; Ah không tự đổi sang kWh; ngưỡng phải có nguồn hoặc là tham số quét.
9. **Commit chỉ khi owner yêu cầu.** Không push. Kết thúc commit message bằng dòng `Co-Authored-By` theo hướng dẫn của phiên.
10. **Web:** không đưa tên, email, đường dẫn máy, tên dự án vào truy vấn; không tải file về máy khi owner chưa đồng ý; không tạo tài khoản.
11. **Không thêm tầng quản trị.** Không tạo gate mới, phiên bản v4, hay file `DEC-*` mới. Quyết định ghi một dòng có ngày vào `STATUS.md`. Đây là điều chỉnh có chủ đích: trước 11/11 dự án có hơn 20 file quyết định và ba phiên bản song song trong khi đầu ra chính đứng yên.
12. **Không mở rộng phạm vi:** không EMS/MPC, digital twin, dự báo SoH/RUL, Stardog SL, đào thêm Hình 10 của BTO, RQ3.2 (SoC), email SNL, NASA, CIRPASS, de la Vega.

---

## 5. Ngân sách và thứ tự ưu tiên

Từ 12/11 đến 31/12 có 7 tuần, tức 70–105 giờ. Nhánh A cần khoảng 56 giờ (không LLM) theo ước lượng dưới đây; nhánh B tối đa 25–35 giờ. Các con số giờ là ước lượng, chưa đo.

Khi thiếu giờ, cắt theo thứ tự: (1) LLM (A6), (2) người chấm thứ hai của nhánh A, (3) giảm bộ ca từ 40 xuống 30, (4) toàn bộ việc nhánh B trước 31/12. **Không cắt:** A1 (báo cáo tuần), A3 (nhãn độc lập), A4 (E1), A7 (báo cáo cuối), A8 (chạy lại sạch).

---

## 6. Nhánh A — môn học (hạn 31/12)

Sản phẩm cuối theo scope 07/10: (1) baseline BTO và báo cáo sai khác, (2) ontology/profile mở rộng tối thiểu và mapping, (3) bộ quy tắc/SHACL có ca thử, (4) bộ đánh giá có oracle riêng, (5) demo xem hồ sơ và lý do, (6) báo cáo kết quả và hướng dẫn tái lập. Mục 1–3 và một phần 5 đã có ở v1.

### A0. Ổn định `v2/tbox` — 2–4 giờ — hạn 17/11

- Hỏi owner: phiên công cụ khác sửa `v2/tbox` chiều 11/11 đã dừng chưa. Chưa có câu trả lời thì không đụng.
- Lỗi: `v2/tbox/verify_subsets.py:187-189` và `:252-254` so `restrictionSemantics` trong `subset_manifest.json` với giá trị tính lại từ graph; phía sinh là `v2/tbox/build_subsets.py:301` và `:414` (`restriction_stats`). Hai bên lệch sau rev.6 (subset BDO đã lên 2210 triple/118 restriction). Xác định bên nào cũ rồi sửa đúng bên đó.
- Xong khi: ba verifier `v2/tbox` đều `Failures: 0`; 52 test v2 pass; baseline hash được cập nhật có chủ đích (xem `hash_baseline.py --help`) và `--verify` báo 0 lệch; `v2/TASK_STATUS.md` ghi rev.6 với số thật.

### A1. Báo cáo tuần — 2 giờ cho bản gộp, 1 giờ mỗi tuần sau đó

- Mẫu: `bao_cao/BTO/MAU_BAO_CAO_TUAN.md`. Lưu `bao_cao/BTO/2026-11-17_bao_cao_tuan.md`, rồi 24/11, 01/12, 08/12, 15/12, 22/12, 29/12 và tổng kết 31/12.
- Bản 17/11 gộp kỳ 28/10–17/11, nói thật: MVP v1; v2 dở; v3 bị rút tuyên bố sau review; lỗi parse ISU; khởi tạo git; chưa nộp báo cáo nào. Không biến kế hoạch thành kết quả.
- Ba câu hỏi cho giảng viên (đã treo từ 28/10, thêm một câu về phạm vi):
  1. Có chấp nhận tái lập BTO ở mức đối chiếu chức năng, giữ riêng gap Hình 10 và Stardog SL không?
  2. Phạm vi "bằng chứng đo cấp cell + hồ sơ pack BYD chỉ ở mức công bố" có đủ cho đề tài BESS không?
  3. Lớp LLM có bắt buộc không, và thầy có thể duyệt bộ quy tắc cùng một phần nhãn (15 ca) không?
- Xong khi: file tồn tại, mọi con số trong đó có lệnh hoặc file dẫn chứng. **Owner tự gửi.**

### A2. Chốt phạm vi môn học — 2–3 giờ — hạn 17/11

- Cập nhật `README.md` gốc (hiện còn trỏ kế hoạch 07/10) thành bản đồ đúng: sản phẩm môn học = engine v1 + phần v2 đã xong; v3 = một chương "use case mở rộng cấp cell"; LLM = có điều kiện.
- Xong khi: README gốc và `STATUS.md` khớp nhau, và phạm vi này được nêu trong báo cáo 17/11.

### A3. Bộ ca đánh giá có nhãn độc lập — 14–20 giờ — freeze 01/12

Đây là việc quan trọng nhất của nhánh A. Hiện có 8 bundle + 1 holdout, nhãn do tác giả tự viết.

- **Giao thức trước, dữ liệu sau:** cập nhật `protocol/benchmark_protocol.md` với rubric gán nhãn (người chấm thấy gì, bộ nhãn, cách xử lý bất đồng) và bảng "toán tử đột biến → finding kỳ vọng". Commit file này trước khi tạo ca.
- **Thành phần mục tiêu 40 bundle** (tối thiểu 30):
  - khoảng 10 ca từ nguồn thật: claim datasheet A123 (12 claim đã tìm thấy) và claim Lecu-gold đối chiếu với đo Severson; claim Kokam thứ cấp đối chiếu Oxford; hồ sơ BYD HVS (chỉ công bố). Danh sách và locator: `plan/paper/reports/R4_real_claims.md`.
  - khoảng 30 ca đột biến có kiểm soát trên 6 họ lỗi: thiếu trường; sai kiểu/đơn vị; gán sai cấp cell/pack; nhầm công bố/đo; khác điều kiện (kỳ vọng `not_comparable`); mâu thuẫn thật cùng ngữ cảnh. Phải có ca hợp lệ đối chứng và ca tại biên ngưỡng.
- Công cụ sẵn có: `tools/build_cases.py` (chỉ ghi input), `tools/mutate_cases.py` (chỉ ghi input), `tools/audit_cases.py` (leakage). Nhãn viết tay vào `cases/*/labels/`.
- **Chia dev/test theo họ bundle gốc**: các biến thể đột biến của cùng một bundle không nằm ở hai tập.
- **Người chấm thứ hai:** 15 ca, chấm theo rubric, không xem output engine. Báo tỷ lệ đồng thuận và κ. Nếu owner không tìm được người trước 28/11: ghi rõ "nhãn một tác giả" là giới hạn, không gọi là validated.
- **Freeze 01/12:** manifest hash input + nhãn + code (theo dạng `bench/freeze_2026-10-28.json`), commit riêng.
- Xong khi: ≥30 bundle; commit nhãn có trước commit kết quả; audit leakage báo 0; rubric tồn tại.

### A4. Thí nghiệm E1 — 4–6 giờ — hạn 08/12

- Chạy B0 (SHACL cấu trúc), B0P, B1, B2, B3 và ablation bỏ R04/R05/R06 trên tập test đã freeze (`run_all.py`, `tools/run_structural_baseline.py`).
- Báo precision/recall/F1 theo họ lỗi, số lần nhầm `not_comparable` thành `inconsistent`, số lần kết luận `consistent` khi thiếu bằng chứng; khoảng tin cậy bootstrap theo bundle.
- Báo cả khi B3 không tốt hơn đối chứng. Kết quả cũ trên 4 bundle test chỉ nêu là "kết quả fixture giai đoạn MVP".
- Xong khi: bảng kết quả + run manifest + phân tích lỗi (`report/ERROR_ANALYSIS.md` cập nhật).

### A5. Demo — 2–3 giờ — hạn 08/12

- CLI đã có (`run.py`, `demo/alpha.md`). Cần một kịch bản một lệnh: mở một hồ sơ → chạy kiểm tra → in finding kèm rule ID, locator bằng chứng, lý do.
- Xong khi: kịch bản chạy được trên venv sạch và có trong hướng dẫn tái lập.

### A6. LLM hỏi đáp — tuỳ chọn, 6–10 giờ — quyết định 24/11

- Mặc định **bỏ**, trừ khi giảng viên yêu cầu (scope 07/10 cho phép bỏ E2 trước tiên).
- Nếu làm: LLM chỉ diễn đạt output JSON của validator và chọn trong các mẫu truy vấn cố định; 20–30 câu hỏi; so (a) LLM đọc bundle thô với (b) LLM đọc output validator; đo độ đúng, khẳng định không có căn cứ, từ chối đúng. Một model ID cố định, cache phản hồi, owner đặt trần chi phí và tự cấp khoá API.

### A7. Báo cáo cuối kỳ — 12–16 giờ — bản thảo 22/12

- Khung: `report/OUTLINE.md`, `report/MVP_REPORT.md`. Chương: tái lập BTO (từ `research/bto_reproduction/GHI_CHEP_GIAI_DOAN.md`, `GAPS.md`); mô hình claim/evidence; quy tắc và CQ; bộ đánh giá; kết quả E1; use case mở rộng cấp cell (chỉ dùng số ở mục 2 "dùng được"); giới hạn; hướng dẫn tái lập.
- Hỏi owner định dạng nộp (Markdown, docx hay PDF). Script dựng docx cũ nằm ở gốc (`report_build.py`, `report_professional.py`).
- Xong khi: mọi con số trong báo cáo có lệnh tái lập hoặc file kết quả đi kèm.

### A8. Chạy lại sạch và đóng gói — 3–4 giờ — 29/12

- Venv mới từ hai lock file → 124+ test, toàn bộ verifier, `run_all.py`, kịch bản demo.
- Gói nộp: code, ca đánh giá, kết quả, báo cáo, manifest hash. Không kèm dữ liệu thô lớn; ghi URL + SHA-256.

---

## 7. Nhánh B — paper (≤ 1/3 giờ trước 31/12)

Thiết kế, thí nghiệm E0–E8, cổng G1–G7 và danh sách code phải bỏ: `plan/paper/PAPER_PLAN_2026-11-11.md`. Căn cứ: `plan/paper/reports/` (R1–R4 nghiên cứu, C1–C2 phản biện). **G1 đã đạt ngày 11/11.**

### B1. Chuẩn bị tới cổng G2 — ≤ 12 giờ — hạn 15/12

- **Đọc toàn văn hai bài chặn đường** khi owner cung cấp PDF: Lecu et al. 2026 (Batteries 12(8)) và Preger et al. 2026 (doi:10.1115/1.4071224). Cập nhật bảng phán quyết trong `reports/R1_lecu_positioning.md`. Dừng nhánh B nếu Lecu đã có comparability + abstention cho kết luận claim–đo, hoặc Preger đã phủ nhiều trục trên nhiều dataset.
- **Bảng nguồn cho tập định nghĩa hợp lệ:** `plan/paper/admissible_sources.csv` gồm trục, mức, nguồn (DOI/URL), loại nguồn. Ba nhóm trục: định nghĩa (mẫu số SoH, chu kỳ tham chiếu, ngưỡng EOL, dung lượng hay năng lượng), điều kiện đo (rate RPT, nhiệt độ), ước lượng (nội suy, độ phân giải). Mỗi mức cần ≥2 nguồn độc lập.
- **Bảng nhóm→điều kiện của ISU-ILCC** (C-rate, DoD cho 63 nhóm) từ bài mô tả dataset. Báo cáo C2 nêu arXiv 2307.08382 làm nguồn; **chưa kiểm**.
- **Bộ đọc Severson từ raw** có kiểm SHA-256, thay phụ thuộc vào `v3_spike/out/cells_summary.csv`.
- Cổng G2: ≥2 nguồn cho ≥70% mức, và owner có một chuyên gia pin đồng ý đọc và ký tập định nghĩa. Không có chuyên gia trước 31/01/2027 thì hạ xuống Data in Brief hoặc báo cáo kỹ thuật.

### B2. Bản nháp pre-registration — ≤ 8 giờ — 16–31/12, chỉ làm khi nhánh A đúng tiến độ

- `plan/paper/PREREG_DRAFT.md`: giả thuyết, tập định nghĩa, thước đo (khoảng EOL không phụ thuộc dung sai, đường flip–tolerance), cluster bootstrap (63 nhóm ISU, policy Severson, không gộp dataset), ngưỡng materiality của cổng G4, dataset xác nhận (Mendeley Samsung INR18650-25R, chưa tải).
- Không chạy phân tích xác nhận trước khi freeze.

### 2027 (tóm tắt; chi tiết ở PAPER_PLAN)

| Tháng | Việc | Cổng |
|---|---|---|
| 01 | Viết engine tham số hoá tối giản (viết mới, không refactor `v3/rules`); E2/E3 trên dữ liệu dev | G4, G4b |
| 02 | Freeze; E4 trên dataset xác nhận | G5 |
| 03 | Case study claim thật nếu có người chấm thứ hai; gói tái lập; viết | G6 |
| 04 | Hoàn thiện, nộp | G7 |

Phần dùng chung được với nhánh A: bảng claim thật có locator, bộ đọc dữ liệu có SHA. Phần pre-registration và dataset xác nhận giữ riêng cho paper.

---

## 8. Lịch gộp theo tuần

| Kỳ | Nhánh A | Nhánh B | Báo cáo |
|---|---|---|---|
| 12–17/11 | A0, A1 (bản gộp), A2 | — | 17/11 |
| 18–24/11 | A3: giao thức, rubric, ca nguồn thật | B1: bảng nguồn (≤4 giờ) | 24/11; quyết định A6 |
| 25/11–01/12 | A3: ca đột biến, chia tập, người chấm thứ hai, **freeze** | — | 01/12 |
| 02–08/12 | A4, A5 (A6 nếu chọn) | B1: bảng điều kiện ISU, bộ đọc Severson (≤8 giờ) | 08/12 |
| 09–15/12 | Phân tích lỗi, ablation, **khoá tính năng** | Cổng G2 | 15/12 |
| 16–22/12 | A7 bản thảo | B2 (≤8 giờ, nếu A đúng hạn) | 22/12 |
| 23–29/12 | A8, sửa lỗi, tập demo | — | 29/12 |
| 30–31/12 | Buffer, gói cuối | Cổng G3: giờ paper ≤ 1/3 | 31/12 tổng kết |

---

## 9. Checklist (đánh dấu khi xong, ghi ngày)

**Nhánh A**
- [x] A0 `v2/tbox` ổn định, verifier 0 lỗi, baseline hash cập nhật (12/11)
- [ ] A1 báo cáo gộp 17/11 đã viết
- [x] A2 README gốc và phạm vi môn học đã chốt (12/11; chưa nêu trong báo cáo vì owner bỏ qua báo cáo tuần)
- [x] A3a giao thức + rubric đã commit (12/11)
- [x] A3b ca nguồn thật (12/11; 10 bundle R-001..R-010)
- [x] A3c ca đột biến, chia dev/test (12/11; 32 bundle, chia theo họ nguồn, rò rỉ A3 = 0)
- [x] A3d người chấm thứ hai (hoặc ghi giới hạn) — 19/11 owner quyết định không tìm người chấm thứ hai; giới hạn "nhãn một người gán, có công cụ AI hỗ trợ" ghi trong báo cáo; gói chấm `tools/rater2.py` giữ lại nếu sau này có người
- [x] A3e freeze (12/11, sớm hơn 01/12; `bench/freeze_2026-11-12_a3_r2.json`)
- [x] A4 E1 chạy xong, có bảng kết quả (12/11; `report/ERROR_ANALYSIS.md` mục A)
- [x] A5 demo một lệnh (12/11; `python demo.py`)
- [ ] A6 quyết định LLM (làm / bỏ) đã ghi
- [x] A7 bản thảo báo cáo cuối (13/11; `report/FINAL_REPORT_DRAFT.md` → docx bằng `report/build_docx.py`; AI viết, chưa người đọc); 08/12 viết lại: thêm công trình liên quan, tài liệu tham khảo, hình, kết quả câu hỏi năng lực và thời gian chạy
- [ ] A8 chạy lại sạch + gói nộp — bản chạy thử xong 15/11 (clone mới + 2 venv mới từ lock: 29/52/43 test, 7 verifier 0 lỗi, hash v2 0 lệch, `run_all.py`/`run_e1.py`/demo chạy được, kết quả trùng; gói `tools/build_submission.py` giải nén ra chạy lại trùng). Còn lần chạy cuối 29/12 sau khi báo cáo được người đọc
- [ ] Báo cáo tuần: 24/11 · 01/12 · 08/12 · 15/12 · 22/12 · 29/12 · 31/12

**Nhánh B**
- [x] G1 git, lock, sửa parse ISU (11/11)
- [x] B1a đọc toàn văn Lecu và Preger, cập nhật phán quyết (Preger 12/11, R1 §7; Lecu 14/11, R1 §8: tiêu chí dừng kích hoạt một nửa — Lecu đã có comparability claim↔đo, nên case study E6 trên A123 không còn là đóng góp; phần đa dataset còn mở; owner quyết)
- [x] B1b `admissible_sources.csv` (14/11; 59 dòng nguồn; 15/11: 18/28 = 64% (đếm chặt chỉ toàn văn/file trên máy: 14/28 = 50%), **chưa đạt 70% của G2**; đếm bằng `plan/paper/data/count_admissible.py`)
- [x] B1c bảng nhóm→điều kiện ISU (13/11; `plan/paper/data/isu_group_conditions.csv` từ README_V2.0 Phụ lục A1, 63 nhóm)
- [x] B1d bộ đọc Severson từ raw có SHA (14/11; `plan/paper/explore/severson_axes.py extract`; batch 1, 2 và 2018-02-20 = 131 cell, khớp `cells_summary.csv` trên 26.904 điểm; **batch 3 tải thiếu, chờ owner tải lại**)
- [ ] G2 có chuyên gia pin
- [x] B2 bản nháp pre-registration (14/11, sớm hơn lịch vì nhánh A đang trước tiến độ; `plan/paper/PREREG_DRAFT.md`; NHÁP, AI viết, còn các mục [MỞ])

---

## 10. Việc chỉ owner làm được

| Việc | Hạn | Chặn việc nào |
|---|---|---|
| Xác nhận phiên sửa `v2/tbox` ngày 11/11 đã dừng | ngay | A0 |
| Gửi báo cáo 17/11 và ba câu hỏi cho giảng viên | 17/11 | A2, A6 |
| Xác nhận phạm vi hai nhánh ở mục 1 | 17/11 | toàn bộ |
| Tìm người chấm thứ hai (15 ca, khoảng 3–4 giờ của họ) | 28/11 | A3d |
| Tải PDF toàn văn Lecu 2026 và Preger 2026, đặt vào `plan/paper/sources/` | 24/11 | B1a |
| Tìm một chuyên gia pin cho nhánh paper | 15/12 (muộn nhất 31/01) | G2 |
| Quyết định định dạng báo cáo cuối và có làm LLM không | 24/11 | A6, A7 |
| Cho phép hoặc từ chối tải dataset xác nhận | 01/2027 | E4 |
| Tải lại batch 3 Severson (`2018-04-12_batchdata_updated_struct_errorcorrect.mat`, file trên máy thiếu khoảng 408 MB) | 01/2027 | bộ 124 cell |
| Quyết định giữ hay bỏ case study E6 sau khi Lecu đã công bố kết luận tương tự (R1 §8) | 15/12 | B2 freeze |

---

## 11. Rủi ro chính

| Rủi ro | Dấu hiệu | Xử lý |
|---|---|---|
| Giảng viên không đồng ý phạm vi cell + pack công bố | Phản hồi sau báo cáo 17/11 | Giảm tuyên bố BESS, ghi rõ giới hạn; không dựng dữ liệu pack giả |
| Trượt lại vào làm thủ tục | Số file kế hoạch/quyết định tăng, checklist mục 9 không đổi | Quy tắc 11; mỗi phiên phải đánh dấu được ít nhất một ô |
| Nhãn lại bị vòng tròn | Nhãn được sửa sau khi chạy engine | Quy tắc 5; kiểm thứ tự commit |
| Nhánh paper ăn giờ môn học | Giờ nhánh B vượt 1/3 trong một tuần | Dừng nhánh B tới 01/01 |
| Tài liệu trạng thái lại lệch thực tế | Con số trong STATUS không có lệnh dẫn chứng | Mỗi con số mới phải kèm lệnh hoặc file |
| Bài tương đương xuất hiện trước | Tìm thấy khi đọc Lecu/Preger hoặc arXiv | Tiêu chí dừng trong PAPER_PLAN mục 6 |

---

## 12. Bảng tra nhanh

| Cần | Ở đâu |
|---|---|
| Trạng thái tổng | `STATUS.md` |
| Phạm vi môn học gốc | `ke_hoach/SCOPE_VA_PLAN_PROJECT3_2026-10-07.md` |
| Engine v1, quy tắc, CQ | `research/bess_evidence_validation/src/bev/`, `protocol/rule_register.csv`, `protocol/cq_register.csv` |
| Ca và nhãn v1 | `research/bess_evidence_validation/cases/{dev,test,holdout}/` |
| Kết quả MVP | `research/bess_evidence_validation/results/SUMMARY.md` (thư mục `results/` không được git theo dõi) |
| Review đã rút tuyên bố v3 | `research/bess_evidence_validation/v3/reviews/INDEPENDENT_REVIEW_2026-11-01.md` |
| Kế hoạch paper và 6 báo cáo | `research/bess_evidence_validation/plan/paper/` |
| Tái lập BTO | `research/bto_reproduction/README.md`, `GHI_CHEP_GIAI_DOAN.md`, `GAPS.md` |
| Báo cáo tuần và mẫu | `bao_cao/BTO/` |
| Dữ liệu thô | `external/data_src/`, `research/bess_evidence_validation/v2/data/severson/raw/` |
