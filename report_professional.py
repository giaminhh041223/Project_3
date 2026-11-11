from pathlib import Path
base=Path('D:/Project_3/report_build.py').read_text(encoding='utf-8')
exec(base[:base.index("p('BÁO CÁO")])
sec.left_margin=Cm(2.5); sec.right_margin=Cm(2); sec.top_margin=Cm(2);sec.bottom_margin=Cm(2)
sec.footer_distance=Cm(0.9)
d.styles['Normal'].font.size=Pt(12)
d.styles['Normal'].paragraph_format.line_spacing=1.10
d.styles['Normal'].paragraph_format.alignment=WD_ALIGN_PARAGRAPH.JUSTIFY
d.styles['Normal'].paragraph_format.space_after=Pt(6)
d.styles['Heading 1'].font.size=Pt(15)
d.styles['Heading 2'].font.size=Pt(12)
for name in ['Heading 1','Heading 2']:
 d.styles[name].paragraph_format.space_before=Pt(9)
 d.styles[name].paragraph_format.space_after=Pt(5)
d.styles['Title'].font.size=Pt(18)
d.styles['Subtitle'].font.size=Pt(14)
for style in d.styles:
 for elem in list(style.element.iter(qn('w:spacing'))):
  if elem.getparent().tag==qn('w:rPr'): elem.getparent().remove(elem)
foot.text='';foot.alignment=WD_ALIGN_PARAGRAPH.CENTER
r=foot.add_run('Project 3  |  ');r.font.size=Pt(9)
f=OxmlElement('w:fldSimple');f.set(qn('w:instr'),'PAGE');foot._p.append(f)
oldtable=table
def table(headers,rows,widths):
 t=oldtable(headers,rows,widths)
 for row in t.rows:
  for cell in row.cells:
   for para in cell.paragraphs:
    para.alignment=WD_ALIGN_PARAGRAPH.LEFT
    for run in para.runs:run.font.size=Pt(10.5)
 return t
def caption(s):
 z=p(s);z.paragraph_format.space_after=Pt(4)
 z.paragraph_format.keep_with_next=True
 for r in z.runs:r.italic=True;r.font.size=Pt(10)
def lead(s):
 z=p(s);z.runs[0].bold=True

p('BÁO CÁO ĐỀ XUẤT NGHIÊN CỨU','Title')
p('Học phần Project 3','Subtitle')
lead('Hỏi đáp đa bước sử dụng mô hình ngôn ngữ lớn và đồ thị tri thức có kiểm chứng bằng chứng')
p('Evidence-Verified Knowledge Graphs for Multi-Hop Question Answering with Large Language Models')
p('Sinh viên: ........................................     MSSV: ........................................\nGiảng viên hướng dẫn: .................................................................................\nChuyên ngành: DSAI     |     Hình thức thực hiện: Cá nhân')
p('Ngày cập nhật: 22/9/2026\nMốc hoàn thiện sản phẩm: 31/12/2026\nThời gian báo cáo môn học dự kiến: Tháng 1/2027')
h('Tóm tắt đề xuất')
p('Em đề xuất khảo sát việc sử dụng đồ thị tri thức có liên kết tới đoạn nguồn để hỗ trợ LLM trả lời câu hỏi cần kết hợp nhiều bằng chứng. Trọng tâm nghiên cứu là kiểm tra các quan hệ được trích xuất trước khi đưa vào ngữ cảnh sinh đáp án, đồng thời đo lợi ích và tổn thất do bước kiểm tra gây ra. Đề tài sử dụng dữ liệu HotpotQA, mô hình có sẵn qua API hoặc cloud và các đối chứng được chạy trong cùng thiết lập.')
p('Sản phẩm cuối môn gồm quy trình xử lý chạy được, mã đánh giá, kết quả so sánh, phân tích lỗi, giao diện minh họa và báo cáo. Mục tiêu là rút ra kết luận có căn cứ về độ chính xác, chất lượng bằng chứng và chi phí; không giả định trước phương pháp đề xuất luôn tốt hơn. Em xin thầy thống nhất phạm vi và yêu cầu thực nghiệm trước khi triển khai.')
h('Cấu trúc báo cáo')
p('1  Động lực và cơ sở nghiên cứu\n2  Mục tiêu và phát biểu bài toán\n3  Phương pháp và thiết kế đồ thị\n4  Cơ chế kiểm chứng bằng chứng\n5  Thiết kế thực nghiệm\n6  Chỉ số đánh giá và phân tích kết quả\n7  Tính khả thi và quản lý rủi ro\n8  Kế hoạch nghiên cứu và học tập theo tuần\n9  Tiến độ hiện tại và nội dung trao đổi với giảng viên\n10  Tài liệu tham khảo')

