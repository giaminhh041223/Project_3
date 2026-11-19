# Báo cáo tiến độ Project 3

Đề tài: Xây dựng ontology tích hợp bằng chứng thử nghiệm để kiểm tra tính nhất quán của hồ sơ kỹ thuật hệ thống lưu trữ năng lượng bằng pin (BESS)

Sinh viên thực hiện: ............................................

Giảng viên hướng dẫn: ............................................

Ngày báo cáo: 19/11/2026. Kỳ báo cáo: từ 28/10/2026 đến 19/11/2026 (gộp các tuần chưa nộp báo cáo).

## Tóm tắt

Trong kỳ này em đã hoàn thành phần lõi của đề tài, gồm: bộ kiểm tra hồ sơ kỹ thuật pin chạy ngoại tuyến, phần mở rộng ontology dựa trên BTO và BattINFO, một bộ hồ sơ đánh giá gồm 42 hồ sơ (10 hồ sơ lấy từ nguồn dữ liệu thật và 32 hồ sơ biến thể có kiểm soát), kết quả đánh giá, một chương trình demo và bản thảo báo cáo cuối kỳ. Các kết quả trong báo cáo này đều được chạy lại vào ngày 19/11/2026, ảnh chụp màn hình được đưa vào từng mục tương ứng.

Kết quả chính: khi chỉ kiểm tra cấu trúc hồ sơ (đủ trường, đúng kiểu dữ liệu), hệ thống bỏ sót gần hết lỗi và kết luận "nhất quán" cho 18 trên 19 trường hợp thực ra đang thiếu bằng chứng. Khi bổ sung kiểm tra đối tượng, đơn vị, điều kiện so sánh và mức bằng chứng, hệ thống phát hiện đủ 42 trên 42 lỗi đã cài trong tập kiểm tra. Ở mục 5 em giải thích vì sao kết quả này chưa đủ để kết luận hệ thống đúng ngoài thực tế.

Song song, em bắt đầu một hướng nghiên cứu mở rộng (mục 6): đo xem kết luận về tuổi thọ pin thay đổi bao nhiêu khi đổi cách định nghĩa "hết tuổi thọ", trên nhiều bộ dữ liệu công khai.

## 1. Mục tiêu và phạm vi

Một hồ sơ kỹ thuật BESS thường gộp nhiều phát biểu thông số như dung lượng, điện áp, năng lượng, lấy từ nhiều nguồn khác nhau: tài liệu thông số của nhà sản xuất, báo cáo thử nghiệm, hoặc giá trị tính ra từ giá trị khác. Các phát biểu này nằm ở nhiều cấp (cell, module, pack, stack) và được đo ở nhiều điều kiện (nhiệt độ, tốc độ sạc xả, khoảng trạng thái sạc). Kiểm tra cấu trúc thông thường không phát hiện được những lỗi hay gặp hơn, ví dụ gán số liệu cấp cell cho cả pack, so hai giá trị đo ở hai nhiệt độ khác nhau rồi kết luận là mâu thuẫn, hoặc dùng tài liệu thông số của hãng làm bằng chứng đo.

Đề tài trả lời ba câu hỏi:

1. Tái lập được những truy vấn nào của bài báo gốc về ontology thử nghiệm pin (Battery Testing Ontology, viết tắt BTO), và các sai khác đến từ đâu?
2. Mô hình liên kết hồ sơ với bằng chứng có trả lời được các câu hỏi về đối tượng, thông số, phép thử và nguồn không?
3. Kiểm tra thêm đối tượng và ngữ cảnh có giảm kết luận sai so với chỉ kiểm tra cấu trúc không?

Phạm vi em đề xuất (xin thầy/cô xác nhận): dữ liệu đo chỉ có ở cấp cell, gồm ba bộ dữ liệu công khai của Đại học Oxford, của nhóm Severson và cộng sự năm 2019, và của Đại học bang Iowa. Hồ sơ cấp pack và stack là hồ sơ BYD Battery-Box HVS, chỉ ở mức thông số công bố. Em không có số liệu đo cấp pack hay BESS, và hệ thống không tự suy từ cell lên pack.

## 2. Công việc đã hoàn thành trong kỳ

