# Đề xuất hướng nghiên cứu: Độ nhạy của định nghĩa tuổi thọ pin theo giai đoạn sống và chế độ vận hành

Tên tiếng Anh dự kiến: Definition Sensitivity of Battery End-of-Life Across Life Stages and Operating Regimes: a Multi-dataset, Pre-registered Study

Sinh viên thực hiện: ............................................

Giảng viên hướng dẫn: ............................................

Ngày báo cáo: 20/11/2026. Thời gian thực hiện dự kiến: tháng 11/2026 đến tháng 4/2027.

## Tóm tắt

Trong đề tài môn học (kiểm tra tính nhất quán của hồ sơ kỹ thuật BESS), em nhận thấy kết luận "phù hợp" hay "không phù hợp" về phát biểu tuổi thọ pin **có thể** phụ thuộc vào cách định nghĩa "hết tuổi thọ". Mức phụ thuộc thật sự lớn hay nhỏ thì chưa ai đo một cách hệ thống; kết quả thăm dò của em (mục 8) cho thấy trên một bộ dữ liệu, chỉ việc đổi ngưỡng là đáng kể. Từ đó em đề xuất một hướng nghiên cứu riêng, hướng tới một bài báo khoa học năm 2027.

Câu hỏi chính: khi đổi giữa các cách định nghĩa tuổi thọ đều hợp lệ (đều có trong tài liệu chuẩn hoặc bài báo), số chu kỳ tuổi thọ và kết luận về phát biểu của hãng thay đổi bao nhiêu; mức thay đổi đó có lớn hơn độ chênh tự nhiên giữa các cell giống hệt nhau chạy cùng điều kiện không; nó lớn nhất ở giai đoạn sống nào của cell và ở chế độ vận hành nào (tốc độ sạc, độ sâu xả); và kết quả có lặp lại trên một bộ dữ liệu được giữ kín đến cuối không.

Nghiên cứu làm ở cấp cell, trên ba bộ dữ liệu công khai để phát triển và một bộ dữ liệu thứ tư để xác nhận, với kế hoạch phân tích được viết và khóa trước khi chạy phân tích chính. Nghiên cứu không cần đo thêm dữ liệu mới và không cần máy tính chuyên dụng.

Em xin thầy/cô cho ý kiến về ba việc: (1) duyệt hướng nghiên cứu và phạm vi; (2) giới thiệu một chuyên gia pin để xác nhận bộ định nghĩa, đây là điều kiện bắt buộc; (3) cho ý kiến về khả năng hợp tác với anh Võ Duy Thanh, người đang nghiên cứu ngưỡng chống lithium plating trong thiết kế quy trình sạc nhanh (mục 12).

![Hình 1. Tổng quan hướng nghiên cứu: mục tiêu, năm mục tiêu thành phần, cách kiểm chứng tính đúng của phép tính, cách kiểm định kết luận, điều kiện cần, điều kiện đủ, nguồn lực và lộ trình. Mọi mục là kế hoạch, trừ các mục ghi (done) là đã làm.](hinh_de_xuat_2026-11-20/hinh1_tong_quan_huong_nghien_cuu.png)

## 1. Bối cảnh và động lực

Hồ sơ kỹ thuật của pin và hệ thống lưu trữ năng lượng thường có phát biểu kiểu "3000 chu kỳ đến 80% dung lượng". Phát biểu này trông như một con số vật lý, nhưng thực ra là kết quả của một chuỗi lựa chọn của người đo. Khi đối chiếu phát biểu với số đo thật, nếu hai bên dùng hai định nghĩa khác nhau thì kết luận có thể bị lật mà không ai sai về số liệu.

Hiện tượng này ảnh hưởng tới ít nhất bốn việc:

- Đối chiếu phát biểu của nhà sản xuất với dữ liệu thử nghiệm, đúng là việc đề tài môn học đang làm.
- So sánh tuổi thọ giữa các bài báo: một phần chênh lệch giữa hai bài có thể chỉ do khác định nghĩa.
- Các mô hình học máy dự đoán tuổi thọ: tuổi thọ dùng làm nhãn huấn luyện, đổi định nghĩa là đổi nhãn.
- Quy định về độ bền pin, ví dụ Quy định pin của Liên minh châu Âu năm 2023: định nghĩa không thống nhất thì việc kiểm tra cũng không rõ ràng.

## 2. Tuổi thọ pin được tính như thế nào và chỗ nào có lựa chọn

Mọi con số tuổi thọ đều đi qua hai bước. Bước một, chuẩn hóa: trạng thái sức khỏe (SoH) ở chu kỳ n bằng dung lượng đo được ở chu kỳ đó chia cho một dung lượng tham chiếu. Bước hai, cắt ngưỡng: tuổi thọ (EOL, end-of-life) là chu kỳ đầu tiên mà SoH xuống dưới một ngưỡng, thường là 80%.

Mỗi thành phần trong hai bước đó là một lựa chọn, em gọi là một "trục định nghĩa":

| Trục định nghĩa | Các lựa chọn hay gặp | Vì sao làm tuổi thọ thay đổi |
|---|---|---|
| Mẫu số của SoH | Dung lượng danh định trên tài liệu của hãng; dung lượng đo ở chu kỳ đầu; trung bình vài chu kỳ đầu | Cell mới thường có dung lượng thật cao hơn danh định vài phần trăm, nên chia cho danh định thì cell có vẻ sống lâu hơn |
| Chu kỳ tham chiếu | Chu kỳ 1, bỏ vài chu kỳ đầu, trung bình k chu kỳ | Các chu kỳ đầu thường nhiễu hoặc chưa ổn định |
| Ngưỡng | 80%, 70%, 85% | Dịch ngưỡng thì điểm cắt dịch theo |
| Đại lượng | Dung lượng (Ah) hay năng lượng (Wh) | Điện áp trung bình giảm khi pin già, nên năng lượng thường giảm nhanh hơn dung lượng |
| Điều kiện đo | Đo ở dòng chậm (C/5) hay nhanh hơn (C/2) | Đo chậm lấy ra được nhiều dung lượng hơn; đây là khác biệt vật lý nên em báo riêng |
| Cách ước lượng điểm cắt | Lần đầu tiên dưới ngưỡng; phải dưới ngưỡng nhiều chu kỳ liên tiếp; làm trơn rồi mới cắt; nội suy | Dữ liệu nhiễu có thể chạm ngưỡng một lần rồi bật lên |