page('1 Động lực và cơ sở nghiên cứu')
h('1 1 Vấn đề cần giải quyết')
p('Trong hỏi đáp đa bước, đáp án có thể phụ thuộc vào thông tin nằm ở nhiều đoạn văn. Ví dụ, để xác định nơi sinh của tác giả một tác phẩm, hệ thống phải tìm đúng tác giả rồi kết nối tới thông tin tiểu sử. Truy xuất một đoạn có nội dung gần câu hỏi chưa bảo đảm thu thập đủ chuỗi bằng chứng. HotpotQA cung cấp câu hỏi và nhãn bằng chứng hỗ trợ cho việc nghiên cứu dạng bài toán này [1].')
p('Đồ thị tri thức cho phép biểu diễn thực thể và quan hệ một cách tường minh. Tuy nhiên, các cạnh trích xuất bằng LLM có thể sai thực thể, đảo chiều quan hệ hoặc làm mất phủ định và điều kiện thời gian. Một cạnh có mã nguồn hợp lệ chưa chắc được nội dung nguồn chứng minh. Động lực của đề tài là khảo sát ảnh hưởng của việc kiểm chứng cạnh tới toàn bộ quá trình hỏi đáp.')
h('1 2 Các hướng nghiên cứu có thể kế thừa')
caption('Bảng 1  Đối chiếu các công trình liên quan')
table(['Công trình','Nội dung chính','Kế thừa và giới hạn'],[
('KG²RAG [2]','Dùng quan hệ KG để mở rộng và tổ chức các đoạn truy xuất.','Nguồn gần bài toán nhất; kế thừa cách nối bằng chứng. Cần khảo sát riêng bước kiểm chứng quan hệ.'),
('HippoRAG [3]','Kết hợp LLM, KG và Personalized PageRank cho truy xuất.','Tham khảo liên kết tri thức; không mặc định dùng toàn bộ kiến trúc hoặc kết quả công bố làm baseline.'),
('GraphRAG [4]','Lập chỉ mục đồ thị và tóm tắt cộng đồng cho tổng hợp theo câu hỏi.','Tham khảo biểu diễn tri thức; tổng hợp toàn cục khác thiết lập multi-hop QA của đề tài.'),
('ALCE [6]','Đánh giá câu trả lời có trích dẫn theo độ đúng và chất lượng dẫn nguồn.','Kế thừa nguyên tắc kiểm tra nguồn hỗ trợ phát biểu; không gọi metric tùy biến là điểm ALCE chính thức.'),
('Self-RAG [7]','Học truy xuất và tự đánh giá bằng reflection tokens.','Cho thấy kiểm tra đầu ra đã có tiền lệ; chỉ tham khảo tư tưởng, không tái lập huấn luyện trong phạm vi môn.')],[2.7,6.3,7.5])
h('1 3 Định vị đóng góp')
p('Đóng góp dự kiến là thiết kế và đánh giá một bước kiểm chứng quan hệ có nguồn trong hệ hỏi đáp dùng KG, với các thí nghiệm loại bỏ thành phần để xác định nguyên nhân thay đổi chất lượng. Đây là hướng cần kiểm tra thêm qua tổng quan tài liệu; chưa đủ căn cứ tuyên bố thuật toán hoàn toàn mới. Phần mềm tái sử dụng và phần tự triển khai sẽ được ghi rõ trong báo cáo.')

page('2 Mục tiêu và phát biểu bài toán')
h('2 1 Mục tiêu và câu hỏi nghiên cứu')
p('Mục tiêu tổng quát là xác định trong điều kiện nào đồ thị có kiểm chứng cải thiện việc trả lời và dẫn chứng, đồng thời nhận diện khi kiểm chứng gây mất thông tin hoặc tăng chi phí không tương xứng.')
p('RQ1: Với cùng tài liệu ứng viên và mô hình sinh, truy xuất có đồ thị thay đổi độ chính xác và khả năng tìm đủ bằng chứng so với truy xuất văn bản như thế nào?\nRQ2: Kiểm tra cấu trúc và kiểm chứng nội dung có tác động riêng ra sao, đặc biệt đối với lỗi giữ cạnh sai và loại cạnh đúng?\nRQ3: Lợi ích về chất lượng có tương xứng với token, số lượt gọi và độ trễ bổ sung hay không?')
h('2 2 Đầu vào và đầu ra')
p('Đầu vào là câu hỏi q và tập đoạn văn ứng viên D = {d₁, …, dₙ}. Trong thiết lập ban đầu, D là tập đoạn văn distractor do HotpotQA cung cấp; hệ thống phải chọn bằng chứng mà không biết nhãn chuẩn. Đầu ra gồm đáp án ngắn a, danh sách mã câu bằng chứng E và giải thích ngắn gắn với E. Trường hợp thiếu bằng chứng được ghi nhận rõ.')
p('Đồ thị trung gian G = (V, R) gồm thực thể V và tập phát biểu quan hệ R. Một phát biểu lưu chủ thể, tên quan hệ, đối tượng, nguồn và điều kiện liên quan. Nhãn đáp án và supporting facts chỉ được truy cập bởi bộ đánh giá, không dùng để tạo đồ thị hay chọn tài liệu cho hệ thống.')
h('2 3 Ví dụ minh họa giả định')
p('Câu hỏi: Tác giả của tác phẩm A sinh ở đâu? Nguồn d₁ cho biết A do B viết. Nguồn d₂ cho biết B sinh tại C. Đồ thị lưu A — được viết bởi → B — sinh tại → C, với mã nguồn tương ứng. Nếu d₂ chỉ nói B từng sống ở C, phát biểu “B sinh tại C” không được nguồn hỗ trợ và không nên dùng làm kết luận.')
h('2 4 Phạm vi và thuật ngữ')
caption('Bảng 2  Quy ước sử dụng trong báo cáo')
table(['Thuật ngữ','Ý nghĩa trong đề tài'],[
('Đồ thị bằng chứng','KG chứa các thực thể, quan hệ và liên kết về đoạn văn hoặc câu nguồn; không chỉ là đồ thị tương đồng giữa đoạn văn.'),
('Kiểm tra cấu trúc','Kiểm tra kiểu dữ liệu, trường bắt buộc, tham chiếu nguồn và ràng buộc; không xác nhận sự thật của phát biểu.'),
('Kiểm chứng nội dung','Đánh giá nguồn có hỗ trợ phát biểu quan hệ hay không; không chứng minh mọi thông tin trong nguồn đúng với thế giới.'),
('Đối chứng và ablation','Hệ so sánh và thí nghiệm bỏ từng thành phần để xác định phần nào gây ra thay đổi kết quả.')],[4.4,12.1])
p('Phạm vi bắt buộc gồm một bộ dữ liệu tiếng Anh, một mô hình sinh chính và một bộ kiểm chứng. Không huấn luyện LLM từ đầu, không xây graph toàn Wikipedia và không triển khai hệ đa tác tử tổng quát. Giao diện chỉ phục vụ minh họa và kiểm tra bằng chứng.')

