# Bộ báo cáo BTO và BattINFO ngày 28/10/2026

Mở **index.html** để tới báo cáo, lời thuyết trình, gallery và demo. Mọi tài nguyên đọc và mô phỏng đã tính sẵn chạy offline bằng Edge/Chrome. Bản trình bày live 19 slide được cung cấp trong chat Codex, tổng nhịp trình bày dự kiến 20 phút. `slides.json` giữ nội dung/lời nói/thời gian từng slide.

## Tệp dùng trong buổi báo cáo

- `output/LOI_THUYET_TRINH_20_PHUT.pdf`: lời nói theo từng slide và timeline 00:00-20:00.
- `demo/index.html`: mô phỏng 3D tổng hợp. Có xoay/zoom, timeline, play/pause, 4 kịch bản, 3 chế độ, bảng metrics và bằng chứng của từng rack.
- `GALLERY_HINH_GOC.html`: 23 hình và 5 bảng gốc, bấm phóng to, có caption/trang/DOI và link tới PDF nguồn.
- `output/ATLAS_HINH_GOC_HAI_BAI.pdf`: một hình/bảng mỗi trang, 28 trang.
- `BAO_CAO_CHI_TIET.html` và `output/BAO_CAO_PHAN_TICH_TOAN_VAN.pdf`: đọc toàn văn, phản biện, tái lập và hướng phát triển.

## Phạm vi đọc và tái lập

Đã đọc toàn văn BTO 16 trang và Clark 28 trang PDF, trong đó 26 trang bài chính, một bìa DTU và một quảng cáo. Đủ 13 hình/1 bảng BTO và 10 hình/4 bảng Clark. SI riêng của Clark chưa thu nhận; không nói đã phân tích Tables S1-S5. Ba công thức gốc Clark được trích thêm, không tính thành hình/bảng đánh số.

`SOURCE_MANIFEST.json` ghi nguồn, tọa độ crop và hash 28 hình/bảng. Cả 28 ảnh khớp pixel với lần render mới của PDF. Các công thức có manifest riêng ở `audit/battinfo/equations/manifest.json`. Ảnh giữ nguyên nội dung và tỷ lệ. Lời giảng tiếng Việt và mô hình 3D là nội dung của dự án.

Replay BTO mới lưu tại `audit/bto/baseline_replay_20261028`: Hình 9 trả 3 dòng/khớp 3 trên 3 expected; Hình 10 trả 9 dòng/khớp 7 trên 8; Hình 11 trả 6 dòng/khớp 6 trên 6. Dùng RDFLib/RDFS strict literals, không phải tái lập đầy đủ Stardog SL, engine/import closure của tác giả hoặc toàn bộ CQ.

`audit/bto` và `audit/battinfo` giữ phân tích theo section, kiểm kê hình/bảng, page coverage và 56 claims có phân loại bằng chứng. Pilot Oxford là lớp metadata nhỏ tham chiếu thuật ngữ, không phải ontology BESS hay instance model EMMO đầy đủ. Phát biểu chưa rõ RatedCapacity/T/physical Cell ID được giữ unknown.

## Phạm vi demo và kết quả chính

Dữ liệu giả lập: 4 rack, 24 giờ, 96 bước. Ba nhánh dùng cùng quy hoạch động trên 41 trạng thái SoC, cùng objective và interlock plant. Nhánh RDF thực sự tạo graph và chạy SPARQL; các quy tắc đổi đơn vị/validation là code ứng dụng. Không nạp full OWL closure.

Rule-base chuẩn hóa và ontology cho cùng lịch ở cả bốn kịch bản. Với khác đơn vị, raw chưa cấp 24,854 kWh, hai nhánh mạnh cùng chưa cấp 0,130 kWh. Với sai đối tượng/quá hạn, raw có 68 yêu cầu bị interlock chặn; vi phạm vật lý sau interlock bằng 0 cho mọi nhánh. Kết quả này mô tả fixture, chưa xác nhận lợi ích hoặc an toàn BESS thực.

Demo có 10 model tests, gồm hai bài toán optimizer tính tay, và 21 UI checks; logs/denominators/giới hạn trong thư mục demo. `demo/README.md` hướng dẫn chạy lại bằng Python và rdflib. Hiển thị trong trình duyệt đọc kết quả Python tính trước; đổi chế độ không gọi solver live hoặc một dịch vụ bên ngoài.

## Tái tạo tài liệu

`build_documents.py` tái tạo ba PDF và các trang đọc từ Markdown/slides/manifest. Cần Python với ReportLab, PyMuPDF, Pillow, Markdown, BeautifulSoup và Segoe UI trong Windows. `prepare_sources.py` là script đối chiếu original workspace của lần làm này; trong gói chuyển máy dùng PDF gốc + manifest để kiểm lại crop, không cần chạy script này để đọc báo cáo.

Lệnh replay BTO trong bản phân tích dùng môi trường và dữ liệu đầy đủ ở `D:\Project_3`; gói báo cáo mang kết quả replay và nguồn PDF. Demo có snapshot thuật ngữ riêng đủ để chạy độc lập. Hướng nghiên cứu đề xuất là lớp assertion/context/evidence và benchmark với oracle độc lập, đối chứng JSON chuẩn hóa và cùng bộ điều độ.

## Nguồn chính

Del Nostro et al., *Battery testing ontology*, Computers in Industry 164 (2025), 104203. DOI: https://doi.org/10.1016/j.compind.2024.104203. PDF ghi CC BY-NC-ND 4.0, khác license ontology/code.

Clark et al., *Toward a Unified Description of Battery Data*, Advanced Energy Materials 12 (2022), 2102702. DOI: https://doi.org/10.1002/aenm.202102702. Publisher PDF qua DTU, ghi Creative Commons Attribution. Các snapshot ontology có license/version/commit/hash riêng trong demo/source_terms.json và header nguồn.
