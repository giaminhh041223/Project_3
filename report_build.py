from docx import Document
from docx.shared import Cm, Pt, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from datetime import date, timedelta
from pathlib import Path

OUT=Path('D:/Project_3/bao_cao'); OUT.mkdir(exist_ok=True)
d=Document(); sec=d.sections[0]
sec.page_height=Cm(29.7); sec.page_width=Cm(21)
sec.top_margin=Cm(1.8); sec.bottom_margin=Cm(1.7); sec.left_margin=Cm(2.1); sec.right_margin=Cm(1.9)
for name in ['Normal','Title','Subtitle','Heading 1','Heading 2']:
 s=d.styles[name]; s.font.name='Times New Roman'; s.font.color.rgb=RGBColor(0,0,0)
 s.paragraph_format.space_after=Pt(6)
d.styles['Normal'].font.size=Pt(11); d.styles['Normal'].paragraph_format.line_spacing=1.05
for style in d.styles:
 for border in list(style.element.iter(qn('w:pBdr'))): border.getparent().remove(border)
for name in ['Normal','Title','Subtitle','Heading 1','Heading 2']:
 rf=d.styles[name].element.get_or_add_rPr().get_or_add_rFonts()
 for attr in list(rf.attrib):
  if 'Theme' in attr or 'theme' in attr: del rf.attrib[attr]
 for attr in ['ascii','hAnsi','eastAsia','cs']: rf.set(qn('w:'+attr),'Times New Roman')
d.styles['Title'].font.size=Pt(20)
d.styles['Heading 1'].font.size=Pt(15); d.styles['Heading 2'].font.size=Pt(12)
foot=sec.footer.paragraphs[0]; foot.alignment=WD_ALIGN_PARAGRAPH.RIGHT
r=foot.add_run('Báo cáo đề xuất nghiên cứu  |  '); r.font.size=Pt(9)
f=OxmlElement('w:fldSimple'); f.set(qn('w:instr'),'PAGE'); foot._p.append(f)
def p(t,style=None): return d.add_paragraph(t,style)
def h(t): d.add_heading(t,2)
def page(t): d.add_page_break(); d.add_heading(t,1)
def table(headers,rows,widths=None):
 t=d.add_table(rows=1, cols=len(headers)); t.alignment=WD_TABLE_ALIGNMENT.CENTER; t.autofit=False
 if widths:
  for c,w in zip(t.columns,widths): c.width=Cm(w)
 for c,txt in zip(t.rows[0].cells,headers): c.text=txt
 for row in rows:
  for c,txt in zip(t.add_row().cells,row): c.text=str(txt)
 for i,row in enumerate(t.rows):
  if widths:
   for c,w in zip(row.cells,widths): c.width=Cm(w)
  pr=row._tr.get_or_add_trPr(); avoid=OxmlElement('w:cantSplit');pr.append(avoid)
  if i==0: repeat=OxmlElement('w:tblHeader');pr.append(repeat)
  for c in row.cells:
   c.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
   tcpr=c._tc.get_or_add_tcPr()
   borders=OxmlElement('w:tcBorders')
   for edge in ['top','left','bottom','right']:
    e=OxmlElement('w:'+edge);e.set(qn('w:val'),'single');e.set(qn('w:sz'),'4');e.set(qn('w:color'),'D9D9D9');borders.append(e)
   tcpr.append(borders)
   margins=OxmlElement('w:tcMar')
   for edge in ['top','left','bottom','right']:
    e=OxmlElement('w:'+edge);e.set(qn('w:w'),'65');e.set(qn('w:type'),'dxa');margins.append(e)
   tcpr.append(margins)
   if i==0:
    sh=OxmlElement('w:shd');sh.set(qn('w:fill'),'E7EDF2');tcpr.append(sh)
   for para in c.paragraphs:
    para.paragraph_format.space_after=Pt(2);para.paragraph_format.line_spacing=1.03
    for run in para.runs: run.font.size=Pt(10);run.bold=(i==0)
 p('')
 return t

