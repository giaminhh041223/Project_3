# Học liệu BTO và BattINFO

Mở **BAI_GIANG_BTO_BATTINFO.html** bằng Edge/Chrome để đọc: có mục lục, tìm từ khóa (Enter), caption gốc và chức năng phóng to hình. Mở **GALLERY_HINH_BANG.html** để xem 32 hình và 5 bảng riêng. Giữ nguyên cấu trúc thư mục khi giải nén ZIP.

## Nội dung

- Mục 1: bài BTO của Del Nostro và cộng sự; toàn bộ mục 1–8, tiểu mục, 13 hình và Bảng 1.
- Mục 2: bài Clark 2022 làm nền BattINFO; toàn bộ 7 section, 10 hình, 4 bảng; bài Dechent 2024 là ứng dụng, có 7 hình và S1–S2.
- Mục 3: so sánh, nhận xét bằng chứng, hạn chế, ví dụ tích hợp, bài tập và định hướng đánh giá nghiên cứu.

Trong `output/` có PDF bài giảng và atlas 37 trang (mỗi trang một hình/bảng nguồn). Công thức Nernst/Butler–Volmer được typeset lại trong lời giảng, tách với hình gốc. Markdown là bản có thể chỉnh sửa. `analysis/` có ba chương nguồn, introduction/synthesis, manifest và ghi chú QA; `assets/` có ảnh và 5 CSV trích văn bản bảng; `sources/` có ba PDF gốc và văn bản trích toàn trang; `tools/` có scripts xây dựng/kiểm tra.

## Nguồn và giới hạn

- BTO: DOI https://doi.org/10.1016/j.compind.2024.104203 ; nguồn PDF 16 trang tại workspace. Bài mang CC BY-NC-ND 4.0, khác license ontology/code. Hình/bảng giữ nội dung gốc cho học tập; không dịch chữ trong ảnh.
- Clark: DOI https://doi.org/10.1002/aenm.202102702 ; publisher PDF từ DTU https://backend.orbit.dtu.dk/ws/files/265250203/aenm.202102702.pdf ; PDF 28 trang có 2 trang bìa. Bài ghi Creative Commons Attribution; bản PDF không chỉ rõ số phiên bản license.
- Dechent: arXiv https://arxiv.org/abs/2410.23303v1 ; bản v1 ngày 16/10/2024, 15 trang, record arXiv liên kết CC BY 4.0.

**Chưa thu nhận được Supporting Information riêng của Clark:** các route Wiley đã thử trả HTTP 403. Main text có dẫn Tables S1–S5, nhưng các bảng ấy chưa được trích hay phân tích toàn văn. Không nhầm với hai hình S1–S2 của Dechent đã có và đã được phân tích. Cả ba bản chính đã được đọc đầy đủ; hình/bảng đánh số trong ba bản chính được kiểm kê đầy đủ.

Ảnh trích được render 360 dpi; độ nét vốn có của screenshot raster không tăng thêm thông tin chỉ vì render lớn hơn. Một số bảng CSV giữ ô gộp trống sau dòng đầu và viết exponent bằng text: dùng ảnh/PDF nguồn khi cần kiểm tra biểu thức chính xác. BTO Fig.9–11 chứa bảng kết quả raster, được giữ nguyên ảnh và đọc phân tích; không tạo CSV bằng OCR thiếu chắc chắn.

## Cách kiểm tra nguồn

`analysis/asset_inventory.json` ghi source hash, trang, vùng crop, caption, kích thước và hash ảnh. Các đường dẫn nguồn ban đầu là đường dẫn máy lúc thu nhận; `packaged_path` cho biết bản sao trong gói ZIP. Caption tiếng Anh gốc nằm trong gallery và các tệp caption. Các ví dụ/bảng phân tích của bài giảng được phân biệt với dữ liệu công bố.

Kiểm tra cấu trúc, font, liên kết, các trang render và logic số liệu phục vụ QA học liệu. Chúng không xác nhận full reproduction BTO, physical truth của phép đo, tương thích mọi ontology release, hay learner mastery. Task này không chỉnh sửa baseline query/dataset của dự án tái lập.

## Tái xây dựng

Scripts dùng Python có PyMuPDF, Pillow, Markdown, BeautifulSoup, ReportLab, matplotlib, fontTools và Playwright, cùng các font Segoe UI của Windows. `build_lecture.py` có đường dẫn nguồn workspace ban đầu; nếu dùng trên máy khác, cập nhật đường dẫn và nguồn font phù hợp. HTML/Markdown/PDF đã xuất không cần Python để đọc. `verify_and_preview.py` tạo ảnh QA, kiểm tra links/hash và chức năng HTML; các ảnh QA không được đóng vào gói học liệu để tránh làm nặng.

Ngày biên soạn 09/10/2026. Nội dung chính phản ánh các phiên bản bài đã ghi, không trình bày repository/model/standard của giai đoạn bài như hiện trạng mới nhất.
