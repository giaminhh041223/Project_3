# Clark 2022: phân tích BattINFO từ bài báo đến khả năng kế thừa

**Nguồn chính:** Simon Clark và cộng sự, *Toward a Unified Description of Battery Data*, *Advanced Energy Materials* 12(17), 2102702 (2022), DOI [10.1002/aenm.202102702](https://doi.org/10.1002/aenm.202102702). Dùng publisher PDF 28 trang trong `bai_giang_bto_battinfo/sources/BattINFO_Clark_2022.pdf`; SHA-256 `96a04a269bad619a039a23d76f2d775be88345cec7c7000db173cd3811ad3bdb`. PDF 1 là bìa DTU, PDF 2 là quảng cáo dạng ảnh, PDF 3–28 là 26 trang bài. Trong brief này `PDF 13 / bài 11` nghĩa vị trí trong tệp và số trang article in dưới chân trang.

**Cách đọc nhãn:** **[Bài báo]** là điều tác giả trình bày trong main paper; **[Phê bình]** là phân tích của người đọc; **[Đề xuất]** là thiết kế phát triển, chưa phải kết quả trong bài. **[Tái cấu trúc để giải thích]** là trình tự do người đọc tổng hợp từ nhiều section; không khẳng định tác giả đã công bố một pipeline thực thi có đúng từng bước ấy.

Đây là brief về chính paper và kiến trúc miền. Các bằng chứng triển khai hay tiến độ của một dự án riêng không được dùng để thay cho kết quả của Clark. Main paper đã được đọc đầy đủ, gồm 10 hình và 4 bảng. Supporting Information được main paper dẫn tới nhưng chưa thu nhận; không khẳng định đã phân tích các bảng SI.

## 1. Bài này nghiên cứu miền nào và đặt vấn đề ở đâu?

**[Bài báo; Abstract/Section 1, PDF 3–5 / bài 1–3]** Miền lớn là số hóa dữ liệu pin, từ nghiên cứu vật liệu và thiết kế cell đến chế tạo, sử dụng và tái chế. Bài chọn hai nhánh cụ thể: BattINFO tập trung cell, thành phần, vật liệu và interface điện hóa; BVCO tập trung quá trình và chuỗi giá trị. Cả hai cùng xuất phát từ EMMO để dùng một nền khái niệm tương thích với các miền khoa học khác.

Vấn đề xuất phát là dữ liệu nhiều nhưng khó kết hợp: tên gọi không thống nhất, một tên có nhiều nghĩa, metadata thiếu điều kiện, file và phần mềm dùng các định dạng khác nhau. Một nhà máy phải hiểu cả dữ liệu của nhà cung cấp, thiết bị đo và dây chuyền; một nghiên cứu AI phải phối hợp dữ liệu nhiều lab. Chỉ có file CSV dễ đọc chưa giải quyết được nghĩa của từng giá trị.

Ví dụ mở đầu có sức thuyết phục nhất là từ “battery”: một nơi chỉ cell, nơi khác chỉ pack. Đó là mâu thuẫn **phạm vi đối tượng**, không phải lỗi chính tả. Việc đồng nhất nhãn mà bỏ cấp vật lý sẽ tạo một bảng sạch về cú pháp nhưng sai về khoa học. Figure 5 cung cấp cấu trúc để giải quyết khác biệt này.

**[Phê bình]** Bài nhắm vào interoperability ngữ nghĩa. Nó không xác lập rằng ontology là giải pháp duy nhất cho mọi lỗi tích hợp; schema dữ liệu tốt, metadata chuẩn hóa và validation tường minh cũng có thể giải quyết nhiều trường hợp. Giá trị bổ sung của ontology cần được xét ở khả năng dùng chung nghĩa, nối các miền, suy luận theo quan hệ và quản trị tri thức khi hệ thống mở rộng.

## 2. Mục tiêu và câu hỏi mà bài thực sự trả lời

**[Bài báo; Section 1 và 7, PDF 4–5, 22–23 / bài 2–3, 20–21]** Bài muốn giới thiệu cộng đồng pin về ontology, giải thích nền Semantic Web/EMMO, khảo sát các hoạt động ontology liên quan và cho thấy BattINFO/BVCO có thể tổ chức một ngôn ngữ chung cho dữ liệu pin. BattINFO được định hướng chemistry-neutral, phát triển mở và hỗ trợ interoperability cùng AI workflows.

**[Tái cấu trúc để giải thích]** Có thể chuyển luận đề của paper thành ba câu hỏi để thuyết trình:

1. Cần mô tả những loại đối tượng, quá trình và đại lượng nào để dữ liệu pin từ nhiều bên giữ được ý nghĩa?
2. Có thể dùng lại nền tảng/chuẩn nào để tránh mỗi nhóm tự định nghĩa toàn bộ thế giới pin?
3. Một cách mô tả chung sẽ hỗ trợ truy xuất, trao đổi, modelling và vòng đời ra sao; còn những khó khăn gì để được sử dụng thực tế?

**[Phê bình]** Paper không trả lời câu hỏi “dùng BattINFO tiết kiệm bao nhiêu phần trăm điện năng”, “tối ưu SoC hơn bao nhiêu” hoặc “tăng độ chính xác AI bao nhiêu trên một benchmark”. Khi báo cáo cần giữ động từ “hỗ trợ”, “tạo điều kiện”, “đề xuất” cho các ứng dụng chưa được đo.

## 3. Methodology: tác giả dùng phương pháp gì?

**[Bài báo]** Đây là **review có giải thích khái niệm, tổng hợp hệ sinh thái và giới thiệu thiết kế ontology**. Tác giả dẫn các chuẩn thuật ngữ, ontology nền và các sáng kiến dữ liệu; so sánh định nghĩa điện hóa; minh họa quan hệ bằng sơ đồ; bàn về ứng dụng và thách thức. Cấu trúc main paper gồm Semantic Web → applied ontology/EMMO → battery domain ontologies → ứng dụng → thách thức → tổng kết.

**[Phê bình về phương pháp]** Main paper không trình bày protocol systematic review với database search, search string, số bài qua từng bước sàng lọc hoặc risk-of-bias. Nó cũng không trình bày thí nghiệm đối chứng có tập dữ liệu huấn luyện/kiểm tra, thuật toán tối ưu, baseline và significance test. Vì vậy nên đánh giá bằng tính rõ nghĩa, nguồn định nghĩa, sự nhất quán kiến trúc và khả năng ứng dụng được lập luận; không dùng tiêu chí của một benchmark paper rồi nói tác giả đã chứng minh các hiệu quả mà họ chỉ dự kiến.

**[Bài báo; Section 4/Table 3, PDF 10–14 / bài 8–12]** Phần phương pháp thiết kế đáng chú ý nhất là **đối chiếu nhiều định nghĩa uy tín trước khi chọn mô hình**. Một class không chỉ có label: tối thiểu phải có lời giải thích nghĩa, thuộc tính và quan hệ. Khi các định nghĩa khác nhau, tác giả chọn theo bản chất/khả năng tổng quát hóa và giữ các cách hiểu khác ở annotation để người dùng tra cứu.

## 4. BattINFO được xây dựa trên những gì?

| Nền dùng trong paper | Vai trò cụ thể | Bằng chứng trong main paper | Giới hạn cần giữ |
|---|---|---|---|
| RDF và định danh URI/IRI | Biểu diễn assertion, khái niệm và quan hệ có hướng; liên kết các nguồn | Section 2, PDF 5–6 / bài 3–4 | IRI không tự bảo đảm dữ liệu đúng hoặc hai nhãn tương đương |
| OWL/Description Logic | Biểu diễn class, restriction và axiom để máy suy luận hệ quả | Section 3, PDF 6–7 / bài 4–5; Table 1 | Reasoning logic khác numerical simulation và kiểm đủ dữ liệu |
| EMMO | Nền top/middle-level cho vật lý, vật liệu, quá trình, phép đo, mô hình và đại lượng | Section 3.2, PDF 8–9 / bài 6–7; Figure 3 | Chọn nền không tự chứng minh mọi module/release tương thích |
| Bốn EMMO perspectives trong snapshot bài | Phân loại theo direct parthood, vật lý, perception/symbol và process/role | PDF 8 / bài 6 | Perspective là góc nhìn có cấu trúc, không cho phép diễn giải tùy ý |
| IUPAC | Định nghĩa và khuyến nghị điện hóa, quantity và thuật ngữ | Section 4; Tables 3–4, PDF 12, 16 / bài 10, 14 | Cần kiểm tra convention, source/version và scope từng định nghĩa |
| IEC, thêm ANSI/IEEE trong tổng quan | Thuật ngữ battery/cell/pack, kích thước, nomenclature, characterization | PDF 10–12, 15 / bài 8–10, 13 | Review không xác nhận một sản phẩm cụ thể tuân thủ tiêu chuẩn |
| Sách điện hóa nền | Bổ sung định nghĩa và physical meaning khi cần | Table 3; PDF 12–14 / bài 10–12 | Nhiều định nghĩa gần nhau vẫn có commitments khác nhau |
| MODA/OSMO, CHADA và hệ sinh thái EMMO | Dùng lại metadata/workflow modelling và characterization, giảm xây lại từ đầu | Section 3.3, PDF 9–10 / bài 7–8; Table 2 | CHADA không được trình bày như một validator hoàn chỉnh đang chạy |
| BVCO và GPO | Mô tả input/output/process và chuỗi chế tạo–sử dụng–tái chế | Section 4.2, PDF 17–19 / bài 15–17; Figures 9–10 | Ontology chuỗi giá trị chưa tự tính LCA, lịch sản xuất hay hiệu quả kinh tế |
| Protégé, reasoners, Python ontology tooling, Git | Biên tập, duyệt ontology, reasoning, chia sẻ và quản lý phát triển | Sections 3/4.1, PDF 6, 11–12, 17 | Danh sách tool không thay raw logs hoặc kiểm thử của một release |

**Dữ liệu sử dụng:** main paper dùng khái niệm, định nghĩa, ontology và ví dụ minh họa; không có một tập time series vận hành BESS làm benchmark. Figure 4 là ảnh Protégé; Figures 3/5/7/8/10 là sơ đồ biểu diễn tri thức. Table 4 là danh mục quantity; nó không phải bảng kết quả đo hiệu suất pin.

**Version trong bài:** Section 4.1.6 ghi snapshot tháng 8/2021 gồm 271 terms, 205 tách vào nhánh electrochemistry và khoảng 30 generic terms ở nhánh riêng (PDF 17 / bài 15). Planned stable release tháng 2/2022 là kế hoạch thời điểm viết. Không thay các con số lịch sử này bằng số class của một repository hiện nay rồi gọi là tái lập bài.

## 5. Diễn giải trình tự xây ontology thành bảy bước

Đây là **[Tái cấu trúc để giải thích]**, tổng hợp từ Sections 2–4. Tác giả không công bố trong main paper một script bảy bước hay benchmark chạy trọn pipeline.

### Bước 1 — Chốt phạm vi và mức hạt

Tách cấp cell/interface của BattINFO khỏi cấp process/value-chain của BVCO. Trong một phạm vi cần biết đối tượng là battery, pack, cell, electrochemical cell, electrode hay vật liệu. Figure 5, PDF 13 / bài 11, minh họa mô hình cấu tạo và phân lớp.

**Tại sao cần:** một điện áp của cell và một điện áp của pack có cùng dimension nhưng không dùng cùng limit. Không chốt đối tượng trước thì bước mapping unit có thể vẫn đúng mà quyết định sau đó sai.

### Bước 2 — Chọn khái niệm nền và quan hệ có nghĩa

Dùng EMMO để tổ chức physical entity, property, process, measurement, quantity, variable, equation và model. Figure 3, PDF 9 / bài 7, giải thích mối nối giữa vật thật, phép đo và mô hình. Table 1 phân biệt class/individual/relation/restriction/annotation/axiom.

**Tại sao cần:** một cell cụ thể không phải class BatteryCell; cell có electrode không có nghĩa cell là một electrode. Các phân biệt này quyết định truy vấn và suy luận.

### Bước 3 — Chọn định nghĩa điện hóa có nguồn và giữ chemistry-neutral

Đối chiếu IUPAC, IEC và sách chuyên ngành ở Table 3. Electrode phải được mô tả đủ rộng cho composite Li-ion hoặc kim loại đơn giản; electrolyte phải thể hiện vai trò ion/electron; electrochemical cell không bị ép chỉ đúng hai electrodes. Sections 4.1.1–4.1.3, PDF 12–14 / bài 10–12.

**Tại sao cần:** nếu định nghĩa electrode luôn bắt buộc current collector/binder/additive thì một zinc foil bị loại sai. Muốn chemistry-neutral phải bắt đầu từ nature/function tổng quát, thêm subclass cho kiến trúc chuyên biệt.

### Bước 4 — Mô hình hóa component, role và trạng thái chức năng

Figure 5 nối battery, pack, cell, electrode và ion bridge. Tên positive/negative electrode được dùng để tránh đóng đinh anode/cathode của một chế độ cho mọi quá trình. Figure 10 nối fabricated parts trong BVCO với functional parts của BattINFO theo bước cell filling/electrolyte extraction.

**Tại sao cần:** một thành phần đã chế tạo để làm electrode và một electrode đang tương tác với electrolyte khác trạng thái/vai trò; thời điểm và process context có ý nghĩa.

### Bước 5 — Nối kết quả với phép đo, hệ đo và đại lượng

Figure 7, PDF 15 / bài 13, tách measurement, result, measuring system, instrument và property. Table 4, PDF 16 / bài 14, gắn quantity với definition, quan hệ và dimension. Tên instrument ở domain-level là class; một thiết bị ở lab cần individual/application model.

**Tại sao cần:** một giá trị 3.7 V chưa nói đó là voltage giữa terminal cell, electrode potential so với reference hay một đại lượng ước lượng. Unit giúp kiểm tương thích dimension, không xác nhận đầy đủ observable.

### Bước 6 — Liên kết với mô hình và các miền kế cận

Figure 8, PDF 17 / bài 15, biểu diễn phụ thuộc quantity trong Nernst và Butler–Volmer; BVCO/GPO nối process và vòng đời. EMMO/OSMO/CHADA là hướng dùng lại tri thức thay vì chép mới mọi khái niệm.

**Tại sao cần:** máy có thể tìm tham số/đại lượng liên quan; solver có thể được cấp đúng dữ liệu nếu các mapping và assumptions được kiểm. Graph không thay solver.

### Bước 7 — Công bố mở, duy trì cùng cộng đồng và tích hợp công cụ

Paper mô tả repository công khai, annotations, Protégé/Python tooling, semantic wiki và nhu cầu UI/conversion tools (Sections 4.1.6 và 6). Phát triển tiếp cần người dùng miền và công cụ dữ liệu tham gia; chỉ ontology file sẽ khó được dùng rộng.

**Tại sao cần:** chi phí cung cấp metadata có thể làm người dùng bỏ qua chuẩn. Adoption là một phần phương pháp phát triển tri thức, không chỉ công việc giao diện sau cùng.

## 6. Kết quả thực sự của paper và mức chấp nhận phù hợp

| Kết quả đọc được | Đã có loại bằng chứng nào? | Chưa được main paper chứng minh |
|---|---|---|
| Nền giải thích RDF/OWL/EMMO và ontology battery | Diễn giải, dẫn tài liệu và sơ đồ | Không là so sánh định lượng với mọi mô hình dữ liệu khác |
| BattINFO có bộ khái niệm/quan hệ chemistry-neutral | Định nghĩa, sơ đồ cấu trúc, Table 3 và snapshot số terms | Không là chứng nhận đúng vật lý cho mọi chemistry |
| Mô hình quantity/measurement/material relation | Figures 3/7/8 và Table 4 | Không là solver thực thi Nernst/Butler–Volmer với dữ liệu đã kiểm định |
| Nối BattINFO và BVCO theo functional/fabricated parts | Figure 10 và giải thích process | Không là một digital twin nhà máy đã đồng bộ sensor và hiệu chuẩn |
| Ba nhóm ứng dụng interoperability | Ví dụ neutral authoring, concept search, common access | Không có retrieval precision/recall, chi phí integration hay hiệu quả điều khiển được đo |
| Hướng cộng đồng/tool integration | Thảo luận thách thức, repository và công cụ | Không có thử nghiệm adoption người dùng hoặc effort study trong paper |

**[Phê bình]** Một cách bảo vệ công bằng là gọi đây là đóng góp **kiến trúc tri thức và nền tảng cộng đồng**. Điều đó có giá trị khác với một đóng góp thuật toán điều khiển. Hạn chế về benchmark là khoảng trống để nghiên cứu tiếp, không làm mất đóng góp giải thích và mô hình hóa của paper.

## 7. Những ứng dụng nào có cơ chế hợp lý?

**[Bài báo; Section 5, PDF 19–21 / bài 17–19]** Ba nhóm ứng dụng chính:

1. **Neutral authoring:** mô tả dữ liệu/phần mềm theo một mô hình chung rồi chuyển tới các hệ đích. Cơ chế nằm ở mapping giữa concept và cấu trúc dữ liệu; parser/API vẫn cần được viết hoặc sinh và kiểm tra.
2. **Concept-based search:** truy vấn dựa lớp và quan hệ để tìm dữ liệu không trùng keyword. Ví dụ tomography/positive-electrode cho thấy class, partonomy và vocabulary hỗ trợ mở rộng truy xuất. Các synonym theo role cần ngữ cảnh.
3. **Common access:** nhiều người/phần mềm dùng một cách hiểu để truy cập dữ liệu, code và dịch vụ. Provenance, scope không gian/thời gian, observable và raw/processed status là điều kiện giúp tái sử dụng có ý nghĩa.

**[Bài báo]** Battery passport, workflows modelling nhiều mức hạt, AI và digital twins là các hướng paper thảo luận. Bài mô tả digital twin cần properties vật thật, performance models và sensor state; một scene 3D đẹp mới minh họa hình học/trạng thái, chưa xác nhận được mô hình hành vi hay liên kết với vật thật.

**[Phê bình]** Trong một hệ thống chỉ có một nguồn đã thống nhất và vài rules tĩnh, ontology có thể tăng độ phức tạp mà chưa mang lợi ích đáng kể. Lý do dùng ontology mạnh hơn khi cần nối nhiều nguồn/miền, giữ ngữ nghĩa qua version và truy nguyên chuỗi quyết định. Ứng dụng nên bắt đầu từ câu hỏi cần trả lời thay vì số class muốn có.

## 8. Điểm mạnh có thể kế thừa trực tiếp

### 8.1. Định nghĩa trước nhãn

**[Bài báo; Table 3, Sections 4.1.1–4.1.3]** Các từ gần nhau vẫn được đối chiếu nghĩa và nguồn. **[Kế thừa]** Mỗi term cần definition, source, intended scope và note về biến thể; mapping phải có người chịu trách nhiệm và bằng chứng, không chỉ từ điển đồng nghĩa.

### 8.2. Phân biệt isA, hasPart và role

**[Bài báo; Figures 5 và 10]** Taxonomy, cấu tạo và chức năng được thể hiện khác nhau. **[Kế thừa]** Dùng typed relations ngay từ schema; ghi rõ state/process/time cho role. Truy vấn có thể kiểm “thuộc loại gì”, “là bộ phận của gì” và “đang làm vai trò gì” riêng rẽ.

### 8.3. Chemistry-neutral nhưng có subclass chuyên biệt

**[Bài báo; PDF 13–14]** Không ép một architecture pin phổ biến thành định nghĩa cho mọi chemistry. **[Kế thừa]** Giữ lớp lõi ít commitments; thêm module theo chemistry/format/measurement khi cần. Mỗi extension có phạm vi và assumptions.

### 8.4. Quantity và measurement nối dữ liệu với model

**[Bài báo; Figures 3/7/8; Table 4]** Các con số được đặt trong observable, quy trình và model dependency. **[Kế thừa]** Tách quantity kind, numeric value, unit, reference và context; giữ liên kết source process và model parameter. Đây là nền tốt để kiểm điều kiện trước khi tái sử dụng.

### 8.5. Reuse và cộng đồng là kiến trúc cốt lõi

**[Bài báo; Figure 2, Table 2, Sections 3.3/6]** Module dùng lại và phát triển mở giúp tránh các “đảo” ontology. **[Kế thừa]** Pin release/imports, ghi license/attribution, quản lý deprecation/mapping và kiểm regression khi module nền đổi. UI tạo metadata phải giảm công nhập liệu.

## 9. Điểm yếu/điểm gãy: counterexample và cách khắc phục

Các dòng sau là **[Phê bình]**; cột giải pháp là **[Đề xuất]**. Đây không phải những failure đã được chạy và đo trong paper.

| Điểm gãy | Counterexample cụ thể | Vì sao ontology trong paper chưa tự giải quyết? | Cách khắc phục có thể kiểm chứng |
|---|---|---|---|
| Semantics chưa đủ validation | Cell được assert kiểu BatteryCell nhưng file thiếu electrode/measurement source; hệ vẫn không có mâu thuẫn logic | Open-world không xem thiếu assertion là sai; tồn tại logic không yêu cầu một field xuất hiện trong file | Application profile với required fields, SHACL hoặc validator tương đương; tách `unknown`/`invalid`/`valid`; negative fixtures |
| Unit/dimension chưa đủ meaning | 3.7 V electrode potential so với Li/Li+ bị dùng làm terminal voltage; hai kết quả capacity đo ở nhiệt độ khác nhau bị xếp chung | Cùng V hoặc Ah không có nghĩa cùng observable/điều kiện | Quantity kind + reference electrode + subject scope + protocol/context; test semantic mismatch với oracle |
| Role thay đổi theo process | Electrode dương đang charge bị rule gán cathode chỉ vì label positive electrode | Role anode/cathode gắn quá trình phản ứng, không phải synonym bất biến | Mô hình process occurrence/state và role có thời gian hiệu lực; query role với mode và context |
| Physics-neutral bị hiểu thành physics-universal | Dùng mô tả điện giải lý tưởng để suy mức electronic leakage bằng 0 trong một vật liệu thực không lý tưởng | Ontological definition mô tả loại/chức năng, không cho phép suy mọi numerical property hoặc độ lý tưởng | Tách chức năng intended khỏi measured performance; property kèm uncertainty, điều kiện và applicability; kiểm với chuyên gia chemistry |
| Cấu trúc quá đặc thù loại bỏ hệ hợp lệ | Bắt mọi electrode có binder/collector thì zinc foil không vào lớp; bắt đúng hai electrodes thì cell ba-electrode bị loại | Generality bị phá khi extension riêng được nâng lên core | Core tối thiểu chemistry-neutral, extension rõ scope; conformance cases cho architectures ngoài Li-ion |
| Ontology dependencies thay đổi | Import hai version có namespace hoặc property semantics khác nhau; label trùng tạo cảm giác cùng nghĩa | Reuse cần version policy; cùng nền EMMO không là bằng chứng tự động tương thích release | Lock imports/hash/IRI, migration mapping có review, CI profile/consistency/CQ regression; không khai equivalentClass chỉ bằng label |
| Graph phương trình thiếu computational contract | Có đủ node T và Q nhưng T được truyền dạng degC, Q bị lấy nhầm điện lượng, hoặc dùng sai reference/sign convention | Dependency edges không xác định đầy đủ vai trò biến, unit conversion, assumptions hay numerical algorithm | Model descriptor có inputs/outputs/units/assumptions/reference/domain, checked adapter và solver tests; từ chối khi context thiếu |
| Provenance có nhưng chưa đủ reliability | Hai nguồn khác nhau cung cấp limits mâu thuẫn; nguồn cũ hết hạn vẫn được dùng | “Có nguồn” không giải quyết authority, validity window và uncertainty | Source authority/quality policy, version/time validity, conflict resolution hoặc abstention; trace statement-level tới source passages |
| Kết quả retrieval không tương đương scientific comparability | Search tìm được hai curve của cùng class cell, nhưng một đo post-mortem, một operando | Class match không xác nhận điều kiện/thí nghiệm tương thích | Context-aware query; kết quả ba trạng thái compatible/incompatible/insufficient evidence; benchmark đánh giá cả false acceptance |
| Chưa tách lợi ích ontology khỏi engineering tốt | KG thắng một script không đổi mA→A, nhưng JSON chuẩn hóa có bảng unit/rules giống hệt cũng thắng như vậy | Baseline yếu làm hiệu quả do chuẩn hóa bị gán cho representation ontology | So ba baseline: raw rules, schema/JSON/SQL chuẩn hóa và ontology; cùng data/rules/solver/limits/budget; báo effort/maintenance bên cạnh accuracy |
| Chi phí adoption có thể vượt lợi ích | Lab phải nhập nhiều metadata nên dùng free-text hoặc bỏ source fields | Vocabulary phong phú chưa làm thao tác dễ hơn | UI theo workflow, templates, auto-capture từ thiết bị; đo thời gian nhập, tỷ lệ thiếu/sai và khả năng sửa đúng |

### Lưu ý riêng: anode/cathode trong nguồn

**[Bài báo có lỗi diễn đạt; PDF 13 / bài 11]** Một câu ghép oxidation với cathode và reduction với anode bị đảo. Phần sau cùng trang mô tả positive electrode là cathode khi discharge và anode khi charge. **[Đối chiếu nguồn sơ cấp]** Theo IUPAC, anode gắn oxy hóa và cathode gắn khử ([anode](https://goldbook.iupac.org/terms/view/A00370), [cathode](https://goldbook.iupac.org/terms/view/C00905)). Khi báo cáo không sao chép lỗi này. Sự tồn tại của lỗi câu chữ cũng chưa chứng minh một release ontology cụ thể chứa axiom sai; muốn kết luận phải kiểm TTL/OWL của release đó.

### Lưu ý riêng: OWL restrictions và quan hệ bộ phận

**[Phê bình kỹ thuật; ví dụ ở PDF 6 / bài 4]** Suy luận từ parts của parts cần biết property có bắc cầu hay một chain tương ứng. Trong OWL 2 DL, cardinality restrictions còn bị giới hạn bởi tính simple của property; không nên chép ví dụ giản lược thành property bắc cầu rồi dùng cardinality trên chính property ấy mà bỏ kiểm profile. **[Đề xuất]** Tách direct parthood dùng đếm và parthood rộng dùng truy vết; kiểm reasoner/profile theo release. Căn cứ: [W3C OWL 2 Structural Specification, Section 11](https://www.w3.org/TR/owl2-syntax/#Global_Restrictions_on_Axioms_in_OWL_2_DL).

## 10. Tiềm năng tái cấu trúc: giữ core, bổ sung các lớp còn thiếu

Tất cả mục trong phần này là **[Đề xuất]**, không khẳng định main paper đã triển khai.

### 10.1. Tổ chức theo câu hỏi và contract thay vì một graph lớn khó kiểm

Giữ vocabulary vật lý/điện hóa của BattINFO làm core. Tách tối thiểu năm module: object/partonomy; measurement/workflow; quantity/unit/reference; assertion/evidence/context; model/decision contract. Module value-chain/time-state liên kết chế tạo, sử dụng và recycling. Mỗi module có competency questions, fixtures, import lock và tiêu chí acceptance riêng.

Điểm mới cần đo là **một phát biểu có đủ điều kiện để được dùng cho tác vụ cụ thể hay không**. Cùng một measurement có thể hợp lệ để vẽ curve nhưng chưa đủ để kết luận rated capacity, SoH, pack limit hay control authority. Validity phải được xét theo intended use.

### 10.2. Biến “một số đo” thành assertion có scope và evidence

Mẫu assertion tối thiểu đề nghị gồm subject identity/scope; quantity kind; raw value/unit; canonical value/unit và phép đổi; measurement/protocol; context/time; source/version/locator; uncertainty; status và lý do unresolved. Không ghi đè raw data sau mapping. Khi có nhiều nguồn thì giữ các statement riêng và provenance riêng để không biến nguồn mâu thuẫn thành một giá trị duy nhất.

**Counterexample dùng để kiểm:** một q tích lũy trong nhánh sạc có unit Ah nhưng không phải dung lượng đầy đủ; một T có unit degC nhưng chưa biết sensor nằm cell hay chamber. Hệ nên trả thiếu bằng chứng ở tác vụ đòi cell temperature hoặc capacity, thay vì suy đúng chỉ từ unit.

### 10.3. Nối BattINFO với ontology workflow thử nghiệm

BattINFO trả lời “đối tượng/đại lượng này là gì”; ontology testing như BTO/CHAMEO có thể bổ sung “đã đo bằng quy trình nào, thiết bị nào, calibration/preparation nào và output nào”. Phải lập mapping theo definition và version, không chỉ chép label. Các giai đoạn measurement và process context cung cấp điều kiện tái sử dụng.

**Giá trị cần chứng minh:** phát hiện một phép thử thiếu calibration evidence hoặc dữ liệu khác context trước khi dùng làm parameter/limit. Không khẳng định file ontology tự xác nhận calibration vật lý đã được thực hiện.

### 10.4. Nối mô hình số qua adapter có kiểm định

Figure 8 cung cấp cảm hứng cho dependency discovery. Phát triển tiếp cần descriptor cho numerical model với input/output, unit, reference/sign convention, applicability và uncertainty. Adapter mapping từ measurements sang model variables phải kiểm điều kiện; optimizer nhận dữ liệu đã đủ contract. Nếu thiếu, trả unresolved hoặc fallback có khai báo.

Đối với phương trình trong bài: T của Nernst/Butler–Volmer là nhiệt độ nhiệt động; Q trong Nernst là reaction quotient, không phải điện lượng q. Cần giữ cả role và physical meaning bên cạnh ký hiệu biến để tránh ánh xạ sai.

### 10.5. Thiết kế đánh giá công bằng trước khi tuyên bố lợi ích

Một benchmark hợp lý gồm dữ liệu sạch; khác nhãn/đơn vị; scope cell/pack; reference mismatch; protocol/context mismatch; thiếu nguồn; nguồn mâu thuẫn và thay version. Có oracle được viết độc lập với pipeline. Baseline mạnh dùng JSON/SQL có cùng bảng mapping, rules, conversions và policies như KG. Cùng optimizer cho mọi nhánh nếu đo vận hành.

Đo riêng: correctness của mapping/query/validation, false acceptance/abstention, provenance traceability; chi phí tạo/bảo trì mapping khi thêm nguồn; rồi mới đến chỉ số vật lý/kinh tế trong simulator có khai báo mô hình. Nếu hệ chuẩn hóa và KG cho cùng quyết định trên dữ liệu sạch, đó là tính công bằng cần có; lợi ích ontology có thể xuất hiện ở reuse, compositional queries, diagnostics và effort khi mở rộng.

## 11. Mười luận điểm mạnh để đưa vào thuyết trình

| Luận điểm | Nhãn và bằng chứng | Câu nói thuyết trình có thể dùng |
|---|---|---|
| 1. Vấn đề chính là mất nghĩa khi dữ liệu đi qua ranh giới lab/phần mềm/cấp vật lý | **[Bài báo]** Section 1; PDF 4–5; Figure 5 PDF 13 | “Một từ battery có thể là cell hoặc pack. Nếu không giữ phạm vi, đổi file đúng định dạng vẫn có thể dùng dữ liệu sai.” |
| 2. Đóng góp của Clark là kiến trúc ngôn ngữ và tri thức chung | **[Bài báo]** Abstract, Sections 1/7 | “Đây là review xây nền interoperability; hiệu quả tối ưu vận hành là bước cần chứng minh sau.” |
| 3. Chemistry-neutral được thực hiện bằng chọn bản chất chung rồi mở rộng lớp chuyên biệt | **[Bài báo]** Section 4.1.1; Table 3; PDF 12–13 | “Nếu lấy điện cực composite Li-ion làm định nghĩa chung, zinc foil sẽ bị loại sai. BattINFO tránh lỗi đó bằng core tổng quát.” |
| 4. isA, hasPart và role trả lời ba câu hỏi khác nhau | **[Bài báo]** Figures 5/10; PDF 13/18 | “Cell là một loại battery; electrode là bộ phận; anode/cathode là vai trò gắn với quá trình.” |
| 5. EMMO nối ba thế giới vốn tách rời | **[Bài báo]** Figure 3; PDF 9 | “Vật thật có thuộc tính, phép đo tạo dữ liệu, mô hình chứa biến và phương trình. Ontology cung cấp cầu nối ý nghĩa giữa chúng.” |
| 6. Unit đúng vẫn có thể dùng dữ liệu sai | **[Phê bình dựa mô hình paper]** Table 4 và Figure 7; PDF 15–16 | “Các đại lượng cùng đơn vị V không tự là cùng observable; cần reference, đối tượng và điều kiện đo.” |
| 7. Graph phương trình giúp tìm phụ thuộc, chưa thay numerical solver | **[Bài báo + phê bình]** Figure 8 và Eq1–3; PDF 16–17 | “Biết Nernst và Butler–Volmer nối qua đại lượng nào chưa đủ để tính; còn cần unit, tham số, giả thiết và quy ước dấu.” |
| 8. Một vật có thể đổi trạng thái chức năng theo vòng đời | **[Bài báo]** Figure 10 và Section 4.2; PDF 18–19 | “Fabricated electrode chỉ trở thành functional electrode trong context phù hợp; passport và twin cần giữ thời điểm và quá trình.” |
| 9. Ontology cần validation, provenance và governance để được dùng an toàn cho tác vụ | **[Phê bình/đề xuất]** Sections 3/6; Figures 7/10 | “Thiếu metadata không tự thành sai trong OWL. Tôi đề xuất lớp kiểm hồ sơ và evidence theo intended use.” |
| 10. Cần đối chứng với engineering chuẩn hóa tốt | **[Đề xuất đánh giá]** Phát triển từ các ứng dụng Section 5 | “Tôi sẽ so với rule-base đã có cùng mapping và context, để không gán lợi ích của viết đúng quy tắc cho riêng ontology.” |

## 12. Gợi ý mạch slide chỉ kể về paper

Nếu dành khoảng 7–8 phút cho Clark trong báo cáo hai bài, có thể dùng năm slide. Slide 1 đặt vấn đề và mục tiêu bằng ví dụ battery cell/pack. Slide 2 giải thích methodology và stack RDF/OWL–EMMO–domain/application bằng Figure 2 hoặc 3. Slide 3 phân tích mô hình vật lý với Figure 5 và ví dụ chemistry-neutral. Slide 4 nối measurement/quantity/model bằng Figure 7; Figure 8 và Table 4 làm backup. Slide 5 nêu kết quả thật, ứng dụng, hai điểm gãy và hướng tái cấu trúc có benchmark công bằng. Figure 10 hỗ trợ phần temporal/context hoặc backup.

Sáu ảnh gốc chọn sẵn trong `talk_assets/`: Figures 3, 5, 7, 8, 10 và Table 4. Caption gốc/locator/hash có trong `source_assets.json`; Eq1–3 có trong `equations/manifest.json`. Không cần trình chiếu mọi hình để chứng minh đã đọc toàn văn; phần phân tích sâu và backup chứa đủ 10 hình/4 bảng để trả lời.