Có hai chi tiết kỹ thuật em giữ trong toàn bộ nghiên cứu:

- Tuổi thọ là một khoảng chứ không phải một điểm. Pin chỉ được đo ở các mốc rời rạc (bộ dữ liệu Iowa chỉ đo dung lượng mỗi tuần một lần), nên tuổi thọ thật nằm giữa lần đo cuối còn trên ngưỡng và lần đo đầu đã dưới ngưỡng.
- Cell dừng thử trước khi chạm ngưỡng không bị loại bỏ, mà được ghi là "tuổi thọ lớn hơn số chu kỳ đã chạy". Những cell này thường là cell bền nhất; bỏ chúng đi sẽ làm kết quả lệch.

Ví dụ thật trên một cell của bộ dữ liệu Severson: lấy ngưỡng 85% thì tuổi thọ là 453 chu kỳ, lấy ngưỡng 80% thì là 477 chu kỳ. Dữ liệu không đổi, chỉ đổi định nghĩa mà tuổi thọ lệch 24 chu kỳ.

## 3. Các công trình gần nhất và khoảng trống

| Công trình | Đã làm | Chưa làm |
|---|---|---|
| Lecu và cộng sự, 2026, tạp chí Batteries | So mẫu số danh định với dung lượng đo ban đầu và độ nhạy của cách ước lượng trên 124 cell Severson; đối chiếu phát biểu của hãng với số đo trên cell A123 | Chỉ một bộ dữ liệu; không so với độ chênh giữa các cell lặp |
| Preger và cộng sự, 2026, Journal of Electrochemical Energy Conversion and Storage | So mất dung lượng với mất năng lượng trên 12 bộ dữ liệu | Chỉ một trục; không so với độ chênh giữa các cell lặp |
| Dubarry và cộng sự, 2026, tạp chí Joule | Tỷ số năng lượng trên dung lượng phụ thuộc hóa học, chế độ vận hành, nhiệt độ và độ sâu xả | Chỉ trục dung lượng và năng lượng |
| Attia và cộng sự, 2022, Journal of The Electrochemical Society | Tổng quan về điểm gãy (knee) của đường suy giảm; cộng đồng chưa có định nghĩa knee chuẩn | Không xét định nghĩa tuổi thọ |

Em đã tìm các bài trích dẫn hai bài năm 2026 gần nhất (qua OpenAlex và Semantic Scholar, ngày 19/11/2026) và chưa thấy bài nào làm cùng việc. Em sẽ kiểm tra lại ngay trước khi khóa kế hoạch phân tích.

Điểm mới của hướng này là ghép ba việc chưa ai ghép: xét nhiều trục định nghĩa cùng lúc; trên nhiều bộ dữ liệu, phân tích riêng từng bộ; và so mức thay đổi với độ chênh tự nhiên giữa các cell lặp.

Vì sao chọn độ chênh giữa các cell lặp làm thước đo: một độ lệch tuyệt đối như "30 chu kỳ" tự nó không nói lên nhiều. Các cell cùng loại, cùng điều kiện thử vẫn có tuổi thọ khác nhau do sai khác khi chế tạo; đó là mức bất định không tránh được. Nếu đổi định nghĩa gây lệch nhỏ hơn mức này thì việc chọn định nghĩa không đáng lo trong thực tế. Nếu lớn hơn, lựa chọn của người phân tích đang ảnh hưởng mạnh hơn cả biến thiên của chính sản phẩm, và đó là lý do để chuẩn hóa.

## 4. Mục tiêu và giả thuyết

| Mục tiêu | Câu hỏi | Giả thuyết và tiêu chí đạt | Vai trò |
|---|---|---|---|
| 1. Đo độ lệch | Đổi từng trục định nghĩa thì tuổi thọ lệch bao nhiêu, theo từng bộ dữ liệu? | H1: không tính việc đổi ngưỡng, độ rộng tương đối của tuổi thọ (lớn nhất trừ nhỏ nhất, chia trung vị) ở nhóm 10% cell nhạy nhất đạt ít nhất 5%, ở ít nhất 2 trong 3 bộ dữ liệu | Chính |
| 2. So với độ chênh tự nhiên | Độ lệch đó có lớn hơn độ chênh giữa các cell lặp không? | H2: có ít nhất một trục (không phải ngưỡng) mà tỷ số độ lệch trên độ lệch chuẩn giữa các cell lặp có trung vị lớn hơn 1 và cận dưới khoảng tin cậy 95% lớn hơn 1, ở ít nhất 2 bộ dữ liệu | Chính, phần mới nhất |
| 3. Lệch ở đâu | Lệch lớn nhất ở giai đoạn sống nào và chế độ vận hành nào? | H5 (theo giai đoạn) và H6 (theo tốc độ sạc, độ sâu xả); ở dạng mô tả và thăm dò | Phụ |
| 4. Khi nào kết luận bị lật | Với dung sai từ 0 đến 20%, khi nào kết luận về phát biểu chắc chắn lật, khi nào chỉ có thể lật? | Đo mô tả, vẽ thành đường | Phụ |
| 5. Xác nhận và công bố | Kết quả có lặp lại trên bộ dữ liệu giữ kín không? | H4: độ rộng trên bộ xác nhận nằm trong vùng dự đoán đã ghi trước từ ba bộ phát triển | Chính |

