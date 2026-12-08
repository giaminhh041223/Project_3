# Ontology tích hợp bằng chứng thử nghiệm để kiểm tra tính nhất quán của hồ sơ kỹ thuật hệ thống lưu trữ năng lượng bằng pin (BESS)

**Báo cáo cuối kỳ Project 3**

Sinh viên thực hiện: ............................................

Mã số sinh viên: ............................................

Giảng viên hướng dẫn: ............................................

Trường / Khoa: ............................................

Bản thảo ngày 08/12/2026, soạn với sự hỗ trợ của công cụ AI, chưa có người đọc duyệt. Xóa dòng này sau khi đã đọc và sửa xong.

<!-- pagebreak -->

<!-- toc -->

<!-- pagebreak -->

## Tóm tắt

Hồ sơ kỹ thuật của một hệ thống lưu trữ năng lượng bằng pin (BESS) gộp nhiều phát biểu thông số lấy từ datasheet, báo cáo thử nghiệm và giá trị tính toán, ở nhiều cấp (cell, module, stack) và nhiều điều kiện đo. Kiểm tra cấu trúc thông thường không phát hiện được các lỗi như so hai số khác định nghĩa, hay dùng datasheet làm bằng chứng đo. Đề tài xây dựng một mô hình liên kết phát biểu với bằng chứng và một bộ kiểm tra ngoại tuyến gồm sáu quy tắc, trả về một trong bốn kết luận: nhất quán trong phạm vi đã kiểm, mâu thuẫn, thiếu bằng chứng, hoặc không so sánh được. Mỗi kết luận có mã quy tắc, lý do và vị trí bằng chứng trong tài liệu gốc.

Kết quả chính gồm ba phần:

- **Tái lập bài nền.** Ba truy vấn minh họa của Battery Testing Ontology (BTO) được chạy lại ở mức đối chiếu chức năng, khớp 16 trên 17 dòng kỳ vọng. Các sai khác được truy nguyên và giữ nguyên.
- **Đánh giá bộ kiểm tra.** Trên 22 hồ sơ của tập kiểm tra với 42 lỗi kỳ vọng, chỉ kiểm cấu trúc đạt F1 0,133 và kết luận "nhất quán" cho 18 trên 19 trường hợp thực ra thiếu bằng chứng. Bản đủ sáu quy tắc tìm đúng cả 42 lỗi.
- **Trả lời câu hỏi năng lực.** Sáu mẫu truy vấn SPARQL trên đồ thị xuất ra trả lời đúng 21 trên 22 câu hỏi có đáp án viết trước.

Kết quả 42/42 chỉ cho thấy chương trình làm đúng đặc tả. Nó không chứng minh chương trình đúng trên hồ sơ thực tế, vì nhãn do một người gán duy nhất là công cụ AI đã đọc mã nguồn, và các lỗi được cài dựa trên chính nội dung quy tắc. Trên dữ liệu thật, mọi phép so giữa số công bố và số đo đều ra "không so sánh được", và các phát biểu về tuổi thọ chưa biểu diễn được.

## 1. Giới thiệu

### 1.1 Bài toán

Một hồ sơ BESS thường trả lời những câu như: stack này chứa bao nhiêu năng lượng khả dụng, cell bên trong có dung lượng bao nhiêu, con số đó do ai công bố hay do ai đo, ở nhiệt độ và tốc độ xả nào. Các phát biểu này đến từ nhiều nguồn, nên có ba kiểu sai khó thấy:

- **Sai đối tượng:** lấy số của cell gán cho module hoặc stack, hoặc dùng bằng chứng của đối tượng này cho đối tượng khác.
- **Sai loại bằng chứng:** ghi là "đo được" nhưng nguồn chỉ là datasheet của nhà sản xuất.
- **So sánh không hợp lệ:** đặt dung lượng danh định cạnh dung lượng đo, hoặc hai số đo ở hai nhiệt độ khác nhau, rồi kết luận là mâu thuẫn.

Hai con số khác nhau chưa chắc là mâu thuẫn. Muốn kết luận mâu thuẫn, trước hết phải xác định hai con số có so được với nhau không. Đây là ý chính mà đề tài đưa vào bộ kiểm tra.

### 1.2 Câu hỏi nghiên cứu

- **RQ1.** Tái lập được những truy vấn nào của BTO, và sai khác nào do dữ liệu, phiên bản, truy vấn hoặc suy luận?
- **RQ2.** Mô hình liên kết có trả lời được các câu hỏi năng lực về đối tượng, thông số, phép thử và nguồn không?
- **RQ3.** Kiểm tra đối tượng và ngữ cảnh có giảm kết luận sai về tính nhất quán so với chỉ kiểm tra cấu trúc không?

