TRƯỜNG ĐẠI HỌC ............................................

KHOA / VIỆN ............................................

# BÁO CÁO PROJECT 3

**Đề tài: Ontology tích hợp bằng chứng thử nghiệm để kiểm tra tính nhất quán của hồ sơ kỹ thuật hệ thống lưu trữ năng lượng bằng pin (BESS)**

Giảng viên hướng dẫn: ............................................

Sinh viên thực hiện: ............................................

Mã số sinh viên: ............................................

Lớp: ............................................

............, tháng 12 năm 2026

*Bản thảo ngày 09/12/2026, soạn với sự hỗ trợ của công cụ AI, chưa có người đọc duyệt. Xóa dòng này sau khi đã đọc và sửa xong.*

<!-- pagebreak -->

<!-- toc -->

<!-- pagebreak -->

## Danh mục từ viết tắt và thuật ngữ

| Từ | Viết đầy đủ | Nghĩa dùng trong báo cáo |
|---|---|---|
| BESS | Battery Energy Storage System | hệ thống lưu trữ năng lượng bằng pin |
| BTO | Battery Testing Ontology | ontology về thử nghiệm pin, bài nền của đề tài [1] |
| BattINFO | Battery Interface Ontology | ontology mô tả pin từ cấp cell trở xuống [2] |
| EMMO | Elementary Multiperspective Material Ontology | ontology nền mà BTO và BattINFO dựa vào |
| KG | Knowledge Graph | đồ thị tri thức |
| RDF | Resource Description Framework | cách ghi dữ liệu thành các bộ ba |
| SPARQL | SPARQL Protocol and RDF Query Language | ngôn ngữ truy vấn đồ thị RDF |
| SHACL | Shapes Constraint Language | ngôn ngữ mô tả ràng buộc trên dữ liệu RDF |
| CQ | Competency Question | câu hỏi năng lực: câu hỏi mà mô hình phải trả lời được |
| Claim | | phát biểu: một thông số của một đối tượng, ví dụ "dung lượng danh định 1,1 Ah" |
| Datasheet | | tài liệu thông số do nhà sản xuất công bố |
| DOD | Depth of Discharge | độ sâu xả |

## Tóm tắt

Hồ sơ kỹ thuật của một hệ thống lưu trữ năng lượng bằng pin (BESS) gồm rất nhiều thông số: dung lượng, điện áp, năng lượng. Các thông số này lấy từ nhiều nguồn như datasheet của hãng, báo cáo thử nghiệm hoặc giá trị tính ra từ giá trị khác. Chúng nằm ở nhiều cấp (cell, module, stack) và được đo ở nhiều điều kiện khác nhau. Nếu chỉ kiểm tra hồ sơ có đủ trường và đúng kiểu dữ liệu thì không phát hiện được những lỗi như đem so hai số khác định nghĩa, hay dùng datasheet làm bằng chứng đo.

Trong đề tài này em xây dựng một mô hình gắn mỗi thông số với bằng chứng của nó, biểu diễn hồ sơ thành đồ thị tri thức, và viết một bộ kiểm tra gồm sáu quy tắc. Với mỗi lần kiểm, chương trình trả về một trong bốn kết luận: nhất quán trong phạm vi đã kiểm, mâu thuẫn, thiếu bằng chứng, hoặc không so sánh được. Kết luận nào cũng kèm mã quy tắc, lý do và vị trí của bằng chứng trong tài liệu gốc.

Kết quả chính gồm ba phần:

- **Tái lập bài báo nền.** Em chạy lại ba truy vấn minh họa của Battery Testing Ontology (BTO) và khớp được 16 trên 17 dòng kết quả trong bài. Các chỗ sai khác đều được tìm nguyên nhân và giữ nguyên, không sửa dữ liệu để ép khớp.
- **Đánh giá bộ kiểm tra.** Trên 22 hồ sơ của tập kiểm tra với 42 lỗi cài sẵn, nếu chỉ kiểm cấu trúc thì bỏ sót 39 lỗi (F1 = 0,133). Bản đủ sáu quy tắc tìm đúng cả 42 lỗi.
- **Trả lời câu hỏi năng lực.** Sáu mẫu truy vấn SPARQL chạy trên đồ thị tri thức trả lời đúng 21 trên 22 câu hỏi có đáp án viết trước.

Kết quả 42/42 mới chỉ cho thấy chương trình làm đúng đặc tả, chưa chứng minh chương trình đúng trên hồ sơ thực tế. Lý do là nhãn kỳ vọng không độc lập với chương trình và các lỗi được cài dựa trên chính nội dung quy tắc. Em trình bày rõ các hạn chế này ở mục 6.3 và 9.2.

## Chương 1. Giới thiệu đề tài

### 1.1 Đặt vấn đề

Một hồ sơ BESS thường phải trả lời những câu hỏi như: stack này chứa bao nhiêu năng lượng khả dụng, cell bên trong có dung lượng bao nhiêu, con số đó do hãng công bố hay do ai đo, đo ở nhiệt độ và tốc độ xả nào. Vì thông tin đến từ nhiều nguồn nên có ba kiểu sai rất khó thấy nếu chỉ nhìn vào từng con số:

- **Sai đối tượng:** lấy số của cell gán cho module hoặc stack, hoặc dùng bằng chứng của đối tượng này cho đối tượng khác.
- **Sai loại bằng chứng:** ghi là "đo được" nhưng nguồn chỉ là datasheet của nhà sản xuất.
- **So sánh không hợp lệ:** đặt dung lượng danh định cạnh dung lượng đo, hoặc hai số đo ở hai nhiệt độ khác nhau, rồi kết luận là mâu thuẫn.

Điểm em rút ra khi tìm hiểu bài toán là: hai con số khác nhau chưa chắc đã mâu thuẫn. Muốn kết luận mâu thuẫn thì trước hết phải biết hai con số đó có so được với nhau hay không. Đây là ý chính mà em đưa vào bộ kiểm tra.

### 1.2 Mục tiêu và câu hỏi nghiên cứu

Mục tiêu của đề tài là xây dựng một ontology và đồ thị tri thức liên kết thông số pin với bằng chứng thử nghiệm, rồi dùng nó để kiểm tra tính nhất quán của hồ sơ. Em đặt ra ba câu hỏi:

- **Câu hỏi 1.** Tái lập được những truy vấn nào của BTO, và các sai khác là do dữ liệu, phiên bản, truy vấn hay suy luận?
- **Câu hỏi 2.** Mô hình có trả lời được các câu hỏi năng lực về đối tượng, thông số, phép thử và nguồn không?
- **Câu hỏi 3.** Kiểm tra thêm đối tượng và ngữ cảnh có giảm kết luận sai so với chỉ kiểm tra cấu trúc không?

### 1.3 Phạm vi

Dữ liệu đo em có chỉ ở cấp cell, lấy từ ba bộ dữ liệu công khai: Oxford [7], Severson và cộng sự [6], ISU-ILCC [8]. Hồ sơ cấp module và stack là BYD Battery-Box Premium HVS 5.1 [12], chỉ ở mức thông số nhà sản xuất công bố. Em không có phép đo ở cấp pack hay BESS, và chương trình không tự suy từ cell lên các cấp cao hơn.

Đề tài không làm các phần sau: điều khiển hệ thống, dự báo tuổi thọ, chứng nhận an toàn, và hỏi đáp bằng mô hình ngôn ngữ lớn.

### 1.4 Sản phẩm của đề tài

