# BTO và BattINFO: lời thuyết trình và phân tích

Tuyến chính: slide 1–24, tổng 20 phút. Slide 25–38 dành cho đọc sâu và hỏi đáp. Nội dung tập trung vào hai bài báo. Phần nhận xét và hướng mới được ghi nhãn riêng.

## Slide 1. BTO và BattINFO

**00:00–00:15 (15 giây)**

Báo cáo tập trung vào đóng góp khoa học của hai bài. Với mỗi bài, tôi sẽ xác định miền tri thức, vấn đề cần giải quyết, cách xây dựng ontology, bằng chứng kết quả, điểm mạnh có thể kế thừa và giới hạn có thể phát triển. Cuối cùng là đề xuất kết nối hai hướng và cách đánh giá công bằng.

**Nguồn:** Del Nostro et al., 2025. Clark et al., 2022.

## Slide 2. Hai tầng tri thức bổ trợ

**00:15–00:50 (35 giây)**

Domain ở đây không phải tên website mà là miền tri thức. BTO tập trung vào hoạt động thử nghiệm điện của pin và kiểm soát chất lượng. BattINFO tổ chức các khái niệm về pin, vật liệu, thành phần, giao diện điện hóa, phép đo và đại lượng, trọng tâm ở cấp cell và thấp hơn. Hai bài khác loại: BTO trình bày một application ontology kèm use case và truy vấn, còn Clark là review có nội dung thiết kế ontology và tầm nhìn ứng dụng. Vì vậy, tôi đánh giá kết quả của mỗi bài theo đúng loại đóng góp. BTO nối công việc đo với dữ liệu. BattINFO làm rõ nghĩa của đối tượng và đại lượng được đo. Cùng sử dụng EMMO là cơ sở phối hợp, nhưng vẫn cần kiểm chứng mapping và phiên bản khi tích hợp.

**Nguồn:** BTO §§1–4. Clark §§1, 3–4. DOI: 10.1016/j.compind.2024.104203 và 10.1002/aenm.202102702

## Slide 3. Bối cảnh của một kết quả thử nghiệm

**00:50–01:35 (45 giây)**

Vấn đề của BTO là một chuỗi số điện áp hay dòng điện chưa đủ để hiểu và tái sử dụng phép thử. Người đọc còn cần biết mẫu nào, đã chuẩn bị ra sao, thiết bị và thông số nào, hiệu chuẩn thế nào, nhiệt độ môi trường bao nhiêu. Định dạng MATLAB hay JSON chứa dữ liệu nhưng tên field cục bộ không bảo đảm nghĩa thống nhất giữa các tổ chức. Mục tiêu của bài là mô hình hóa các thông tin đó bằng khái niệm và quan hệ có thể dùng chung, hỗ trợ FAIR và truy xuất nguồn gốc đo lường. Điểm cần giữ là phạm vi: bài nói về thử nghiệm và chất lượng pin, trong khi use case cụ thể là thử cao áp separator ở dry stack trước khi bơm electrolyte và formation. Bài chưa đưa ra bộ tối ưu vận hành BESS hay bằng chứng giảm chi phí điều độ.

**Nguồn:** Del Nostro et al. (2025), §§1–3, 6. DOI 10.1016/j.compind.2024.104203

## Slide 4. Yêu cầu miền dẫn đến mô hình và truy vấn

**01:35–02:30 (55 giây)**

Methodology của BTO là phát triển ontology theo yêu cầu miền, bài dẫn cách tiếp cận LOT. Đầu vào quan trọng là use case và trao đổi với đối tác công nghiệp, cùng metadata thử nghiệm đã có trong MATLAB và JSON. Nhóm chuyển nhu cầu thành 11 competency questions, tức các câu hỏi mà mô hình cần hỗ trợ trả lời. Sau đó họ chọn ontology nền, chuyên biệt hóa các lớp và quan hệ, tạo cá thể cho một phép thử, rồi minh họa truy vấn trong Stardog. Tám CQ được đánh dấu trong phạm vi và ba CQ ngoài phạm vi. Con số này mô tả scope, chưa phải tỷ lệ kiểm thử đạt. OOPS và FOOPS đánh giá các khía cạnh cấu trúc và FAIR. Ba truy vấn chứng minh khả năng lấy metadata. Một khoảng trống phương pháp là bài chưa công bố bộ gold answers và negative cases phủ đủ mọi CQ, cũng chưa có đối chứng với hệ dữ liệu đã chuẩn hóa. Biểu diễn dùng RDF/RDFS/OWL, truy vấn bằng SPARQL trong Stardog 7+ với reasoning SL. Dữ liệu use case được bài liên kết tại Zenodo DOI 10.5281/zenodo.11384737. Đây là các thành phần tối thiểu cần ghi nhận khi tái lập methodology.

**Nguồn:** Del Nostro et al. (2025), §§3–6, Bảng 1, Hình 8–11. Trình tự tổng hợp từ bài

## Slide 5. BTO chuyên biệt hóa các ontology có sẵn

**02:30–03:10 (40 giây)**

Sơ đồ gốc cho thấy BTO không tự xây một từ điển độc lập. EMMO cung cấp nền cho vật, quá trình, thuộc tính và dữ liệu. CHAMEO cung cấp khung characterization gồm chuẩn bị mẫu, hiệu chuẩn, đo lường, thiết bị và môi trường. BDO cung cấp các khái niệm pin và dữ liệu chuỗi thời gian, EDO cung cấp khái niệm điện hóa. BTO thêm phần chuyên biệt cho thử nghiệm pin. Điểm hay là một phép đo pin vẫn có thể được hiểu như một phép characterization nói chung. Điểm cần kiểm soát khi kế thừa là phiên bản và độ mạnh của tiên đề. Cùng tên lớp hay cùng hệ EMMO chưa đủ kết luận hai release tương thích. Bài BTO dùng BDO và EDO, vì thế không nên mô tả BTO như một lớp mở rộng trực tiếp mọi thành phần của snapshot BattINFO trong Clark.

**Nguồn:** Del Nostro et al. (2025), §4, Hình 12, PDF trang 13. Sơ đồ gốc, chỉ xoay cho đúng chiều
Ảnh nguyên bản BTO_Fig_12, PDF trang 13, trang bài 13. Fig. 12. Summary of BTO’s classes, object properties and datatype properties in a taxonomical display. All of the elements in bold are those defined in BTO; the elements in plain font are those from the aligned ontologies (EMMO, CHAMEO, etc.).
Nguồn ảnh BTO: Del Nostro et al., DOI https://doi.org/10.1016/j.compind.2024.104203. Bài ghi CC BY-NC-ND 4.0.

## Slide 6. Phương pháp thử gồm các task có thứ tự

**03:10–04:00 (50 giây)**