p('BÁO CÁO ĐỀ XUẤT NGHIÊN CỨU', 'Title')
p('Hỏi đáp đa bước sử dụng mô hình ngôn ngữ lớn và đồ thị tri thức có kiểm chứng bằng chứng','Subtitle')
p('Phục vụ buổi trao đổi với giảng viên hướng dẫn ngày 22 tháng 9 năm 2026')
p('Chuyên ngành DSAI  •  Thực hiện cá nhân  •  Project 3  •  Hoàn thiện ngày 31 tháng 12 năm 2026')
h('Tóm tắt đề xuất')
p('Em đề xuất nghiên cứu cách tổ chức các thực thể, quan hệ và đoạn nguồn thành đồ thị bằng chứng để hỗ trợ LLM trả lời câu hỏi cần kết hợp nhiều thông tin. Trọng tâm là kiểm tra quan hệ trước khi dùng để sinh đáp án, đồng thời đo tác động lên độ chính xác, độ tin cậy của dẫn chứng và chi phí xử lý.')
p('Project 3 dự kiến báo cáo trong tháng 1/2027; em đặt mốc hoàn thiện toàn bộ pipeline, thực nghiệm, báo cáo và slide trong tuần 28–31/12/2026. Em xin ý kiến thầy về phạm vi, yêu cầu đóng góp và điều kiện thực nghiệm trước khi triển khai.')
h('1 Động lực nghiên cứu')
p('Câu hỏi đa bước yêu cầu nối các bằng chứng nằm ở nhiều đoạn văn. Truy xuất được một đoạn có từ khóa liên quan chưa bảo đảm tìm đủ thông tin để trả lời. KG²RAG nghiên cứu việc dùng quan hệ tri thức để mở rộng và tổ chức các đoạn truy xuất [2]; HippoRAG khai thác đồ thị cho truy xuất kết hợp thông tin [3]. Đây là cơ sở để khảo sát vai trò của đồ thị trong bài toán.')
p('Tuy nhiên, quan hệ do LLM trích xuất có thể sai thực thể, thiếu điều kiện hoặc không được đoạn nguồn hỗ trợ. Khi đưa quan hệ sai vào đồ thị, các bước phía sau có thể tiếp tục sử dụng nó. Vì vậy, hướng nghiên cứu dự kiến là kiểm tra chất lượng bằng chứng trong quá trình xây dựng và sử dụng đồ thị, thay vì mặc định mọi cạnh đều đáng tin cậy.')
h('Giá trị và giới hạn kỳ vọng')
p('Kết quả mong đợi gồm một phương pháp có thể tái lập, bộ đánh giá có đối chứng và phân tích điều kiện mà kiểm chứng mang lại lợi ích. Không đặt trước cam kết vượt mọi baseline, tiết kiệm một tỷ lệ token cụ thể hoặc đạt công bố. Tính mới của cơ chế đề xuất cần được xác nhận qua tổng quan tài liệu và trao đổi với thầy.')
p('Tên tiếng Anh dự kiến: Evidence-Verified Knowledge Graphs for Multi-Hop Question Answering with Large Language Models.')

