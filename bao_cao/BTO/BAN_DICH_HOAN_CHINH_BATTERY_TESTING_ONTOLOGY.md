# BẢN DỊCH HOÀN CHỈNH BÀI BÁO KHOA HỌC: BATTERY TESTING ONTOLOGY (BTO)

> **Bài báo gốc:** Pierluigi Del Nostro, Gerhard Goldbeck, Ferry Kienberger, Manuel Moertelmaier, Andrea Pozzi, Nawfal Al-Zubaidi-R-Smith, Daniele Toti. *Battery testing ontology: An EMMO-based semantic framework for representing knowledge in battery testing and battery quality control*. **Computers in Industry**, Volume 164 (2025), 104203. DOI: [10.1016/j.compind.2024.104203](https://doi.org/10.1016/j.compind.2024.104203)
> **Người dịch & rà soát:** Hệ thống AI Antigravity kết hợp các Subagent dịch thuật học thuật chuyên sâu.
> **Ghi chú về bản dịch:** Bản dịch tuân thủ nguyên tắc giữ sát nghĩa học thuật, bảo tồn toàn bộ các thuật ngữ chuyên ngành (BTO, EMMO, CHAMEO, BattINFO, BMS, EIS, class, subclass, individual, restriction, SPARQL...), bảo tồn toàn bộ bảng biểu, chú thích hình và tài liệu tham khảo.

---

<!-- ==================== TRANG 1 ==================== -->
### [Trang 1]

#### **Battery testing ontology: Khung ngữ nghĩa dựa trên EMMO để biểu diễn tri thức trong thử nghiệm và kiểm soát chất lượng pin**

Pierluigi Del Nostro a, Gerhard Goldbeck a, Ferry Kienberger b, Manuel Moertelmaier b, Andrea Pozzi c, Nawfal Al-Zubaidi-R-Smith b, Daniele Toti a,c,d,*

a Goldbeck Consulting Limited, St. John’s Innovation Centre, Cowley Road, Cambridge, CB4 0WS, United Kingdom
b Keysight Technologies GmbH, Gruberstrasse 40, Linz, 4020, Austria
c Faculty of Mathematical, Physical and Natural Sciences, Catholic University of the Sacred Heart, via della Garzetta 48, Brescia, 25133, Italy
d Department of Sciences, Roma Tre University, viale Marconi 446, Roma, 00146, Italy

#### **THÔNG TIN BÀI BÁO**

Từ khóa:
Application ontology
Kiểm soát chất lượng pin
Thử nghiệm pin
Mô hình hóa vật liệu
Khung ngữ nghĩa

#### **T Ó M   T Ắ T**

Nhu cầu về các hệ thống quản lý pin tiên tiến (BMS) và quy trình thử nghiệm pin đang gia tăng mạnh mẽ do vai trò ngày càng tăng của xe điện (EV) và các hệ thống lưu trữ năng lượng. Sự đa dạng về chủng loại pin, thành phần hóa học và các kịch bản ứng dụng đặt ra nhiều thách thức trong việc thiết kế, tối ưu hóa BMS và xác định chiến lược thử nghiệm pin tối ưu. Để giải quyết các thách thức này, các công nghệ web ngữ nghĩa và ontology cung cấp một bộ từ vựng chung, có cấu trúc phục vụ chia sẻ và tái sử dụng thông tin trong quản lý và thử nghiệm pin. Nghiên cứu này giới thiệu Battery Testing Ontology (BTO), một khung ngữ nghĩa chuẩn hóa, toàn diện và linh hoạt để biểu diễn tri thức trong thử nghiệm tế bào pin điện và kiểm soát chất lượng. BTO mô hình hóa nhiều phép thử tế bào pin điện, chỉ định phần cứng thử nghiệm cần thiết, quy trình hiệu chuẩn, gá kẹp cơ khí của pin và tham chiếu đến dữ liệu đo lường điện. Ví dụ, ontology hỗ trợ các phép thử phổ trở kháng điện hóa, tự xả và kiểm tra màng ngăn điện áp cao, trong đó phép thử sau minh họa cụ thể các yêu cầu màng ngăn, thông số kỹ thuật phần cứng và chi tiết đo lường. Được định vị trong hệ sinh thái ontology của khoa học vật liệu, BTO liên kết với Elementary Multiperspective Material Ontology (EMMO) và các ontology miền liên quan như Characterization Methodology Ontology (CHAMEO). Công trình này trình bày chi tiết quá trình phát triển, cấu trúc, các thành phần và ứng dụng của BTO, làm nổi bật những đóng góp quan trọng của nó cho lĩnh vực thử nghiệm pin.

#### **1. Giới thiệu**

Tầm quan trọng của việc phát triển các hệ thống quản lý pin tiên tiến và thông minh (BMS) cùng các quy trình thử nghiệm chất lượng pin hiệu quả đang gia tăng nhanh chóng đối với xe điện (EV) và các hệ thống lưu trữ năng lượng. Cụ thể, BMS đóng vai trò then chốt trong việc đảm bảo an toàn, độ tin cậy và tuổi thọ, qua đó ảnh hưởng trực tiếp đến hiệu năng và hiệu quả chi phí tổng thể của các hệ thống pin Lithium-ion. Tuy nhiên, sự đa dạng về chủng loại pin và các tình huống ứng dụng gây khó khăn cho việc thiết kế, thấu hiểu và tối ưu hóa BMS, cũng như tìm kiếm chiến lược thử nghiệm pin tốt nhất. Để giảm thiểu các vấn đề trong thử nghiệm pin và BMS, web ngữ nghĩa và ontology mang lại một bộ từ vựng chung có cấu trúc để chia sẻ và tái sử dụng thông tin trong lĩnh vực quản lý pin và kiểm thử chất lượng pin.

* Tác giả liên hệ tại: Khoa Khoa học Toán học, Vật lý và Tự nhiên, Đại học Công giáo Thánh Tâm, via della Garzetta 48, Brescia, 25133, Ý.

Địa chỉ E-mail: pierluigi@goldbeck-consulting.com (P. Del Nostro), gerhard@goldbeck-consulting.com (G. Goldbeck), ferry_kienberger@keysight.com (F. Kienberger), manuel_moertelmaier@keysight.com (M. Moertelmaier), andrea.pozzi@unicatt.it (A. Pozzi), nawfal.al-zubaidi-r-smith@keysight.com (N. Al-Zubaidi-R-Smith), daniele.toti@unicatt.it (D. Toti).

Trong bối cảnh này, bài báo giới thiệu một application ontology mới – Battery Testing Ontology (BTO) – nhằm mục đích cung cấp một cấu trúc thống nhất, bao quát và linh hoạt về mặt ngữ nghĩa để tổ chức tri thức và thông tin trong lĩnh vực thử nghiệm và kiểm soát chất lượng pin. Mục đích của BTO là mô hình hóa một loạt các phép thử tế bào pin điện, bao gồm phổ trở kháng (dòng điện và điện áp theo thời gian), tự xả (dòng điện theo thời gian) và các phép thử điện áp cao (điện áp theo thời gian). BTO có khả năng mô hình hóa các yêu cầu phần cứng thử nghiệm cho một tập hợp thuộc tính tế bào pin nhất định, ví dụ như chất lượng lớp màng ngăn trong phép thử điện áp cao (Hoffmann và cs., 2021; Leithoff và cs., 2022), v.v. BTO tham chiếu dữ liệu đo lường điện như điện áp, dòng điện và thời gian trôi qua trên phần cứng thử nghiệm. Ngoài ra, nó bao gồm cả việc gá kẹp cơ khí tế bào pin vào phần cứng thử nghiệm cũng như các quy trình hiệu chuẩn điện cần thiết. Trong phép thử màng ngăn điện áp cao

---

<!-- ==================== TRANG 2 ==================== -->
### [Trang 2]

ứng dụng thử nghiệm, BTO cho phép chỉ định phần cứng nào có thể được sử dụng cho một loại mẫu pin cụ thể, chẳng hạn như máy đo nguồn/đo điện trở cao chính xác có khả năng cung cấp điện áp thử nghiệm cần thiết và đo dòng rò cực nhỏ với độ phân giải femtoampere. Điều này được bổ sung bởi dữ liệu về mẫu tế bào pin, ví dụ như kích thước mẫu cũng như độ dày của lớp màng ngăn. Do đó, BTO biểu diễn cả dữ liệu chuỗi thời gian dòng điện và điện áp thu được từ thí nghiệm, lẫn các thông số phần cứng của thiết bị thử nghiệm.

BTO nằm ở cấp độ ứng dụng trong hệ sinh thái các ontology cho khoa học vật liệu, được xây dựng dựa trên Elementary Multiperspective Material Ontology (EMMO) (EMMC-Consortium, 2014-2022). Cụ thể, BTO mở rộng các khái niệm từ Characterization Methodology Ontology (CHAMEO) (Del Nostro và cs., 2022; Del Nostro và cs., 2022) và tương thích với Battery Domain Ontology (BDO) (Clark và cs., 2022a) cũng như Electrochemistry Domain Ontology (EDO). Với vị thế này, BTO tự định vị là một trong nhiều application ontology trong hệ sinh thái EMMO, bao gồm cả MAEO ontology (Del Nostro và cs., 2023; Goldbeck và Toti, 2021) cùng nhiều ontology khác.

Công trình này trình bày chi tiết về quá trình phát triển BTO, cấu trúc, các thành phần và các ứng dụng tiềm năng của nó, nhấn mạnh những đóng góp quan trọng cho lĩnh vực thử nghiệm pin, bao gồm các phần sau: Mục 2 thảo luận về các nghiên cứu liên quan. Mục 3 cung cấp minh chứng cho phạm vi của ontology thông qua danh sách các câu hỏi năng lực (competency questions). Mục 4 liệt kê các ontology mà BTO liên kết, trong đó có EMMO và các domain ontology liên quan. Mục 5 mô tả chi tiết ontology với các lớp và thuộc tính của nó, đồng thời nhấn mạnh sự tuân thủ của BTO với các nguyên tắc FAIR của ontology: Tìm kiếm được (Findable), Truy cập được (Accessible), Tương tác được (Interoperable) và Tái sử dụng được (Reusable). Mục 6 báo cáo một kịch bản ứng dụng thử nghiệm pin và việc triển khai tương ứng của ontology, với các cá thể được định nghĩa và lưu trữ trong triplestore, qua đó một số truy vấn được thực hiện và thảo luận. Cuối cùng, Mục 8 rút ra các kết luận.

#### **2. Nghiên cứu liên quan**

Việc tích hợp các khung ngữ nghĩa ontology vào nghiên cứu pin và các hệ thống quản lý ngày càng được công nhận là then chốt để thúc đẩy công nghệ pin và tối ưu hóa các quy trình sản xuất pin. Sự công nhận này được nhấn mạnh qua nhiều nghiên cứu, mang lại các góc nhìn đa dạng về việc triển khai và tiềm năng của ontology về pin. Trong các đoạn văn tiếp theo, các công trình liên quan chính gắn liền với sự phát triển và ứng dụng ontology trong thử nghiệm pin và hệ thống quản lý sẽ được thảo luận. Thảo luận kỹ lưỡng hơn về đóng góp và hiệu quả của nghiên cứu này trong bối cảnh khoa học và kỹ thuật vật liệu có thể tìm thấy ở Mục 7. Để biết thêm chi tiết và bối cảnh rộng hơn về ontology pin, bạn đọc có thể tham khảo bài tổng quan toàn diện của Clark và cs. (2022b).

Bài tổng quan nêu trên phác thảo những thách thức và cơ hội đáng kể trong lĩnh vực nghiên cứu pin và phát triển ontology. Theo phát hiện của các tác giả bài tổng quan, bức tranh hiện đại về phát triển pin được đánh dấu bởi sự giao thoa

giữa các lĩnh vực khoa học truyền thống với các lĩnh vực tiên tiến như trí tuệ nhân tạo. Tuy nhiên, rào cản lớn đối với sự tiến bộ này là việc thiếu dữ liệu và từ vựng chuẩn hóa, vốn đóng vai trò cốt tử cho khả năng tương tác và tích hợp hiệu quả các công nghệ trí tuệ nhân tạo trong phát triển pin. Các tác giả nhấn mạnh rằng một ontology pin toàn diện và có cấu trúc tốt không chỉ là nền tảng để hỗ trợ chuyển đổi số và các sáng kiến chuẩn hóa, chẳng hạn như hộ chiếu pin (battery passport) (Clark và cs., 2022b), mà còn có ý nghĩa sống còn để đẩy nhanh việc truyền giao tri thức dưới định dạng mà cả con người và máy móc đều có thể tiếp cận được. Bài tổng quan này tóm lược xác đáng hiện trạng phát triển ontology, nhấn mạnh nhu cầu cấp thiết về các khung ngữ nghĩa toàn diện trong ngành pin và nêu bật những nỗ lực hiện nay nhằm giải quyết các nhu cầu đó.

Wessel và cs. giới thiệu một hệ thống truy xuất nguồn gốc dựa trên ontology để thu thập dữ liệu trong toàn bộ quy trình sản xuất tế bào pin. Bằng cách thiết lập cơ chế thu thập dữ liệu tương tác được, phương pháp của họ hỗ trợ giảm chi phí và tác động môi trường thông qua việc cải thiện tính minh bạch và hiệu quả trong sản xuất (Wessel và cs., 2021).

Clark và cs. (2022a) giới thiệu Battery Interface Ontology (BattINFO), nhằm giải quyết sự phân mảnh của bức tranh dữ liệu pin bằng cách kích hoạt khả năng tương tác và biểu diễn tri thức ngữ nghĩa. Ontology mã nguồn mở này, được phát triển trong khuôn khổ dự án EU H2020 BIG-MAP, có mục đích cho phép trao đổi dữ liệu chuẩn hóa giữa hơn 30 viện nghiên cứu và doanh nghiệp châu Âu. Bằng cách cung cấp một bộ từ vựng chung và khả năng xây dựng các đồ thị dữ liệu có thể truy vấn được, BattINFO giúp tăng cường nghiên cứu cộng tác và đẩy nhanh sự phát triển của pin. BattINFO tích hợp một loạt các domain ontology và thuật ngữ liên quan, bao gồm Battery Domain Ontology với mô tả phân loại các kiểu pin khác nhau và các khái niệm miền dựa trên Thuật ngữ IEC,1 Electrochemistry và Chemical Substances Domain Ontologies.2 Nó hỗ trợ tạo lập dữ liệu liên kết và tuân thủ các hướng dẫn dữ liệu FAIR.3

Theo hướng tương tự, Wessel và cs. (2023) thảo luận về một hệ thống truy vết được thiết kế riêng cho sản xuất tế bào pin lithium-ion (LiB). Hệ thống này là một phần của chiến lược quản lý chất lượng nhằm tối ưu hóa sự phụ thuộc lẫn nhau của các quy trình sản xuất và cải thiện kiểm soát chất lượng trên dây chuyền. Bằng cách cho phép theo dõi và phân tích chi tiết ở cấp độ tấm điện cực, hệ thống cải thiện chất lượng và hiệu quả, giúp giảm chi phí và tác động môi trường trong sản xuất LiB. Trong một nghiên cứu gần đây của Moradpour và cs. (2023b), một định dạng dữ liệu phân cấp có khả năng tương tác cho thử nghiệm pin đã được giới thiệu, giúp nâng cao khả năng mở rộng quy mô và truy cập. Định dạng dữ liệu này bao gồm dữ liệu điện thô, dữ liệu hiệu chuẩn, siêu dữ liệu và dữ liệu đã xử lý, đảm bảo khả năng tái lập.

Phát triển dựa trên chủ đề thống nhất hóa, Mutz và cs. trình bày một ontology dành riêng cho sản xuất pin lithium-ion, nhấn mạnh sự liên kết có hệ thống giữa các thuộc tính vật liệu và các giai đoạn sản xuất. Ontology này không chỉ thúc đẩy việc lưu trữ và truy xuất dữ liệu có cấu trúc mà còn nâng cao năng lực phân tích dự đoán trong quy trình sản xuất pin (Mutz và cs., 2023a).

Trong bối cảnh hệ thống quản lý pin, Hamouni và cs. trình bày chi tiết một mô hình dựa trên ontology để ước tính Trạng thái nạp (SoC) trong các bộ pin lithium-ion sử dụng cho xe điện. Mô hình này tận dụng nhiều phương pháp tính toán và mô phỏng dữ liệu thực tế để nâng cao độ chính xác ước tính SoC, minh họa các ứng dụng thực tiễn của ontology trong việc nâng cao hoạt động quản lý pin (Hamouni và cs., 2023).

Yu và cs. khám phá ứng dụng của ontology trong việc tự động hóa các tác vụ tháo dỡ pin kéo xe điện hết vòng đời sử dụng. Bằng cách tích hợp ontology với các công nghệ trí tuệ nhân tạo, nghiên cứu đề xuất các phương pháp hiệu quả để lập kế hoạch tháo dỡ cho nhiều loại

---

<!-- ==================== TRANG 3 ==================== -->
### [Trang 3]

loại pin xe điện khác nhau, góp phần vào tính bền vững và an toàn trong tái chế pin (Yu và cs., 2022).

Các nỗ lực gần đây trong việc phát triển ontology về pin cũng bao gồm việc tích hợp dữ liệu thu được từ các nghiên cứu khác nhau và các giao thức thử nghiệm. Ví dụ, Ismail và cs. (2024) giới thiệu Battalogy, một ontology tập trung vào việc quản lý dữ liệu pin bằng cách cung cấp một mô hình chung cho các thông số thử nghiệm và trạng thái pin.

Ontology quản lý năng lượng và tòa nhà cũng đã bắt đầu tích hợp các hệ thống lưu trữ pin. He và cs. (2023) thảo luận về việc tích hợp ontology cho các hệ thống tòa nhà và lưu trữ năng lượng, nhấn mạnh vai trò của dữ liệu ngữ nghĩa trong việc tối ưu hóa hiệu quả sử dụng năng lượng.

Trong khi các nghiên cứu hiện có đã tạo ra các ontology có giá trị cho các khía cạnh khác nhau của nghiên cứu pin, sản xuất và ứng dụng, vẫn còn một khoảng trống đáng kể trong việc mô hình hóa các quy trình thử nghiệm điện chi tiết, các thông số phần cứng thử nghiệm, và độ không đảm bảo đo lường tương ứng.

Ontology được đề xuất trong bài báo này, BTO, có đóng góp độc đáo cho việc thử nghiệm pin trên toàn bộ chuỗi giá trị, từ sản xuất tế bào đơn lẻ (tế bào lăng trụ, túi mềm, hình trụ) đến đánh giá Trạng thái sức khỏe (SoH) của mô-đun và pack, đồng thời bao gồm cả kiểm soát chất lượng cho các trường hợp sử dụng vòng đời thứ hai. Cụ thể, các phép thử pin tiên tiến được xem xét là những phép thử dựa trên các phép đo chuỗi thời gian dòng điện và điện áp, bao gồm phổ trở kháng điện hóa, tự xả và các phép thử điện áp cao. BTO có khả năng mô hình hóa các yêu cầu phần cứng thử nghiệm cho phép đo các thuộc tính tế bào pin nhất định, bao gồm hiệu chuẩn điện của hệ thống thử nghiệm (phần cứng thử nghiệm và đồ gá cơ khí) và độ không đảm bảo đo lường của quá trình đo. Dựa trên tính liên kết đo lường của các phép thử điện, BTO phù hợp tối ưu để được tích hợp vào hệ sinh thái ontology pin rộng lớn hơn, cung cấp nền tảng vững chắc cho các phép thử pin độ trung thực cao.

#### **3. Câu hỏi năng lực làm bằng chứng cho các lựa chọn mô hình hóa và phạm vi**

BTO, trong trạng thái hiện tại, được dự định là một application ontology, nghĩa là một ontology thuộc về một miền nhất định (miền Pin, trong trường hợp này), với mục tiêu giải quyết các kịch bản ứng dụng cụ thể cho việc thử nghiệm pin.

Phạm vi của ontology và các lựa chọn nền tảng dẫn đến việc mô hình hóa và phát triển của nó đã được thiết lập trong bối cảnh của dự án NanoMECommons (NanoMECommons, 2021-2025), nơi các yêu cầu đã được phân tích.

Về mặt này, một phương pháp chuẩn mực trong phát triển ontology để thảo luận và trình bày các yêu cầu là việc định nghĩa và sử dụng các câu hỏi năng lực (competency questions - CQs), như đã được thảo luận ban đầu trong công trình nền tảng của Gruninger (Grüninger và Fox, 1995). Ngày nay, một số lượng đáng kể các công trình thảo luận về ontology đã đi theo cách tiếp cận này (Monfardini và cs., 2023), bao gồm các tài liệu gần đây cả bên ngoài hoặc bên trong hệ sinh thái của EMMO (Nasrabadi và cs., 2023; Del Nostro và cs., 2022, 2023).

Một cách tiếp cận gần đây (Poveda-Villalón và cs., 2022) lập luận rằng các CQ cũng nên được bổ sung bởi các đặc tả yêu cầu khác dưới dạng các phát biểu ngôn ngữ tự nhiên và các bảng biểu, do đó mang lại một phương pháp toàn diện hơn để khơi gợi các yêu cầu trong phát triển ontology. Phương pháp này, được gọi là Linked Open Terms (LOT), đã phác thảo các hoạt động cần thiết cho quy trình phát triển ontology và cung cấp các khuyến nghị, đề xuất và công cụ

để hỗ trợ các hoạt động này. LOT được phát triển dựa trên hiểu biết sâu sắc từ nhiều dự án thực tế liên quan đến cả các chuyên gia miền và các kỹ sư phần mềm. Kết quả của các dự án này đã được hợp nhất vào LOT, tạo thành một khung tích hợp cả các khía cạnh phương pháp luận và công nghệ (Poveda-Villalón và cs., 2022).

Vì vậy, quá trình phát triển BTO đã tuân thủ các thực hành sau đây:

• Trong dự án NanoMECommons, các use case đã được mô tả và thảo luận bằng ngôn ngữ tự nhiên, tạo cơ sở cho quyết định xây dựng BTO như đã được thảo luận chung giữa các đối tác học thuật và công nghiệp của dự án, mỗi bên được đại diện bởi ít nhất một trong các tác giả của công trình này.
• Các bảng metadata dưới dạng tệp Matlab và JSON mô tả một số kịch bản ứng dụng đã được cung cấp bởi một trong các đối tác công nghiệp (Keysight Technologies GmbH) như một điểm khởi đầu cho việc phát triển ontology (bộ dữ liệu (Al-Zubaidi R-Smith và cs., 2024) chứa chúng có thể được tìm thấy tại URL: https://doi.org/10.5281/zenodo.11384737, như cũng được đề cập dưới đây trong Mục 6.3).
• Một tập hợp các CQ đã được định nghĩa và trả lời; mỗi câu hỏi bao gồm một ID bằng số, văn bản câu hỏi, cách thức ontology với các thành phần của nó giải quyết câu hỏi, và câu hỏi có nằm trong phạm vi ontology hay không. Bảng 1 trình bày danh sách đầy đủ các câu hỏi năng lực. Bộ CQ đã được lựa chọn dựa trên các yêu cầu kỹ thuật của thử nghiệm pin điện trong các phòng thí nghiệm nghiên cứu công nghiệp. CQ1 liên quan đến các thông số điện thường được rút ra trong thử nghiệm pin và các đại lượng điện tương ứng trong CQ2. Việc hiệu chuẩn (CQ3) là cần thiết cho các kết quả đo chính xác và đáng tin cậy, vốn cũng liên quan đến phần cứng đo lường (CQ4) và các tham số đo lường (CQ5). Định nghĩa về chính pin, thiết bị đang thử nghiệm (DUT), thường được thực hiện trong một domain ontology cấp cao hơn (CQ6). Tuy nhiên, đồ gá cơ khí chi tiết của pin kết nối với hệ thống đo (CQ7) và độ dày thực tế của DUT (CQ8) được bao phủ. Trong khi các thông số môi trường tổng thể được bao phủ trong CQ10, tác động cụ thể của áp suất lên kết quả đo (CQ9), chẳng hạn, không được bao phủ, vì điều đó đòi hỏi các mô hình nâng cao. Tương tự, phân tích hậu xử lý và các mô hình phân loại pin (CQ11) không được bao phủ trong BTO. Nhìn chung, tập hợp 11 CQ tạo cơ sở cho thử nghiệm pin thích hợp, cho phép các đánh giá nâng cao ở bước tiếp theo, ví dụ như mô hình hóa và hậu xử lý cùng với các ontology liên kết. Dựa trên cách tiếp cận này, các phép đo SoH được cải thiện và phân loại cho các use case vòng đời thứ hai của pin có thể đạt được, ví dụ trong lĩnh vực di chuyển điện và các ứng dụng lưu trữ năng lượng.

#### **4. Liên kết với các ontology khác**

Như đã đề cập ngắn gọn trong phần Giới thiệu, BTO là một application ontology nằm trong hệ sinh thái của Elementary Multiperspective Material Ontology (EMMO) (EMMC-Consortium, 2014-2022), và do đó cung cấp một sự liên kết cố hữu với EMMO mang tính cấu trúc đối với chính ontology này. Hơn nữa, BTO sử dụng rộng rãi Characterization Methodology Ontology (CHAMEO) (Del Nostro và cs., 2022; Del Nostro và cs., 2022), một domain ontology cũng thuộc EMMO, nhằm mô tả khu vực rộng lớn hơn về đặc tính hóa vật liệu.

Do đó, một số lớp và thuộc tính của BTO có liên quan đến các lớp và thuộc tính của EMMO và CHAMEO, chủ yếu thông qua các quan hệ bao hàm (subsumption), và một số owl:Restriction được chỉ định nhằm kết nối các cá thể của các lớp BTO thông qua các thuộc tính từ CHAMEO hoặc EMMO.

BTO cũng có sự liên kết nhất định với BDO thông qua định nghĩa các quan hệ lớp con giữa một số lớp của BTO và BDO (ví dụ: lớp battery:Battery, xem Hình 7). Tương tự, BTO

---

<!-- ==================== TRANG 4 ==================== -->
### [Trang 4]

> **Bảng 1
Các câu hỏi năng lực (Competency Questions).**

#### **Các câu hỏi năng lực**

#### **ID
Câu hỏi
Cách giải quyết / Nhận xét
Trong phạm vi**

CQ1
Những đại lượng nào được đo trong thử nghiệm pin (dòng điện, điện áp, nhiệt độ, công suất, thời gian, trở kháng, điện dung, áp suất)?

Điều này có thể được xác minh thông qua sự hiện diện của các cá thể thuộc các lớp con của TraceData, cụ thể là CurrentData, VoltageData, TimeData, cũng như thuộc tính AmbientPressure của BatteryCharacterizationEnvironment.

Có

CQ2
Đại lượng đo nào được lựa chọn trong thử nghiệm pin (ví dụ: dòng điện, điện áp)?

Các cá thể thuộc các lớp con của TraceData, cụ thể là CurrentData hoặc VoltageData, được kết nối với quá trình thử nghiệm.

Có

CQ3
Thiết bị đo điện có được hiệu chuẩn không, ví dụ cho thử nghiệm màng ngăn điện áp cao, trở kháng hoặc tự xả?

Các cá thể của CalibrationForBatteryCharacterization và thuộc tính chameo:hasDateOfCalibration.

Có

CQ4
Các đặc tính của thiết bị phần cứng là gì (thông số dòng điện và điện áp)?

Các cá thể của các lớp CurrentSpecification và VoltageSpecification.

Có

CQ5
Các tham số đo lường (điện áp đặt tối đa, thời gian đặt điện áp, thời gian lấy mẫu) và độ chính xác đo lường là gì?

Các lớp con và cá thể của BatteryMeasurementParameter, cụ thể là MaxVoltage, EndTime và SamplingTime, cùng cá thể của lớp Accuracy.

Có

CQ6
Mẫu là tế bào (cell), mô-đun (module) hay pack? Đối với thử nghiệm điện áp cao, đó là tế bào màng ngăn đơn lớp hay đa lớp?

Thông tin này liên quan đến bản chất của chính pin, về nguyên tắc cần được giải quyết bởi ontology (miền) cấp cao hơn, ví dụ Battery Domain Ontology.

Không

CQ7
Pin (mẫu thử, ví dụ lớp màng ngăn) được đặt như thế nào và đồ gá cơ khí được kết nối ra sao?

Những chi tiết này được mô hình hóa thông qua các cá thể của lớp BatterySamplePreparation và các lớp kết nối của nó, cụ thể là BatteryHolder và BatteryHolderComponent, cùng các lớp con của chúng (Fixture, BatteryConnector, Cable).

Có

CQ8
Độ dày của mẫu thử (màng ngăn) là bao nhiêu?
Điều này có thể được đo lường thông qua thuộc tính emmo:Height gắn liền với một cá thể BatterySample thông qua phát biểu hasProperty.

Có

CQ9
Áp lực tác dụng lên đồ gá của lớp màng ngăn có ảnh hưởng đến kết quả không?

Áp suất được xem xét là áp suất từ môi trường xung quanh, tức là một thuộc tính của BatteryCharacterizationEnvironment. Tuy nhiên, việc đánh giá tác động của nó lên kết quả đo nằm ngoài phạm vi của ontology và sẽ đòi hỏi các quá trình toán học phức tạp trên dữ liệu đo thực tế.

Không

CQ10
Môi trường đặc tính hóa là gì (nhiệt độ, độ ẩm, ánh sáng, áp suất, không khí, tiếng ồn)?

Nhiệt độ, độ ẩm, ánh sáng và áp suất được nắm bắt thông qua các cá thể của các lớp con thuộc BatteryCharacterizationEnvironmentProperty, cụ thể là AmbientTemperature, AmbientHumidity, AmbientLight và AmbientPressure; không khí và tiếng ồn không được nắm bắt hoặc mô hình hóa trong BTO.

Có

CQ11
Phân loại mẫu sau khi hậu xử lý là gì (tốt, trung bình, kém)?

Hậu xử lý có thể được mô hình hóa thông qua các khái niệm từ CHAMEO; hiện tại không có phân loại nào về mẫu được xem xét trong BTO.

Không

cũng liên kết với EDO, thông qua việc định nghĩa các quan hệ lớp con giữa một số lớp của EDO và BTO. Ngoài ra, các cá thể trong BTO có thể được kết nối với các lớp của BDO và EDO (xem ví dụ Hình 13, nơi các cá thể cho kịch bản ứng dụng được mô tả trong Mục 6 được thể hiện; cụ thể, có một cá thể của battery:BatteryTimeSeriesDataSet và một cá thể của elchem:FormFactor).

Thông tin thêm về EMMO, CHAMEO, BDO và EDO được báo cáo trong các tiểu mục tiếp theo, trong khi mô tả chi tiết hơn về các phần tử nào từ những ontology đó được kết nối và liên kết với BTO có thể tìm thấy trong Mục 5, nơi các lớp và thuộc tính của BTO được liệt kê và thảo luận.

#### **4.1. Elementary Multiperspective Material Ontology (EMMO)**

EMMO (EMMC-Consortium, 2014-2022) là một foundational, top-level ontology, được thiết kế để đáp ứng nhu cầu về một khung tri thức có thể phản ánh các nguyên lý cốt lõi và góc nhìn tổng quát cơ bản đối với các ngành khoa học ứng dụng. Do đó, các ứng dụng của nó đặc biệt nằm trong nghiên cứu và phát triển khoa học trong các lĩnh vực như hóa học, khoa học vật liệu và kỹ thuật. Về bản chất, EMMO xây dựng

dựa trên nguyên lý phần-toàn thể (parthood) và quan hệ nhân quả (causation) như những nền tảng căn bản, trên đó một ontology bốn chiều (không-thời gian) được xây dựng. Ngoài ra, nền tảng tập trung vào khoa học cho tất cả các đối tượng thiết lập các tiêu chí rõ ràng về nhận diện (identity), được làm phong phú bởi một loạt các 'góc nhìn' (perspectives) - đây là các khung khái niệm tương thích giúp nâng cao khả năng của ontology trong việc diễn đạt các hiện tượng phức tạp.

EMMO được lưu trữ trong kho lưu trữ GitHub: https://github.com/emmo-repo/EMMO, và có thể truy cập, phân giải qua URL sau: https://w3id.org/emmo/.

#### **4.2. Characterization Methodology Ontology (CHAMEO)**

Characterization Methodology Ontology (CHAMEO) (Del Nostro và cs., 2022; Del Nostro và cs., 2022), một ontology cấp miền dựa trên EMMO, được thiết kế để thống nhất các thuật ngữ và cách tiếp cận khác nhau trong quản lý dữ liệu đặc tính hóa vật liệu. Sáng kiến này bắt nguồn từ Thỏa thuận Hội thảo CEN số 17815, với CHAMEO xây dựng nền tảng dựa trên một tập hợp các thuật ngữ chuẩn hóa và chiến lược tài liệu hóa CHADA (Characterization Data). Mục tiêu chính của nó là cung cấp một khung gắn kết nhằm mang lại

---

<!-- ==================== TRANG 5 ==================== -->
### [Trang 5]

tính linh hoạt đa góc nhìn để nắm bắt các quy trình đặc tính hóa vật liệu từ cả quan điểm thử nghiệm lẫn mô hình hóa (Del Nostro và cs., 2022). CHAMEO có thể truy cập được tại URL sau: https://w3id.org/emmo-chameo/.

#### **4.3. Battery Domain Ontology (BDO)**

Battery Domain Ontology (BDO) (Clark và cs., 2022a), một ontology cấp miền được phát triển trong dự án BIG-MAP dựa trên EMMO, nhằm mục đích chuẩn hóa và cấu trúc hóa dữ liệu liên quan đến pin. BDO có thể truy cập được tại URL sau: https://w3id.org/emmo/domain/battery/.

#### **4.4. Electrochemistry Domain Ontology (EDO)**

Electrochemistry Domain Ontology (EDO) (Clark và cs., 2022a), một ontology cấp miền dựa trên EMMO, được thiết kế để chuẩn hóa các khái niệm và dữ liệu điện hóa. EDO có thể truy cập được tại URL sau: https://w3id.org/emmo/domain/electrochemistry/.

> **Hình 1. Các lớp và thuộc tính cốt lõi của Battery Testing Ontology để mô tả quy trình thử nghiệm pin tổng thể. Các tiền tố ‘‘emmo:’’ và ‘‘chameo:’’ chỉ ra các khái niệm lần lượt từ EMMO và CHAMEO. Các hộp màu xám đại diện cho các lớp từ BTO. Các mũi tên màu đen nét liền thể hiện quan hệ lớp con (subClassOf), các mũi tên màu đen nét đứt thể hiện các ràng buộc (restrictions) thông qua các thuộc tính đối tượng (object properties), và các mũi tên màu xanh lá thể hiện các thuộc tính dữ liệu (datatype properties).**

> **Hình 2. Tác vụ hiệu chuẩn của quy trình thử nghiệm pin tổng thể. Ý nghĩa quy ước của các hộp và mũi tên tương tự như trong Hình 1.**

---

<!-- ==================== TRANG 6 ==================== -->
### [Trang 6]

materials, methods and data. It is meant to be an essential resource
for representing knowledge in the battery domain in a standardized
way, improving interoperability and advancing battery research and
development.

BDO is stored in the following GitHub repository: https://github.
com/emmo-repo/domain-battery and its modules are accessible via
the following URLs: https://w3id.org/emmo/domain/battery/battery,
https://w3id.org/emmo/domain/battery/batteryquantities.

4.4. Electrochemistry Domain Ontology (EDO)

The Electrochemistry Domain Ontology (EDO) is another domain
ontology under EMMO, covering basic terms and properties related to
electrochemical systems, materials, methods and data. Its main objec-
tive is to facilitate the modeling of linked, FAIR data and to promote
advancements in electrochemical research and innovation. Similarly to
what the BDO is for the battery domain, EDO acts as a foundational
resource for modeling knowledge in the electrochemical domain.

EDO is stored in the following GitHub repository: https://github.
com/emmo-repo/domain-electrochemistry and its modules are acces-
sible via the following URLs: https://w3id.org/emmo/domain/electroc
hemistry/electrochemistry, https://w3id.org/emmo/domain/electroch
emistry/electrochemicalquantities.

#### **5. BTO: cấu trúc ontology, các hình thức luận và các phần tử**

Phần này thảo luận về cấu trúc của BTO ontology, tập trung vào các thành phần, tổ chức phân cấp và mối quan hệ giữa chúng. BTO ontology được xây dựng dựa trên các tiêu chuẩn RDF/RDFS và OWL (W3C, 2014a,b, 2012). Trong cấu trúc này:

• Mọi thực thể ontology được mô hình hóa dưới dạng một owl:Class.
• Mọi mối quan hệ liên thực thể được mô hình hóa dưới dạng một owl:ObjectProperty.
• Mối quan hệ giữa một thực thể và một giá trị là owl:DataTypeProperty.

Tiểu mục tiếp theo áp dụng các quy ước sau:

• Các thực thể thuộc kiểu owl:Class được in đậm.
• Mô tả của mỗi lớp bao gồm các lớp con tiềm năng của nó, các ObjectProperty và DataTypeProperty của nó. Các ObjectProperty được trình bày bằng chữ in đậm và nghiêng, theo sau là nhãn lớp từ rdfs:range của chúng trong dấu ngoặc đơn, trong khi các DataTypeProperty, nếu có, được in nghiêng.
• Các thực thể không có tiền tố tường minh là những thực thể được định nghĩa hợp thức trong và thuộc về BTO; khi có tiền tố, các thực thể rõ ràng tham chiếu đến các thực thể được định nghĩa trong các ontology khác (ví dụ: chameo:, emmo:, v.v.).

Trong văn bản, thuật ngữ 'thuộc tính' (property) được sử dụng theo cách phân biệt:

• Trong ngữ cảnh của các phần tử OWL (ObjectProperty, DataTypeProperty), nó được viết theo kiểu lạc đà (camel-case).
• Khi đề cập đến một thuộc tính RDF nói chung, nó ở dạng phông chữ bình thường.

• Khi 'thuộc tính' biểu thị một đặc trưng hoặc đặc điểm bên trong ontology, có thể đủ điều kiện là một thực thể hoặc lớp (như một thuộc tính của phần cứng), nó được đặt trong dấu ngoặc kép khi không đề cập đến một tên lớp hoặc nhãn cụ thể. Nếu nó gắn liền với một tên hoặc nhãn cụ thể của một lớp, tham chiếu cụ thể sẽ được sử dụng thay thế vì mục đích rõ ràng.

#### **5.1. Các lớp và thuộc tính**

Mô tả chi tiết về ontology được cung cấp như sau. Để xem tóm tắt về các lớp và thuộc tính của BTO, xem Hình 12, nơi các góc nhìn phân loại tương ứng được hiển thị.

#### **5.1.1. BatteryCharacterizationMethod**

Đây là một trong những khái niệm quan trọng nhất trong BTO. Nó mô tả quy trình tổng thể của thử nghiệm pin, được biểu diễn như một phương pháp đặc tính hóa, và do đó nó có thể bao gồm các bước hoặc tác vụ khác nhau (hiệu chuẩn, chuẩn bị mẫu, quy trình đo). Nó được định nghĩa là một lớp con của chameo:CharacterizationMethod. Các cá thể của lớp này có thể được kết nối với các cá thể của BatteryMeasurementProcess, BatterySamplePreparation và CalibrationForBatteryMeasurement, thông qua thuộc tính emmo:hasTask; thuộc tính emmo:hasNext được sử dụng để thiết lập thứ tự thời gian giữa các tác vụ: việc hiệu chuẩn và chuẩn bị mẫu, nếu có, phải diễn ra trước phép đo thực tế. Hình 1 thể hiện các lớp và thuộc tính cốt lõi của Battery Testing Ontology để mô tả quy trình thử nghiệm pin tổng thể. Hình 2, 3 và 4 lần lượt mô tả các tác vụ hiệu chuẩn, chuẩn bị mẫu và quy trình đo; mô tả tương ứng của chúng được báo cáo dưới đây.

#### **5.1.2. CalibrationForBatteryCharacterization**

Lớp này đại diện cho quá trình hiệu chuẩn phần cứng đặc tính hóa pin liên quan đến nguồn điện áp, mang lại dữ liệu điện áp tham chiếu làm đầu ra. Các cá thể của lớp này, được định nghĩa là một lớp con của chameo:CalibrationMeasurementProcess, do đó có thể được kết nối thông qua emmo:hasTemporaryParticipant với các cá thể của BatteryCharacterizationHardware (lớp con của chameo:CharacterisationInstrument) và của VoltageSource (lớp con của chameo:ReferenceSample). Đầu ra của quá trình này là các cá thể của VoltageData, được kết nối qua emmo:hasOutput; VoltageData là một lớp con của TraceData, bản thân TraceData là một lớp con của chameo:RawData, và lớp này lại là lớp con của chameo:CharacterisationData. Hình 2 thể hiện các lớp và thuộc tính liên quan từ BTO, CHAMEO và EMMO.

#### **5.1.3. BatterySamplePreparation**

Đây là tác vụ chuẩn bị một mẫu pin để thử nghiệm, như đã nêu trước đây là một bước trong phương pháp đặc tính hóa pin tổng thể. Trong bước này, mẫu pin chưa chuẩn bị hoặc 'thô' (raw) là đầu vào, và mẫu pin đã chuẩn bị là đầu ra. Thiết bị giữ mẫu tham gia tạm thời vào quá trình này. Tác vụ này cũng liên quan đến một bộ giữ pin (thường được tạo thành từ đầu nối pin và cáp). Khái niệm chính được định nghĩa là một lớp con của chameo:SamplePreparation, các cá thể của nó có thể được kết nối với các cá thể của một BatteryHolder (hoặc ví dụ lớp con Fixture của nó), vốn là lớp con của chameo:Holder, thông qua emmo:hasTemporaryParticipant; các thành phần của một BatteryHolder là BatteryConnector và Cable, mỗi thành phần là một lớp con của emmo:Component. Mẫu được thử nghiệm được mô hình hóa dưới dạng một BatterySample, lớp con của chameo:Sample với hai lớp con là RawBatterySample (lớp con của chameo:RawSample) và PreparedBatterySample (lớp con của chameo:PreparedSample), đại diện cho hai trạng thái của nó lần lượt là đầu vào và đầu ra của quá trình. Thông qua emmo:hasInput và emmo:hasOutput, các cá thể của BatterySamplePreparation được kết nối với các trạng thái tương ứng của mẫu pin, các trạng thái này cần diễn ra theo một chuỗi thời gian mà phiên bản đã chuẩn bị của mẫu xuất hiện sau phiên bản thô của nó: điều này được chỉ định thông qua thuộc tính emmo:hasNext giữa các cá thể mẫu pin thô và đã chuẩn bị. Hình 3 thể hiện các lớp và thuộc tính liên quan.

#### **5.1.4. BatteryMeasurementProcess**

Bước đo lường trong phương pháp đặc tính hóa pin. Bước này bao gồm một số thành phần chính: phần cứng đặc tính hóa, môi trường, mẫu pin, một số tham số cấu hình, mức độ chính xác, vị trí đo và người vận hành. Đầu ra của bước này là dữ liệu vết đo (trace data). Nó được định nghĩa là một lớp con của chameo:CharacterizationMeasurementProcess và là một lớp tương đương của BatteryMeasurement từ Battery Domain Ontology. Do đó, một cá thể của BatteryMeasurementProcess có thể được kết nối với một cá thể của

---

<!-- ==================== TRANG 7 ==================== -->
### [Trang 7]

> **Hình 3. Các lớp và thuộc tính liên quan đến quá trình chuẩn bị mẫu pin. Ý nghĩa quy ước của các hộp và mũi tên tương tự như trong Hình 1.**

> **Hình 4. Quá trình đo pin. Tiền tố ‘‘battery:’’ chỉ ra các khái niệm từ BDO. Ý nghĩa quy ước của các hộp và mũi tên tương tự như trong Hình 1.**

---

<!-- ==================== TRANG 8 ==================== -->
### [Trang 8]

BatteryCharacterizationHardware (thông qua emmo:hasTemporaryParticipant), BatteryCharacterizationEnvironment (thông qua chameo:hasCharacterisationEnvironment), BatterySample (thông qua chameo:hasMeasurementSample), BatteryMeasurementParameter (thông qua chameo:hasMeasurementParameter), chameo:Accuracy (thông qua chameo:hasAccuracy), chameo:Lab (thông qua chameo:hasLab), và chameo:Operator (thông qua chameo:hasOperator). Các lớp con của BatteryMeasurementParameter bao gồm SamplingTime, MaxVoltage, và EndTime, tất cả đều kết nối với các giá trị số và đơn vị đo tương ứng. Đầu ra của quá trình đo được biểu diễn thông qua các cá thể của TraceData (và các lớp con của nó: CurrentData, VoltageData, TimeData), được kết nối qua emmo:hasOutput. Hình 4 thể hiện các lớp và thuộc tính liên quan.

#### **5.1.5. BatteryCharacterizationEnvironment**

Môi trường nơi quá trình đặc tính hóa pin được thực hiện. Nó được định nghĩa là một lớp con của chameo:CharacterisationEnvironment. Một cá thể của lớp này có thể có các thuộc tính khác nhau, bao gồm áp suất, nhiệt độ, độ ẩm và ánh sáng. Các thuộc tính này lần lượt được biểu diễn qua AmbientPressure, AmbientTemperature, AmbientHumidity và AmbientLight, mỗi lớp là một lớp con của BatteryCharacterizationEnvironmentProperty, bản thân lớp này là lớp con của chameo:CharacterisationEnvironmentProperty. Mỗi thuộc tính được kết nối với một lớp đại diện cho đơn vị đo tương ứng, tức là AmbientPressureUnit, AmbientTemperatureUnit, AmbientHumidityUnit và AmbientLightUnit, tất cả đều là lớp con của BatteryCharacterizationEnvironmentMeasurementUnit, lớp này lại là lớp con của emmo:MeasurementUnit. Hình 5 thể hiện các lớp và thuộc tính liên quan.

#### **5.1.6. BatteryCharacterizationHardware**

Phần cứng được sử dụng để thử nghiệm (các) mẫu pin. Nó được mô hình hóa dưới dạng một lớp con của chameo:CharacterisationInstrument, và sở hữu một số thông số kỹ thuật và chi tiết, được mô hình hóa dưới dạng các lớp con của BatteryCharacterizationHardwareSpecification (được định nghĩa là lớp con của chameo:HardwareSpecification), bao gồm CurrentSpecification, VoltageSpecification, HardwareManufacturer (lớp con của emmo:Manufacturer), HardwareModel và HardwareType, mà nó được kết nối thông qua các thuộc tính hasCurrentSpecification, hasVoltageSpecification, hasHardwareManufacturer, hasHardwareModel và hasHardwareType tương ứng; tất cả các thuộc tính này được định nghĩa là thuộc tính con của hasBatteryCharacterizationHardwareSpecification, bản thân nó là thuộc tính con của chameo:hasHardwareSpecification. Hình 6 thể hiện các lớp và thuộc tính liên quan.

#### **5.1.7. BatterySample**

Mẫu pin được sử dụng trong quy trình thử nghiệm. Nó được định nghĩa là một lớp con của chameo:Sample và của battery:Battery từ BDO, và có thể sở hữu các thuộc tính khác nhau, trong đó có ngày sản xuất (biểu diễn qua BatteryProductionDate), số part number (biểu diễn qua BatteryPartNumber), và nhà sản xuất (biểu diễn qua bto:BatteryManufacturer, một lớp con của emmo:Manufacturer); các cá thể của các thuộc tính này được kết nối với một cá thể của BatterySample thông qua các thuộc tính hasProductionDate, hasPartNumber, hasManufacturer tương ứng. Hơn nữa, một mẫu pin có thể có các phép đo liên quan về chiều rộng, chiều dài và chiều cao, được biểu diễn lần lượt qua emmo:Width, emmo:Length và emmo:Height, mỗi thuộc tính đều có đơn vị đo riêng, tất cả đều được mô hình hóa qua emmo:LengthUnit. Hình 7 thể hiện các lớp và thuộc tính liên quan.

#### **5.2. Sự tuân thủ của BTO đối với các nguyên tắc FAIR**

BTO ontology hoàn toàn tuân thủ các nguyên tắc FAIR, vốn là những khuyến nghị yêu cầu một ontology phải có các đặc tính sau: Tìm kiếm được (Findable), Truy cập được (Accessible), Tương tác được (Interoperable) và Tái sử dụng được (Reusable) (Wilkinson và cs., 2016). Cụ thể:

• Findable (Tìm kiếm được): URI của BTO có thể được phân giải (http://emmo.info/emmo/application/bto); ontology cũng có thể được truy cập thông qua các URL cố định (http://purl.org/bto, http://purl.org/battery-testing-ontology). Tiền tố, namespace và version IRI của nó được chỉ định trong ontology và được liệt kê trong kho tiền tố prefix.cc (Galway, 2022). Ontology và kho lưu trữ công khai của nó đã được chú giải với siêu dữ liệu chuẩn, tạo điều kiện thuận lợi cho việc khám phá ontology. Các quy ước tuân thủ EMMO cho siêu dữ liệu liên quan đến tác giả của BTO, người đóng góp, giấy phép, tiêu đề, mô tả và các ontology liên kết đã được tuân thủ.
• Accessible (Truy cập được): Giao thức HTTP chuẩn, mở có thể được sử dụng để truy xuất siêu dữ liệu của BTO qua URI hoặc các URL cố định của nó. Như được trình bày chi tiết trong Mục 6.3, nó cũng có thể truy cập công khai trên GitHub tại: https://github.com/emmo-repo/battery-testing-ontology.
• Interoperable (Tương tác được): BTO được phát triển bằng cách sử dụng các hình thức luận của Web Ngữ nghĩa gồm RDF (W3C, 2014a), RDFS (W3C, 2014b), và OWL (W3C, 2012), như chi tiết trong Mục 6.3. Nó sử dụng các từ vựng khác tuân thủ nguyên tắc FAIR (ví dụ: Dublin Core Metadata Initiative Terms (DCMI, 2020), VANN (Davis, 2005), v.v.). BTO được liên kết với nhiều ontology, bao gồm cả EMMO cấp cao, nhập khẩu và tái sử dụng các khái niệm và từ vựng của chúng như được mô tả trong Mục 4.
• Reusable (Tái sử dụng được): Tài liệu của ontology có sẵn trên GitHub ở định dạng HTML. Nó bao gồm tất cả các siêu dữ liệu được khuyến nghị (tiền tố namespace, ngày tạo, người đóng góp, thông tin phiên bản, v.v.), một số siêu dữ liệu tùy chọn và một số siêu dữ liệu nguồn gốc (provenance). Tất cả các lớp đều có nhãn (skos:prefLabel) và các diễn giải tương ứng (rdfs:comment). Giấy phép của BTO cũng được chỉ định và có thể phân giải được. Là một application ontology thuộc EMMO, BTO liên kết với các ontology được chú giải tương tự, như được trình bày chi tiết trong Mục 4. Do hoàn toàn tuân thủ các nguyên tắc này, BTO sẵn sàng để tái sử dụng cho nhiều mục đích khác nhau.

Sự tuân thủ nêu trên của BTO đối với các nguyên tắc FAIR đã được xác minh thông qua công cụ trực tuyến FOOPS! (Garijo và cs., 2021), đạt điểm số hoàn hảo 100%, như cũng được thể hiện trong Hình 8.

#### **6. Triển khai và các kịch bản ứng dụng**

#### **6.1. Kịch bản ứng dụng: thử nghiệm điện áp cao**

Phép thử điện áp cao của màng ngăn được sử dụng trong sản xuất tế bào như một bước kiểm soát chất lượng của tế bào pin khô, trước khi các tế bào được châm chất điện phân. Các quy trình châm chất điện phân và kích hoạt điện (forming) sau đó của tế bào tiêu tốn chi phí đặc biệt cao do giá thành vật liệu đắt đỏ và thời gian xử lý kéo dài. Do đó, việc thực hiện các phép thử chất lượng trên chồng tế bào khô theo cách nhanh chóng, chính xác và không phá hủy là rất quan trọng để phát hiện sớm lỗi, dẫn đến việc tiết kiệm chi phí đáng kể. Màng ngăn (separator), một màng polyme đôi khi được phủ các chất gốm, tạo điều kiện thuận lợi cho việc vận chuyển ion lithium đồng thời ngăn ngừa đoản mạch giữa cực dương và cực âm. Vì vậy, màng ngăn có ý nghĩa sống còn đối với sự hoạt động chính xác của tế bào pin, và bất kỳ khuyết tật nào cũng có thể gây ra các điểm nóng cục bộ, có khả năng dẫn đến thoát nhiệt (thermal runaway). Do đó, việc kiểm soát chất lượng nghiêm ngặt để phát hiện khuyết tật và đảm bảo hiệu suất cách điện thích hợp của màng ngăn là điều cần thiết, ảnh hưởng lớn đến chi phí, tuổi thọ sử dụng và độ an toàn của tế bào (Moradpour và cs., 2023a).

Như một kịch bản ứng dụng, một phép thử điện áp cao đã được tiến hành để đánh giá hiệu suất cách điện của lớp màng ngăn

---

<!-- ==================== TRANG 9 ==================== -->
### [Trang 9]

> **Hình 5. Các lớp và thuộc tính được sử dụng để biểu diễn môi trường đặc tính hóa cho thử nghiệm pin.**

trong tế bào túi khô (dry pouch cell). Thử nghiệm điện áp cao được áp dụng giữa cực dương và cực âm của tế bào pin khô, sử dụng thiết bị đo điện trở cao / nguồn đo chính xác (Keysight B2985A). Một điện áp thử nghiệm được đặt vào trong một khoảng thời gian xác định, và dòng rò chạy qua lớp màng ngăn được đo lường chính xác. Dòng rò này phản ánh trực tiếp chất lượng cách điện của màng ngăn; bất kỳ sự gia tăng dòng điện nào đều chỉ ra sự hiện diện của các khuyết tật, lỗ kim hoặc sự suy giảm chất lượng cách điện.

#### **6.2. Đánh giá thông qua các câu hỏi năng lực**

Để đánh giá tính hữu dụng và tính biểu đạt của BTO, một kịch bản thử nghiệm đã được mô hình hóa và đưa vào ontology dưới dạng các cá thể (individuals). Sau đó, một loạt các truy vấn SPARQL đã được xây dựng và thực thi đối với triplestore lưu trữ BTO (sử dụng StarDog với mức suy luận 'SL') để trả lời các câu hỏi năng lực đã xác định.

Hình 9 hiển thị một truy vấn để truy xuất các thuộc tính của môi trường đặc tính hóa pin cho phép thử này, trả lời cho CQ10.

Hình 10 hiển thị một truy vấn để truy xuất các thuộc tính của mẫu pin, cụ thể là kích thước và độ dày màng ngăn, trả lời cho CQ8.

thử nghiệm, trong khi chiều dài và chiều rộng của mẫu là phù hợp để sử dụng đồ gá cơ khí thích hợp.

Hình 11 hiển thị một truy vấn để truy xuất các thuộc tính của phần cứng đặc tính hóa (máy đo B2985A), bao gồm các thông số điện áp và dòng điện, cũng như ngày hiệu chuẩn, trả lời cho CQ4 và một phần CQ3.

#### **6.3. Tính khả dụng của ontology và các thông số kỹ thuật**

BTO đã được tạo ra bằng cách sử dụng các hình thức luận của RDF (W3C, 2014a), RDFS (W3C, 2014b) và OWL (W3C, 2012). Phiên bản chính thức của BTO được cung cấp tại kho lưu trữ GitHub của EMMO: https://github.com/emmo-repo/battery-testing-ontology. Các cá thể mô tả kịch bản thử nghiệm được lưu trữ trong tệp riêng và có sẵn công khai tại Zenodo (Al-Zubaidi R-Smith và cs., 2024, https://doi.org/10.5281/zenodo.11384737). Để hỗ trợ trực quan hóa, tài liệu WebVOWL tương tác cũng được cung cấp cùng với ontology.

---

<!-- ==================== TRANG 10 ==================== -->
### [Trang 10]

> **Hình 6. Các lớp và thuộc tính được sử dụng để biểu diễn phần cứng đặc tính hóa cho thử nghiệm pin.**

> **Hình 7. Biểu diễn của một mẫu pin.**

#### **7. Thảo luận**

Nghiên cứu này nằm trong bối cảnh chung của các cách tiếp cận số hóa hỗ trợ việc hiện thực hóa các nguyên tắc dữ liệu FAIR trong lĩnh vực khoa học và kỹ thuật vật liệu (MSE) (xem ví dụ Bayerlein và cs. (2022)).

Như đã được thảo luận bởi Nasrabadi và cs. (2023), một lượng lớn dữ liệu

được tạo ra ví dụ như trong các phòng thí nghiệm thử nghiệm vật liệu không đáp ứng các nguyên tắc FAIR,

và do đó các cơ hội phát triển sản phẩm dựa trên dữ liệu không thể được phát huy đầy đủ.

Tương tự, Pelkie và Pozzo (2023) lập luận rằng

‘‘nếu các thực hành quản lý dữ liệu của chúng ta không theo kịp tiến bộ trong tự động hóa,

cuộc cách mạng này đe dọa sẽ nhấn chìm chúng ta trong dữ liệu không thể sử dụng được’’.

---

<!-- ==================== TRANG 11 ==================== -->
### [Trang 11]

> **Hình 8. Kết quả từ các công cụ OOPS! (https://oops.linkeddata.es/index.jsp) và FOOPS! (https://foops.linkeddata.es/FAIR_validator.html).**

> **Hình 9. Truy vấn bằng ngôn ngữ SPARQL, được thực thi với chế độ suy luận đang bật, nhằm truy xuất các thuộc tính của môi trường đặc tính hóa pin cho một thí nghiệm thử nghiệm pin. Truy vấn được thực hiện trong môi trường StarDog Studio đối với triplestore StarDog 7+ nơi lưu trữ schema và các cá thể của BTO, thiết lập mức suy luận ‘‘SL’’. Truy vấn được hiển thị ở phần trên cùng của hình, trong khi kết quả của nó được hiển thị ở phần dưới cùng.**

Mặt khác, trong khi các công cụ và phương pháp dựa trên công nghệ web ngữ nghĩa mang lại một cách tiếp cận đầy hứa hẹn để vượt qua các vấn đề quản lý dữ liệu và số hóa, lĩnh vực khoa học và kỹ thuật vật liệu cho đến gần đây vẫn thiếu các khung ontology phù hợp.

Nasrabadi và cs. (2023) cũng như Bayerlein và cs. (2024) thảo luận về sự đa dạng của lĩnh vực này và phạm vi rộng lớn các quan điểm chuyên ngành như một thách thức đáng kể. Mặc dù lĩnh vực MSE đã bắt đầu áp dụng các hệ thống Top-Level Ontologies (TLO) và Middle-Level Ontologies (MSO) (De Baas và cs., 2023), chẳng hạn như EMMO, để cải thiện việc tích hợp nhiều chuyên ngành, các vấn đề về thuật ngữ và việc thiếu các từ vựng được thống nhất rộng rãi hoặc được chuẩn hóa vẫn tồn tại. Công trình được trình bày ở đây rất phù hợp với Mutz và cs. (2023b), ở chỗ nó đặt các siêu dữ liệu hiện có vào một khung ontology như một phương tiện để cung cấp khả năng khái niệm hóa và 'ý nghĩa' tốt hơn cho các thuật ngữ, vượt ra ngoài việc chỉ sử dụng một số 'tên gọi' hoặc nhãn nhất định. Do đó, phù hợp với Nasrabadi và cs. (2023), BTO có khả năng cung cấp ‘‘kết quả thử nghiệm được biểu diễn dưới dạng kỹ thuật số và mang tính biểu đạt cao’’, tức là dựa trên các ontology chung và thể hiện các giao thức cũng như tiêu chuẩn thử nghiệm nhất định. BTO do đó sẽ đóng góp vào việc giúp các kỹ sư vật liệu tiếp cận dễ dàng hơn với dữ liệu liên quan, và từ đó hướng tới thiết kế sản phẩm kỹ thuật số.

Về phương diện này, như được khám phá trong công trình hiện tại, BTO tạo ra một đóng góp khác biệt cho thử nghiệm pin trong toàn bộ chuỗi giá trị. Nó bao trùm từ sản xuất các tế bào đơn lẻ, bao gồm các loại lăng trụ, túi mềm và hình trụ, đến đánh giá Trạng thái Sức khỏe (SoH) của các mô-đun và pack pin, cũng như kết hợp kiểm soát chất lượng cho các ứng dụng vòng đời thứ hai. BTO tập trung vào các phương pháp thử nghiệm pin tiên tiến sử dụng dữ liệu chuỗi thời gian dòng điện và điện áp, chẳng hạn như phổ trở kháng điện hóa, các phép thử tự xả và các phép thử điện áp cao. Nó mô hình hóa hiệu quả các yêu cầu đối với phần cứng thử nghiệm cần thiết để đo các thuộc tính cụ thể của tế bào pin, giải quyết các khía cạnh như hiệu chuẩn điện của các hệ thống thử nghiệm (bao gồm phần cứng và đồ gá cơ khí) và độ không đảm bảo trong các phép đo do các yếu tố đo lường học. Với sự nhấn mạnh vào tính liên kết đo lường cho các phép thử điện, BTO rất phù hợp để tích hợp vào hệ sinh thái ontology pin rộng lớn hơn, cung cấp một khung đáng tin cậy để tiến hành thử nghiệm pin có độ chính xác cao.

Đối với ứng dụng cụ thể của thí nghiệm điện áp cao, BTO đã được sử dụng để truy xuất môi trường đặc tính hóa pin, đặc biệt là nhiệt độ và độ ẩm để thử nghiệm độ cách điện của lớp màng ngăn trong một tế bào LiB đơn lẻ (Hình 9). Ngoài ra, các thuộc tính mẫu pin cũng được truy xuất, đặc biệt là kích thước mẫu vốn

---

<!-- ==================== TRANG 12 ==================== -->
### [Trang 12]

> **Hình 10. Truy vấn bằng ngôn ngữ SPARQL, được thực thi với chế độ suy luận đang bật, nhằm truy xuất các thuộc tính của mẫu pin cho một thí nghiệm thử nghiệm pin. Truy vấn được thực hiện trong môi trường StarDog Studio đối với triplestore StarDog 7+ nơi lưu trữ schema và các cá thể của BTO, thiết lập mức suy luận ‘‘SL’’. Truy vấn được hiển thị ở phần trên cùng của hình, trong khi kết quả của nó được hiển thị ở phần dưới cùng.**

> **Hình 11. Truy vấn bằng ngôn ngữ SPARQL, được thực thi với chế độ suy luận đang bật, nhằm truy xuất các thuộc tính của phần cứng đặc tính hóa cho một thí nghiệm thử nghiệm pin. Truy vấn được thực hiện trong môi trường StarDog Studio đối với triplestore StarDog 7+ nơi lưu trữ schema và các cá thể của BTO, thiết lập mức suy luận ‘‘SL’’. Truy vấn được hiển thị ở phần trên cùng của hình, trong khi kết quả của nó được hiển thị ở phần dưới cùng.**

rất thích hợp để xác định các khuyết tật trong các chồng tế bào khô dưới ứng suất điện áp

(Hình 10). Các thông số kỹ thuật phần cứng, ví dụ như số model của máy đo

và các thông số điện áp tương ứng là rất quan trọng để

tiến hành phép thử, đặc biệt là dải điện áp tối đa

và thông số dòng điện tối thiểu (Hình 11). Tập hợp thông tin này

hỗ trợ các phòng thí nghiệm nghiên cứu công nghiệp trong việc lập kế hoạch và thực hiện các phép thử

nghiệm pin điện, nhờ đó nâng cao hiệu quả thử nghiệm và giảm thiểu các hỏng hóc thực nghiệm tiềm ẩn cũng như thời gian ngừng hoạt động của thiết bị phòng lab.

#### **8. Kết luận**

Công trình này đã trình bày chi tiết về Battery Testing Ontology (BTO), việc ra đời của nó mang lại một giải pháp đầy hứa hẹn bằng cách cung cấp một khung ngữ nghĩa chuẩn hóa,

---

<!-- ==================== TRANG 13 ==================== -->
### [Trang 13]

> **Hình 12. Tóm tắt các lớp, thuộc tính đối tượng (object properties) và thuộc tính dữ liệu (datatype properties) của BTO. Trong các góc nhìn thuộc tính đối tượng và dữ liệu, các mũi tên màu xanh lam và màu vàng lần lượt chỉ ra miền xác định (domain) và miền giá trị (range) của mỗi thuộc tính.**

---

<!-- ==================== TRANG 14 ==================== -->
### [Trang 14]

> **Hình 13. Khởi tạo cá thể (instantiation) của một số lớp và thuộc tính ontology cho kịch bản thử nghiệm điện áp cao. Các hộp màu xám đại diện cho các cá thể từ BTO. Các hình elip màu xanh lam đại diện cho các cá thể từ EMMO, CHAMEO, BDO và EDO. Các mũi tên màu đen nét liền thể hiện các thuộc tính đối tượng (object properties), và các mũi tên màu xanh lá thể hiện các thuộc tính dữ liệu (datatype properties).**

---

<!-- ==================== TRANG 15 ==================== -->
### [Trang 15]

toàn diện cho việc biểu diễn tri thức trong thử nghiệm pin và kiểm soát chất lượng pin. Bằng cách mô hình hóa các yêu cầu phần cứng thử nghiệm, quy trình hiệu chuẩn và các đặc tính của mẫu pin, BTO cho phép các phòng thí nghiệm nghiên cứu công nghiệp tối ưu hóa chiến lược thử nghiệm và nâng cao hiệu quả tổng thể.

Đồng thời, sự ra đời của BTO đã mở đường cho một khung ontology có thể được mở rộng và tích hợp thêm vào các nỗ lực tiêu chuẩn hóa và chuyển đổi số rộng lớn hơn trong ngành công nghiệp pin, chẳng hạn như hộ chiếu pin châu Âu và các hệ thống quản lý dữ liệu pin theo nguyên tắc FAIR. Các công việc tương lai sẽ tập trung vào việc mở rộng BTO để bao gồm các quy trình thử nghiệm cơ học và nhiệt bổ sung, tích hợp các mô hình phân loại tế bào nâng cao và hỗ trợ các kỹ thuật học máy để dự đoán hiệu năng pin.

#### **Tuyên bố đóng góp của tác giả theo CRediT**

Pierluigi Del Nostro: Viết – rà soát & chỉnh sửa, Trực quan hóa, Xác thực, Phương pháp luận, Điều tra, Khái niệm hóa. Gerhard Goldbeck: Khái niệm hóa, Phương pháp luận, Quản lý dự án, Giám sát. Ferry Kienberger: Khái niệm hóa, Phương pháp luận, Quản lý dự án, Giám sát, Viết – rà soát & chỉnh sửa. Manuel Moertelmaier: Điều tra, Nguồn lực, Quản lý dữ liệu. Andrea Pozzi: Khái niệm hóa, Phần mềm, Xác thực. Nawfal Al-Zubaidi-R-Smith: Điều tra, Nguồn lực, Quản lý dữ liệu. Daniele Toti: Khái niệm hóa, Phương pháp luận, Phần mềm, Xác thực, Viết – bản thảo gốc, Viết – rà soát & chỉnh sửa, Giám sát.

#### **Tuyên bố về quyền lợi cạnh tranh**

Các tác giả tuyên bố rằng họ không có bất kỳ lợi ích tài chính cạnh tranh hoặc mối quan hệ cá nhân nào được biết đến có thể ảnh hưởng đến công trình nghiên cứu được báo cáo trong bài báo này.

#### **Lời cảm ơn**

Công trình này được hỗ trợ bởi Chương trình Nghiên cứu và Đổi mới Horizon 2020 của Liên minh Châu Âu theo thỏa thuận tài trợ số 952869 (NanoMECommons).

#### **Tính khả dụng của dữ liệu**

Ontology và các cá thể của nó cho các kịch bản mẫu có sẵn công khai tại kho lưu trữ GitHub và Zenodo (https://doi.org/10.5281/zenodo.11384737).

#### **Tài liệu tham khảo (References)**

Al-Zubaidi R-Smith, N., Moradpour, A., Kienberger, F., 2024. Sample data for the BTO

manuscript. http://dx.doi.org/10.5281/zenodo.11384737, Dataset.
Ayerbe, E., Berecibar, M., Clark, S., Franco, A.A., Ruhland, J., 2022. Digitalization of

battery manufacturing: current status, challenges, and opportunities. Adv. Energy
Mater. 12 (17), 2102696.

Bayerlein, B., Hanke, T., Muth, T., Riedel, J., Schilling, M., Schweizer, C., Skrotzki, B.,

Todor, A., Moreno Torres, B., Unger, J.F., Völker, C., Olbricht, J., 2022. A per-
spective on digital knowledge representation in materials science and engineering.
Adv. Eng. Mater. 24 (6), 2101176. http://dx.doi.org/10.1002/adem.202101176.
Bayerlein, B., Schilling, M., Birkholz, H., Jung, M., Waitelonis, J., Mädler, L., Sack, H.,

2024. PMD core ontology: Achieving semantic interoperability in materials science.
Mater. Des. (ISSN: 0264-1275) 237, 112603. http://dx.doi.org/10.1016/j.matdes.
2023.112603.
Clark, S., Andersen, C.W., Flores, E., Bleken, F.L.n., Friis, J., 2022a. (Digital pre-

sentation) a battery interface ontology for data interoperability and semantic
knowledge representation. In: Electrochemical Society Meeting Abstracts 242. (7),
The Electrochemical Society, Inc., p. 2582.
Clark, S., Bleken, F.L., Stier, S., Flores, E., Andersen, C.W., Marcinek, M., Szczesna-

Chrzan, A., Gaberscek, M., Palacin, M.R., Uhrin, M., et al., 2022b. Toward a unified
description of battery data. Adv. Energy Mater. 12 (17), 2102702.
Davis, I., 2005. VANN: A vocabulary for annotating vocabulary descriptions. http:

//purl.org/vocab/vann/.
De Baas, A., Nostro, P.D., Friis, J., Ghedini, E., Goldbeck, G., Paponetti, I.M., Pozzi, A.,

Sarkar, A., Yang, L., Zaccarini, F.A., Toti, D., 2023. Review and alignment of
domain-level ontologies for materials science. IEEE Access 11, 120372–120401.
http://dx.doi.org/10.1109/ACCESS.2023.3327725.
Del Nostro, P., Goldbeck, G., Pozzi, A., Toti, D., 2023. Modeling experts, knowledge

providers and expertise in materials modeling:MAEO as an application ontology
of emmo’s ecosystem. Appl. Ontol. 18 (2), 99–118. http://dx.doi.org/10.3233/AO-
230024.
Del Nostro, P., Goldbeck, G., Toti, D., 2022. CHAMEO: An ontology for the harmoni-

sation of materials characterisation methodologies. Appl. Ontol. 17 (3), 401–421.
http://dx.doi.org/10.3233/AO-220271.
Del Nostro, P., Goldbeck, G., Toti, D., 2022. The CHAMEO ontology: Exploiting EMMO’s

multiperspective versatility for capturing materials characterization procedures.
In: Proceedings of the 12th International Workshop on Formal Ontologies Meet
Industry (FOMI 2022). In: CEUR Workshop Proceedings, 3240, CEUR-WS.org.
Dublin Core Metadata Initiative (DCMI), 2020. DCMI metadata terms. http://purl.org/

dc/terms/.
EMMC-Consortium, 2014-2022. The European materials modeling ontology. https://

emmc.info/emmo-info/.
Galway, D., 2022. Namespace lookup for RDF developers. http://prefix.cc.
Garijo, D., Corcho, O., Poveda-Villalón, M., 2021. FOOPS!: An ontology pitfall scanner

for the FAIR principles. In: International Semantic Web Conference (ISWC) 2021:
Posters, Demos, and Industry Tracks. In: CEUR Workshop Proceedings, vol. 2980,
CEUR-WS.org.
Goldbeck, G., Toti, D., 2021. MAEO: An ontology for modeling agents, experts

and expertise within an open online materials modeling MarketPlace. In: CEUR
Workshop Proceedings. vol. 2969, pp. 253–263.
Grüninger, M., Fox, M., 1995. Methodology for the design and evaluation of ontologies.

In: Proceedings of the Workshop on Basic Ontological Issues in Knowledge Sharing,
Held in Conjunction with IJCAI-95.
Hamouni, A.E., Giustozzi, F., Samet, A., Ayadi, A., Arbaoui, S., Mesbahi, T., 2023.

OntoSoC: An ontology-based approach to battery pack SoC estimation. Procedia
Comput. Sci. 225, 2254–2263.
He, F., Wang, D., Sun, Y., 2023. Ontology integration for building systems and energy

storage systems. In: Proceedings of the 10th ACM International Conference on
Systems for Energy-Efficient Buildings, Cities, and Transportation. pp. 212–215.
Hoffmann, L., Kasper, M., Kahn, M., Gramse, G., Ventura Silva, G., Herrmann, C.,

Kurrat, M., Kienberger, F., 2021. High-potential test for quality control of separator
defects in battery cell production. Batteries (ISSN: 2313-0105) 7 (4), http://dx.doi.
org/10.3390/batteries7040064.
Ismail, M., Fareedi, A.A., Nazir, H., 2024. Battalogy: Empowering battery data man-

agement through ontology-driven knowledge graph. In: 3rd International Workshop
on Knowledge Graph Generation from Text (TEXT2KG), Extended Semantic Web
Conference. ESWC.
Leithoff, R., Fröhlich, A., Masuch, S., Ventura Silva, G., Dröder, K., 2022. Process-

product interdependencies in lamination of electrodes and separators for lithium-
ion batteries. Energies (ISSN: 1996-1073) 15 (7), http://dx.doi.org/10.3390/
en15072670.
Monfardini, G.K.Q., Salamon, J.S., Barcellos, M.P., 2023. Use of competency questions

in ontology engineering: A survey. In: Conceptual Modeling. Springer Nature
Switzerland, pp. 45–64. http://dx.doi.org/10.1007/978-3-031-47262-6_3.
Moradpour, A., Kasper, M., Kienberger, F., 2023a. Quantitative cell classification

based on calibrated impedance spectroscopy and metrological uncertainty. Batter.
Supercaps 6, http://dx.doi.org/10.1002/batt.202300155.
Moradpour, A., Kasper, M., Moertelmaier, M., Al-Zubaidi R-Smith, N., Kienberger, F.,

2023b. Hierarchical representation of measurement data, metrological uncertainty
and metadata for calibrated battery tests. Batter. Supercaps 7, http://dx.doi.org/
10.1002/batt.202300514.
Mutz, M., Perovic, M., Gümbel, P., Steinbauer, V., Taranovskyy, A., Li, Y., Be-

ran, L., Käfer, T., Dröder, K., Knoblauch, V., Kwade, A., Presser, V., Werth, D.,
Kraus, T., 2023b. Toward a Li-ion battery ontology covering production and
material structure. Energy Technol. 11 (5), 2200681. http://dx.doi.org/10.1002/
ente.202200681.

---

<!-- ==================== TRANG 16 ==================== -->
### [Trang 16]

Mutz, M., Perovic, M., Gümbel, P., Steinbauer, V., Taranovskyy, A., Li, Y., Beran, L.,

Käfer, T., Dröder, K., Knoblauch, V., et al., 2023a. Toward a Li-ion battery ontology
covering production and material structure. Energy Technol. 11 (5), 2200681.
NanoMECommons, 2021-2025. Harmonisation of EU-wide nanomechanics protocols and

relevant data exchange procedures, across representative cases; standardisation,
interoperability, data workflow, grant agreement n. 952869. https://cordis.europa.
eu/project/id/952869.
Nasrabadi, H.B., Hanke, T., Weber, M., Eisenbart, M., Bauer, F., Meissner, R., Dzi-

wis, G., Tikana, L., Chen, Y., Skrotzki, B., 2023. Toward a digital materials
mechanical testing lab. Comput. Ind. (ISSN: 0166-3615) 153, 104016. http://
dx.doi.org/10.1016/j.compind.2023.104016, URL: https://www.sciencedirect.com/
science/article/pii/S0166361523001665.
Pelkie, B.G., Pozzo, L.D., 2023. The laboratory of babel: highlighting community

needs for integrated materials data management. Digit. Discov. 2, 544–556. http:
//dx.doi.org/10.1039/D3DD00022B.
Poveda-Villalón, M., Fernández-Izquierdo, A., Fernández-López, M., García-Castro, R.,

2022. LOT: An industrial oriented ontology engineering framework. Eng. Appl.
Artif. Intell. (ISSN: 0952-1976) 111, 104755. http://dx.doi.org/10.1016/j.engappai.
2022.104755.
Poveda-Villalón, M., Gómez-Pérez, A., Suárez-Figueroa, M.C., 2014. Oops! (OntOlogy

pitfall scanner!): An on-line tool for ontology evaluation. Int. J. Semant. Web and
Inf. Syst. 10 (2), 7–34.

StarDog, 2019-2022. StarDog enterprise knowledge graph.. https://www.stardog.com/

platform/.
W3C, 2012. Web ontology language.. https://www.w3.org/OWL/.
W3C, 2014a. RDF resource description framework.. http://www.w3.org/RDF/.
W3C, 2014b. RDF schema.. http://www.w3.org/TR/rdf-schema/.
Wessel, J., Schoo, A., Kwade, A., Herrmann, C., 2023. Traceability in battery cell

production. Energy Technol. 11 (5), 2200911.
Wessel, J., Turetskyy, A., Wojahn, O., Abraham, T., Herrmann, C., 2021. Ontology-based

traceability system for interoperable data acquisition in battery cell manufacturing.
Procedia CIRP 104, 1215–1220.
Wilkinson, M.D., Dumontier, M., Aalbersberg, I.J., Appleton, G., Axton, M., Baak, A.,

Blomberg, N., Boiten, J.-W., da Silva Santos, L.B., Bourne, P.E., et al., 2016. The
FAIR guiding principles for scientific data management and stewardship. Sci. Data
3, http://dx.doi.org/10.1038/sdata.2016.18.
Yu, J., Zhang, H., Jiang, Z., Yan, W., Wang, Y., Zhou, Q., 2022. Disassembly task

planning for end-of-life automotive traction batteries based on ontology and partial
destructive rules. J. Manuf. Syst. 62, 347–366.

---
