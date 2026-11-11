import fitz
import json

doc = fitz.open('d:/Project_3/Battery testing ontology.pdf')
page = doc[0]

with open('d:/Project_3/research/translation/raw_pages/page_01.json', 'r', encoding='utf-8') as f:
    page_data = json.load(f)

block_rects = {b['block_no']: fitz.Rect(b['bbox']) for b in page_data['blocks']}

translations = {
    3: ('Battery testing ontology: Khung ngữ nghĩa dựa trên EMMO để biểu diễn tri thức trong thử nghiệm và kiểm soát chất lượng pin', 'C:/Windows/Fonts/timesbd.ttf', 12.0),
    6: ('THÔNG TIN BÀI BÁO', 'C:/Windows/Fonts/timesbd.ttf', 7.5),
    7: ('Từ khóa:\nApplication ontology\nKiểm soát chất lượng pin\nThử nghiệm pin\nMô hình hóa vật liệu\nKhung ngữ nghĩa', 'C:/Windows/Fonts/times.ttf', 7.0),
    8: ('T Ó M   T Ắ T', 'C:/Windows/Fonts/timesbd.ttf', 7.5),
    9: ('Nhu cầu về các hệ thống quản lý pin tiên tiến (BMS) và quy trình thử nghiệm pin đang gia tăng mạnh mẽ do vai trò ngày càng quan trọng của xe điện (EV) và các hệ thống lưu trữ năng lượng. Sự đa dạng về chủng loại pin, thành phần hóa học và các kịch bản ứng dụng đặt ra nhiều thách thức trong việc thiết kế, tối ưu hóa BMS và xác định chiến lược thử nghiệm pin tối ưu. Để giải quyết các thách thức này, các công nghệ web ngữ nghĩa và ontology cung cấp một bộ từ vựng chung, có cấu trúc phục vụ chia sẻ và tái sử dụng thông tin trong quản lý và thử nghiệm pin. Nghiên cứu này giới thiệu Battery Testing Ontology (BTO), một khung ngữ nghĩa chuẩn hóa, toàn diện và linh hoạt để biểu diễn tri thức trong thử nghiệm tế bào pin điện và kiểm soát chất lượng. BTO mô hình hóa nhiều phép thử tế bào pin điện, chỉ định phần cứng thử nghiệm cần thiết, quy trình hiệu chuẩn, gá kẹp cơ khí của pin và tham chiếu đến dữ liệu đo lường điện. Ví dụ, ontology hỗ trợ các phép thử phổ trở kháng điện hóa, tự xả và kiểm tra màng ngăn điện áp cao, trong đó phép thử sau minh họa cụ thể các yêu cầu màng ngăn, thông số kỹ thuật phần cứng và chi tiết đo lường. Được định vị trong hệ sinh thái ontology của khoa học vật liệu, BTO liên kết với Elementary Multiperspective Material Ontology (EMMO) và các ontology miền liên quan như Characterization Methodology Ontology (CHAMEO). Công trình này trình bày chi tiết quá trình phát triển, cấu trúc, các thành phần và ứng dụng của BTO, làm nổi bật những đóng góp quan trọng của nó cho lĩnh vực thử nghiệm pin.', 'C:/Windows/Fonts/times.ttf', 7.4),
    10: ('1. Giới thiệu', 'C:/Windows/Fonts/timesbd.ttf', 9.5),
    11: ('Tầm quan trọng của việc phát triển các hệ thống quản lý pin tiên tiến và thông minh (BMS) cùng các quy trình thử nghiệm chất lượng pin hiệu quả đang gia tăng nhanh chóng đối với xe điện (EV) và các hệ thống lưu trữ năng lượng. Cụ thể, BMS đóng vai trò then chốt trong việc đảm bảo an toàn, độ tin cậy và tuổi thọ, qua đó ảnh hưởng trực tiếp đến hiệu năng và hiệu quả chi phí tổng thể của các hệ thống pin Lithium-ion. Tuy nhiên, sự đa dạng về chủng loại pin và các tình huống ứng dụng gây khó khăn cho việc thiết kế, thấu hiểu và tối ưu hóa BMS, cũng như tìm kiếm chiến lược thử nghiệm pin tốt nhất. Để giảm thiểu các vấn đề trong thử nghiệm pin và BMS, web ngữ nghĩa và ontology mang lại một bộ từ vựng chung có cấu trúc để chia sẻ và tái sử dụng thông tin trong lĩnh vực quản lý pin và kiểm thử chất lượng pin.', 'C:/Windows/Fonts/times.ttf', 8.0),
    14: ('Trong bối cảnh này, bài báo giới thiệu một application ontology mới – Battery Testing Ontology (BTO) – nhằm mục đích cung cấp một cấu trúc thống nhất, bao quát và linh hoạt về mặt ngữ nghĩa để tổ chức tri thức và thông tin trong lĩnh vực thử nghiệm và kiểm soát chất lượng pin. Mục đích của BTO là mô hình hóa một loạt các phép thử tế bào pin điện, bao gồm phổ trở kháng (dòng điện và điện áp theo thời gian), tự xả (dòng điện theo thời gian) và các phép thử điện áp cao (điện áp theo thời gian). BTO có khả năng mô hình hóa các yêu cầu phần cứng thử nghiệm cho một tập hợp thuộc tính tế bào pin nhất định, ví dụ như chất lượng lớp màng ngăn trong phép thử điện áp cao (Hoffmann và cs., 2021; Leithoff và cs., 2022), v.v. BTO tham chiếu dữ liệu đo lường điện như điện áp, dòng điện và thời gian trôi qua trên phần cứng thử nghiệm. Ngoài ra, nó bao gồm cả việc gá kẹp cơ khí tế bào pin vào phần cứng thử nghiệm cũng như các quy trình hiệu chuẩn điện cần thiết. Trong phép thử màng ngăn điện áp cao', 'C:/Windows/Fonts/times.ttf', 8.0),
    12: ('∗ Tác giả liên hệ tại: Khoa Khoa học Toán học, Vật lý và Tự nhiên, Đại học Công giáo Thánh Tâm, via della Garzetta 48, Brescia, 25133, Ý.', 'C:/Windows/Fonts/times.ttf', 6.5),
    13: ('Địa chỉ E-mail: pierluigi@goldbeck-consulting.com (P. Del Nostro), gerhard@goldbeck-consulting.com (G. Goldbeck), ferry_kienberger@keysight.com (F. Kienberger), manuel_moertelmaier@keysight.com (M. Moertelmaier), andrea.pozzi@unicatt.it (A. Pozzi), nawfal.al-zubaidi-r-smith@keysight.com (N. Al-Zubaidi-R-Smith), daniele.toti@unicatt.it (D. Toti).', 'C:/Windows/Fonts/times.ttf', 6.5),
}

# Apply redactions
for bno in translations:
    rect = block_rects[bno]
    page.add_redact_annot(rect, fill=(1,1,1))
page.apply_redactions()

# Insert text with auto-fitting
for bno, (text, fontfile, init_sz) in translations.items():
    rect = block_rects[bno]
    size = init_sz
    while size >= 5.0:
        rc = page.insert_textbox(rect, text, fontfile=fontfile, fontname='custom', fontsize=size, color=(0,0,0), align=0)
        if rc >= 0:
            break
        page.add_redact_annot(rect, fill=(1,1,1))
        page.apply_redactions()
        size -= 0.2

pix = page.get_pixmap(dpi=150)
pix.save('d:/Project_3/tmp/page_1_translated.png')
print('Page 1 rendered successfully!')
