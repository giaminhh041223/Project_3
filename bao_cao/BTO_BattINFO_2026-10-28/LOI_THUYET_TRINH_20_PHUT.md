# Lời thuyết trình 20 phút


## 01. BTO và BattINFO (00:00-00:30)

Trong 20 phút, tôi trình bày cách hai bài tổ chức tri thức pin và bằng chứng thử nghiệm, kết quả tái lập đang có, sau đó minh họa hướng ứng dụng bằng mô phỏng 3D. BTO là bài nền cho quy trình thử nghiệm. BattINFO là nguồn thuật ngữ và mô hình miền. Các kết quả vận hành ở demo là dữ liệu tổng hợp của dự án.
Nguồn chính: Del Nostro et al., Computers in Industry 164 (2025), 104203, DOI 10.1016/j.compind.2024.104203. Clark et al., Advanced Energy Materials 12 (2022), 2102702, DOI 10.1002/aenm.202102702.

## 02. Phạm vi bằng chứng (00:30-01:15)

Tôi đã đọc hai bản chính cùng nhóm phân tích độc lập. PDF Clark có 28 trang, gồm bìa DTU và một trang quảng cáo trước 26 trang article. Phụ lục Supporting Information riêng của Clark chưa thu nhận nên không khẳng định đã đọc Tables S1-S5. Bài Linked Battery Data 2024 chỉ là tài liệu ứng dụng bổ sung, không thay bài Clark 2022. Hai bài chính cung cấp nền mô hình và truy xuất tri thức, chưa có đối chứng định lượng về tối ưu điều độ BESS.
Locator: BTO PDF 1-16. Clark PDF 3-28 tương ứng article 1-26. SOURCE_MANIFEST.json kiểm 28 crop gốc.

## 03. Quy trình thử nghiệm trong BTO (01:15-02:15)

Bắt đầu từ BatteryCharacterizationMethod ở giữa. Quan hệ hasTask nối phương pháp với ba nhóm bước: chuẩn bị mẫu, hiệu chuẩn và phép đo. Các lớp màu xanh là phần chuyên biệt của BTO, các lớp màu vàng thuộc CHAMEO. Quan hệ hasNext thể hiện thứ tự dự định giữa những bước. Đây là tri thức có thể tái sử dụng giữa các hệ thử; để kiểm tra một lần chạy thực có tuân thủ thứ tự hay không cần thêm timestamp và luật xác nhận. Không đồng nhất một cạnh thứ tự trong sơ đồ với bộ điều khiển tự động đã thực thi.
Hình nguyên bản: assets/BTO_Fig_01.png. DOI 10.1016/j.compind.2024.104203, CC BY-NC-ND 4.0.

## 04. Ngữ cảnh của một phép đo (02:15-03:30)

Tâm sơ đồ là BatteryMeasurementProcess. Đi theo từng cạnh đến mẫu, thiết bị, môi trường, độ chính xác, tham số và trace đầu ra. Cùng một số điện áp có thể là tham số phép đo hoặc thông số nguồn áp của thiết bị; hai loại phát biểu có ý nghĩa khác nhau. Hình này dẫn đến đề xuất lưu mỗi giá trị cùng subject, quantity, unit, method, condition và evidence. Khi tái lập cần kiểm tệp thực: paper nói equivalentClass với BatteryMeasurement, còn B khóa commit hiện dùng subClassOf. Tôi giữ nguyên hình và nêu chênh lệch thay vì chỉnh sơ đồ tác giả.
Nguồn Hình 4 và §5.1.4, PDF 6-8. assets/BTO_Fig_04.png, DOI 10.1016/j.compind.2024.104203.

## 05. Thông số thiết bị và đặc tính mẫu (03:30-04:30)

Hình 6 cho biết phần cứng có voltage/current specification, model, manufacturer và type. Hình 7 mô tả sample với chiều dài, chiều rộng, chiều cao và thông tin sản xuất. Use case thử separator có kích thước 70 x 50 mm và dày 23 micromet. Tester B2985A có nguồn nội tối đa 1000 V và thông số dòng nhỏ nhất 0,01 fA theo bài. Không biến 1000 V thành lệnh thử hoặc giới hạn cho BESS. Luật chọn điện áp thử còn cần quy trình kỹ thuật được xác nhận.
Nguồn: §6.1, PDF 8-9; Hình 6-7, PDF 10. Ảnh assets/BTO_Fig_06.png và BTO_Fig_07.png.