Ngoài ra, việc đổi ngưỡng (ví dụ 80% sang 85%) được báo riêng ở dạng mô tả (H3), vì độ lệch do đổi ngưỡng là hiển nhiên và phát biểu của hãng thường đã nêu ngưỡng. Câu hỏi đáng giá là các lựa chọn "ẩn" còn làm lệch bao nhiêu khi ngưỡng đã cố định.

Lý do dùng nhóm 10% cell nhạy nhất thay vì trung bình: vấn đề thực tế nằm ở những cell nhạy. Trung bình có thể nhỏ, nhưng nếu một phần mười số cell lệch trên 5% thì việc so sánh trên các cell đó không đáng tin.

Mốc kiểm tra cuối tháng 1/2027 đạt khi giả thuyết 1 và 2 cùng đạt, kèm điều kiện một trục (không phải ngưỡng) giải thích ít nhất 25% phương sai. Các con số 5%, 25% và 1 đã ghi trước và sẽ không sửa sau khi xem kết quả.

### Hướng mở rộng: giai đoạn sống và chế độ vận hành

Đây là phần em bổ sung ngày 19/11/2026 sau khi khảo sát tài liệu.

**Theo giai đoạn sống (H5).** Gần điểm cắt, SoH giảm gần như tuyến tính với một độ dốc nào đó. Dịch ngưỡng một lượng nhỏ thì điểm cắt dịch một lượng xấp xỉ bằng lượng dịch ngưỡng chia cho độ dốc. Vì vậy ở đoạn đường cong còn phẳng (trước điểm gãy), chỉ dịch ngưỡng 1% có thể làm tuổi thọ dịch rất nhiều chu kỳ; ở đoạn đã dốc (sau điểm gãy), tuổi thọ gần như không đổi. Ở cell Severson nói trên, 5% ngưỡng chỉ làm dịch 24 chu kỳ vì điểm cắt nằm ở đoạn rất dốc.

Phần này là hệ quả toán học, không phải phát hiện, và em đã ghi rõ như vậy trong kế hoạch. Câu hỏi thật là tỷ số so với độ chênh giữa các cell lặp có thay đổi theo giai đoạn không, vì độ chênh giữa các cell cũng thay đổi: các cell thường bám sát nhau lúc mới và tỏa ra khi đã già. Câu hỏi thứ hai là các trục ước lượng (làm trơn, số chu kỳ liên tiếp) không theo công thức đơn giản trên, nên phải đo mới biết.

Em chia giai đoạn theo hai cách, ghi trước khi phân tích: theo độ dốc tại điểm cắt (chia ba nhóm bằng nhau trong từng bộ dữ liệu), và theo điểm cắt nằm trước hay sau điểm gãy. Điểm gãy được xác định bằng ít nhất hai phương pháp đã công bố: phương pháp Bacon–Watts (Fermín-Cueto và cộng sự, 2020) và phương pháp Kneedle (Satopää và cộng sự, 2011), kiểm tra thêm bằng phương pháp phân giác và phương pháp tỷ số tiếp tuyến. Em báo mức bất đồng giữa các phương pháp và số cell không có điểm gãy, không loại các cell đó.

**Theo chế độ vận hành (H6).** Bộ dữ liệu Iowa có 63 nhóm điều kiện thử. Em chia theo tốc độ sạc (không quá 1C, từ 1C đến 2C, trên 2C) và độ sâu xả trung bình (dưới 40%, từ 40% đến 80%, trên 80%). Các điểm cắt này là đề xuất, sẽ chốt cùng chuyên gia trước khi phân tích. Bộ Severson được chia theo quy trình sạc nhanh.

Có ba giới hạn em nêu trước:

- Ở bộ Severson, sạc càng nhanh thì pin càng già nhanh và điểm gãy càng sớm, nên giai đoạn và chế độ bị trộn vào nhau. Em chỉ báo song song, không kết luận nguyên nhân.
- Mỗi nhóm của bộ Iowa chỉ có 3 đến 4 cell, nên khoảng tin cậy theo từng tầng sẽ rộng. Nếu khoảng tin cậy chồng nhau thì em không diễn giải là có khác biệt.
- Bộ dữ liệu xác nhận chỉ có một điều kiện thử, nên không xác nhận được H5 và H6. Vì vậy hai giả thuyết này chỉ ở dạng mô tả và thăm dò, không quyết định bài đạt hay không.

## 5. Dữ liệu

| Vai trò | Bộ dữ liệu | Số cell | Đặc điểm | Trạng thái |
|---|---|---:|---|---|
| Phát triển | Severson và cộng sự, 2019 (Nature Energy) | 131 đã đọc, cần thêm 40 | Cell A123 dạng trụ, nhiều quy trình sạc nhanh, đo mỗi chu kỳ | Đọc từ file gốc có kiểm mã băm; một file tải về bị thiếu, cần tải lại |
| Phát triển | Iowa State University (ISU-ILCC, Li và cộng sự, 2023) | 251 | 63 nhóm điều kiện, đo dung lượng định kỳ hằng tuần ở C/5 và C/2 | Đã trích bảng điều kiện 63 nhóm từ phụ lục tài liệu gốc |
| Phát triển | Đại học Oxford, bộ 1 | 8 | Cell dạng túi, chu kỳ lái xe, đo đặc tính mỗi 100 chu kỳ; 8 cell cùng một điều kiện | Đã đọc; khoảng tin cậy tính bằng lấy lại từng cell, sẽ rộng vì chỉ có 8 cell |
| Xác nhận | Samsung INR18650-25R (Mendeley Data) | 28 | Một điều kiện thử | Chưa tải; chỉ mở sau khi khóa kế hoạch |