page('2 Mục tiêu và xác định bài toán')
h('Mục tiêu nghiên cứu')
p('Mục tiêu tổng quát là đánh giá liệu kiểm chứng quan hệ dựa trên nguồn có nâng cao chất lượng hỏi đáp đa bước khi sử dụng LLM và KG hay không. Mục tiêu cụ thể gồm xây dựng đồ thị truy xuất được nguồn; phân biệt kiểm tra cấu trúc với kiểm chứng nội dung; đo hiệu quả và chi phí của từng thành phần; hoàn thiện quy trình tái lập thực nghiệm.')
h('Đầu vào và đầu ra')
table(['Thành phần','Định nghĩa đề xuất'],[
('Đầu vào','Câu hỏi q và tập tài liệu ứng viên D. Giai đoạn đầu sử dụng thiết lập distractor của HotpotQA.'),
('Đồ thị trung gian','G gồm các thực thể và quan hệ có kiểu; mỗi phát biểu liên kết đến mã tài liệu, mã câu và đoạn nguồn.'),
('Đầu ra','Đáp án a, tập mã bằng chứng E và phần giải thích ngắn có trích dẫn. Có trạng thái thiếu bằng chứng khi cần.'),
('Dữ liệu tham chiếu','Đáp án và supporting facts chỉ dùng khi đánh giá; không đưa nhãn chuẩn vào truy xuất, tạo graph hoặc prompt suy luận.'),
('Đơn vị đánh giá','Một câu hỏi; bổ sung đánh giá ở mức phát biểu hoặc quan hệ trên mẫu được kiểm duyệt.')],[3.1,13.9])
h('Ví dụ minh họa giả định')
p('Câu hỏi: Người sáng lập tổ chức A tốt nghiệp trường nào? Nguồn 1 cho biết tổ chức A do người B sáng lập. Nguồn 2 cho biết người B tốt nghiệp trường C. Đồ thị nối A → B → C và lưu nguồn cho từng quan hệ. Nếu nguồn 2 chỉ nói B từng giảng dạy tại C, quan hệ “tốt nghiệp” phải được đánh dấu không được hỗ trợ.')
h('Câu hỏi nghiên cứu')
p('RQ1: Đồ thị bằng chứng cải thiện đáp án và khả năng tìm đủ bằng chứng như thế nào so với truy xuất văn bản trong cùng điều kiện?')
p('RQ2: Kiểm tra cấu trúc và kiểm chứng nội dung đóng góp riêng ra sao; có gây loại nhầm bằng chứng đúng hay không?')
p('RQ3: Mức thay đổi về chất lượng khi thêm kiểm chứng có tương xứng với token, chi phí và độ trễ bổ sung không?')
h('Giới hạn phạm vi')
p('Một người thực hiện; đã học LLM. Giai đoạn đầu dùng dữ liệu tiếng Anh và mô hình có sẵn. Chưa huấn luyện LLM từ đầu, chưa xây KG toàn Wikipedia, chưa làm belief revision tổng quát hoặc hệ đa tác tử tự trị. Demo là phương tiện trình bày bằng chứng; trọng tâm đánh giá là phương pháp.')

page('3 Phương pháp nghiên cứu dự kiến')
h('Luồng xử lý')
p('Câu hỏi và tài liệu ứng viên → truy xuất đoạn liên quan → trích xuất quan hệ có nguồn → chuẩn hóa thực thể và tạo đồ thị → kiểm tra → chọn bằng chứng → sinh đáp án và trích dẫn.')
table(['Bước','Cách thực hiện dự kiến'],[
('Truy xuất','Dùng baseline vector; bổ sung kết hợp từ khóa và vector khi đánh giá chính. Giữ câu, tiêu đề và mã nguồn để đối chiếu supporting facts.'),
('Tạo đồ thị','LLM xuất dữ liệu có cấu trúc. Lưu từng phát biểu cùng chủ thể, quan hệ, đối tượng và mã nguồn; giữ đoạn văn gốc để tránh mất phủ định, thời gian hoặc điều kiện.'),
('Kiểm tra cấu trúc','Kiểm tra định dạng, kiểu, mã nguồn tồn tại và trường bắt buộc. Có thể dùng RDFLib và pySHACL [6, 7]; chưa xem đây là kiểm chứng sự thật.'),
('Kiểm chứng nội dung','Đánh giá quan hệ được đoạn nguồn hỗ trợ, bị nguồn bác bỏ hay chưa đủ thông tin. Thử một verifier dựa trên LLM hoặc mô hình suy diễn văn bản, hiệu chỉnh trên tập phát triển.'),
('Chọn bằng chứng','Kết hợp đoạn gốc và quan hệ hợp lệ; giới hạn độ sâu duyệt graph và ngân sách ngữ cảnh. Khi thiếu chuỗi bằng chứng, quay về đoạn văn hoặc báo thiếu thông tin.'),
('Sinh câu trả lời','LLM sử dụng gói bằng chứng đã chọn. Trả đáp án ngắn, nguồn và giải thích; không xem lời giải thích do LLM tạo là bằng chứng về suy luận nội tại.')],[3.1,13.9])
h('Đóng góp dự kiến và điều cần xác nhận')
p('Đóng góp ứng viên là cơ chế lọc hoặc ưu tiên quan hệ theo mức hỗ trợ từ nguồn và mức liên quan đến câu hỏi. Trong Project 3, triển khai phiên bản kiểm chứng đơn giản để đo tác động. Phạm vi môn học tập trung vào kiểm chứng đơn giản và phân tích tác động; chưa đặt mục tiêu phát triển chính sách kiểm chứng có chọn lọc.')
p('SHACL kiểm tra dữ liệu RDF theo các ràng buộc được khai báo, không tự xác nhận nội dung đúng với thế giới [5]. Điểm tin cậy do LLM tự báo không được mặc nhiên coi là xác suất đúng; cần đối chiếu nhãn trên mẫu kiểm duyệt.')
p('Blackboard có thể dùng để tổ chức bộ nhớ nhưng không được coi là đóng góp mới chỉ nhờ kết hợp với LLM agents; đã có nghiên cứu về kiến trúc này [8]. Multi-agent chỉ là mở rộng sau khi có baseline single-agent dùng cùng graph và ngân sách.')