| Công việc | Kết quả | Mức hoàn thành |
|---|---|---|
| Ổn định phần ontology mở rộng | Sinh lại các tập con ontology từ mã hiện tại, sửa lỗi khiến file mô tả thay đổi sau mỗi lần chạy; các bộ kiểm tra ontology đều báo 0 lỗi | Đã chạy và kiểm tra |
| Chốt phạm vi môn học | Viết lại tài liệu mô tả dự án theo phạm vi ở mục 1 | Đã xong, chờ thầy/cô xác nhận |
| Viết giao thức đánh giá | Quy định cách gán nhãn, cách xử lý chỗ đặc tả chưa rõ, cách chia tập dữ liệu; lưu lại trước khi tạo hồ sơ | Đã xong |
| Tạo bộ hồ sơ đánh giá | 10 hồ sơ từ nguồn thật, 32 hồ sơ biến thể, chia thành tập phát triển và tập kiểm tra | Đã xong |
| Khóa bộ đánh giá | Ghi mã băm (hash) của toàn bộ dữ liệu, nhãn và mã nguồn trước lần chạy đầu tiên | Đã xong |
| Chạy đánh giá và phân tích lỗi | Bảng kết quả theo từng mức kiểm tra và từng nhóm lỗi | Đã xong |
| Sửa hai lỗi của bộ kiểm tra | Phát hiện qua tập phát triển, đã sửa và thêm kiểm thử tự động | Đã xong |
| Chương trình demo | Mở một hồ sơ, chạy kiểm tra, in từng kết luận kèm quy tắc, lý do và vị trí bằng chứng | Đã chạy được |
| Bản thảo báo cáo cuối kỳ | Bản Word 8 trang | Đang hoàn thiện |
| Chạy thử đóng gói | Lấy bản sao sạch của mã nguồn, cài lại môi trường từ danh sách thư viện đã khóa phiên bản, chạy lại toàn bộ và được kết quả trùng khớp | Đã chạy thử, lần cuối dự kiến 29/12 |

## 3. Đánh giá ontology và cách kiểm chứng

Em đánh giá theo bốn tầng, từ ontology gốc đến hệ thống kiểm tra và cuối cùng là khả năng chạy lại kết quả.

### 3.1 Tầng 1: Tái lập ontology gốc BTO

Cách làm. Bài báo BTO minh họa ontology bằng ba truy vấn SPARQL (Hình 9, 10 và 11 trong bài): truy vấn điều kiện môi trường, truy vấn thông số mẫu thử và truy vấn thông số thiết bị. Em lấy đúng phiên bản ontology công khai của tác giả, không sửa dữ liệu, chạy lại ba truy vấn rồi so từng dòng kết quả với ảnh kết quả trong bài. Phần kỳ vọng được chép từ ảnh vào một file riêng trước khi chạy, để không bị ảnh hưởng bởi kết quả máy trả về.

Bài gốc dùng công cụ suy luận thương mại Stardog mà em không có giấy phép. Vì vậy em dùng ba chế độ suy luận mở thay thế (suy luận RDFS thông thường, RDFS có sửa một luật gộp chuỗi ký tự, và OWL RL) và ghi rõ đây là đối chiếu chức năng, không tương đương với công cụ của tác giả. Em cũng kiểm tra tính nhất quán logic của ontology bằng bộ suy luận HermiT trong Protégé.

Kết quả. Ở chế độ chính, ba truy vấn khớp lần lượt 3/3, 7/8 và 6/6 dòng kỳ vọng, tổng cộng 16 trên 17 dòng. Em đã tìm ra nguyên nhân của các sai khác:

- Hình 11 trả thừa một dòng ở chế độ RDFS thông thường, do một luật của thư viện suy luận coi hai chuỗi ký tự giống nhau nhưng khác nhãn ngôn ngữ là một. Bỏ riêng luật đó thì khớp 6/6.
- Hình 10 có một dòng trong ảnh (đơn vị dòng điện fA) không có trong bất kỳ phiên bản dữ liệu công khai nào em đã quét (9 phiên bản), và có một dòng kết quả nằm trong dữ liệu nhưng không có trong ảnh. Em giữ nguyên, không xóa dòng hay sửa đơn vị để ép cho khớp.
- Khi khai báo đầy đủ kiểu cho các thuộc tính, HermiT báo ontology không nhất quán. Nguyên nhân là hai cá thể chiều dài và chiều rộng dùng chung một cá thể đơn vị, trong khi ontology nền EMMO quy định thuộc tính này chỉ trỏ tới một đối tượng duy nhất, nên bộ suy luận buộc hai cá thể là một và dẫn tới 50 = 70. Đây là một phát hiện về chính dữ liệu mẫu của bài báo.

Vì chưa dựng lại được môi trường của tác giả, em chỉ kết luận là tái lập ở mức đối chiếu chức năng, không gọi là tái lập đầy đủ.