Tâm của mô hình là BatteryCharacterizationMethod. Tác giả xây các lớp cho hiệu chuẩn, chuẩn bị mẫu và quá trình đo. hasTask mô tả quan hệ giữa phương pháp và các task. hasNext mô tả thứ tự, trong đó calibration và sample preparation nếu có cần xảy ra trước measurement. Cách xây này tách định nghĩa quy trình khỏi một lần chạy cụ thể, nên cùng schema có thể mô tả nhiều phép thử. Một điểm mạnh có thể kế thừa là liên kết input, participant và output ở cấp process, thay vì chỉ lưu bảng kết quả. Điểm gãy là việc khai báo thứ tự trong graph chưa chứng minh các task đã thực thi đúng thứ tự ngoài đời. Ví dụ hồ sơ có measurement nhưng không có log hiệu chuẩn vẫn có thể phù hợp với mô tả open-world. Muốn kiểm điều kiện vận hành cần thêm hồ sơ sự kiện, thời điểm và quy tắc validation.

**Nguồn:** Del Nostro et al. (2025), §5.1.1, Hình 1, PDF trang 5. Ảnh gốc
Ảnh nguyên bản BTO_Fig_01, PDF trang 5, trang bài 5. Fig. 1. The core classes and properties of the Battery Testing Ontology for describing the overall battery testing process. The process is represented as a Bat- teryCharacterizationMethod, which is a subclass of chameo:CharacterisationMethod; instances of this process may have different steps, or tasks, including the calibration (CalibrationForBatteryCharacterization, a subclass of chameo:CalibrationProcess), the preparation of the sample (BatterySamplePreparation, subclass of chameo:SamplePreparation), and the actual measurement process (BatteryMeasurementProcess, subclass of chameo:CharacterisationMeasurementProcess). The latter is temporally subsequent with respect to the former two (calibration and sample preparation, if any, must occur before the measurement).
Nguồn ảnh BTO: Del Nostro et al., DOI https://doi.org/10.1016/j.compind.2024.104203. Bài ghi CC BY-NC-ND 4.0.

## Slide 7. Phép đo liên kết mẫu với điều kiện và dữ liệu

**04:00–05:00 (60 giây)**

BatteryMeasurementProcess là điểm hội tụ của mẫu, hardware, môi trường, tham số, accuracy, laboratory và operator. Đầu ra có các trace điện áp, dòng và thời gian để nối với dataset. Một điểm thiết kế đáng học là thông số được gắn với đúng đối tượng và vai trò. Maximum voltage của tester mô tả khả năng thiết bị, MaxVoltage trong parameter mô tả cấu hình phép thử, còn VoltageData là kết quả đo. Ba giá trị này có thể cùng đơn vị V nhưng khác nghĩa. Tương tự, AmbientTemperature là nhiệt độ môi trường, chưa phải nhiệt độ cell. Khi chuyển sang ứng dụng cần thêm validation để yêu cầu giá trị, đơn vị và nguồn tồn tại rõ ràng. Các restriction OWL mô tả mô hình logic theo open-world, nên thiếu triple không tự biến hồ sơ thành invalid. Đó là giới hạn triển khai cần phân biệt với chất lượng của mô hình khái niệm.

**Nguồn:** Del Nostro et al. (2025), §5.1.4, Hình 4, PDF trang 7. Sơ đồ gốc
Ảnh nguyên bản BTO_Fig_04, PDF trang 7, trang bài 7. Fig. 4. The battery measurement process. The prefix ‘‘battery’’ in the diagram refers to the Battery Domain Ontology.
Nguồn ảnh BTO: Del Nostro et al., DOI https://doi.org/10.1016/j.compind.2024.104203. Bài ghi CC BY-NC-ND 4.0.

## Slide 8. Thử cao áp separator trước formation

**05:00–05:50 (50 giây)**

Use case là phép thử cao áp đối với separator trong dry stack, trước electrolyte filling và formation, nhằm phát hiện lỗi ở giai đoạn sớm. Mẫu trong bài có kích thước 70 nhân 50 mm, dày 23 micrometre, chưa có pouch foil housing. Thiết bị Keysight B2985A có nguồn tối đa 1000 V và minimum-current specification 0,01 fA. Những con số đó là đặc tả thiết bị trong use case, không phải điện áp hay dòng cho phép của một BESS. Tác giả hiện thực schema và các named individuals trong Stardog 7 trở lên, dùng reasoning mức SL. Hình 13 minh họa mạng cá thể của phép thử. Khi đọc sâu cần ghi nhận caption hình gọi sample discharge trong khi Section 6 mô tả high-voltage separator test. Vì vậy tôi lấy Section 6 làm nguồn ngữ cảnh và không tự hợp nhất các mô tả khác nhau.

**Nguồn:** Del Nostro et al. (2025), §6, Hình 13, PDF trang 14. Caption và mô tả use case có khác biệt
Ảnh nguyên bản BTO_Fig_13, PDF trang 14, trang bài 14. Fig. 13. Instantiation of a number of ontological classes and properties for a sample discharge test scenario.
Nguồn ảnh BTO: Del Nostro et al., DOI https://doi.org/10.1016/j.compind.2024.104203. Bài ghi CC BY-NC-ND 4.0.

## Slide 9. Kết quả trực tiếp là biểu diễn và truy xuất

**05:50–06:40 (50 giây)**

Kết quả có thể chỉ trực tiếp trong bài gồm ontology, use-case graph và ba truy vấn SPARQL lấy thông tin môi trường, thuộc tính mẫu, thông số hardware. Ở hình này, truy vấn trả nhiệt độ 15 độ C, độ ẩm 65 phần trăm và áp suất 102 kPa. Bài còn báo FOOPS đạt 100 phần trăm và OOPS không phát hiện pitfall ở thời điểm tác giả đánh giá. Đây là bằng chứng về tổ chức và truy xuất metadata, cộng với đánh giá tool cho một số tiêu chí chất lượng. Các kết quả đó chưa chứng minh độ đúng vật lý của dữ liệu, đủ hồ sơ hiệu chuẩn, khả năng phân loại good hay bad, hay tiết kiệm năng lượng. Thời gian query trên screenshot cũng chưa đủ làm benchmark vì chưa có workload, cấu hình, lặp lại và đối chứng chuẩn hóa. Giá trị của bài nằm ở cách biểu diễn, không nên gán thêm kết quả điều khiển mà bài chưa thử.

**Nguồn:** Del Nostro et al. (2025), §§5.2, 6, Hình 8–11. Hình 9 gốc, PDF trang 11
Ảnh nguyên bản BTO_Fig_09, PDF trang 11, trang bài 11. Fig. 9. Query in the SPARQL language, executed with reasoning active, meant to retrieve the properties of battery characterization environment for a battery testing experiment. The query has been carried out within the StarDog Studio environment against a StarDog 7+ triplestore where BTO’s schema and individuals have been stored, setting the ‘‘SL’’ level for reasoning. The query is shown in the uppermost section of the figure, whereas its results are shown in the lowermost section.
Nguồn ảnh BTO: Del Nostro et al., DOI https://doi.org/10.1016/j.compind.2024.104203. Bài ghi CC BY-NC-ND 4.0.