Giấy phép: Severson và Iowa theo CC BY 4.0 (em đã kiểm tra trang dữ liệu Severson ngày 19/11/2026), Oxford theo ODbL, bộ xác nhận theo CC BY 4.0.

Ba nguyên tắc về dữ liệu:

- Không gộp các bộ dữ liệu. Mỗi bộ khác hóa học, kích thước cell và lịch đo; gộp lại thì bộ lớn nhất sẽ áp đảo. Kết quả chỉ được coi là tổng quát nếu lặp lại riêng trên từng bộ.
- Không so số chu kỳ giữa các bộ, vì đơn vị thời gian khác nhau (chu kỳ, tuần, mốc 100 chu kỳ). Do đó độ rộng được tính tương đối, chia cho trung vị.
- Các cell cùng nhóm không độc lập với nhau, nên khoảng tin cậy được tính bằng bootstrap lấy lại cả nhóm (2000 lần lặp, cố định hạt giống ngẫu nhiên); riêng Oxford chỉ có một nhóm nên lấy lại từng cell. Em báo độ lớn hiệu ứng kèm khoảng tin cậy, không báo p-value.

## 6. Phương pháp

Quy trình gồm sáu bước:

1. Đọc dữ liệu có kiểm mã băm, áp quy tắc loại cell. Với Severson theo đúng danh sách loại của tác giả; với Iowa và Oxford em sẽ viết quy tắc trước khi chạy.
2. Viết một chương trình tính tuổi thọ có tham số: nhận vào một bộ định nghĩa và một cell, trả ra khoảng tuổi thọ và trạng thái "chưa chạm ngưỡng".
3. Quét các định nghĩa theo hai cách: đổi một trục mỗi lần (để biết độ lệch đến từ trục nào) và đổi tất cả tổ hợp (để thấy các trục tác động lẫn nhau).
4. Tính các thước đo: độ rộng tương đối, tỷ số so với độ chênh giữa các cell lặp, số cell đổi trạng thái chạm ngưỡng, và hệ số tương quan thứ hạng Kendall (thứ tự cell nào bền hơn có giữ nguyên khi đổi định nghĩa không).
5. Chia tầng theo giai đoạn và chế độ như mục 4.
6. Vẽ đường "kết luận bị lật theo dung sai": tạo một lưới phát biểu giả định (tỷ số phát biểu trên tuổi thọ từ 0,5 đến 1,5), quét dung sai từ 0 đến 20%. Kết luận "chắc chắn lật" khi khoảng tuổi thọ theo hai định nghĩa nằm hẳn về hai phía ranh giới phù hợp; "có thể lật" khi hai khoảng chồng qua ranh giới. Ví dụ: hãng ghi 1000 chu kỳ, dung sai 10%, ranh giới là 900 chu kỳ; định nghĩa thứ nhất cho tuổi thọ trong khoảng 880 đến 890, định nghĩa thứ hai cho 905 đến 915, vậy kết luận chắc chắn lật. Em không đưa ra một con số "tỷ lệ lật" duy nhất, vì nó phụ thuộc hoàn toàn vào lưới phát biểu tự chọn.

Mỗi cách định nghĩa chỉ được đưa vào nếu có ít nhất hai nguồn độc lập sử dụng (sổ tay thử nghiệm USABC, các bài báo và tài liệu mô tả bộ dữ liệu). Các tiêu chuẩn IEC 61960-3, IEC 62660-1 và Quy định pin của Liên minh châu Âu em chưa đọc được bản gốc (IEC phải trả phí, trang EUR-Lex không tải được), nên hiện chưa dùng làm căn cứ. Việc này để tránh tự chọn những định nghĩa làm phồng độ lệch. Hiện có 18 trên 28 lựa chọn (64%) có đủ hai nguồn, hoặc 14 trên 28 (50%) nếu chỉ tính nguồn đã đọc toàn văn; mục tiêu là 70% trước khi khóa kế hoạch, tính trên cả 28 lựa chọn theo cách đếm thứ nhất và luôn báo kèm cách đếm chặt. Em cũng đưa vào hai định nghĩa vô lý có chủ đích (lấy chu kỳ cuối làm tham chiếu, ngưỡng 50%) để kiểm tra rằng phương pháp phát hiện được độ lệch lớn khi nó thật sự có.

## 7. Kiểm chứng tính đúng của phép tính và kiểm định kết luận

Em tách hai câu hỏi. Kiểm chứng (verification) hỏi "phép tính có đúng như mình định làm không". Kiểm định (validation) hỏi "kết luận có đúng và có tổng quát không".

| Kiểm chứng phép tính | Cách làm | Lỗi nó chặn | Trạng thái |
|---|---|---|---|
| Toàn vẹn dữ liệu | Kiểm mã băm SHA-256 trước khi đọc mọi file | File hỏng, tải thiếu, nhầm phiên bản | Đã làm; nhờ đó phát hiện một file Severson bị thiếu |
| Bộ đọc đúng | Tái tạo con số tuổi thọ do chính tác giả bộ dữ liệu công bố | Đọc sai cột, lệch chỉ số chu kỳ, sai đơn vị | Đã đạt: 43 trên 43 cell và 39 trên 39 cell khớp, sai không quá 1 chu kỳ |
| Chương trình tính đúng | Chạy trên đường suy giảm tổng hợp đã biết trước tuổi thọ; kiểm công thức lượng dịch ngưỡng chia độ dốc | Lỗi lệch một vị trí khi cắt ngưỡng, xử lý khoảng sai | Làm cùng chương trình, tháng 1/2027 |
| Phương pháp phân biệt được | Hai định nghĩa vô lý phải cho độ lệch lớn | Phương pháp "mù", trục nào cũng ra lệch nhỏ | Đã ghi trong kế hoạch |
| Chia giai đoạn vững | Điểm gãy bằng ít nhất hai phương pháp | Kết quả chỉ là sản phẩm của một thuật toán | Có bài gốc của bốn phương pháp (mới đọc tóm tắt) và bài tổng quan của Attia (đã đọc toàn văn) |
| Chạy lại được | Chạy lại trên môi trường mới, cố định hạt giống, ghi mã băm khi khóa | "Chỉ chạy được trên máy em" | Quy trình đã dùng ở đề tài môn học |