## 06. Phạm vi 11 competency questions (04:30-05:30)

Bảng 1 thể hiện tác giả tự giới hạn ontology. CQ6 liên quan bản chất và cấp đối tượng nên phù hợp domain-battery. CQ9 hỏi tác động của áp suất lên kết quả, cần mô hình hoặc xử lý toán trên dữ liệu. CQ11 hỏi phân loại mẫu tốt, trung bình hay xấu, chưa được mô hình. Cách đọc đúng là tám câu tác giả đưa vào scope, ba câu ngoài scope. Các query Hình 9-11 là ví dụ truy xuất, không phải bộ kiểm tự động cho toàn bộ tám câu. Trong hướng mở rộng, tôi sẽ bắt đầu từ 4-6 CQ có expected output độc lập.
Ảnh Bảng 1 được trích nguyên từ PDF 4: assets/BTO_Table_01.png.

## 07. Truy xuất dữ liệu trong paper (05:30-06:30)

Chỉ phần query rồi phần kết quả trong ảnh gốc. Hình 9 lấy điều kiện môi trường, gồm nhiệt độ 15 độ C, độ ẩm 65 phần trăm và áp suất 102 kPa trong các binding hình. Mục 6.1 mô tả phép thử cao áp separator khô trước điền điện giải, không phải lịch xả năng lượng của một BESS. Tác giả bật suy luận SL trong Stardog. Khi chạy lại bằng RDFLib/RDFS, cần công bố sự khác biệt engine và inference, dù bảng kết quả có thể trùng.
Nguồn: Hình 9, §6.1-6.3. assets/BTO_Fig_09.png.

## 08. Kết quả tái lập BTO hôm nay (06:30-07:45)

Dữ liệu B công khai khóa commit c4bcc82580861e18d08a6e3bebe893caf4c8c314. Replay mới lưu trong audit/bto/baseline_replay_20261028. Hình 10 paper có tám dòng; query local trả chín dòng, bảy dòng khớp expected. Một binding 0,01 thiếu fA, và có thêm HardwareType1. Không xóa dòng hay tự điền đơn vị để ép giống ảnh. Query broad chưa ràng buộc sample type nên có thể lấy cả metadata thiết bị. Ngoài ra vẫn có import thiếu và ba IRI lệch. Các kết quả này là tái lập chức năng có giới hạn, không phải toàn bộ paper hoặc xác nhận vật lý.
Nguồn ảnh: assets/BTO_Fig_10.png. Nguồn kết quả: audit/bto/baseline_replay_20261028/verification.json.

## 09. Các tầng ontology trong BattINFO (07:45-08:45)

Bài Clark dùng ẩn dụ cây nho để giải thích tầng ontology. Tầng nền giữ khái niệm rộng; domain ontology chuyên biệt hóa lĩnh vực; application ontology dùng cho workflow cụ thể. Đặt BTO ở tầng ứng dụng là tổng hợp từ vai trò hai bài, không phải Clark 2022 đã đánh giá BTO 2025. Khi triển khai, trùng nhãn tiếng Anh chưa đủ để coi hai IRI tương đương. Snapshot lịch sử domain-battery và EMMO của pilot được giữ theo commit và hash, thay vì ghép bản latest.
Nguồn: Clark §3.1-3.3, Hình 2. assets/BattINFO_Fig_02.png, DOI 10.1002/aenm.202102702.

## 10. Đối tượng pin và vai trò điện hóa (08:45-09:45)

Đây là ví dụ giá trị của phân biệt ngữ nghĩa. Một từ battery có thể chỉ cell hoặc pack trong hai tổ chức. Anode/cathode là vai trò theo phản ứng, nên positive/negative electrode giúp mô tả ổn định hơn theo chế độ. Theo quy ước điện hóa, oxidation ở anode, reduction ở cathode. Có câu đảo hai tên trong đoạn văn nguồn PDF 13; tôi không dùng lỗi đó làm rule. Phần sau bài nêu đúng positive electrode là cathode khi xả và anode khi sạc. Ion bridge và separator cũng cần giữ khác nhau, đặc biệt khi nối mẫu separator khô trong BTO với cell hoạt động.
Nguồn ảnh: assets/BattINFO_Fig_05.png. Đọc thêm PDF 14-15.

