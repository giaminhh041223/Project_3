# Kiểm tra học liệu cuối

Ngày 09/10/2026. Bản cuối có 78 trang bài giảng, 37 trang atlas. Ba mục chính đúng yêu cầu: BTO; BattINFO với Clark 2022 làm nền và Dechent 2024 làm ứng dụng; phân tích và nhận xét chung.

## Phạm vi kiểm tra

- Kiểm tra liên kết ảnh: đủ 37 vật chứng nguồn trong Markdown/HTML, gồm 32 hình và 5 bảng. Ba ảnh công thức typeset là nội dung bổ sung, không gộp vào số hình nguồn.
- Hash các bản PDF nguồn trong gói khớp manifest. SHA-256 BTO cũng khớp nguồn của expected T04; số dòng Hình 9/10/11 trong expected hiện có là 3/8/6.
- 101 liên kết mục lục HTML không có anchor hỏng; PDF có 102 bookmark. Gallery có đủ 37 vật chứng và 5 CSV.
- HTML desktop/mobile được render bằng Chromium. Không có ảnh hỏng hoặc lỗi JavaScript; modal mở, tăng zoom và đóng hoạt động.
- Chữ tiếng Việt và các ký hiệu khoa học trong nội dung đều có glyph ở cả bốn font style Segoe UI. Font Arial ở bản thử thiếu một số superscript/subscript; bản cuối đã thay font và render lại.
- Kiểm tra bbox text không phát hiện nội dung vượt khổ trang. Render mọi trang thành contact sheets; xem thêm nguyên trang có bảng dài, công thức, mục lục, benchmark, graph và trang cuối.
- Đối chiếu độc lập số liệu Hình 6 Dechent: đủ 12 giá trị, chênh lệch +33/+17 điểm phần trăm và các tỷ lệ suy ra khớp số làm tròn. Không gán count nguyên từ tỷ lệ làm tròn.
- Đối chiếu protocol Hình 7 và các phép tính C-rate/retention. Ví dụ giả định và nguồn thực được phân biệt.
- Kiểm tra nguồn/bảng CSV: năm bảng nguồn đơn trang; giữ các ô gộp và dòng lặp trong nguyên bản. CSV phục vụ đọc văn bản, ảnh nguồn là căn cứ khi cần kiểm tra typography và exponent.

## Giới hạn

Supporting Information riêng Clark chưa tải được do HTTP 403 ở Wiley. Các Tables S1–S5 được ghi đúng trạng thái chưa tiếp cận; không có bảng giả thay thế. Hai hình S1–S2 Dechent nằm trong PDF đã được trích và phân tích.

Task phân tích và tạo học liệu không thực hiện full reproduction Stardog, không đo lại pin, không chứng nhận mọi ontology release tương thích hoặc tính đúng của mọi số đo. Các kiểm tra artifact không thay thế peer review khoa học hay kiểm tra mức hiểu của người học.

Chi tiết máy đọc nằm ở `BUILD_VERIFICATION.json` và `final_qa/verification.json`. Các ảnh QA được giữ trong workspace, không cần đóng vào gói đọc để tránh làm nặng.