1. Bản tái lập BTO có ghi phiên bản, đầu vào, kết quả và danh sách sai khác.
2. Mô hình phát biểu và bằng chứng, kèm bảng ánh xạ sang BTO, BattINFO, QUDT và PROV-O.
3. Đồ thị tri thức của 42 hồ sơ, xuất ở dạng RDF và truy vấn được bằng SPARQL.
4. Bộ kiểm tra sáu quy tắc, sáu mẫu truy vấn cho câu hỏi năng lực và ràng buộc SHACL cho phần cấu trúc.
5. Bộ đánh giá 42 hồ sơ có nhãn viết và khóa trước khi chạy.
6. Chương trình demo và hướng dẫn chạy lại toàn bộ kết quả.

### 1.5 Bố cục báo cáo

Chương 2 trình bày kiến thức nền và các công trình liên quan. Chương 3 là phần tái lập BTO. Chương 4 mô tả mô hình dữ liệu và đồ thị tri thức. Chương 5 mô tả bộ kiểm tra. Chương 6 và 7 là thiết kế đánh giá và kết quả. Chương 8 là một phần mở rộng nhỏ ở cấp cell. Chương 9 tổng kết, nêu hạn chế và hướng phát triển. Các kết quả trong báo cáo đều được em chạy lại ngày 08/12/2026 và chụp màn hình đưa vào mục tương ứng.

## Chương 2. Cơ sở lý thuyết và công trình liên quan

### 2.1 Đồ thị tri thức và RDF

Đồ thị tri thức biểu diễn thông tin thành các nút và các cạnh có tên. Trong chuẩn RDF, mỗi mẩu thông tin là một bộ ba gồm chủ thể, thuộc tính và giá trị. Ví dụ trong đồ thị của đề tài có hai bộ ba sau:

```
<urn:bev:claim:r1-nom-cap>  bev:subject   <urn:bev:asset:asset:a123-sev-cell0> .
<urn:bev:claim:r1-nom-cap>  bev:rawValue  1.1 .
```

Bộ ba thứ nhất nói phát biểu `r1-nom-cap` là phát biểu về cell `a123-sev-cell0`. Bộ ba thứ hai nói giá trị của phát biểu là 1,1. Ưu điểm của cách ghi này là mọi thứ đều có định danh, nên có thể đi từ một con số tới đối tượng, tới điều kiện đo và tới tài liệu nguồn bằng cách lần theo các cạnh.

### 2.2 Ontology, SPARQL và SHACL

Ontology quy định trong đồ thị có những loại nút nào (lớp) và những loại cạnh nào (thuộc tính). SPARQL [13] là ngôn ngữ truy vấn: người dùng viết một mẫu đồ thị, hệ thống trả về các phần của đồ thị khớp với mẫu. SHACL [14] dùng để mô tả dữ liệu hợp lệ trông như thế nào, ví dụ mỗi phát biểu phải có đúng một giá trị số và ít nhất một nguồn. Ngoài ra đề tài dùng hai bộ từ vựng có sẵn: PROV-O [15] về nguồn gốc dữ liệu và QUDT [16] về đại lượng và đơn vị.

SHACL phù hợp để kiểm tra cấu trúc. Tuy nhiên các câu hỏi như "hai phát biểu này có so được với nhau không theo dung sai đã chọn" cần so nhiều nút và tính toán, nên em viết chúng thành quy tắc riêng trong chương trình.

### 2.3 Ontology cho pin

BTO [1] là ontology cho thử nghiệm và kiểm soát chất lượng pin, xây trên hai ontology nền là EMMO và CHAMEO. BTO mô tả phương pháp thử, thiết bị, hiệu chuẩn, môi trường và dữ liệu đo. Bài báo đưa ra 11 câu hỏi năng lực và minh họa bằng một tình huống thử cao áp màng ngăn (separator). Đây là bài nền của đề tài.

BattINFO [2] mô tả pin từ cấp cell trở xuống: thành phần, vật liệu, giao diện và quá trình điện hóa. Em lấy các thuật ngữ về đối tượng pin và đại lượng từ đây. BPO [9] tập trung vào quá trình sản xuất và truy vết theo yêu cầu hộ chiếu pin. Cả ba ontology này cung cấp từ vựng, còn việc một thông số có đủ bằng chứng hay không thì không phải trọng tâm của chúng.

### 2.4 Các công trình liên quan

Công trình gần với đề tài nhất là của Lecu và cộng sự [3]. Nhóm này xây đồ thị tri thức cho cell thương mại, tách riêng phát biểu của hãng, số đo và nguồn gốc, rồi gắn cờ cho biết từng cặp có so được với nhau hay không. Khi so phát biểu với số đo, chỉ cần một điều kiện không được nêu là cặp đó bị coi là không so được. Ví dụ trong bài là phát biểu "trên 1000 chu kỳ" của cell A123 so với trung vị 736 chu kỳ trên 124 cell của Severson: bài báo nêu khoảng cách này nhưng không kết luận hãng sai. Họ cũng thấy 14 trên 43 phép so giữa các tài liệu có xung đột giá trị hoặc khác điều kiện.

Preger và cộng sự [4] cho thấy ngay cả việc chọn dung lượng hay năng lượng làm thước đo lão hóa cũng làm đổi kết quả: ở một số cell, số chu kỳ tới ngưỡng 80% giảm tới 15% khi tính theo năng lượng. Dubarry và cộng sự [5] giải thích độ lệch này bằng các cơ chế suy giảm. Hai bài này là lý do em bắt buộc mỗi phát biểu phải khai báo định nghĩa của đại lượng.

Về mặt phương pháp, Fierro [10] đề xuất kiểm tra SHACL trả về bằng chứng cho cả trường hợp đạt và không đạt. John và cộng sự [11] kiểm thử phần mềm dùng đồ thị tri thức bằng cách tạo các biến thể có kiểm soát. Bộ đánh giá ở chương 6 dùng cùng ý tưởng biến thể này cho hồ sơ pin.

### 2.5 Vị trí của đề tài

Việc từ chối so sánh khi thiếu điều kiện **không phải** là điểm mới của đề tài, vì Lecu và cộng sự đã làm. So với công trình đó, đề tài khác ở bốn điểm:

- Kiểm cả cấp đối tượng (cell, module, stack) và phạm vi của bằng chứng.
- Kiểm mức bằng chứng theo loại phát biểu và mục đích sử dụng.
- Tách bốn kết luận và gắn mỗi kết luận với một quy tắc cụ thể.
- Nối từ vựng với BTO và BattINFO.

Ngược lại, công trình của Lecu và cộng sự mạnh hơn ở dữ liệu thật (103 phát biểu từ datasheet, hai người gán nhãn), có phần trích xuất tự động và dự đoán tuổi thọ. Đề tài của em không có các phần này. Em cũng xin nói rõ mức độ đọc tài liệu: các bài [1] đến [4] em tra cứu trên bản toàn văn, bài [5] mới đọc tóm tắt và các điểm chính, các bài [9] đến [11] chỉ đọc tóm tắt.

## Chương 3. Tái lập kết quả của BTO

### 3.1 Cách làm

Em lấy kho mã công khai của BTO tại commit `c4bcc825` và không sửa tệp nào. Đầu vào chính là tệp gộp lược đồ và cá thể, gồm 752 bộ ba. Bài báo minh họa ontology bằng ba truy vấn SPARQL ở Hình 9, 10 và 11: truy vấn điều kiện môi trường, thông số mẫu thử và thông số thiết bị. Trước khi chạy, em chép kết quả trong ba hình này vào một tệp riêng (17 dòng, 65 ô) để việc so sánh không bị ảnh hưởng bởi kết quả máy trả về.