page('4 Thiết kế thực nghiệm và tiêu chí đánh giá')
h('Dữ liệu và phòng tránh rò rỉ')
p('Đề xuất dùng mẫu từ tập train của HotpotQA để phát triển prompt và thuật toán. Chọn cố định 300–500 câu từ dev làm tập kiểm thử nội bộ Project 3, không gọi đây là điểm trên test chính thức. Các mẫu dùng để phân tích lỗi và điều chỉnh phương pháp phải tách khỏi tập kiểm thử cuối; giữ tập này chưa xem đến khi khóa cấu hình. Phân tầng theo loại câu hỏi, kiểm tra gần trùng và lưu danh sách ID cùng seed.')
p('Nhãn supporting facts không được dùng để chọn tài liệu đầu vào cho phương pháp. Tất cả hệ thống nhận cùng tập ứng viên. Nếu chuyển sang fullwiki hoặc corpus lớn hơn, báo cáo thành thiết lập riêng. Dữ liệu công khai có thể trùng dữ liệu tiền huấn luyện của LLM; kết quả cần được diễn giải với giới hạn này.')
table(['Cấu hình','Mục đích so sánh'],[
('B1 Truy xuất văn bản','Vector RAG; thêm hybrid từ khóa và vector làm đối chứng mạnh khi đủ thời gian.'),
('B2 Đồ thị không kiểm chứng','Cùng dữ liệu, mô hình và graph pipeline; đo tác động của biểu diễn đồ thị.'),
('B3 Đồ thị kiểm tra cấu trúc','Đo riêng tác động của ràng buộc và kiểm tra mã nguồn.'),
('P Đồ thị kiểm chứng bằng chứng','B3 cộng kiểm chứng nội dung; đo chất lượng và chi phí bổ sung so với B3.')],[5,12])
h('Chỉ số và phép đo')
p('Đáp án: Exact Match và token F1 theo mã đánh giá phù hợp của HotpotQA. Bằng chứng: supporting-fact precision, recall và F1; chuyển nguồn hệ thống về mã câu để so sánh. Phát biểu: tỷ lệ được nguồn hỗ trợ trên mẫu gán nhãn, kèm tỷ lệ loại nhầm quan hệ đúng. Không dùng tên “hallucination rate” nếu chưa định nghĩa rõ đơn vị và quy tắc chấm.')
p('Hiệu quả: token vào/ra, số lượt gọi, chi phí lập chỉ mục và truy vấn, độ trễ trung vị và p95. Đo thêm độ bao phủ nếu hệ thống có quyền từ chối; báo cáo chất lượng trên toàn bộ câu hỏi để tránh tăng điểm bằng cách bỏ các mẫu khó.')
h('Tính công bằng và độ tin cậy')
p('Giữ cố định phiên bản LLM, dữ liệu và trần ngữ cảnh; ghi ngân sách verifier bổ sung. So sánh cả chất lượng thực tế lẫn đường đánh đổi chất lượng–chi phí. Dùng paired bootstrap cho chênh lệch điểm; lặp lại một phần mẫu để đo biến động. Không điều chỉnh phương pháp dựa trên tập kiểm thử đã khóa.')
p('Em dự kiến kiểm duyệt thủ công một mẫu quan hệ; xin hỗ trợ người đánh giá thứ hai trên một phần mẫu. Verifier không được là người chấm duy nhất cho chính đầu ra của mình. Kết quả âm vẫn được báo cáo cùng phân tích lỗi trích xuất, truy xuất, kiểm chứng và sinh đáp án.')