### 1.3 Phạm vi

Dữ liệu đo chỉ có ở cấp cell, lấy từ ba bộ dữ liệu công khai: Oxford [7], Severson và cộng sự [6], ISU-ILCC [8]. Hồ sơ cấp module và stack là BYD Battery-Box Premium HVS 5.1 [12], chỉ ở mức thông số nhà sản xuất công bố. Đề tài không có phép đo cấp pack hay BESS và không suy từ cell lên cấp cao hơn. Đề tài cũng không làm điều khiển, dự báo tuổi thọ, chứng nhận an toàn, hay hỏi đáp bằng mô hình ngôn ngữ lớn.

### 1.4 Đầu ra

1. Bản tái lập BTO có phiên bản, đầu vào, kết quả và danh sách sai khác.
2. Mô hình phát biểu và bằng chứng, kèm bảng ánh xạ sang BTO, BattINFO, QUDT và PROV-O.
3. Bộ kiểm tra sáu quy tắc, sáu mẫu truy vấn cho câu hỏi năng lực, và ràng buộc SHACL cho phần cấu trúc.
4. Bộ đánh giá 42 hồ sơ có nhãn viết và khóa trước khi chạy.
5. Chương trình demo và hướng dẫn chạy lại toàn bộ kết quả.

## 2. Cơ sở và công trình liên quan

### 2.1 Đồ thị tri thức, ontology và SHACL

RDF biểu diễn thông tin thành các bộ ba chủ thể, thuộc tính, giá trị. Ontology quy định các lớp và quan hệ được dùng, còn SPARQL là ngôn ngữ truy vấn [13]. SHACL [14] mô tả hình dạng dữ liệu hợp lệ, ví dụ mỗi phát biểu phải có đúng loại giá trị và ít nhất một nguồn. PROV-O [15] cung cấp từ vựng về nguồn gốc dữ liệu, QUDT [16] cung cấp định danh cho đại lượng và đơn vị.

SHACL lõi phù hợp với kiểm tra cấu trúc. Các câu hỏi như "hai phát biểu này có so được không theo chính sách dung sai đã chọn" cần so nhiều nút và tính toán, nên đề tài viết chúng thành quy tắc riêng trong chương trình.

### 2.2 Ontology cho pin

BTO [1] là ontology ứng dụng cho thử nghiệm và kiểm soát chất lượng pin, xây trên EMMO và CHAMEO. Nó mô tả phương pháp thử, thiết bị, hiệu chuẩn, môi trường và dữ liệu đo, kèm 11 câu hỏi năng lực và một tình huống thử cao áp màng ngăn (separator). BTO là bài nền của đề tài.

BattINFO [2] mô tả pin từ cấp cell trở xuống: thành phần, vật liệu, giao diện và quá trình điện hóa. Đề tài lấy thuật ngữ về đối tượng pin và đại lượng từ nhánh này. BPO [9] tập trung vào quá trình sản xuất và truy vết theo yêu cầu hộ chiếu pin. Cả ba cung cấp từ vựng; bài toán một phát biểu có đủ bằng chứng hay không nằm ngoài trọng tâm của chúng.

### 2.3 Đối chiếu số công bố với số đo

Công trình gần nhất là của Lecu và cộng sự [3]. Nhóm này xây đồ thị tri thức cho cell thương mại, tách phát biểu, số đo và nguồn gốc, rồi gắn cờ điều kiện có so được hay không cho từng cặp. Khi so phát biểu với số đo, chỉ cần một điều kiện không được nêu là cặp đó bị coi là không so được. Ví dụ của họ là phát biểu "trên 1000 chu kỳ" của cell A123 so với trung vị 736 chu kỳ trên 124 cell Severson: khoảng cách được báo cáo, nhưng không bị kết luận là sai. Họ cũng tìm thấy 14 trên 43 phép so giữa các tài liệu có xung đột giá trị hoặc khác điều kiện.

Preger và cộng sự [4] cho thấy ngay cả việc chọn dung lượng hay năng lượng làm thước đo lão hóa cũng đổi kết quả: ở một số cell, số chu kỳ tới ngưỡng 80% giảm tới 15% khi tính theo năng lượng. Dubarry và cộng sự [5] giải thích độ lệch này bằng các cơ chế suy giảm. Hai bài này ủng hộ lựa chọn bắt buộc mỗi phát biểu phải khai báo định nghĩa của đại lượng.