page('3 Phương pháp và thiết kế đồ thị')
h('3 1 Quy trình xử lý tổng thể')
p('Hệ thống tách phần lập chỉ mục và phần trả lời. Các đoạn ứng viên được gắn mã nguồn, trích xuất quan hệ và lưu cache để tái sử dụng. Khi nhận câu hỏi, hệ thống truy xuất đoạn hạt giống, mở rộng bằng quan hệ trong graph, kiểm tra tập bằng chứng dự kiến dùng rồi sinh câu trả lời. Tất cả đối chứng cùng nhận một tập D; graph không được bổ sung tài liệu mà đối chứng văn bản không được phép tiếp cận.')
caption('Bảng 3  Các bước xử lý và đầu ra cần lưu')
table(['Bước','Thao tác','Đầu ra kiểm tra'],[
('1 Chuẩn bị','Giữ tiêu đề, ranh giới câu và mã câu; chuẩn hóa dữ liệu mà không thay đổi ý nghĩa.','Danh mục đoạn và câu nguồn.'),
('2 Trích xuất','LLM xuất quan hệ có cấu trúc và chỉ rõ câu hỗ trợ. Cho phép không trích xuất nếu thiếu căn cứ.','Danh sách phát biểu và lỗi định dạng.'),
('3 Chuẩn hóa','Gộp tên trùng rõ ràng; giữ nguyên các thực thể chưa chắc đồng nhất.','Ánh xạ tên và dấu vết hợp nhất.'),
('4 Truy xuất','Tìm đoạn hạt giống bằng truy xuất văn bản; tìm thực thể liên quan để mở rộng graph có giới hạn.','Danh sách đoạn/cạnh và điểm xếp hạng.'),
('5 Kiểm chứng','Kiểm tra cấu trúc rồi phân loại mức hỗ trợ từ nguồn theo mục 4.','Nhãn, câu bằng chứng và lý do ngắn.'),
('6 Sinh đáp án','Đưa đoạn gốc cùng các quan hệ được chấp nhận vào ngữ cảnh; yêu cầu đáp án và mã nguồn.','Đáp án, nguồn, thời gian và token.')],[2.7,8,5.8])
h('3 2 Lược đồ dữ liệu tối thiểu')
p('Một phát biểu có các trường: statement_id, subject, predicate, object, source_doc_id, source_sentence_ids, qualifiers và verification_status. Qualifiers lưu thời gian, phủ định hoặc phạm vi áp dụng nếu có. Thực thể có định danh ổn định và danh sách tên gọi. Nguồn luôn trỏ về văn bản gốc; không thay đoạn nguồn bằng bản diễn giải do LLM tạo.')
p('Nếu dùng RDF, mỗi phát biểu được biểu diễn thành một nút riêng để gắn provenance và trạng thái kiểm chứng. RDFLib xử lý đồ thị và truy vấn [8]; pySHACL có thể kiểm tra các shapes [9]. Quan hệ ngữ nghĩa và dữ liệu nguồn được tách khỏi cấu trúc điều phối chương trình.')
h('3 3 Lựa chọn thiết kế để kiểm soát phạm vi')
p('Ban đầu chỉ mở rộng tối đa hai bước từ thực thể liên quan và giới hạn số cạnh theo ngân sách ngữ cảnh; đây là cấu hình thử nghiệm cần chốt trên tập phát triển. Đoạn văn gốc vẫn được giữ để bảo toàn ngữ nghĩa. Tách lỗi trích xuất khỏi lỗi truy xuất; cache theo nội dung, phiên bản mô hình và prompt để tránh dùng lại kết quả không tương thích.')