| Kiểm định kết luận | Cách làm | Trạng thái |
|---|---|---|
| Không chỉnh sau khi xem | Viết và khóa trước giả thuyết, ngưỡng, điểm cắt tầng, tham số làm trơn; mọi thay đổi sau khi khóa ghi rõ là "sai khác so với kế hoạch" kèm lý do | Đã có bản nháp; còn một số mục chờ chuyên gia |
| Định nghĩa hợp lệ | Hai nguồn độc lập cho mỗi lựa chọn; chuyên gia pin ký xác nhận | 64%; chưa có chuyên gia |
| Lặp lại ngoài dữ liệu đã xem | Bộ dữ liệu Samsung chỉ mở sau khi khóa | Chưa tải |
| Nhất quán với công trình trước | Trục dung lượng và năng lượng phải cùng chiều với Preger và Dubarry; hai mẫu số trên Severson phải khớp Lecu | Đã đọc toàn văn Preger và Lecu, nhưng chưa trích được số trong bảng của Lecu nên phép so khớp này còn phải làm; Dubarry mới đọc tóm tắt |
| Đánh giá độc lập | Chuyên gia, thầy/cô, phản biện tạp chí | Chưa có |

Lý do bài này đặc biệt cần khóa kế hoạch trước: bài nói rằng người phân tích có nhiều lựa chọn và mỗi lựa chọn cho kết quả khác nhau. Nếu chính em chọn ngưỡng hay điểm cắt sau khi xem kết quả, em mắc đúng lỗi mà bài đang chỉ ra.

## 8. Kết quả sơ bộ đã có

Trước khi viết kế hoạch, em đã chạy thăm dò trên cả ba bộ phát triển. Vì đã nhìn dữ liệu, mọi kết quả trên ba bộ này sẽ được ghi là thăm dò; chỉ bộ xác nhận mới mang tính kiểm định.

- Bộ Severson, một đợt thí nghiệm 47 cell, trong đó 39 cell chạm ngưỡng 80%: đổi mẫu số dung lượng làm tuổi thọ lệch trung vị 2 chu kỳ, tối đa 35 chu kỳ; đổi ngưỡng từ 80% sang 85% làm lệch trung vị 26 chu kỳ.
- Cũng trên đợt này, khi so với độ chênh giữa các cell lặp cùng quy trình sạc, các trục mẫu số, chu kỳ tham chiếu và cách ước lượng đều cho tỷ số trung vị không quá 0,06; chỉ trục ngưỡng đạt khoảng 1.
- Bộ Iowa: 251 cell, mỗi cell có từ 2 đến 80 lần đo dung lượng định kỳ (trung vị 19); dung lượng đo ở C/5 giảm trung vị 52,79%.

Hệ quả em nói thẳng: trên bộ Severson, giả thuyết 2 nhiều khả năng không đạt, vì cell Severson có dung lượng ban đầu sát danh định và đường suy giảm cắm rất dốc quanh 80%. Kết quả của bài phụ thuộc vào bộ Iowa và Oxford, nơi đường suy giảm thoải hơn. Nếu kết quả đúng như vậy, đó lại là một kết luận có ích: độ nhạy của định nghĩa phụ thuộc vào hình dạng đường suy giảm, và phần phân tích theo giai đoạn sẽ giải thích điều đó.

## 9. Điều kiện cần, điều kiện đủ và các kịch bản

Điều kiện cần (thiếu một trong số này thì dừng hoặc hạ mục tiêu):

1. Một chuyên gia pin đọc và ký bộ định nghĩa, hạn mềm 15/12/2026, muộn nhất 31/01/2027.
2. Ít nhất 70% lựa chọn định nghĩa có hai nguồn độc lập, hoặc loại các lựa chọn thiếu nguồn và ghi rõ.
3. Tải lại file Severson bị thiếu và tải bộ dữ liệu xác nhận.
4. Giấy phép dữ liệu cho phép dùng và công bố kết quả (đã kiểm như mục 5).
5. Chưa có bài tương đương được công bố.
6. Đề tài môn học hoàn thành trước; đến 31/12/2026 em chỉ dành tối đa một phần ba thời gian cho hướng này.

Điều kiện đủ, theo từng mốc kiểm tra:

| Mốc | Điều kiện | Nếu đạt | Nếu không đạt |
|---|---|---|---|
| 31/01/2027 | Giả thuyết 1 và 2 cùng đạt, kèm một trục (không phải ngưỡng) giải thích ít nhất 25% phương sai | Viết bài đầy đủ | Viết bài ngắn (short communication) |
| 28/02/2027 | Kết quả lặp lại trên bộ xác nhận | Kết luận tổng quát | Trình bày như nghiên cứu điển hình trên 3 bộ dữ liệu |
| 01/03/2027 | Có người chấm thứ hai cho phần đối chiếu phát biểu thật | Giữ phần này | Bỏ (em đang nghiêng về bỏ, vì Lecu và cộng sự đã làm trên cell A123) |
| 15/04/2027 | Bản thảo hoàn chỉnh và chạy lại sạch | Nộp tạp chí | Đăng bản preprint và một bài dữ liệu (Data in Brief) |