page('5 Phân kỳ thực hiện và tài nguyên')
table(['Mốc','Sản phẩm cần đạt','Điều kiện chuyển giai đoạn'],[
('31/10/2026','Baseline văn bản, mã đánh giá và graph pipeline ban đầu.','Chạy xuyên suốt trên mẫu nhỏ; truy được nguồn của từng quan hệ.'),
('30/11/2026','Các cấu hình đối chứng và verifier bản đầu.','Có phân tích lỗi trên tập phát triển; cấu hình đánh giá được chốt.'),
('31/12/2026','Hoàn thiện toàn bộ báo cáo, slide, kết quả, demo và mã tái lập trong 28–31/12.','Phân biệt đóng góp từng thành phần và các hạn chế còn lại.'),
('Tháng 1/2027','Trình bày và demo theo lịch báo cáo môn học.','Tài liệu và sản phẩm đã hoàn thiện trước 31/12/2026.')],[3.2,7,6.8])
h('Giả định nguồn lực để lập kế hoạch')
p('Kế hoạch đề xuất 12–15 giờ mỗi tuần cho Project 3; cần điều chỉnh theo lịch học. Dành thời gian đều đặn cho đọc tài liệu, triển khai, kiểm tra đầu ra và viết báo cáo. Tuần cuối tháng 12 dành để sửa theo góp ý, kiểm tra và đóng gói. Tháng 1/2027 dành cho buổi báo cáo theo lịch môn học, không bố trí thêm nghiên cứu bắt buộc.')
p('Máy cá nhân không đáp ứng nhu cầu chạy mô hình theo đánh giá của em. Phương án chính là gọi LLM qua API hoặc dùng cloud; máy cá nhân phục vụ lập trình, xử lý dữ liệu nhỏ và phân tích kết quả. Em xin thầy đề xuất tài nguyên phòng lab hoặc nền tảng phù hợp. Chưa chốt nhà cung cấp, mô hình hay hạn mức chi tiêu.')
p('Ngân sách chưa chốt. Trong thử nghiệm nhỏ, ghi token của trích xuất, kiểm chứng, sinh đáp án và đánh giá; ước tính tổng chi phí theo số mẫu × số cấu hình × số lần lặp, cộng chi phí lập chỉ mục và dự phòng. Xin thầy xác nhận nguồn tài trợ API/GPU hoặc giới hạn chi tiêu.')
h('Rủi ro và phương án thu hẹp')
p('Nếu graph không cải thiện: kiểm tra mất thông tin và chất lượng truy xuất; giữ đoạn văn gốc và báo cáo điều kiện thất bại. Nếu verifier loại nhầm: hiệu chỉnh trên tập phát triển và dùng trạng thái chưa đủ thông tin. Nếu chi phí cao: cache kết quả, giới hạn quy mô graph và giảm cấu hình phụ, đồng thời ghi rõ phạm vi thực nghiệm. Nếu chậm tiến độ: bỏ giao diện nâng cao và multi-agent, bảo toàn baseline và đánh giá.')
p('Sản phẩm cuối môn gồm mã nguồn chạy được, hướng dẫn tái lập, cấu hình và danh sách ID dữ liệu, kết quả đối chứng, phân tích lỗi, demo, báo cáo và slide. Hoàn thiện toàn bộ trong 28–31/12/2026; lịch trình bày tháng 1/2027 chờ thông báo của giảng viên.')