page('4 Cơ chế kiểm chứng bằng chứng')
h('4 1 Kiểm tra cấu trúc')
p('Mọi cấu hình đều có bước phân tích cú pháp để chương trình chạy an toàn. Cấu hình kiểm tra cấu trúc bổ sung các ràng buộc ngữ nghĩa dữ liệu: phát biểu phải có chủ thể và đối tượng hợp lệ, mã nguồn tồn tại, danh sách câu không rỗng và kiểu trường nhất quán. Có thể diễn đạt bằng SHACL [5]. Việc vượt qua kiểm tra chỉ chứng minh dữ liệu thỏa điều kiện đã khai báo.')
h('4 2 Kiểm chứng nội dung từ nguồn')
p('Bộ kiểm chứng nhận một phát biểu và các câu nguồn được trích dẫn, kèm ngữ cảnh lân cận khi cần giải quyết đại từ. Nó không nhận đáp án chuẩn hoặc nhãn supporting facts. Kết quả phải có nhãn, mã câu dùng để quyết định và lý do ngắn. Không sử dụng kiến thức ngoài nguồn để tự hoàn thiện bằng chứng.')
caption('Bảng 4  Quy tắc quyết định dự kiến')
table(['Nhãn','Tiêu chí','Xử lý'],[
('Được hỗ trợ','Nguồn khẳng định quan hệ và đúng chủ thể, đối tượng, chiều quan hệ, điều kiện.','Giữ cạnh cùng nguồn trong tập bằng chứng.'),
('Bị bác bỏ','Nguồn trực tiếp phủ định hoặc nêu thông tin không tương thích trong cùng ngữ cảnh.','Không dùng cạnh để sinh đáp án; lưu lý do.'),
('Chưa đủ thông tin','Nguồn không nói đủ, tham chiếu mơ hồ hoặc thiếu điều kiện; không suy ra từ việc không nhắc đến.','Không dùng như một sự thật đã xác nhận; giữ đoạn gốc để hệ thống xử lý thiếu bằng chứng.')],[3.1,8,5.4])
h('4 3 Chính sách sử dụng kết quả')
p('Phiên bản đầu kiểm chứng toàn bộ cạnh trong tập bằng chứng dự kiến đưa vào ngữ cảnh. Chỉ cạnh được hỗ trợ được trình bày như quan hệ đã xác nhận. Khi graph bị đứt chuỗi, hệ thống vẫn có thể dùng các đoạn truy xuất gốc; cơ chế quay về này phải cố định giữa các cấu hình. Nếu không đủ thông tin, hệ thống có thể từ chối nhưng phải được đánh giá trên toàn bộ câu hỏi.')
p('Không triển khai vòng tự sửa không giới hạn. Với lỗi định dạng có thể cho phép một lần thử lại theo quy tắc chung; các phát biểu bị bác bỏ được ghi nhận thay vì liên tục yêu cầu LLM đổi đáp án. Cách này giúp giữ ngân sách và dễ phân tích lỗi.')
h('4 4 Đánh giá chính bộ kiểm chứng')
p('Trên mẫu quan hệ được gán nhãn thủ công, đo tỷ lệ giữ quan hệ sai và tỷ lệ loại quan hệ đúng. Kiểm tra riêng lỗi nhầm “không đủ thông tin” thành “bị bác bỏ”. Verifier có thể mắc lỗi tương quan với bộ trích xuất nếu dùng cùng LLM; vì vậy kết quả tự chấm không thay thế nhãn thủ công. Mô hình hoặc prompt sẽ được chọn trên tập phát triển trước khi khóa kiểm thử.')

page('5 Thiết kế thực nghiệm')
h('5 1 Dữ liệu và cách chia tập')
p('HotpotQA có nhãn đáp án và bằng chứng hỗ trợ ở mức câu, phù hợp để đo cả trả lời lẫn truy xuất [1]. Project 3 sử dụng thiết lập distractor: mỗi câu hỏi đi kèm tập đoạn ứng viên. Kết quả không được diễn giải thành năng lực tìm kiếm trên toàn Wikipedia.')
p('Dự kiến khảo sát 30–50 câu từ train, dùng một tập phát triển riêng khoảng 100–150 câu train để chỉnh prompt và tham số, sau đó đánh giá cố định trên 300–500 câu dev chưa sử dụng. Đây là quy mô dự kiến cần điều chỉnh sau khi đo chi phí. Lưu ID, seed và tỷ lệ câu hỏi bridge/comparison; kiểm tra gần trùng để giảm nguy cơ rò rỉ.')
h('5 2 Các hệ thống so sánh')
caption('Bảng 5  Thiết kế đối chứng và vai trò từng cấu hình')
table(['Mã','Cấu hình','Câu hỏi được kiểm tra'],[
('B1','Truy xuất văn bản và LLM; dùng kết hợp từ khóa và vector nếu triển khai được ổn định.','Mức nền khi chưa dùng graph.'),
('B2','Truy xuất kết hợp graph và đoạn văn; có kiểm tra cú pháp tối thiểu.','Đồ thị có giúp chọn bằng chứng tốt hơn không?'),
('B3','B2 cộng kiểm tra ràng buộc cấu trúc và tham chiếu nguồn.','Cấu trúc dữ liệu đóng góp bao nhiêu?'),
('P','B3 cộng kiểm chứng nội dung các quan hệ trước khi sinh đáp án.','Kiểm chứng nguồn có cải thiện chất lượng không?'),
('B0 tùy chọn','LLM trả lời trực tiếp, không truy xuất.','Khảo sát ảnh hưởng kiến thức sẵn có; không thay B1.')],[2,8.4,6.1])
h('5 3 Kiểm soát điều kiện so sánh')
p('Giữ cùng tập ứng viên, phiên bản mô hình sinh, prompt sinh đáp án, độ dài đầu ra và trần ngữ cảnh khi có thể. B2, B3 và P dùng chung đồ thị thô, cùng quy tắc truy xuất và thứ tự đoạn; chỉ thay thành phần cần kiểm tra. Ghi riêng token verifier và chi phí tạo graph. Không tuyên bố cùng ngân sách nếu P có thêm lượt gọi chưa được tính.')
p('Các ngưỡng và quy tắc quay về văn bản được chốt trên tập phát triển. Khi đã xem kết quả kiểm thử cuối, không dùng chính tập đó để điều chỉnh rồi báo lại như đánh giá độc lập. Nếu cần nghiên cứu lỗi sau kiểm thử, ghi rõ đây là phân tích hậu nghiệm.')
h('5 4 Quan hệ với mã nguồn kế thừa')
p('Ưu tiên triển khai một baseline lấy cảm hứng từ KG²RAG; chỉ gọi là tái lập KG²RAG khi đã bám sát cấu hình và giao thức tương ứng [2]. Dùng lại thư viện không đồng nghĩa với tái lập kết quả bài báo. Mọi khác biệt về mô hình, tập dữ liệu, schema và ngân sách đều phải được ghi lại.')