Bài gốc chạy truy vấn trên Stardog với mức suy luận SL, là công cụ thương mại em không có giấy phép. Em thay bằng ba chế độ suy luận mã nguồn mở: RDFS của thư viện owlrl, RDFS có bỏ một luật gộp chuỗi ký tự (chế độ chính), và OWL RL. Vì vậy kết quả dưới đây là đối chiếu về mặt chức năng, không phải dựng lại đúng môi trường của tác giả.

### 3.2 Mở ontology trong Protégé

Để hiểu cấu trúc của BTO, em mở ontology trong Protégé cùng các ontology mà nó nhập (Hình 1). Khi tính cả phần nhập, Protégé đếm được 2.252 lớp, 151 thuộc tính đối tượng và 45 cá thể.

![Hình 1. BTO mở trong Protégé (ảnh chụp ngày 28/10/2026). Bảng bên phải là số liệu thống kê của ontology khi tính cả các ontology được nhập.](figures/protege_01_tong_quan.png)

Em nhập nguyên văn ba truy vấn của bài báo vào thẻ SPARQL Query. Hình 2 là truy vấn điều kiện môi trường (Hình 9 trong bài), trả về đúng ba dòng: độ ẩm 65%, nhiệt độ 15 độ C và áp suất 102 kPa. Khi chưa bật suy luận, hai truy vấn còn lại trong Protégé chỉ trả 3 và 1 dòng, ít hơn trong bài. Điều này cho thấy kết quả của bài báo phụ thuộc vào suy luận, nên em chuyển sang chạy bằng chương trình để kiểm soát được chế độ suy luận.

![Hình 2. Chạy truy vấn Hình 9 của bài báo trong Protégé (ảnh chụp ngày 28/10/2026): ba dòng kết quả khớp với bài.](figures/protege_02_truy_van_hinh9.png)

### 3.3 Kết quả chạy lại

| Chế độ suy luận | Hình 9 | Hình 10 | Hình 11 |
|---|---|---|---|
| RDFS bỏ luật gộp chuỗi (chính) | 3/3 | 7/8, trả 9 dòng | 6/6 |
| RDFS của owlrl | 3/3 | 7/8 | 6/6, thừa 1 dòng |
| OWL RL, kèm các ontology được nhập | 3/3 | 7/8, trả 11 dòng | 6/6 |

Bảng ghi số dòng khớp trên số dòng trong bài. Em tính khớp theo nội dung hiển thị trong ảnh, không theo từng định danh RDF. Hình 3 là lần chạy lại chế độ chính ngày 08/12/2026, kết quả trùng với bản đã lưu từ tháng 10.

![Hình 3. Chạy lại ba truy vấn của BTO ngày 08/12/2026. Trong mục figures, mỗi bộ số là tên hình, số dòng trả về và số dòng khớp: Hình 9 trả 3 khớp 3, Hình 10 trả 9 khớp 7, Hình 11 trả 6 khớp 6.](figures/log_03_bto.jpg)

### 3.4 Nguyên nhân các sai khác

- **Hình 11 thừa một dòng ở chế độ RDFS của owlrl.** Một luật của thư viện coi hai chuỗi cùng nội dung nhưng khác nhãn ngôn ngữ là một, nên tên nhà sản xuất bị lặp. Bỏ riêng luật này thì khớp 6/6.
- **Hình 10 thiếu một dòng và thừa hai dòng.** Dòng có đơn vị fA trong ảnh của bài không có trong cả 9 phiên bản dữ liệu công khai em đã quét. Ngược lại, dòng `HardwareType1` có trong dữ liệu nhưng không có trong ảnh. Có thể cơ sở dữ liệu của tác giả khác bản công khai, hoặc ảnh trong bài bị cắt. Em chưa kiểm được điều này và không sửa dữ liệu để ép cho khớp.
- **Các ontology được nhập không trọn vẹn.** Ba mục có định danh khác với khai báo, một mục không tìm thấy, và hai phiên bản beta của EMMO cùng xuất hiện.
- **Dữ liệu mẫu có mâu thuẫn logic khi khai báo đầy đủ kiểu thuộc tính.** Bộ suy luận HermiT chỉ ra rằng hai cá thể chiều dài và chiều rộng dùng chung một cá thể đơn vị. EMMO quy định thuộc tính này chỉ trỏ tới một đối tượng duy nhất, nên hai cá thể bị coi là một và dẫn tới 50 = 70. Ở bản nguyên trạng, HermiT vẫn báo nhất quán vì công cụ bỏ qua 16 bộ ba không dịch được.

### 3.5 Nhận xét

Trả lời câu hỏi 1: em tái lập được cả ba truy vấn ở mức đối chiếu chức năng, khớp 16 trên 17 dòng ở chế độ chính. Sai khác ở Hình 11 đến từ luật suy luận. Sai khác ở Hình 10 nằm giữa dữ liệu công khai và ảnh trong bài, nguyên nhân chưa xác định được. Danh sách đầy đủ nằm ở `research/bto_reproduction/GAPS.md`.

Qua phần này em thấy BTO mô tả tốt một phép thử (thiết bị, môi trường, mẫu), nhưng chưa có chỗ để ghi một thông số là do hãng công bố hay do đo được, và hai thông số có so được với nhau không. Đó là phần em bổ sung ở chương 4.

## Chương 4. Mô hình dữ liệu và đồ thị tri thức

### 4.1 Hồ sơ và phát biểu

Đơn vị dữ liệu của đề tài là một **hồ sơ** (bundle), gồm sáu thành phần:

| Thành phần | Nội dung |
|---|---|
| Đối tượng | mã, cấp (cell, module, pack, stack, system, sample), quan hệ là thành phần của đối tượng nào |
| Phát biểu (claim) | một thông số của một đối tượng |
| Ngữ cảnh | phương pháp, nhiệt độ, tốc độ sạc xả, khoảng trạng thái sạc |
| Bằng chứng | tài liệu công bố, bản ghi đo, bản ghi đo có hiệu chuẩn, hoặc công thức dẫn xuất |
| Nhóm so sánh | các phát biểu mà hồ sơ đặt cạnh nhau để so |
| Chính sách so sánh | các điều kiện bắt buộc phải khớp và dung sai |

Mỗi phát biểu phải khai báo rõ ba thuộc tính mà hồ sơ thông thường hay bỏ qua:

- **Định nghĩa của đại lượng:** danh định (nominal), định mức (rated), khả dụng (usable), giới hạn (limit), hoặc giá trị đo tham chiếu (test-reference).
- **Loại khẳng định:** công bố (published), đo được (measured), hoặc dẫn xuất (derived).
- **Mục đích dùng:** mô tả, so sánh, hoặc yêu cầu chất lượng đo (quality-qualified).

Hình 4 minh họa ý tưởng trên một hồ sơ thật. Dung lượng 1,1 Ah trong datasheet và dung lượng đo 1,1000807 Ah gần như bằng nhau, nhưng bộ kiểm tra không kết luận là "khớp", vì một bên là giá trị danh định còn bên kia là một lần đo ở chu kỳ đầu.

![Hình 4. Ý tưởng của mô hình trên hồ sơ R-001 (cell A123 trong bộ dữ liệu Severson): hai phát biểu về cùng một cell, mỗi phát biểu trỏ tới bằng chứng riêng.](figures/so_do_mo_hinh.png)

### 4.2 Yêu cầu bằng chứng