weeks=[
('Chốt định hướng và đề cương; khảo sát nguồn. Học lại RAG và multi-hop QA.','Đề cương sau góp ý; phiếu đọc đầu tiên.'),
('Đọc HotpotQA và KG²RAG; học RDF, triple và provenance. Khảo sát 30–50 mẫu.','Bảng dữ liệu, 2 phiếu đọc; schema nháp.'),
('Thiết lập môi trường, loader và script EM/F1; học chia tập và chống rò rỉ.','ID các tập; kiểm tra script trên đáp án mẫu.'),
('Xây baseline vector; học retrieval và đo recall.','Baseline chạy được, log token và độ trễ.'),
('Bổ sung hybrid nếu phù hợp; đọc graph baseline được chọn.','Kết quả phát triển và cấu hình baseline.'),
('Trích xuất quan hệ gắn nguồn; học entity linking và SPARQL cơ bản.','Graph pipeline trên mẫu nhỏ; kiểm tra lỗi.'),
('Tổ chức và truy vấn graph; giữ đoạn gốc khi chọn ngữ cảnh.','B2 chạy xuyên suốt; ví dụ đường bằng chứng.'),
('Học SHACL; viết ràng buộc và kiểm tra mã nguồn.','B3; báo cáo quan hệ bị loại và lý do.'),
('Thiết kế verifier nội dung; học entailment và rubric gán nhãn.','Nhãn supported/refuted/insufficient; pilot.'),
('So sánh verifier; hiệu chỉnh trên tập phát triển; học bootstrap.','Chốt cấu hình và kế hoạch đánh giá P3.'),
('Chạy B1, B2 trên tập kiểm thử đã khóa; ghi nhận lỗi vận hành.','Kết quả thô và manifest cấu hình.'),
('Chạy B3, P và kiểm duyệt mẫu; học phân tích lỗi theo nhóm.','Bảng điểm, chi phí và kiểm tra dẫn chứng.'),
('Thực hiện ablation và khoảng tin cậy; viết kết quả.','Biểu đồ, bảng so sánh và giới hạn.'),
('Hoàn thiện demo, báo cáo và slide; kiểm tra tái lập.','Bản Project 3 hoàn chỉnh để góp ý.'),
('Hoàn thiện toàn bộ P3 trong 28–31/12; lưu mã, kết quả, báo cáo và slide.','Bản hoàn chỉnh 31/12, sẵn sàng báo cáo tháng 1.'),
]
assert len(weeks)==15
for block,(start,end,title) in enumerate([(1,8,'6 Kế hoạch tuần xây dựng nền tảng'),(9,15,'7 Kế hoạch tuần thực nghiệm và hoàn thiện')]):
 page(title)
 p('Tuần tính từ thứ Hai đến Chủ nhật, bắt đầu 21/9/2026; tuần cuối chỉ đến 31/12/2026. Nhiệm vụ và sản phẩm dưới đây là kế hoạch, chưa phải tiến độ đã hoàn thành. Lịch học và nghỉ chính thức có thể làm dịch chuyển các tuần dự phòng.')
 rows=[]
 for n in range(start,end+1):
  a=date(2026,9,21)+timedelta(weeks=n-1); b=min(a+timedelta(days=6),date(2026,12,31))
  rows.append((f'T{n:02d}\n{a:%d/%m/%y}\n{b:%d/%m/%y}',weeks[n-1][0],weeks[n-1][1]))
 table(['Tuần và khoảng ngày','Nghiên cứu và học tập','Sản phẩm kiểm tra'],rows,[2.5,8.8,5.7])
 p('Nhịp theo dõi đề xuất: cuối mỗi tuần ghi việc đã hoàn thành, bằng chứng đầu ra, thời gian/chi phí thực tế, lỗi còn lại và mục tiêu tuần kế tiếp. Trao đổi với thầy mỗi hai tuần hoặc theo lịch thầy thống nhất.')