page('6 Chỉ số đánh giá và phân tích kết quả')
h('6 1 Đáp án và bằng chứng')
p('Chỉ số chính là answer F1, hỗ trợ bởi Exact Match theo mã đánh giá HotpotQA. Mỗi hệ thống phải xuất mã câu bằng chứng để tính supporting-fact precision, recall và F1. Với tập bằng chứng dự đoán E và tập chuẩn E*, precision là tỷ lệ phần tử đúng trong E; recall là tỷ lệ phần tử chuẩn tìm được; F1 là trung bình điều hòa của hai tỷ lệ. Trường hợp rỗng xử lý theo mã đánh giá thống nhất.')
p('Đánh giá bổ sung kiểm tra nguồn có thực sự hỗ trợ phát biểu trong câu trả lời. Theo định hướng của ALCE, độ đúng đáp án và chất lượng trích dẫn cần được phân biệt [6]. Một câu trả lời có mã nguồn hợp lệ vẫn có thể dẫn sai; ngược lại, một câu hỏi có thể có nhiều đoạn bằng chứng hợp lệ ngoài tập nhãn chuẩn.')
h('6 2 Đánh giá thủ công có kiểm soát')
p('Dự kiến lấy mẫu 100–150 quan hệ từ tập kiểm thử, phân tầng theo nhãn verifier và các trường hợp hệ thống đổi đáp án. Khi chấm, ẩn nhãn verifier và mã cấu hình để giảm thiên lệch. Xin một người đánh giá thứ hai kiểm tra ít nhất một phần mẫu; nếu không có, công bố giới hạn của việc chấm một người. Mẫu phân tầng dùng cho phân tích lỗi; muốn ước tính tỷ lệ chung phải lấy mẫu ngẫu nhiên hoặc dùng trọng số thích hợp.')
p('Báo cáo ma trận nhầm lẫn ba nhãn. Tỷ lệ giữ sai bằng số quan hệ không được hỗ trợ nhưng được giữ chia cho tổng quan hệ không được hỗ trợ trong mẫu tương ứng. Tỷ lệ loại nhầm bằng số quan hệ đúng bị loại chia cho tổng quan hệ đúng. Điểm này cho biết kiểm chứng có làm mất bằng chứng cần thiết hay không.')
h('6 3 Chi phí và độ tin cậy thống kê')
p('Ghi token vào/ra, số lượt gọi, thời gian tạo graph, độ trễ truy vấn trung vị và p95; tách lần chạy có cache và không cache. Chi phí tiền được tính theo đơn giá tại thời điểm chạy, lưu ngày và nhà cung cấp. Khi có từ chối, báo cáo độ bao phủ cùng điểm trên toàn bộ tập; không chỉ công bố độ đúng của những câu đã trả lời.')
p('Tính chênh lệch F1 trên cùng các câu hỏi, dùng paired bootstrap ở mức câu hỏi để ước lượng khoảng tin cậy 95%. Lặp một mẫu nhỏ nếu ngân sách cho phép để kiểm tra biến động của API. Khoảng tin cậy từ một lần chạy phản ánh biến động do chọn mẫu, không bao quát đầy đủ bất định của mô hình.')
h('6 4 Tiêu chí kết luận và sản phẩm')
p('Kết luận dựa trên chất lượng, mức lỗi và chi phí đồng thời. Nếu P không cải thiện B3, cần xác định do verifier, graph hay thiếu bằng chứng; không chọn bỏ những câu bất lợi. Sản phẩm thực nghiệm gồm bảng tổng hợp, biểu đồ chất lượng–chi phí, ablation B2/B3/P và ít nhất ba nhóm lỗi minh họa bằng trường hợp thực. Không đặt ngưỡng cải thiện chưa có cơ sở làm lời hứa của đề tài.')