| Loại khẳng định | Mục đích dùng | Bằng chứng tối thiểu |
|---|---|---|
| Công bố | mô tả, so sánh | tài liệu có nhà xuất bản, tên tài liệu và vị trí |
| Đo được | mô tả, so sánh | bản ghi đo có mã phép thử, đối tượng, phương pháp, nguồn và vị trí |
| Dẫn xuất | mô tả, so sánh | công thức, đầu vào và đơn vị |
| Bất kỳ | yêu cầu chất lượng đo | bản ghi đo có thêm thiết bị, hiệu chuẩn và mẫu |

Không nguồn nào trong đề tài đạt mức cuối cùng, vì các bộ dữ liệu công khai em dùng không kèm hồ sơ hiệu chuẩn theo từng phép đo.

### 4.3 Đồ thị tri thức của hồ sơ

Mỗi hồ sơ được chương trình xuất thành một đồ thị RDF. Các kết luận của bộ kiểm tra cũng được ghi vào chính đồ thị đó, nên từ một kết luận có thể lần ngược về phát biểu, đối tượng và bằng chứng. Hình 5 là lược đồ của đồ thị: bảy lớp nút và các loại cạnh nối giữa chúng. Con số trong ngoặc là số nút hoặc số cạnh đếm trên toàn bộ 42 hồ sơ của bộ đánh giá.

![Hình 5. Lược đồ đồ thị tri thức. Mỗi ô là một lớp nút, mũi tên là loại cạnh. Phát biểu nằm ở trung tâm: nó trỏ tới đối tượng, ngữ cảnh, bằng chứng, và tới từ vựng QUDT cho đại lượng và đơn vị.](figures/kg_luoc_do.png)

Hình 6 vẽ đồ thị thật của hồ sơ R-001, sinh trực tiếp từ tệp RDF mà chương trình xuất ra. Ở giữa là cell A123. Năm nút màu cam là năm phát biểu về cell này. Mỗi phát biểu có bốn nút kết luận R01 đến R04 trỏ vào. Nút có viền đậm bên phải là kết luận của R05: hai phát biểu dung lượng danh định và dung lượng đo không so sánh được.

![Hình 6. Đồ thị tri thức của hồ sơ R-001 (321 bộ ba). Để dễ nhìn, hình không vẽ các giá trị chữ và số, nút chính sách, và cạnh từ mỗi kết luận tới bằng chứng của nó.](figures/kg_ho_so_r001.png)

Quy mô của đồ thị trên cả bộ đánh giá như sau (số liệu do chương trình đếm, Hình 7):

| Thành phần | Số lượng |
|---|---:|
| Số đồ thị (mỗi hồ sơ một đồ thị) | 42 |
| Tổng số bộ ba | 12.031 |
| Số bộ ba của một đồ thị | 148 đến 421 |
| Nút đối tượng | 48 |
| Nút phát biểu | 142 |
| Nút ngữ cảnh | 86 |
| Nút bằng chứng | 128 |
| Nút nhóm so sánh và chính sách | 44 và 52 |
| Nút kết luận | 729 |

Trong 729 kết luận có 655 "nhất quán", 29 "thiếu bằng chứng", 24 "mâu thuẫn" và 21 "không so sánh được".

![Hình 7. Chạy lại chương trình dựng hình và đếm số liệu đồ thị tri thức ngày 08/12/2026.](figures/log_06_do_thi.jpg)

Em xin nêu rõ ba điểm về đồ thị này để tránh hiểu quá mức:

- Đồ thị được sinh từ hồ sơ đã mã hóa sẵn ở dạng JSON. Sáu quy tắc chạy trên hồ sơ, rồi kết luận mới được ghi vào đồ thị. Đồ thị dùng để lưu, truy vết và truy vấn, chưa phải nơi thực hiện suy luận.
- 42 đồ thị được để riêng, chưa gộp thành một đồ thị chung. Lý do là các hồ sơ biến thể dùng lại mã phát biểu của hồ sơ gốc, nếu gộp sẽ bị trùng nút.
- Chính sách so sánh mới được tham chiếu bằng mã (`policyId`), chưa phải một cạnh trong đồ thị.

Ngoài đồ thị của bộ đánh giá, đề tài còn hai đồ thị nhỏ ở phần tái lập: đồ thị BTO gốc (752 bộ ba) và một bản ghi thí điểm của bộ dữ liệu Oxford viết theo thuật ngữ BattINFO và EMMO (139 bộ ba).

### 4.4 Truy vấn trên đồ thị

Các câu hỏi năng lực được trả lời bằng SPARQL trên đồ thị ở mục 4.3. Ví dụ, câu hỏi "một giá trị là công bố hay đo, và lấy từ nguồn nào" được viết như sau (rút gọn từ `protocol/cq/ECQ2.rq`, bản đầy đủ lấy thêm phương pháp và điều kiện thử):

```
PREFIX bev: <urn:bev:>
PREFIX dcterms: <http://purl.org/dc/terms/>
SELECT ?assertionType ?evidence ?evidenceType ?locator WHERE {
  ?c a bev:TechnicalClaim ; dcterms:identifier ?claimId ;
     bev:assertionType ?assertionType ; bev:sourceEvidence ?evidence .
  OPTIONAL { ?evidence bev:evidenceType ?evidenceType }
  OPTIONAL { ?evidence bev:sourceLocator ?locator }
}
```

Với phát biểu `r1-nom-cap` của hồ sơ R-001, truy vấn trả về: loại khẳng định `published`, bằng chứng `ev-a123-datasheet`, loại bằng chứng `SourceDocument`, vị trí "datasheet p.1; yaml claims[0..1], claims[7..8]". Tức là con số 1,1 Ah là số hãng công bố, nằm ở trang 1 của datasheet.

### 4.5 Liên kết với BTO và BattINFO

Từ vựng của đồ thị là từ vựng riêng của đề tài (tiền tố `bev:`), có bảng ánh xạ sang BTO, BattINFO, QUDT và PROV-O. Trong phần mở rộng ontology, em trích các tập con của BTO và BattINFO có ghim phiên bản, và viết chương trình kiểm tra tự động cho từng tập (Hình 8):

| Thành phần | Quy mô | Kết quả kiểm tự động |
|---|---|---|
| Tập con BTO | 711 bộ ba | 32/32 ràng buộc giải được |
| Tập con BattINFO và ontology nền | 2818 bộ ba, 212 lớp | 135/135 ràng buộc giải được, 0 tham chiếu treo |
| Bảng ánh xạ | 49 dòng | 0 lỗi |
| Các ontology được nhập | 47 mục | 21 khớp, 1 thuộc bộ khác, 5 khớp qua tên thay thế, 5 khác phiên bản, 15 vắng có ghi lý do |

![Hình 8. Chạy lại các chương trình kiểm tra ontology mở rộng ngày 08/12/2026. Dòng cuối kiểm mã băm của 183 tệp: không tệp nào bị thay đổi ngoài ý muốn.](figures/log_02_ontology.jpg)

Hạn chế của phần này là bộ kiểm tra **chưa** nạp trực tiếp các tập con ontology khi chạy quy tắc, và bảng ánh xạ chưa có chuyên gia ontology đọc lại.

## Chương 5. Bộ kiểm tra hồ sơ

### 5.1 Sáu quy tắc

| Mã | Kiểm gì | Không bao giờ làm |
|---|---|---|
| R01 | Đủ trường bắt buộc, giá trị liệt kê hợp lệ, mã không trùng | Tự điền trường thiếu |
| R02 | Đơn vị đúng thứ nguyên của đại lượng, định nghĩa hợp lệ | Đổi Ah sang kWh |
| R03 | Đối tượng tồn tại, cấp hợp lệ, quan hệ thành phần không tạo vòng | Suy từ cell lên pack |
| R04 | Bằng chứng đủ cho loại khẳng định và mục đích, đúng đối tượng | Kết luận mâu thuẫn |
| R05 | Hai phát biểu cùng đối tượng, đại lượng, định nghĩa; điều kiện bắt buộc có đủ và trong dung sai | Kết luận mâu thuẫn |
| R06 | Giá trị của hai phát biểu lệch quá dung sai tương đối | Chạy khi R05 chưa cho phép |