## Slide 10. Các lựa chọn thiết kế đáng giữ lại

**06:40–07:25 (45 giây)**

Có bốn điểm tôi sẽ giữ khi phát triển trên BTO. Thứ nhất là bắt đầu bằng competency questions, vì cách này buộc mô hình trả lời nhu cầu thay vì chỉ tăng số lớp. Phần kế thừa nên bổ sung test và đáp án chuẩn cho từng CQ. Thứ hai là mô hình hóa ngữ cảnh của phép đo như một thực thể trung tâm. Đây là cơ sở tốt để truy nguyên kết quả giữa nhiều lab. Thứ ba là tái sử dụng characterization và metrology từ ontology nền, giúp giảm sự khác biệt giữa các miền. Phần phát triển phải khóa phiên bản và kiểm mapping. Thứ tư là tác giả cung cấp artifact và use case cụ thể để người khác đối chiếu. Từ đó có thể xây bộ tái lập tách schema, instances, queries và expected answers. Các mở rộng này giữ tinh thần của BTO và làm bằng chứng đánh giá mạnh hơn. Về ứng dụng, khung này phù hợp quản lý metadata phòng thử nghiệm, truy nguyên kết quả và tra cứu mẫu hoặc thiết bị. Chọn protocol tự động, đánh giá SoH hay phân loại second-life là các hướng cao hơn, cần bổ sung rule/model và đánh giá độc lập.

**Nguồn:** Phân tích từ BTO §§3–6, Hình 1–13. Cột kế thừa là đề xuất

## Slide 11. Khoảng trống giữa mô tả và quyết định

**07:25–08:25 (60 giây)**

Điểm gãy thứ nhất xuất hiện khi người dùng coi restriction OWL là checklist dữ liệu. Một phép đo thiếu đơn vị hay ngày hiệu chuẩn không nhất thiết gây inconsistency trong open-world. Cần tầng validation cho hồ sơ cụ thể. Thứ hai, BTO chủ động để CQ9 về tác động lực ép fixture và CQ11 về phân loại chất lượng ngoài phạm vi. Hai câu hỏi cần quan hệ vật lý, thuật toán, ngưỡng và ground truth, không thể giải quyết bằng cách thêm nhãn lớp. Thứ ba, use case minh họa còn hẹp. Mô hình có tính tổng quát nhưng chưa được đánh giá độ bao phủ trên nhiều lab, chemistry và chuẩn thử. Cuối cùng, bài thiếu đối chứng định lượng với pipeline chuẩn hóa thông thường. Một công trình tiếp nối có thể đo mức giảm sai nghĩa, chi phí tích hợp và khả năng truy nguyên. Những chỉ số đó phù hợp với đóng góp semantic hơn là tuyên bố ontology tự tăng hiệu suất pin. Figure 10 còn cho thấy pattern query rộng có thể trả thuộc tính thiết bị trong bảng mô tả mẫu. Cần kiểm subject scope và semantic correctness của đáp án, ngoài tính hợp lệ cú pháp.

**Nguồn:** Phản biện từ BTO Bảng 1, §§5–7. Giải pháp trong cột cuối là đề xuất

## Slide 12. Dữ liệu pin cần một cách hiểu chung

**08:25–09:10 (45 giây)**

Clark xuất phát từ dữ liệu pin ngày càng nhiều nhưng bị cô lập về nghĩa. Cùng từ battery có thể chỉ cell ở một nguồn và pack ở nguồn khác. Cùng thuật ngữ electrode hay electrolyte cũng có định nghĩa khác giữa tài liệu chuẩn. Mục tiêu là xây ngôn ngữ mô tả chung có thể xử lý bằng máy để tìm, liên kết và tái sử dụng thông tin. Domain trọng tâm của BattINFO là cấp cell và thấp hơn, với thành phần, vật liệu, interfaces, quá trình, phép đo và đại lượng điện hóa. Một nguyên tắc quan trọng là chemistry-neutral: không dùng cấu tạo đặc thù lithium-ion để định nghĩa mọi loại electrode hay electrolyte. Bài còn trình bày BVCO cho các quá trình trong chuỗi giá trị. Hai ontology bổ trợ, nhưng khác phạm vi và góc nhìn.

**Nguồn:** Clark et al. (2022), §§1, 3, 4. DOI 10.1002/aenm.202102702

## Slide 13. Định nghĩa miền kết hợp nền EMMO

**09:10–10:05 (55 giây)**

Khác BTO, Clark không trình bày một chuỗi LOT và bộ CQ đánh giá tương tự. Bài là review đồng thời giải thích lựa chọn thiết kế ontology. Cách xây dựng có thể tái dựng như sau: khảo sát định nghĩa có thẩm quyền, chọn một nghĩa phù hợp phạm vi, đặt khái niệm vào khung EMMO, rồi hình thức hóa bằng class, property, restriction và annotation. Table 3 cho thấy ngay các nguồn uy tín cũng khác nhau, nên xây ontology cần quyết định mô hình chứ không chỉ gom từ đồng nghĩa. IRI định danh concept, label và alternative label phục vụ người đọc, annotation ghi nguồn định nghĩa. Figure 4 minh họa việc này trong Protégé. Các reasoner và công cụ Python được bài giới thiệu là công cụ hỗ trợ. Bản thân tên công cụ chưa phải kết quả đánh giá. Trình tự trên là cách tổng hợp lập luận xây dựng từ bài, không phải protocol tác giả đánh số từng bước.

**Nguồn:** Clark §§2–4, Bảng 1–4, Hình 2–10. Logic xây dựng được tổng hợp từ nội dung bài

## Slide 14. Loại thực thể, bộ phận và vai trò khác nhau

**10:05–11:05 (60 giây)**

Hình này cho thấy ba quyết định thiết kế quan trọng. Một là tách phân loại và cấu tạo: BatteryCell là một loại Battery, còn electrode là một bộ phận trong cấu trúc điện hóa. Hai là định nghĩa cần đủ tổng quát cho chemistry khác nhau. Một electrode không nhất thiết luôn có lớp phủ, binder và current collector kiểu cell lithium-ion. Ba là vai trò gắn với quá trình. Anode gắn oxy hóa, cathode gắn khử. Ở pin sạc lại, electrode dương là cathode khi xả và anode khi sạc. Vì thế không nên nối cathode với positive electrode bằng equivalence vô điều kiện. Một câu trong PDF trang 13 có đảo cặp oxidation và reduction, nên phần giải thích ở đây dùng định nghĩa điện hóa chuẩn và ngữ cảnh đúng trong phần tiếp theo của bài. Lỗi câu chữ đó cần ghi nhận, nhưng chưa đủ để kết luận toàn bộ ontology release sai logic.