page('7 Tính khả thi và quản lý rủi ro')
h('7 1 Nguồn lực và cách sử dụng')
p('Em thực hiện cá nhân và đã học LLM. Do máy cá nhân không phù hợp chạy mô hình lớn, phương án chính là API hoặc cloud; máy cá nhân phục vụ lập trình, lưu dữ liệu nhỏ và phân tích kết quả. Nhà cung cấp, mô hình và hạn mức sẽ được chọn sau khi thử trên một tập nhỏ, có sự góp ý của thầy. Không cần huấn luyện mô hình từ đầu.')
p('Khối lượng dự kiến là 12–15 giờ mỗi tuần, phân bổ cho đọc tài liệu, triển khai, kiểm tra đầu ra và viết báo cáo. Kế hoạch chưa thay thế lịch học thực tế. Dùng một mô hình sinh, một verifier và một bộ dữ liệu giúp hạn chế số tổ hợp thí nghiệm. Ngân sách được ước lượng từ pilot 20–30 câu, tính cả trích xuất, kiểm chứng, trả lời, chạy lại và cache.')
h('7 2 Rủi ro và phương án xử lý')
caption('Bảng 6  Các rủi ro cần theo dõi')
table(['Rủi ro','Dấu hiệu','Cách xử lý'],[
('Graph sai hoặc thiếu','Sai thực thể, mất phủ định; recall bằng chứng giảm.','Giữ đoạn gốc, kiểm tra mẫu trích xuất; không mở rộng schema quá sớm.'),
('Verifier quá nghiêm','Tỷ lệ loại cạnh đúng cao, chuỗi bằng chứng bị đứt.','Chỉnh trên tập phát triển; dùng nhãn chưa đủ thông tin đúng nghĩa; cố định fallback.'),
('API tốn chi phí hoặc lỗi','Nhiều lượt gọi lại, vượt trần token, gián đoạn dịch vụ.','Giới hạn retry và kích thước graph, lưu log/cache, chốt trần chi tiêu.'),
('Đánh giá thiên lệch','Dùng cùng LLM tự chấm hoặc chỉnh theo test.','Nhãn thủ công trên mẫu; khóa split và cấu hình trước kiểm thử.'),
('Chậm tiến độ','Cuối tháng 10 chưa có B1 và graph mẫu.','Cắt giao diện nâng cao, giảm cấu hình phụ; giữ B1/B2/P và đánh giá cốt lõi.')],[3.4,5.8,7.3])
h('7 3 Mốc kiểm soát và tiêu chí hoàn thành')
p('Cuối tháng 10: baseline và graph mẫu chạy xuyên suốt. Cuối tháng 11: phương pháp và quy tắc đánh giá được khóa. Giữa tháng 12: có kết quả chính và phân tích lỗi. Ngày 27/12: bản báo cáo, demo và slide hoàn chỉnh để góp ý. Từ 28 đến 31/12: kiểm tra tái lập, sửa và đóng gói. Tháng 1/2027: trình bày theo lịch môn học.')
p('Bộ bàn giao phải có mã nguồn, hướng dẫn chạy, cấu hình mô hình/prompt, ID dữ liệu và giấy phép, kết quả thô, bảng phân tích, báo cáo và slide. Không công bố khóa API; dữ liệu dẫn xuất chỉ chia sẻ trong phạm vi giấy phép. Thành công của môn học được đánh giá bằng tính đúng đắn và minh bạch của nghiên cứu, không chỉ bằng giao diện hoặc một mức điểm tăng.')

page('8 Kế hoạch nghiên cứu và học tập theo tuần')
p('Kế hoạch gồm 15 tuần từ 21/9 đến 31/12/2026, tính theo tuần bắt đầu thứ Hai; tuần cuối kết thúc vào thứ Năm 31/12. Đây là lịch đề xuất cho một người, sẽ điều chỉnh theo góp ý và lịch môn học. Viết báo cáo và lưu nhật ký thực nghiệm được thực hiện xuyên suốt.')
h('8 1 Giai đoạn nền tảng và xây dựng hệ thống')
caption('Bảng 7  Kế hoạch tuần 1 đến tuần 8')
table(['Tuần','Nghiên cứu và nội dung học','Sản phẩm và tiêu chí kiểm tra'],[
('T01\n21–27/9','Chốt đề cương với thầy. Ôn RAG, multi-hop QA; kiểm tra điều kiện API/cloud.','Đề cương cập nhật; danh sách quyết định cần chốt.'),
('T02\n28/9–4/10','Đọc HotpotQA, KG²RAG; khảo sát 30–50 câu. Học RDF và truy xuất nguồn.','Hai phiếu đọc; bảng khảo sát và schema nháp.'),
('T03\n5–11/10','Viết loader và mã EM/F1; lập split. Học cách kiểm tra rò rỉ dữ liệu.','ID/seed các tập; script đánh giá đúng trên ví dụ kiểm tra.'),
('T04\n12–18/10','Triển khai truy xuất văn bản. Học embedding, xếp hạng và recall.','B1 chạy trên tập phát triển; log token và độ trễ.'),
('T05\n19–25/10','Củng cố B1 bằng từ khóa và vector nếu phù hợp. Đọc sâu graph baseline.','Cấu hình B1 ổn định; bảng lựa chọn phần kế thừa.'),
('T06\n26/10–1/11','Trích xuất quan hệ có nguồn; học chuẩn hóa thực thể và SPARQL.','Graph mẫu chạy trước 31/10; nhật ký lỗi trích xuất.'),
('T07\n2–8/11','Nối graph với truy xuất; giữ đoạn gốc và giới hạn ngữ cảnh.','B2 chạy xuyên suốt; truy được nguồn của các cạnh.'),
('T08\n9–15/11','Học SHACL; bổ sung kiểm tra kiểu, trường và mã nguồn.','B3 cùng báo cáo quan hệ bị loại và nguyên nhân.')],[2.4,7.1,7])
h('Cách theo dõi tiến độ')
p('Mỗi tuần lưu sản phẩm kiểm tra thay vì chỉ ghi “đã nghiên cứu”. Phiếu đọc có bài toán, dữ liệu, phương pháp, đối chứng, hạn chế và phần có thể kế thừa. Nhật ký chạy có ngày, model, prompt, dữ liệu, token và kết quả. Cuối tuần đánh giá việc hoàn thành, việc chậm và điều chỉnh tuần tiếp theo.')