Thứ tự của R05 và R06 là điểm quan trọng nhất (Hình 9). Nếu hai phát biểu khác định nghĩa, hoặc có một điều kiện lệch quá dung sai, kết luận là "không so sánh được". Nếu không có gì lệch nhưng thiếu một điều kiện bắt buộc, kết luận là "thiếu bằng chứng". Chỉ khi qua được cả hai bước, chương trình mới xét giá trị có mâu thuẫn hay không.

![Hình 9. Luồng kiểm tra một hồ sơ. Hồ sơ và kết luận cùng được xuất thành đồ thị RDF để truy vấn.](figures/so_do_kiem_tra.png)

### 5.2 Chương trình demo

Chương trình `demo.py` mở một hồ sơ, chạy sáu quy tắc và in từng kết luận kèm lý do và vị trí bằng chứng. Em minh họa bằng ba hồ sơ cho ba loại kết luận.

**Không so sánh được.** Hình 10 là hồ sơ R-001. Dung lượng danh định 1,1 Ah trong datasheet và dung lượng đo 1,1000807 Ah của Severson không được đem so, vì khác định nghĩa (nominal và test-reference).

![Hình 10. Demo trên hồ sơ thật R-001 (chạy ngày 08/12/2026): 21 lần kiểm, 20 nhất quán, 1 không so sánh được.](figures/log_07_demo_r001.jpg)

**Mâu thuẫn.** Hình 11 là hồ sơ biến thể MT-12: ba giá trị dung lượng đo của Severson trong cùng một nhóm so sánh, trong đó giá trị thứ hai đã bị sửa giảm 5%. Dung sai của chính sách là 2%, nên chương trình báo mâu thuẫn cho hai cặp có chứa giá trị bị sửa.

![Hình 11. Demo trên hồ sơ MT-12 (chạy ngày 08/12/2026): hai kết luận mâu thuẫn, mỗi kết luận ghi độ lệch cho phép, độ lệch thực tế và vị trí của hai số đo trong tệp dữ liệu.](figures/log_08_demo_mt12.jpg)

**Thiếu bằng chứng.** Hồ sơ R-008 so năng lượng stack mà BYD công bố (5,12 kWh ở 25 °C, 0,2C, 100% DOD) với giá trị em tính từ hai module (2 × 2,56 kWh). Kết quả của `python demo.py cases/test/R-008`, rút gọn phần liệt kê đầu vào:

```
[R05 insufficient_evidence] byd-stack-usable-energy <-> byd-stack-usable-energy-derived
  Lý do: Thiếu context/policy để xác định comparability.
  Kiểm temperatureC: kỳ vọng both, thực tế 25 vs None -> missing
  Kiểm cRate: kỳ vọng both, thực tế 0.2 vs None -> missing
  Kiểm socWindow: kỳ vọng both, thực tế 100%DOD vs None -> missing
  Bằng chứng: ev-byd-datasheet [SourceDocument] ... | locator: p.2, table: technical parameters
  Bằng chứng: ev-byd-derivation [DerivationRecord] E_stack_usable = 2 * E_module_usable ...
```

Hai giá trị bằng nhau, nhưng giá trị dẫn xuất không kèm điều kiện thử. Chương trình báo thiếu ba điều kiện thay vì xác nhận hai số khớp nhau.

### 5.3 Câu hỏi năng lực

| Mã | Câu hỏi |
|---|---|
| ECQ1 | Phát biểu thuộc đối tượng nào, cấp nào, là thành phần của gì? |
| ECQ2 | Giá trị là công bố, đo hay dẫn xuất; từ nguồn, phương pháp và điều kiện nào? |
| ECQ3 | Hai phát biểu có so trực tiếp được không, khác nhau ở đâu? |
| ECQ4 | Phát biểu nào thiếu trường, sai đơn vị, sai định nghĩa hoặc sai đối tượng? |
| ECQ5 | Hai phát biểu có đủ bằng chứng và có mâu thuẫn không? |
| ECQ6 | Cần bổ sung gì để kiểm tra tiếp? |

Mỗi câu hỏi có một mẫu truy vấn SPARQL trong thư mục `protocol/cq/`, chạy trên đồ thị tri thức của hồ sơ như ví dụ ở mục 4.4.

## Chương 6. Thiết kế đánh giá

### 6.1 Quy trình

Nguyên tắc em đặt ra là nhãn kỳ vọng phải có trước kết quả. Năm bước ở Hình 12 được lưu thành các phiên bản (commit) riêng, nên có thể kiểm lại thứ tự bằng lịch sử mã nguồn (Phụ lục B). Trước khi chạy, chương trình đánh giá kiểm mã băm của đầu vào, nhãn và mã nguồn, và từ chối chạy nếu có tệp bị sửa.

![Hình 12. Quy trình đánh giá năm bước.](figures/so_do_quy_trinh.png)

### 6.2 Bộ hồ sơ

- **10 hồ sơ từ nguồn thật:** datasheet cell A123 và số đo Severson; tài liệu của bộ dữ liệu Oxford, một bài báo thứ cấp [17] và số đo ở 1C; tài liệu của bộ dữ liệu ISU-ILCC và số đo ở C/5; datasheet BYD HVS 5.1 và năng lượng stack tính từ module. Nội dung datasheet A123 em lấy qua bản chép công khai của Lecu và cộng sự [3].
- **32 hồ sơ biến thể:** mỗi hồ sơ sửa đúng một chỗ của một hồ sơ gốc. Trong đó 23 hồ sơ cài một lỗi thuộc sáu nhóm (thiếu trường; sai kiểu hoặc đơn vị; sai đối tượng; nhầm công bố và đo; khác điều kiện; mâu thuẫn giá trị), 3 hồ sơ đối chứng vẫn hợp lệ, và 6 hồ sơ nằm đúng tại biên dung sai.

| Tập | Nguồn gốc | Hồ sơ | Phát biểu | Lỗi kỳ vọng |
|---|---|---:|---:|---:|
| Phát triển | Oxford, ISU-ILCC | 20 | 63 | 32 |
| Kiểm tra | A123/Severson, BYD | 22 | 80 | 42 |

Các biến thể của cùng một hồ sơ gốc luôn nằm trong cùng một tập. Không có phát biểu nào trùng giữa hai tập. Có ba loại lỗi chỉ xuất hiện ở tập kiểm tra.

### 6.3 Nhãn kỳ vọng

Nhãn được viết theo một bộ tiêu chí đã lưu trước khi tạo hồ sơ. Nhãn được viết với công cụ AI (xem phần Khai báo sử dụng công cụ AI), và công cụ này đã đọc mã nguồn của bộ kiểm tra trước đó. Em không tổ chức được người chấm thứ hai nên không có hệ số đồng thuận. Vì vậy nhãn không độc lập với chương trình, và đây là hạn chế lớn nhất của phần đánh giá.

### 6.4 Các mức kiểm tra và thước đo

Cùng một bộ hồ sơ được chạy với các mức kiểm tra tăng dần, sau đó với bản đầy đủ bỏ đi từng quy tắc:

- **B0, B0′:** chỉ R01, ở mức lỏng và mức chặt. Đây là đối chứng "chỉ kiểm cấu trúc".
- **B1:** thêm R02 và R03.
- **B2:** thêm R05.
- **B3:** đủ sáu quy tắc.