**Nguồn:** Clark et al. (2022), §§4.1.1–4.1.4, Hình 5, PDF trang 13 / trang bài 11
Ảnh nguyên bản BattINFO_Fig_05, PDF trang 13, trang bài 11. Figure 5. Simplified overview of some core concepts describing a battery in BattINFO. Arrows point from the subject to the object.
Nguồn ảnh Clark et al., DOI https://doi.org/10.1002/aenm.202102702. Bài ghi Creative Commons Attribution.

## Slide 15. Giá trị số cần đối tượng và phép đo

**11:05–11:50 (45 giây)**

BattINFO phân biệt observation, measurement, measurement result và các loại hệ đo hay instrument. Sự phân biệt này giúp diễn giải một số đo như kết quả của hoạt động cụ thể đối với một đối tượng cụ thể. Galvanostat là loại instrument, còn chiếc máy có serial trong phòng lab là cá thể ứng dụng. Table 4 bổ sung các đại lượng điện hóa và thứ nguyên. Cùng đơn vị V có electrode potential, equilibrium electrode potential, open-circuit potential và overpotential, nhưng chúng không đồng nghĩa. Vì thế kiểm tra đơn vị mới là một phần của chuẩn hóa. Cần biết quantity kind, reference và điều kiện đo. Khi kết nối với BTO, BattINFO có thể cung cấp nghĩa của đại lượng, còn BTO cung cấp ngữ cảnh workflow. Đây là hướng kết hợp có cơ sở khái niệm, vẫn cần mapping cụ thể được kiểm chứng.

**Nguồn:** Clark et al. (2022), §4.1.5, Hình 7, PDF trang 15 / trang bài 13. Ảnh gốc
Ảnh nguyên bản BattINFO_Fig_07, PDF trang 15, trang bài 13. Figure 7. Overview of relations ontologizing the measurement process in BattINFO. Arrows point from the subject to the object.
Nguồn ảnh Clark et al., DOI https://doi.org/10.1002/aenm.202102702. Bài ghi Creative Commons Attribution.

## Slide 16. Graph mô tả phụ thuộc giữa các đại lượng

**11:50–12:50 (60 giây)**

Đây là một điểm hay của BattINFO: không dừng ở taxonomy vật liệu mà nối các quantity với material relation. Hình 8 liên kết các đại lượng trong Nernst và Butler–Volmer, chẳng hạn nhiệt độ nhiệt động, charge number và equilibrium potential xuất hiện trong quan hệ với surface overpotential. Graph giúp con người hoặc phần mềm biết model cần gì, tham số nào còn thiếu và biến nào có liên hệ. Tuy nhiên graph phụ thuộc chưa phải numerical solver. Để tính cần dữ liệu tham số, quy ước dấu, reference, trạng thái và miền áp dụng của phương trình. Một ví dụ gãy rất cụ thể là ký hiệu Q trong Nernst là reaction quotient, không phải điện lượng tích lũy chỉ vì cùng chữ q. T là thermodynamic temperature cần Kelvin. Đây là lý do semantic mapping phải dựa trên định nghĩa và ngữ cảnh, chứ không chỉ tên biến hay đơn vị.

**Nguồn:** Clark et al. (2022), §4.1.5, Hình 8, PDF trang 17 / trang bài 15. Phương trình gốc ở phụ lục
Ảnh nguyên bản BattINFO_Fig_08, PDF trang 17, trang bài 15. Figure 8. Simplified overview of quantities coupling the electrochemical relations in the Butler–Volmer equation and the Nernst equation.
Nguồn ảnh Clark et al., DOI https://doi.org/10.1002/aenm.202102702. Bài ghi Creative Commons Attribution.

## Slide 17. Vai trò của vật thay đổi theo quá trình

**12:50–13:35 (45 giây)**

BVCO mở góc nhìn từ một cell sang các quá trình của chuỗi giá trị. Điểm đáng chú ý trong Figure 10 là fabricated electrode và functional electrode không thể đồng nhất vô điều kiện. Một thành phần mới chế tạo chưa thỏa định nghĩa chức năng của electrode cho đến khi tiếp xúc với electrolyte trong cấu trúc phù hợp. Cell filling và electrolyte extraction làm thay đổi trạng thái hay vai trò. Bài vì vậy gợi ra nhu cầu mô tả quá trình và participant theo thời gian. Giá trị ứng dụng là nối vật liệu, chế tạo, phép thử và tái sử dụng. Điểm phát triển là bổ sung assertion có thời điểm hiệu lực và bằng chứng. Nếu chỉ gắn một rdf:type tĩnh rồi dùng cho mọi thời điểm, hệ có thể suy ra chức năng chưa tồn tại hoặc vẫn giữ chức năng sau khi điều kiện đã thay đổi.

**Nguồn:** Clark et al. (2022), §4.2, Hình 10, PDF trang 18 / trang bài 16. Sơ đồ gốc
Ảnh nguyên bản BattINFO_Fig_10, PDF trang 18, trang bài 16. Figure 10. BVCO-BattINFO alignment.
Nguồn ảnh Clark et al., DOI https://doi.org/10.1002/aenm.202102702. Bài ghi Creative Commons Attribution.

## Slide 18. Kết quả thiết kế mở ra các hướng sử dụng

**13:35–14:25 (50 giây)**

Kết quả của bài là kiến trúc khái niệm và lập luận thiết kế cho cách mô tả dữ liệu pin thống nhất. Snapshot được bài ghi vào tháng 8 năm 2021 có 271 terms và đang phân tách các phần sang module điện hóa và module dùng chung. Đây là con số lịch sử của bài, không phải số term của release hiện nay. Section 5 trình bày ba nhóm ứng dụng: neutral authoring, tìm kiếm dựa concept và truy cập thông tin chung. Digital twin, battery passport và AI được thảo luận như tiềm năng. Muốn biến tiềm năng thành hệ thống vẫn cần adapter, API, data annotation, provenance và đánh giá. Bài chưa chứng minh một controller BattINFO giảm chi phí, tăng tuổi thọ hay tự dịch đúng mọi định dạng. Cách trình bày công bằng là nhận rõ kết quả thiết kế đã có và nói điều kiện cần bổ sung để triển khai từng ứng dụng.

**Nguồn:** Clark et al. (2022), §§4–7. Kết quả thiết kế và tầm nhìn ứng dụng, không phải benchmark EMS

## Slide 19. Định nghĩa tốt cần kiểm chứng trong ứng dụng

**14:25–15:25 (60 giây)**