Ba kịch bản thực tế:

- Tốt: giả thuyết 2 đạt trên Iowa và Oxford (khoảng tin cậy của Oxford rộng vì chỉ 8 cell, nên đây là kịch bản khó), không đạt trên Severson, và lặp lại trên bộ xác nhận. Kết luận là độ nhạy phụ thuộc hình dạng đường suy giảm.
- Trung bình: giả thuyết 1 đạt, giả thuyết 2 không đạt. Kết luận là định nghĩa làm tuổi thọ lệch đo được nhưng nhỏ hơn độ chênh tự nhiên. Đây là kết quả âm có ích, viết thành bài ngắn.
- Xấu: không có chuyên gia đúng hạn. Dừng ở báo cáo kỹ thuật kèm bảng tuổi thọ theo từng định nghĩa cho mọi cell, công bố dạng bài dữ liệu.

Trong cả ba kịch bản đều có sản phẩm công bố được.

## 10. Kế hoạch thực hiện

![Hình 2. Lộ trình 6 tháng: công việc, sản phẩm mẫu và nguồn lực từng tháng; phần giai đoạn sống và chế độ vận hành với dữ liệu thật (một cell Severson và 63 nhóm điều kiện của bộ Iowa); các công trình mà nghiên cứu dựa trên; đóng góp khoa học dự kiến và các mốc kiểm tra. Ảnh thiết bị chỉ để minh họa, lấy từ Wikimedia Commons với giấy phép ghi ở chân hình.](hinh_de_xuat_2026-11-20/hinh2_lo_trinh_6_thang.png)

| Thời gian | Công việc | Sản phẩm | Giờ ước lượng |
|---|---|---|---|
| Tháng 11/2026 | Sửa bộ đọc Iowa, khóa môi trường, bộ đọc Severson có kiểm mã băm, bảng điều kiện Iowa, đọc toàn văn hai bài gần nhất, khảo sát hướng giai đoạn và chế độ (đã xong); tải lại file Severson | Bộ đọc dữ liệu, bảng điều kiện | Phần lớn đã dùng |
| 26/11 đến 31/12/2026 | Nâng bảng nguồn lên 70%; chốt tập định nghĩa chính và mở rộng; chốt điểm cắt tầng và tham số làm trơn; viết quy tắc loại cell; hoàn chỉnh kế hoạch phân tích; chuyên gia ký | Bảng nguồn, kế hoạch phân tích | Phần còn lại của trần 25 đến 35 giờ, trần này tính cho cả tháng 11 và tháng 12 (không quá một phần ba thời gian) |
| Tháng 1/2027 | Viết chương trình tính tuổi thọ có tham số và kiểm thử; phân tích trên 3 bộ phát triển; giả thuyết 1, 2, 3; chia tầng giai đoạn và chế độ; đường kết luận bị lật | Bảng kết quả, hình theo tầng | 40 đến 70 |
| Tháng 2/2027 | Khóa kế hoạch (một lần lưu chứa kế hoạch, bảng nguồn, mã nguồn và mã băm dữ liệu); mở bộ xác nhận; giả thuyết 4 | Kết quả xác nhận | 20 đến 40 |
| Tháng 3/2027 | Gói chạy lại, danh mục những gì một bài về tuổi thọ phải ghi rõ, bảng tuổi thọ theo từng định nghĩa; viết bản thảo | Bản thảo, gói chạy lại | 25 đến 45 |
| Tháng 4/2027 | Chạy lại sạch; thầy/cô và chuyên gia đọc; nộp tạp chí và đăng preprint | Bài nộp | 15 đến 25 |

Tổng thời gian là ước lượng sơ bộ, chưa đo thực tế: khoảng 106 đến 192 giờ cho phần lõi, 116 đến 216 giờ nếu tính phần xác nhận, cộng thêm 15 đến 25 giờ cho phần giai đoạn và chế độ.

Tạp chí dự kiến (em chưa kiểm tra kỹ trên trang tạp chí): Journal of Energy Storage hoặc Batteries & Supercaps; dự phòng là tạp chí Batteries; nếu chỉ công bố bảng dữ liệu thì Data in Brief.

## 11. Nguồn lực và rủi ro

Nguồn lực:

- Người: em thực hiện chính; một chuyên gia pin (ký bộ định nghĩa, duyệt điểm cắt và tham số); thầy/cô hoặc đồng tác giả đọc bản thảo.
- Dữ liệu: bốn bộ dữ liệu công khai, không cần đo mới.
- Tính toán: máy tính xách tay hiện có, không cần GPU; môi trường Python đã khóa phiên bản.
- Văn liệu: một số bài phải trả phí.

| Rủi ro | Khả năng | Tác động | Cách giảm |
|---|---|---|---|
| Không tìm được chuyên gia pin | Trung bình | Cao | Xin thầy/cô giới thiệu ngay; xem phương án ở mục 12 |
| Giả thuyết 2 không đạt trên phần lớn dữ liệu | Trung bình | Trung bình | Đường lui là bài ngắn, đã ghi trước |
| Bảng nguồn không đạt 70% | Trung bình | Trung bình | Loại các lựa chọn thiếu nguồn và ghi rõ |
| Có bài tương đương được công bố | Thấp | Cao | Kiểm tra lại văn liệu trước khi khóa kế hoạch |
| Bộ dữ liệu xác nhận có vấn đề | Thấp đến trung bình | Trung bình | Chuyển sang nghiên cứu điển hình trên 3 bộ |
| Phạm vi phình ra | Trung bình | Cao | Mọi phần thêm ngoài kế hoạch đã khóa chuyển sang bài sau |
| Đề tài môn học bị trễ | Thấp | Cao | Giới hạn một phần ba thời gian đến 31/12 |

