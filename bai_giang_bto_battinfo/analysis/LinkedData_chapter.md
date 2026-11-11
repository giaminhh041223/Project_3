## 2.U. Bài ứng dụng: Demonstrating Linked Battery Data To Accelerate Knowledge Flow in Battery Science (2024)

### 2.U.1. Định danh, vai trò và cách đọc

**Nguồn [L]:** Philipp Dechent, Elias Barbers, Simon Clark, Susanne Lehner, Brady Planden, Masaki Adachi, David A. Howey và Sabine Paarmann. Bản đang đọc là preprint **arXiv:2410.23303v1**, nộp ngày 16/10/2024, gồm 15 trang PDF; tài liệu bổ sung nằm cuối bản này. Nguồn công khai: [trang arXiv](https://arxiv.org/abs/2410.23303v1). Không gán trạng thái phản biện hay số liệu của một bản xuất bản khác cho bản v1 này.

Nếu bài Clark 2022 giải thích vì sao cần một ngôn ngữ chung cho dữ liệu pin, bài này hỏi một câu gần công việc thực tế hơn: **sau khi có ngôn ngữ chung, làm thế nào tổ chức thông tin datasheet, tài liệu khoa học và quy trình thử nghiệm để con người lẫn máy khai thác được?** Ba nhánh ứng dụng là kho thông tin cell và tìm toàn văn; hỏi đáp trên graph bằng LLM; và Battery Cycler Language (BCL). Chúng liên quan với nhau nhưng có đầu vào, đầu ra và mức đánh giá khác nhau. Không dùng kết quả của nhánh hỏi đáp để chứng minh nhánh điều khiển thiết bị đã hoàn tất.

Đọc bài theo chuỗi: nhu cầu ở Abstract/Introduction → mô hình ngữ nghĩa ở 2.1 → quá trình xây kho ở 2.2 → ba case study ở Mục 3 → phạm vi kết luận ở Mục 4 → nguồn, trách nhiệm tác giả và hai ví dụ bổ sung. Bản này có **7 hình chính, 2 hình bổ sung S1–S2, không có bảng được đánh số**. Những bảng số liệu dưới đây là bảng tôi dựng để giảng giải, không phải bảng gốc của tác giả.

### 2.U.2. Abstract, Highlights và Mục 1: vấn đề thực sự là gì?

Tác giả nêu 14.388 bài có cụm “lithium-ion battery” trong Scopus cho năm 2023, xấp xỉ 40 bài/ngày. Đây là số đếm theo truy vấn, cơ sở dữ liệu và thời điểm của bài; không phải số mọi công trình pin trên thế giới và không phải thống kê cập nhật năm 2026. Nó giải thích động cơ: người đọc không thể kiểm tra từng bài, còn tìm title/abstract/keywords có thể bỏ sót loại cell xuất hiện trong phần Experimental.

Một ví dụ rất sát nhu cầu nghiên cứu: bạn muốn tìm công trình thử nghiệm LG MJ1. Tên cell có thể nằm ở phần vật liệu, được viết với dấu cách khác hoặc biến thể tên nhà sản xuất, trong khi abstract chỉ nói về “commercial lithium-ion cells”. Tìm abstract trả về ít bài không có nghĩa ít người đã nghiên cứu cell đó. Tuy nhiên, tìm toàn văn nhiều hơn cũng không tự bảo đảm đúng hơn: bài có thể chỉ dẫn datasheet, nhắc MJ1 để so sánh, hoặc trích một nghiên cứu khác.

Ba mức dữ liệu được phân biệt tại trang 2:

| Mức | Ví dụ dạy học | Máy làm được gì? | Điều chưa được bảo đảm |
|---|---|---|---|
| Structured | JSON có trường `capacity: 3.5` | Đọc và lọc theo cấu trúc | Chưa biết loại dung lượng, đơn vị, điều kiện |
| Semantic | Trường được ánh xạ sang RatedCapacity, gắn Ah và nguồn | Hiểu thuộc tính theo từ vựng chung | Giá trị nguồn có thể sai hoặc thiếu điều kiện |
| Linked | Cell có định danh; liên kết datasheet, bài thử nghiệm và test data | Truy vết và nối các nguồn | Liên kết có thể hỏng; quan hệ có thể bị gán sai |

Đây là các tầng tăng dần về ý nghĩa và khả năng liên kết. JSON đơn thuần chưa phải JSON-LD; JSON-LD có context vẫn cần ánh xạ đúng nghĩa. “FAIR” là mục tiêu tổ chức dữ liệu; không phải nhãn chứng nhận rằng tất cả dữ liệu công khai, chính xác và dùng được cho mọi phép phân tích.

Bài dẫn nghiên cứu khác về lợi ích của full-text mining và nêu số 11% thông tin thu được khi chỉ dùng abstract. **11% là kết quả được bài dẫn lại, không phải recall đo trên kho 80.000 bài của nghiên cứu này.** Tương tự, nhận xét về 15 triệu bài y sinh là bằng chứng từ miền khác. Hãy tách động cơ tham khảo khỏi đánh giá trực tiếp của tác giả.

### 2.U.3. Mục 2.1 và Hình 1: RatedCapacity là một cam kết có điều kiện

![LinkedData Hình 1: định nghĩa RatedCapacity](../assets/LinkedData_Fig_01.png)

**Vị trí:** PDF trang 3. Hình 1 hiển thị mục từ RatedCapacity: nhãn đọc được, IRI trong domain electrochemistry, định nghĩa và tham chiếu IEC 482-03-15. Giá trị rated capacity được xác định dưới các điều kiện cụ thể và do nhà sản xuất công bố.

Đọc hình từ trên xuống: nhãn giúp người dùng nhận diện → IRI giúp các hệ thống cùng chỉ đến một khái niệm → định nghĩa giới hạn ý nghĩa → tham chiếu làm rõ nguồn thuật ngữ. IRI dài có thể khó đọc nhưng tránh phụ thuộc vào một chuỗi tên cột riêng của phòng thí nghiệm. Hai cột đều tên “capacity” có thể chỉ rated capacity, measured discharge capacity, remaining capacity hoặc specific capacity; chúng không tự đồng nhất.

Ví dụ bổ sung: datasheet công bố 3,5 Ah, thí nghiệm hôm nay đo được 3,28 Ah, còn mô hình dự báo 3,31 Ah. Cả ba đều có chiều điện lượng nhưng khác trạng thái bằng chứng. Không thay rated bằng measured vì gần nhau về số; không đưa dự báo vào graph như phép đo. Mỗi thuộc tính cần loại đại lượng, giá trị, đơn vị, đối tượng, điều kiện và provenance riêng.

Hình 1 giúp giảm mơ hồ từ vựng. Nó không cho thấy một máy đã hiểu mọi điều kiện đo chỉ nhờ đọc IRI; cũng không cho thấy dữ liệu có kiểm tra tự động đầy đủ. Liên kết thuật ngữ đúng là điều kiện cần cho so sánh, còn tính tương thích phương pháp đo là câu hỏi khác.

Mục 2.1 dùng BattINFO cho các thuật ngữ miền pin, dùng Schema.org cho thông tin chung như nhà sản xuất, tên và product ID, và JSON-LD để biểu diễn. Cách phân công này hợp lý: không nên sáng tạo lại từ vựng chung khi đã có nguồn dùng được. Tuy vậy, cùng một tên sản phẩm chưa chắc cùng revision datasheet, chemistry hoặc mã lô. Định danh sản phẩm và định danh mẫu vật cần tách biệt.

### 2.U.4. Battery Cycler Language và Hình 2: từ văn xuôi sang chuỗi thao tác

![LinkedData Hình 2: giao thức MinimalExample](../assets/LinkedData_Fig_02.png)

**Vị trí:** mã ở PDF trang 5, caption ở trang 6. Hình 2 có tên `MinimalExample`, tham số Capacity = 2,5 và UpperCutoffVoltage = 4,2; instruction chỉ có một sequence: áp dòng với giá trị 1, đơn vị CRate, kết thúc khi điện áp đạt UpperCutoffVoltage, đơn vị Volt. Văn xuôi giải thích đây là sạc dòng không đổi 1C đến 4,2 V.

Đọc mã theo cấu trúc điều khiển: `parameters` là các giá trị được tham chiếu; `instructions` chứa trình tự; mỗi bước có loại thao tác, giá trị, đơn vị và điều kiện dừng. Giá trị `UpperCutoffVoltage` trong termination là tên tham số, không phải chuỗi chữ mô tả một điện áp chưa xác định. Converter cần giải quyết tham chiếu này trước khi tạo lệnh cho thiết bị hoặc mô phỏng.

**Ví dụ tính toán bổ sung:** nếu Capacity được hiểu là 2,5 Ah thì 1C tương ứng dòng 2,5 A. Đây là phép quy đổi với giả định đã nêu; trường Capacity trong mã hình không tự chứa đơn vị Ah. Thời gian sạc không được suy ra chắc chắn là một giờ vì bước dừng ở ngưỡng điện áp và không bao gồm phần CV. Cũng không thể suy ra 4,2 V phù hợp cho mọi chemistry.

Bài nói ví dụ có thể xuất sang PyBaMM để mô phỏng từng bước. Điều được minh họa là một bridge từ mô tả giao thức đến môi trường mô phỏng, trong phạm vi converter hỗ trợ. Không xem đây là chứng minh rằng mọi hãng cycler đã nhận và thực thi đúng BCL. Tác giả còn nêu interoperability giữa các thương hiệu là bước tiếp theo.

Một giao thức dùng được trong thực hành cần làm rõ thêm dấu dòng sạc/xả, logic AND/OR khi có nhiều điều kiện dừng, timeout, giới hạn thiết bị, độ chính xác thời gian, bước nghỉ, lặp và xử lý lỗi. Đây là **các câu hỏi kiểm tra bổ sung cho thiết kế**, không phải khẳng định BCL trong bài đã thiếu toàn bộ các tính năng này. Hình 2 rất tối giản, nên chỉ chứng minh cấu trúc cho trường hợp đang hiển thị.

### 2.U.5. Mục 2.2 và Hình 3: repository của 400 loại cell

![LinkedData Hình 3: graph của LG Chem MJ1](../assets/LinkedData_Fig_03.png)

**Vị trí:** PDF trang 6. Theo bài, repository có 400 tệp, mỗi tệp ứng với một loại cell có datasheet nhà sản xuất; nội dung gồm các thuộc tính thông dụng và nguồn của từng thông tin. Đây không phải 400 mẫu vật được đo độc lập, không phải 400 bộ ageing curve, và không phải 400 chemistry. Phạm vi ban đầu không cung cấp thêm ageing data và temperature-dependent discharge curves cho toàn bộ các cell.

Hình 3 liên kết LG Chem MJ1 với công ty LG Chem, vật liệu điện cực dương NMC và điện cực âm graphite. Thuộc tính trên hình gồm RatedCapacity 3,5 Ah, NominalVoltage 3,635 V, Mass 49 g; công ty có Country = South Korea và inception = 1947; NMC có Density = 4950 kg/m³, ElectronicConductivity = 0,18 S/m; graphite có Density = 2260 kg/m³ và ElectronicConductivity = 215 S/m. Đây là các số hiển thị trên sơ đồ. Trọng tâm của hình là graph có thể nối **cell → manufacturer**, **cell → vật liệu điện cực**, và các tập thuộc tính khác nhau.

Đừng đọc “NMC” như thành phần hóa học chi tiết đã biết. NMC là họ vật liệu; tỷ lệ Ni:Mn:Co, coating, porosity, kích thước hạt và cấu trúc điện cực có thể chưa được cung cấp. Một tính chất đặt ở node vật liệu không tự trở thành tính chất đo trên cell thành phẩm. Electronic conductivity của graphite chẳng hạn còn phụ thuộc hướng đo và điều kiện vật liệu. Hình không hiển thị provenance cho từng số, nên cần xem bản ghi nguồn trước khi dùng số cho mô hình.

Cũng cần giữ sự khác nhau giữa **3,5 Ah trong Hình 3** và **Capacity = 3,4 trong Hình 7**. Không tự lấy trung bình hay “sửa” một số cho khớp; chúng có thể thuộc tiêu chí hoặc revision nguồn khác nhau, nhưng bài không đủ thông tin để quyết định chắc chắn. Một graph có chất lượng phải lưu nguyên giá trị, loại thuộc tính, nguồn và điều kiện thay vì ép thành một con số duy nhất.

### 2.U.6. Hình 4 và paper database: quy mô lớn vẫn có biên giới corpus

![LinkedData Hình 4: pipeline thu thập và tạo graph](../assets/LinkedData_Fig_04.png)

**Vị trí:** PDF trang 7, giải thích tiếp ở trang 8. Pipeline gồm tạo danh sách DOI → tải XML/PDF → trích full text và metadata → đưa vào document database → trích thông tin cell/datasheet → tạo graph dựa trên BattINFO. Bài mô tả sử dụng Elasticsearch cho toàn văn; “semantic search” được tuyên bố có thể tìm thuật ngữ liên quan, nhưng không trình bày đủ cấu hình để mặc định đây là một vector-retrieval pipeline cụ thể.

Kho có **hơn 80.000 publications**, mục tiêu bao phủ tài liệu đến hết năm 2023. DOI được lấy từ Scopus và Semantic Scholar; bài cũng thừa nhận phụ thuộc metadata CrossRef và các chỉ mục nền. Corpus không chứa chắc chắn những công trình không được các dịch vụ này lập chỉ mục. Tác giả phát hiện khoảng trống quanh năm 2020 và đối chiếu với Scopus, nhưng không bảo đảm đã tìm được mọi tài liệu thiếu.

Danh sách publisher/DOI prefix được đưa ra trong văn xuôi, không phải bảng đánh số: Elsevier, Wiley, Springer/Nature, ECS, Taylor, IOP, IEEE, MDPI, Frontiers. Danh sách là mô tả chiến lược thu thập của bài. Nó có một mục ECS gắn 10.1016 trong bản v1; không dùng danh sách này như bảng tra prefix đúng tuyệt đối cho một downloader mới. Prefix DOI, publisher hiện hành và quyền truy cập đều phải kiểm tra theo từng nguồn.

Tác giả spot-check khoảng **100 bài mà họ biết** để giảm sai sót tải và xử lý. Đây là kiểm tra thực tế có ích nhưng không phải mẫu ngẫu nhiên đại diện cho 80.000 bài, không phải recall của corpus, và không chứng minh OCR/caption/table extraction đều đúng. Để đánh giá thêm, cần phân tầng theo publisher, năm, kiểu PDF và OCR, xác định mức mất văn bản và lưu nguyên trang nguồn cho kiểm tra.

Hai lợi ích tác giả nêu là tìm toàn văn và tìm thuật ngữ có liên quan. Hãy tách **coverage tài liệu**, **chất lượng text extraction**, **chất lượng truy hồi**, **độ đúng entity linking**, và **độ đúng fact extraction**. Một pipeline có thể tìm được bài nhưng gán cell sai; có thể gán cell đúng nhưng chỉ lấy công bố nhà sản xuất thay vì dữ liệu đo trong bài.

### 2.U.7. Mục 3, Case Study 1: 44 bài nói điều gì?

Tại PDF trang 8, tác giả nêu truy vấn “LG Chem INR21700 MJ1” tìm được **44 papers**, kiểm tra thủ công rồi bổ sung vào tệp LG MJ1. Ngay trong cùng đoạn, liên kết tệp là `LG_Chem_INR18650_MJ1.json`. Đây là **bất nhất tên cell hiển thị trong bản thảo**: chuỗi truy vấn có 21700, còn tệp có 18650. Không lặng lẽ sửa số trong bài giảng, không dùng nó để khẳng định tồn tại một model MJ1 21700, và không suy ra 44 bài đã kiểm chứng một cell 21700.

Kết quả minh họa khả năng bổ sung DOI vào hồ sơ cell. Muốn tái lập con số 44, cần snapshot corpus, truy vấn đầy đủ, cơ chế expansion, danh sách DOI được nhận và quy tắc kiểm tra thủ công. Chỉ link đến repository hiện tại chưa giữ nguyên tập bài của năm 2024.

Một điều đáng học là tác giả nhận ra nhiều bài không nêu đầy đủ mã cell. Thông tin không được báo cáo thì ontology không tự khôi phục. Có thể ghi “không xác định model” hoặc giữ nhãn nhà sản xuất, chemistry, form factor với mức chắc chắn tương ứng; không suy mã model từ dung lượng và hình dáng rồi gán như sự thật.

**Bài tập bổ sung:** một bài dùng cụm “a commercial 3.5 Ah cylindrical cell” mà không ghi hãng. Bạn có thể ghi một capacity value 3,5 Ah với nguồn đoạn văn và loại capacity chưa xác định; không đủ căn cứ để tự chọn RatedCapacity, cũng không được gán `sameAs` LG MJ1. Một bài khác chỉ nói “as reported for MJ1 in Smith et al.”; đó là nhắc đến cell, chưa chắc thử nghiệm cell. Graph nên phân biệt `mentionsCell` với `testedCell` nếu mục tiêu tìm bằng chứng thực nghiệm.

### 2.U.8. Case Study 2, Hình 5: LLM viết truy vấn rồi diễn đạt kết quả

![LinkedData Hình 5: câu hỏi → SPARQL → graph → câu trả lời](../assets/LinkedData_Fig_05.png)

**Vị trí:** PDF trang 9. Người dùng hỏi rated capacity của INR21700 M50. LLM chuyển câu hỏi sang SPARQL; truy vấn tìm cell theo `schema:name`, theo liên kết hasProperty đến RatedCapacity, theo hasNumericalPart đến hasNumericalValue. Graph trả giá trị 4,8, rồi LLM diễn đạt thành 4,8 Ah.

Đi theo từng bước: tên cell xác định điểm xuất phát → type của property xác định đúng loại dung lượng → numeric node cung cấp giá trị → prose generator biến binding thành câu nói. Dấu `<{hasProperty}>` và các placeholder khác là hình biểu diễn mẫu với các IRI cần được thay thế. `WHERE {{` cũng có hình thức của template chứa braces; không chép nguyên ảnh rồi gọi đó là SPARQL đã chạy được.

Có một ranh giới quan trọng: query trên hình **không SELECT đơn vị, điều kiện đo hoặc nguồn**, chỉ trả value. Câu cuối có đơn vị Ah, nhưng binding hiển thị không tự chứng minh Ah. Đơn vị có thể đến từ graph/context/prompt không hiển thị; bài giảng không đoán cơ chế ấy. Một thiết kế kiểm soát hơn sẽ lấy kèm unit và source rồi chỉ diễn đạt những trường có bằng chứng.

Đây là RAG dựa trên truy vấn dữ liệu có cấu trúc, không chỉ tìm những đoạn văn giống câu hỏi. Nó giảm phụ thuộc trí nhớ của model nhưng tạo điểm thất bại mới: sai IRI, sai đường graph, sai điều kiện FILTER, sai tên cell, query không parse, query hợp lệ nhưng trả nhầm, hay kết quả đúng nhưng prose thêm thông tin. Nên đánh giá từng tầng để biết cần sửa prompt, mapping, query generation hay dữ liệu.

### 2.U.9. Hình 6: đọc đầy đủ hai panel và đúng mẫu số

![LinkedData Hình 6: accuracy và tỷ lệ không biết trong câu trả lời sai](../assets/LinkedData_Fig_06.png)

**Vị trí:** PDF trang 10. Bộ đánh giá có **314 câu hỏi**. Panel (a) ghi tỉ lệ Correct/All Questions; panel (b) ghi tỉ lệ I don't know/Incorrect answers, caption gọi đó là identifiable non-answers/all non-correct answers. Các giá trị dưới đây chép từ nhãn số trực tiếp trên hình, không ước lượng từ chiều cao cột.

| Model/thiết lập như trên hình | Accuracy A | Robustness R trong nhóm không đúng |
|---|---:|---:|
| gpt-4o + RAG | 0,60 | 0,45 |
| o1 + RAG | 0,42 | 0,83 |
| gpt-4o only | 0,27 | 0,12 |
| o1 only | 0,25 | 0,29 |
| gpt-4o-mini + RAG | 0,29 | 0,58 |
| llama3.1 + RAG | 0,14 | 0,92 |

Ở hai cặp có baseline tương ứng, gpt-4o tăng **33 điểm phần trăm**, o1 tăng **17 điểm phần trăm**. Đây là chênh lệch trong bộ câu hỏi này, theo các số làm tròn trên hình. Không gán hiệu quả của gpt-4o cho gpt-4o-mini hoặc llama3.1 vì không có cột “only” tương ứng để so sánh. Bài không đưa confidence interval hay kiểm định paired trong hình; từ “significantly” ở văn xuôi không được biến thành kết luận thống kê đã xác minh.

Panel (b) không phải accuracy và không phải tỉ lệ trả lời an toàn trên toàn bộ câu hỏi. Ví dụ R = 0,92 của llama3.1 + RAG đi cùng A = 0,14: model có thể từ chối nhiều trong khi trả đúng ít. Model an toàn hơn ở một góc nhìn vẫn có thể phục vụ người dùng kém vì coverage thấp.

**Phép suy ra phục vụ bài giảng:** nếu chia tất cả kết quả thành đúng C, không biết U và sai có trả lời W, thì A = C/N, R = U/(U+W). Khi các nhóm phân hoạch theo cách đó, U/N = (1−A)R và W/N = (1−A)(1−R). Đây là đại số trên số làm tròn, không phải raw count do tác giả cung cấp.

| Thiết lập | Đúng trên toàn bộ | Không biết trên toàn bộ, suy ra xấp xỉ | Sai có trả lời trên toàn bộ, suy ra xấp xỉ |
|---|---:|---:|---:|
| gpt-4o + RAG | 60% | 18% | 22% |
| o1 + RAG | 42% | 48,14% | 9,86% |
| gpt-4o only | 27% | 8,76% | 64,24% |
| o1 only | 25% | 21,75% | 53,25% |
| gpt-4o-mini + RAG | 29% | 41,18% | 29,82% |
| llama3.1 + RAG | 14% | 79,12% | 6,88% |

Sai có trả lời ở bảng này không tự là một đo lường độc lập của hallucination: cách phân loại câu trả lời cần được định nghĩa; câu sai cũng có thể do bug query hoặc lỗi nguồn. Không nhân các tỷ lệ làm tròn với 314 rồi trình bày số nguyên như count gốc. Ví dụ 0,60 × 314 = 188,4 cho thấy đã mất độ chính xác.

Nguyên nhân số một mà tác giả nêu là LLM viết query sai hoặc không tuân thủ graph, dẫn đến không có thông tin. Một non-answer có thể là model thừa nhận thiếu bằng chứng, nhưng cũng có thể là pipeline truy vấn thất bại. Để đo độ tin cậy, nên báo query validity, execution success, evidence correctness, answer correctness, abstention reason và latency riêng. Bài đề xuất pre-prompting và LoRA như hướng cải thiện, không trình bày kết quả fine-tuning hoàn chỉnh cho chúng.

### 2.U.10. Case Study 3 và Hình 7: “400 chu kỳ” là một mệnh đề có giao thức

![LinkedData Hình 7: điều kiện thử cycle life LG MJ1](../assets/LinkedData_Fig_07.png)

**Vị trí:** PDF trang 11. Protocol mang tên Cyclelifecondition, gắn subject LG Chem INR18650 MJ1, Wikidata ID và citation datasheet. Parameters gồm Capacity 3,4; LowerCutoffVoltage 2,5 V; UpperCutoffVoltage 4,2 V.

Sequence đầu có 5 bước, lặp 400 lần: sạc 1,5 A đến 4,2 V → giữ 4,2 V đến khi dòng 0,100 A → nghỉ 600 s → xả −4 A đến 2,5 V → nghỉ 600 s. Sequence tham chiếu cycle_401_reference_test gồm sạc 0,5C đến 4,2 V → giữ 4,2 V đến 0,050 A → xả −0,2C đến 2,5 V, lặp một lần. Văn xuôi nói reference capacity test là C/5, tương ứng độ lớn 0,2C.

**Ví dụ tính bổ sung nếu Capacity = 3,4 Ah:** 0,5C là 1,7 A và 0,2C là 0,68 A. Dòng xả 4 A ở phần lặp tương ứng khoảng 1,18C theo giả định này. Mốc 80% của 3,4 Ah là 2,72 Ah; nếu dùng 3,5 Ah làm tham chiếu thì mốc là 2,80 Ah. Chính vì các phép tính thay đổi theo capacity reference, phải xác định nó trước khi so sánh cycle life.

Caption nói protocol xác định capacity chưa giảm xuống dưới 80% rated capacity ở reference test. Mã hiển thị điều kiện cycling và phép đo tham chiếu; không thấy trường kiểm tra `capacity_retention >= 0.8` hoặc logic pass/fail rõ trong đoạn mã. Vì vậy, protocol trong hình là cơ sở để thực hiện/diễn giải phép thử, chưa phải toàn bộ validator của tiêu chí tuổi thọ.

Trong bản v1, một dấu ngoặc kép cuối chữ Second hiển thị dạng typographic quote. Giữ nguyên hình trích nguồn, nhưng đừng mặc định đoạn này là JSON có thể chạy nguyên xi. Code dùng cho thực hành phải parse, validate, kiểm tra đơn vị và tham chiếu. Một lỗi trình bày không phủ định ý tưởng BCL, nhưng nó ngăn việc dùng hình như artifact executable đã xác minh.

Giá trị khoa học của case study nằm ở việc bóc tách điều kiện khỏi con số marketing: **400 cycles ở protocol P** không đồng nghĩa 400 cycles ở mọi nhiệt độ, DoD và C-rate. Bài không cung cấp trong hình một đường suy giảm thực nghiệm đủ để ước lượng uncertainty hoặc phân bố tuổi thọ qua nhiều mẫu cell.

### 2.U.11. Hai hình bổ sung S1–S2: mở rộng query và phát hiện điều kiện ngầm

![LinkedData Hình S1: tìm các bài dùng INR21700 M50](../assets/LinkedData_Fig_S1.png)

**S1, PDF trang 15:** câu hỏi tìm bài dùng INR21700 M50; query đi từ tên cell đến `schema:subjectOf`. Kết quả minh họa có ba DOI và dấu ba chấm, không phải danh mục exhaustive được hiển thị đầy đủ. Quan hệ `subjectOf` cho biết cell là đối tượng của tài liệu; **từ cấu trúc này riêng lẻ chưa suy ra bài đã thực nghiệm cell**, nếu repository chưa có quy tắc gán mạnh hơn. Câu trả lời nên diễn đạt theo nghĩa quan hệ được thu thập và mô tả quy trình manual verification.

![LinkedData Hình S2: lọc rated capacity 3–4 Ah](../assets/LinkedData_Fig_S2.png)

**S2, PDF trang 15:** query lấy batteryName/manufacturerName, theo RatedCapacity đến numeric value rồi FILTER từ 3 đến 4. Điểm thuận lợi là người dùng không cần biết đường đi chi tiết trong graph. Điểm cần kiểm tra là **FILTER chỉ xét số, không xét đơn vị** trong mã hiển thị. Một nguồn ghi 3500 mAh có thể bị bỏ, hoặc số 3,5 theo loại đại lượng khác có thể gây sai nếu mapping type không đúng. Nếu toàn bộ kho đã chuẩn hóa Ah thì lọc này có thể hợp lệ; hình không tự chứng minh điều kiện đó. Query tốt hơn cần kiểm tra hoặc quy đổi unit và giữ provenance của conversion.

### 2.U.12. Mục 4, khai báo cuối bài và giới hạn kết luận

Conclusion gọi công trình là proof of concept, nêu ba thành quả: paper database cho tìm toàn văn; structured datasheets trong graph; và LLM làm giao diện truy vấn. Tác giả gắn ba case studies với Findability, Accessibility/Reusability và Interoperability. Họ mời cộng đồng bổ sung và tiếp tục phát triển. Phần thực hiện trực tiếp hỗ trợ kết luận rằng chuỗi ứng dụng này khả thi trong các ví dụ và bộ câu hỏi được thử; nó chưa chứng minh độ bao phủ toàn thế giới hay tốc độ cải thiện battery discovery bằng một thử nghiệm đối chứng.

Acknowledgements ghi các nguồn tài trợ dự án; ORCID và CRediT phân công conceptualisation, methodology, software, data curation, validation, writing, supervision. Các khai báo này cho biết trách nhiệm công trình; không phải chỉ số hiệu quả hệ thống. Disclaimer ghi sử dụng GPT4-o1/OpenAI để cải thiện cách viết, sau đó tác giả kiểm tra và chịu trách nhiệm. Đó là việc dùng AI trong soạn thảo, cần phân biệt với model đang được đánh giá trong Hình 6.

Data availability trỏ đến [CellInfoRepository](https://github.com/phdechent/CellInfoRepository) và [BCL](https://github.com/phdechent/BCL); bản thảo nói code sẽ được chuyển sang institutional repository trước khi xuất bản. Vì ta đọc v1, không trình bày ý định chuyển kho như đã hoàn thành. Tài liệu tham khảo [15] nối trực tiếp với bài Clark 2022; [18] xác định nguồn domain-battery được truy cập năm 2024. Những phiên bản này là bối cảnh lịch sử, không mặc định tương đương bản đang hoạt động năm 2026.

**Nhận xét có thể bảo vệ:** ontology và linked data tạo được hạ tầng để query và truy vết thông tin; graph augmentation nâng accuracy của hai model có baseline trong bộ 314 câu hỏi; và protocol hóa cycle life làm rõ điều kiện áp dụng. **Nhận xét chưa thể bảo vệ từ bài này riêng lẻ:** ontology tốt hơn mọi baseline SQL/vector; graph loại hết hallucination; 80.000 bài là corpus toàn bộ pin; BCL đã điều khiển tương thích mọi cycler; và protocol của một cell cho phép kết luận tuổi thọ của một pack BESS.

### 2.U.13. Câu hỏi tự kiểm tra và đáp án

1. **400 tệp và 80.000 bài là cùng một tập dữ liệu không?** Không. Tệp mô tả loại cell và corpus publications có vai trò khác nhau; liên kết DOI mới nối chúng.
2. **Vì sao có JSON-LD vẫn có thể lấy sai capacity?** Type, unit, điều kiện, cell identity hoặc provenance có thể bị gán sai. Serialization hợp lệ không kiểm tra hết nghĩa.
3. **R = 0,92 có nghĩa model trả đúng 92% không?** Không. Nó là tỉ lệ non-answer trong nhóm không đúng; accuracy của llama3.1 + RAG trên hình là 14%.
4. **Hình 5 trả 4,8 thì có đủ để nói 4,8 Ah không?** Binding hiển thị chưa đủ; cần unit từ một bằng chứng riêng đã xác minh.
5. **Hai cell cùng 400 cycles có so sánh trực tiếp được không?** Chỉ sau khi xem protocol, DoD, temperature, charge/discharge rates, ngưỡng capacity retention và reference measurement.
6. **Tác giả chứng minh retrieval graph hơn SQL chưa?** Không thấy thí nghiệm baseline SQL trong bản v1. LLM-only so sánh với graph-augmented LLM chưa tách riêng lợi ích ontology khỏi lợi ích cung cấp dữ liệu.
7. **Bài nêu lỗi query số một; tăng tri thức vật lý của LLM có chắc sửa được không?** Không. Cần schema grounding và kiểm tra query; lỗi thao tác graph khác với thiếu kiến thức pin.
8. **Tại sao giữ bất nhất 21700/18650 và 3,4/3,5 Ah trong bài giảng?** Vì chúng ảnh hưởng identity và reference value. Ghi nhận để kiểm tra nguồn tốt hơn việc sửa ngầm rồi mất dấu vết.