### 2.4 Giải thích và kiểm thử đồ thị tri thức

Fierro [10] đề xuất kiểm tra SHACL trả về bằng chứng cho cả trường hợp đạt và không đạt, thay vì chỉ báo đạt hay không. John và cộng sự [11] kiểm thử phần mềm dùng đồ thị tri thức bằng cách tạo biến thể có kiểm soát theo đặc thù miền. Bộ đánh giá ở chương 6 dùng cùng ý tưởng biến thể, áp cho hồ sơ pin.

### 2.5 Vị trí của đề tài

Từ chối so sánh khi thiếu điều kiện **không phải** là điểm mới, vì Lecu và cộng sự đã có. So với công trình đó, đề tài khác ở bốn điểm:

- Kiểm cả cấp đối tượng (cell, module, stack) và phạm vi của bằng chứng.
- Kiểm mức bằng chứng theo loại phát biểu và mục đích sử dụng.
- Tách bốn kết luận và gắn mỗi kết luận với một quy tắc cụ thể.
- Nối từ vựng với BTO và BattINFO.

Ngược lại, công trình của Lecu và cộng sự mạnh hơn ở dữ liệu thật (103 phát biểu từ datasheet, hai người gán nhãn) và có phần trích xuất tự động cùng dự đoán tuổi thọ. Đề tài không có các phần này. Khảo sát tài liệu ở đây là khảo sát định hướng, không phải tổng quan hệ thống. Các bài [1] đến [4] được tra cứu trên bản toàn văn; [5] mới đọc tóm tắt và các điểm chính; [9] đến [11] chỉ đọc tóm tắt.

## 3. Tái lập BTO (RQ1)

### 3.1 Thiết lập

Đề tài dùng kho mã công khai của BTO tại commit `c4bcc825`, không sửa tệp nào. Đầu vào chính là tệp gộp lược đồ và cá thể, gồm 752 bộ ba. Kết quả kỳ vọng được chép từ ảnh Hình 9, 10 và 11 của bài báo vào một tệp riêng (17 dòng, 65 ô) trước khi so.

Bài gốc chạy truy vấn trên Stardog với mức suy luận SL, cần giấy phép. Đề tài thay bằng ba chế độ suy luận mở: RDFS của thư viện owlrl, RDFS có bỏ một luật gộp chuỗi ký tự (chế độ chính), và OWL RL. Vì vậy kết quả dưới đây là đối chiếu chức năng, không phải dựng lại môi trường của tác giả.

### 3.2 Kết quả

| Chế độ suy luận | Hình 9 | Hình 10 | Hình 11 |
|---|---|---|---|
| RDFS bỏ luật gộp chuỗi (chính) | 3/3 | 7/8, trả 9 dòng | 6/6 |
| RDFS của owlrl | 3/3 | 7/8 | 6/6, thừa 1 dòng |
| OWL RL, kèm các ontology được nhập | 3/3 | 7/8, trả 11 dòng | 6/6 |

Bảng ghi số dòng khớp trên số dòng kỳ vọng. Khớp được tính theo nội dung hiển thị trong ảnh, không phải theo từng định danh RDF. Chế độ chính được chạy lại ngày 08/12/2026 và cho kết quả trùng với bản đã lưu.

### 3.3 Nguyên nhân sai khác

- **Hình 11 thừa một dòng ở owlrl RDFS.** Một luật của thư viện coi hai chuỗi cùng nội dung nhưng khác nhãn ngôn ngữ là một, nên tên nhà sản xuất bị lặp. Bỏ riêng luật này thì khớp 6/6.
- **Hình 10 thiếu một dòng và thừa hai dòng.** Dòng có đơn vị fA trong ảnh không có trong 9 bản dữ liệu công khai đã quét. Một trong hai dòng thừa, `HardwareType1`, có trong dữ liệu nhưng không có trong ảnh. Có thể cơ sở dữ liệu của tác giả khác bản công khai, hoặc ảnh bị cắt; đề tài chưa kiểm được và không sửa dữ liệu để ép khớp.
- **Các ontology được nhập không trọn vẹn.** Ba mục có định danh khác với khai báo, một mục không tìm thấy, và hai phiên bản beta của EMMO cùng xuất hiện.
- **Dữ liệu mẫu có mâu thuẫn logic khi khai báo đầy đủ kiểu thuộc tính.** Bộ suy luận HermiT chỉ ra rằng hai cá thể chiều dài và chiều rộng dùng chung một cá thể đơn vị. EMMO khai báo thuộc tính cha là inverse functional, nên hai cá thể bị coi là một và dẫn tới 50 = 70. Ở bản nguyên trạng, HermiT báo nhất quán vì công cụ bỏ qua 16 bộ ba không dịch được.