page('8 Kế hoạch nghiên cứu và học tập theo tuần tiếp')
h('8 2 Giai đoạn kiểm chứng và thực nghiệm')
caption('Bảng 8  Kế hoạch tuần 9 đến tuần 15')
table(['Tuần','Nghiên cứu và nội dung học','Sản phẩm và tiêu chí kiểm tra'],[
('T09\n16–22/11','Thiết kế verifier. Học entailment, phân biệt mâu thuẫn và thiếu thông tin.','Verifier ba nhãn, rubric gán nhãn và thử nghiệm nhỏ.'),
('T10\n23–29/11','Hiệu chỉnh trên tập phát triển; học ablation và bootstrap.','Khóa phương pháp, split, prompt và giao thức kiểm thử.'),
('T11\n30/11–6/12','Chạy B1 và B2 trên tập đã khóa. Kiểm tra log và lỗi vận hành.','Kết quả thô hợp lệ; báo cáo chi phí từng bước.'),
('T12\n7–13/12','Chạy B3 và P; gán nhãn mẫu quan hệ theo rubric.','Bảng chất lượng, dẫn chứng và lỗi verifier.'),
('T13\n14–20/12','Tổng hợp ablation; tính khoảng tin cậy và phân tích nhóm lỗi.','Bảng, biểu đồ và bản thảo kết quả; không chỉnh theo test.'),
('T14\n21–27/12','Hoàn thiện báo cáo, slide, demo và hướng dẫn chạy; tiếp nhận góp ý.','Bản hoàn chỉnh trước 27/12 để kiểm tra cuối.'),
('T15\n28–31/12','Sửa lỗi đã xác định, kiểm tra tái lập, đóng gói và sao lưu.','Toàn bộ sản phẩm sẵn sàng ngày 31/12/2026.')],[2.4,7.1,7])
h('8 3 Điều kiện điều chỉnh kế hoạch')
p('Nếu chưa có B1 và graph mẫu vào cuối tháng 10, cần báo thầy ngay để thu hẹp phạm vi. Nếu verifier chưa ổn vào cuối tháng 11, chọn cấu hình đơn giản có thể giải thích và ghi rõ hạn chế; không kéo dài phát triển làm mất thời gian kiểm thử. Quy mô dữ liệu được chốt sau pilot, không giảm tùy ý chỉ để giữ các câu có lợi cho phương pháp.')
p('Tuần cuối tháng 12 là khoảng dự phòng cho kiểm tra, sửa báo cáo và đóng gói, không đặt thêm tính năng nghiên cứu. Tháng 1/2027 chỉ chuẩn bị trình bày và xử lý yêu cầu môn học theo lịch được thông báo. Lịch gặp thầy đề xuất hai tuần một lần, có thể thay đổi theo sự thống nhất.')
h('Bộ tài liệu cuối kỳ')
p('Báo cáo giải thích bài toán, phần kế thừa và phần tự làm; mã nguồn kèm hướng dẫn; manifest mô hình và dữ liệu; kết quả thô; bộ hình/bảng; demo tái hiện một câu trả lời đúng, một trường hợp bị kiểm chứng loại bỏ và một lỗi còn tồn tại. Các ví dụ trình bày được gắn ID để thầy có thể kiểm tra lại.')