page('8 Tiến độ tuần này và kế hoạch tuần sau')
h('Tiến độ cập nhật đến ngày 21 tháng 9 năm 2026')
p('Tuần hiện tại là 21–27/9/2026. Báo cáo buổi gặp ngày 22/9 chỉ ghi nhận những việc đã xác định đến thời điểm chuẩn bị, không xem kế hoạch cho cả tuần là công việc đã hoàn tất.')
table(['Trạng thái','Nội dung và minh chứng'],[
('Đã xác định','Thực hiện cá nhân, chuyên ngành DSAI, đã học LLM; hoàn thiện Project 3 trong tuần cuối tháng 12/2026 để báo cáo tháng 1/2027.'),
('Đã chốt hướng đề xuất','Chọn hỏi đáp đa bước với KG có kiểm chứng bằng chứng; thu hẹp từ kiến trúc multi-agent và belief revision tổng quát.'),
('Đã chuẩn bị','Bản đề xuất gồm động lực, bài toán, phương pháp dự kiến, nguồn tham khảo và lịch tuần để trao đổi với thầy.'),
('Đã khảo sát sơ bộ','Xác định HotpotQA, KG²RAG, HippoRAG, GraphRAG và SHACL là nguồn khởi đầu; chưa xem là đã đọc sâu hoặc tái lập.'),
('Chưa có kết quả triển khai được báo cáo','Chưa có baseline, graph pipeline, tập nhãn hoặc số liệu thực nghiệm được xác nhận. Máy cá nhân không đủ cho chạy mô hình; hướng API/cloud đã xác định, chưa chốt model và ngân sách.')],[4.5,12.5])
h('Việc còn lại của tuần hiện tại')
p('Gặp thầy, ghi nhận chỉnh sửa tên đề tài và phạm vi; xác nhận phương án API/cloud và thời gian có thể dành mỗi tuần; tạo nhật ký nghiên cứu và danh mục tài liệu; đọc sơ đồ dữ liệu HotpotQA. Đầu ra mong đợi là đề cương đã cập nhật sau buổi gặp.')
h('Tuần sau từ 28 tháng 9 đến 4 tháng 10 năm 2026')
table(['Khối việc','Mục tiêu và tiêu chí hoàn thành'],[
('Đọc tài liệu khoảng 4 giờ','Đọc sâu HotpotQA và KG²RAG; mỗi bài có phiếu tóm tắt bài toán, phương pháp, đánh giá và điều chưa hiểu.'),
('Khảo sát dữ liệu khoảng 3 giờ','Tải và kiểm tra dữ liệu theo giấy phép; xem 30–50 câu train, ghi loại câu hỏi, nguồn và bằng chứng cần nối.'),
('Học KG khoảng 3 giờ','Thực hành RDF, triple, provenance và truy vấn đơn giản trên ví dụ nhỏ; không đặt mục tiêu xây ontology lớn.'),
('Thiết kế khoảng 2–3 giờ','Viết schema phát biểu có nguồn và giao thức chia tập; chọn graph baseline để xin thầy góp ý.'),
('Báo cáo khoảng 1 giờ','Nộp hai phiếu đọc, bảng khảo sát mẫu, schema nháp và danh sách câu hỏi cho buổi trao đổi tiếp.')],[4.5,12.5])

page('9 Các nội dung cần giảng viên hỗ trợ')
p('Em mong buổi trao đổi giúp thống nhất các quyết định dưới đây, đặc biệt là yêu cầu học thuật và phạm vi đủ cho một sinh viên. Những mục chưa quyết định sẽ được ghi lại cùng người phụ trách và thời điểm chốt.')
table(['Nội dung cần làm rõ','Đề xuất của em và hỗ trợ mong muốn'],[
('1 Tên và phạm vi','Thầy cho ý kiến về tên đề tài và việc chọn hỏi đáp đa bước thay cho framework multi-agent tổng quát.'),
('2 Mức đóng góp kỳ vọng','Project 3 cần mức tái lập hay cải tiến nào? Phạm vi kiểm chứng bằng chứng và thực nghiệm chất lượng–chi phí đã phù hợp với yêu cầu môn học chưa?'),
('3 Tính mới và tài liệu gần nhất','Xin thầy gợi ý công trình về kiểm chứng bằng chứng, graph QA và đánh giá độ tin cậy; đánh giá nguy cơ trùng ý tưởng.'),
('4 Dữ liệu và thiết lập','Có phù hợp khi dùng HotpotQA tiếng Anh, thiết lập distractor và tập kiểm thử nội bộ? Có bắt buộc dữ liệu tiếng Việt hoặc miền ứng dụng cụ thể không?'),
('5 Baseline và kiểm chứng','Xin thống nhất baseline tối thiểu, cách đánh giá verifier và yêu cầu tái lập công trình gần nhất.'),
('6 Người kiểm duyệt','Có thể nhờ một người chấm độc lập một phần quan hệ/bằng chứng không? Nếu không, cần trình bày giới hạn đánh giá thế nào?'),
('7 Tài nguyên','Phòng lab có GPU hoặc kinh phí API không? Có hạn mức và điều kiện sử dụng nào cần tuân thủ?'),
('8 Lịch và sản phẩm','Xin xác nhận lịch nộp, lịch nghỉ/thi, mẫu báo cáo, tiêu chí chấm Project 3 và chu kỳ báo cáo tiến độ.')],[4.3,12.7])
h('Nội dung trình bày ngắn khi mở đầu buổi gặp')
p('“Em muốn nghiên cứu hỏi đáp đa bước bằng LLM kết hợp đồ thị tri thức. Vấn đề em tập trung là các quan hệ do LLM trích xuất có thể không được nguồn hỗ trợ và làm sai đáp án ở bước sau. Em dự kiến xây baseline truy xuất văn bản, graph không kiểm chứng và graph có kiểm chứng để đo riêng tác động của từng thành phần. Em đặt mốc hoàn thiện toàn bộ pipeline, thực nghiệm, báo cáo và slide trong tuần cuối tháng 12/2026, sẵn sàng báo cáo môn học vào tháng 1/2027. Em xin thầy góp ý về tính mới, dữ liệu và mức phạm vi phù hợp.”')
h('Các quyết định cần ghi sau buổi gặp')
p('Tên đề tài được thống nhất; dữ liệu và thiết lập; baseline bắt buộc; tiêu chí hoàn thành môn học; nguồn lực được cấp; lịch gặp tiếp theo. Cập nhật kế hoạch tuần ngay sau khi nhận góp ý, không mở rộng đồng thời nhiều hướng.')