**Trả lời RQ1.** Tái lập được cả ba truy vấn ở mức đối chiếu chức năng, 16 trên 17 dòng kỳ vọng ở chế độ chính. Sai khác ở Hình 11 đến từ luật suy luận. Sai khác ở Hình 10 nằm giữa dữ liệu công khai và ảnh trong bài, nguyên nhân chưa xác định. Danh sách đầy đủ nằm ở `research/bto_reproduction/GAPS.md`.

## 4. Mô hình phát biểu và bằng chứng

### 4.1 Đơn vị dữ liệu

Một **hồ sơ** (bundle) gồm sáu thành phần:

| Thành phần | Nội dung |
|---|---|
| Đối tượng | mã, cấp (cell, module, pack, stack, system, sample), quan hệ là thành phần của |
| Phát biểu (claim) | một thông số của một đối tượng |
| Ngữ cảnh | phương pháp, nhiệt độ, tốc độ sạc xả, khoảng trạng thái sạc |
| Bằng chứng | tài liệu công bố, bản ghi đo, bản ghi đo có hiệu chuẩn, hoặc công thức dẫn xuất |
| Nhóm so sánh | các phát biểu mà hồ sơ đặt cạnh nhau để so |
| Chính sách | các điều kiện bắt buộc phải khớp và dung sai |

Mỗi phát biểu phải khai báo rõ ba thuộc tính mà hồ sơ thông thường hay bỏ qua:

- **Định nghĩa của đại lượng:** danh định (nominal), định mức (rated), khả dụng (usable), giới hạn (limit), hoặc giá trị đo tham chiếu (test-reference).
- **Loại khẳng định:** công bố (published), đo được (measured), hoặc dẫn xuất (derived).
- **Mục đích dùng:** mô tả, so sánh, hoặc yêu cầu chất lượng đo (quality-qualified).

Hình 1 minh họa mô hình trên một hồ sơ thật. Dung lượng 1,1 Ah trong datasheet và dung lượng đo 1,1000807 Ah gần như bằng nhau, nhưng bộ kiểm tra không kết luận là "khớp", vì một bên là giá trị danh định còn bên kia là một lần đo ở chu kỳ đầu.

![Hình 1. Mô hình phát biểu và bằng chứng trên hồ sơ R-001 (cell A123 trong bộ dữ liệu Severson).](figures/so_do_mo_hinh.png)

### 4.2 Yêu cầu bằng chứng

| Loại khẳng định | Mục đích dùng | Bằng chứng tối thiểu |
|---|---|---|
| Công bố | mô tả, so sánh | tài liệu có nhà xuất bản, tên tài liệu và vị trí |
| Đo được | mô tả, so sánh | bản ghi đo có mã phép thử, đối tượng, phương pháp, nguồn và vị trí |
| Dẫn xuất | mô tả, so sánh | công thức, đầu vào và đơn vị |
| Bất kỳ | yêu cầu chất lượng đo | bản ghi đo có thêm thiết bị, hiệu chuẩn và mẫu |

Không nguồn nào trong đề tài đạt mức cuối cùng, vì các bộ dữ liệu công khai đã dùng không kèm hồ sơ hiệu chuẩn theo từng phép đo.

### 4.3 Liên kết với BTO và BattINFO

Từ vựng của bộ kiểm tra là từ vựng cục bộ, có bảng ánh xạ sang BTO, BattINFO, QUDT và PROV-O. Phần mở rộng (gọi là v2) trích các tập con ontology có ghim phiên bản:

| Thành phần | Quy mô | Kết quả kiểm tự động |
|---|---|---|
| Tập con BTO | 711 bộ ba | 32/32 ràng buộc giải được |
| Tập con BattINFO và ontology nền | 2818 bộ ba, 212 lớp | 135/135 ràng buộc giải được, 0 tham chiếu treo |
| Bảng ánh xạ | 49 dòng | 0 lỗi |
| Các ontology được nhập | 47 mục | 21 khớp, 1 thuộc bộ khác, 5 khớp qua tên thay thế, 5 khác phiên bản, 15 vắng có ghi lý do |

Bộ kiểm tra **chưa** nạp trực tiếp các tập con này khi chạy quy tắc. Rà soát ánh xạ do công cụ AI hỗ trợ, chưa có chuyên gia ontology đọc lại.

## 5. Bộ kiểm tra và câu hỏi năng lực