Một kết luận chỉ được tính là đúng khi đúng cả quy tắc, đối tượng và trạng thái. Em dùng precision, recall, F1, khoảng tin cậy 95% tính bằng bootstrap 2000 lần theo hồ sơ, và số lần kết luận "nhất quán" trong khi thực ra thiếu bằng chứng.

Câu hỏi năng lực được đánh giá riêng bằng 22 câu trên 12 hồ sơ. Đáp án được viết từ dữ liệu đầu vào và tài liệu đặc tả, rồi lưu lại trước lần chạy đầu tiên (commit `a3bb57a`). Một câu chỉ đúng khi tập dòng trả về trùng hoàn toàn với đáp án. Đáp án cũng được viết với công cụ AI đã đọc mã nguồn, nên có cùng hạn chế như nhãn ở mục 6.3.

## Chương 7. Kết quả

### 7.1 Kiểm thử tự động

Trước khi đánh giá, em chạy lại toàn bộ kiểm thử tự động của ba phần mã nguồn (Hình 13): 31 kiểm thử của bộ kiểm tra, 52 kiểm thử của phần ontology mở rộng và 43 kiểm thử của phần mở rộng cấp cell. Cả 126 kiểm thử đều đạt.

![Hình 13. Chạy lại toàn bộ kiểm thử tự động ngày 08/12/2026.](figures/log_01_kiem_thu.jpg)

### 7.2 Bộ kiểm tra trên tập kiểm tra

![Hình 14. Kết quả trên tập kiểm tra (22 hồ sơ, 42 lỗi kỳ vọng) theo bốn mức kiểm tra tăng dần.](figures/bieu_do_f1.png)

| Cấu hình | Tìm đúng | Báo nhầm | Bỏ sót | F1 | Khoảng tin cậy 95% | Nhất quán sai |
|---|---:|---:|---:|---:|---|---:|
| B0: cấu trúc, lỏng | 1 | 0 | 41 | 0,047 | 0,038–0,140 | 19/19 |
| B0′: cấu trúc, chặt | 3 | 0 | 39 | 0,133 | 0,045–0,259 | 18/19 |
| B1: thêm đơn vị, đối tượng | 9 | 0 | 33 | 0,353 | 0,105–0,559 | 18/19 |
| B2: thêm điều kiện so sánh | 28 | 0 | 14 | 0,800 | 0,635–0,920 | 8/19 |
| **B3: đủ sáu quy tắc** | 42 | 0 | 0 | 1,000 | 1,000–1,000 | 0/19 |
| B3 bỏ R04 | 38 | 0 | 4 | 0,950 | 0,885–0,989 | 4/19 |
| B3 bỏ R05 | 13 | 0 | 29 | 0,473 | 0,267–0,640 | 14/19 |
| B3 bỏ R06 | 32 | 0 | 10 | 0,865 | 0,719–0,971 | 4/19 |

Cột "Nhất quán sai" là số lần chương trình kết luận "nhất quán" trong 19 trường hợp mà nhãn là "thiếu bằng chứng". Hình 15 là lần chạy lại chương trình đánh giá, các số trong bảng trên lấy từ kết quả này.

![Hình 15. Chạy lại chương trình đánh giá ngày 08/12/2026. Chương trình kiểm mã băm trước khi chạy. Trong bảng, B0P là B0′; cột NC→INC là số lần "không so sánh được" bị nhầm thành "mâu thuẫn".](figures/log_04_danh_gia.jpg)

Trả lời câu hỏi 3: trên bộ hồ sơ này, kiểm tra thêm đối tượng và ngữ cảnh giảm rõ các kết luận sai. Chỉ kiểm cấu trúc bỏ sót 39 trên 42 lỗi và kết luận "nhất quán" cho 18 trên 19 trường hợp thiếu bằng chứng. Quy tắc kiểm tra điều kiện so sánh (R05) đóng góp nhiều nhất: thêm nó thì F1 tăng từ 0,353 lên 0,800, bỏ nó thì F1 của bản đầy đủ giảm còn 0,473.

Khi đọc bảng này cần lưu ý ba điểm:

- **B3 đạt 42/42 không chứng minh chương trình đúng ngoài thực tế.** Nhãn và chương trình không độc lập (mục 6.3), và các lỗi cài bám sát nội dung quy tắc.
- **Thứ hạng giữa các cấu hình phụ thuộc vào tỷ lệ các nhóm lỗi trong bộ hồ sơ.** Một bộ hồ sơ khác có thể cho khoảng cách khác.
- **Không lần nào "không so sánh được" bị nhầm thành "mâu thuẫn" (0/9), nhưng đây là hệ quả của thiết kế.** R06 chỉ chạy khi R05 cho phép, nên con số này không phải bằng chứng về độ bền.

### 7.3 Câu hỏi năng lực

| Câu hỏi | Đúng | Tổng |
|---|---:|---:|
| ECQ1: đối tượng, cấp | 3 | 3 |
| ECQ2: loại và nguồn giá trị | 4 | 4 |
| ECQ3: so sánh được không | 5 | 5 |
| ECQ4: lỗi cấu trúc, đơn vị, đối tượng | 3 | 3 |
| ECQ5: đủ bằng chứng, mâu thuẫn | 3 | 3 |
| ECQ6: cần bổ sung gì | 3 | 4 |
| Tổng | 21 | 22 |

![Hình 16. Chạy lại phần câu hỏi năng lực và đo thời gian ngày 08/12/2026: đúng 21 trên 22 câu, câu sai là CQ22.](figures/log_05_cau_hoi.jpg)

Câu sai là câu 22, trên hồ sơ Oxford R-010: cần bổ sung gì để số đo đạt mức "yêu cầu chất lượng đo". Đáp án là thiết bị, hiệu chuẩn và mẫu. Chương trình kết luận đúng là thiếu bằng chứng, nhưng danh sách phần còn thiếu lại rỗng. Nguyên nhân là chương trình chỉ kiểm các trường của loại bằng chứng đang có, chưa nêu được khoảng cách tới loại bằng chứng được yêu cầu. Em giữ nguyên lỗi này trong kết quả, không sửa chương trình sau khi đã xem kết quả.

Trả lời câu hỏi 2: mô hình trả lời được các câu hỏi về đối tượng, thông số, phép thử và nguồn trong phạm vi 22 câu đã thử. Phần còn yếu là gợi ý cần bổ sung gì khi bằng chứng thuộc sai loại. Kết quả của ECQ3 đến ECQ5 không độc lập với mục 7.2, vì các câu này truy vấn chính kết luận của bộ kiểm tra.

### 7.4 Thời gian chạy

Em đo trên máy tính cá nhân (Windows, Python 3.13) với 42 hồ sơ, mỗi hồ sơ lặp 20 lần ở bước kiểm tra. Bảng dưới ghi khoảng giá trị của ba lần đo trong ngày 08/12/2026, Hình 16 là một trong ba lần đó:

| Bước | Trung vị mỗi hồ sơ | Lớn nhất |
|---|---:|---:|
| Nạp hồ sơ và chạy sáu quy tắc | 2–5 ms | 3–11 ms |
| Như trên, thêm xuất RDF và đọc lại đồ thị (chạy 1 lần) | 63–144 ms | 88–354 ms |

Thời gian thay đổi theo tải của máy nên chỉ nên đọc ở mức bậc độ lớn. Các hồ sơ này nhỏ, trung bình 3 đến 4 phát biểu mỗi hồ sơ. Em chưa đo trên hồ sơ lớn.

### 7.5 Những điều phát hiện trong quá trình đánh giá