page('10 Nguồn tham khảo và hướng kế thừa')
p('Nguồn trực tiếp được đối chiếu ngày 21/9/2026. Đây là danh mục khởi đầu, chưa phải tổng quan đầy đủ. Khi kế thừa mã, em sẽ lưu phiên bản, kiểm tra giấy phép, trích dẫn nguồn và ghi rõ sửa đổi. Không đối chiếu điểm số khác mô hình hoặc thiết lập như thể cùng điều kiện.')
refs=[
('[1] Yang và cộng sự, 2018. HotpotQA: A Dataset for Diverse, Explainable Multi-hop Question Answering. EMNLP.','https://aclanthology.org/D18-1259/','Kế thừa dữ liệu, supporting facts và mã đánh giá tại https://hotpotqa.github.io/; giấy phép CC BY-SA 4.0.'),
('[2] Zhu, Xie, Liu, Li và Hu, 2025. Knowledge Graph-Guided Retrieval Augmented Generation. NAACL, trang 8912–8924.','https://aclanthology.org/2025.naacl-long.449/','Kế thừa ý tưởng mở rộng và tổ chức đoạn bằng KG; ưu tiên đọc sâu và chọn làm baseline gần nhất. DOI: 10.18653/v1/2025.naacl-long.449'),
('[3] Gutiérrez, Shu, Gu, Yasunaga và Su, 2024. HippoRAG: Neurobiologically Inspired Long-Term Memory for Large Language Models. NeurIPS.','https://arxiv.org/abs/2405.14831','Kế thừa cách truy xuất bằng KG và PageRank. Repo có HippoRAG 2, cần ghim phiên bản: https://github.com/OSU-NLP-Group/HippoRAG'),
('[4] Edge và cộng sự, 2024. From Local to Global: A Graph RAG Approach to Query-Focused Summarization.','https://arxiv.org/abs/2404.16130','Tham khảo lập chỉ mục và tổng hợp cộng đồng; khác trọng tâm multi-hop QA nên không dùng làm baseline duy nhất.'),
('[5] W3C, 2017. Shapes Constraint Language SHACL. W3C Recommendation.','https://www.w3.org/TR/shacl/','Kế thừa cách mô tả ràng buộc. SHACL không thay thế kiểm chứng sự thật từ nguồn.'),
('[6] RDFLib. Thư viện Python làm việc với RDF.','https://github.com/RDFLib/rdflib','Công cụ triển khai dự kiến; chưa lựa chọn phiên bản.'),
('[7] RDFLib. pySHACL, Python validator for SHACL.','https://github.com/RDFLib/pySHACL','Công cụ kiểm tra ràng buộc dự kiến.'),
('[8] Exploring Advanced LLM Multi-Agent Systems Based on Blackboard Architecture, 2025. arXiv preprint 2507.01701.','https://arxiv.org/abs/2507.01701','Nguồn đối chiếu kiến trúc blackboard; không phải baseline bắt buộc.')]
for title,url,note in refs:
 p(title); para=p(url);para.paragraph_format.space_after=Pt(2)
 for run in para.runs:run.font.size=Pt(10)
 p(note)
d.core_properties.title='Báo cáo đề xuất nghiên cứu LLM và đồ thị tri thức có kiểm chứng bằng chứng'
d.core_properties.subject='Báo cáo môn Project 3 hoàn thiện tháng 12 năm 2026'
d.core_properties.author=''
d.save(OUT/'Bao_cao_de_xuat_LLM_KG.docx')
print(OUT/'Bao_cao_de_xuat_LLM_KG.docx')
