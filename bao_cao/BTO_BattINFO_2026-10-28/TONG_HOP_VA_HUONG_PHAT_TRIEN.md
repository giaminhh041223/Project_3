# BTO và BattINFO: kết quả tái lập và hướng phát triển

Ngày báo cáo: 28/10/2026. Tài liệu này dùng cùng phần đọc toàn văn, ảnh gốc và demo trong gói. Hai nguồn chính là Del Nostro và cộng sự, *Battery testing ontology*, Computers in Industry 164 (2025), DOI [10.1016/j.compind.2024.104203](https://doi.org/10.1016/j.compind.2024.104203), và Clark và cộng sự, *Toward a Unified Description of Battery Data*, Advanced Energy Materials 12 (2022), 2102702, DOI [10.1002/aenm.202102702](https://doi.org/10.1002/aenm.202102702). Năm 2025 của BTO là năm tập/tạp chí; bài có ngày online 08/11/2024. Clark có bản quyền/nội dung soạn năm 2021 và thông tin xuất bản năm 2022.

## 1. Luận điểm chính để trình bày

BTO cung cấp cách mô tả quá trình thử: mẫu nào, phương pháp nào, thiết bị gì, hiệu chuẩn/chuẩn bị ra sao, điều kiện môi trường nào và đầu ra dữ liệu nào. BattINFO cung cấp cách phân biệt bản thể của pin, cell/pack, thành phần điện hóa, đại lượng, đơn vị và quan hệ mô hình. Kết hợp hai nguồn tạo nền để kiểm tra một phát biểu kỹ thuật có đúng đối tượng, có đủ điều kiện so sánh và có bằng chứng hay chưa.

Hai bài không công bố phép thử đối chứng chứng minh ontology giảm bao nhiêu phần trăm chi phí điều độ BESS. Demo mới của dự án kiểm tra một giả thuyết ứng dụng: chuẩn hóa và kiểm tra ngữ cảnh có thể ngăn đầu vào sai đi vào cùng một bộ điều độ. Mức cải thiện phụ thuộc lỗi dữ liệu và khả năng baseline. Nếu baseline rule-based có cùng dữ liệu, phép đổi đơn vị, kiểm tra ngữ cảnh và bộ điều độ, ta kỳ vọng hai phương án cho cùng lịch vận hành. Sự tương đương này là đối chứng quan trọng, không phải thất bại của ontology.

Hai trích đoạn ngắn từ chính bài báo giúp giữ đúng ý tác giả: BTO nói về “representing knowledge in electrical battery testing and quality control” (abstract, PDF trang 1). Clark đặt mục tiêu “chemistry-neutral formalized description of batteries” (§4.1, PDF trang 11). Các phần tiếng Việt dưới đây là diễn giải/phân tích, không thay chữ trong ảnh gốc.

## 2. Chuỗi giải thích từ hình gốc đến triển khai

### 2.1. BTO biểu diễn một phép thử có ngữ cảnh

Đọc Hình 1 trang 5 theo thứ tự: BatteryCharacterizationMethod là phương pháp tổng thể; hasTask nối các bước; CalibrationForBatteryCharacterization, BatterySamplePreparation và BatteryMeasurementProcess chuyên biệt hóa các lớp của CHAMEO. hasNext mô tả quan hệ thứ tự giữa bước. Một quan hệ thứ tự trong ontology chưa tự thực thi lịch điều khiển hay kiểm tra timestamp ngoài đời.

Hình 4 trang 7 là hình quan trọng nhất để nối với hướng nghiên cứu. Một phép đo liên quan mẫu, thiết bị, môi trường, operator/lab, accuracy, tham số và trace đầu ra. Khi một bảng chỉ chứa giá trị 740, lớp này yêu cầu tìm thêm đại lượng, đơn vị, đối tượng và điều kiện. Tuy vậy, nhiều trường có mặt trong schema không có nghĩa mỗi cá thể thử nghiệm công khai đã có đủ trường đó.

Hình 5, 6, 7 lần lượt tách môi trường, đặc tính thiết bị và đặc tính mẫu. Không trộn giới hạn của tester với kết quả của mẫu. Nguồn áp tối đa 1000 V mô tả năng lực thiết bị, khác điện áp thực sự áp vào một lần thử. BTO mô tả thông tin cần để chọn và hiểu phép thử; luật chọn điện áp hoặc kết luận mẫu đạt cần nguồn/rule riêng.

Use case ở mục 6 là thử cao áp separator trong dry cell stack trước bơm điện giải. Bài nêu separator 70 x 50 mm, dày 23 micromet, thiết bị Keysight B2985A, nguồn nội 1000 V, mức thông số dòng nhỏ nhất 0,01 fA, môi trường 15 độ C và độ ẩm 65% (PDF trang 8-9). Những con số này thuộc use case gốc, không chuyển thành giới hạn vận hành BESS. Hình 13 có caption gọi sample discharge test trong khi mục 6 nói high-voltage separator test; báo cáo giữ nguyên hình và ghi nhận khác biệt biên tập ấy.

### 2.2. BattINFO mô tả nghĩa của đối tượng và đại lượng

Hình 2 (PDF trang 7, article trang 5) phân biệt top/middle/domain/application ontology. Tái sử dụng thuật ngữ giúp giao tiếp giữa hệ thống, nhưng phải chọn đúng release và kiểm tra quan hệ chứ không chỉ ghép tên giống nhau. BTO dùng CHAMEO, EMMO, battery và electrochemistry trong một hệ sinh thái có thể chứa nhiều phiên bản.

Hình 5 (PDF trang 13, article trang 11) và phần 4.1.1-4.1.4 giải thích tại sao định nghĩa chung cần tránh phụ thuộc một hóa học cụ thể. Điện cực không bắt buộc luôn có cấu trúc composite của pin lithium-ion. Cell, pack và electrochemical cell là các đối tượng khác nhau. Quan hệ thành phần trong tài sản cụ thể cần bằng chứng nhận dạng và cấu hình, không suy ra chỉ vì cùng tên battery.

Khái niệm separator đặc biệt hữu ích khi ghép hai bài: Clark phân biệt vật liệu ngăn cách với vùng tạo kết nối ion, dùng ion bridge cho vùng chức năng (PDF trang 14). Mẫu separator khô trong BTO và thành phần chức năng của cell đã điền điện giải không tự động đồng nhất. BVCO phân biệt fabricated electrode với electrode có vai trò chức năng khi tiếp xúc điện giải (PDF trang 19). Đây là một ví dụ rõ về trạng thái/quá trình làm thay đổi cách phân loại.

Hình 7 (PDF trang 15, article trang 13) nối Measurement, MeasurementResult, physical quantity, numerical part và reference unit. Số đọc có thể được mô tả bằng quantity và unit, nhưng giá trị đúng cú pháp chưa chứng minh cảm biến đúng, đã hiệu chuẩn, hay phép đo phù hợp đối tượng. Hình 3 trang PDF 9 liên kết thế giới vật lý, đo đạc và mô hình; một màn hình 3D chỉ là một phần biểu diễn của chuỗi ấy.

Hình 8 (PDF trang 17, article trang 15) biểu diễn đại lượng kết nối Nernst và Butler-Volmer qua thế quá áp và thế cân bằng. Mô tả phương trình trong ontology giúp phát hiện biến/đơn vị/phụ thuộc cần có; solver số và các tham số vật liệu vẫn phải được triển khai và kiểm định riêng. Demo điều độ không giải hai phương trình này và không nên trình bày như một mô phỏng điện hóa của paper.

Lưu ý khi trích nghĩa điện hóa: câu ở PDF trang 13 gán oxidation với cathode và reduction với anode bị đảo so với quy ước điện hóa; ngay sau đó bài mô tả đúng positive electrode là cathode lúc xả và anode lúc sạc. Phần trình bày dùng oxidation tại anode và reduction tại cathode, đồng thời giải thích vai trò đổi theo chế độ sạc/xả. Giữ ảnh gốc không đồng nghĩa sao chép một lỗi diễn đạt vào mô hình mới.

## 3. Tái lập được điều gì ở dự án hôm nay?

### 3.1. Kết quả BTO

Bộ BTO công khai được khóa commit c4bcc82580861e18d08a6e3bebe893caf4c8c314. Replay mới chạy RDFLib và RDFS strict literals trên tệp B local, ghi kết quả riêng trong audit/bto. Không chạy Stardog SL giống tác giả.

| Hình | Dòng ảnh bài báo | Dòng trả về | Dòng kỳ vọng khớp | Diễn giải |
|---|---:|---:|---:|---|
| 9 | 3 | 3 | 3/3 | Khớp theo chính sách chuỗi hiển thị của dự án |
| 10 | 8 | 9 | 7/8 | Thiếu đơn vị fA ở một binding, thêm binding HardwareType1 |
| 11 | 6 | 6 | 6/6 | Khớp theo chính sách hiển thị, vẫn khác engine so với paper |

Hình 10 không có nghĩa hệ thống chỉ trả bảy dòng: có chín dòng thực tế, bảy dòng khớp với tám dòng kỳ vọng. Dòng đơn vị trống và đơn vị fA khác nhau; không tự điền fA vào dữ liệu hoặc xóa HardwareType1 để ép ảnh giống bài. Query khá rộng có thể kéo thông số thiết bị vào tập đang được diễn giải như thuộc tính mẫu.

Biến thể Hình 11 thêm DISTINCT và ORDER BY gần ảnh hơn, nhưng đã bỏ projection trùng ?hardwareSpecs nên chưa phải bản query byte-identical. Kết quả khớp bảng ảnh cũng chưa xác nhận mọi RDF term, language tag hoặc toàn bộ 11 competency questions.

Table 1 của BTO liệt kê 11 CQ, tác giả đánh dấu 8 Yes và 3 No. CQ6 về cấp mẫu cell/module/pack thuộc domain ontology, CQ9 về ảnh hưởng áp suất lên kết quả cần xử lý toán trên dữ liệu, CQ11 về phân loại tốt/trung bình/xấu nằm ngoài phần đã mô tả. Đây là phân loại phạm vi, không phải một benchmark 8/11 đã kiểm thử thành công.

Các giới hạn đang mở gồm một import chưa giải quyết và ba IRI không khớp trong tập imports lịch sử. B nguyên trạng và typed overlay có kết quả HermiT khác nhau nên phải ghi theo cấu hình. Schema hình 4 nói equivalentClass với BatteryMeasurement, trong khi artifact B khóa commit khai báo subClassOf cho cặp này. Những chi tiết đó cho thấy cần đối chiếu paper, schema dự định và tệp chạy thực tế riêng.

### 3.2. Pilot BattINFO/EMMO ở Oxford

Pilot T15 hiện hành là 139 triple cho một record metadata, query sáu dòng. Năm số từ ExampleDC_C1.ch[839] và một phát biểu capacity 740 mAh từ README có provenance riêng. Record locator là index do dự án đặt; C1 chưa xác lập serial Cell1 hoặc chế độ 1-C.

Giá trị q=345,193 mAh mô tả điện lượng tích lũy của nhánh sạc tại record, không tự là dung lượng đầy đủ, RatedCapacity hoặc SoH. Con số 740 mAh trong README chưa đủ để gán manufacturer-rated capacity dưới điều kiện định mức. T=40,663 giữ raw vì chưa biết vị trí cảm biến cell hay buồng; ngữ cảnh nghiên cứu buồng 40 độ C là phát biểu riêng. Cell Oxford và hồ sơ pack BYD không có bằng chứng quan hệ thành phần vật lý với nhau.

Pilot tham chiếu IRI lớp BattINFO/EMMO đúng snapshot nhưng không nạp full closure, không phải instance model EMMO đầy đủ hay ontology BESS hoàn chỉnh. Ba negative checks của pilot là kiểm tra giới hạn nhỏ, chưa phải benchmark hoặc chứng nhận an toàn.

## 4. Thiết kế so sánh ontology và rule-based

### 4.1. Câu hỏi kiểm chứng được

RQ-A: Dưới cùng dữ liệu đúng và cùng bộ điều độ, adapter ontology có tạo lịch và chi phí bằng baseline chuẩn hóa không? RQ-B: Với schema/đơn vị/ngữ cảnh thay đổi, mỗi phương án phát hiện và giải thích lỗi nào? RQ-C: Chi phí thêm của RDF/query có đổi lấy khả năng tái sử dụng mapping, provenance và giảm công sức cập nhật khi thêm nguồn không?

Không đặt giả thuyết rằng dùng RDF luôn tốt hơn mọi rule-base. Các phép đổi W/kW, Ah/mAh, timestamp và kiểm tra scope đều có thể lập trình bằng Python/SQL/JSON. Giá trị cần đánh giá của ontology là cách chia sẻ ngữ nghĩa và quản lý liên kết qua nguồn, chứ không độc quyền việc viết một if-statement.

### 4.2. Ba đối chứng

| Nhánh | Đầu vào | Tiền xử lý | Bộ điều độ |
|---|---|---|---|
| Rule-base thô | Payload nguồn | Giả định field/unit cố định | Chung |
| Rule-base chuẩn hóa | Cùng payload và metadata | Mapping, đổi đơn vị, kiểm ID/scope/thời gian/thiếu | Chung |
| Ontology | Cùng payload và metadata biểu diễn RDF | Truy vấn SPARQL, mapping tường minh, cùng chính sách kiểm tra | Chung |

Nhánh thô giúp minh họa lỗi tích hợp. So sánh mạnh để kết luận lợi ích ontology là nhánh chuẩn hóa. Nếu cung cấp metadata cho ontology nhưng giấu khỏi baseline, hoặc thay cả thuật toán tối ưu cùng lúc, ta không còn biết cải thiện đến từ đâu.

### 4.3. Kịch bản và chỉ số

Dữ liệu demo là fixture tổng hợp cho bốn rack, một ngày với 96 bước 15 phút. Nguồn tải/PV/giá, SoC ban đầu, giới hạn công suất/năng lượng và hiệu suất có giá trị khai báo trong mã. Chúng là giả định nghiên cứu, không phải thông số BTO, Oxford hay BYD. Các kịch bản gồm dữ liệu chuẩn, thay schema/đơn vị, thiếu căn cứ cho một đại lượng và thông tin sai phạm vi hoặc quá hạn.

Đo năng lượng phục vụ/không phục vụ, chi phí điện, đỉnh công suất lưới, vi phạm ràng buộc và số lần từ chối. Chi phí chỉ có ý nghĩa khi dịch vụ và ràng buộc cùng đạt. Một phương án từ chối dispatch có thể tốn ít tiền nhưng không vì vậy tối ưu hơn. Thời gian adapter được đo riêng với solver, kèm máy/cấu hình và số lần đo. Thời gian một lần chạy chỉ là minh họa, không đủ cho kết luận hiệu năng hệ thống.

Đầu ra 3D đọc lịch đã tính, cho phép xem từng thời điểm, SoC/công suất rack và lý do lựa chọn hay từ chối. Geometry phục vụ giải thích asset và dòng năng lượng; không mô phỏng trường nhiệt, điện áp từng cell, suy giảm tuổi thọ hoặc đặc tính điện hóa được kiểm định. Tên gọi chính xác ở giai đoạn này là mô phỏng minh họa 3D có truy vết ngữ nghĩa.

## 5. Hướng phát triển có thể bảo vệ trước hội đồng

### 5.1. Đóng góp ưu tiên: hồ sơ kỹ thuật có điều kiện và bằng chứng

Một phát biểu kỹ thuật nên liên kết subject ID/cấp cell-pack-hệ, quantity kind, value/unit gốc, loại giá trị công bố hay đo, phương pháp, thời gian/chu kỳ/chế độ, môi trường, thiết bị và nguồn/locator. Phát biểu không gắn thẳng một số capacity lên mọi đối tượng gọi là battery. Các phần còn thiếu giữ trạng thái unknown.

Đầu ra kiểm tra dùng các trạng thái consistent_with_checked_rules, inconsistent, insufficient_evidence và not_comparable. Cùng đại lượng nhưng khác nhiệt độ, C-rate hay chu kỳ chưa đủ để gọi mâu thuẫn. Ngược lại, số khớp nhau nhưng thuộc cell khác cũng không xác lập nhất quán của một tài sản cụ thể.

CQ mở rộng nên chốt 4-6 câu hỏi: giá trị thuộc đối tượng nào; công bố hay đo; nguồn và điều kiện là gì; hai giá trị có thể so sánh không; lỗi đơn vị/scope nào; và cần bổ sung bằng chứng gì. Mỗi CQ có query, expected output độc lập và ca lỗi/thiếu trước khi tăng số lớp hay thêm LLM.

### 5.2. Thực nghiệm đủ mạnh

Tách bộ phát triển và bộ đánh giá theo nguồn/cấu hình lỗi, có oracle được người đọc nguồn xác lập độc lập. Đối chứng tối thiểu gồm rule-base/JSON chuẩn hóa, RDF không inference, RDF với inference được chọn và pipeline có kiểm tra ngữ cảnh/bằng chứng. Giữ dữ liệu, rule, ngân sách tính và output schema bằng nhau.

Đánh giá precision/recall theo từng nhóm lỗi, tỷ lệ kết luận sai khi thiếu bằng chứng, tỷ lệ từ chối hợp lý và tỷ lệ từ chối dư. Đo thêm số mapping/rule cần sửa khi thêm vendor hoặc phiên bản ontology mới, thời gian bảo trì và khả năng truy ngược từng kết luận. Số triple/lớp và ảnh 3D đẹp không phải chỉ số chứng minh đóng góp khoa học.

Với thử nghiệm vận hành tiếp theo, cố định optimizer và plant trước, chạy nhiều ngày/hạt giống/mức lỗi, so paired metrics và khoảng tin cậy. Phân tích ablation bỏ unit normalization, bỏ scope check, bỏ provenance hay bỏ inference để biết thành phần nào tạo khác biệt. Chỉ dùng thông số giới hạn có nguồn và được xác nhận khi chuyển sang dữ liệu thiết bị thực.

### 5.3. Lộ trình gần

Giai đoạn đầu khóa version/query/import và giữ sai khác BTO có thể tái hiện. Sau đó hoàn thiện mô hình assertion-context-evidence và một hồ sơ pack tham chiếu riêng. Bổ sung shapes/validator cho các CQ đã chốt, oracle độc lập và baseline JSON trước khi triển khai LLM. Cuối cùng mới mở rộng telemetry, optimizer và thử nghiệm tích hợp có dữ liệu vận hành phù hợp.

LLM nếu dùng nên đề xuất cấu trúc/query và diễn giải kết quả có nguồn. Validator thực thi quy tắc quyết định trạng thái, còn LLM không tự đặt giới hạn kỹ thuật hay tạo nhãn chuẩn. Hướng 3D và tối ưu vận hành là phần mở rộng mới của yêu cầu hôm nay, không thay đổi bằng chứng rằng phạm vi dự án đã hoàn thành trước đó là tái lập/mapping/pilot.

## 6. Câu trả lời ngắn cho phần hỏi đáp

**Tại sao cần ontology nếu rule-base cũng đổi đơn vị được?** Rule-base có thể đạt kết quả tương đương trên tập dữ liệu cố định. Ontology có ích khi cần chia sẻ định nghĩa, nối nhiều nguồn và truy vết lý do qua vòng đời dữ liệu. Ta phải đo công sức mở rộng/bảo trì và chất lượng phát hiện lỗi, không chỉ chi phí điện.

**Ontology tối ưu bằng cơ chế nào?** Adapter chuyển phát biểu đủ căn cứ thành đầu vào chuẩn và chặn trường sai hoặc chưa rõ. Optimizer giải bài toán trên đầu vào ấy. Nếu đầu vào/constraints/objective giống nhau, lịch tối ưu phải tương đương.

**Đã tái lập trọn hai bài chưa?** Đã đọc toàn văn hai bản chính và đối chiếu hình/bảng. BTO tái lập chức năng một số truy vấn bằng engine khác, còn sai khác Hình 10 và imports. BattINFO là bài review/nền tảng, pilot hiện chỉ dùng một phần thuật ngữ; chưa tái tạo full ontology release hay kiểm chứng toàn bộ suy luận.

**3D có phải Digital Twin thực chưa?** Hiện là mô phỏng tổng hợp ngoại tuyến. Để gọi là twin của một tài sản cần nhận dạng tài sản, model/tham số được kiểm định, telemetry có provenance, đồng bộ trạng thái và tiêu chí sai số. Demo chưa cung cấp các bằng chứng đó.

**FOOPS 100% có chứng minh phép đo/ontology đúng không?** Đây là kết quả tác giả báo cáo về FAIR ở thời điểm bài. Nó không thay kiểm tra entailment, đầy đủ cá thể, tính đúng vật lý hay an toàn điều khiển. Không nói đã chạy lại FOOPS/OOPS hôm nay.

**Ảnh có được dựng lại không?** 23 hình và 5 bảng được trích trực tiếp từ hai PDF, giữ nguyên nội dung. Manifest ghi trang, vùng crop và hash; script kiểm pixel ảnh với một lần render mới của PDF nguồn. Nhận xét tiếng Việt và đồ họa demo được ghi riêng.

**Supporting Information đã đọc hết chưa?** Chưa có toàn văn SI riêng của Clark. Phạm vi đọc đầy đủ gồm main article 26 trang cộng hai trang bìa của PDF, 10 hình và 4 bảng trong main text. Không khẳng định đã phân tích Tables S1-S5.