page('9 Tiến độ hiện tại và trao đổi với giảng viên')
h('9 1 Những việc đã chuẩn bị trong tuần 21 đến 27 tháng 9')
p('Cập nhật đến 22/9/2026: em đã xác định hướng hỏi đáp đa bước với KG có kiểm chứng, phạm vi cá nhân, mốc hoàn thiện 31/12 và phương án API/cloud. Bản đề xuất đã được xây dựng với bài toán, quy trình dự kiến, nguồn tham khảo và lịch tuần. Đã xác định các tài liệu khởi đầu để đọc sâu; chưa có kết quả tái lập hoặc đánh giá định lượng.')
p('Chưa có baseline, graph pipeline, nhãn kiểm duyệt hoặc số liệu thực nghiệm được xác nhận. Chưa chốt model, ngân sách và tài nguyên cloud. Việc hoàn thành đề cương không được xem là đã hoàn thành triển khai. Sau buổi trao đổi, em sẽ cập nhật phạm vi và các quyết định theo góp ý của thầy.')
h('9 2 Kế hoạch tuần sau từ 28 tháng 9 đến 4 tháng 10')
p('Dự kiến dành 4 giờ đọc HotpotQA và KG²RAG; 3 giờ khảo sát 30–50 câu train; 3 giờ thực hành RDF, quan hệ và provenance; 2–3 giờ thiết kế schema và cách chia tập; 1 giờ tổng hợp tiến độ. Đầu ra gồm hai phiếu đọc, bảng khảo sát câu hỏi, graph ví dụ nhỏ và schema có nguồn. Đọc tài liệu cần ghi cả hạn chế và phần không thể kế thừa nguyên trạng.')
h('9 3 Các quyết định cần thầy hỗ trợ')
caption('Bảng 9  Nội dung cần làm rõ trong buổi trao đổi')
table(['Vấn đề','Đề xuất và câu hỏi cần thống nhất'],[
('Phạm vi và chuẩn đánh giá','Mức triển khai, tái lập hoặc cải tiến nào đáp ứng Project 3? Bộ sản phẩm và tiêu chí đạt yêu cầu là gì?'),
('Đóng góp và tài liệu','Cơ chế kiểm chứng cạnh đã đủ trọng tâm chưa? Xin thầy gợi ý công trình gần nhất để tránh bỏ sót tiền lệ.'),
('Dữ liệu và đối chứng','Thống nhất HotpotQA distractor, tập kiểm thử nội bộ và B1/B2/B3/P. Có bắt buộc tiếng Việt hoặc miền ứng dụng không?'),
('Kiểm duyệt bằng chứng','Có thể nhờ người chấm thứ hai một phần mẫu không? Nếu không, cách đánh giá một người có được chấp nhận với giới hạn rõ ràng không?'),
('API hoặc cloud','Xin thầy đề xuất tài nguyên phòng lab, mô hình và hạn mức phù hợp; chưa chốt chi phí trước pilot.'),
('Lịch và hình thức nộp','Xác nhận mẫu báo cáo của trường, hạn nộp, lịch báo cáo tháng 1 và chu kỳ trao đổi tiến độ.')],[4.1,12.4])
p('Sau buổi gặp cần ghi lại tên đề tài, phạm vi, dữ liệu, baseline bắt buộc, tài nguyên và lịch trao đổi tiếp theo. Các nội dung chưa được thống nhất tiếp tục được đánh dấu là đề xuất, không ghi thành quyết định đã phê duyệt.')

page('10 Tài liệu tham khảo')
p('Danh mục được đối chiếu đến 22/9/2026. Trích dẫn trong nội dung dùng số thứ tự. Khi triển khai, các kho mã và mô hình sẽ được ghim phiên bản; mã hoặc dữ liệu kế thừa được ghi công và sử dụng theo giấy phép.')
refs=[
('[1] Z. Yang và cộng sự, “HotpotQA: A Dataset for Diverse, Explainable Multi-hop Question Answering,” EMNLP, 2018.','https://aclanthology.org/D18-1259/','Dữ liệu và mã đánh giá: https://hotpotqa.github.io/'),
('[2] X. Zhu, Y. Xie, Y. Liu, Y. Li và W. Hu, “Knowledge Graph-Guided Retrieval Augmented Generation,” NAACL, tr. 8912–8924, 2025.','https://aclanthology.org/2025.naacl-long.449/','DOI: 10.18653/v1/2025.naacl-long.449'),
('[3] B. Jiménez Gutiérrez, Y. Shu, Y. Gu, M. Yasunaga và Y. Su, “HippoRAG: Neurobiologically Inspired Long-Term Memory for Large Language Models,” NeurIPS, 2024.','https://arxiv.org/abs/2405.14831','Kho mã: https://github.com/OSU-NLP-Group/HippoRAG'),
('[4] D. Edge và cộng sự, “From Local to Global: A Graph RAG Approach to Query-Focused Summarization,” arXiv:2404.16130, 2024.','https://arxiv.org/abs/2404.16130',''),
('[5] W3C, “Shapes Constraint Language SHACL,” W3C Recommendation, 2017.','https://www.w3.org/TR/shacl/',''),
('[6] T. Gao, H. Yen, J. Yu và D. Chen, “Enabling Large Language Models to Generate Text with Citations,” EMNLP, tr. 6465–6488, 2023.','https://aclanthology.org/2023.emnlp-main.398/','DOI: 10.18653/v1/2023.emnlp-main.398'),
('[7] A. Asai, Z. Wu, Y. Wang, A. Sil và H. Hajishirzi, “Self-RAG: Learning to Retrieve, Generate, and Critique through Self-Reflection,” ICLR, 2024.','https://arxiv.org/abs/2310.11511',''),
('[8] RDFLib, thư viện Python làm việc với RDF, tài liệu và mã nguồn.','https://github.com/RDFLib/rdflib',''),
('[9] RDFLib, pySHACL, công cụ kiểm tra SHACL bằng Python.','https://github.com/RDFLib/pySHACL','')]
for title,url,note in refs:
 z=p(title);z.paragraph_format.space_after=Pt(3)
 for run in z.runs:run.font.size=Pt(11)
 z=p(url+ ('\n'+note if note else ''));z.paragraph_format.space_after=Pt(8)
 for run in z.runs:run.font.size=Pt(10)
d.core_properties.title='Báo cáo đề xuất nghiên cứu Project 3 về LLM và đồ thị tri thức'
d.core_properties.subject='Hỏi đáp đa bước và kiểm chứng bằng chứng'
d.core_properties.author=''
for para in d.paragraphs:
 if '\n' in para.text or para.text.startswith('[') or para.text.startswith('https://'):
  para.alignment=WD_ALIGN_PARAGRAPH.LEFT
 if para.text.startswith('Thành công của môn học'):
  para.text=para.text.replace('Thành công của môn học được đánh giá','Em đề xuất đánh giá kết quả môn học')
path=OUT/'Bao_cao_Project3_LLM_KG_hoan_thien.docx'
d.save(path)
print(path)