### 5.1 Sáu quy tắc

| Mã | Kiểm gì | Không bao giờ làm |
|---|---|---|
| R01 | Đủ trường bắt buộc, giá trị liệt kê hợp lệ, mã không trùng | Tự điền trường thiếu |
| R02 | Đơn vị đúng thứ nguyên của đại lượng, định nghĩa hợp lệ | Đổi Ah sang kWh |
| R03 | Đối tượng tồn tại, cấp hợp lệ, quan hệ thành phần không tạo vòng | Suy từ cell lên pack |
| R04 | Bằng chứng đủ cho loại khẳng định và mục đích, đúng đối tượng | Kết luận mâu thuẫn |
| R05 | Hai phát biểu cùng đối tượng, đại lượng, định nghĩa; điều kiện bắt buộc có đủ và trong dung sai | Kết luận mâu thuẫn |
| R06 | Giá trị của hai phát biểu lệch quá dung sai tương đối | Chạy khi R05 chưa cho phép |

Thứ tự của R05 và R06 là điểm quan trọng nhất (Hình 2). Nếu hai phát biểu khác định nghĩa, hoặc có một điều kiện lệch quá dung sai, kết luận là "không so sánh được". Nếu không có gì lệch nhưng thiếu một điều kiện bắt buộc, kết luận là "thiếu bằng chứng". Chỉ khi qua cả hai bước, chương trình mới xét giá trị có mâu thuẫn hay không.

![Hình 2. Luồng kiểm tra một hồ sơ. Hồ sơ và kết luận cùng được xuất thành đồ thị RDF để truy vấn.](figures/so_do_kiem_tra.png)

### 5.2 Ví dụ kết quả

Dưới đây là kết quả của `python demo.py cases/test/R-008`, rút gọn phần liệt kê đầu vào. Hồ sơ này so năng lượng stack mà BYD công bố (5,12 kWh ở 25 °C, 0,2C, 100% DOD) với giá trị tính từ hai module (2 × 2,56 kWh).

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

Mỗi câu hỏi có một mẫu truy vấn SPARQL trong `protocol/cq/`, chạy trên đồ thị RDF xuất từ hồ sơ và kết quả kiểm tra.

## 6. Thiết kế đánh giá

### 6.1 Quy trình

Nhãn kỳ vọng phải có trước kết quả. Năm bước ở Hình 3 được lưu thành các commit riêng, nên kiểm lại được thứ tự bằng lịch sử git. Chương trình đánh giá kiểm mã băm của đầu vào, nhãn và mã nguồn trước khi chạy, và từ chối chạy nếu có tệp bị sửa.

![Hình 3. Quy trình đánh giá năm bước.](figures/so_do_quy_trinh.png)

### 6.2 Bộ hồ sơ

- **10 hồ sơ từ nguồn thật:** datasheet cell A123 và số đo Severson; tài liệu bộ dữ liệu Oxford, một bài báo thứ cấp [17] và số đo 1C; tài liệu bộ dữ liệu ISU-ILCC và số đo C/5; datasheet BYD HVS 5.1 và năng lượng stack tính từ module. Nội dung datasheet A123 lấy qua bản chép công khai của Lecu và cộng sự [3].
- **32 hồ sơ biến thể:** mỗi hồ sơ sửa đúng một chỗ của một hồ sơ gốc. Trong đó 23 hồ sơ cài một lỗi thuộc sáu nhóm (thiếu trường; sai kiểu hoặc đơn vị; sai đối tượng; nhầm công bố và đo; khác điều kiện; mâu thuẫn giá trị), 3 hồ sơ đối chứng vẫn hợp lệ, và 6 hồ sơ nằm tại biên dung sai.

| Tập | Nguồn gốc | Hồ sơ | Phát biểu | Lỗi kỳ vọng |
|---|---|---:|---:|---:|
| Phát triển | Oxford, ISU-ILCC | 20 | 63 | 32 |
| Kiểm tra | A123/Severson, BYD | 22 | 80 | 42 |

Các biến thể của cùng một hồ sơ gốc luôn nằm trong một tập. Không có phát biểu nào trùng giữa hai tập. Ba loại lỗi chỉ xuất hiện ở tập kiểm tra.

### 6.3 Nhãn

Nhãn được viết theo một bộ tiêu chí đã lưu trước khi tạo hồ sơ. Người gán nhãn duy nhất là công cụ AI, và công cụ này đã đọc mã nguồn của bộ kiểm tra trước đó. Đề tài không tổ chức người chấm thứ hai nên không có hệ số đồng thuận. Đây là giới hạn lớn nhất của phần đánh giá.

