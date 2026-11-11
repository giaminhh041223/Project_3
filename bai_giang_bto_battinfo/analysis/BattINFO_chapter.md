# Mục 2. BattINFO: đọc sâu bài nền của Clark và cộng sự (2022)

## 2.0. Phạm vi, nguồn và cách học

Bài chính là **Toward a Unified Description of Battery Data**, Simon Clark và 10 đồng tác giả, *Advanced Energy Materials*, 12(17), 2102702, DOI [10.1002/aenm.202102702](https://doi.org/10.1002/aenm.202102702). Đây là **review**, trình bày nhu cầu, cơ sở khái niệm, các hoạt động đang diễn ra và tầm nhìn ứng dụng. Bài không phải một thử nghiệm đối chứng chứng minh rằng dùng BattINFO làm giảm bao nhiêu lỗi dữ liệu hay tăng độ chính xác AI bao nhiêu phần trăm.

Danh sách tác giả: Simon Clark; Francesca L. Bleken; Simon Stier; Eibar Flores; Casper Welzel Andersen; Marek Marcinek; Anna Szczesna-Chrzan; Miran Gaberscek; M. Rosa Palacin; Martin Uhrin; Jesper Friis. Thành phần chuyên môn trải từ điện hóa, vật liệu, modelling tới software/ontology, phù hợp với tính liên ngành của vấn đề. Có thể dịch tiêu đề là “Hướng tới một mô tả thống nhất về dữ liệu pin”; “thống nhất” ở đây nhắm vào cách diễn đạt có nghĩa chung, không làm mọi dữ liệu có cùng giá trị.

Nguồn phân tích trực tiếp là bản publisher PDF từ DTU đã lưu tại `sources/BattINFO_Clark_2022.pdf`. Tài liệu có 28 trang: hai trang đầu thuộc phần bao của repository, sau đó là 26 trang bài báo. Trong chương này, **trang bài = trang PDF − 2**; ví dụ, trang bài 11 tương ứng trang PDF 13. Năm trích dẫn là 2022 theo số tạp chí; publisher ghi công bố trực tuyến ngày 07-12-2021. Footer của bản PDF vẫn có năm 2021. Ba thông tin này không mâu thuẫn: ngày online và năm của số tạp chí có thể khác nhau.

Chương phân biệt ba loại nội dung: **bài báo trình bày** là thông tin đọc được trong nguồn; **giải thích giảng dạy** là diễn giải để giúp hiểu; **nhận xét phản biện** là đánh giá giới hạn của lập luận. Những ví dụ có tiền tố `ex:` và các bộ số tính toán dưới đây do bài giảng tạo ra, không phải dữ liệu thực nghiệm của Clark. Chương giữ nguyên bối cảnh phát triển 2020–2021 mà bài mô tả; không lấy số class hoặc release hiện nay trên GitHub làm số liệu của bài báo.

Mục tiêu học là: giải thích được vì sao chuẩn hóa tên cột chưa đủ; phân biệt class, instance, quan hệ, annotation và axiom; đọc đúng mười hình và bốn bảng; hiểu định nghĩa điện cực, điện giải, ion bridge và battery; nối được phép đo với mô hình qua đại lượng; đánh giá được đâu là kiến trúc đã được mô tả, đâu là lời hứa ứng dụng cần kiểm chứng.

## 2.1. Abstract và Section 1 — Introduction: vấn đề thực sự là gì?

**Nguồn: trang bài 1–3, PDF 3–5.** Abstract đi từ một thực tế đến một đề xuất: nghiên cứu và sản xuất pin tạo dữ liệu ở nhiều ngành; thiếu từ vựng, định dạng và công cụ máy đọc chung cản trở tái sử dụng; ontology có thể cung cấp một bản đồ khái niệm và quan hệ làm nền cho liên thông dữ liệu, AI và battery passport. Tác giả không định nghĩa ontology đơn giản là danh sách thuật ngữ. Điểm cốt lõi là gán nghĩa và cấu trúc quan hệ để con người và phần mềm cùng trao đổi theo một mô hình khái niệm.

Introduction sử dụng nhu cầu pin rẻ, an toàn, mật độ năng lượng cao và chuyển dịch năng lượng để tạo động lực. Con số doanh thu sản xuất pin **300 tỉ USD/năm vào 2030** là dự báo được bài dẫn từ báo cáo World Economic Forum năm 2019, không phải doanh thu đã đo và cũng không phải dự báo mới cập nhật trong bài giảng. Sau đó lập luận chuyển sang chi phí bỏ phí dữ liệu: nhiều dataset tồn tại nhưng phân tán ở repository, server hoặc máy cá nhân; nhiều nguồn dùng format, thuật ngữ và metadata khác nhau.

Một gigafactory là ví dụ rõ: dữ liệu nhà cung cấp nói về nguyên liệu; cảm biến dây chuyền nói về nhiệt độ, tốc độ phủ, độ dày; cell formation nói về chu kỳ đầu; kiểm tra chất lượng nói về tiêu chí đạt; R&D nói về cơ chế vật liệu. Tất cả có thể cùng liên quan đến một cell nhưng không cùng mức phân giải hay cùng ý nghĩa. Để ghép chúng, cần biết mẫu nào, công đoạn nào, thời gian nào, phép đo nào và thông số nào. Chỉ có số `25` hoặc chuỗi `capacity` không đủ.

Ví dụ trung tâm là từ **battery**. Nhà sản xuất cell có thể dùng nó để chỉ cell; hãng xe có thể chỉ cả pack; một nhóm dùng *accumulator*; một nhóm dùng từ ngôn ngữ khác. Ngoài lĩnh vực này, *battery* còn có nghĩa khác. Con người thường suy ra nghĩa từ văn cảnh; máy cần định danh và mô tả rõ. Vấn đề có hai chiều: nhiều nhãn có thể cùng một nghĩa, nhưng một nhãn có thể nhiều nghĩa. Bởi vậy, ép mọi dataset dùng cùng chuỗi chữ không giải quyết đầy đủ.

Tác giả đặt vấn đề trong FAIR: Findable, Accessible, Interoperable, Reusable. FAIR được mô tả là **nguyên tắc hướng dẫn**, không phải một chuẩn kỹ thuật đã tự quy định mọi cấu trúc triển khai. Ontology hỗ trợ nhất là từ vựng có thể máy đọc, liên kết metadata và các chuẩn theo miền. Tuy nhiên, dữ liệu có ontology vẫn có thể không tìm được nếu thiếu index, không truy cập được nếu thiếu cơ chế quyền, hoặc khó tái sử dụng nếu thiếu license và provenance. Trong bài giảng, nên hiểu ontology là một thành phần hỗ trợ FAIR, không phải chứng chỉ hoàn thành FAIR.

Tác giả nhắc các checklist, benchmark, guideline và từ điển điện hóa. *Electrochemical Dictionary* có hơn **3000 thuật ngữ**; số lượng lớn đó không đồng nghĩa đã có formal semantics để máy suy luận. Gene Ontology là tiền lệ cộng đồng: hơn **20 năm** phát triển theo thời điểm bài viết, cung cấp tri thức tính toán về chức năng gene. So sánh này nhằm cho thấy mô hình tổ chức và giá trị của cộng đồng, không phải bằng chứng rằng BattINFO đã đạt độ trưởng thành tương đương GO.

### Figure 1 — Ontology, các thành phần và ứng dụng

![BattINFO Figure 1: ontology, aspects and applications](../assets/BattINFO_Fig_01.png)

**Vị trí: trang bài 3, PDF 5.** Đọc hình từ dưới lên. Phần nền có *Knowledge* và *Code*: tri thức được hình thức hóa để phần mềm xử lý. Tầng giữa có *Annotations* và *Logical Concept Hierarchy*: lời giải thích giúp người đọc; quan hệ và phân loại tạo cấu trúc logic. Tầng trên có *Consistent vocabulary*, *Software design*, *Data interoperability*, *Automation*: những hướng ứng dụng của cấu trúc đó.

Ví dụ điện cực ở giữa hình giúp thấy khác nhau giữa `isA`, `hasPart` và `hasContactWith`: một thành phần điện hóa có thể là một loại thành phần; điện cực có thành phần; vật liệu hoạt tính tiếp xúc với điện giải. Không thể thay tất cả các mũi tên bằng “liên quan đến”. Mỗi kiểu quan hệ trả lời một câu hỏi khác nhau và cho phép suy luận khác nhau.

Hình là **sơ đồ khái niệm**, không có trục số, sample size, sai số hay phép so sánh. Nó cho thấy các ứng dụng được kỳ vọng, không đo hiệu quả của chúng. Nếu người học kết luận “Figure 1 chứng minh ontology tăng tốc sản xuất”, họ đã đọc biểu tượng robot như một kết quả thực nghiệm. Kết luận đúng là tác giả trình bày một đường liên hệ từ mô hình tri thức đến các khả năng ứng dụng.

**Bài tập dừng:** Nếu chỉ thêm một cột `ontology_term` chứa chữ “Battery” vào CSV, đã có ontology-driven interoperability chưa? **Đáp án:** chưa; cần định danh rõ, nghĩa của thuật ngữ, mapping tới trường dữ liệu, loại đối tượng, units, bối cảnh và phần mềm sử dụng được các mô tả ấy.

## 2.2. Section 2 — The Semantic Web of Data

**Nguồn: trang bài 3–4, PDF 5–6.** Web of Documents giúp người đọc liên kết tài liệu. Semantic Web hướng tới Web of Data, trong đó dữ liệu và metadata được diễn đạt để máy có thể xử lý quan hệ. “Semantic” ở đây nói đến nghĩa trong một mô hình biểu diễn, không có nghĩa phần mềm tự sở hữu hiểu biết điện hóa như nhà nghiên cứu.

RDF biểu diễn bằng triple **subject–predicate–object**. Subject là điều được nói tới; predicate là quan hệ; object là đích của quan hệ hoặc giá trị. Mũi tên có hướng: `LithiumIonBattery isA Battery` không thể đảo thành `Battery isA LithiumIonBattery`. Bài minh họa trực quan bằng “Li-ion battery là battery”. Khi triển khai phải tách **quan hệ giữa hai class** (`rdfs:subClassOf`) với **instance thuộc một class** (`rdf:type`). `ex:cell17 rdf:type BatteryCell` nói một cell cụ thể thuộc lớp; `LithiumIonBattery rdfs:subClassOf Battery` nói mọi instance của lớp con thuộc lớp cha.

Một triple RDF cũng có thể có literal làm object; vì vậy câu mô tả hai đầu đều là “resource” trong review là cách giới thiệu giản lược. Ví dụ `ex:result17 ex:numericValue "2.0"^^xsd:decimal` khác với `ex:result17 ex:hasUnit ex:AmpereHour`: triple đầu có giá trị, triple sau có đối tượng được định danh. IRI định danh tài nguyên; label giúp người đọc; URL chủ yếu chỉ địa chỉ truy cập. Việc có IRI không tự bảo đảm trang đích tồn tại mãi, và hai IRI khác nhau không tự bảo đảm chúng là hai vật khác nhau. Cơ sở này phù hợp với [RDF 1.1 Concepts của W3C](https://www.w3.org/TR/rdf11-concepts/).

Linked Data kết hợp dữ liệu về đối tượng cụ thể với metadata mô tả loại đối tượng, loại quan hệ và thuộc tính. Ontology cung cấp phần từ vựng cùng ý nghĩa và ràng buộc logic; dataset chứa các assertion cụ thể. Do đó, không nên gọi mọi graph chứa số đo là “ontology”: một knowledge graph có thể sử dụng ontology, trong khi ontology không nhất thiết chứa toàn bộ dữ liệu đo.

**Ví dụ giảng dạy:** hai lab có cột `Q` và `capacity`. Nếu cả hai được mapping vào cùng khái niệm electric-charge-based capacity, ta mới giải quyết một phần. Lab A dùng Ah, lab B dùng mAh; A đo ở 25 °C sau formation, B đo ở −10 °C sau 300 chu kỳ. Sau đổi đơn vị, kết quả vẫn không thể coi là cùng điều kiện. Semantic interoperability phải giữ được các khác biệt có ý nghĩa, không xóa chúng để làm bảng đẹp hơn.

## 2.3. Section 3 — Applied Ontology

**Nguồn: trang bài 4–8, PDF 6–10.** Review đặt ontology ở giao điểm triết học, logic và khoa học máy tính. Ontology ứng dụng không chỉ đặt tên thông tin mà mô tả những loại vật, quá trình và quan hệ trong miền quan tâm. Tác giả minh họa bằng *ion transport number* và *transference number*: một khái niệm có thể được gắn nhiều tên. Dùng một định danh cùng annotation về định nghĩa và nguồn sẽ giúp mapping từ vựng. Tuy nhiên, việc kết luận hai trường là đồng nghĩa phải dựa trên định nghĩa và quy ước, không chỉ giống chữ.

Review giới thiệu Description Logic và OWL. Lợi ích quan trọng của một ngôn ngữ logic được giới hạn thích hợp là có thể quyết định bài toán suy luận; nhưng “decidable” không có nghĩa reasoner sẽ nhanh trên mọi ontology và mọi dataset. Thời gian và bộ nhớ vẫn có thể trở thành giới hạn. OWL 2 xuất hiện năm **2009** theo bài; Protégé hỗ trợ biên tập và reasoner; Owlready2 nối OWL với Python và dùng HermiT/Pellet; EMMO-Python là công cụ dành cho phát triển và kiểm tra ontology theo EMMO, bài cũng nhắc FaCT++.

### 2.3.1. Section 3.1 — Ontological Concepts

Ví dụ phân loại `GraphiteLCOBattery → LithiumIonBattery → Battery` cho thấy taxonomy. Điểm cần hiểu là subclass không phải bộ phận: một lithium-ion battery **là một loại** battery, còn một electrode **là bộ phận** trong electrochemical cell. Nhầm hai quan hệ sẽ tạo ontology sai ở mức nền tảng.

### Table 1 — Các phần tử cơ bản của ontology

![BattINFO Table 1: primitive ontological elements](../assets/BattINFO_Table_01.png)

**Vị trí: trang bài 5, PDF 7.** Bảng có sáu hàng, nên đọc từng hàng như sáu vai trò phối hợp:

| Phần tử trong bảng | Ý nghĩa diễn giải | Ví dụ giảng dạy | Sai lầm cần tránh |
|---|---|---|---|
| Individuals | Đối tượng cụ thể được nói tới | Cell17; phép đo M17; dataset phiên bản 2 | Lấy tên một hãng máy làm một máy cụ thể |
| Classes | Tập/cấu trúc phân loại các instance | BatteryCell; BatteryCycler | Đồng nhất class BatteryCell với một cell duy nhất |
| Relations | Quan hệ giữa các thực thể | cell17 có bộ phận electrode17 | Dùng một quan hệ chung cho cả subclass và part |
| Restrictions | Điều kiện về đối tượng liên kết, lượng tồn tại hoặc số lượng | Cell cần có một electrode liên quan theo mô hình | Hiểu `some` là ô dữ liệu bắt buộc phải có |
| Annotations | Nhãn, nguồn và giải thích cho người đọc | “Điện cực dương”, link IEC | Nghĩ label tự trở thành ràng buộc suy luận |
| Axioms | Mệnh đề logic biểu diễn tri thức | LithiumIonBattery là subclass của Battery | Cho rằng một comment dài đã thay cho axiom |

Điểm mạnh của bảng là buộc người mới học phân biệt **nội dung phục vụ người** với **nội dung có formal semantics**. `skos:altLabel "Batterie"@de` giúp giao diện và tìm kiếm nhưng không tự tạo một quan hệ `owl:equivalentClass` giữa bất kỳ hai class nào. Một axiom cũng không đồng nghĩa một bằng chứng thực nghiệm: nó là điều mô hình khẳng định, có thể cần được chuyên gia kiểm tra.

### Hộp logic: đọc ví dụ suy luận của bài với điều kiện đi kèm

Trang bài 4 cho ví dụ `BatteryCell hasPart some ElectrochemicalCell` và `ElectrochemicalCell hasPart min 2 Electrodes`, rồi nói có thể suy ra BatteryCell có ít nhất hai electrode. Trực giác cấu tạo đó hợp lý, nhưng **hai biểu thức một mình không bảo đảm kết luận phẳng** nếu chưa biết đặc tính `hasPart`. Để đi từ bộ phận của bộ phận tới bộ phận của vật ban đầu cần tính bắc cầu hoặc một cơ chế quan hệ tương ứng. Với `hasDirectPart` không bắc cầu, kết luận không tự theo sau.

Còn một giới hạn kỹ thuật: trong OWL 2 DL, cardinality restriction áp dụng lên object property thuộc loại *simple*; một property bắc cầu không đáp ứng điều kiện ấy. Vì vậy, không nên chép thẳng ví dụ giản lược thành “hasPart bắc cầu + min 2 trên chính hasPart” rồi khẳng định đã có một ontology OWL 2 DL hợp lệ. Khi triển khai, cần tách quan hệ cấu tạo trực tiếp dùng để đếm khỏi quan hệ bao hàm bộ phận rộng hơn, hoặc chọn biểu diễn đáp ứng đúng profile và reasoner. Đây là **nhận xét kỹ thuật về cách hiện thực**, không phải cáo buộc đã chạy và thấy lỗi trong release lịch sử của BattINFO. Nền ngữ nghĩa được giải thích trong [OWL 2 Primer, phần cardinality, property characteristics và OWL 2 DL](https://www.w3.org/TR/owl2-primer/).

Ba câu hỏi thực hành thường bị bỏ qua: thông tin không có trong graph là **chưa biết** hay **sai**; các tên khác nhau đã được khẳng định là các vật khác nhau chưa; axiom có mô tả tri thức hay đang được dùng nhầm làm kiểm tra điền đủ biểu mẫu? OWL sử dụng open-world reasoning: thiếu một electrode được khai báo không tự chứng minh cell không có electrode. Muốn kiểm tra dataset bắt buộc khai báo hai electrode khác nhau, cần thiết kế quy tắc validation dữ liệu riêng. Bài review không trình bày một bộ validation hoàn chỉnh cho việc này.

### Figure 2 — Cây nho của bốn tầng ontology

![BattINFO Figure 2: ontology hierarchy](../assets/BattINFO_Fig_02.png)

**Vị trí: trang bài 5, PDF 7.** Trên cùng là *Top* với ví dụ *Units*; tầng *Middle* có *Measurement*; tầng *Domain* có *BatteryCycling*; tầng *Application* có *CyclerX*. Càng xuống dưới, nội dung càng gắn với một miền hoặc một tình huống cụ thể. Hình cây nho cho thấy nhiều nhánh cùng chia sẻ phần nền, thay vì mỗi nhóm định nghĩa lại đơn vị và phép đo.

Không nên đọc đây là cây inheritance duy nhất: hình mô tả **tổ chức các ontology/module**. Một application ontology có thể dùng nhiều domain ontology; các phụ thuộc có thể thành graph. Cũng cần phân biệt class BatteryCycler dùng cho mọi nơi với instance CyclerX trong một lab. Tác giả nói domain ontology thường định nghĩa class và ít chứa individuals; application level chứa cả khái niệm chuyên biệt và individuals.

Câu hỏi nghiên cứu rút ra: thông tin nào đủ phổ quát để đặt ở tầng chung, thông tin nào chỉ đúng với phòng thí nghiệm của mình? Đặt serial number của cycler vào ontology miền sẽ làm mọi người phải nhập một nội dung không có giá trị chung. Ngược lại, mỗi lab tự định nghĩa “ampere” sẽ làm mất liên thông. Review cũng nhắc survey **37 top-level ontologies** năm 2020; lựa chọn EMMO là một lựa chọn nền tảng có commitments, không chứng minh chỉ có một top-level ontology khả dụng.

### 2.3.2. Section 3.2 — Elementary Multiperspective Material Ontology

EMMO được bài mô tả là framework top- và mid-level cho khoa học ứng dụng, dựa vào vật lý, phân giải đa tỉ lệ và quá trình diễn biến theo thời gian. “Multiperspective” nghĩa một thế giới có thể được phân loại theo những cách nhìn phục vụ những câu hỏi khác nhau; không có nghĩa tạo bốn bộ dữ liệu mâu thuẫn tùy ý.

| Perspective trong bài | Câu hỏi chủ đạo | Ví dụ pin dùng để học |
|---|---|---|
| Reductionistic | Những thành phần trực tiếp và mức phân giải nào tạo vật này? | Pack → module/cell; cell → thành phần điện hóa |
| Physicalistic | Đây là loại vật theo mô tả vật lý nào? | Ion, molecule, material, continuum |
| Perceptual | Mẫu hình, dấu hiệu, ký hiệu được nhận biết ra sao? | Ký hiệu V, chữ “capacity”, phương trình ghi trên tài liệu |
| Holistic | Quá trình diễn ra và các participant đóng vai trò gì? | Phép đo, observer, sample, kết quả; electrode trong một quá trình điện hóa |

Reductionistic dùng **direct parthood không bắc cầu**. Ví dụ của bài: nhạc công là phần của dàn nhạc, cánh tay là phần của nhạc công, nhưng gọi cánh tay là một thành viên trực tiếp của dàn nhạc sẽ làm sai mức phân giải. Trong pin, vật liệu hoạt tính nằm trong electrode và electrode nằm trong cell; khi đếm bộ phận trực tiếp của cell không nên đếm luôn mọi atom. Tính không bắc cầu giúp giữ mức tổ chức, còn quan hệ parthood rộng hơn có thể phục vụ một truy vấn khác.

Holistic dẫn tới **semiosis**, quá trình gán dấu hiệu cho đối tượng thông qua một interpreter. Bài dùng nhà nghiên cứu nhìn con mèo rồi nói “Cat!” để giải thích; object là con mèo, sign là tiếng/biểu thức, interpretant là biểu diễn trong quá trình diễn giải. Khi học phép đo, có thể hình dung sample là đối tượng, thiết bị và quy trình giúp tạo dấu hiệu định lượng, kết quả số là biểu diễn về một thuộc tính. Phải giữ vật thật, phép đo và giá trị số tách nhau: `3.7 V` không phải cell, và file CSV không phải bản thân điện thế vật lý.

### Figure 3 — Ba “thế giới”: vật thật, phép đo, mô hình

![BattINFO Figure 3: physical, characterization and modelling worlds](../assets/BattINFO_Fig_03.png)

**Vị trí: trang bài 7, PDF 9.** Hình có ba vùng màu. *Physical World* chứa Material Entity, Physical Property, Physical Quantity. *Material Characterization World* chứa Measurement Process và Measurement Data. *Modelling World* chứa Model, Material Relation, Physics Equation và Physical Variable.

Đọc các mũi tên theo hướng subject tới object: Material Entity **hasProperty** Physical Property; Physical Quantity được đặt trong cấu trúc property; Measurement Process có participant liên quan và dữ liệu đo; Measurement Data **isMeasureOf** Physical Quantity; Physical Variable **isEstimateFor** Physical Quantity và **isValidatedBy** Measurement Data. Model có phần là material relation và physics equation; phương trình chứa biến vật lý.

Ý tưởng cốt lõi: vật thật có thuộc tính; đo tạo bằng chứng số; mô hình dùng biến để ước lượng đại lượng. Nhờ cùng nói về một đại lượng có định danh, hai workflow có thể nối nhau. Tuy nhiên, cạnh `isValidatedBy` trong một sơ đồ không tự chứng minh mô hình đúng. Để validation thực tế, phải biết dataset nào, phạm vi nhiệt độ/SOC nào, metric nào, sai số nào và tiêu chí chấp nhận. Hình mô tả cấu trúc mà một hoạt động validation có thể dùng.

**Ví dụ:** một mô hình dự đoán điện thế 3.70 V, thiết bị đo 3.68 V. Graph có thể nối dự đoán và phép đo với cùng cell và thời điểm, nhưng đánh giá độ phù hợp cần xét uncertainty, độ trễ, dòng điện và protocol. Nếu hai số khác thời điểm, phép so sánh đã không có cùng miền áp dụng. Đây là ứng dụng suy luận của bài giảng, không phải kết quả mô hình trong review.

### 2.3.3. Section 3.3 — Domain ontologies and resources

Tác giả giải thích vì sao không nên tự viết lại toàn bộ tri thức cho một dự án pin: cần điện hóa, thermodynamics, mô hình, thiết bị, quy trình sản xuất, logistics và recycling. Một ecosystem có module tái sử dụng được là điều kiện để tránh scope creep. Ontology miền phải đủ cụ thể để mô tả vấn đề nhưng đủ tổng quát để nhiều application dùng được; phát triển phải hợp tác với chuyên gia và cân nhắc tiêu chuẩn đang có.

RoMM (*Review of Materials Models*), khi đó ở lần xuất bản thứ **sáu**, tạo từ vựng chung cho mô hình. MODA (*Model Data*) tạo metadata bằng bảng văn bản và sơ đồ để người dùng mô tả mô hình, computational details và coupling. Điểm phê bình của review: nhãn thuần văn bản và mũi tên coupling chưa rõ nghĩa không tự tạo linked RDF resources; có thể làm mơ hồ reproducibility. OSMO hình thức hóa MODA để giải quyết phần máy đọc và semantics. CHADA (*Characterization Data*) đóng vai tương tự cho characterization, cũng cần mô tả ngữ nghĩa tốt hơn nếu muốn linked data.

### Table 2 — Hệ sinh thái ontology dựa trên EMMO

![BattINFO Table 2: EMMO domain and application ontologies](../assets/BattINFO_Table_02.png)

**Vị trí: trang bài 8, PDF 10.** Bảng có **18 dòng liệt kê**, nhưng “Mechanical testing” và “Mechanical testing domain ontology” có mô tả lặp tương tự; không nên lấy 18 dòng làm bằng chứng chắc chắn của 18 dự án độc lập. Bảng là inventory tại thời điểm review, không phải leaderboard về độ trưởng thành.

| Dòng/nhóm trong bảng | Vai trò và cách dùng khi nghĩ về một dự án pin |
|---|---|
| Atomistic and electronic modelling | Mô tả mô hình ở thang atom/electron; liên quan nguồn tham số từ mô phỏng |
| BattINFO | Cell, vật liệu và interface; nền cho các thuật ngữ điện hóa |
| BVCO | Chuỗi giá trị: nguyên liệu, sản xuất, tái chế |
| Crystallography | Cấu trúc tinh thể và ngôn ngữ dựa trên CIF |
| Data model ontology | Data model đơn giản để liên thông dữ liệu của application |
| Mechanical testing; Mechanical testing domain ontology | Miền thử cơ học; bảng có hai mục tương tự |
| General Process Ontology (GPO) | Input/output là vật chất, năng lượng, thông tin; tool là device hoặc algorithm |
| Mappings domain ontology | Mapping giữa domain và các khái niệm ontology |
| MACRO | Tài nguyên dữ liệu, hardware và hạ tầng tính toán |
| MMTO | Hình thức hóa EMMC Translation Case Template, nối nhu cầu với modelling |
| Microstructure | Miền vi cấu trúc phục vụ luyện kim/vật liệu |
| OSMO | Hình thức hóa MODA cho workflow modelling/simulation/optimization |
| OTRAS | Chủ đề đào tạo, learning outcomes và năng lực chuyên gia |
| VICO | Metadata trao đổi message và participant trên VIMMP |
| VISO | Software, features và license |
| VIVO | Lỗi model/solver/processor, tài nguyên và benchmark |
| VOV | Đại lượng, biến trong model và solver |

Bài học quan trọng là chọn module theo **competency question**, không theo số lượng namespace nhập vào. Muốn hỏi “kết quả này do solver/version nào tạo?” cần vocabulary về software và provenance; muốn hỏi “dung lượng đo dưới protocol nào?” cần measurement; muốn hỏi “CO₂ phát sinh từ công đoạn nào?” cần process/value chain. Việc hai ontology cùng dựa trên EMMO chưa tự bảo đảm mọi mapping của chúng đã nhất quán, toàn phần và chạy được.

## 2.4. Section 4 — Battery Domain Ontologies

**Nguồn: trang bài 8–17, PDF 10–19.** Review chỉ ra khoảng trống điện hóa: có ontology nhắc “battery” nhưng không bao trùm bản thân domain; vẫn cần một lớp điện hóa vững chắc dựa trên IUPAC, IEC và textbook. Bài nhắc ECS có từ điển/encyclopaedia hơn **1000 thuật ngữ**; Deepak và cộng sự năm 2019 có proof-of-concept **18 thuật ngữ** cho cell và reaction. Quy mô nhỏ này được dùng để giải thích nhu cầu mở rộng, không phải để kết luận chất lượng chỉ dựa trên đếm term.

Landscape tiêu chuẩn gồm IEC 60050 cho thuật ngữ, IEC 60086 cho primary batteries và các yêu cầu về kích thước, nomenclature, terminals, marking, test, performance, safety, môi trường; ANSI cho Mỹ; IEEE glossary về stationary battery. Tác giả nhắc ontology ProZell cho life-cycle engineering có BatteryDataObject nối Battery, LifeCycleStage, origin, AnalysisMethod, TargetInfluence; theo bài, mô tả đã công khai nhưng ontology khi đó chưa openly available. Không được chuyển câu này thành đánh giá hiện trạng năm 2026.

Hai hoạt động trọng tâm là **BattINFO** và **BVCO**. BattINFO tập trung cell và xuống dưới: component, material, interface, electrochemical process, model, characterization. BVCO tập trung process chain, manufacturing và recycling. Cả hai dùng EMMO; sự phân vai là bổ sung nhau, không phải một ontology thay thế hoàn toàn ontology kia.

### 2.4.1. Section 4.1 — Battery Interface Ontology

BattINFO được BIG-MAP phát triển để có mô tả **chemistry-neutral**, phục vụ interoperable data và AI workflow cho khám phá vật liệu, thiết kế cell. *Chemistry-neutral* không có nghĩa bỏ thông tin chemistry; nghĩa là class chung không mặc định tất cả pin đều là một loại lithium-ion composite. Các subclass sẽ thêm cấu tạo và chemistry cụ thể khi cần.

Theo review: bắt đầu tháng **9-2020**; phiên bản đầu công khai tháng **2-2021**; stable release đầu **được dự kiến** vào tháng **2-2022**; repository công khai và license CC-BY-4.0. Bài giảng giữ đúng động từ “dự kiến”, không coi lịch trình này là bằng chứng release đã diễn ra. Một mô tả ontology tối thiểu cần elucidation, properties và relations, dựa trên chuẩn và kiến thức chuyên môn.

### Figure 4 — Annotation của Battery trong Protégé

![BattINFO Figure 4: Battery annotations in Protégé](../assets/BattINFO_Fig_04.png)

**Vị trí: trang bài 10, PDF 12.** Đây là screenshot, không phải class hierarchy hay output reasoner. `skos:prefLabel` có “Battery” với tag ngôn ngữ `en`; `skos:altLabel` có “ElectricBattery” và “Batterie” (`de`). Các mục dbpediaEntry, IECEntry, wikipediaEntry trỏ nguồn tham khảo. Elucidation diễn giải battery theo IEC 60050-482: một hay nhiều cell, kèm các thiết bị cần cho sử dụng như case, terminal, marking, protective device.

Đọc hình theo ba câu hỏi: **tên hiển thị là gì**, **nghĩa được giải thích bằng nguồn nào**, **máy có axiom nào để suy luận**? Hình trả lời hai câu đầu tốt; không nên suy ra câu thứ ba từ cửa sổ annotation. Một link Wikipedia hữu ích cho người đọc nhưng không có địa vị logic giống một restriction. Tag ngôn ngữ giúp quản lý tên; không có nghĩa hệ thống tự dịch tất cả metadata.

### 2.4.2. Section 4.1.1 — Electrode: định nghĩa đủ rộng nhưng không mơ hồ

**Nguồn: trang bài 10–11, PDF 12–13.** Đây là một phần quan trọng nhất về phương pháp xây ontology. Bốn nguồn định nghĩa electrode theo bốn điểm nhìn: IUPAC nhấn mạnh electron conductor nối mạch ngoài; IEC nhấn mạnh conductive part tiếp xúc một medium và trao đổi charge carrier/tạo electric field; *Electrochemical Systems* nhấn mạnh electron là species chuyển động; *Handbook of Batteries* nhấn mạnh site/area/location diễn ra electrochemical process.

Tác giả chọn IEC vì nó mô tả vật trong quan hệ với medium khác và interface cần cho chức năng. BattINFO làm rõ *conductive* là **electronically conductive**. Các định nghĩa khác được giữ làm comment để người đọc có văn cảnh. Một phần điện cực phải hỗ trợ dẫn electron và tương tác điện hóa với medium cạnh nó; material tham gia ở interface được gọi là active electrochemical material.

Chemistry-neutral thể hiện qua phản ví dụ **zinc foil**. Nếu định nghĩa mọi electrode bắt buộc có current collector + active material + binder + additive thì điện cực zinc foil đơn giản sẽ bị loại sai. Mô hình đúng hơn là lớp electrode tổng quát, rồi subclass composite electrode có thêm cấu tạo phù hợp. Đây là nguyên tắc *tránh overconstraint*: lấy mô hình quen thuộc ở lab mình làm luật toàn domain là một nguồn sai ontology.

### Table 3 — Mười hai định nghĩa, ba thuật ngữ, bốn nguồn

![BattINFO Table 3: authoritative electrochemical definitions](../assets/BattINFO_Table_03.png)

**Vị trí: trang bài 10, PDF 12.** Bảng gồm 3 thuật ngữ × 4 nguồn. Nó không đưa bốn số đo để tính trung bình; nó đặt cạnh nhau **những khác biệt ontological commitments**.

| Thuật ngữ | IUPAC | IEC | Electrochemical Systems | Handbook of Batteries | Quyết định/phân tích của bài |
|---|---|---|---|---|---|
| Electrode | Electron conductor trong cell, nối external circuit | Conductive part tiếp xúc medium và có chức năng trao đổi hạt tải/tạo trường | Material có electron là mobile species | Vị trí diễn ra quá trình điện hóa | Chọn IEC, làm rõ dẫn electron; giữ nguồn khác làm context |
| Electrolyte | Medium dẫn điện nhờ ion chuyển động | Chất lỏng/rắn chứa mobile ions làm nó dẫn điện | Ion là mobile species, electron bị chặn | Medium vận chuyển ion giữa hai electrode | Chọn mô tả nhấn mạnh dẫn ion và chặn electron |
| Electrochemical cell | Ít nhất hai electron conductor tiếp xúc ionic conductor | Hệ composite chuyển điện năng↔năng lượng phản ứng | Hai electrode được ngăn bởi electrolyte dẫn ion/chặn electron | Đơn vị tạo điện trực tiếp từ hóa năng với các part và enclosure | Kết hợp tính bao quát số electrode với yêu cầu separation/ionic connection |

Điểm tinh tế: “ít nhất hai” của IUPAC bao quát cell ba điện cực, trong khi đọc chặt “hai” có thể vô tình loại reference electrode. IEC cho cell nhìn theo **chuyển đổi năng lượng**; một cấu trúc chỉ có hai vật dẫn chưa chắc mô tả đủ chức năng. Handbook đưa một danh sách assembly hợp với ứng dụng battery nhưng không tự phù hợp mọi electrochemical cell nghiên cứu. Ontology cần chọn và giải thích, không hợp nhất mọi câu bằng cách nối chúng thành một định nghĩa rất dài.

### Figure 5 — Kiến trúc battery, cell, electrode và ion bridge

![BattINFO Figure 5: core battery concepts](../assets/BattINFO_Fig_05.png)

**Vị trí: trang bài 11, PDF 13.** Legend có ba quan hệ: `isA` màu sáng, `hasPart` đỏ, `hasContactWith` xanh. BatteryPack và BatteryCell đều `isA Battery`; pack `hasPart` cell; cell `hasPart` electrochemical cell. ElectrochemicalCell có positive electrode, negative electrode và ion bridge; hai loại electrode đều `isA Electrode`. Electrode có ActiveElectrochemicalMaterial; material đó `hasContactWith Electrolyte`; IonBridge có Electrolyte; Electrolyte có ChargeCarrierIon.

Đường đọc đầu tiên là **type chain**: PositiveElectrode → Electrode. Đường thứ hai là **composition chain**: BatteryPack → BatteryCell → ElectrochemicalCell. Đường thứ ba là **interface**: ActiveElectrochemicalMaterial → Electrolyte. Hình làm rõ interface không phải phụ kiện bổ sung: nó là quan hệ gắn cấu tạo với hoạt động điện hóa.

Hình không viết đầy đủ cardinality, existential/universal restriction và axioms cho từng cạnh; không nên suy ra “đúng một positive electrode, đúng một negative electrode” chỉ từ việc mỗi class được vẽ một ô. Một ô là khái niệm trong sơ đồ, không phải đếm số part của một thiết bị cụ thể.

**Lỗi trong nguồn cần sửa khi học:** trang bài 11 viết *oxidation (cathode)* và *reduction (anode)*; hai nhãn trong ngoặc bị đảo so với định nghĩa chuẩn. Quy tắc đúng là **anode: oxidation; cathode: reduction**, như [IUPAC anode](https://old.goldbook.iupac.org/html/A/A00370.html) và [IUPAC cathode](https://goldbook.iupac.org/terms/view/C00905/PDF). Ngay đoạn tiếp theo của bài nói positive electrode là cathode khi discharge và anode khi charge, phù hợp quy tắc đúng. Đây là lỗi câu chữ trong bài đã được đối chiếu, không phải OCR: nó nhìn thấy trên trang PDF.

Vì role thay đổi khi đổi hướng vận hành, BattINFO chọn positive/negative electrode theo thế điện ở open circuit thay vì cố gắn mãi anode/cathode vào vật. Khi discharge: electrode dương thường đóng cathode role; electrode âm đóng anode role. Khi charge: các role đảo. Ghi role phải kèm quá trình hay chế độ vận hành; chỉ lưu `electrode17 isCathode` mà không nêu bối cảnh dễ gây nhầm.

### 2.4.3. Section 4.1.2 — Electrolyte: ion dẫn điện và electron bị cản

**Nguồn: trang bài 11–12, PDF 13–14.** Electrolyte cần cho đường ion khép kín và việc buộc electron đi mạch ngoài. Bài bao quát electrolytic solution aqueous/organic, gel dẫn ion, polymer membrane và ceramic solid-state. Điểm chung là ionic conduction và electronic insulation; chi tiết composition là bước tiếp theo.

Tác giả dùng ChargeCarrierIon cho ion mobile tải điện, CounterIon cho ion mang điện trái dấu; tổng điện tích dương và âm, mobile hoặc immobile, cân bằng cho electroneutrality của electrolyte toàn thể. Ví dụ Li-ion trong bài dùng Li⁺ và thường PF₆⁻. Không được biến ví dụ thành luật “mọi electrolyte Li-ion phải dùng PF₆⁻”, hoặc “mọi counter ion đều mobile”. Cũng nên phân biệt electroneutrality ở mức bulk với phân bố điện tích cục bộ tại double layer: sơ đồ tổng quát không phải mô hình phân giải mọi interface.

### Figure 6 — Phân loại và composition của electrolyte

![BattINFO Figure 6: electrolyte relations](../assets/BattINFO_Fig_06.png)

**Vị trí: trang bài 12, PDF 14.** ChargeCarrierIon `isA IonicSpecies`; Electrolyte `hasPart` ChargeCarrierIon và IonicSpecies. LiquidElectrolyte và SolidElectrolyte là các loại Electrolyte. IonicLiquid và ElectrolyteSolution thuộc LiquidElectrolyte. ElectrolyteSolution có Solute và Solvent; AqueousElectrolyte và OrganicElectrolyte nằm dưới ElectrolyteSolution trong sơ đồ.

Hình phối hợp hai chiều: taxonomy theo trạng thái hoặc dạng material, và composition theo constituents. `ElectrolyteSolution hasPart Solvent` không có nghĩa solvent là subclass của solution. IonicLiquid xuất hiện cùng mức dưới LiquidElectrolyte nên không nên bắt mọi liquid electrolyte có một solvent tách biệt theo dạng salt-in-solvent. Sơ đồ không vẽ counter ion thành một ô riêng; vai trò và electroneutrality phải đọc trong văn bản đi kèm.

**Phản ví dụ:** electrolyte rắn có thể cần ionic species nhưng không phù hợp một schema bắt buộc trường `solventName`. Nếu application dùng schema ấy cho mọi Electrolyte, lỗi đến từ application overconstraint chứ không từ định nghĩa chung. Figure 6 giúp người học phát hiện đúng nguồn lỗi.

### 2.4.4. Section 4.1.3 — Electrochemical Cell và IonBridge

**Nguồn: trang bài 12, PDF 14.** Cell không chỉ là hai electrode: cần ionic connection và physical separation để tránh short circuit nội bộ. Tác giả đưa ra thuật ngữ **IonBridge** cho domain nối ion giữa electrode/half-cell. Từ *separator* có thể chỉ một vùng giữa electrode hoặc một vật liệu cụ thể, ví dụ film polymer xốp được thấm electrolyte; đồng nhất hai nghĩa sẽ gây ambiguity. *Salt bridge* cũng vừa có nghĩa chức năng nối điện giải vừa có thể chỉ thiết bị cụ thể, và từ “salt” không bao quát mọi cơ chế vận chuyển ion.

IonBridge có hai nhiệm vụ trong mô hình: giữ hai half-cell cách nhau và cho charge carrier ion đi qua. Nó chứa electrolyte; có thể chứa thành phần electrochemically inert để ổn định cấu trúc hoặc làm separation. Separator trở thành một component trong một loại ion bridge, với IRI riêng. Sự tách tên giúp hỏi “vật liệu nào?” và “vùng chức năng nào?” mà không trộn chúng.

**Ví dụ giảng dạy:** film polypropylene khô trên bàn là fabricated separator material. Sau khi được lắp, thấm electrolyte và đặt giữa electrode, hệ tạo một đường ion có chức năng trong cell. Film và vùng chứa cả electrolyte không đồng nhất. Trong solid-state cell, một lớp dẫn ion rắn có thể đảm nhiệm separation mà không cần cùng kiểu film. Đây là lý do khái niệm chức năng rộng hơn vật liệu quen dùng.

### 2.4.5. Section 4.1.4 — Battery: nhiều trục phân loại

**Nguồn: trang bài 13, PDF 15.** BatteryCell và BatteryPack được phân biệt trong cấu trúc Battery; cell chứa ElectrochemicalCell. Một vật có thể được mô tả theo nhiều trục: primary/secondary nói về khả năng recharge; Li-ion/Zn-air nói về chemistry; cylindrical/pouch nói về format. Không nên biến các trục này thành một chuỗi “cylindrical là subclass của secondary là subclass của Li-ion” tùy tiện. Cần quan hệ hoặc lớp kết hợp đúng nghĩa để không gộp format với chemistry.

Trong đoạn này bài dẫn cấu trúc BatteryPack/Cell “as shown in Figure 3”, nhưng sơ đồ cấu trúc tương ứng là **Figure 5**; Figure 3 là ba thế giới EMMO. Đây là một cross-reference cần đọc bằng nội dung thực tế, không chỉ số hình. Nếu người học không kiểm tra hình, có thể tưởng EMMO đã định nghĩa toàn bộ class battery ở hình tổng quan.

### 2.4.6. Section 4.1.5 — Measurements, Properties, and Material Relations

**Nguồn: trang bài 13–15, PDF 15–17.** Bài giải thích capacity là property của battery, có thể biểu diễn bằng đại lượng electric charge, SI là A·s. Cell, property, quantity, measurement process, measurement result và unit là các tầng khác nhau. Một cycler tạo dữ liệu để mô tả capacity; cycler không phải quantity, file không phải property vật lý, và số 2.0 không có nghĩa nếu thiếu unit.

**Giải thích đơn vị:** 1 Ah = 3600 A·s = 3600 C; 2 Ah = 7200 C; 2000 mAh = 2 Ah. Không gọi Ah là năng lượng: Wh có dimension khác và liên quan tích phân điện thế theo điện tích. Với điện thế không đổi minh họa 3.7 V, 2 Ah tương ứng 7.4 Wh; đó là **ví dụ lý tưởng do bài giảng tạo**, không phải thông số một cell của bài. Nếu điện thế thay đổi khi discharge, phải dùng tích phân thích hợp, không nhân một số tùy ý rồi coi là năng lượng đo.

EMMO coi measurement là semiosis định lượng bằng so sánh property với standard reference. Trong bối cảnh bài, characterization ontology từ CHADA đang phát triển; BattINFO dự định phối hợp/import khi hoàn thành. Phần công việc trước mắt tập trung measuring instrument và quantity theo nhu cầu BIG-MAP. Điều này thể hiện roadmap, không phải bằng chứng rằng mọi loại instrument trong mọi synchrotron hay gigafactory đã được mô tả đầy đủ.

### Figure 7 — Quan hệ trong quy trình đo

![BattINFO Figure 7: measurement relations](../assets/BattINFO_Fig_07.png)

**Vị trí: trang bài 13, PDF 15.** Measurement `isA Observation`; Observation có participant là Observer và Property. Measurement có MeasurementResult và MeasuringSystem; MeasuringSystem có MeasuringInstrument. BatteryMeasuringInstrument là một loại MeasuringInstrument; Galvanostat, BatteryCycler, Potentiostat và MeasuringCell là các loại BatteryMeasuringInstrument trong sơ đồ. MeasuringCell cũng thuộc ElectrochemicalCell; OpenMeasuringCell và ClosedMeasuringCell thuộc MeasuringCell.

Điểm thú vị là một measuring cell vừa được nhìn như electrochemical cell vừa đóng vai trong thiết bị đo. Một ontology có thể hỗ trợ nhiều phân loại cùng lúc thay vì buộc mỗi vật vào một cây duy nhất. Nhưng không được đọc hasParticipant như hasOutput: một participant là thứ tham gia quá trình, không nhất thiết chỉ là thứ quá trình sinh ra.

Hình đặt nền cho provenance nhưng chưa vẽ đầy đủ protocol, thời gian, calibration, uncertainty hay file format. Để trả lời “2 Ah này được đo như thế nào?”, application vẫn phải khai báo cell cụ thể, instrument cụ thể, cutoff voltage, current profile, temperature, cycle index và nguồn result. Việc lớp BatteryCycler tồn tại không có nghĩa một phép đo bằng máy chưa hiệu chuẩn sẽ đúng.

### Table 4 — Mười một quantity và physical dimension

![BattINFO Table 4: battery quantities](../assets/BattINFO_Table_04.png)

**Vị trí: trang bài 14, PDF 16.** Đọc theo năm cột: class name; parent relation; nghĩa; dimension; source. Ký hiệu T là time, L length, M mass, I electric current, Θ thermodynamic temperature, N amount of substance, J luminous intensity. **J trong vector dimension này không phải joule**. Bảng vừa phân loại quantity vừa cho một phép kiểm tra dimension; hai quantity cùng dimension chưa chắc cùng nghĩa.

| Hàng | Diễn giải chi tiết và điều cần giữ |
|---|---|
| ChargeNumber | Số electron truyền trong reaction với một entity xác định; không thứ nguyên. Phải biết reaction/entity; không nhầm với số charge của cả cell |
| ChargeTransferCoefficient | Phần năng lượng điện thế tác động vào nhánh tốc độ reduction theo định nghĩa được chọn; không thứ nguyên. Phải giữ convention của phương trình |
| ElectrodePotential | Electric potential của electrode được báo như chênh lệch so với reference electrode. “0.2 V” chưa đủ nếu thiếu reference |
| ElectrodeSurfaceArea | Diện tích electrode–solution interface; dimension L². Phải phân biệt diện tích interface với diện tích hình học thay thế trong một approximation |
| EquilibriumElectrodePotential | Potential khi không có cell current và các local charge-transfer/chemical equilibria phù hợp đã thiết lập; là subclass OpenCircuitPotential trong bảng |
| ExchangeCurrent | Giá trị chung của anodic và cathodic partial current ở equilibrium; dimension I. Net current bằng 0 không có nghĩa exchange current bằng 0 |
| FaradaicCurrent | Current do electrooxidation/electroreduction của electroactive substance; không nên gộp mọi current đo vào đây |
| OpenCircuitPotential | Working-electrode potential so với reference khi không áp potential/current; open circuit chưa tự bảo đảm mọi chemical equilibrium đã đạt |
| Overpotential | Electrode potential trừ equilibrium electrode potential của reaction; không phải chỉ bất kỳ chênh áp hai đầu cell |
| SurfaceOverpotential | Potential liên quan reference cùng loại đặt gần surface ngay ngoài double layer, theo nguồn textbook; cần vị trí/quy ước reference |
| TransportNumber | Current do một ionic component mang chia tổng current; không thứ nguyên. Cần xác định component và hệ/quy ước |

Dimension của electric potential là T⁻³L²MI⁻¹, current là I, surface area là L²; ba quantity ChargeNumber, ChargeTransferCoefficient và TransportNumber không thứ nguyên vẫn có **semantics khác nhau**. “Không thứ nguyên” không có nghĩa là chỉ cần lưu một số không có type. Đặc biệt ChargeNumber và TransportNumber đều dimensionless nhưng thay thế cho nhau trong equation sẽ vô nghĩa.

Quan hệ `EquilibriumElectrodePotential isA OpenCircuitPotential` mang một ý nghĩa quan trọng: mọi equilibrium potential trong cách phân loại này đáp ứng trường hợp open circuit thích hợp, nhưng đo open circuit không tự chứng minh đã equilibrium. Nếu lấy mọi OCP vừa đo làm Eeq, mô hình overpotential có thể dùng sai input. Như vậy taxonomy có tác dụng giữ một giả định vật lý, không chỉ sắp xếp từ.

### Figure 8 — Nernst, Butler–Volmer và cầu nối surface overpotential

![BattINFO Figure 8: Nernst and Butler–Volmer coupling](../assets/BattINFO_Fig_08.png)

**Vị trí: trang bài 15, PDF 17; equations (1)–(2) ở trang bài 14.** Hình có hai nhóm equation cùng nối tới ThermodynamicTemperature, FaradayConstant, ChargeNumber và MolarGasConstant. NernstEquation nối tới StandardElectrodePotential, ReactionQuotient và EquilibriumElectrodePotential. ButlerVolmerEquation nối tới ChargeTransferCoefficient, SurfaceOverpotential, InstantaneousCurrent và ExchangeCurrent. `isA` thể hiện các loại potential/current; `hasSpatialDirectPart` thể hiện quantity xuất hiện trong cấu trúc biểu diễn phương trình.

Bài viết ba phương trình:

$$E_{eq}=E^{\circ}-\frac{RT}{nF}\ln Q \tag{1}$$

$$i=i_0\left[\exp\left(\frac{\alpha nF\eta_{surf}}{RT}\right)-\exp\left(-\frac{(1-\alpha)nF\eta_{surf}}{RT}\right)\right] \tag{2}$$

$$\eta_{surf}=E_{elde}-E_{elyte}-E_{eq} \tag{3}$$

Ở đây Q là reaction quotient, **không phải electric charge capacity**; ký hiệu trùng nhau ở các ngữ cảnh không có nghĩa quantity giống nhau. R là molar gas constant; T thermodynamic temperature; n charge number; F Faraday constant; α charge-transfer coefficient; i₀ exchange current. Eelde và Eelyte trong công thức (3) là các potential phía electrode/electrolyte theo biểu thức bài dùng. Khi ghép dataset cần biết reference và convention; không lấy một full-cell voltage thay mọi potential trong phương trình.

Một material relation trong EMMO là phương trình biểu diễn physical assumption riêng cho material, cho dependent quantity theo những biến/quantity/data khác. Hình cho thấy **dependency** chứ không trình bày một solver. Eeq không hiện trực tiếp trong công thức Butler–Volmer (2), nhưng hiện trong ηsurf ở (3), và Eeq do Nernst (1) mô tả. Graph quan hệ làm điểm coupling ấy có thể truy vấn được.

**Ví dụ tính minh họa, không phải số liệu của paper:** chọn T = 298.15 K, n = 1, Q = 10. Với R≈8.314 J·mol⁻¹·K⁻¹ và F≈96485 C·mol⁻¹, RT/(nF)≈0.02569 V, nên Eeq−E°≈−0.0592 V. Nếu dùng sai 25 thay vì 298.15 cho T, equation vẫn nhận một số nhưng nghĩa vật lý sai. Nếu Q được hình thành từ các concentration không chuẩn hóa theo trạng thái chuẩn, cách lấy log cũng cần được làm rõ. Mục đích bài tập là nhìn thấy units và semantics tham gia kết quả.

Chọn thêm α = 0.5 và ηsurf = 0.010 V, ta có i/i₀ = 2sinh[nFη/(2RT)]≈0.392. Khi ηsurf = 0 thì net i = 0, còn i₀ vẫn có thể khác 0. Đây là phép kiểm tra hiểu ExchangeCurrent ở Table 4. Khi Eeq tăng trong lúc Eelde−Eelyte giữ nguyên, ηsurf giảm theo (3), từ đó i thay đổi theo (2). Một graph biết đường phụ thuộc không tự tính các số: muốn tự động tính còn cần expression, parameter, solver, assumptions và kiểm tra unit.

**Phản biện:** ontology hóa equation không tự chứng minh equation phù hợp mọi pin, mọi overpotential hoặc mọi giới hạn truyền khối. Butler–Volmer trong bài là mô hình phenomenological về electrode kinetics. Để dùng trong mô phỏng đầy đủ, cần phân biệt charge transfer với transport, hoạt độ/nồng độ, hình học và điều kiện áp dụng. Không có đường cong thực nghiệm hoặc fitting error trong Figure 8.

### 2.4.7. Section 4.1.6 — BattINFO Outlook

**Nguồn: trang bài 15, PDF 17.** Snapshot **tháng 8-2021** có **271 term**, trong đó **205** ở nhánh electrochemistry, khoảng **30** term generic được tách nhánh với dự kiến có thể vào EMMO sau này. Các số này mô tả phân module, không phải score chất lượng. Không suy ra 271 term đủ cho mọi task; cũng không suy ra 205/271 là phần trăm coverage của điện hóa, vì denominator là ontology đang xây chứ không phải toàn bộ domain knowledge.

Review nhắc Protégé, repository công khai, public comment và Semantic MediaWiki đang phát triển. Living repository đặt ra yêu cầu version pinning: nếu bài giảng tái hiện snapshot, phải lưu version phù hợp; nếu áp dụng bản mới, phải xem mapping và definitions đã thay đổi chưa. Tài liệu review không cung cấp trong nội dung này một benchmark completeness hoặc một test suite chứng minh mức cải thiện interoperability.

### 2.4.8. Section 4.2 — Battery Value Chain Ontology

**Nguồn: trang bài 15–17, PDF 17–19.** BVCO là sister ontology của BattINFO, import BattINFO và tương tác GPO. Fraunhofer ISC điều phối theo các dự án EU/quốc gia; bài nói repository GitLab công khai, CC-BY-4.0. BVCO nhìn battery bằng process chain ở mức cao hơn: inputs/outputs; predecessor/successor; tool; subprocess. Matter, energy và information có thể là participants trong cách mô tả process được mở rộng. Điều này hỗ trợ nghĩ về LCA: năng lượng sử dụng và thông tin đo đều liên quan, không chỉ vật chất đầu ra.

### Figure 9 — Battery value chain và vòng tái chế

![BattINFO Figure 9: battery value chain in BVCO](../assets/BattINFO_Fig_09.png)

**Vị trí: trang bài 16, PDF 18.** BatteryValueChain `hasPart` các process: BatteryRawMaterialMining, BatteryRawMaterialRefining, BatteryManufacturing, BatteryApplication, BatteryRecycling. Mining có input BatteryRawMaterialDeposit và output BatteryRawMaterial; refining nhận raw material rồi tạo RefinedBatteryMaterial; manufacturing dùng refined material tạo Battery; application dùng Battery rồi có SpentBattery; recycling nhận spent battery và trả material có thể tái sử dụng theo sơ đồ.

Đọc mũi tên đúng legend: đỏ là `hasPart`, tím là `hasInput`, vàng là `hasOutput`. Mũi tên từ process tới input không có nghĩa dòng vật chất chảy cùng hướng hình học ấy; nó là một assertion “process này có input đó”. Đây là khác biệt giữa graph ontology và sơ đồ flow thông thường. Nếu quên legend, người đọc có thể đảo input/output.

Hình đóng vòng tri thức về value chain nhưng không cung cấp yield, recovery efficiency, năng lượng tiêu hao, carbon footprint hay kinh tế tái chế. Các thông số phải được thêm từ dữ liệu process. Cạnh recycling → refined material không bảo đảm mọi material đều thu hồi hoàn toàn. Hình cũng là mức tổng quan: các nhánh công nghệ và chuỗi cung ứng thực tế cần nhiều subprocess hơn.

### Figure 10 — Alignment BVCO–BattINFO: khi nào vật trở thành functional component?

![BattINFO Figure 10: BVCO and BattINFO alignment](../assets/BattINFO_Fig_10.png)

**Vị trí: trang bài 16, PDF 18.** Phần trên là BattINFO với Electrode, ElectrochemicalCell, Electrolyte; phần dưới là BVCO với fabricated objects và manufacturing/recycling processes. Legend có hasPart, hasInput, hasOutput, hasPredecessor. Sơ đồ nối Electrode với FabricatedElectrode, Electrolyte với FabricatedElectrolyte, ElectrochemicalCell với FabricatedElectrochemicalCell bằng các quan hệ qua trước/sau; không được đọc mọi đường qua ranh giới như `owl:equivalentClass`.

Văn bản trang bài 17 làm rõ ý nghĩa. Đối tượng được sản xuất để làm electrode gọi là **fabricated electrode**; theo định nghĩa của BattINFO, nó trở thành electrode chức năng khi material hoạt tính tiếp xúc electrolyte, ví dụ sau cell filling. Cell manufacturing gồm electrode stacking và cell filling; electrolyte extraction trong recycling là một điểm chuyển theo chiều khác. Cùng một vật có lịch sử và trạng thái chức năng thay đổi, nên ontology phải giữ context quá trình.

Đây là một bài học sâu: “đã sản xuất đúng hình dạng điện cực” khác với “đang là điện cực trong electrochemical system theo định nghĩa đã chọn”. Mô hình có thể tránh việc gắn label chức năng quá sớm. Nhưng cũng phải nói rõ quyết định ấy dựa trên định nghĩa BattINFO: trong hội thoại engineering, người ta vẫn có thể gọi tấm khô là electrode. Alignment không phải sửa ngôn ngữ người dùng bằng cấm gọi; nó phải mapping cách nói của manufacturing sang nghĩa formal.

**Bài tập:** tấm phủ active material nằm trong kho, chưa được lắp và chưa tiếp xúc electrolyte, có phải functional electrode theo trình bày này? **Đáp án:** được biểu diễn như fabricated electrode; muốn khẳng định functional electrode phải xét những điều kiện của định nghĩa, trong đó có contact với medium tương ứng. Đây là phân loại theo model, không tự xác minh tấm vật liệu ngoài đời.

## 2.5. Section 5 — Applications of a Battery Ontology

**Nguồn: trang bài 17–19, PDF 19–21.** Tác giả khởi đầu bằng communication giữa con người và/hoặc máy; sau đó dùng các tiền lệ để dẫn tới ba nhóm ứng dụng. Gene Ontology có ontology và các annotation truy vết bằng chứng nối gene product với function/location/process. BattINFO có thể đi theo mô hình tương tự, ví dụ nối molecule cụ thể với role trong battery system. **Có thể** ở đây là tầm nhìn; bài không báo một tập annotation pin đã được đánh giá tương đương GO.

Multi-scale modelling là tiền lệ khác. Bài dẫn một nghiên cứu nối VASP/DFT với COMSOL cho steel corrosion trong concrete qua JSON và HDF5. Đây là **nghiên cứu ở miền khác**, không phải thí nghiệm pin do review tiến hành. Nó cho thấy vì sao chuẩn về input/output và semantics hữu ích. Một battery model có thể cần parameter ở thang atom nhưng dự đoán ở thang cell; “cùng có diffusion coefficient” vẫn chưa đủ nếu một bên nói self-diffusion còn bên khác cần effective transport parameter ở điều kiện khác.

Digital twin được mô tả là biểu diễn số của component/system thật, liên kết property, model và sensor data, thường theo thời gian. Ontology hỗ trợ liên thông và đúng nghĩa của dữ liệu. Bài nhắc các nền tảng như Azure và DTDL như ví dụ tại thời điểm review. Không suy ra mọi ontology tạo thành digital twin; muốn có twin vận hành còn cần định danh đối tượng thật, cập nhật dữ liệu, model phù hợp, trạng thái theo thời gian và validation ứng dụng.

### 2.5.1. Section 5.1 — Neutral Authoring

Neutral authoring là mô tả artifact bằng một ngôn ngữ chung để có thể chuyển sang nhiều dạng/hệ thống đích. Artifact có thể là dataset, software hoặc ontology khác. Ví dụ tác giả: người mô phỏng phổ hồng ngoại cần sample purity để so với model; nhà điện hóa thực nghiệm cần conditions như operando/post-mortem để hiểu ảnh hưởng cycling. Một format chỉ làm hài lòng một bên sẽ bỏ context bên kia.

Theo kiến trúc đề xuất: thống nhất descriptors và exchange language; developer xây parser/API; người dùng làm việc qua công cụ. Ví dụ microscope image có thể được chuyển từ proprietary format sang array, graph representation hoặc raster image tùy mục đích. Tuy nhiên, ontology không tự giải mã proprietary binary nếu chưa có reader; biết nghĩa của ảnh khác với biết cấu trúc byte của file.

Review mở rộng tới software: hierarchy khái niệm có thể giúp cấu trúc code và concept-object mapping có thể hỗ trợ chuyển ngôn ngữ, như Python sang C. Đây là khả năng kiến trúc, không phải chứng minh BattINFO tự dịch một chương trình bất kỳ mà giữ behavior/performance. Muốn kiểm chứng cần code generator, mapping rõ, test parity và benchmark. Các điều kiện ấy không hiện trong review như một kết quả định lượng.

Battery passport được đặt trong tầm nhìn chia sẻ environmental, social, governance và lifecycle information. Bài nhấn mạnh cần mô hình battery chung và mô tả máy đọc giàu semantics; nó không cung cấp một bản triển khai passport đã đạt tất cả nghĩa vụ pháp lý. Trong bài giảng này, nội dung là bối cảnh lịch sử của review, không phải hướng dẫn compliance hiện hành.

### 2.5.2. Section 5.2 — Concept-Based Search

OBDB là ontology-based database, gắn semantic concepts vào dataset. Ví dụ gốc: ảnh X-ray tomography của composite electrode LiNiO₂. Một hệ tìm theo keyword đơn giản có tag “X-ray tomography”, “LiNiO₂”; người dùng hỏi “cathode particle volume expansion” có thể không khớp. Hệ dùng ontology có thể nối tomographic measurement với xác định particle volume và positive electrode với cathode trong bối cảnh phù hợp.

Điểm cần phản biện chính là **role cathode**: Section 4.1.1 đã nói role thay đổi theo charge/discharge. Vì thế “positive electrode là synonym tuyệt đối của cathode” trong ví dụ tìm kiếm là cách nói rút gọn cần giới hạn theo operation context. Search expansion hữu ích nhưng có thể tăng false positives nếu dùng mapping vô điều kiện. Một ontology cẩn thận phải giữ role/process, và search engine phải áp dụng policy phù hợp.

Một ví dụ khác của tác giả là continuum simulation tự tìm ab initio parameter rồi so sánh experimental voltage curve. Từ query semantic tới một workflow tự động vẫn cần lọc source, method, temperature, composition, units và quality. Ontology hỗ trợ thấy candidate; quyết định candidate đủ điều kiện để parameterize cần rules và evidence. Review không báo precision/recall của hệ search BattINFO hay một ablation ontology-on/off.

**Bài tập tìm kiếm:** query “electrode potential 0.2 V” trả hai dataset so với Li/Li⁺ và Ag/AgCl. Có được gộp ngay không? **Đáp án:** không; cùng quantity name và đơn vị V chưa đủ. Phải giữ reference system, điều kiện và cách quy đổi nếu được phép. Semantic search phải phát hiện khác biệt này thay vì che khuất nó.

### 2.5.3. Section 5.3 — Common Access to Information

Đối tượng sử dụng có thể là người hoặc máy. Người có glossary/wiki để tra nghĩa và cùng báo cáo bằng vocabulary có nguồn; máy có dataset và software được annotation để truy vấn, trao đổi, tái sử dụng. Provenance và miền không–thời gian giúp người dùng hiểu result nói về đối tượng nào và được tạo thế nào.

Review phác họa một constellation API cho câu hỏi **coordination number của Li⁺ trong electrolyte cụ thể**. Client query; search service tìm resource; retrieval lấy Raman spectra hoặc cấu trúc từ DFT; service xác định raw/processed; service xử lý spectrum/cấu trúc; cuối cùng trả bảng. Ontology có thể mô tả quan hệ query–data–software và hỗ trợ interface generators. Đây là một **workflow giả định minh họa**, không có endpoint chạy, latency hay validation result trong paper.

Một phản ví dụ hữu ích: Raman spectrum và DFT structure cùng thuộc một electrolyte concept nhưng được tạo ở hai composition/temperature khác nhau. API trả được dữ liệu không chứng minh dữ liệu ghép được để tính coordination number. Cần nguồn, conditions, algorithm và uncertainty. “Common access” bao gồm truy cập được và hiểu đúng, nhưng phần correctness của phép suy ra vẫn cần chuyên môn.

Phần AI nói tới text mining bằng ChemicalTagger/ChemDataExtractor để lấy chemical entities, properties, relations từ paper; ontology có thể chuẩn hóa schema tiếp nhận. Việc extract được con số không tự bảo đảm đã xác định đúng unit, reference, condition hoặc distinction predicted/measured. Bài cũng đề cập simulation data để bổ sung experimental data và explicit knowledge để làm hybrid AI.

Tác giả kỳ vọng quan hệ vật lý/chemical constituents và các quan hệ yếu được hình thức hóa sẽ giảm yêu cầu dữ liệu của AI. Đây là lập luận hướng nghiên cứu; **không có số phần trăm giảm dữ liệu**, benchmark hay learning curve trong bài. Câu “không mất thông tin” khi chuyển human knowledge sang strict language nên đọc như tham vọng cần điều kiện: mọi formal model đều chọn phạm vi, mức trừu tượng và khả năng biểu đạt. Không được bảo đảm toàn bộ tri thức tacit hay uncertainty đã được encode chỉ vì có ontology.

## 2.6. Section 6 — Challenges

**Nguồn: trang bài 19–20, PDF 21–22.** Ba thách thức chính là tạo/tích hợp ontology miền đủ tốt; lôi cuốn cộng đồng; đưa ontology vào công cụ đang dùng. Chúng tương ứng ba tầng **tri thức, con người, triển khai**, và một dự án thất bại ở một tầng có thể làm vô hiệu lợi ích hai tầng còn lại.

Thách thức tri thức là scope creep: điện hóa nối physical chemistry, thermodynamics, kinetics và transport. Nếu ecosystem chưa có module phù hợp, nhóm làm pin bị buộc mở rộng quá nhiều. Tác giả đề xuất standards và coordinating body chủ động. Đây không chỉ là “cần thêm term”, mà là cần ownership, maintenance, imports, mapping và cách xử lý thay đổi.

Thách thức cộng đồng là người dùng không thể phải thành ontology expert mới chia sẻ dữ liệu. BIG-MAP dự kiến training materials, metadata dùng IRI của BattINFO trong JSON-LD, Semantic MediaWiki để browse/discuss/request changes. Giao diện giúp tiếp cận, nhưng wiki và ontology cần quy trình để một đề xuất thuật ngữ không âm thầm thay logic của một workflow đang chạy. Bài không cung cấp một nghiên cứu user adoption với số người/thời gian học/chi phí annotation.

Thách thức triển khai là gánh nặng chuẩn hóa và metadata. Review bàn bốn ví dụ theo trạng thái khi đó:

| Công cụ trong Section 6 | Vai trò được bài mô tả | Giới hạn nên giữ khi đọc |
|---|---|---|
| Kadi4mat | Electronic lab notebook + repository + analysis/workflow; beta đầu 2020 | Mục tiêu dài hạn tích hợp EMMO không đồng nghĩa mọi record đã semantic |
| Battery Archive | Visualization, analysis, comparison; chuyển dữ liệu nhiều nguồn về standard format | Format chung chưa tự giữ mọi nghĩa của protocol/source |
| BEEP | Python pipeline organize/parse/structure cycling data cho exchange và ML | Parser vận hành khác với một ontology đầy đủ |
| Galvanalyser | Thu thập raw test data, parse format chung, lưu PostgreSQL | Bài nói early trials/chưa rộng rãi; đó là tình trạng lịch sử |

Các công cụ chia sẻ mục tiêu giảm tải cho researcher và có format/metadata standards. Không được gộp chúng thành một stack đã tích hợp hoàn chỉnh chỉ vì được liệt kê cùng đoạn. Tác giả nói các nỗ lực đang hướng tới interoperable open-source suite; động từ ấy vẫn là trạng thái phát triển.

**Chuyển thách thức thành kiểm tra dự án:** chọn hai thiết bị có output khác; định nghĩa câu hỏi “so sánh capacity ở cùng điều kiện”; mapping ontology và units; giữ protocol/source/version; yêu cầu truy vấn trả đúng các record có thể so sánh; cố ý thêm missing reference, unknown unit, inconsistent process; kiểm tra hệ báo chưa đủ bằng chứng thay vì vẫn tính. Đây là phương án đánh giá do bài giảng đề xuất, không phải test suite tác giả đã báo.

## 2.7. Section 7 — Summary và phần cuối bài

**Nguồn: trang bài 20–21, PDF 22–23.** Summary nối lại vòng lập luận: data hỗ trợ materials discovery, manufacturing, health/lifetime và recycling; dữ liệu phân tán và annotation thiếu làm giảm giá trị; cần một ngôn ngữ vừa người đọc được vừa máy đọc được. EMMO cung cấp nền, BattINFO và BVCO cung cấp hai trọng tâm bổ sung; ontology có thể hỗ trợ passport, AI và standardized reporting.

Điều nhận được chắc từ review là **một kiến trúc và cơ sở thuật ngữ có lý do**, không phải một con số cải thiện áp dụng chung. Muốn kiểm chứng lợi ích cần tiến từ lớp schema sang annotation dataset thực, query/task có ground truth, lỗi trước/sau và đánh giá cost. Bài ứng dụng năm 2024 được trình bày ở tiểu mục tiếp theo là nơi xem một số ý tưởng được cụ thể hóa; kết quả của bài sau phải giữ riêng, không dùng ngược làm thí nghiệm của review năm 2022.

Phần cuối có Supporting Information, acknowledgements, conflict of interest và keywords. Tác giả tuyên bố không có conflict of interest; công việc được hỗ trợ bởi các dự án như BATTERY 2030PLUS và BIG-MAP. Thông tin tài trợ cho biết bối cảnh cộng đồng và mục tiêu phát triển, không làm đúng/sai một axiom. Các trang bài 21–23 chứa references; trang 24–26 chứa tiểu sử tác giả và bối cảnh chuyên môn. Chúng giúp truy nguồn tri thức và hiểu thành phần liên ngành, không phải dataset đánh giá.

Các metadata cuối bài gồm Received **31-08-2021**, Revised **29-10-2021**; acknowledgements nêu chương trình EU Horizon 2020 với grant **957213** cho BATTERY 2030+ và **957189** cho BIG-MAP. Keywords là batteries, battery passports, cheminformatics, interoperability, ontology, semantic web, standardization. Những keyword này cho biết giao điểm của review; không biến mọi chủ đề được nhắc thành một đóng góp đã được thực nghiệm kiểm chứng.

## 2.8. Supporting Information: phần nào đã đọc, phần nào chưa được thu nhận?

Main article chỉ tới phụ lục để đọc sâu top-level EMMO, thuật ngữ/relations, standards và quantity. Trong lượt thu nhận này, các đường dẫn supplementary được thử trên hai hostname của Wiley và endpoint downloadSupplement trả **HTTP 403**; tên file cụ thể chưa được xác minh từ một download thành công. Vì vậy không khẳng định đã đọc full SI, không dựng nội dung của từng hàng SI từ suy đoán, và không gắn hình/bảng mới có vẻ là bản gốc khi chưa có file.

| Dẫn chiếu trong main article | Nội dung main article nói tới | Trạng thái học liệu này |
|---|---|---|
| Table S1, trang bài 2 | Criteria dưới FAIR principles | Chưa xác minh full SI |
| Table S1, trang bài 3 | Glossary cho thuật ngữ người mới | Main text dẫn cùng số S1 cho hai mô tả; chưa đủ cơ sở kết luận numbering SI |
| Table S2, trang bài 5 | Common relations | Chỉ biết vai trò qua main text; chưa chép danh sách SI |
| Table S3, trang bài 9 | Relevant battery standards | Main text cho các ví dụ tiêu chuẩn; chưa coi đó là toàn bộ S3 |
| Table S4, trang bài 14 | Danh sách quantity dài hơn Table 4 | Chưa có full list nên không tuyên bố coverage tất cả quantity |
| Table S5, caption Table 4 | Hướng dẫn đọc physical dimension | Đã giải thích dimension của Table 4 từ nguồn chính; chưa phục dựng S5 |

Đây là một **giới hạn thu nhận nguồn**, không phải thiếu sót được che bằng tổng hợp từ GitHub mới. Người học vẫn có phân tích đầy đủ mười hình và bốn bảng của main article; phần phụ lục chỉ nên bổ sung sau khi có bản xác minh được.

## 2.9. Bài thực hành tổng hợp: từ CSV tới diễn giải có kiểm chứng

Tình huống do bài giảng tạo: Lab A báo Cell-A có capacity `2.00 Ah`; Lab B báo Cell-B có `1900 mAh`. A đo 25 °C, cutoff 2.5 V, cycle 10; B đo 0 °C, cutoff 3.0 V, cycle 100. Người quản lý muốn biết “cell nào tốt hơn?”.

**Bước 1 — Xác định câu hỏi.** “Tốt hơn” chưa operationalized. Cần chọn quantity: measured discharge capacity, retained capacity, energy, lifetime hay safety. BattINFO giúp xác định vocabulary, không tự quyết định tiêu chí kinh doanh.

**Bước 2 — Phân lớp đối tượng.** Cell-A/Cell-B là individuals của BatteryCell; mỗi phép đo là measurement process riêng; cycler cụ thể là instrument instance; result có value/unit. BatteryCell là lớp miền, serial number thuộc application data.

**Bước 3 — Mapping units.** 1900 mAh = 1.9 Ah. Không được trộn Ah với Wh. Hai số đã có cùng units, nhưng còn khác conditions và age. Kết luận “A tốt hơn 5.26%” chỉ là phép so số thiếu điều kiện; nó chưa phải nhận định chất lượng pin có kiểm soát.

**Bước 4 — Giữ provenance và process.** Record phải chứa source, version, protocol, temperature, cycle, cutoff và role charge/discharge. Nếu B thiếu cutoff, trạng thái là “không đủ thông tin để so sánh theo gate này”, không phải “cutoff mặc định chắc là 2.5 V”. Không dùng open-world ontology để tự bịa số còn thiếu.

**Bước 5 — Tạo một view có điều kiện.** Query “các capacity measurement cùng temperature range, cutoff và cycle range” trả candidate; một validation policy chặn record thiếu hoặc conflict. Nếu không có cùng conditions, có thể thiết kế thử nghiệm mới hoặc nêu limitation. Semantic annotation giúp phát hiện sự khác biệt và tránh so sai; nó không làm vật lý hai phép đo trở nên giống nhau.

**Bước 6 — Nếu nối model.** Một predicted capacity cần loại process là simulation, model/version và input; một measured capacity cần thiết bị/protocol. Hai result có cùng quantity type nhưng khác provenance. Figure 3 hỗ trợ nối model–measurement; tiêu chí validation vẫn cần metric và phạm vi xác định.

**Teach-back:** hãy giải thích tình huống này trong ba phút và dùng đúng năm từ: class, individual, quantity, process, provenance. Nếu chỉ nói “đổi đơn vị xong thì gộp”, bạn chưa nắm được đóng góp quan trọng của ontology.

## 2.10. Từ điển để đọc lại bài

| Thuật ngữ | Nghĩa dùng trong chương | Phân biệt cần nhớ |
|---|---|---|
| Ontology | Mô hình khái niệm/quan hệ/axiom có formal vocabulary | Không chỉ glossary hoặc một file CSV |
| Taxonomy | Phân cấp các class theo subclass | Không phải composition của vật |
| Class | Loại/tập instance trong mô hình | Không phải một object cụ thể |
| Individual | Đối tượng cụ thể được mô tả | Hai tên khác nhau chưa tự chứng minh hai vật khác nhau |
| Annotation | Nhãn, elucidation, nguồn phục vụ người và tool | Không tự là axiom phân loại |
| Restriction | Điều kiện logic về quan hệ/giá trị/cardinality | Không tự là form validation bắt buộc điền |
| IRI | Định danh quốc tế hóa | Khác label và khác yêu cầu luôn truy cập được |
| RDF triple | Assertion subject–predicate–object | Hướng predicate quan trọng |
| OWL | Ngôn ngữ ontology dựa trên logic | Khác solver điện hóa và database schema validation |
| EMMO | Nền top/mid-level đa perspective cho vật liệu/kỹ thuật | Không đồng nhất riêng BattINFO |
| Mereology | Lý thuyết quan hệ part–whole | Part-of khác is-a |
| Direct parthood | Bộ phận trực tiếp theo granularity | Không tự bắc cầu |
| Semiosis | Quá trình nối object và sign qua diễn giải | Sign/result không phải vật thật |
| Electrochemical interface | Quan hệ tiếp xúc nơi các quá trình điện hóa liên quan xảy ra | Không chỉ một label “surface” |
| IonBridge | Domain nối ion và giúp separation giữa half-cells | Không đồng nhất mọi loại separator material |
| Positive electrode | Electrode phía potential cao hơn theo định nghĩa open circuit của bài | Cathode/anode là role theo quá trình |
| Measurement result | Biểu diễn kết quả phép đo | Khác property vật lý và file chứa result |
| Physical quantity | Loại đại lượng có nghĩa vật lý/dimension | Cùng dimension chưa chắc cùng quantity |
| Material relation | Equation/assumption gắn quantity với các biến/material context | Không tự bảo đảm material thực tuân mô hình |
| OBDB | Database dùng semantic concepts cho dữ liệu | Cần engine, mapping và policy query |
| Neutral authoring | Biểu diễn chung để chuyển sang nhiều hệ đích | Không tự giải mọi binary format |
| BVCO | Ontology chuỗi giá trị/process pin | Bổ sung BattINFO về manufacturing/recycling |

## 2.11. Câu hỏi kiểm tra sâu và gợi ý trả lời

1. **Nếu hai lab cùng dùng label “Battery”, nghĩa đã thống nhất chưa?** Chưa. Một bên có thể nói cell, bên kia pack. Phải xác định concept và IRI, rồi mapping dữ liệu theo definition.

2. **Điểm khác nhau giữa Figure 2 và Figure 5 là gì?** Figure 2 nói về các tầng tổ chức ontology; Figure 5 nói về class, subclass, composition và contact trong battery domain. Không đọc một sơ đồ module như một cấu trúc vật lý.

3. **Vì sao không định nghĩa mọi electrode bắt buộc có binder?** Vì loại electrode như zinc foil không cần cấu tạo composite ấy. Binder phù hợp subclass cụ thể, không phải lớp tổng quát.

4. **Vì sao cần IonBridge nếu đã có Separator?** Để tách domain chức năng ionic connection/separation khỏi component/material cũng được gọi separator, và tránh giới hạn bằng chữ “salt”.

5. **Positive electrode có luôn là cathode không?** Không. Theo role điện hóa, cathode là nơi reduction; positive electrode là cathode khi discharge và anode khi charge trong bối cảnh rechargeable cell được bài xét.

6. **Trong Figure 7, Potentiostat có phải MeasurementResult không?** Không. Nó là instrument type; result là một participant/kết quả trong process đo. Nhầm chúng sẽ phá provenance.

7. **OpenCircuitPotential có tự là EquilibriumElectrodePotential không?** Không. Quan hệ subclass trong Table 4 theo chiều equilibrium → open circuit; no applied current chưa tự chứng minh equilibrium đã thiết lập.

8. **ExchangeCurrent có bằng zero khi net current bằng zero ở equilibrium không?** Không. Hai partial current có thể bằng nhau và triệt tiêu net current; i₀ là giá trị chung của chúng.

9. **Q trong Nernst có thể thay bằng capacity đo Ah không?** Không. Q trong equation là reaction quotient không thứ nguyên phù hợp logarithm, khác electric charge.

10. **Figure 8 có chứng minh tự động simulation không?** Không. Nó mô tả dependency và coupling; computation còn cần expression, values, units, assumptions và solver.

11. **Một instance BatteryCell không khai báo electrode có làm ontology inconsistent ngay không?** Không thể kết luận như vậy chỉ từ missing data; OWL open-world có thể cho tồn tại phần chưa khai báo. Kiểm tra completeness phải được thiết kế riêng.

12. **271 term có nghĩa ontology hoàn chỉnh 271/271 không?** Không. Đó là inventory tháng 8-2021, không có denominator toàn domain hay completeness metric tương ứng.

13. **Một fabricated electrode và functional electrode có phải hai vật khác nhau tuyệt đối không?** Không nhất thiết. Mô hình theo process có thể mô tả một vật qua trạng thái/role khác nhau; cần theo dõi identity và thời gian. Figure 10 không có nghĩa tự tạo hai vật vật lý.

14. **Vì sao một semantic query có thể tìm đúng loại dataset mà vẫn chọn sai parameter?** Vì concept match chưa đủ condition match: method, chemistry, temperature, reference, quality có thể khác. Candidate retrieval và suitability là hai bước.

15. **Bài có đo mức giảm dữ liệu cần cho AI không?** Không. Nó trình bày kỳ vọng hybrid AI dựa trên explicit knowledge, không cung cấp learning-curve/ablation result định lượng.

16. **Muốn chứng minh đóng góp ontology trong một ứng dụng mới, cần gì?** Cần task và ground truth rõ; baseline; cùng data/protocol; kiểm soát các thay đổi khác; đo error/retrieval quality/integration effort; báo cả missing/conflict cases. Query chạy được chỉ chứng minh một khả năng hẹp.

## 2.12. Nhận xét riêng về bài nền BattINFO

Đóng góp thuyết phục nhất của review là **cách đi từ standards tới definitions rồi tới relations**, với các phản ví dụ cụ thể: foil electrode thay cho composite mặc định; ba-electrode cell thay cho “exactly two”; separator region khác separator material; positive/negative khác anode/cathode role; fabricated object khác functional component. Những điểm này có ích ngay cả khi người học chưa triển khai OWL, vì chúng giúp thiết kế schema và đọc dữ liệu đúng hơn.

Phần mạnh thứ hai là cầu nối physical world–measurement–model, và việc xem quantities/equations là thành phần tri thức có cấu trúc. Nó giúp vượt khỏi thói quen coi dataset chỉ là bảng số. BVCO đưa ra một chiều khác: dữ liệu phải đi qua manufacturing và recycling, trong đó chức năng của vật thay đổi theo process.

Giới hạn lớn nhất là bài thiên về **review và roadmap**. Không có một thiết kế đánh giá thực nghiệm đủ để định lượng “ontology làm tốt hơn bao nhiêu” trên battery interoperability, AI, passport hay multi-scale workflow. Những hình đẹp và con số terms không thay thế đánh giá này. Ngoài ra, vài cách diễn đạt giản lược về RDF/DL, synonym cathode–positive electrode, một typo anode/cathode và cross-reference Figure 3/5 cần được xử lý cẩn thận khi dùng làm giáo trình.

Vì vậy, cách học đúng là dùng bài để xây **khung tư duy và vocabulary có nguồn**, rồi dùng bài ứng dụng cùng thí nghiệm của chính mình để kiểm chứng tác dụng. Khi thực hiện dự án, bắt đầu từ câu hỏi dữ liệu cụ thể, không từ mục tiêu “import càng nhiều ontology càng tốt”.