Điểm mạnh của BattINFO là đi đến bản chất khái niệm thay vì chốt nghĩa theo cấu tạo của một công nghệ. Cách này bền hơn khi có chemistry mới, nhưng làm mapping ứng dụng đòi hỏi chuyên gia và ví dụ cụ thể. Tương tự, quantity có thứ nguyên và định nghĩa rõ là nền rất tốt, nhưng chưa ngăn sai reference hay sai đối tượng nếu dữ liệu đầu vào thiếu ngữ cảnh. Quan niệm vai trò theo process giải thích đúng anode, cathode và functional electrode, trong khi một graph tĩnh có thể làm mất thay đổi theo thời gian. Kiến trúc module giúp mở rộng, song phát sinh quản trị phiên bản và chi phí annotation. Section 6 của bài đã nhận ra thách thức về cộng đồng và tích hợp công cụ. Hướng khắc phục là các profile nhiệm vụ, data contracts, adapter có kiểm thử và đánh giá công sức người dùng. Số lớp tăng không tự là bằng chứng ontology hữu ích hơn.

**Nguồn:** Phản biện từ Clark §§3–6, Bảng 3–4, Hình 5, 8, 10. Cột phát triển là đề xuất

## Slide 20. Điểm nối và khoảng trống còn lại

**15:25–16:25 (60 giây)**

Hai bài bổ trợ ở bốn nhiệm vụ. BTO giữ ngữ cảnh của phép thử, BattINFO giải thích nghĩa đối tượng và đại lượng. BTO mô tả task và output, BattINFO nối quantity với material relation và process. Nhưng việc kết hợp chưa tự giải quyết định danh, temporal validity, provenance hay chất lượng dữ liệu. Hai ví dụ cho thấy cần cẩn trọng: separator vật liệu thử trong BTO chưa đương nhiên là cùng concept với ion bridge chức năng của BattINFO, và các term BDO, EDO của BTO chưa được chứng minh tương đương mọi IRI trong snapshot Clark. Cần một bridge module có mapping, nguồn, phiên bản và test. Cuối cùng, cả hai cung cấp tri thức đầu vào cho quyết định. Rule, model vật lý và optimizer vẫn phải được hiện thực và đánh giá riêng. Đây là vị trí của đóng góp nghiên cứu tiếp theo.

**Nguồn:** Tổng hợp BTO §§4–7 và Clark §§3–6. Đây là phân tích liên bài

## Slide 21. Kiến trúc phân tầng với trách nhiệm rõ

**16:25–17:30 (65 giây)**

Đề xuất tái cấu trúc giữ nguyên những phần hai bài làm tốt và tách rõ phần còn thiếu. Tầng nghĩa miền kế thừa BattINFO cho đối tượng, quantity, role và unit. Tầng workflow kế thừa BTO cho chuẩn bị, hiệu chuẩn, phép đo và trace. Tầng bằng chứng bổ sung phát biểu có nguồn, thời điểm, scope và trạng thái như asserted, derived, unresolved. Tầng kiểm tra dùng shapes và rule ứng dụng để kiểm độ đầy đủ, reference, đơn vị và hiệu lực. Tầng tính toán chứa model hoặc optimizer phù hợp nhiệm vụ. Các tầng liên kết qua bridge module, thay vì sửa ontology nguồn hoặc gộp mọi concept cùng label. Ví dụ một điện áp cần biết nó là giới hạn hardware, setting phép thử hay operating limit có phê duyệt trước khi đưa vào optimizer. Tính mới có thể nằm ở cơ chế bảo toàn ngữ cảnh và bằng chứng giữa các tầng, cùng thực nghiệm chứng minh cơ chế đó giảm loại lỗi nào.

**Nguồn:** Đề xuất phát triển từ hai bài. Đây chưa phải kiến trúc đã được các tác giả kiểm chứng

## Slide 22. Đối chứng công bằng cho lợi ích ontology

**17:30–18:30 (60 giây)**

Để kiểm chứng lợi ích ontology cần ba nhánh. Nhánh rule-based thô cho biết hậu quả của giả định tên field và metadata cố định. Nhánh JSON hoặc SQL chuẩn hóa có cùng tri thức và validation giúp tách lợi ích chuẩn hóa khỏi lợi ích riêng của ontology. Nhánh RDF dùng concept, quan hệ, query và provenance tường minh. Cả ba cần cùng dữ liệu và cùng solver hoặc optimizer. Bộ thử nên có đơn vị khác nhau, cell và pack, ambient và cell temperature, reference điện thế, bằng chứng hết hiệu lực, thiếu dữ liệu và đổi vendor. Chỉ số chính gồm lỗi gán nghĩa, false acceptance, tỷ lệ CQ trả đúng, thời gian truy nguyên và công sức thêm nguồn mới. Nếu đầu vào chuẩn của nhánh mạnh và RDF giống nhau, kết quả số có thể giống nhau. Khi đó đóng góp cần được chứng minh ở khả năng tích hợp, kiểm chứng và giải thích, thay vì gán mọi cải thiện so với raw cho ontology. Nhánh JSON/SQL chuẩn hóa phải có cùng provenance, thời điểm, chính sách chấp nhận bằng chứng và cách xử lý thiếu hoặc xung đột như RDF. Nhờ đó phép so sánh không cấp riêng tri thức thuận lợi cho một nhánh.

**Nguồn:** Thiết kế thí nghiệm đề xuất. Hai bài chưa báo cáo phép đối chứng này

## Slide 23. Ba hướng phát triển có thể kiểm chứng

**18:30–19:15 (45 giây)**

Có ba hướng tiềm năng với mức độ tăng dần. Hướng gần nhất là tái lập semantic: đóng gói phiên bản ontology, mapping, CQ và đáp án chuẩn để kiểm các thay đổi. Hướng thứ hai là dữ liệu có bằng chứng, trong đó scope, thời điểm và nguồn được giữ đến quyết định sử dụng thông số. Hướng thứ ba là một ứng dụng cụ thể như chọn phép thử phù hợp thiết bị, tìm dữ liệu cho model hoặc nối digital twin. Mỗi hướng phải nêu đóng góp và phép đo riêng. Với tái lập, đo độ đúng và độ ổn định khi đổi phiên bản. Với bằng chứng, đo lỗi ngữ cảnh bị ngăn và số trường hợp từ chối đúng. Với ứng dụng, so baseline mạnh và tính cả công sức tích hợp. Tiềm năng kết hợp hai bài là lớn ở chuỗi đối tượng, phép đo, mô hình và quyết định, nhưng cần chọn một bài toán đủ hẹp để kiểm chứng thuyết phục.

**Nguồn:** Đề xuất dựa trên giới hạn và điểm mạnh của hai bài, chưa phải kết quả thực nghiệm

## Slide 24. Giá trị cốt lõi và hướng tiếp nối

**19:15–20:00 (45 giây)**