### 6.4 Đối chứng và thước đo

Cùng một bộ hồ sơ được chạy với các mức kiểm tra tăng dần, rồi với bản đầy đủ bỏ đi từng quy tắc:

- **B0, B0′:** chỉ R01, ở mức lỏng và mức chặt. Đây là đối chứng "chỉ kiểm cấu trúc".
- **B1:** thêm R02 và R03.
- **B2:** thêm R05.
- **B3:** đủ sáu quy tắc.

Một kết luận chỉ được tính là đúng khi đúng cả quy tắc, đối tượng và trạng thái. Báo cáo dùng precision, recall, F1, khoảng tin cậy 95% bằng bootstrap 2000 lần theo hồ sơ, và số lần kết luận "nhất quán" khi thực ra thiếu bằng chứng.

Câu hỏi năng lực được đánh giá riêng bằng 22 câu trên 12 hồ sơ. Đáp án viết tay từ dữ liệu đầu vào và tài liệu đặc tả, rồi commit trước lần chạy đầu tiên (`a3bb57a`). Một câu chỉ đúng khi tập dòng trả về trùng hoàn toàn với đáp án. Người viết đáp án cũng là công cụ AI đã đọc mã nguồn.

## 7. Kết quả

### 7.1 Bộ kiểm tra trên tập kiểm tra (RQ3)

![Hình 4. Kết quả trên tập kiểm tra (22 hồ sơ, 42 lỗi kỳ vọng) theo bốn mức kiểm tra tăng dần.](figures/bieu_do_f1.png)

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

Cột "Nhất quán sai" là số lần kết luận "nhất quán" trong 19 trường hợp mà nhãn là "thiếu bằng chứng".

**Trả lời RQ3.** Trên bộ hồ sơ này, kiểm tra đối tượng và ngữ cảnh giảm rõ các kết luận sai. Chỉ kiểm cấu trúc bỏ sót 39 trên 42 lỗi và kết luận "nhất quán" cho 18 trên 19 trường hợp thiếu bằng chứng. Kiểm tra điều kiện so sánh (R05) đóng góp nhiều nhất: thêm nó làm F1 tăng từ 0,353 lên 0,800, bỏ nó làm F1 của bản đầy đủ giảm còn 0,473.

Ba điểm cần nhớ khi đọc bảng:

- **B3 đạt 42/42 không chứng minh chương trình đúng ngoài thực tế.** Nhãn và chương trình không độc lập (mục 6.3), và các lỗi cài bám sát nội dung quy tắc.
- **Thứ hạng giữa các cấu hình phụ thuộc vào tỷ lệ các nhóm lỗi trong bộ hồ sơ.** Một bộ hồ sơ khác có thể cho khoảng cách khác.
- **Không lần nào "không so sánh được" bị nhầm thành "mâu thuẫn" (0/9), nhưng đây là hệ quả của thiết kế.** R06 chỉ chạy khi R05 cho phép, nên con số này không phải bằng chứng về độ bền.

### 7.2 Câu hỏi năng lực (RQ2)

| Câu hỏi | Đúng | Tổng |
|---|---:|---:|
| ECQ1: đối tượng, cấp | 3 | 3 |
| ECQ2: loại và nguồn giá trị | 4 | 4 |
| ECQ3: so sánh được không | 5 | 5 |
| ECQ4: lỗi cấu trúc, đơn vị, đối tượng | 3 | 3 |
| ECQ5: đủ bằng chứng, mâu thuẫn | 3 | 3 |
| ECQ6: cần bổ sung gì | 3 | 4 |
| Tổng | 21 | 22 |

Câu sai là câu 22, trên hồ sơ Oxford R-010: cần bổ sung gì để số đo đạt mức "yêu cầu chất lượng đo". Đáp án là thiết bị, hiệu chuẩn và mẫu. Chương trình kết luận đúng là thiếu bằng chứng, nhưng trả về danh sách thiếu rỗng, vì nó chỉ kiểm các trường của loại bằng chứng đang có, không nêu khoảng cách tới loại bằng chứng được yêu cầu. Lỗi này được giữ nguyên trong kết quả, không sửa sau khi đã xem.

**Trả lời RQ2.** Mô hình trả lời được các câu hỏi về đối tượng, thông số, phép thử và nguồn trong phạm vi 22 câu đã thử. Phần còn yếu là gợi ý bổ sung khi bằng chứng thuộc sai loại. Kết quả của ECQ3 đến ECQ5 không độc lập với mục 7.1, vì chúng truy vấn chính kết luận của bộ kiểm tra trên các hồ sơ đã đánh giá.