## 11. Kết quả đo, đại lượng và đơn vị (09:45-10:45)

Theo Hình 7, thiết bị và sample tham gia measurement, tạo một result biểu diễn physical quantity với phần số và đơn vị tham chiếu. Điều này giúp phần mềm biết 0,74 Ah và 740 mAh có thể cùng một lượng, nhưng chưa đủ để nói đó là rated capacity hoặc SoH. Muốn so sánh capacity cần biết định nghĩa, đối tượng, phương pháp, nhiệt độ, dòng và trạng thái chu kỳ. Đây là chỗ BTO bổ sung cấu trúc quy trình thử cho lớp quantity/unit của BattINFO.
Nguồn: §4.1.5 và assets/BattINFO_Fig_07.png.

## 12. Quan hệ mô hình và bộ giải số (10:45-11:45)

Bài nối các quantity của Nernst và Butler-Volmer qua thế cân bằng và surface overpotential. Cấu trúc này hỗ trợ phát hiện biến cần có, mô tả phụ thuộc và ghép mô hình. Nhưng lưu công thức hoặc một cạnh hasPart không tự sinh một solver đã hiệu chuẩn. Nếu muốn mô phỏng điện hóa cần tham số trao đổi dòng, nhiệt độ, hệ số truyền điện tích, điều kiện biên và dữ liệu kiểm định. Demo hôm nay dùng mô hình năng lượng/SoC đơn giản để nghiên cứu lỗi đầu vào của điều độ; không lấy hình này làm bằng chứng về độ chính xác điện hóa.
Nguồn §4.1.5, equations 1-3, Hình 8. assets/BattINFO_Fig_08.png.

## 13. Mối nối giữa hai bài (11:45-12:45)

Hình 3 liên kết thế giới vật lý, phép đo và mô hình. Tôi dùng hình tác giả để giải thích vị trí tích hợp: BattINFO cho đối tượng/đại lượng, BTO cho quy trình tạo bằng chứng, lớp ứng dụng giữ một phát biểu cụ thể với giá trị, đơn vị và nguồn. Không tuyên bố hai ontology được align hoàn toàn chỉ vì cùng EMMO. Cần kiểm từng IRI, phiên bản, quan hệ và restriction. Ví dụ sample separator trong high-voltage test không nên bị đồng nhất với BatteryPack của một nhà sản xuất.
Nguồn ảnh: assets/BattINFO_Fig_03.png. Phần assertion-context-evidence là hướng phát triển mới.

## 14. Pilot Oxford hiện hành (12:45-13:45)

Pilot dùng record ExampleDC_C1.ch[839], index do dự án quy định. Năm số MAT và phát biểu 740 mAh từ README có provenance khác nhau. q không phải full capacity. README chưa xác nhận điều kiện để gán RatedCapacity. T giữ trạng thái raw, chưa biết là nhiệt độ cell hay buồng. Filename C1 không xác lập serial Cell1 hoặc 1-C. Các thuật ngữ tham chiếu đúng snapshot của domain-battery, electrochemistry và EMMO, nhưng đây là lớp metadata, không phải instance model EMMO đầy đủ.
Nguồn: research/bto_reproduction/pilot/README.md, oxford_sample.ttl, expected.json và results/verification.json. DOI dữ liệu Oxford 10.5287/bodleian:KO2kdmYGg.

## 15. Thiết kế đối chứng công bằng (13:45-14:45)

Nhánh thô giúp thấy hậu quả của lỗi tích hợp nhưng chưa phải đối chứng mạnh cho kết luận ontology. Baseline chuẩn hóa được cấp cùng metadata, phép đổi đơn vị và các kiểm tra thiếu/scope/thời gian. Nhánh ontology thực sự xây RDF và query SPARQL, rồi cung cấp cùng canonical input cho cùng bộ điều độ. Nếu đổi optimizer cùng lúc hoặc chỉ cấp dữ liệu tốt cho ontology thì không tách được nguyên nhân cải thiện. Rule-based cũng có thể kiểm ngữ cảnh. Giá trị dài hạn của ontology cần đánh giá thêm về tái sử dụng mapping, liên kết nguồn và bảo trì.
Thiết kế và toàn bộ giá trị vận hành trong demo là đề xuất/fixture tổng hợp của dự án.

## 16. Demo 3D và các kịch bản dữ liệu (14:45-16:45)