Điều tôi kế thừa từ BTO là mô hình process và ngữ cảnh thử nghiệm gắn với câu hỏi miền. Điều tôi kế thừa từ BattINFO là định nghĩa chemistry-neutral, nghĩa của quantity và vai trò theo quá trình. Hai bài cùng cho nền để mô tả dữ liệu có thể hiểu và liên kết, nhưng bằng chứng hiện có chủ yếu là thiết kế ontology và minh họa. Hướng phát triển tôi đề xuất là một bridge có phiên bản, phát biểu có provenance và thời điểm, validation dữ liệu, sau đó nối model hay optimizer. Tính hiệu quả cần được đo trên nhiệm vụ rõ và so với pipeline chuẩn hóa mạnh. Như vậy, nghiên cứu tiếp nối có thể phát biểu chính xác đã khắc phục điểm gãy nào của hai bài, thay vì chỉ xây thêm graph hoặc tăng số class. Các slide sau là phụ lục để trao đổi sâu về hình gốc, CQ, quantity và phương trình.

**Nguồn:** Tổng hợp và đề xuất từ Del Nostro et al. (2025), Clark et al. (2022)

## Slide 25. CQ1–CQ5: đại lượng và điều kiện đo

**Phụ lục, ngoài 20 phút**

Năm câu đầu liên quan trực tiếp đến mô tả phép đo, nhưng cần phân biệt scope với test coverage. CQ1 có nhắc nhiều đại lượng, trong khi ontology trình bày chưa mô hình đầy đủ power, impedance và capacitance. CQ2 liên quan lựa chọn đại lượng và trace. CQ3 có quá trình calibration nhưng không thể xem một ngày hiệu chuẩn như bằng chứng đạt. CQ4 cần tách spec của máy khỏi ràng buộc vận hành của mẫu. CQ5 cần giữ nghĩa của MaxVoltage, SamplingTime và EndTime trong lần đo, tránh coi EndTime tự động là duration. Một bộ tái lập tốt cần query cụ thể, fixture độc lập và đáp án chuẩn cho từng trường hợp.

**Nguồn:** BTO Bảng 1, PDF trang 4, §§5.1.2–5.1.6. Diễn giải và phản biện, xem bảng nguyên bản trong atlas

## Slide 26. CQ6–CQ11: ranh giới biểu diễn

**Phụ lục, ngoài 20 phút**

CQ6, CQ9 và CQ11 được bài đánh dấu No. Điều này là sự chủ động giới hạn scope, không phải ba lỗi kiểm thử. CQ6 về cấu trúc cell, module, pack thuộc domain battery. CQ9 về ảnh hưởng của áp lực fixture lên kết quả cần quan hệ vật lý và dữ liệu. Áp suất môi trường trong Figure 9 không thay cho áp lực ép fixture. CQ11 về đánh giá good, medium, bad cần thuật toán hậu xử lý, ngưỡng và nhãn tham chiếu. Các CQ trong phạm vi cũng cần đọc giới hạn: chuẩn bị mẫu chưa đủ mô tả wiring hoàn chỉnh, Height cần bằng chứng để hiểu là thickness, và air cùng noise chưa được mô hình.

**Nguồn:** BTO Bảng 1, PDF trang 4, §§3, 5–7. 8 CQ trong phạm vi, 3 CQ ngoài phạm vi

## Slide 27. Hiệu chuẩn là một quá trình có đầu ra

**Phụ lục, ngoài 20 phút**

Hình 2 cho thấy calibration được coi là process với hardware và nguồn tham chiếu điện áp tham gia, đầu ra là VoltageData. Đây là cách thiết kế tốt hơn việc chỉ thêm một cột calibration date. Khi ứng dụng vào metrological traceability cần biết nguồn tham chiếu, điều kiện, kết quả, uncertainty và chứng thư có liên quan. Bài cho khung biểu diễn nhưng use case chưa đủ chứng minh một chuỗi hiệu chuẩn hoàn chỉnh cho mọi số đo. Phản ví dụ: ngày hiệu chuẩn có trong graph nhưng certificate hết hiệu lực theo chính sách lab. OWL không tự biết chính sách hiện tại, nên cần evidence validity và validation.

**Nguồn:** Del Nostro et al. (2025), §5.1.2, Hình 2, PDF trang 5. Ảnh gốc
Ảnh nguyên bản BTO_Fig_02, PDF trang 5, trang bài 5. Fig. 2. The task of calibration of the overall battery testing process.
Nguồn ảnh BTO: Del Nostro et al., DOI https://doi.org/10.1016/j.compind.2024.104203. Bài ghi CC BY-NC-ND 4.0.

## Slide 28. Chuẩn bị làm thay đổi trạng thái của mẫu

**Phụ lục, ngoài 20 phút**

BTO mô tả sample preparation bằng input raw sample, output prepared sample và holder tham gia. Cable và connector là các bộ phận của holder. Điểm có thể kế thừa là mô hình hóa quá trình thay đổi mẫu, thay vì một object battery duy nhất không có trạng thái. Khi tái cấu trúc cần quyết định identity của mẫu qua quá trình, phương thức ghi trạng thái và bằng chứng rằng preparation đã diễn ra. Một quan hệ part-of chỉ cho cấu tạo, chưa xác nhận polarity, contact quality hay cách mắc dây thực tế. Phần đó cần metadata và validation hoặc tài liệu wiring riêng.

**Nguồn:** Del Nostro et al. (2025), §5.1.3, Hình 3, PDF trang 7. Ảnh gốc
Ảnh nguyên bản BTO_Fig_03, PDF trang 7, trang bài 7. Fig. 3. The classes and properties involved in the process of preparing a battery sample for the testing.
Nguồn ảnh BTO: Del Nostro et al., DOI https://doi.org/10.1016/j.compind.2024.104203. Bài ghi CC BY-NC-ND 4.0.

## Slide 29. Đặc tả máy có ngữ nghĩa riêng

**Phụ lục, ngoài 20 phút**

Hardware có đặc tả dòng, điện áp, nhà sản xuất, model và type. Một điểm minh họa inference dễ hiểu là predicate cụ thể thuộc subproperty của predicate hardware specification tổng quát. Từ triple riêng có thể suy ra triple tổng quát để query dùng chung. Đây là lợi ích tổ chức tri thức, dù forward-chaining rule hoặc mapping SQL cũng có thể thực hiện cơ chế tương tự. Điểm gãy dễ gặp là dùng đặc tả tối thiểu của máy làm giới hạn vận hành của pin. Spec 0,01 fA của thiết bị trong use case không phải ngưỡng dòng an toàn của separator hay BESS. Nên tách hardware capability, test setting, measured quantity và approved operating limit thành các vai trò dữ liệu riêng.

**Nguồn:** Del Nostro et al. (2025), §5.1.6, Hình 6, PDF trang 10. Thông số 0,01 fA: §6.1, PDF trang 9
Ảnh nguyên bản BTO_Fig_06, PDF trang 10, trang bài 10. Fig. 6. The classes and properties used for representing the characterization hardware for battery testing.
Nguồn ảnh BTO: Del Nostro et al., DOI https://doi.org/10.1016/j.compind.2024.104203. Bài ghi CC BY-NC-ND 4.0.

