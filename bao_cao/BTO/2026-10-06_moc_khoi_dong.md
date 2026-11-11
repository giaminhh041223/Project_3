# Mốc khởi động hướng Battery Testing Ontology - 06/10/2026

Đây là ghi nhận công việc kiểm tra tài liệu trong phiên hôm nay, không phải tuyên bố sinh viên đã hoàn thành các việc này trong 7 ngày trước.

## Đã có bằng chứng

- Đã đọc PDF BTO 16 trang, xem bảng 11 CQ, sơ đồ ontology và ảnh truy vấn Hình 9-11.
- Đã xác nhận GitHub công khai schema, cá thể mẫu, schema-and-individuals và các ontology dependencies; ghi commit và hashes một số file vào tài liệu kế hoạch.
- Đã đối chiếu README với imports hiện tại và phát hiện khác biệt phiên bản cần xử lý khi tái lập.
- Đã kiểm tra tĩnh TTL cá thể và ghi nhận các numerical values dạng chuỗi, timestamp bị comment và dataset link cần xác minh.
- Đã lập kế hoạch tới 31/12, CQ mở rộng đề xuất, thiết kế đánh giá và mẫu báo cáo tuần.
- Công cụ đã xác nhận tạo lịch báo cáo 7 ngày/lần, lần đầu 13/10/2026 lúc 19:00 giờ Việt Nam và tổng kết 31/12/2026 lúc 19:00.

## Chưa hoàn thành/chưa đủ bằng chứng

- Chưa nạp BTO/import closure vào triplestore, chưa chạy reasoner hoặc queries tái lập.
- Chưa chạy lại OOPS/FOOPS; điểm 100% là của bài gốc.
- Chưa tải/xác minh các file ở Zenodo: trong phiên này endpoint trả 403.
- Chưa có ontology extension, shapes, validator, benchmark hay thí nghiệm LLM triển khai.
- Chưa có xác nhận giảng viên duyệt tên đề tài, CQ mới hay quy tắc nghiệp vụ.

## Việc ưu tiên trước báo cáo 13/10

1. Chốt scope với thầy: một use case high-voltage separator test, mức tái lập và phần mở rộng.
2. Lập ma trận 11 CQ gốc, xác định trường dữ liệu và truy vấn cần cho 8 CQ trong scope.
3. Khóa phiên bản ontology/imports, thiết lập môi trường và thử truy vấn mẫu đầu tiên.

Không suy rằng đã reproduce thành công chỉ từ việc tải được TTL hoặc đọc được kết quả trong ảnh bài báo.