- **Ba lỗi của chương trình đã được sửa.** Tập phát triển làm lộ hai lỗi: R01 không báo khi phát biểu thiếu hẳn khai báo nguồn, và hồ sơ có mã trùng bị từ chối cả hồ sơ thay vì tạo ra kết luận. Sau khi sửa, bản đầy đủ tìm đủ 32 trên 32 lỗi của tập phát triển, so với 29 trước đó. Con số này không phải bằng chứng cải thiện, vì bản sửa nhắm đúng các trường hợp đã thấy. Khi đọc lại mã em thấy lỗi thứ ba: đơn vị `mWh` bị hiểu thành `MWh`, lệch một tỷ lần. Không hồ sơ nào dùng đơn vị này, và kết quả đánh giá trước và sau khi sửa giống nhau hoàn toàn. Cả ba lỗi đều đã có kiểm thử hồi quy.
- **Số công bố và số đo luôn ra "không so sánh được".** Điều này xảy ra ở cả ba nguồn cell (A123/Severson, Oxford, ISU-ILCC), vì datasheet nêu giá trị danh định hoặc định mức, còn số đo là giá trị của một phép thử cụ thể. Chương trình làm đúng đặc tả, nhưng như vậy nó chưa bao giờ kết luận được một datasheet đúng hay sai trên dữ liệu thật.
- **Phát biểu về tuổi thọ chưa biểu diễn được.** Ví dụ "trên 1000 chu kỳ" của A123. Mô hình chưa có đơn vị chu kỳ, đại lượng tỷ lệ phần trăm và dạng phát biểu chặn dưới. Đây lại là loại phát biểu quan trọng của datasheet pin.
- **Lời giải thích của R05 còn chung chung.** Khi hai phát biểu khác định nghĩa, câu lý do vẫn ghi "khác context/policy" (xem Hình 10); người đọc phải xem dòng chi tiết bên dưới mới biết nguyên nhân thật.

Danh sách đầy đủ nằm ở `report/ERROR_ANALYSIS.md`.

## Chương 8. Mở rộng ở cấp cell: độ nhạy theo định nghĩa

Phần mở rộng này minh họa vì sao em bắt buộc phải khai báo định nghĩa của đại lượng. Em dùng số liệu dung lượng theo chu kỳ của ba bộ dữ liệu, tính lại được bằng lệnh `python report/cell_extension_numbers.py`.

| Dữ liệu | Quy mô | Kết quả |
|---|---|---|
| Severson, đợt 2018-02-20 | 47 cell, trong đó 39 cell chạm ngưỡng 80% | Đổi mẫu số từ dung lượng danh định sang trung bình 3 chu kỳ đầu làm tuổi thọ lệch trung vị 2 chu kỳ, tối đa 35. Đổi ngưỡng từ 80% sang 85% làm lệch trung vị 27 hoặc 26 chu kỳ, tùy mẫu số |
| ISU-ILCC | 251 cell | Mỗi cell có 2 đến 80 lần đo dung lượng định kỳ, trung vị 19. Dung lượng ở C/5 giảm trung vị 52,79% |
| Oxford | 8 cell | 519 lần đo đặc tính ở 1C, 40 °C |

Trên đợt dữ liệu Severson này, việc chọn ngưỡng ảnh hưởng lớn hơn nhiều so với việc chọn mẫu số. Với cùng một cell, hai báo cáo có thể nêu hai tuổi thọ khác nhau chỉ vì khác định nghĩa. Nghiên cứu đầy đủ về độ nhạy này là một hướng riêng, không thuộc sản phẩm của môn học.

## Chương 9. Kết luận và hướng phát triển

### 9.1 Kết quả đạt được

Em đã tái lập ba truy vấn của BTO ở mức chức năng, xây dựng mô hình phát biểu và bằng chứng có liên kết với BTO và BattINFO, biểu diễn 42 hồ sơ thành đồ thị tri thức với hơn 12.000 bộ ba, và viết một bộ kiểm tra sáu quy tắc chạy ngoại tuyến. Trên bộ hồ sơ tự dựng, việc kiểm tra đối tượng, điều kiện và bằng chứng phát hiện được những lỗi mà kiểm cấu trúc bỏ sót, trong đó kiểm tra điều kiện so sánh đóng góp nhiều nhất. Các truy vấn trên đồ thị trả lời đúng 21 trên 22 câu hỏi năng lực.

### 9.2 Hạn chế

1. **Nhãn không độc lập.** Nhãn và đáp án được viết với công cụ AI đã đọc mã nguồn, không có người chấm thứ hai.
2. **Lỗi cài bám sát quy tắc.** Kết quả hoàn hảo của bản đầy đủ là kiểm tra chương trình khớp đặc tả, chưa phải hiệu năng thực tế.
3. **Ít hồ sơ thật.** Chỉ có 10 hồ sơ, trong đó 3 hồ sơ chỉ là đối chứng hợp lệ.
4. **Không có phép đo cấp pack hay BESS.** Thông số BYD là số công bố.
5. **Chưa xử lý được phát biểu tuổi thọ và phép so số công bố với số đo** (mục 7.5).
6. **Dung sai và điều kiện bắt buộc do em chọn,** chưa được chuyên gia pin góp ý. Chương trình cũng chưa xét độ bất định của phép đo.
7. **Đồ thị tri thức mới ở mức từng hồ sơ.** 42 đồ thị chưa gộp, quy tắc chưa chạy trực tiếp trên đồ thị, và bộ kiểm tra chưa dùng trực tiếp tập con ontology mở rộng. Các lớp module, pack và BESS của phần mở rộng chưa làm.
8. **BTO mới tái lập ở mức chức năng.** Em không có Stardog, các ontology được nhập chưa trọn vẹn, và Hình 10 còn sai khác chưa giải thích được.
9. **Không đánh giá khâu trích xuất.** Hồ sơ được mã hóa sẵn, đề tài không đọc tự động từ PDF.

### 9.3 Khó khăn trong quá trình thực hiện

- Bài báo gốc dùng công cụ suy luận thương mại nên em phải tìm chế độ suy luận thay thế và mất khá nhiều thời gian để hiểu vì sao kết quả lệch một hai dòng.
- Kho dữ liệu công khai của BTO không hoàn toàn trùng với hình trong bài, nên có chỗ em chỉ ghi nhận được sai khác mà không kết luận được nguyên nhân.
- Dữ liệu đo công khai hầu như chỉ có ở cấp cell. Em không tìm được dữ liệu đo ở cấp pack hay BESS kèm hồ sơ kỹ thuật, nên phải thu hẹp phạm vi so với dự định ban đầu.
- Việc đọc dữ liệu thô dễ sai: lần đọc đầu bộ ISU-ILCC bị sai ở 40 trên 251 cell và phải sửa lại, còn một tệp của bộ Severson tải về bị thiếu nên em chưa dựng lại được đủ bộ 124 cell.
- Em không tìm được người thứ hai để chấm nhãn độc lập trong thời gian của môn học.

### 9.4 Hướng phát triển

1. Nhờ người thứ hai chấm độc lập một phần hồ sơ. Gói chấm mù 15 hồ sơ đã được chuẩn bị sẵn (`tools/rater2.py`).
2. Thêm đại lượng tuổi thọ và tỷ lệ dung lượng còn lại, kèm ngưỡng và dạng chặn dưới.
3. Đặt chính sách có nguồn để so giá trị danh định với số đo trong đúng điều kiện nhà sản xuất nêu.
4. Thêm hồ sơ thật ở cấp module và pack có dữ liệu đo.
5. Gộp các hồ sơ thành một đồ thị tri thức chung và cho ECQ6 nêu đúng phần bằng chứng còn thiếu.

