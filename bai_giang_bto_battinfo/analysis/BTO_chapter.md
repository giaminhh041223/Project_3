# Mục I. BTO: hiểu một phép thử pin bằng cấu trúc ngữ nghĩa của toàn bộ thí nghiệm

**Bài gốc:** Pierluigi Del Nostro, Gerhard Goldbeck, Ferry Kienberger, Manuel Moertelmaier, Andrea Pozzi, Nawfal Al-Zubaidi-R-Smith và Daniele Toti, *Battery testing ontology: An EMMO-based semantic framework for representing knowledge in battery testing and battery quality control*, *Computers in Industry* 164 (2025), 104203. DOI: [10.1016/j.compind.2024.104203](https://doi.org/10.1016/j.compind.2024.104203). Bài được nhận ngày 01/07/2024, sửa ngày 12/09/2024, chấp nhận ngày 26/10/2024 và công bố trực tuyến ngày 08/11/2024; năm của số tạp chí là 2025. Các số trang dưới đây là trang PDF tính từ 1. Bản PDF có **16 trang, 13 hình và 1 bảng đánh số**; không có phụ lục được ghi nhãn Appendix. Hai hình tổng hợp 12 và 13 vẫn được phân tích đầy đủ vì chúng chứa thông tin thiết kế và dữ liệu mà phần thân không trình bày hết.

Trong chương này, “bài báo cho thấy” chỉ những gì hiện trong văn bản, hình hoặc bảng. “Diễn giải” là cách đọc và đánh giá. “Ví dụ giảng dạy” là tình huống thêm vào để học, không phải thí nghiệm của tác giả. Mục tiêu là hiểu cách một phép thử được biểu diễn, cách truy vấn đọc được ngữ cảnh của nó, và ranh giới giữa biểu diễn thông tin với chứng minh chất lượng phép đo.

## I.1. Câu hỏi trung tâm và cách đọc abstract

Abstract ở trang 1 nêu ba tầng vấn đề. Tầng ứng dụng là nhu cầu kiểm tra pin cho xe điện và lưu trữ năng lượng. Tầng khó khăn là sự đa dạng của loại pin, hóa học pin và điều kiện sử dụng, khiến việc chọn chiến lược thử và phát triển hệ thống quản lý pin không đơn giản. Tầng giải pháp là một từ vựng và cấu trúc chung để chia sẻ, kết nối và tái sử dụng thông tin thử nghiệm. BTO được giới thiệu ở tầng thứ ba: một ontology cho thử điện và kiểm soát chất lượng pin.

Hãy tưởng tượng hai phòng thí nghiệm gửi cho nhau cùng một cột “current”. Phòng A đo dòng rò của chồng điện cực khô bằng electrometer; phòng B đo dòng nạp một cell hoàn chỉnh. Cùng tên cột không có nghĩa cùng đại lượng thực nghiệm, cùng phạm vi giá trị, cùng thiết bị hay cùng cách diễn giải. Nếu thiếu mẫu thử, cách nối cáp, điều kiện môi trường, thông số thiết bị và hiệu chuẩn, việc ghép hai bảng có thể đúng cú pháp mà sai ý nghĩa. BTO tìm cách cung cấp những liên kết đó.

Abstract đề cập phổ trở kháng điện hóa, tự phóng điện và phép thử điện áp cao. Tuy nhiên, tình huống triển khai được trình bày trực tiếp ở Mục 6 là **kiểm tra separator bằng điện áp cao**. Vì vậy phải phân biệt ba điều: các loại phép thử được nêu trong phạm vi định hướng; các lớp chung có thể dùng để mô tả chúng; và trường hợp đã được minh họa bằng cá thể cùng truy vấn. Bài không cung cấp ba bộ benchmark độc lập để xác nhận hiệu quả trên cả ba loại thử.

Cụm “comprehensive” trong abstract cũng cần được đọc cùng Bảng 1. BTO không bao phủ mọi vật lý pin, mọi đại lượng đo, mọi kiểu phân tích hay mọi quyết định chất lượng. Các loại trừ được công bố khá rõ. Giá trị của BTO nằm ở tổ chức ngữ cảnh của phép thử điện, đặc biệt liên kết mẫu, thiết bị, hiệu chuẩn, fixturing và dữ liệu điện, chứ không phải một mô hình tự đủ để tính mọi thuộc tính của pin.

**Câu hỏi tự kiểm tra:** Nếu chỉ có BTO và một file điện áp theo thời gian, ta đã biết separator đạt chất lượng chưa? **Đáp án:** Chưa. Cần biết phép thử cụ thể, ngưỡng đánh giá, nguồn gốc dữ liệu, hiệu chuẩn thích hợp và phương pháp phân tích. BTO có thể mô tả và liên kết một phần thông tin này; việc phân loại good/medium/bad được chính bài loại khỏi phạm vi hiện tại.

## I.2. Mục 1 của bài: động cơ, mục đích và vị trí của BTO

Mục 1, trang 1-2, bắt đầu từ vai trò của BMS đối với an toàn, độ tin cậy, tuổi thọ và chi phí hệ thống pin lithium-ion. Đây là động cơ kinh tế và kỹ thuật, nhưng không nên diễn giải thành “bài đã cải thiện BMS”. Trong nội dung thực nghiệm, không có một thuật toán BMS mới, không có thí nghiệm vòng kín và không có so sánh tuổi thọ trước/sau khi dùng BTO.

Bài mô tả dòng và điện áp theo thời gian như thành phần nền của nhiều phép thử điện. Với thử separator điện áp cao, cần ghép đặc tính mẫu, khả năng thiết bị và yêu cầu độ chính xác. Ví dụ được tác giả đưa ra là separator dày hơn có thể cần điện áp thử lớn hơn; người dùng phải biết thiết bị có điện áp tối đa phù hợp hay không. Đây là lý do cần một đồ thị nối thông tin vốn thường nằm ở nhiều nơi: datasheet của thiết bị, metadata của mẫu, nhật ký hiệu chuẩn và file phép đo.

Lưu ý mức bằng chứng: bài nói BTO “có thể giúp” thiết kế thử nghiệm, và các truy vấn lấy ra thông số có ích cho lựa chọn. Bài không trình bày một bộ luật tự động biến thickness thành điện áp yêu cầu, không xác định miền vật liệu mà quan hệ đó đúng, cũng không đánh giá độ đúng của một thuật toán chọn thiết bị. Một ontology ghi chiều dày 23 μm và điện áp tối đa 1000 V chưa tự tạo ra hàm quyết định “đủ hay không đủ”. Hàm đó phải có nguồn khoa học hoặc quy trình được xác nhận riêng.

BTO được đặt ở **application ontology**: ontology hướng một tập tình huống ứng dụng trong thử pin. Phía trên là EMMO ở mức nền tảng, và CHAMEO, BDO, EDO ở mức miền. Cách phân tầng này giúp tác giả tránh định nghĩa lại khái niệm phổ quát như đại lượng, đơn vị, thiết bị, quy trình hay pin. Lớp BTO bổ sung những khái niệm và quan hệ dành cho thực hiện phép thử.

Một cách nhớ thích hợp là: EMMO cung cấp ngôn ngữ nền để nói về thế giới và quá trình; CHAMEO cung cấp cấu trúc của công việc characterization; BDO và EDO cung cấp thuật ngữ pin và điện hóa; BTO đưa chúng vào một quy trình thử cụ thể. Đây là diễn giải giảng dạy, không phải một phép chia tuyệt đối, vì các ontology có thể cùng chứa khái niệm liên quan và cần kiểm tra phiên bản khi tích hợp.

## I.3. Mục 2: đọc related work như bản đồ các vấn đề được giải quyết

Mục 2, trang 2-3, không chỉ liệt kê “cũng có ontology pin”. Các công trình được dẫn thuộc những phần khác nhau của chuỗi giá trị. Cần phân biệt đối tượng chúng chuẩn hóa và loại kết quả chúng hướng đến.

| Nhóm công trình được BTO thảo luận | Nội dung tác giả BTO dùng để định vị | Điều cần giữ khi so sánh |
|---|---|---|
| Clark và cộng sự, 2022: mô tả thống nhất dữ liệu pin, BattINFO | Phân mảnh từ vựng, dữ liệu liên kết, trao đổi dữ liệu, FAIR và hợp tác nghiên cứu | BTO thu hẹp vào ngữ cảnh thử nghiệm; BattINFO cung cấp bối cảnh pin/điện hóa rộng hơn |
| Wessel và cộng sự, 2021; 2023 | Truy vết thu thập dữ liệu và sản xuất cell, đến mức electrode-sheet | Truy vết sản xuất và truy vết phép đo liên quan nhưng không đồng nhất |
| Moradpour và cộng sự, 2023b | Cấu trúc dữ liệu phân cấp gồm dữ liệu điện thô, hiệu chuẩn, metadata và dữ liệu xử lý | Format dữ liệu và ontology ngữ nghĩa bổ sung cho nhau; một file phân cấp chưa tự có suy luận OWL |
| Mutz và cộng sự, 2023a/b | Ontology sản xuất Li-ion, thuộc tính vật liệu và các bước sản xuất | Liên kết sản xuất/vật liệu rộng hơn tình huống thử điện trong BTO |
| Hamouni và cộng sự, 2023 | OntoSoC, hỗ trợ ước lượng trạng thái nạp | SoC là bài toán suy tính; BTO không chứng minh mô hình SoC mới |
| Yu và cộng sự, 2022 | Lập kế hoạch tháo dỡ pin traction cuối vòng đời | Quy tắc thao tác và end-of-life khác với cấu trúc thử nghiệm điện |
| He và cộng sự, 2023 | Tích hợp hệ thống tòa nhà và lưu trữ năng lượng | Liên thông nhiều miền có thể cần mapping bổ sung ngoài BTO |
| Ismail và cộng sự, 2024: Battalogy | Knowledge graph quản lý và chia sẻ dữ liệu pin | Có cùng động cơ quản trị dữ liệu, nhưng không thay thế đánh giá chi tiết phạm vi |
| Ayerbe và cộng sự, 2022 | Tổng quan chuyển đổi số sản xuất pin | Cung cấp bối cảnh công nghiệp, không phải benchmark trực tiếp của BTO |

Điểm BTO tự nhận là đóng góp riêng nằm ở thử pin trên chuỗi giá trị: từ sản xuất cell đến hỗ trợ đánh giá SoH của module/pack và chất lượng cho second life. Mục 2 đặc biệt nhấn mạnh yêu cầu thiết bị, hiệu chuẩn hệ thử gồm hardware và fixture, cùng khía cạnh metrological uncertainty. Nhưng liên hệ toàn chuỗi giá trị là **phạm vi tiềm năng và định vị**, trong khi chứng minh trực tiếp chỉ là một tình huống separator và ba truy vấn metadata.

Khi giảng, nên yêu cầu người học tìm “đầu ra có thể quan sát” của từng hướng. Truy vết sản xuất có thể trả lời electrode nào đến từ công đoạn nào; một mô hình SoC trả lời ước lượng phần trăm nạp; BTO trong bài trả lời môi trường, kích thước mẫu và thông số thiết bị. Nếu gom tất cả thành “ontology giúp pin tốt hơn”, ta sẽ mất tiêu chí đánh giá và không biết một kết quả truy vấn đã chứng minh điều gì.

## I.4. Mục 3 và Bảng 1: phạm vi được quyết định bằng competency questions

Mục 3, trang 3-4, giải thích rằng BTO phát triển trong NanoMECommons, dựa trên trao đổi giữa đối tác học thuật và công nghiệp. Keysight cung cấp metadata dạng Matlab và JSON cho các tình huống ứng dụng. Dataset được dẫn ở [Zenodo 11384737](https://doi.org/10.5281/zenodo.11384737). Đây là một nguồn yêu cầu nghiệp vụ cụ thể, giúp ontology bám vào dữ liệu thực thay vì chỉ xây taxonomy từ tên thuật ngữ.

Tác giả sử dụng competency questions (CQs), đồng thời tham khảo LOT để kết hợp câu hỏi với yêu cầu bằng ngôn ngữ tự nhiên và bảng. Mỗi CQ có ID, nội dung, cách ontology đáp ứng và quyết định trong/ngoài phạm vi. Tuy nhiên, bảng “addressed by” chủ yếu là giải thích bằng lớp và quan hệ; bài không trình bày bộ test SPARQL có expected output cho cả 11 câu. Việc nói một CQ được mô hình đáp ứng và việc có phép kiểm thử chạy được cho CQ đó là hai mức bằng chứng khác nhau.

![BTO Bảng 1: 11 competency questions](../assets/BTO_Table_01.png)

**Bảng 1, trang 4, được đọc lại đầy đủ như sau:**

| CQ | Câu hỏi và nhu cầu thông tin | Cách đáp ứng/phạm vi chính xác theo bài | Bình luận khi học |
|---|---|---|---|
| CQ1 | Đo gì: current, voltage, temperature, power, time, impedance, capacitance, pressure? | Trong phạm vi, nhưng minh họa bằng CurrentData, VoltageData, TimeData; giá trị thực nằm trong dataset liên kết. Pressure là thuộc tính môi trường. Power, impedance, capacitance chưa được xét | “Yes” không có nghĩa toàn bộ các ví dụ trong câu hỏi đều có lớp dữ liệu đo tương ứng |
| CQ2 | Đại lượng đo nào được chọn, ví dụ current/voltage? | Trong phạm vi: các lớp con của TraceData, nhất là CurrentData và VoltageData, tham chiếu dataset | Kiểu dữ liệu và vị trí file cần gắn đúng phép đo cụ thể |
| CQ3 | Thiết bị đo điện có được hiệu chuẩn cho thử separator, impedance hoặc self-discharge không? | Trong phạm vi: cá thể CalibrationForBatteryCharacterization cùng các cá thể/quan hệ của quá trình hiệu chuẩn; mô hình không phụ thuộc riêng loại thử | Có record hiệu chuẩn chưa đủ chứng minh hiệu chuẩn phù hợp và còn hiệu lực |
| CQ4 | Đặc tính thiết bị về dòng và áp? | Trong phạm vi: CurrentSpecification, VoltageSpecification | Phải phân biệt giới hạn, độ phân giải, accuracy và actual setpoint |
| CQ5 | Thông số đo: áp tối đa đặt, thời gian áp, sampling time; độ chính xác? | Trong phạm vi: MaxVoltage, EndTime, SamplingTime và Accuracy | Lớp Accuracy cung cấp chỗ mô tả; chưa có kết quả uncertainty budget định lượng trong bài |
| CQ6 | Mẫu là cell/module/pack; separator một lớp hay nhiều lớp? | Ngoài phạm vi riêng BTO; nên do ontology miền cấp cao hơn như BDO xử lý | Tích hợp ontology khác là chiến lược hợp lệ nhưng phải có mapping/dữ liệu thực |
| CQ7 | Mẫu được đặt như thế nào; fixture được nối ra sao? | Trong phạm vi: BatterySamplePreparation, BatteryHolder, BatteryHolderComponent và Fixture, BatteryConnector, Cable | Cấu hình vật lý là thành phần của provenance phép đo |
| CQ8 | Chiều dày separator là bao nhiêu? | Trong phạm vi: cá thể BatterySample có thuộc tính EMMO Height qua hasProperty | Đại lượng, giá trị và đơn vị cần tách rõ; “height” trong trường hợp này được diễn giải là thickness |
| CQ9 | Áp suất tác dụng lên fixture separator có ảnh hưởng kết quả không? | Ngoài phạm vi. BTO ghi ambient pressure của môi trường; đánh giá tác động đòi hỏi mô hình toán trên dữ liệu đo | Ambient pressure khác áp lực ép fixture; không được đổi nghĩa hai loại áp suất |
| CQ10 | Môi trường characterization: temperature, humidity, light, pressure, air, noise? | Trong phạm vi một phần: AmbientTemperature, AmbientHumidity, AmbientLight, AmbientPressure; không mô hình air và noise | Một dấu “Yes” vẫn đi cùng loại trừ cụ thể |
| CQ11 | Sau post-processing mẫu tốt/trung bình/xấu? | Ngoài phạm vi. CHAMEO có thể mô tả post-processing, nhưng BTO chưa phân loại mẫu | Có dòng điện thấp chưa tự suy ra “good” nếu thiếu quy tắc và xác nhận |

Đếm theo cột của bảng: **8/11 CQs được đánh dấu Yes, 3/11 No**. Đây là số câu được xác định trong phạm vi, không phải precision 72,7%, coverage đầy đủ mọi thuộc tính, hay tỷ lệ trả lời chính xác của hệ thống. CQ1 và CQ10 rõ ràng có những ví dụ bị loại trừ ngay trong các câu Yes. Không được lấy một tỷ lệ đếm CQ để thay thế đánh giá chất lượng mô hình.

Ví dụ giảng dạy: một người yêu cầu “hãy cho biết separator này chịu lực ép 10 kPa có làm dòng rò tăng không”. BTO có thể lưu ambient pressure, nhưng câu hỏi có quan hệ nhân quả giữa lực ép fixture và dòng đo. Thiếu cảm biến/record lực ép và mô hình phân tích thì câu trả lời đúng là “chưa đủ dữ liệu và ngoài phạm vi mô hình hiện tại”. Nếu trả “không ảnh hưởng” chỉ vì đồ thị không có quan hệ, ta đã nhầm thiếu thông tin với bằng chứng phủ định.

## I.5. Mục 4, 4.1-4.4: alignment là tái sử dụng có cam kết ngữ nghĩa

Mục 4, trang 3-6, trình bày liên kết với EMMO, CHAMEO, BDO và EDO. Alignment không chỉ là dùng prefix trông giống nhau. Các lớp con, lớp tương đương, property và OWL restriction mang những cam kết khác nhau về tập cá thể và quan hệ của chúng.

**Mục 4.1, EMMO:** Bài mô tả nền tảng dựa trên parthood và causation, một cách nhìn không-thời gian bốn chiều và nhiều perspectives tương thích để biểu diễn hiện tượng phức tạp. Ứng dụng trong BTO là sử dụng quan hệ quá trình, thành phần, người tham gia và đại lượng/đơn vị. BTO kế thừa được hệ khái niệm vật liệu thay vì sáng tạo riêng một ontology lượng đo. Nhưng người học không cần giả định “một triple có thời gian” đồng nghĩa đã xây mô hình 4D đầy đủ; phải kiểm tra cấu trúc thực được sử dụng.

**Mục 4.2, CHAMEO:** CHAMEO tổ chức methodology characterization, được bài liên hệ CEN Workshop Agreement 17815 và cách tài liệu hóa CHADA. Nó cung cấp các khái niệm như CharacterisationMethod, SamplePreparation, CharacterisationMeasurementProcess, instrument, environment, raw data và accuracy. BTO có thể trở thành specialization của mẫu quy trình này, qua đó cùng một công cụ truy vấn CHAMEO đọc được cả thử pin và characterization vật liệu khác nếu dữ liệu và suy luận được cấu hình phù hợp.

**Mục 4.3, BDO:** BDO bao gồm thuật ngữ và thuộc tính pin, vật liệu, phương pháp và dữ liệu. Trong bài, BatterySample được liên kết với battery:Battery, BatteryMeasurementProcess với battery:BatteryMeasurement, và ví dụ dữ liệu có battery:BatteryTimeSeriesDataSet. BTO cần BDO vì phân biệt loại pin là kiến thức miền, không cần lặp lại toàn bộ trong ontology thử nghiệm.

**Mục 4.4, EDO:** EDO cung cấp thuật ngữ điện hóa, vật liệu, phương pháp và dữ liệu. Bài minh họa reuse bằng elchem:FormFactor và, trong Hình 3, elchem:OutputCable. Đây là điểm phải đọc kỹ vì dùng lại một tên không đảm bảo mapping đúng nghĩa trong mọi bối cảnh.

Ví dụ giảng dạy về ba cam kết: `BTOProcess subClassOf CHAMEOProcess` nghĩa mỗi cá thể BTOProcess cũng là CHAMEOProcess; chiều ngược lại không được đảm bảo. `BTOProcess equivalentClass BatteryMeasurement` mạnh hơn, cho phép nhìn cùng tập cá thể từ cả hai phía theo ngữ nghĩa OWL. `hasVoltageSpecification subPropertyOf hasHardwareSpecification` cho phép từ một quan hệ cụ thể suy ra quan hệ khái quát. Những suy luận này giải thích vì sao truy vấn dùng predicate chung có thể nhìn thấy dữ liệu được khai báo bằng predicate chuyên biệt.

Một rủi ro quan trọng là version drift. Lớp, namespace, import và label có thể thay đổi giữa các bản EMMO/CHAMEO/BDO/EDO. Các phát biểu về cấu trúc trong chương này mô tả **bản được trình bày trong bài**, không xác nhận rằng nhánh main hiện nay có từng triple giống hệt. Tái lập cần chốt commit/version/import closure và engine, không chỉ tải một URL rồi nói “đã chạy BTO”.

## I.6. Mục 5 và 5.1: RDF, OWL và cách đọc các hình thiết kế

Mục 5, trang 6-10, giải thích RDF/RDFS/OWL. Để học, hãy tách lớp, cá thể và giá trị. `BatteryMeasurementProcess` là lớp quy trình; `measurement_001` là cá thể một lần đo; `450` là giá trị của một thông số. Object property nối hai tài nguyên; datatype property nối tài nguyên với literal. Bài nói các thực thể ontology được mô hình bằng owl:Class, nhưng các hình và phần triển khai rõ ràng cũng có named individuals. Do đó câu đó nên hiểu là cách giới thiệu các **loại khái niệm**, không phải tuyên bố rằng mọi thứ trong knowledge graph đều là lớp.

Các sơ đồ thường đặt lớp trong hình chữ nhật và cá thể trong hình thoi. Đường subclass giữa lớp khác đường nối các cá thể bằng property. Chẳng hạn một process “có” hardware tham gia không có nghĩa process là lớp con của hardware. Nhầm hai loại cạnh sẽ phá toàn bộ cách hiểu một đồ thị ontology.

### I.6.1. Mục 5.1.1 và Hình 1: quy trình tổng thể

![BTO Hình 1: quy trình characterization và các task](../assets/BTO_Fig_01.png)

Hình 1, trang 5, có một cá thể BatteryCharacterizationMethod nối bằng `emmo:hasTask` tới calibration, sample preparation và measurement. Measurement có `emmo:hasNext` đi từ các bước tiền xử lý sang nó. Lớp mẹ là các lớp CHAMEO tương ứng. Cách đọc là một lần characterization có thể được phân rã thành các nhiệm vụ, và nếu có chuẩn bị/hiệu chuẩn thì chúng phải đứng trước phép đo.

Không nên thêm một thứ tự cứng giữa calibration và preparation nếu hình chỉ nối cả hai tới measurement. Có thể một bước chuẩn bị cơ học và một bước hiệu chuẩn diễn ra theo thứ tự tùy quy trình, miễn các điều kiện cần trước khi đo được thỏa. Trong hệ triển khai, nếu cần đảm bảo lịch thực thi, timestamps và quy tắc workflow phải được kiểm tra riêng; quan hệ `hasNext` biểu diễn thứ tự chưa tự phát hiện mọi nhật ký chạy sai.

Mục 5.1.1 dùng nhãn CalibrationForBatteryMeasurement tại một chỗ, trong khi hình và Mục 5.1.2 dùng CalibrationForBatteryCharacterization. Đây là khác biệt đặt tên trong trình bày. Khi triển khai không nên tự coi hai IRI là một lớp chỉ vì ý nghĩa gần nhau; cần đọc ontology cụ thể. Hình 1 cũng dùng chameo:CalibrationProcess, còn Hình 2 và phần hiệu chuẩn dùng CalibrationMeasurementProcess. Điều này đòi hỏi kiểm tra quan hệ kế thừa trong source để biết hai mức quy trình được nối thế nào.

### I.6.2. Mục 5.1.2 và Hình 2: hiệu chuẩn là một quá trình có đầu ra

![BTO Hình 2: hiệu chuẩn phần cứng và dữ liệu tham chiếu](../assets/BTO_Fig_02.png)

Hình 2, trang 5, mô tả CalibrationForBatteryCharacterization với hai temporary participants: BatteryCharacterizationHardware và VoltageSource. VoltageSource thuộc lớp ReferenceSample của CHAMEO. Đầu ra là VoltageData, nằm trong chuỗi kế thừa VoltageData → TraceData → RawData → CharacterisationData.

Điểm giảng dạy quan trọng là chuyển từ một ô “calibrated = true” sang một hoạt động có nguồn chuẩn và dữ liệu kết quả. Ta có thể hỏi thiết bị nào được hiệu chuẩn, dùng nguồn nào và data nào sinh ra. Cách biểu diễn này tạo chỗ cho provenance chi tiết hơn. Tuy vậy, trong hình chưa thấy uncertainty của chuẩn, chứng chỉ, dải hiệu chuẩn, điều kiện áp dụng hay ngày hết hiệu lực. Bài không cung cấp một uncertainty budget số có đầy đủ chuỗi liên kết tới chuẩn SI.

Ví dụ giảng dạy: thiết bị được hiệu chuẩn ở mức 10 V không tự đảm bảo accuracy tương tự ở 450 V. Một record hiệu chuẩn không đủ nếu không biết dải, phương pháp và điều kiện. Cũng vậy, output VoltageData chưa chứng minh phần đo dòng fA được hiệu chuẩn bằng đúng quy trình. Hãy đọc mô hình như khả năng tổ chức record, và yêu cầu bằng chứng đo lường khi cần khẳng định metrological traceability.

### I.6.3. Mục 5.1.3 và Hình 3: chuẩn bị mẫu và fixture

![BTO Hình 3: trạng thái mẫu và cấu tạo holder](../assets/BTO_Fig_03.png)

Hình 3, trang 7, nối BatterySamplePreparation tới RawBatterySample bằng hasInput, tới PreparedBatterySample bằng hasOutput, và tới Fixture bằng hasTemporaryParticipant. RawBatterySample và PreparedBatterySample đều là BatterySample, đồng thời kế thừa trạng thái mẫu raw/prepared từ CHAMEO. Quan hệ hasNext giữa hai cá thể mẫu thể hiện chuyển tiếp theo thời gian.

Phần bên trái cho thấy BatteryHolder có lớp con Fixture. Fixture có proper parts là BatteryConnector và Cable, đều là BatteryHolderComponent rồi tới emmo:Component. Đây là mô hình của hệ gá và kết nối, hữu ích vì cáp, kẹp và holder có thể tác động lên phép đo dòng nhỏ. Diễn giải “có thể tác động” là lý do kỹ thuật; BTO không mô hình đầy đủ điện trở, dòng rò hay tiếp xúc của từng thành phần trong hình.

Hình còn biểu diễn **Fixture equivalentClass elchem:OutputCable**. Đây là cam kết rất mạnh: theo ngữ nghĩa lớp tương đương, một phần mềm suy luận có thể coi hai tập cá thể tương đương. Một fixture cơ học tổng quát và một output cable nghe không tự nhiên là cùng một loại. Không đủ thông tin để tuyên bố ngay đây là lỗi trong file ontology, vì cần kiểm tra định nghĩa và phiên bản; nhưng đây là một điểm mapping cần audit rõ, không nên bỏ qua vì sơ đồ nhìn hợp lý. Kết quả OOPS! không phát hiện pitfall cũng không xác nhận sự tương đương miền này đúng.

Ví dụ giảng dạy: sau khi thay cáp, cùng một separator được đo lại. Nếu chỉ ghi một ID mẫu và bỏ record preparation mới, hai phép đo không phân biệt được trạng thái nối. Cần liên kết phép đo mới với cấu hình preparation/fixture thích hợp. Ngược lại, không nên tự coi raw/prepared là hai vật thể hoàn toàn độc lập không liên hệ; hình thể hiện trạng thái kế tiếp của mẫu trong quy trình.

### I.6.4. Mục 5.1.4 và Hình 4: measurement là tâm liên kết

![BTO Hình 4: mẫu, thiết bị, môi trường, tham số và output](../assets/BTO_Fig_04.png)

Hình 4, trang 7, đặt BatteryMeasurementProcess ở trung tâm. Các liên kết gồm mẫu qua `chameo:hasMeasurementSample`, hardware qua `emmo:hasTemporaryParticipant`, environment qua `chameo:hasCharacterisationEnvironment`, operator/lab/accuracy qua các property CHAMEO tương ứng, và MaxVoltage/EndTime/SamplingTime qua `hasMeasurementParameter`. Output là VoltageData, CurrentData, TimeData bằng hasOutput. Lớp measurement vừa là specialization của CHAMEO vừa được vẽ tương đương battery:BatteryMeasurement.

Đây là hình nên học thuộc theo **vai trò**, không theo vị trí hộp: ai thực hiện, ở đâu, dùng gì, trên mẫu nào, trong môi trường nào, với cấu hình nào, tạo dữ liệu gì. Nó trả lời vì sao một file số không đủ làm bằng chứng khoa học: số phải có ngữ cảnh tạo ra nó.

Phân biệt MaxVoltage của lần đo với VoltageSpecification của thiết bị. Thông số thiết bị 1000 V không có nghĩa phép đo đã đặt 1000 V. Tương tự, SamplingTime không phải EndTime, và độ nhạy/dải nhỏ nhất của thiết bị không phải Accuracy. Mục CQ5 có chỗ cho Accuracy nhưng bài không đo mức cải thiện accuracy của BTO so với baseline metadata.

Một hạn chế cần thấy là ba output traces mới nêu **loại** dòng, áp, thời gian. Hình chưa chứng minh số phần tử đồng bộ, thứ tự sample, kiểu float, mất mẫu, time zone hay quan hệ từng phần tử dòng với từng timestamp. Những điều này thuộc hợp đồng dataset và kiểm tra dữ liệu. OWL class hierarchy không tự phát hiện một file có 50.000 dòng điện nhưng 49.999 timestamps.

### I.6.5. Mục 5.1.5 và Hình 5: môi trường có đại lượng và đơn vị

![BTO Hình 5: environment properties và units](../assets/BTO_Fig_05.png)

Hình 5, trang 9, triển khai bốn thuộc tính môi trường: AmbientPressure, AmbientTemperature, AmbientHumidity và AmbientLight. Các lớp này kế thừa BatteryCharacterizationEnvironmentProperty, rồi CHAMEO CharacterisationEnvironmentProperty. Mỗi thuộc tính có reference unit qua `emmo:hasReferenceUnit`, và lớp đơn vị cụ thể kế thừa BatteryCharacterizationEnvironmentMeasurementUnit rồi MeasurementUnit của EMMO.

Giá trị được tách khỏi tên thuộc tính: “15” chỉ thành nhiệt độ khi liên kết với AmbientTemperature và đơn vị phù hợp. Bài minh họa nhiệt độ 15 °C, độ ẩm 65%, áp suất 102 kPa ở Hình 9. Ánh sáng được thể hiện bằng chuỗi “room light” ở Hình 13. Điều này cho thấy mô hình tổng quát và dữ liệu cụ thể có thể không đạt cùng độ chi tiết định lượng: một chuỗi ánh sáng chưa là illuminance với giá trị lux, phổ hoặc đặc tính chiếu sáng.

Ví dụ giảng dạy: hai phép thử “temperature = 15” và “temperature = 288,15” có thể cùng nhiệt độ nếu đơn vị lần lượt là °C và K. Một truy vấn chỉ so số sẽ sai. BTO tạo chỗ liên kết đơn vị, nhưng việc chuyển đổi đơn vị và kiểm tra tính tương thích vẫn cần phương thức triển khai. Cũng cần biết độ ẩm là tương đối hay đại lượng khác; riêng dấu % chưa thay thế định nghĩa phép đo.

Đặc biệt, AmbientPressure là áp suất môi trường. Nó không được phép đại diện cho lực kẹp/áp lực cơ học lên separator. Vì thế không dùng Hình 5 để kết luận CQ9 đã được giải quyết.

### I.6.6. Mục 5.1.6 và Hình 6: thông số thiết bị và hierarchy của quan hệ

![BTO Hình 6: hardware specifications](../assets/BTO_Fig_06.png)

Hình 6, trang 10, chia specification thành CurrentSpecification, VoltageSpecification, HardwareManufacturer, HardwareModel và HardwareType. Các relation cụ thể `hasCurrentSpecification`, `hasVoltageSpecification`, `hasHardwareManufacturer`, `hasHardwareModel`, `hasHardwareType` là subproperties của `hasBatteryCharacterizationHardwareSpecification`, rồi `chameo:hasHardwareSpecification`.

Lợi ích hiện rõ trong Hình 11: query có thể dùng predicate chung để thu nhiều loại thông số. Đây là cơ chế liên thông có thể kiểm tra, không chỉ lời hứa “ontology giúp interoperability”. Tuy vậy, bật reasoning và dùng imports nào sẽ quyết định những cạnh khái quát được nhận. Trong source chưa tải đủ axiom, query generic có thể mất dòng dù dữ liệu instance vẫn ở đó.

HardwareModel là kiểu máy, HardwareType là phân loại chức năng, manufacturer là tổ chức. Ba thông tin này không xác định duy nhất một **thiết bị vật lý**. Nếu phòng lab có hai B2985A, cần serial/asset ID riêng để tránh gán hiệu chuẩn của máy A cho máy B. Đây là bổ sung giảng dạy về triển khai; bài không cung cấp một benchmark quản lý nhiều máy cùng model.

Hình có nhãn `bmt:HardwareManufacturer` thay vì prefix BTO ở một hộp. Đây là chi tiết trình bày phải ghi nhận; không dùng nó để tự suy ra namespace mới hay chứng minh file ontology dùng đúng prefix đó. Khác biệt label/prefix trong hình cần được đối chiếu IRI nguồn khi tái lập.

### I.6.7. Mục 5.1.7 và Hình 7: mẫu thử với căn cước và kích thước

![BTO Hình 7: battery sample identity và quantities](../assets/BTO_Fig_07.png)

Hình 7, trang 10, đặt BatterySample dưới cả chameo:Sample và battery:Battery. Nó có production date, manufacturer, part number, và các thuộc tính Width, Length, Height của EMMO. Kích thước được nối bằng hasProperty, mỗi quantity có measurement unit. Trong tình huống separator, Height được dùng làm thickness.

Việc gán một dry electrode/separator stack là BatterySample và cũng là Battery cần được đọc trong bối cảnh khái niệm miền: mẫu thử đại diện pin có thể chưa là cell hoàn chỉnh vận hành được. Đây là lựa chọn mô hình cần rõ, nhất là khi dữ liệu nhiều nguồn phân biệt linh kiện separator với battery assembly. Không nên kéo theo kết luận rằng mọi separator rời đều là battery chỉ từ cách minh họa một mẫu.

Mục văn bản và hình không hoàn toàn thống nhất ở tên property: phần mô tả có hasManufacturer/hasProductionDate, còn sơ đồ thể hiện hasBatteryManufacturer/hasProductionDate; Hình 12 đặt hasProductionDate dưới datatype property. Vì production date cũng được liệt kê như lớp ở phần khái niệm, người triển khai phải xác nhận cách biểu diễn thực, thay vì tự dựng triple object-property nối ngày như một resource. Giảng dạy nên phân biệt “cách bài nói về thông tin” với “schema cụ thể được kiểm tra từ TTL”.

Trong ví dụ, width 70 mm, length 50 mm và thickness 23 μm. Nếu chỉ ghi tuple “70×50×23” mà không vai trò và đơn vị, chiều dày rất dễ bị hiểu thành 23 mm. Việc phân lớp quantity và nối unit làm sai khác này hiện rõ hơn, nhưng dữ liệu nhập sai 23 mm vẫn cần kiểm tra hợp lý miền; một literal có đơn vị không bảo đảm đo đúng.

## I.7. Mục 5.2 và Hình 8: FAIR và pitfall scans cần đọc đúng mức

Mục 5.2, trang 8, giải thích bốn chiều FAIR. Findable được hỗ trợ bằng URI, persistent URLs, namespace/version IRI và metadata. Accessible là truy cập qua HTTP và repository công khai. Interoperable dựa trên RDF/RDFS/OWL, từ vựng metadata chuẩn và alignment. Reusable dựa vào tài liệu HTML, label, elucidation, provenance và license. Bài báo tuyên bố đáp ứng đầy đủ FAIR và báo cáo FOOPS! đạt **100%**.

![BTO Hình 8: OOPS! và FOOPS!](../assets/BTO_Fig_08.png)

Hình 8, trang 11, có hai panel. Panel (a) OOPS! báo không phát hiện pitfall. Panel (b) FOOPS! cho 100%, các nhánh hiển thị Findable 9/9, Accessible 3/3, Interoperable 3/3 và Reusable 9/9. Tổng là 24/24 mục kiểm tra được giao diện thể hiện, không phải 24 thử nghiệm vật lý hay 24 tình huống công nghiệp.

Điểm 100% là bằng chứng rằng công cụ đã chấm những tiêu chí mà nó kiểm tra tại lần chạy được tác giả chụp. Nó không chứng minh calibration hợp lệ, sample classification đúng, data không thiếu, query tối ưu, mapping Fixture/OutputCable đúng nghĩa, hay hiệu quả trên một ontology version hiện tại. Chính màn hình OOPS! có thông điệp rằng công cụ không bao phủ mọi pitfall. Do đó “no pitfalls detected” phải giữ nguyên nghĩa có điều kiện của một bộ dò.

Một ví dụ giảng dạy rất hữu ích: ontology A có đủ license, label, metadata, HTTP endpoint và imports, nhưng người nhập dữ liệu gán dòng bằng mA thành fA. FOOPS! có thể vẫn chấm ontology tốt; phép đo và annotation instance vẫn sai. Ngược lại, dữ liệu đo chuẩn có thể được lưu trong một file riêng thiếu metadata và khó reuse. FAIR readiness và scientific validity là những chiều liên quan nhưng không thay thế nhau.

Bài gốc và ontology có license khác nhau. Trang đầu của bài ghi CC BY-NC-ND; Hình 8 hiển thị license ontology CC BY 4.0. Không dùng license của ontology để suy ra mọi hình trong bài hoặc mọi dataset liên quan cũng cùng license. Đây là vấn đề provenance khi tái sử dụng nguồn, không ảnh hưởng việc đọc khoa học của hình.

## I.8. Mục 6.1: tình huống kiểm tra separator bằng điện áp cao

Mục 6.1, trang 8-9, mô tả quality control của dry cell trước electrolyte filling và forming. Hai công đoạn sau được giải thích là tốn vật liệu và thời gian, nên phát hiện lỗi sớm có giá trị kinh tế. Separator là màng polymer, đôi khi phủ ceramic, cho phép ion lithium di chuyển nhưng ngăn chập giữa anode/cathode. Lỗi separator có thể gây hotspot và liên quan thermal runaway. Tác giả dùng động cơ này để giải thích vì sao thử nhanh, chính xác và không phá hủy là quan trọng; bài BTO không báo một tỷ lệ lỗi thực tế hay một phép thử safety chứng minh giảm thermal runaway.

Tình huống cụ thể sử dụng **Keysight B2985A**, có nguồn bên trong **1000 V** và minimum current specification **0,01 fA**. Chồng cell khô dùng separator **70 mm × 50 mm**, thickness **23 μm**; điện cực và separator không có pouch foil housing. Partial discharge được đo ở **15 °C**, **65% humidity**. Hình 9 bổ sung môi trường **102 kPa**; Hình 13 ghi room light.

Về thuật ngữ, 0,01 fA là specification tối thiểu mà bài nêu. Nó không bằng “sai số ±0,01 fA”, không phải toàn bộ accuracy spec và không chứng minh dòng thực của mẫu bằng giá trị này. Tương tự, 1000 V là khả năng nguồn của thiết bị; Hình 13 có giá trị MaxVoltage 450 trong cấu hình phép đo. Phải luôn phân biệt **capability** với **configured parameter** và **observed signal**.

Các mô tả “partial discharge”, “separator test” và “dry cell stack” cần được giữ trong bối cảnh được tác giả nêu. BTO không cung cấp trong bài này đồ thị waveform, phân bố discharge, số mẫu lỗi/không lỗi hay đường cong sensitivity/specificity. Muốn nghiên cứu chi tiết cơ chế phép thử phải đọc các công trình thực nghiệm mà tác giả dẫn, như Hoffmann và cộng sự, 2021; không nên coi ba query metadata là kết quả phát hiện lỗi separator.

## I.9. Mục 6.2: ba truy vấn minh họa và các vấn đề khi đọc screenshot

Mục 6.2, trang 9-12, nói dữ liệu named individuals được lưu vào Stardog 7+, query thực hiện trong Stardog Studio, reasoning bật với mức “SL”. Hình 13 cung cấp đồ thị cá thể. Hình 9-11 cho query ở phần trên và bảng kết quả ở dưới. Đây là bằng chứng retrieval trên một graph mẫu, không có baseline relational database, không có tập truy vấn benchmark đa lab và không có phép đo chất lượng suy luận trên ground truth.

### I.9.1. Hình 9: môi trường thí nghiệm

![BTO Hình 9: truy vấn environment và ba dòng kết quả](../assets/BTO_Fig_09.png)

Hình 9, trang 11, chọn `?ambientSpecs ?value ?unitName`. Query bắt đầu từ một tài nguyên có type BatteryCharacterizationEnvironment, theo hasCharacterisationEnvironmentProperty tới các thuộc tính, theo hasReferenceUnit tới unit, đọc hasStringValue của unit và hasNumericalValue của thuộc tính. Nó sắp theo ASC(unitName).

| Thuộc tính hiện trong ảnh | Giá trị hiện | Đơn vị hiển thị |
|---|---:|---|
| AmbientHumidity1 | 65 | % |
| AmbientTemperature1 | 15 | C |
| AmbientPressure1 | 102 | kPa |

Ba dòng cho thấy giá trị và đơn vị đã nối được. Tuy nhiên, query không buộc environment vào một BatteryMeasurementProcess cụ thể; nếu graph có nhiều environment, nó có thể trả thông tin nhiều thí nghiệm. Tình huống bài chỉ có graph nhỏ nên vấn đề này dễ không lộ. Một query triển khai cho “measurement_001” cần có cạnh nối từ measurement đó tới environment và dùng biến/ID ràng buộc phù hợp.

AmbientLight không xuất hiện trong kết quả vì pattern yêu cầu giá trị số và reference unit. Hình 13 ghi ánh sáng bằng hasStringValue “room light”, nên không phù hợp pattern hiện tại. Không thấy dòng light không có nghĩa ontology không mô hình ánh sáng. Đây là bài học về selection bias của query: đầu ra chỉ phản ánh những dữ liệu khớp pattern, không phải mọi thông tin graph biết.

Một chi tiết kiểm tra được bằng mắt: dòng đọc unitName trong screenshot không thấy dấu chấm kết thúc trước triple tiếp theo. Hồ sơ hiện có `research/bto_reproduction/paper_expected.json` đã chép điểm này và ghi rằng bản chép nhìn thấy không qua parser RDFLib 7.6.0, trong khi bản local được bổ sung dấu chấm qua parser. Điều đó **không chứng minh query gốc tác giả thất bại trong Stardog**; ảnh và bản đã chạy có thể khác, hoặc cần xác minh parser/nguồn gốc query. Phải giữ riêng bản chép ảnh và bản sửa để chạy.

Ảnh ghi 3 Results, 77 ms. Số dòng 3 là quan sát trực tiếp; 77 ms chỉ là thời gian UI của một lần chạy, không dùng làm benchmark có thể tái lập hay để so với Hình 10-11.

### I.9.2. Hình 10: thuộc tính mẫu và một vấn đề query-scope cụ thể

![BTO Hình 10: truy vấn thuộc tính và tám dòng kết quả](../assets/BTO_Fig_10.png)

Hình 10, trang 12, dùng SELECT DISTINCT, lấy sampleProperty, predicate p, value và unitName. Pattern đầu tiên là `?sample ?sp ?sampleProperty`; filter cho phép `?sp` bằng emmo:hasProperty hoặc bto:btoObjectProperty. Sau đó lấy hasStringValue hoặc hasNumericalValue, và dùng OPTIONAL để lấy unit được typed LengthUnit. Có ORDER BY ASC(sampleProperty).

Tám dòng hiển thị gồm:

| Dòng | Thuộc tính | Giá trị | Unit trong ảnh |
|---:|---|---|---|
| 1 | BatteryPartNumber1 | FS 3011-23 | ô trống |
| 2 | BatterySampleHeight1 | 23 | μm |
| 3 | BatterySampleLength1 | 50 | mm |
| 4 | BatterySampleWidth1 | 70 | mm |
| 5 | CurrentSpecification1 | 0.01 | fA |
| 6 | FormFactor1 | electrodes and separators without pouch foil housings | ô trống |
| 7 | HardwareModel1 | B2985A | ô trống |
| 8 | VoltageSpecification1 | 1000 | ô trống |

Có một vấn đề quan sát trực tiếp từ query: biến tên `?sample` **không có type constraint BatterySample**, cũng không ràng buộc vào ID mẫu. Tên biến không tạo ra type trong SPARQL. Kết quả vì vậy chứa hardware model và specifications cùng với thuộc tính của mẫu. Có thể các quan hệ subproperty và reasoning làm predicate khái quát nhìn được nhiều cạnh; nhưng không cần biết mọi inferred triple để thấy query đã không giới hạn subject là mẫu. Đây là một hạn chế query-scope đã chứng minh từ pattern hiển thị, chưa phải bằng chứng rằng chính ontology gán hardware spec sai cho BatterySample.

Một cải tiến giảng dạy là thêm type constraint và anchor vào mẫu thuộc phép đo cụ thể, sau đó lựa chọn predicate phù hợp theo model. Phải kiểm tra lại expected output; không được sửa query rồi tuyên bố vẫn “reproduce Hình 10” vì ý nghĩa query đã đổi.

OPTIONAL giúp giữ các thuộc tính không có unit, chẳng hạn mã part number. Nhưng phần OPTIONAL chỉ yêu cầu unit thuộc LengthUnit, trong khi cột fA lại xuất hiện cho CurrentSpecification1. Ảnh không đủ để biết nguyên nhân: cần audit type assertions, suy luận, imports và phiên bản graph. Không nên kết luận ngay fA đã bị model như đơn vị chiều dài; cũng không nên che khác biệt này bằng tự động sửa unit. Đây là một bất nhất giữa pattern nhìn thấy và loại kết quả cần giải thích bằng source/engine cụ thể.

Ô đơn vị trống ở giá trị 1000 không có nghĩa “1000 là vô thứ nguyên” hay thiết bị thiếu đơn vị. Văn xuôi cho biết nguồn 1000 V; screenshot riêng không hiển thị V. Khi lập expected từ ảnh, giữ ô trống và chỉ bổ sung ngữ cảnh văn xuôi ở trường provenance riêng. Ký hiệu μ trong ảnh raster cũng không đủ xác nhận Unicode U+03BC hay U+00B5 của literal gốc.

Ảnh ghi 8 Results, 144 ms. Bài không chứng minh 144 ms là thời gian ổn định của query, hay DISTINCT là nguyên nhân có đúng tám dòng. DISTINCT loại binding trùng nhau theo RDF terms, không đơn giản gộp mọi chuỗi nhìn giống nhau trong UI.

### I.9.3. Hình 11: hardware specifications và ngày hiệu chuẩn

![BTO Hình 11: truy vấn hardware và sáu dòng kết quả](../assets/BTO_Fig_11.png)

Hình 11, trang 12, bắt đầu bằng subject typed BatteryCharacterizationHardware. Nó lấy predicate bằng hasHardwareSpecification hoặc hasDateOfCalibration, rồi OPTIONAL đọc hasStringValue, hasNumericalValue hay foaf:name của đối tượng specification. Kết quả có sáu dòng: minimum current 0.01; model B2985A; loại Femto/Picoammeter and Electrometer/High Resistance Meter; nhà sản xuất Keysight Technologies; voltage specification 1000; calibration date 2020-01-25T00:00:00.

Tên resource voltage specification trong bảng bị cắt thành `bto:VoltageSpecificatio...`. Không khôi phục IRI đầy đủ chỉ từ ảnh; văn xuôi hoặc TTL là nguồn khác phải được dẫn riêng. Cột kết quả không có unit. Vì vậy 0.01 và 1000 trong hình cần được nối với mô tả 0,01 fA và 1000 V của Mục 6.1 khi diễn giải, nhưng không ghi thêm unit vào expected screenshot.

Ngày hiệu chuẩn được hiện trực tiếp ở cột hardwareSpecs, còn hai cột p/value của dòng đó trống. Đây là hệ quả dễ hiểu của OPTIONAL: nếu đối tượng là literal date thay vì một resource specification có property con, phần OPTIONAL có thể không bind p/value nhưng dòng ngoài vẫn tồn tại. Từ ảnh riêng chưa thể xác nhận datatype/timezone hay binding thực của các ô trống. Không có “RDF null” được chứng minh trong ảnh.

Một điểm cần giữ nguyên khi chép query: SELECT DISTINCT hiển thị `?hardwareSpecs` hai lần, dù bảng chỉ có một cột cùng tên. Query còn có ORDER BY ASC(hardwareSpecs). Hồ sơ local `paper_expected.json` ghi bản query cục bộ khác ảnh ở DISTINCT, projection và ORDER BY. Nếu số dòng giữa hai lần chạy lệch nhau, ORDER BY tự nó không loại dòng; DISTINCT chỉ là một khả năng khi có bindings thực sự giống nhau. Trước khi quy nguyên nhân, cần đối chiếu IRI, literal datatype/language, imports, ontology version và reasoning.

Ảnh ghi 6 Results, 294 ms. Ba hình 9-11 tổng cộng **17 dòng quan sát**; hồ sơ chép ảnh hiện có **65 ô, 6 ô trống, 1 tên bị cắt và 1 ô đơn vị có Unicode không xác định chắc chắn**. Các con số này mô tả expected ở mức hiển thị. Chúng không phải kết quả tái lập thành công, không chứng minh RDF-term parity và không đo sức mạnh ontology.

## I.10. Mục 6.3: availability, stack triển khai và reproducibility

Mục 6.3, trang 9, nêu RDF/RDFS/OWL, Stardog phiên bản 7, Java 1.8+ cho công cụ hỗ trợ, repository công khai và redirect tới TTL. Bài dùng [repository battery-testing-ontology](https://github.com/emmo-repo/battery-testing-ontology) và [dataset Zenodo](https://doi.org/10.5281/zenodo.11384737). Đây là nguồn để kiểm tra và phát triển, nhưng địa chỉ nhánh main không đóng băng toàn bộ môi trường bài báo.

Tái lập tối thiểu cần ghi hash PDF, snapshot ontology, ontology IRI/version IRI, toàn bộ imports, dataset/instance graph, prefix đầy đủ, ba query chính xác và engine/reasoning. Parser RDFLib chỉ trả lời bản query có hợp cú pháp theo parser đó hay không. Chạy query bằng RDFLib trên asserted graph không mặc nhiên tương đương Stardog SL với imports và reasoning bật.

Đối với workspace hiện tại, `paper_expected.json` có chính sách expected độc lập từ ảnh bài. Chương này sử dụng nó để giữ các unknowns, rồi đối chiếu lại trực tiếp Hình 9-11 trong PDF. Việc có file expected, hash hay parser check là chuẩn bị tốt cho reproduction, **chưa phải reproduction đã hoàn thành**. Chương cũng không thực thi lại toàn bộ pipeline BTO hoặc xác nhận một database snapshot gốc tác giả.

Một trường hợp cần thử sau này: tắt reasoning rồi chạy query generic về hardware; bật reasoning rồi chạy lại trên cùng graph. Nếu có thêm dòng, ghi từng binding và axiom hỗ trợ. Không được chỉ ghi “reasoning giúp nhiều hơn” vì nhiều kết quả hơn có thể là coverage mong muốn hoặc do query quá rộng. Cần hỏi thêm liệu tất cả kết quả có đúng scope của phép thử được yêu cầu hay không.

## I.11. Hai hình tổng hợp: taxonomy và toàn bộ instance graph

### I.11.1. Hình 12: inventory không thay thế definition

![BTO Hình 12: taxonomy lớp và thuộc tính](../assets/BTO_Fig_12.png)

Hình 12, trang 13, là hình khổ ngang tổng hợp classes, object properties và datatype properties. Caption nói phần in đậm là phần BTO định nghĩa, phần chữ thường đến từ ontology aligned. Các nhánh chính gồm environment/property/unit; hardware/specification; characterization method; holder/component; measurement parameter/process/property; sample/raw/prepared; sample property; calibration; trace data và voltage source.

Đọc hình này theo chiều từ lá lên gốc để biết reuse. CurrentData, VoltageData, TimeData thuộc TraceData. AlligatorClamps là specialization của BatteryConnector; HipotCable dưới Cable. Có Accuracy trong nhánh measurement-process property. Các sample properties xuất hiện thêm gồm BatteryChemistryType và BatteryElectrolyteType, bên cạnh manufacturer, part number, production date. Tức là taxonomy chứa khái niệm không được diễn giải riêng sâu trong bảy tiểu mục 5.1; không nên coi phần văn xuôi là inventory đầy đủ.

Phía object properties có các nhánh hardware và sample: hasBatterySampleProperty với hasBatteryManufacturer, hasCellForm, hasChemistryType, hasElectrolyteType, hasPartNumber; các predicate chuyên biệt nằm dưới hasProperty/hasHardwareSpecification theo phần hierarchy hiển thị. Phía datatype property có hasProductionDate. Hình cho biết bộ từ vựng có tổ chức, nhưng không cho đầy đủ domain/range, cardinality, disjointness, restriction hay annotation của từng IRI.

Ở taxonomy còn thấy Fixture = OutputCable và OutputCable = Fixture. Đây không nên được giảng như hai quy tắc khác nhau; đó có thể là cách UI thể hiện equivalence từ hai chỗ hierarchy. Muốn biết hệ quả thật cần source axioms. Nếu người học hỏi “đếm hộp vàng ra số class BTO”, câu trả lời là không hợp lệ: nhiều lớp aligned xuất hiện lặp ở các view, lớp tương đương có thể được thể hiện nhiều lần và màu riêng không phải nguồn đếm schema.

Không có bảng thống kê tổng số classes/properties/axioms hay logic expressivity trong bài. Vì vậy không tự bổ sung các con số này từ một repository version khác rồi gọi chúng là “metric bài báo”.

### I.11.2. Hình 13: đọc một graph lớn bằng sáu đường đi

![BTO Hình 13: các cá thể của tình huống thử separator](../assets/BTO_Fig_13.png)

Hình 13, trang 14, là đồ thị cá thể khổ ngang. Legend phân biệt instances bằng hình thoi; lớp BTO màu xanh dương, CHAMEO màu nhạt, EMMO màu vàng, Battery màu cyan và Electrochemistry màu xanh lá; quan hệ cũng có màu theo nguồn. Mục đích là nối các mẫu thiết kế của Hình 1-7 vào một scenario cụ thể.

**Đường đi 1: từ method tới nơi thực hiện.** BatteryCharacterizationMethod có task preparation và measurement, liên kết chameo:Lab. Lab có location và label liên quan Keysight; hình thể hiện “Keysight Laboratories Linz”. Method có comment giải thích optical quality control trong cell production không phát hiện được các lỗi nhỏ nhưng vẫn liên quan chất lượng separator. Đây là một lý do thử điện bổ sung kiểm tra quang học, không phải benchmark cho thấy optical inspection kém hơn bao nhiêu phần trăm.

**Đường đi 2: từ preparation tới holder.** BatteryHolder/Fixture có comment “Cable and alligator clamps”, chứa AlligatorClamps và HipotCable. Preparation có input/output liên hệ mẫu và temporary participant là hệ gá. Đây là thông tin kết nối thực tế, giúp một người khác biết mẫu không được đo “tự do” mà qua cáp và kẹp cụ thể.

**Đường đi 3: từ mẫu tới căn cước và geometry.** Sample có manufacturer “Freudenberg”, part number “FS 3011-23”, form factor “electrodes and separators without pouch foil housings”, width 70 mm, length 50 mm, height 23 μm. Ngày sản xuất được hình ghi dạng chuỗi “04/12/2018”. Chương giữ biểu diễn gốc, không tự gán quy ước tháng/ngày hoặc datatype. Part number định danh một loại hàng, không đủ thay cho serial của từng specimen nếu sau này có nhiều mẫu cùng loại.

**Đường đi 4: từ measurement tới parameter và thời gian.** Hình có MaxVoltage giá trị 450, SamplingTime 0.0001 và EndTime 1, cùng timestamp của phép đo hiển thị “10/08/2020 15:39:35”. Đây là các giá trị trên graph; hình không thể hiện unit cho tất cả parameter ngay tại cạnh, nên không mặc định mỗi số đã có RDF datatype/unit hợp lệ. Measurement còn có comment “Controlled by temperature chamber”. Comment này cung cấp ngữ cảnh nhưng chưa xác định rõ quy trình điều khiển nhiệt, setpoint hay stability tolerance.

**Đường đi 5: từ measurement tới hardware và environment.** Hardware ghi B2985A, loại Femto/Picoammeter and Electrometer/High Resistance Meter, manufacturer Keysight Technologies, current specification 0.01 fA, voltage specification 1000; hình ghi calibration date “25/01/2020”. Environment có 15, 102, 65 lần lượt gắn C, kPa, %, và AmbientLight bằng “room light”. Liên kết môi trường là metadata của phép thử, chưa là time series môi trường để phát hiện drift trong lúc đo.

**Đường đi 6: từ output tới dataset bên ngoài.** VoltageData, CurrentData và TimeData nối bằng hasDataset tới battery:BatteryTimeSeriesDataSet. Dataset có hasUriValue chỉ tài nguyên Zenodo Matlab hiển thị trong hình. Như vậy graph có thể tham chiếu file chứa mảng số thay vì nhét từng sample của trace vào RDF. Đây là lựa chọn kiến trúc hợp lý cho dữ liệu dày, nhưng URI không tự bảo đảm file còn truy cập được, checksum đúng, schema parse được hay ba trace đồng bộ.

Một điểm bằng chứng quan trọng: toàn cảnh Hình 13 không vẽ đầy đủ task calibration cùng VoltageSource như Hình 2. Nó có record ngày hiệu chuẩn của hardware. Vì vậy scenario graph minh họa chưa thể hiện mọi chi tiết mô hình calibration mà BTO cho phép. Mô hình có khả năng biểu diễn một quá trình và dataset instance đã thực sự dùng khả năng đó là hai vấn đề phải kiểm tra riêng.

## I.12. Mục 7: lập luận thảo luận và độ mạnh của bằng chứng

Mục 7, trang 10-12, đặt BTO trong số hóa MSE, nơi dữ liệu lab thường khó tìm, thiếu ngữ nghĩa chung và thiếu interoperability. Tác giả liên hệ các ontology nền/mức giữa để xử lý đa dạng lĩnh vực. Ý tưởng chính là đưa metadata có sẵn vào một framework có khái niệm và quan hệ, để tên trường có nghĩa ổn định hơn và dùng chung được.

Tác giả lập luận thông tin về environment, geometry và hardware hỗ trợ lab lên kế hoạch/thực thi thử điện, tăng hiệu quả và giảm thất bại/downtime. Đây là lợi ích hợp lý theo cơ chế: nếu biết thiết bị không đủ dải áp, có thể tránh một thiết kế thử không phù hợp. Nhưng bài không đo số thử thất bại giảm bao nhiêu, thời gian thiết kế giảm bao nhiêu hay downtime giảm bao nhiêu. Không nên biến phần thảo luận thành kết quả thực nghiệm định lượng.

| Mệnh đề | Bằng chứng bài cung cấp | Mức kết luận phù hợp |
|---|---|---|
| Metadata của phép thử có cấu trúc chung | Schema, figures 1-7/12 và graph 13 | Có mô hình ngữ nghĩa cụ thể để mô tả scenario |
| Có thể truy vấn môi trường/mẫu/hardware | Screenshots 9-11, 3/8/6 dòng | Có retrieval trên graph minh họa; query 10 cần chú ý scope |
| Ontology đáp ứng tiêu chí công cụ FAIR/pitfall | FOOPS! 100%; OOPS! không phát hiện pitfall | Công cụ kiểm tra đạt tại lần chạy được báo cáo |
| Phép đo có metrological traceability cao | Lớp calibration, hardware, accuracy và liên kết dữ liệu | Framework hỗ trợ biểu diễn; thiếu chuỗi chứng chỉ/uncertainty số để xác nhận đầy đủ |
| BTO cải thiện accuracy | Lập luận về thông tin cần cho test design | Chưa có so sánh định lượng accuracy trước/sau |
| BTO giảm chi phí, lỗi và downtime | Động cơ công nghiệp và discussion | Chưa có metric thực nghiệm đo mức giảm |
| BTO đánh giá SoH/second life | Định hướng tích hợp toàn chuỗi giá trị | Chưa có mô hình SoH/classification được đánh giá trong bài |

Điểm mạnh khoa học là scope được khai báo, mô hình có provenance của quá trình, reuse ontology có hierarchy và có dữ liệu tình huống từ công nghiệp. Điểm yếu là đánh giá còn thiên về cấu trúc, metadata và truy vấn minh họa; không có baseline, số lượng scenario nhỏ, thiếu metric đáp ứng đầy đủ CQs, thiếu đánh giá portability giữa engines và thiếu xác nhận ngữ nghĩa domain mappings. Đây là khoảng trống nghiên cứu có thể làm tiếp, không có nghĩa bài vô giá trị.

## I.13. Mục 8 và các phần cuối: kết luận, đóng góp và bối cảnh xuất bản

Mục 8 bắt đầu trang 12 và tiếp ở trang 15 sau hai hình khổ ngang. Bài kết luận BTO cung cấp framework biểu diễn và chia sẻ kết quả thử pin, nhờ alignment EMMO/BDO/EDO/CHAMEO. Các lợi ích an toàn, reliability và efficiency được đặt là mục đích cuối cùng và tiềm năng. Tác giả dự kiến mở rộng scenario, xem xét đưa một số yếu tố hoặc ontology lên mức miền, và liên hệ phát triển EMMO 1.0.0 còn được kỳ vọng hoàn thiện ở thời điểm viết. Đây là **kế hoạch lịch sử của bài**, không phải trạng thái EMMO hiện nay.

CRediT, trang 15, cho thấy đóng góp kết hợp học thuật và công nghiệp: Del Nostro có methodology/validation/visualization; Goldbeck có conceptualization/supervision/project administration; Kienberger có conceptualization/resources/funding và validation; Moertelmaier có data curation/resources; Pozzi có investigation/validation; Al-Zubaidi-R-Smith có software/resources/investigation/data curation; Toti có conceptualization/methodology/software/supervision cùng viết và validation. Phân công này giúp hiểu provenance của thiết kế, nhưng không dùng author contribution làm bằng chứng thay cho test.

Declaration of competing interest nói không có xung đột đã biết có thể ảnh hưởng công trình. Acknowledgments nêu NanoMECommons, grant **952869**, và DigiCell, grant **101135486**, cùng cảm ơn Amin Moradpour cung cấp dữ liệu điện áp cao. Data availability chỉ rằng ontology và instances của sample scenarios có sẵn ở các liên kết bài. References, trang 15-16, là đường dẫn sang kiến thức characterization, thử điện, FAIR và kỹ thuật ontology; không phải toàn bộ kết quả của tài liệu được dẫn đều đã được BTO tái kiểm nghiệm.

## I.14. Ví dụ giảng dạy có lời giải: từ mẫu tới dữ liệu xử lý

Ví dụ sau bổ sung một quy trình học dựa trên scenario bài, không phải bản chép pipeline tác giả. Ta có một mẫu separator thuộc dry stack, thickness 23 μm, mặt phẳng 70 × 50 mm, và một B2985A có nguồn 1000 V. Người học cần chuẩn bị record đủ để người khác hiểu một lần thử.

**Bước 1: xác định đúng specimen.** Tạo một ID mẫu riêng, ghi part number FS 3011-23, manufacturer và geometry với units. Nếu có ba specimen cùng mã sản phẩm, ba ID cá thể vẫn phải khác nhau. Không suy ra chemical composition hay single/multi-layer từ part number nếu chưa có metadata miền. CQ6 là ngoài phạm vi riêng BTO, nên dùng BDO/BattINFO hoặc nguồn thiết kế phù hợp khi cần.

**Bước 2: xác định thiết bị vật lý và capabilities.** Model B2985A và manufacturer chưa đủ định danh máy. Ghi thêm ID tài sản/serial bằng extension phù hợp. CurrentSpecification 0,01 fA là spec tối thiểu bài nêu; VoltageSpecification 1000 V là khả năng nguồn. Đừng biến một spec thành actual reading.

**Bước 3: ghi hiệu chuẩn có thể kiểm tra.** Dùng CalibrationForBatteryCharacterization để gắn hardware, voltage reference source và calibration output. Trong bài, Hình 13 có ngày hiệu chuẩn; ví dụ học mở rộng để hỏi dải, sai số, provenance chuẩn và thời hạn. Nếu chỉ có ngày, câu trả lời cho “đủ chứng minh traceability chưa” là chưa. Chuỗi cần có bằng chứng đáp ứng mục đích phép đo.

**Bước 4: ghi preparation và fixture.** Xác định cáp, kẹp alligator và holder, tạo preparation task cho lần cấu hình. Raw/prepared phải nối đúng state transition. Nếu thay cáp giữa hai phép đo, tạo record cấu hình tương ứng. Không ghi “ambient pressure 102 kPa” thay cho lực ép fixture. Nếu muốn nghiên cứu áp lực ép, mở rộng model và đo đại lượng riêng; CQ9 vẫn là ngoài scope hiện tại.

**Bước 5: cấu hình và environment.** Ghi parameter MaxVoltage 450, SamplingTime 0,0001 và EndTime 1 từ graph ví dụ, rồi chỉ định unit hợp lệ trong thực thi. Trong tính toán giảng dạy, **giả sử** sampling time là giây, end time là 1 giây và đo đều không thiếu mẫu. Khi đó số khoảng lấy mẫu là 1/0,0001 = 10.000. Nếu lưu cả thời điểm t=0 lẫn t=1 s thì có 10.001 điểm; nếu chỉ một đầu biên thì khác. Đây là phép tính giả định, không phải số hàng dataset đã kiểm tra. Nó dạy vì sao chỉ ba parameter chưa đủ quyết định chính xác shape file.

**Bước 6: thực hiện measurement và xuất traces.** Liên kết measurement với sample, hardware, preparation liên quan, operator/lab/environment. VoltageData, CurrentData, TimeData dẫn tới dataset. Kiểm tra hash, format, units, missing values, đồng bộ trace và timestamps bằng công cụ dữ liệu. Nếu graph có cả ba loại TraceData nhưng file thiếu TimeData, kiến trúc đã có metadata mà nguồn dữ liệu chưa đáp ứng contract.

**Bước 7: xử lý dữ liệu trong một record mới.** Ví dụ có thể trừ offset hiệu chuẩn, tính một đặc trưng dòng rò, rồi áp ngưỡng chất lượng. Đây là **bổ sung ngoài mô hình ứng dụng hiện tại của bài**, nên cần mô tả software version, thuật toán, input/output và rule. CHAMEO được bài chỉ ra có thể hỗ trợ post-processing; CQ11 vẫn không có classifier good/medium/bad trong BTO. Không gán nhãn đạt chỉ từ schema nhất quán.

**Bước 8: trả lời truy vấn với claim giới hạn.** Từ graph có thể nói mẫu S được đo bằng máy H trong environment E, với parameter P và output D. Nếu rule đã xác nhận và dataset xử lý đủ, mới nói classifier C gán nhãn cho S theo rule/version cụ thể. Câu “S chắc chắn an toàn khi vận hành xe điện” đòi hỏi bằng chứng vượt rất xa một phép thử separator này.

## I.15. Phản ví dụ và bài kiểm tra hiểu thật

1. **Cùng model, khác hiệu chuẩn.** Hai máy B2985A cùng model, một máy có record hiệu chuẩn cũ. Query theo model trả cả hai; gộp chúng thành một hardware là sai định danh. Giải pháp là phân biệt individual và model/specification.
2. **Có pressure nhưng sai vai trò.** Ambient pressure là 102 kPa; người dùng hỏi fixture có ép 102 kPa không. Không suy ra được. Cần đại lượng tải/áp lực tại fixture riêng và phương pháp đo.
3. **Không có light trong Hình 9.** Không kết luận graph không biết light. Query lấy numerical values, còn Hình 13 ghi room light bằng string.
4. **Query tên sample nhưng trả hardware.** Tên biến ?sample không đảm bảo subject là BatterySample. Thêm type và experiment anchor, rồi kiểm tra expected mới.
5. **FOOPS! đạt 100% nhưng uncertainty chưa có.** Hai kết luận này hoàn toàn tương thích. Một công cụ đánh giá metadata ontology không thay thế uncertainty budget của phép đo.
6. **Trace có URI nhưng file hỏng.** Link dataset có thể tồn tại trong graph dù file không parse được hoặc đã thay đổi. Cần integrity/shape checks bên ngoài schema.
7. **Thiết bị có 1000 V nên chạy 1000 V.** Sai. Hình 13 ghi cấu hình MaxVoltage 450, tách biệt với capability. Không tự suy ra actual waveform bằng một parameter.
8. **Sáu dòng giống Hình 11 nên reproduction xong.** Chưa. Cần RDF terms, imports, engine/reasoning và query đúng phiên bản; chuỗi hiển thị giống không đảm bảo IRI/datatype/language giống.

**Câu hỏi 1:** BTO là domain ontology hay application ontology theo bài? **Đáp án:** Application ontology cho thử pin; tác giả xem xét khả năng đưa yếu tố lên domain level trong tương lai.

**Câu hỏi 2:** Tại sao CQ1 có Yes nhưng impedance chưa được xét? **Đáp án:** Yes đánh dấu phạm vi của câu hỏi có phần được mô hình, không bao phủ mọi đại lượng liệt kê. Bảng chú thích rõ power/impedance/capacitance chưa nằm trong BTO tại thời điểm bài.

**Câu hỏi 3:** Truy vấn hardware dùng hasHardwareSpecification có thể thấy hasVoltageSpecification nhờ đâu? **Đáp án:** Nhờ subproperty hierarchy, nếu axioms/imports và reasoning được dùng đúng; cần phân biệt inferred với asserted relation khi audit.

**Câu hỏi 4:** Hình 2 chứng minh thiết bị đã được hiệu chuẩn đúng chưa? **Đáp án:** Nó chứng minh thiết kế có cấu trúc mô tả process/participants/output. Muốn xác nhận một thiết bị cụ thể cần instance evidence, dải, chuẩn, uncertainty và điều kiện phù hợp.

**Câu hỏi 5:** Sự tương đương Fixture/OutputCable nên xử lý thế nào? **Đáp án:** Ghi nhận cam kết mạnh trong hình, mở source/definition/versions để kiểm tra semantics và consequences. Chưa đủ để kết luận ontology file lỗi, nhưng đủ để đặt một vấn đề audit cụ thể.

**Câu hỏi 6:** Tại sao OPTIONAL quan trọng ở Hình 11? **Đáp án:** Nó giữ dòng calibration date dù không có property con p/value. Nếu thay bằng mandatory join, có thể mất dòng ngày và làm người dùng tưởng không có thông tin hiệu chuẩn.

**Câu hỏi 7:** Điểm yếu lớn nhất trong chứng minh hiệu quả của BTO là gì? **Đáp án:** Các kết quả chủ yếu là structural/metadata checks và retrieval một scenario. Bài chưa đo lợi ích downstream, hiệu quả kinh tế, độ đúng classification hay cải thiện phép đo bằng benchmark có baseline.

**Bài teach-back:** Trong năm phút, hãy kể một lần đo separator theo sáu vai trò: specimen, preparation/fixture, calibration, hardware, measurement/environment/parameters, traces/dataset. Sau đó nói riêng một điều BTO trả lời được và một điều cần mô hình bổ sung. Một lời giải đạt yêu cầu phải nêu được “biểu diễn được record” khác “record đủ chứng minh phép đo chính xác”, và không biến nhãn good/medium/bad hay SoH thành đầu ra đã được bài xác nhận.

**Kết luận học tập:** Sau chương này, người học cần đọc được từng cạnh quan trọng trong 13 hình và hiểu mọi loại trừ của 11 CQs. Giá trị thực của BTO là một cấu trúc nối ngữ cảnh phép thử điện với dữ liệu và ontology miền. Muốn dùng nó cho nghiên cứu mạnh hơn, bước tiếp theo là xác nhận mappings, đóng băng phiên bản, kiểm thử CQs, kiểm tra dataset và đánh giá một nhiệm vụ downstream có tiêu chí độc lập.