Những phần em chủ động không làm trong bài này: định nghĩa trạng thái sạc (SoC), vì không bộ dữ liệu nào có giá trị SoC chuẩn để so; lão hóa khi lưu trữ ở SoC cao, vì cần bộ dữ liệu khác và định nghĩa tuổi thọ theo thời gian (để sang nghiên cứu sau); dự đoán tuổi thọ bằng học máy; suy từ cell lên pack.

## 12. Đề xuất hợp tác với anh Võ Duy Thanh (xin ý kiến thầy/cô)

Phần này chưa nằm trong kế hoạch phân tích. Em chỉ đưa ra để xin ý kiến, và sẽ không thay đổi kế hoạch nếu chưa được thầy/cô đồng ý. Nội dung dưới đây em tóm tắt từ bản đề cương anh Thanh gửi; em chưa trao đổi chi tiết với anh và các thầy hướng dẫn của anh.

### 12.1 Nghiên cứu của anh Thanh

Anh Võ Duy Thanh (VinUniversity, hướng dẫn bởi TS. Ahmad Hajjar và TS. Phạm Hải Hưng) nghiên cứu ngưỡng điện thế chống lithium plating khi thiết kế quy trình sạc nhanh.

Về vật lý: khi sạc, ion lithium chèn vào lớp graphite của điện cực âm. Nếu điện thế điện cực âm (so với Li/Li⁺) tụt xuống dưới 0 V, lithium có xu hướng đóng thành kim loại trên bề mặt thay vì chèn vào graphite. Hiện tượng này dễ xảy ra khi sạc nhanh, ở nhiệt độ thấp và trạng thái sạc cao, gây mất dung lượng, làm dày lớp SEI, và trường hợp nặng có thể gây chập trong. Không đo trực tiếp được điện thế này trong cell thương mại, nên các nghiên cứu dùng mô hình vật lý để ước lượng và đặt một ngưỡng làm ràng buộc khi tối ưu quy trình sạc. Ngưỡng là quy ước: có bài dùng 0 mV, có bài dùng 20 hoặc 40 mV.

Đề cương của anh Thanh có hai câu hỏi: (1) mô hình vật lý đã hiệu chỉnh bằng dữ liệu suy giảm dung lượng gợi ý ngưỡng bao nhiêu, so với ngưỡng cố định 0 và 15 mV; (2) các quy trình sạc tối ưu theo từng ngưỡng hoạt động thế nào khi chạy dài hạn, về thời gian sạc, nguy cơ plating và mức suy giảm. Phương pháp: cell lăng trụ thương mại 122 Ah trên hệ thử Arbin; mô hình điện hóa, nhiệt và lão hóa trên PyBaMM; tối ưu quy trình sạc bằng thuật toán iL-SHADE; chạy chu kỳ dài hạn với phép đo định kỳ (dung lượng, điện trở trong một chiều), rồi phân tích điện cực bằng SEM và XPS. Kết quả mô phỏng sơ bộ: thời gian sạc 26 đến 30 phút tùy ngưỡng; phần thực nghiệm dài hạn đang chạy.

### 12.2 Vì sao hai hướng ghép được với nhau

Hai hướng hỏi cùng một kiểu câu hỏi: một ngưỡng chọn theo quy ước làm thay đổi kết luận khoa học đến mức nào. Ở nghiên cứu của anh Thanh, ngưỡng nằm ở đầu vào (ràng buộc khi thiết kế quy trình sạc). Ở nghiên cứu của em, ngưỡng nằm ở đầu ra (định nghĩa dùng để đánh giá lão hóa).

Chỗ nối cụ thể nhất là câu hỏi thứ hai của anh. Kết luận dự kiến là "quy trình theo ngưỡng suy từ mô hình giữ dung lượng tốt hơn". Đó chính là loại phát biểu mà nghiên cứu của em kiểm tra: kết luận có giữ nguyên không khi đổi mẫu số của SoH, đổi dung lượng sang năng lượng, đổi cách đo định kỳ, hay đo lão hóa bằng điện trở thay vì dung lượng. Ngoài ra, bộ dữ liệu Severson mà em dùng cũng là pin sạc nhanh với nhiều quy trình sạc khác nhau, và cùng nhóm tác giả đã công bố việc tối ưu quy trình sạc nhanh trên dữ liệu này (Attia và cộng sự, 2020, Nature), nên kết quả của em trên Severson có thể làm đối chứng cho dữ liệu của anh.

### 12.3 Bốn phương án kết hợp, xếp theo giá trị trên chi phí