![Hình 1. Chạy lại ba truy vấn của bài BTO ngày 19/11/2026. Mỗi cặp số trong mục figures là số dòng truy vấn trả về và số dòng khớp với ảnh trong bài: Hình 9 trả 3 dòng, khớp 3; Hình 10 trả 9 dòng, khớp 7 trên 8 dòng kỳ vọng; Hình 11 trả 6 dòng, khớp 6. Trạng thái PASS cho biết kết quả trùng với lần chạy đã lưu trước đó.](hinh_tien_do_2026-11-19/03_tai_lap_bto.jpg)

### 3.2 Tầng 2: Kiểm tra cấu trúc của ontology mở rộng

Phần mở rộng lấy một tập con của BTO và một tập con của BattINFO (ontology pin của châu Âu), cùng các ontology nền mà chúng phụ thuộc. Với ontology, tính đúng đắn không đo bằng một con số mà bằng các tính chất phải thỏa mãn. Em viết chương trình kiểm tra tự động cho từng tính chất:

| Tính chất cần kiểm | Cách kiểm | Kết quả |
|---|---|---|
| Mọi ontology được nhập (import) đều tìm được đúng file và đúng phiên bản | Đối chiếu địa chỉ và mã phiên bản khai báo trong từng file với file đã ghim | 47 import đều được phân loại: 21 khớp, 1 thuộc bộ khác, 5 khớp qua tên thay thế, 5 khác phiên bản có ghi lý do, 15 vắng có lý do |
| Mọi ràng buộc trong tập con đều trỏ tới thuật ngữ có định nghĩa | Duyệt từng ràng buộc và kiểm thuật ngữ đích có trong tập con | Tập con BTO: 711 bộ ba, 32/32 ràng buộc giải được. Tập con BattINFO: 2818 bộ ba, 212 lớp, 135/135 ràng buộc giải được, không có tham chiếu treo |
| Ánh xạ thuật ngữ có đủ địa chỉ, phiên bản và nguồn | Kiểm từng dòng của bảng ánh xạ | 49 dòng, không có lỗi |
| Dữ liệu đúng thì qua, dữ liệu sai thì bị bắt | Chạy các ràng buộc SHACL (ngôn ngữ ràng buộc hình dạng dữ liệu RDF) trên dữ liệu mẫu đúng và sai | Qua toàn bộ kiểm thử tự động |
| Ontology trả lời được các câu hỏi người dùng cần | Viết 8 câu hỏi năng lực (ví dụ thông số này thuộc đối tượng nào, đo bằng phương pháp gì, lấy từ nguồn nào) thành truy vấn SPARQL và kiểm câu trả lời | 8/8 câu, không có lỗi |
| Không có thay đổi ngoài ý muốn | Ghi mã băm của 183 file và so lại trước, sau mỗi lần sửa | Không file nào bị lệch |

Việc rà soát ánh xạ do em thực hiện, chưa có chuyên gia ontology độc lập duyệt.

![Hình 2. Chạy lại các chương trình kiểm tra ontology mở rộng ngày 19/11/2026: kiểm tra import (47 import được phân loại, không có tham chiếu treo), kiểm tra bảng ánh xạ (49 dòng), kiểm tra tập con BTO và BattINFO (711 và 2818 bộ ba, 32 và 135 ràng buộc), kiểm tra 8 câu hỏi năng lực, và kiểm tra mã băm 183 file. Tất cả đều báo 0 lỗi (Failures: 0).](hinh_tien_do_2026-11-19/02_kiem_tra_ontology.jpg)

### 3.3 Tầng 3: Đánh giá chức năng của hệ thống kiểm tra

Đây là tầng quan trọng nhất, trả lời câu hỏi thứ ba. Hệ thống kiểm tra gồm sáu quy tắc:

1. Kiểm trường bắt buộc: phát biểu có đủ đối tượng, đại lượng, giá trị, đơn vị, loại phát biểu và nguồn; các giá trị liệt kê phải hợp lệ; không được trùng mã.
2. Kiểm đơn vị và định nghĩa: đơn vị phải đúng thứ nguyên của đại lượng, chẳng hạn năng lượng phải là kWh hoặc Wh chứ không phải Ah; định nghĩa thông số phải hợp lệ (danh định, định mức, khả dụng, giới hạn, giá trị đo tham chiếu). Hệ thống không bao giờ tự đổi Ah sang kWh.
3. Kiểm đối tượng và cấp: đối tượng phải tồn tại, cấp phải hợp lệ, quan hệ "là thành phần của" không được tạo vòng. Hệ thống không tự suy từ cell lên pack.
4. Kiểm mức bằng chứng: bằng chứng phải đủ cho loại phát biểu và mục đích sử dụng. Ví dụ phát biểu "đo được" phải có bản ghi đo, không thể chỉ dựa vào tài liệu của hãng. Khi thiếu bằng chứng, hệ thống chỉ kết luận "thiếu bằng chứng", không bao giờ kết luận "mâu thuẫn".
5. Kiểm điều kiện so sánh: hai phát biểu phải cùng đối tượng, đại lượng, định nghĩa và có đủ các điều kiện bắt buộc (nhiệt độ, tốc độ sạc xả) nằm trong dung sai.
6. Phát hiện mâu thuẫn: chỉ khi hai phát biểu so sánh được, hệ thống mới xét giá trị có lệch quá dung sai cho phép hay không.

Mỗi kết luận có một trong bốn trạng thái: nhất quán (trong phạm vi các quy tắc đã kiểm), mâu thuẫn, thiếu bằng chứng, và không so sánh được. Điểm khác biệt chính của đề tài là tách rõ "không so sánh được" và "thiếu bằng chứng" khỏi "mâu thuẫn".

Thiết kế bộ đánh giá. Để tránh tự đánh giá thiên lệch, em làm theo thứ tự cố định và lưu từng bước vào lịch sử phiên bản của mã nguồn:

1. Viết giao thức và bộ tiêu chí gán nhãn trước khi tạo hồ sơ.
2. Tạo dữ liệu đầu vào của các hồ sơ, chưa có nhãn.
3. Viết nhãn kỳ vọng cho từng hồ sơ dựa trên bộ tiêu chí, không chạy hệ thống trước.
4. Khóa toàn bộ dữ liệu, nhãn và mã nguồn bằng mã băm.
5. Sau đó mới chạy hệ thống. Chương trình đánh giá tự kiểm mã băm và từ chối chạy nếu có file bị sửa.

![Hình 3. Quy trình đánh giá năm bước. Nhãn kỳ vọng được viết và khóa trước khi hệ thống chạy lần đầu, nên kết quả không thể bị điều chỉnh sau khi đã xem.](hinh_tien_do_2026-11-19/so_do_quy_trinh.png)

Bộ hồ sơ gồm hai loại:

- 10 hồ sơ từ nguồn thật: tài liệu thông số cell A123 (loại cell dùng trong bộ dữ liệu Severson) so với dung lượng đo được; tài liệu của bộ dữ liệu Oxford và một bài báo thứ cấp so với dung lượng đo ở tốc độ 1C; tài liệu của bộ dữ liệu Iowa so với dung lượng đo ở tốc độ C/5; tài liệu thông số BYD HVS 5.1 và giá trị năng lượng stack tính từ module. Mỗi số đo đều ghi vị trí chính xác trong file gốc và mã băm của file, một số giá trị em đã đối chiếu trực tiếp với file dữ liệu gốc.
- 32 hồ sơ biến thể có kiểm soát: mỗi hồ sơ lấy một hồ sơ thật làm gốc và sửa đúng một chỗ. Trong đó 23 hồ sơ cài một lỗi thuộc sáu nhóm (thiếu trường; sai kiểu hoặc sai đơn vị; gán sai cấp đối tượng; nhầm giữa số công bố và số đo; khác điều kiện thử; mâu thuẫn giá trị thật sự), 3 hồ sơ là đối chứng (có sửa nhưng vẫn hợp lệ, hệ thống không được báo lỗi), và 6 hồ sơ nằm đúng biên dung sai (ví dụ nhiệt độ lệch đúng 2,0 °C và 2,1 °C khi dung sai là 2 °C).

Các hồ sơ được chia thành tập phát triển (20 hồ sơ, dữ liệu Oxford và Iowa) và tập kiểm tra (22 hồ sơ, dữ liệu Severson, A123 và BYD). Các biến thể của cùng một hồ sơ gốc luôn nằm cùng một tập, và em đã kiểm tra không có phát biểu nào trùng giữa hai tập. Ba loại lỗi chỉ xuất hiện ở tập kiểm tra để thử khả năng tổng quát.

Thước đo được tính trên từng kết luận, chỉ tính là đúng khi đúng cả quy tắc, đúng đối tượng và đúng trạng thái:

- Độ chính xác (precision): trong các lỗi hệ thống báo ra, bao nhiêu phần là lỗi thật.
- Độ phủ (recall): trong các lỗi thật đã cài, hệ thống tìm ra bao nhiêu phần.
- F1: trung bình điều hòa của hai số trên, bằng 1 khi tìm đủ và không báo nhầm.
- Khoảng tin cậy 95%: lấy mẫu lại ngẫu nhiên theo hồ sơ 2000 lần để xem F1 dao động trong khoảng nào.
- Hai thước đo riêng theo mục tiêu đề tài: số lần "không so sánh được" bị kết luận nhầm thành "mâu thuẫn", và số lần hệ thống kết luận "nhất quán" trong khi hồ sơ thực ra thiếu bằng chứng.

So sánh với đối chứng. Em chạy cùng một bộ hồ sơ với các mức kiểm tra tăng dần để thấy mỗi loại kiểm tra đóng góp bao nhiêu, sau đó chạy bản đầy đủ nhưng bỏ đi từng quy tắc một (thí nghiệm cắt bỏ).

### 3.4 Tầng 4: Kiểm chứng khả năng chạy lại

Có 124 kiểm thử tự động: 29 kiểm thử cho bộ kiểm tra lõi, 52 cho phần ontology mở rộng và 43 cho phần mô hình lão hóa cell. Tất cả đều qua khi chạy lại ngày 19/11/2026 (Hình 4).

Ngày 15/11, em lấy một bản sao sạch của mã nguồn, cài hai môi trường Python mới từ danh sách thư viện đã khóa phiên bản, rồi chạy lại toàn bộ: kiểm thử, kiểm tra ontology, tái lập phiên bản đầu, đánh giá, số liệu chương mở rộng và demo. Kết quả trùng với bản đang làm việc, chỉ khác thời điểm chạy. Lần chạy này cũng phát hiện hai lỗi đóng gói nhỏ: một file bị bỏ sót khỏi lịch sử phiên bản (em đã bổ sung) và hai thư viện phụ dùng để dựng file Word và đọc PDF chưa có trong danh sách khóa (em đã ghi rõ trong hướng dẫn chạy lại).

![Hình 4. Chạy lại toàn bộ kiểm thử tự động ngày 19/11/2026: 29 kiểm thử của bộ kiểm tra lõi, 52 kiểm thử của phần ontology mở rộng và 43 kiểm thử của phần mô hình lão hóa cell đều đạt (OK).](hinh_tien_do_2026-11-19/01_kiem_thu_tu_dong.jpg)

## 4. Kết quả đánh giá

### 4.1 Tập kiểm tra (22 hồ sơ, 42 lỗi kỳ vọng)

![Hình 5. Kết quả trên tập kiểm tra theo bốn mức kiểm tra tăng dần. Bên trái: F1 tăng từ 0,13 khi chỉ kiểm cấu trúc lên 0,80 khi thêm kiểm tra điều kiện so sánh và 1,00 khi đủ sáu quy tắc. Bên phải: số lần hệ thống kết luận "nhất quán" cho hồ sơ thực ra thiếu bằng chứng giảm từ 18 xuống 0 trên 19 trường hợp.](hinh_tien_do_2026-11-19/bieu_do_f1.png)

Số liệu chi tiết của Hình 5:

| Mức kiểm tra | Tìm đúng | Báo nhầm | Bỏ sót | F1 | Khoảng tin cậy 95% | Kết luận "nhất quán" khi thực ra thiếu bằng chứng |
|---|---:|---:|---:|---:|---|---:|
| Chỉ kiểm cấu trúc (quy tắc 1) | 3 | 0 | 39 | 0,133 | 0,045 đến 0,259 | 18/19 |
| Thêm đơn vị và đối tượng (quy tắc 1 đến 3) | 9 | 0 | 33 | 0,353 | 0,105 đến 0,559 | 18/19 |
| Thêm điều kiện so sánh (quy tắc 1 đến 3 và 5) | 28 | 0 | 14 | 0,800 | 0,635 đến 0,920 | 8/19 |
| Đầy đủ sáu quy tắc | 42 | 0 | 0 | 1,000 | 1,000 đến 1,000 | 0/19 |

Thí nghiệm cắt bỏ (bản đầy đủ, bỏ từng quy tắc):

| Quy tắc bị bỏ | F1 | Nhận xét |
|---|---:|---|
| Kiểm mức bằng chứng | 0,950 | Mất các lỗi kiểu dùng tài liệu của hãng làm bằng chứng đo |
| Kiểm điều kiện so sánh | 0,473 | Mất nhiều nhất, vì quy tắc phát hiện mâu thuẫn cũng không chạy được khi chưa biết hai phát biểu có so được hay không |
| Phát hiện mâu thuẫn | 0,865 | Mất các mâu thuẫn giá trị thật |