Dành hai phút mở demo local. Đầu tiên chọn kịch bản chuẩn và so baseline chuẩn hóa với ontology: cùng đầu vào chuẩn phải tạo cùng lịch. Tiếp theo chọn thay đổi schema/đơn vị, quan sát nhánh thô có thể mất dữ liệu hoặc hiểu sai và hai nhánh còn lại xử lý theo metadata. Cuối cùng chọn thông tin thiếu hoặc sai scope/quá hạn, xem lý do một rack bị loại hoặc dừng quyết định. Chỉ ra rằng SoC và công suất trong 3D đọc từ kết quả tính, không phải màu hoặc số được viết tay để minh họa thắng thua. Các giá trị là tổng hợp và không thuộc thiết bị thực.
Chạy: demo/index.html. Mã và dữ liệu: demo/simulator.py, results.json, results.js. Các kịch bản và biến cụ thể được mô tả trong README demo.

## 17. Kết quả mô phỏng đã chạy (16:45-18:00)

Một cost thấp có thể đến từ không cấp đủ tải. Vì vậy phải đọc cùng served/unserved và violations. Một nhánh từ chối dispatch do thiếu bằng chứng không được tuyên bố là tối ưu kinh tế. Khi normalized và ontology trùng lịch, ta xác nhận baseline được giữ công bằng và lợi ích so nhánh thô đến từ tiền xử lý/ngữ cảnh. Overhead RDF/query cần báo riêng, không chọn một lần đo thuận lợi để quảng cáo tốc độ. Để kết luận khoa học cần nhiều ngày/hạt giống/mức lỗi và khoảng tin cậy.
Nguồn kết quả: demo/results.json, các file CSV và kiểm thử đối chứng trong demo. Đọc các con số live tại bảng kết quả để tránh chép số cũ lên slide.
Số đọc chính: nominal 0,130 kWh chưa cấp cho cả ba. Khác đơn vị: raw 24,854 kWh, normalized và ontology đều 0,130 kWh. Missing: raw 0,668 kWh và SoC cuối lệch 24 điểm phần trăm, hai nhánh mạnh 0,392 kWh. Sai scope: raw 1,152 kWh và 68 yêu cầu bị chặn, hai nhánh mạnh 0,392 kWh và 0 yêu cầu bị chặn. Đây là kết quả fixture cố định, không phải benchmark thiết bị thật.

## 18. Hướng nghiên cứu tiếp theo (18:00-19:00)

Ưu tiên một đóng góp có thể phản bác được: giảm kết luận sai khi hồ sơ khác điều kiện hoặc thiếu metadata. Tạo bộ ca chuẩn độc lập, chia theo nguồn, có ca đúng/sai/thiếu/không so sánh được. So rule-base JSON chuẩn hóa, RDF không inference và RDF có inference được chọn. Tắt từng thành phần để biết thay đổi đến từ unit conversion, scope check hay provenance. Đo precision/recall theo nhóm lỗi, false certainty, từ chối hợp lý, độ trễ và số mapping/rule cần sửa khi thêm nguồn. LLM là phần hỗ trợ diễn giải/query sau khi validator và oracle ổn.
Đây là đề xuất nghiên cứu mới, gắn phạm vi hiện hành trong ke_hoach/SCOPE_VA_PLAN_PROJECT3_2026-10-07.md.

## 19. Kết luận và phạm vi đã đạt (19:00-20:00)

Kết quả hôm nay có ba mức: đã hiểu và phân tích hai main paper qua đầy đủ hình/bảng; đã chạy lại một tập query BTO với giới hạn được ghi; và đã có mô phỏng tổng hợp để thử cách tổ chức bằng chứng hỗ trợ điều độ. Chưa thể kết luận một ontology BESS tích hợp đã hoàn chỉnh, chưa có Digital Twin của một tài sản thực, và chưa có tỷ lệ tối ưu kinh tế được chứng minh ngoài fixture. Điểm phát triển có thể bảo vệ là kiểm tra phát biểu theo đúng đối tượng và điều kiện, rồi đưa dữ liệu đủ căn cứ vào công cụ quyết định. Mời hội đồng trao đổi về CQ và dữ liệu đánh giá ưu tiên.
Nguồn chính: DOI 10.1016/j.compind.2024.104203 và 10.1002/aenm.202102702. Bằng chứng local trong audit và SOURCE_MANIFEST.json.