1. **Khóa trước cách đánh giá lão hóa cho phần thí nghiệm dài hạn** (chi phí thấp, làm được sớm). Phần dài hạn của anh đang chạy và chưa có kết quả, nên vẫn kịp ghi trước: dùng chỉ số giữ dung lượng nào, mẫu số là gì, đo định kỳ ở dòng nào, so các quy trình tại số chu kỳ nào, và nếu cell chưa xuống 80% thì xử lý ra sao (báo "chưa chạm ngưỡng" hay ngoại suy). Em đóng góp mẫu kế hoạch phân tích và bảng định nghĩa đã có nguồn. Việc này làm kết luận của anh khó bị phản biện về chỗ "chọn chỉ số sau khi xem kết quả".
2. **Kiểm độ vững của thứ hạng các quy trình sạc** (giá trị cao nhất, làm khi có dữ liệu dài hạn). Em áp toàn bộ tập định nghĩa đã đăng ký lên dữ liệu đo định kỳ của anh, thêm định nghĩa theo điện trở trong vì anh có đo đại lượng này, rồi báo thứ hạng các quy trình (hệ số Kendall) và kết luận "ngưỡng suy từ mô hình tốt hơn 0 mV" có giữ nguyên không. Giữ nguyên thì kết luận của anh vững hơn hẳn; lật thì đó là thông tin quan trọng cho cả hai bên.
3. **Độ nhạy của chính ngưỡng suy từ mô hình** (cần anh chạy lại mô hình). Ngưỡng của anh được suy ra từ mô hình hiệu chỉnh bằng dữ liệu suy giảm dung lượng. Nếu đổi cách định nghĩa đại lượng dùng để hiệu chỉnh (đo ở C/5 hay dòng cao hơn, mẫu số danh định hay đo ban đầu) thì ngưỡng suy ra có dịch không, và dịch có đủ làm đổi quy trình sạc không. Đây là câu hỏi mới nhất của phần hợp tác, nhưng phụ thuộc vào thời gian chạy mô hình của anh.
4. **So khác biệt giữa các quy trình với độ chênh giữa các cell lặp.** Cell 122 Ah đắt nên mỗi quy trình nhiều khả năng chỉ có một hoặc vài cell. Khi đó chưa tách được khác biệt do quy trình khỏi khác biệt do từng cell. Em có thể đưa ra mức độ chênh giữa các cell lặp đo được trên dữ liệu công khai sạc nhanh làm mốc tham khảo (chỉ tham khảo, vì khác kích thước và có thể khác hóa học), hoặc gợi ý chạy lặp ít nhất hai cell cho hai quy trình quan trọng nhất nếu điều kiện cho phép.

### 12.4 Giới hạn và cách làm em đề xuất

- Dữ liệu của anh không công khai, cần thỏa thuận quyền sử dụng với anh và các thầy hướng dẫn, và không gộp với các bộ dữ liệu công khai.
- Dữ liệu dài hạn của cell lớn mất nhiều tháng, có thể chưa có trước khi em khóa kế hoạch vào tháng 2/2027. Vì vậy bài thứ nhất không phụ thuộc vào dữ liệu này, và không đổi giả thuyết H1 đến H6.
- Với một hoặc vài cell mỗi quy trình, phần kết hợp chỉ ở dạng mô tả, không tính được tỷ số so với độ chênh giữa các cell lặp trên chính dữ liệu đó.
- Nếu anh Thanh là đồng tác giả và góp ý bộ định nghĩa, việc ký xác nhận bộ định nghĩa vẫn cần thêm một chuyên gia độc lập.
- Trước 31/12/2026 em chỉ làm phương án 1 ở mức một buổi trao đổi và một bản mẫu, trong giới hạn một phần ba thời gian.

Em đề xuất: bài thứ nhất giữ nguyên kế hoạch; phương án 1 làm sớm như một đóng góp nhỏ cho nghiên cứu của anh; phương án 2 và 3 thành bài thứ hai (bài chung) khi có dữ liệu dài hạn.

Những điều em cần hỏi anh Thanh nếu thầy/cô đồng ý: hóa học của cell (giới hạn 3,65 V trong hình của anh gợi ý LFP, em cần xác nhận); mỗi quy trình có bao nhiêu cell; lịch và nội dung đo định kỳ (dòng đo dung lượng, điện trở đo ở trạng thái sạc nào, có đường điện áp theo dung lượng không); dự kiến chạy bao nhiêu chu kỳ và khi nào có dữ liệu; anh định nghĩa giữ dung lượng và tuổi thọ thế nào; quyền sử dụng dữ liệu; anh và các thầy hướng dẫn có quan tâm không.

## 13. Đóng góp khoa học dự kiến

1. Một bộ định nghĩa tuổi thọ hợp lệ, mỗi định nghĩa có ít nhất hai nguồn độc lập và được chuyên gia xác nhận, chia thành tập chính và tập mở rộng.
2. Phân rã độ nhạy tuổi thọ theo các trục định nghĩa, đo lường và ước lượng trên ba bộ dữ liệu (không gộp), có báo theo giai đoạn sống và chế độ vận hành.
3. So sánh độ lệch do định nghĩa với độ chênh tự nhiên giữa các cell giống nhau, kèm đường cho biết khi nào kết luận về phát biểu thật sự bị lật.
4. Kết quả được xác nhận trên bộ dữ liệu giữ kín, cùng danh mục những gì một bài về tuổi thọ pin phải ghi rõ, bảng tuổi thọ theo từng định nghĩa cho mọi cell, và gói chạy lại.

## 14. Các điểm em xin ý kiến thầy/cô

1. Thầy/cô có đồng ý với hướng nghiên cứu và phạm vi như trên không, đặc biệt là phần mở rộng theo giai đoạn sống và chế độ vận hành?
2. Thầy/cô có thể giới thiệu một chuyên gia pin, hoặc nhận vai trò đồng tác giả để xác nhận bộ định nghĩa không?
3. Thầy/cô thấy việc hợp tác với anh Võ Duy Thanh theo mục 12 (giữ bài thứ nhất độc lập, bài chung làm sau) có phù hợp không?
4. Em có nên công bố kế hoạch phân tích đã khóa lên một nơi công khai như OSF không?
5. Thầy/cô có góp ý về tạp chí mục tiêu không?

## Ghi chú

Trong quá trình chuẩn bị, em có sử dụng công cụ AI (Claude) để hỗ trợ tìm và tổng hợp tài liệu, viết mã đọc dữ liệu, vẽ hình và soạn tài liệu. Các ước lượng thời gian là ước lượng sơ bộ, chưa đo thực tế. Kế hoạch chưa được chuyên gia pin đọc. Ảnh thiết bị trong Hình 2 chỉ để minh họa, không phải cell hay thiết bị của các bộ dữ liệu.