Theo từng nhóm lỗi, bản đầy đủ tìm đủ lỗi ở cả sáu nhóm, ở các hồ sơ biên và hồ sơ nguồn thật; các hồ sơ đối chứng không bị báo nhầm. Xét riêng từng phát biểu, sáu phép kiểm cấu trúc thuần túy chỉ phát hiện 2 trên 12 phát biểu có lỗi, còn bản đầy đủ phát hiện cả 12.

![Hình 6. Chạy lại chương trình đánh giá ngày 19/11/2026. Chương trình kiểm mã băm trước khi chạy. Trong bảng, các dòng B0 và B0P là hai mức chỉ kiểm cấu trúc (lỏng và chặt), B1 là thêm kiểm đơn vị và đối tượng, B2 là thêm kiểm điều kiện so sánh, B3 là đầy đủ sáu quy tắc; ba dòng cuối là bản đầy đủ bỏ lần lượt quy tắc kiểm mức bằng chứng, kiểm điều kiện so sánh và phát hiện mâu thuẫn. Các cột lần lượt là số lỗi tìm đúng, báo nhầm, bỏ sót, độ chính xác, độ phủ, F1, khoảng tin cậy 95%, số lần "không so sánh được" bị kết luận thành "mâu thuẫn", và số lần kết luận "nhất quán" khi thực ra thiếu bằng chứng.](hinh_tien_do_2026-11-19/04_ket_qua_danh_gia.jpg)

### 4.2 Tập phát triển

Bản đầy đủ ban đầu bỏ sót 3 trên 32 lỗi. Từ đó em tìm ra hai lỗi thật của hệ thống:

- Khi một phát biểu thiếu hẳn trường nguồn bằng chứng, chương trình đọc dữ liệu tự điền danh sách rỗng nên quy tắc 1 không phát hiện được là đang thiếu.
- Khi hai phát biểu trùng mã, chương trình từ chối cả hồ sơ thay vì báo lỗi theo quy tắc.

Em đã sửa cả hai, thêm kiểm thử tự động và khóa lại bộ đánh giá kèm ghi chú lý do. Kết quả trên tập kiểm tra không đổi sau khi sửa. Tập phát triển tăng lên 32 trên 32, nhưng em không coi đây là bằng chứng cải thiện, vì bản sửa nhắm đúng vào hai hồ sơ đã làm lộ lỗi.

### 4.3 Ví dụ kết quả kiểm tra trên từng hồ sơ

Chương trình demo mở một hồ sơ, chạy đủ sáu quy tắc và in từng kết luận kèm mã quy tắc, lý do, phép kiểm bị lệch và vị trí bằng chứng trong file gốc. Hình 7 là hồ sơ thật ghép tài liệu thông số cell A123 (dung lượng danh định 1,1 Ah) với dung lượng đo được của một cell trong bộ Severson (1,1000807 Ah). Hệ thống kết luận "không so sánh được" vì hai phát biểu khác định nghĩa: một bên là dung lượng danh định do hãng công bố, một bên là giá trị đo ở điều kiện thử cụ thể. Hình 8 là một hồ sơ biến thể trong đó giá trị đo của một cell bị giảm 5%. Hệ thống phát hiện hai cặp mâu thuẫn, mỗi cặp ghi rõ mức lệch cho phép, mức lệch thực tế và vị trí của từng số đo trong file dữ liệu gốc.

![Hình 7. Kết quả kiểm tra hồ sơ thật A123 và Severson: phát biểu dung lượng danh định 1,1 Ah của hãng và dung lượng đo 1,1000807 Ah được kết luận "không so sánh được" (not_comparable) do khác định nghĩa; các phát biểu còn lại nhất quán. Mỗi kết luận ghi kèm nguồn bằng chứng và vị trí trong tài liệu hoặc file dữ liệu.](hinh_tien_do_2026-11-19/05_demo_ho_so_that.jpg)

![Hình 8. Kết quả kiểm tra hồ sơ có mâu thuẫn giá trị: ba cell Severson chạy cùng chế độ sạc, giá trị của cell thứ hai bị giảm 5%. Hệ thống kết luận "mâu thuẫn" (inconsistent) cho hai cặp có cell này, với mức lệch cho phép khoảng 22 mAh và mức lệch thực tế khoảng 56 đến 58 mAh, kèm vị trí của từng số đo trong file dữ liệu gốc.](hinh_tien_do_2026-11-19/06_demo_mau_thuan.jpg)