## Khai báo sử dụng công cụ AI

Trong đề tài em có sử dụng công cụ AI, chủ yếu là Claude của Anthropic, để hỗ trợ viết mã, dựng hồ sơ kiểm thử, viết nhãn kỳ vọng và đáp án câu hỏi năng lực, phân tích lỗi, và soạn thảo báo cáo này. Phạm vi, hướng làm và các quyết định chính do em chọn. Các con số trong báo cáo lấy từ kết quả chạy chương trình và có lệnh để chạy lại ở Phụ lục A. Nhãn và đáp án viết với AI không được coi là nhãn độc lập.

## Tài liệu tham khảo

[1] P. Del Nostro, G. Goldbeck, F. Kienberger, M. Moertelmaier, A. Pozzi, N. Al-Zubaidi-R-Smith, D. Toti, "Battery testing ontology: An EMMO-based semantic framework for representing knowledge in battery testing and battery quality control," *Computers in Industry*, 164, 104203, 2025. doi:10.1016/j.compind.2024.104203

[2] S. Clark, F. L. Bleken, S. Stier, E. Flores, C. W. Andersen, và cộng sự, "Toward a Unified Description of Battery Data," *Advanced Energy Materials*, 12(17), 2102702, 2022. doi:10.1002/aenm.202102702

[3] A. Lecu, L. Hawizy, A. Groza, "Reconciling Manufacturer Claims with Measured Degradation in Commercial Lithium-Ion Cells: A Provenance-Aware Knowledge Graph with Coverage-Gated Abstention," *Batteries*, 12(8), 314, 2026. doi:10.3390/batteries12080314

[4] Y. Preger, R. Wittman, S. J. Harris, M. Dubarry, "Are Capacity and Energy Loss Equivalent Metrics for Battery Aging Reporting?," *Journal of Electrochemical Energy Conversion and Storage*, 23(2), 021109, 2026. doi:10.1115/1.4071224

[5] M. Dubarry, S. J. Harris, R. M. Wittman, Y. Preger, "A mechanistic investigation of the relationship between battery energy and capacity," *Joule*, 10(10), 102540, 2026. doi:10.1016/j.joule.2026.102540

[6] K. A. Severson, P. M. Attia, N. Jin, và cộng sự, "Data-driven prediction of battery cycle life before capacity degradation," *Nature Energy*, 4(5), 383–391, 2019. doi:10.1038/s41560-019-0356-8

[7] C. Birkl, "Oxford Battery Degradation Dataset 1," University of Oxford, 2017. doi:10.5287/bodleian:KO2kdmYGg

[8] A. Thelen, T. Li, J. Liu, C. Tischer, C. Hu, "ISU-ILCC Battery Aging Dataset," Iowa State University, 2023. doi:10.25380/iastate.22582234.v2

[9] C. Soufi, A. Ayadi, T. Mesbahi, A. Samet, C. Lallement, "BPO—A battery production ontology for traceable, transparent, and sustainable electric vehicle batteries," *Journal of Web Semantics*, 89, 100877, 2026. doi:10.1016/j.websem.2026.100877

[10] G. Fierro, "Evidence-Carrying Validation for Knowledge Graphs," arXiv:2608.15948, 2026.

[11] T. John, E. B. Johnsen, E. Kamburjan, "Mutation-based testing of knowledge graphs," *Empirical Software Engineering*, 31(4), 99, 2026. doi:10.1007/s10664-026-10810-w

[12] BYD, "Battery-Box Premium HVS BCU2.0 Datasheet," V1.0, 2025.

[13] W3C, "SPARQL 1.1 Query Language," W3C Recommendation, 2013. https://www.w3.org/TR/sparql11-query/

[14] W3C, "Shapes Constraint Language (SHACL)," W3C Recommendation, 2017. https://www.w3.org/TR/shacl/

[15] W3C, "PROV-O: The PROV Ontology," W3C Recommendation, 2013. https://www.w3.org/TR/prov-o/

[16] QUDT, "Quantities, Units, Dimensions and Data Types Ontologies." https://qudt.org/

[17] A. Herle, J. Channegowda, D. Prabhu, "Overcoming limited battery data challenges: A coupled neural network approach," arXiv:2111.15348, 2021.

## Phụ lục A. Hướng dẫn chạy lại

Cần hai môi trường Python, cài từ danh sách thư viện đã khóa phiên bản:

- Python 3.12 với `research/bto_reproduction/requirements.lock.txt` cho phần tái lập BTO;
- Python 3.13 với `research/bess_evidence_validation/requirements.v3.lock.txt` cho các phần còn lại.

Cài bằng `pip install --only-binary :all: -r <tệp lock>`. Đặt `TMP`, `TEMP`, `TMPDIR` về một thư mục ghi được, và `BEV_DATA_ROOT` về thư mục gốc dự án. Các lệnh dưới đây chạy từ `research/bess_evidence_validation`.

```
python -m unittest discover -s tests -p "test_*.py"       # bộ kiểm tra: 31 kiểm thử
python -m unittest discover -s v2/tests -p "test_*.py"    # ontology mở rộng: 52 kiểm thử
python -m unittest discover -s v3/tests -p "test_*.py"    # mở rộng cấp cell: 43 kiểm thử
python v2/tbox/verify_imports.py                          # và verify_mapping, verify_subsets
python run_all.py                                         # kết quả giai đoạn đầu
python tools/audit_cases.py                               # trùng lặp giữa hai tập
python tools/run_e1.py                                    # mục 7.2
python tools/run_cq.py                                    # mục 7.3 và 7.4
python report/cell_extension_numbers.py                   # chương 8
python demo.py                                            # demo ba hồ sơ mẫu
python report/progress_figures.py report/figures          # hình và số liệu đồ thị (cần matplotlib)
python report/build_docx.py                               # báo cáo Word (cần python-docx)
python tools/build_submission.py <out.zip>                # gói nộp kèm mã băm
```

Phần tái lập BTO chạy từ `research/bto_reproduction`:

```
python replay_saved_baseline.py --run --out <thư mục>
```

Hai thư viện matplotlib và python-docx chỉ dùng để dựng hình và tệp Word, không nằm trong danh sách khóa. Các ảnh chụp màn hình là ảnh chụp cửa sổ dòng lệnh khi chạy đúng các lệnh trên. Dữ liệu thô lớn không kèm theo gói nộp; địa chỉ và mã SHA-256 ghi trong `v2/data/data_register.csv` và `v3/data/register_v3.csv`.

## Phụ lục B. Dấu vết của bộ đánh giá

| Bước | Commit |
|---|---|
| Giao thức và bộ tiêu chí gán nhãn | `18cfdda`, bổ sung `04c36ec` |
| Đầu vào của 42 hồ sơ, chưa có nhãn | `81b6b69` |
| Nhãn kỳ vọng | `50b55fe` |
| Khóa mã băm lần đầu | `4324cfc` |
| Kết quả đánh giá lần đầu | `b9b80b8` |
| Sửa hai lỗi chương trình (phiên bản quy tắc 1.1.0) | `b9bcd5a` |
| Sửa lỗi đọc đơn vị (phiên bản quy tắc 1.1.1) | `dd0bbc4` |
| Câu hỏi năng lực, đáp án và truy vấn, trước lần chạy đầu | `a3bb57a` |

Số liệu ở mục 7.2 tính trên phiên bản 1.1.1 với bản khóa `bench/freeze_2026-12-08_a3_r4.json`. Kết quả trên tập kiểm tra giống nhau ở cả ba phiên bản quy tắc.
