# Gói baseline BTO và pilot Oxford — 28/10/2026

Gói nội bộ cho Project 3, giữ nguồn và các giới hạn. Hai luồng đã chạy: baseline BTO đối chiếu chức năng; pilot metadata một record Oxford. Đây không phải tái lập đầy đủ Stardog SL, ontology BESS hoàn chỉnh hoặc chứng nhận vật lý.

## Bắt đầu

Sau giải nén, mở PowerShell tại thư mục có `PACKAGE_MANIFEST.json`. Cần Python 3.12 phù hợp với lock. Nếu chưa có môi trường, dùng Python đã cài để tạo `.venv-bto`, rồi cài dependency (bước cài cần mạng hoặc wheel cache; gói không kèm runtime):

```powershell
python -m venv .venv-bto
& '.venv-bto\Scripts\python.exe' -m pip install -r 'research\bto_reproduction\requirements.lock.txt'
```

Kiểm tính toàn vẹn và pilot (không gọi mạng sau khi dependencies đã cài):

```powershell
& '.venv-bto\Scripts\python.exe' -X utf8 'research\bto_reproduction\verify_stage_package.py'
& '.venv-bto\Scripts\python.exe' -X utf8 'research\bto_reproduction\pilot\verify_pilot.py' --out 'pilot_replay_output'
& '.venv-bto\Scripts\python.exe' -X utf8 'research\bto_reproduction\replay_saved_baseline.py'
```

Kết quả mong đợi: package hashes pass; pilot 139 triple/6 query rows/3 negative checks bị từ chối; 49 đường dẫn imports chứa 47 nội dung khác nhau, một import chưa giải quyết và ba IRI mismatches được báo rõ. Đọc report chỉ là kiểm tra artefact, không phải tất cả inference đã chạy lại.

Replay một baseline nhanh, không sửa output lịch sử (đường dẫn output phải chưa tồn tại):

```powershell
& '.venv-bto\Scripts\python.exe' -X utf8 'research\bto_reproduction\replay_saved_baseline.py' --run --dataset combined --mode rdfs_strict_literals --out 'baseline_replay_new'
```

Mong đợi Hình 9/10/11: dòng trả về 3/9/6, khớp expected 3/3, 7/8, 6/6 theo chính sách hiển thị T09; `11_image` cũng 6/6. Thêm `--dataset combined+t08_closure` để replay với tập imports đã biết chưa đầy đủ. `--mode owl_rl` với imports có thể mất khoảng 44 phút theo lần chạy trước; không chạy mặc định và không bảo đảm cùng latency trên máy khác.

`snapshot_scan.py` gốc cần repo Git và refs lịch sử, không được coi chạy được từ gói không có `.git`. Gói cung cấp `replay_saved_baseline.py` thay thế cho việc replay một cấu hình local đã pin. Catalog Protégé và source có trong gói, nhưng jar/app HermiT không đóng kèm; xem hướng dẫn HermiT và giữ bản nguyên trạng/typed overlay riêng.

## Nguồn, licence và giới hạn

- BTO ontology: commit c4bcc82580861e18d08a6e3bebe893caf4c8c314, baseline B bytes khớp 95934b3; CC BY 4.0 theo README upstream. Paper BTO đi kèm giữ nguyên bytes và quyền riêng của bài, không đồng nhất với licence ontology.
- EMMO, domain-battery/electrochemistry: repo/commit/path/hash trong T08 manifest và pilot term_sources.json; giữ nguyên source headers/attribution. Import set không tác giả-xác-nhận, không đổi http/https để ép khớp.
- Oxford: DOI https://doi.org/10.5287/bodleian:KO2kdmYGg ; licence ODbL 1.0/DbCL 1.0 theo README gốc. Trích thêm Christoph R. Birkl, *Diagnosis and Prognosis of Degradation in Lithium-Ion Batteries*, Oxford 2017. Mẫu MAT 72.593 bytes, một lượt sạc/xả; tệp characterization chính không có trong gói.
- BYD: bản PDF công khai dùng làm tham chiếu nội bộ; không thấy giấy phép open-data/reuse trong tài liệu, không coi gói này là cấp phép tái phân phối công khai tài liệu nhà sản xuất.
- Không chứa credentials, Git history, môi trường Python hoặc jar nhà cung cấp. Không gửi gói ra ngoài tự động.

Một record có 5 số đọc MAT và 1 phát biểu study capacity từ README. Cell/serial chưa biết; metadata trỏ tới lớp ontology không phải instance model EMMO đầy đủ. `q` không làm capacity/SoH; `T` và RatedCapacity chưa chốt. Không nối Oxford vào pack BYD. Các ca lỗi pilot là synthetic trên graph copy; chưa là benchmark, validator hoặc metric học thuật.

Lưu manifest/package hash trước khi chạy các script ghi output; dùng `--out` riêng để bảo toàn artefact gốc trong gói. Báo cáo mới: `bao_cao/BTO/2026-10-28_bao_cao_tuan.md`; ghi chép T13–T16 trong `research/bto_reproduction/GHI_CHEP_GIAI_DOAN.md`.