## 5. Diễn giải và giới hạn

Kết quả trả lời câu hỏi thứ ba như sau: trên bộ hồ sơ này, chỉ kiểm cấu trúc gần như không có tác dụng với các lỗi về đối tượng, điều kiện và bằng chứng, và còn cho kết luận "nhất quán" sai ở 18 trên 19 trường hợp thiếu bằng chứng. Kiểm tra điều kiện so sánh là bước đóng góp lớn nhất.

Tuy vậy, em chưa thể kết luận hệ thống đúng hoàn toàn, vì ba lý do:

1. Nhãn kỳ vọng do một người gán duy nhất, có sử dụng công cụ hỗ trợ, và người gán đã biết cách hệ thống hoạt động khi viết bộ tiêu chí. Em quyết định không tổ chức người chấm thứ hai trong khuôn khổ môn học, nên đây là giới hạn chính của kết quả.
2. Các lỗi cài được thiết kế dựa trên chính những gì các quy tắc kiểm, nên kết quả chủ yếu cho thấy hệ thống làm đúng như đặc tả, chưa phải hiệu năng trên hồ sơ thực tế.
3. Số hồ sơ thật còn ít (10 hồ sơ), trong đó 3 hồ sơ chỉ đóng vai trò đối chứng hợp lệ.

Những phát hiện có giá trị từ dữ liệu thật:

- Mọi phép so giữa số công bố của hãng (danh định, định mức) và số đo thực tế đều cho kết quả "không so sánh được", vì hai bên khác định nghĩa và tài liệu của hãng không nêu điều kiện đo. Hệ thống làm đúng đặc tả, nhưng điều này có nghĩa là hiện tại nó chưa thể kết luận tài liệu của hãng đúng hay sai trên dữ liệu thật.
- Loại phát biểu quan trọng nhất trong tài liệu pin là tuổi thọ (ví dụ "trên 1000 chu kỳ") và tỷ lệ dung lượng còn lại theo phần trăm hiện chưa mô tả được, vì mô hình chưa có đơn vị chu kỳ và đại lượng tỷ lệ.
- Phát hiện về tính nhất quán logic của dữ liệu mẫu BTO đã nêu ở mục 3.1.

Các giới hạn khác: chưa có số đo cấp pack hay BESS; dung sai và các điều kiện bắt buộc là tham số do em đặt, chưa được chuyên gia pin duyệt; chưa xét độ bất định của phép đo; bộ kiểm tra chưa dùng trực tiếp tập con ontology mở rộng khi chạy quy tắc.

## 6. Hướng đề xuất và nghiên cứu đang thực hiện

Từ phát hiện ở mục 5 (tuổi thọ là loại phát biểu quan trọng nhưng kết luận phụ thuộc mạnh vào cách định nghĩa), em đề xuất một hướng nghiên cứu tiếp theo. Hướng này tách riêng khỏi sản phẩm môn học và dự kiến phát triển thành bài báo trong năm 2027.

Câu hỏi nghiên cứu: cùng một bộ dữ liệu lão hóa cell, nếu đổi cách định nghĩa "hết tuổi thọ" thì số chu kỳ tuổi thọ và kết luận về phát biểu của hãng thay đổi bao nhiêu? Các cách định nghĩa khác nhau ở mẫu số (dung lượng danh định hay dung lượng đo ban đầu), ở ngưỡng (80% hay 85%), ở cách chọn chu kỳ tham chiếu và ở cách nội suy điểm cắt ngưỡng. Mức thay đổi đó lớn hay nhỏ so với độ chênh tự nhiên giữa các cell giống hệt nhau chạy cùng điều kiện?

Những việc đã làm:

- Khảo sát hai công trình gần nhất. Em đọc toàn văn hai bài năm 2026: một bài so sánh dung lượng và năng lượng làm thước đo lão hóa trên 12 bộ dữ liệu, và một bài xây dựng đồ thị tri thức đối chiếu phát biểu trong tài liệu với số đo trên cell A123. Bài thứ hai đã có cơ chế đánh dấu "không so được" khi tài liệu thiếu điều kiện đo, và đã tính tuổi thọ theo hai mẫu số trên bộ Severson. Vì vậy phần nghiên cứu điển hình trên cell A123 không còn là đóng góp mới. Phần còn mở là phân tích nhiều cách định nghĩa trên nhiều bộ dữ liệu và nhiều loại hóa học, và so sánh mức thay đổi do định nghĩa với độ chênh giữa các cell lặp.
- Lập bảng nguồn cho các cách định nghĩa hợp lệ. Mỗi cách định nghĩa chỉ được đưa vào phân tích nếu có ít nhất hai nguồn độc lập sử dụng, để tránh tự chọn định nghĩa có lợi. Hiện có 59 dòng nguồn cho 28 lựa chọn; 18 trên 28 lựa chọn (64%) đã có đủ hai nguồn, hoặc 14 trên 28 (50%) nếu chỉ tính nguồn đã đọc toàn văn. Mục tiêu trước khi bắt đầu phân tích chính là 70%.
- Chuẩn bị dữ liệu. Em trích được bảng điều kiện thử của 63 nhóm cell trong bộ dữ liệu Iowa (tốc độ sạc, tốc độ xả, độ sâu xả trung bình) từ phụ lục tài liệu gốc, khớp đủ 251 cell. Em cũng viết bộ đọc dữ liệu Severson trực tiếp từ file gốc có kiểm mã băm: đọc được 131 cell, trong đó 47 cell trùng với bản trích trước đây khớp trên toàn bộ 26.904 điểm đo. Một file của bộ Severson tải về bị thiếu, cần tải lại.
- Kết quả sơ bộ. Trên 47 cell của một đợt thí nghiệm Severson, có 39 cell chạm ngưỡng 80%. Đổi mẫu số dung lượng làm tuổi thọ lệch trung vị 2 chu kỳ, tối đa 35 chu kỳ; đổi ngưỡng từ 80% sang 85% làm lệch trung vị 26 đến 27 chu kỳ. Trên bộ Iowa có 251 cell, mỗi cell có từ 2 đến 80 lần đo dung lượng định kỳ (trung vị 19), và dung lượng ở tốc độ C/5 giảm trung vị 52,79%.
- Viết bản nháp kế hoạch phân tích đăng ký trước. Em viết sẵn giả thuyết, thước đo và cách thống kê trước khi chạy phân tích chính, để tránh chọn kết quả sau khi đã xem dữ liệu. Hai giả thuyết chính là: độ lệch tuổi thọ do định nghĩa (không tính việc đổi ngưỡng) đủ lớn ở ít nhất hai bộ dữ liệu; và có ít nhất một cách đổi định nghĩa gây lệch lớn hơn độ chênh tự nhiên giữa các cell lặp.

Để đi tiếp, em cần một chuyên gia pin đọc và xác nhận danh sách định nghĩa hợp lệ, và cần tải lại file Severson bị thiếu. Trước 31/12 em chỉ dành tối đa khoảng một phần ba thời gian cho hướng này để không ảnh hưởng đến sản phẩm môn học.

## 7. Kế hoạch đến 31/12/2026

| Thời gian | Công việc | Đầu ra |
|---|---|---|
| Đến 24/11 | Chốt có làm phần hỏi đáp bằng mô hình ngôn ngữ lớn hay không, theo ý kiến thầy/cô | Ghi quyết định |
| 25/11 đến 15/12 | Hoàn thiện báo cáo cuối kỳ: đọc lại, bổ sung hình, sửa theo góp ý | Báo cáo Word |
| 15/12 đến 22/12 | Hoàn chỉnh báo cáo cuối kỳ | Báo cáo Word |
| 23/12 đến 29/12 | Chạy lại toàn bộ trên môi trường sạch, đóng gói nộp (mã nguồn, bộ hồ sơ, kết quả, báo cáo, mã băm) | Gói nộp |
| Song song, tối đa một phần ba thời gian | Hướng nghiên cứu ở mục 6: tìm chuyên gia pin, hoàn thiện bảng nguồn định nghĩa | Bảng nguồn, kế hoạch phân tích |

## 8. Câu hỏi xin ý kiến thầy/cô

1. Phạm vi "số đo cấp cell và hồ sơ pack BYD chỉ ở mức thông số công bố" có đủ cho đề tài BESS không, hay em nên thu hẹp tên đề tài?
2. Thầy/cô có chấp nhận phần tái lập BTO ở mức đối chiếu chức năng (16 trên 17 dòng, sai khác đã được giải thích, không có công cụ Stardog) không?
3. Phần hỏi đáp bằng mô hình ngôn ngữ lớn có bắt buộc không? Nếu không bắt buộc, em đề xuất bỏ để tập trung hoàn thiện đánh giá và báo cáo.

## Ghi chú

Trong quá trình thực hiện, em có sử dụng công cụ AI (Claude) để hỗ trợ viết mã, dựng hồ sơ kiểm thử, soạn nhãn kỳ vọng theo bộ tiêu chí và soạn tài liệu.