### 7.3 Thời gian chạy

Đo trên máy cá nhân (Windows, Python 3.13) với 42 hồ sơ, mỗi hồ sơ lặp 20 lần ở bước kiểm tra. Bảng ghi khoảng giá trị của hai lần đo trong cùng ngày:

| Bước | Trung vị mỗi hồ sơ | Lớn nhất |
|---|---:|---:|
| Nạp hồ sơ và chạy sáu quy tắc | 3–5 ms | 6–11 ms |
| Như trên, thêm xuất RDF và đọc lại đồ thị (chạy 1 lần) | 92–144 ms | 134–354 ms |

Thời gian thay đổi theo tải của máy nên chỉ nên đọc ở mức bậc độ lớn. Các hồ sơ này nhỏ, trung bình 3 đến 4 phát biểu mỗi hồ sơ. Đề tài chưa đo trên hồ sơ lớn.

### 7.4 Phát hiện trong quá trình đánh giá

- **Ba lỗi của chương trình đã sửa.** Tập phát triển làm lộ hai lỗi: R01 không báo khi phát biểu thiếu hẳn khai báo nguồn, và hồ sơ có mã trùng bị từ chối cả hồ sơ thay vì tạo kết luận. Sau khi sửa, bản đầy đủ tìm đủ 32 trên 32 lỗi của tập phát triển, so với 29 trước đó; con số này không phải bằng chứng cải thiện vì bản sửa nhắm đúng các ca đã thấy. Đọc lại mã làm lộ lỗi thứ ba: đơn vị `mWh` bị hiểu thành `MWh`, lệch một tỷ lần. Không hồ sơ nào dùng đơn vị này, và kết quả đánh giá trước và sau khi sửa giống nhau hoàn toàn. Cả ba có kiểm thử hồi quy.
- **Số công bố và số đo luôn "không so sánh được".** Điều này xảy ra ở cả ba nguồn cell (A123/Severson, Oxford, ISU-ILCC), vì datasheet nêu giá trị danh định hoặc định mức, còn số đo là giá trị của một phép thử cụ thể. Chương trình làm đúng đặc tả, nhưng như vậy nó chưa bao giờ kết luận được một datasheet đúng hay sai trên dữ liệu thật.
- **Phát biểu về tuổi thọ chưa biểu diễn được.** Ví dụ "trên 1000 chu kỳ" của A123. Mô hình chưa có đơn vị chu kỳ, đại lượng tỷ lệ phần trăm và dạng phát biểu chặn dưới. Đây là loại phát biểu quan trọng của datasheet pin.
- **Lời giải thích của R05 còn chung chung.** Khi hai phát biểu khác định nghĩa, câu lý do vẫn ghi "khác context/policy"; người đọc phải xem dòng chi tiết để biết nguyên nhân thật.

Danh sách đầy đủ nằm ở `report/ERROR_ANALYSIS.md`.

## 8. Mở rộng cấp cell: độ nhạy theo định nghĩa

Phần mở rộng này minh họa vì sao định nghĩa của đại lượng phải là trường bắt buộc. Nó dùng số liệu dung lượng theo chu kỳ của ba bộ dữ liệu, tính lại được bằng `python report/cell_extension_numbers.py`.

| Dữ liệu | Quy mô | Kết quả |
|---|---|---|
| Severson, đợt 2018-02-20 | 47 cell, trong đó 39 cell chạm ngưỡng 80% | Đổi mẫu số từ dung lượng danh định sang trung bình 3 chu kỳ đầu làm tuổi thọ lệch trung vị 2 chu kỳ, tối đa 35. Đổi ngưỡng từ 80% sang 85% làm lệch trung vị 27 hoặc 26 chu kỳ, tùy mẫu số |
| ISU-ILCC | 251 cell | Mỗi cell có 2 đến 80 lần đo dung lượng định kỳ, trung vị 19. Dung lượng ở C/5 giảm trung vị 52,79% |
| Oxford | 8 cell | 519 lần đo đặc tính ở 1C, 40 °C |

Trên đợt Severson này, chọn ngưỡng ảnh hưởng lớn hơn nhiều so với chọn mẫu số. Cùng một cell, hai báo cáo có thể nêu hai tuổi thọ khác nhau chỉ vì khác định nghĩa. Nghiên cứu độ nhạy này một cách đầy đủ là hướng riêng, không thuộc sản phẩm môn học.

## 9. Giới hạn

