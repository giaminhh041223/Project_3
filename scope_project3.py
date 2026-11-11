from pathlib import Path
p=Path('D:/Project_3/report_build.py')
s=p.read_text(encoding='utf-8')
replacements={
'Kế hoạch đến ngày 30 tháng 6 năm 2027':'Project 3  •  Hoàn thiện ngày 31 tháng 12 năm 2026',
' Giai đoạn ĐATN đến 30/6/2027 sẽ tập trung vào kiểm chứng có chọn lọc và đánh giá sâu hơn.':'',
"p('RQ3 dành cho ĐATN: Có thể chỉ kiểm chứng một phần quan hệ để đạt mức chất lượng gần kiểm chứng toàn bộ với chi phí thấp hơn không?')":"p('RQ3: Mức thay đổi về chất lượng khi thêm kiểm chứng có tương xứng với token, chi phí và độ trễ bổ sung không?')",
' Trong ĐATN, chỉ mở rộng kiểm chứng có chọn lọc nếu thực nghiệm ban đầu cho thấy chi phí kiểm chứng là vấn đề đáng giải quyết.':' Phạm vi môn học tập trung vào kiểm chứng đơn giản và phân tích tác động; chưa đặt mục tiêu phát triển chính sách kiểm chứng có chọn lọc.',
'Khi phát triển tiếp ĐATN, tập từng dùng để phân tích lỗi phải được xem là dữ liệu phát triển; giữ một phần dev chưa xem cho đánh giá cuối.':'Các mẫu dùng để phân tích lỗi và điều chỉnh phương pháp phải tách khỏi tập kiểm thử cuối; giữ tập này chưa xem đến khi khóa cấu hình.',
'B3 cộng kiểm chứng nội dung. ĐATN so sánh kiểm chứng toàn bộ với chọn lọc.':'B3 cộng kiểm chứng nội dung; đo chất lượng và chi phí bổ sung so với B3.',
'Kế hoạch đề xuất 12–15 giờ mỗi tuần cho Project 3 và 15–20 giờ mỗi tuần trong giai đoạn thực nghiệm ĐATN; cần điều chỉnh theo lịch học.':'Kế hoạch đề xuất 12–15 giờ mỗi tuần cho Project 3; cần điều chỉnh theo lịch học.',
'Các tuần dự phòng tháng 2 và tháng 6 sẽ điều chỉnh theo lịch nghỉ, thi và bảo vệ chính thức.':'Tuần cuối tháng 12 dành để sửa theo góp ý, kiểm tra và đóng gói. Tháng 1/2027 dành cho buổi báo cáo theo lịch môn học, không bố trí thêm nghiên cứu bắt buộc.',
'Nếu chi phí cao: cache kết quả, giảm cấu hình phụ và ưu tiên kiểm chứng chọn lọc.':'Nếu chi phí cao: cache kết quả, giới hạn quy mô graph và giảm cấu hình phụ, đồng thời ghi rõ phạm vi thực nghiệm.',
"p('ĐATN không nhất thiết phải thêm nhiều tính năng. Chọn một hướng mở rộng chính dựa trên kết quả Project 3; ưu tiên kiểm chứng có chọn lọc. Mở rộng tiếng Việt hoặc multi-agent chỉ thực hiện khi có dữ liệu, thời gian và sự thống nhất với thầy.')":"p('Sản phẩm cuối môn gồm mã nguồn chạy được, hướng dẫn tái lập, cấu hình và danh sách ID dữ liệu, kết quả đối chứng, phân tích lỗi, demo, báo cáo và slide. Hoàn thiện toàn bộ trong 28–31/12/2026; lịch trình bày tháng 1/2027 chờ thông báo của giảng viên.')",
'mốc Project 3 cuối tháng 12 và kế hoạch nối tiếp đến tháng 6.':'hoàn thiện Project 3 trong tuần cuối tháng 12/2026 để báo cáo tháng 1/2027.',
'Project 3 cần mức tái lập hay cải tiến nào? ĐATN có thể tập trung kiểm chứng chọn lọc và thực nghiệm chất lượng–chi phí không?':'Project 3 cần mức tái lập hay cải tiến nào? Phạm vi kiểm chứng bằng chứng và thực nghiệm chất lượng–chi phí đã phù hợp với yêu cầu môn học chưa?',
'graph QA và selective verification':'graph QA và đánh giá độ tin cậy',
'quy định kế thừa Project 3 sang ĐATN và chu kỳ báo cáo tiến độ':'tiêu chí chấm Project 3 và chu kỳ báo cáo tiến độ',
'Đến tháng 12 em hoàn thành Project 3 với pipeline và đánh giá ban đầu; đến tháng 6 em muốn phát triển cơ chế kiểm chứng có chọn lọc để cân bằng chất lượng và chi phí.':'Em đặt mốc hoàn thiện toàn bộ pipeline, thực nghiệm, báo cáo và slide trong tuần cuối tháng 12/2026, sẵn sàng báo cáo môn học vào tháng 1/2027.',
'hướng mở rộng ĐATN;':'tiêu chí hoàn thành môn học;',
"page('10 Tiến độ":"page('8 Tiến độ",
"page('11 Các nội":"page('9 Các nội",
"page('12 Nguồn":"page('10 Nguồn",
"d.core_properties.subject='Project 3 và kế hoạch ĐATN đến tháng 6 năm 2027'":"d.core_properties.subject='Báo cáo môn Project 3 hoàn thiện tháng 12 năm 2026'",
}
for a,b in replacements.items():
 assert a in s,a
 s=s.replace(a,b)
a=s.index("('28/02/2027'")
b=s.index(")],[3.2,7,6.8])",a)+2
s=s[:a]+"('Tháng 1/2027','Trình bày và demo theo lịch báo cáo môn học.','Tài liệu và sản phẩm đã hoàn thiện trước 31/12/2026.')]"+s[b:]
a=s.index("('Báo cáo P3 theo lịch tháng 1;")
b=s.index(" page(title)",a)
s=s[:a]+"]\nassert len(weeks)==15\nfor block,(start,end,title) in enumerate([(1,8,'6 Kế hoạch tuần xây dựng nền tảng'),(9,15,'7 Kế hoạch tuần thực nghiệm và hoàn thiện')]):\n"+s[b:]
s=s.replace('tuần cuối chỉ đến 30/6/2027','tuần cuối chỉ đến 31/12/2026')
s=s.replace('date(2027,6,30)','date(2026,12,31)')
s=s.replace(' Đầu tháng 1 chuẩn bị báo cáo.','')
assert 'ĐATN' not in s
assert 'tháng 6' not in s
p.write_text(s,encoding='utf-8')