## Slide 30. OOPS! và FOOPS! kiểm một phần chất lượng

**Phụ lục, ngoài 20 phút**

Kết quả tool là bằng chứng cụ thể mà bài cung cấp, nên cần giữ nguyên giá trị và bối cảnh thời điểm. FOOPS 100 phần trăm là kết quả theo các tiêu chí công cụ đánh giá. OOPS không phát hiện pitfall theo tập kiểm của công cụ. Các chỉ số này không xác nhận mọi import của mọi release consistent, không xác nhận số đo đúng hay optimizer an toàn. Cách tăng sức mạnh evaluation là bổ sung CQ oracle, negative data validation, consistency trên import closure được khóa, kiểm query answers và benchmark nhiệm vụ. Cần xem các nhóm bằng chứng này bổ trợ nhau, không thay thế cho nhau.

**Nguồn:** Del Nostro et al. (2025), §§5.2, 6.3, Hình 8, PDF trang 11. Screenshot gốc
Ảnh nguyên bản BTO_Fig_08, PDF trang 11, trang bài 11. Fig. 8. Results from the OOPS! (https://oops.linkeddata.es/index.jsp) and FOOPS! https://foops.linkeddata.es/FAIR_validator.html tools.
Nguồn ảnh BTO: Del Nostro et al., DOI https://doi.org/10.1016/j.compind.2024.104203. Bài ghi CC BY-NC-ND 4.0.

## Slide 31. Truy vấn gốc có pattern rộng

**Phụ lục, ngoài 20 phút**

Hình 10 được bài dùng để minh họa thuộc tính mẫu, nhưng query không ràng buộc biến sample bằng rdf:type BatterySample. Pattern rộng vì thế trả cả CurrentSpecification, HardwareModel và VoltageSpecification. Đây là điểm phản biện trực tiếp: query chạy được và trả binding chưa chứng minh mọi dòng đều thuộc đúng phạm vi đối tượng mà câu hỏi nghiệp vụ muốn hỏi. Cách đọc quan trọng là xem đồng thời query pattern và từng RDF binding, không chỉ tổng số dòng. Ô trống có thể là biến unbound, không tự đổi thành số không. Khi phát triển cần thêm filter theo loại hoặc pattern quan hệ phù hợp CQ và kiểm bằng gold answers. Nếu tái lập phải giữ graph, imports, engine, inference profile và chính sách so sánh. Hình là kết quả gốc của tác giả, không phải ảnh chạy lại của dự án.

**Nguồn:** Del Nostro et al. (2025), §6, Hình 10, PDF trang 12. Query và kết quả gốc của tác giả
Ảnh nguyên bản BTO_Fig_10, PDF trang 12, trang bài 12. Fig. 10. Query in the SPARQL language, executed with reasoning active, meant to retrieve the properties of battery samples for a battery testing experiment. The query has been carried out within the StarDog Studio environment against a StarDog 7+ triplestore where BTO’s schema and individuals have been stored, setting the ‘‘SL’’ level for reasoning. The query is shown in the uppermost section of the figure, whereas its results are shown in the lowermost section.
Nguồn ảnh BTO: Del Nostro et al., DOI https://doi.org/10.1016/j.compind.2024.104203. Bài ghi CC BY-NC-ND 4.0.

## Slide 32. Truy vấn đặc tả hardware qua quan hệ chung

**Phụ lục, ngoài 20 phút**

Figure 11 cho ví dụ retrieval hardware specification. Khi một thuộc tính cụ thể là subproperty của quan hệ tổng quát, reasoner có thể mở rộng binding để query chung trả dữ liệu. Muốn kiểm tính tái lập cần quan sát chính xác DISTINCT, ORDER BY, RDF terms và engine. DISTINCT chỉ loại các binding giống nhau, ORDER BY chỉ ảnh hưởng thứ tự. Không thể giải thích mọi chênh lệch dòng bằng hai từ khóa này nếu chưa kiểm dữ liệu và inference. Thời gian hiển thị trên giao diện của tác giả chỉ là quan sát một query, chưa có repeats hoặc đối chứng để suy ra tốc độ hay lợi thế phổ quát.

**Nguồn:** Del Nostro et al. (2025), §6, Hình 11, PDF trang 12. Query và kết quả gốc
Ảnh nguyên bản BTO_Fig_11, PDF trang 12, trang bài 12. Fig. 11. Query in the SPARQL language, executed with reasoning active, meant to retrieve the properties of the characterization hardware for a battery testing experiment. The query has been carried out within the StarDog Studio environment against a StarDog 7+ triplestore where BTO’s schema and individuals have been stored, setting the ‘‘SL’’ level for reasoning. The query is shown in the uppermost section of the figure, whereas its results are shown in the lowermost section.
Nguồn ảnh BTO: Del Nostro et al., DOI https://doi.org/10.1016/j.compind.2024.104203. Bài ghi CC BY-NC-ND 4.0.

## Slide 33. Liên kết vật thật, phép đo và mô hình

**Phụ lục, ngoài 20 phút**

Figure 3 là điểm tựa rõ nhất khi giải thích tiềm năng digital twin. Vật thật có quantity, phép đo tạo dữ liệu biểu thị quantity, mô hình có biến và phương trình để tạo ước lượng quantity. EMMO cho các khái niệm và quan hệ để nối các thành phần đó. Mũi tên isValidatedBy thể hiện một kiểu quan hệ khái niệm. Nó chưa phải bằng chứng rằng mô hình đã đạt sai số chấp nhận được. Ứng dụng cần dữ liệu validation, điều kiện, phiên bản model và tiêu chí định lượng. Bốn perspective của EMMO được bài trình bày gồm reductionistic, physicalistic, perceptual và holistic. Đây là các góc mô tả bổ trợ, không phải bốn thuật toán simulation.

**Nguồn:** Clark et al. (2022), §3.2, Hình 3, PDF trang 9 / trang bài 7. Sơ đồ gốc
Ảnh nguyên bản BattINFO_Fig_03, PDF trang 9, trang bài 7. Figure 3. A simplified conceptual overview of the multidisciplinary links between the physical, material characterization, and modelling worlds in defined in EMMO. Terms are shown in blocks connected by arrows indicating relations. Arrows point from the subject to the object.
Nguồn ảnh Clark et al., DOI https://doi.org/10.1002/aenm.202102702. Bài ghi Creative Commons Attribution.

## Slide 34. Electrolyte theo chức năng và vật liệu

**Phụ lục, ngoài 20 phút**

Định nghĩa electrolyte dựa trên chức năng dẫn ion và cản dòng electron, thay vì gắn mọi trường hợp với dung dịch lỏng hữu cơ của lithium-ion. Các nhánh vật liệu cho phép mô tả electrolyte rắn, lỏng và solution cùng solvent, solute và ion species. Đây là lợi ích của chemistry-neutral. Cần phân biệt tri thức về loại chất và dữ liệu định lượng của mẫu cụ thể. Graph có charge carrier ion không tự cung cấp nồng độ, độ dẫn, transport number hay quan hệ phụ thuộc nhiệt độ. Các đại lượng đó cần nguồn và điều kiện. Một mở rộng tốt là nối concept với dữ liệu đo có provenance và model tham số được kiểm định.

**Nguồn:** Clark et al. (2022), §4.1.2, Hình 6, PDF trang 14 / trang bài 12. Sơ đồ gốc
Ảnh nguyên bản BattINFO_Fig_06, PDF trang 14, trang bài 12. Figure 6. Overview of some electrolyte relations in BattINFO.
Nguồn ảnh Clark et al., DOI https://doi.org/10.1002/aenm.202102702. Bài ghi Creative Commons Attribution.

## Slide 35. Nguồn chuẩn vẫn có định nghĩa khác nhau

**Phụ lục, ngoài 20 phút**

Table 3 đối chiếu electrode, electrolyte và electrochemical cell theo nhiều nguồn có thẩm quyền. Điểm học thuật là nguồn chuẩn không luôn dùng cùng phạm vi và điều kiện. Xây ontology cần lựa chọn khái niệm dựa trên use case và giữ annotation về nguồn. Không thể gom mọi câu định nghĩa thành synonym hoặc equivalentClass. Ví dụ định nghĩa electrode phải bao phủ electrode vật liệu đơn giản cũng như electrode composite. Cell cần ít nhất hai electrode, để vẫn cho phép reference electrode trong hệ ba điện cực. Cần tách chức năng ion bridge với separator vật liệu, tránh mọi từ separator trở thành một IRI duy nhất bất kể ngữ cảnh.

**Nguồn:** Clark et al. (2022), Bảng 3, PDF trang 12 / trang bài 10. Bảng gốc từ bài
Ảnh nguyên bản BattINFO_Table_03, PDF trang 12, trang bài 10. Table 3. Definitions of some foundational terms in electrochemistry from authoritative sources.
Nguồn ảnh Clark et al., DOI https://doi.org/10.1002/aenm.202102702. Bài ghi Creative Commons Attribution.

## Slide 36. Thứ nguyên giống nhau chưa đủ đồng nhất nghĩa

**Phụ lục, ngoài 20 phút**

Table 4 có 11 đại lượng chọn lọc: ChargeNumber, ChargeTransferCoefficient, ElectrodePotential, ElectrodeSurfaceArea, EquilibriumElectrodePotential, ExchangeCurrent, FaradaicCurrent, OpenCircuitPotential, Overpotential, SurfaceOverpotential và TransportNumber. Mỗi hàng nêu phân lớp, diễn giải, thứ nguyên và nguồn. Ví dụ các đại lượng điện thế đều có thể dùng V nhưng cần reference và điều kiện khác nhau. Một thuật toán chỉ kiểm unit có thể chấp nhận sai việc dùng OCV cho equilibrium electrode potential trong model. Mở rộng hợp lý là contract cho từng input model, bao gồm quantity kind, bearer, reference, thời điểm và điều kiện. Đây là loại kiểm tra semantic có thể xây gold cases và mutation tests để đánh giá.

**Nguồn:** Clark et al. (2022), Bảng 4, PDF trang 16 / trang bài 14. Bảng gốc gồm 11 quantity chọn lọc
Ảnh nguyên bản BattINFO_Table_04, PDF trang 16, trang bài 14. Table 4. Overview of selected quantities used in the battery domain, as defined in BattINFO; A more extensive list and a guide to interpreting the physical dimensions are provided in Tables S4 and S5, Supporting Information.
Nguồn ảnh Clark et al., DOI https://doi.org/10.1002/aenm.202102702. Bài ghi Creative Commons Attribution.

## Slide 37. Quan hệ vật liệu cần dữ liệu và giả thiết

**Phụ lục, ngoài 20 phút**

Ba phương trình là ảnh trích nguyên từ bài, giữ ký hiệu và số phương trình. Ontology có thể tổ chức quantity và dependency, nhưng không thay phương pháp giải số. Nernst cần reaction quotient cùng nhiệt độ nhiệt động, charge number và thế chuẩn theo định nghĩa. Butler–Volmer cần exchange current, transfer coefficients và overpotential theo quy ước phù hợp. Surface overpotential nối các potential với equilibrium potential, nên reference và domain của từng quantity quan trọng. Để tái lập model cần nguồn tham số, đơn vị, trạng thái, reference, quy ước và miền áp dụng và đối chiếu độc lập. Việc chỉ có graph với tên biến chưa tạo thành một mô hình được kiểm chứng.

**Nguồn:** Clark et al. (2022), Equations (1)–(3), PDF trang 16–17 / trang bài 14–15. Ảnh trích gốc

## Slide 38. Hai nguồn chính và cách tra hình

**Phụ lục, ngoài 20 phút**

Nguồn BTO: Del Nostro và cộng sự, Battery testing ontology: An EMMO-based semantic framework for representing knowledge in battery testing and battery quality control, Computers in Industry 164 (2025), 104203, DOI 10.1016/j.compind.2024.104203. Nguồn BattINFO: Clark và cộng sự, Toward a Unified Description of Battery Data, Advanced Energy Materials 12(17) (2022), 2102702, DOI 10.1002/aenm.202102702. BTO đã đọc đủ 16 trang. Clark đã đọc đủ 26 trang bài chính trong PDF 28 trang, gồm bìa DTU và một trang quảng cáo. Supporting Information riêng của Clark, trong đó có các bảng S1–S5 được main paper dẫn tới, chưa thu nhận được và không nằm trong phạm vi phân tích. Atlas kèm gói có đủ 28 hình và bảng gốc của hai main papers. Các sơ đồ trong slide giữ nguyên nội dung. BTO ghi CC BY-NC-ND 4.0, Clark ghi Creative Commons Attribution trên bài. Định nghĩa anode/cathode đối chiếu IUPAC Gold Book. Lưu ý OWL open-world và cardinality đối chiếu W3C OWL 2 Structural Specification. Nguồn bổ sung: IUPAC Gold Book, Anode https://goldbook.iupac.org/terms/view/A00370 và Cathode https://goldbook.iupac.org/terms/view/C00905. W3C OWL 2 Structural Specification, global restrictions: https://www.w3.org/TR/owl2-syntax/#Global_Restrictions_on_Axioms_in_OWL_2_DL .

**Nguồn:** Hình, bảng và phương trình trích nguyên bản từ PDF. Nhận định mới ghi nhãn phân tích hoặc đề xuất