1. **Nhãn không độc lập.** Một người gán duy nhất là công cụ AI, đã đọc mã nguồn, không có người chấm thứ hai. Điều này áp dụng cho cả nhãn hồ sơ và đáp án câu hỏi năng lực.
2. **Lỗi cài bám sát quy tắc.** Kết quả hoàn hảo của bản đầy đủ là kiểm tra chương trình khớp đặc tả, chưa phải hiệu năng thực tế.
3. **Ít hồ sơ thật.** Chỉ có 10 hồ sơ, trong đó 3 hồ sơ chỉ là đối chứng hợp lệ.
4. **Không có phép đo cấp pack hay BESS.** Thông số BYD là số công bố.
5. **Chưa xử lý được phát biểu tuổi thọ và phép so số công bố với số đo** (mục 7.4).
6. **Dung sai và điều kiện bắt buộc do đề tài chọn,** chưa được chuyên gia pin duyệt. Chương trình cũng chưa xét độ bất định của phép đo.
7. **Bộ kiểm tra chưa dùng trực tiếp tập con ontology v2.** Các lớp module, pack và BESS của v2 chưa làm. Ánh xạ chưa có chuyên gia đọc lại.
8. **BTO mới tái lập ở mức chức năng.** Không có Stardog, các ontology được nhập chưa trọn vẹn, và Hình 10 còn sai khác chưa giải thích được.
9. **Không đánh giá khâu trích xuất.** Hồ sơ được mã hóa sẵn, đề tài không đọc tự động từ PDF.

## 10. Kết luận và hướng phát triển

Đề tài đã tái lập ba truy vấn của BTO ở mức chức năng, xây mô hình phát biểu và bằng chứng có liên kết với BTO và BattINFO, và một bộ kiểm tra sáu quy tắc chạy ngoại tuyến. Trên bộ hồ sơ tự dựng, kiểm tra đối tượng, điều kiện và bằng chứng phát hiện những lỗi mà kiểm cấu trúc bỏ sót, trong đó kiểm tra điều kiện so sánh đóng góp nhiều nhất. Mô hình trả lời đúng 21 trên 22 câu hỏi năng lực.

Các bước tiếp theo, theo thứ tự ưu tiên:

1. Nhờ người thứ hai chấm độc lập một phần hồ sơ. Gói chấm mù 15 hồ sơ đã chuẩn bị sẵn (`tools/rater2.py`).
2. Thêm đại lượng tuổi thọ và tỷ lệ dung lượng còn lại, kèm ngưỡng và dạng chặn dưới.
3. Đặt chính sách có nguồn để so giá trị danh định với số đo trong điều kiện nhà sản xuất nêu.
4. Thêm hồ sơ thật ở cấp module và pack, có dữ liệu đo.
5. Cho ECQ6 nêu đúng phần bằng chứng còn thiếu so với mức được yêu cầu.

## Khai báo sử dụng công cụ AI

Đề tài sử dụng công cụ AI, chủ yếu là Claude của Anthropic, để hỗ trợ viết mã, dựng hồ sơ kiểm thử, viết nhãn kỳ vọng và đáp án câu hỏi năng lực, phân tích lỗi, và soạn thảo báo cáo này. Phạm vi, hướng làm và các quyết định chính do sinh viên chọn. Các con số trong báo cáo lấy từ kết quả chạy chương trình và có lệnh để chạy lại ở Phụ lục A. Nhãn và đáp án do AI viết không được coi là nhãn độc lập.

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
python tools/run_e1.py                                    # mục 7.1
python tools/run_cq.py                                    # mục 7.2 và 7.3
python report/cell_extension_numbers.py                   # chương 8
python demo.py                                            # demo ba hồ sơ mẫu
python report/progress_figures.py report/figures          # hình (cần matplotlib)
python report/build_docx.py                               # báo cáo Word (cần python-docx)
python tools/build_submission.py <out.zip>                # gói nộp kèm mã băm
```

Phần tái lập BTO chạy từ `research/bto_reproduction`:

```
python replay_saved_baseline.py --run --out <thư mục>
```

Hai thư viện matplotlib và python-docx chỉ dùng để dựng hình và tệp Word, không nằm trong danh sách khóa. Dữ liệu thô lớn không kèm theo gói nộp; địa chỉ và mã SHA-256 ghi trong `v2/data/data_register.csv` và `v3/data/register_v3.csv`.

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

Số liệu ở mục 7.1 tính trên phiên bản 1.1.1 với bản khóa `bench/freeze_2026-12-08_a3_r4.json`. Kết quả trên tập kiểm tra giống nhau ở cả ba phiên bản quy tắc.
