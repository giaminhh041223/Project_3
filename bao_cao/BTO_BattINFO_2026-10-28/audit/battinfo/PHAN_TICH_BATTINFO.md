# Đọc toàn văn BattINFO: Clark và cộng sự, Toward a Unified Description of Battery Data

Ngày kiểm tra: 28/10/2026. Nguồn chính: Clark et al., *Advanced Energy Materials* 12(17), 2102702 (2022), DOI [10.1002/aenm.202102702](https://doi.org/10.1002/aenm.202102702). Bản publisher PDF trong dự án có 28 trang: trang PDF 1 là bìa DTU, trang 2 là quảng cáo Wiley dạng ảnh (text extraction rỗng), trang 3–28 tương ứng trang bài 1–26. Footer ghi 2021; năm trích dẫn của số tạp chí trên bìa là 2022. Đây là bài **review**, không phải thí nghiệm đối chứng về hiệu quả tối ưu EMS.

Đã đọc 28/28 trang, gồm nội dung, captions, bảng, references và tiểu sử tác giả. Mười hình và bốn bảng trong main paper đều có ảnh nguồn và locator trong `source_assets.json`; sáu tài sản chọn cho báo cáo 20 phút nằm ở trường `recommended_for_talk`. Supporting Information S1–S5 chưa thu nhận được: route Wiley thử lại ngày 28/10 không đọc được qua công cụ web. Vì vậy “toàn văn” ở đây là toàn bộ main paper, không bao gồm tập SI chưa có. Không lấy hình S1/S2 của bài Dechent thay cho SI của Clark.

## 1. Luận điểm xuyên suốt và mức bằng chứng

Luận điểm của Clark là dữ liệu pin đang nhiều nhưng bị chia cắt bởi tên gọi, cấu trúc, ngữ cảnh và định dạng; ontology tạo một cách mô tả có nghĩa chung để người và máy tìm, liên kết và tái sử dụng dữ liệu. BattINFO cụ thể hóa điều đó ở cấp cell, thành phần, vật liệu, interface, phép đo và đại lượng. BVCO mở rộng theo quá trình trong chuỗi giá trị. EMMO cung cấp nền khái niệm dùng chung giữa các miền.

Bài có ba lớp đóng góp: tổng quan nền Semantic Web/ontology; lựa chọn và phân tích các khái niệm điện hóa khó; kiến trúc và tầm nhìn ứng dụng. Các hình chứng minh **tác giả đã thiết kế cách biểu diễn và quan hệ**, không chứng minh hệ điều khiển đã giảm chi phí hay tăng tuổi thọ. Các từ như “có thể hỗ trợ”, “tạo điều kiện”, “tiềm năng” ở Section 5 phải được giữ khi báo cáo.

Trong báo cáo chiều nay nên nói: **“BattINFO giúp thống nhất đối tượng, đại lượng và ngữ cảnh; muốn chứng minh tối ưu vận hành phải thêm mô hình, dữ liệu và thuật toán, rồi so với baseline cùng điều kiện.”** Đây là diễn giải tổng hợp, không phải trích nguyên văn.

## 2. Section 1 — Introduction (PDF 3–5; bài 1–3)

Abstract và mở đầu nối ba nhu cầu: nghiên cứu vật liệu/cell, sản xuất quy mô lớn và AI cần dữ liệu từ nhiều nơi. Khó khăn không chỉ là tải được file; dữ liệu còn phải được hiểu giống nhau. Một hãng cell dùng “battery” để chỉ cell, nhà sản xuất EV dùng cùng từ chỉ pack; tên trong ngôn ngữ khác và đồng âm ngoài miền làm tìm kiếm theo chuỗi càng dễ nhầm.

FAIR được giới thiệu là bộ nguyên tắc hướng dẫn, không phải một tiêu chuẩn kỹ thuật hoàn chỉnh. Dữ liệu có IRI hoặc đổi thành RDF chưa tự động đạt FAIR. Còn cần định danh, khả năng truy cập theo điều kiện rõ ràng, từ vựng có nguồn, metadata về điều kiện tái sử dụng và quan hệ tới nguồn liên quan.

Từ điển là bước cần nhưng chưa đủ: nó giúp hiểu nhãn, còn ontology phải nối được object–process–measurement–quantity bằng quan hệ và ràng buộc. Figure 1 tách lõi tri thức, các annotation và quan hệ, rồi dẫn sang thiết kế phần mềm, interoperability và automation. Không đọc các nhánh “automation” như bằng chứng đã có bộ tối ưu điều khiển.

**Phản biện:** ví dụ GO thành công ở sinh học là phép so sánh truyền cảm hứng. Tính hữu ích của GO không thay thế phép đo hiệu quả của một hệ BattINFO cụ thể. Số lượng data hoặc số class cũng chưa đo được mức tái sử dụng khoa học.

## 3. Section 2 — The Semantic Web of Data (PDF 5–6; bài 3–4)

Web tài liệu chủ yếu phục vụ con người; Web dữ liệu thêm mô tả mà máy có thể xử lý. RDF biểu diễn bằng subject–predicate–object. Hướng cạnh quan trọng: lithium-ion battery là một loại battery, không suy ra mọi battery là lithium-ion. Khi triển khai phải tách `rdfs:subClassOf` giữa các lớp khỏi `rdf:type` gắn cá thể với lớp.

IRI dùng định danh, label phục vụ người đọc, locator phục vụ truy cập. Nhãn giống nhau chưa đủ chứng minh hai IRI tương đương. Literal như số thập phân là một dạng object RDF; không cần biến mọi giá trị số thành URL. Linked Data bao gồm assertion về đối tượng cụ thể và metadata mô tả ý nghĩa; graph số đo có thể **sử dụng** ontology mà không phải toàn bộ graph đều là schema ontology.

**Ví dụ áp dụng vào Project 3:** `q=345.193 mAh` là electric charge tích lũy trong nhánh sạc; không vì cùng đơn vị mAh mà đổi thành RatedCapacity. Đây là quyết định mapping có ngữ cảnh, không thể giải quyết chỉ bằng đổi tên cột.

## 4. Section 3 — Applied Ontology (PDF 6–10; bài 4–8)

### 4.1. Phần mở đầu Section 3

Review giải thích ontology dưới góc triết học, logic và máy tính; vai trò thực hành là mô tả những loại vật/quá trình và ý nghĩa quan hệ, thay vì chỉ tổ chức field trong một ứng dụng. Ví dụ các tên khác nhau cho một đại lượng cho thấy lợi ích của định danh và annotation; việc kết luận đồng nghĩa vẫn cần kiểm tra định nghĩa.

OWL hỗ trợ biểu diễn logic và reasoner suy ra hệ quả trong profile/semantics đã chọn. Tính quyết định của một logic không đảm bảo chạy nhanh trên mọi tập dữ liệu. Protégé, HermiT/Pellet, Owlready2 và EMMO-Python là công cụ bài giới thiệu; tên công cụ không phải kết quả khoa học tự thân.

**Lưu ý kỹ thuật về ví dụ “cell có electrochemical cell; electrochemical cell có ít nhất hai electrodes” ở PDF 6:** hai tiên đề riêng chưa tự cho phép rút phẳng quan hệ bộ phận nếu chưa biết đặc tính của property. Nếu dùng quan hệ bắc cầu để đi qua nhiều tầng thì phải kiểm tra giới hạn OWL 2 DL: cardinality restrictions cần simple object property; không nên vừa đặt tính bắc cầu vừa đếm trên cùng property một cách tùy tiện. Nên tách direct parthood để đếm và parthood rộng để truy vết. Đây là phân tích cách hiện thực, không phải kết quả chạy reasoner trên release lịch sử. Căn cứ kỹ thuật: [W3C OWL 2 Structural Specification, Section 11](https://www.w3.org/TR/owl2-syntax/#Global_Restrictions_on_Axioms_in_OWL_2_DL).

### 4.2. Section 3.1 — Ontological Concepts (PDF 6–8; bài 4–6)

Table 1 có sáu phần tử: individuals, classes, relations, restrictions, annotations và axioms. Với hồ sơ pin, cell serial X là individual; BatteryCell là class; quan hệ part nối vật với bộ phận; restriction mô tả điều kiện thuộc lớp; annotation ghi nhãn/nguồn; axiom có formal semantics.

Không nhầm taxonomy với cấu tạo. `PouchCell` là loại BatteryCell; electrode là bộ phận của electrochemical cell. Annotation không tự biến thành luật. `some` trong OWL là điều kiện tồn tại trong mô hình, không phải yêu cầu bắt buộc có field được điền trong file. Thiếu hai electrode được khai báo không tự có nghĩa cell không có hai electrode. Validation dữ liệu cần lớp kiểm tra riêng.

Figure 2 dùng cây nho để phân biệt top, middle, domain và application ontology. Top/middle chia sẻ các khái niệm nền; domain định nghĩa tri thức có thể dùng cho nhiều lab; application đưa vào trường hợp cụ thể như thiết bị ở một lab. Đây là tổ chức module, không phải một cây subclass duy nhất. Với Project 3, không đưa serial của một cycler vào định nghĩa miền dùng chung.

### 4.3. Section 3.2 — EMMO (PDF 8–9; bài 6–7)

Bốn perspective trong snapshot bài gồm reductionistic, physicalistic, perceptual và holistic. Reductionistic làm rõ mức hạt và direct parthood; physicalistic mô tả theo vật lý; perceptual mô tả pattern, symbol, ngôn ngữ hình thức; holistic xem quá trình, participant và vai trò theo thời gian. Chúng là các góc phân loại có thể phối hợp.

Measurement được đọc như một semiosis: có đối tượng, hệ quan sát/đo và dấu hiệu/kết quả định lượng biểu thị thuộc tính đối tượng. Figure 3 là hình thích hợp nhất để mở rộng sang Digital Twin: vật thật có thuộc tính; phép đo tạo dữ liệu; mô hình chứa phương trình và biến; biến ước lượng đại lượng. Từ đó có đường liên kết để so dữ liệu đo và dự đoán mô hình.

Mũi tên `isValidatedBy` trong sơ đồ là quan hệ khái niệm; không có nghĩa cứ nối node vào nhau là mô hình đã được hiệu chuẩn hay kiểm định. Cần số đo, điều kiện và tiêu chuẩn sai số cụ thể.

![Ảnh nguyên gốc Figure 3 của Clark et al., PDF 9, trang bài 7](talk_assets/BattINFO_Fig_03.png)

Nguồn ảnh: Clark et al., DOI 10.1002/aenm.202102702, Figure 3; giữ nguyên nội dung crop từ PDF.

### 4.4. Section 3.3 — EMMO Domain Ontologies and Resources (PDF 8–10; bài 6–8)

Không một nhóm nào nên xây mọi miền từ đầu. Review mô tả hệ sinh thái module và liệt kê tài nguyên trong Table 2. MODA chuẩn hóa mô tả mô hình theo bảng/graph, OSMO đưa metadata và workflow vào biểu diễn ontology. CHADA làm vai trò tương tự cho characterization nhưng còn hạn chế khi các nhãn/quan hệ chỉ thể hiện bằng văn bản hay mũi tên chưa rõ nghĩa.

**Nối với BTO:** Clark mô tả nhu cầu ontology cho characterization và ý định import; BTO là ứng dụng cụ thể hóa workflow thử nghiệm thông qua EMMO/CHAMEO. Điều này cho phép lập luận hai bài bổ sung nhau. Nó chưa đủ chứng minh mọi IRI giữa release Clark 2021 và snapshots BTO 2024 đều tương thích.

Table 2 phản ánh thời điểm bài báo; danh mục có hai hàng gần trùng về mechanical testing. Không lấy số hàng làm số ontology duy nhất hoặc hiện trạng hiện nay.

## 5. Section 4 — Battery Domain Ontologies (PDF 10–19; bài 8–17)

### 5.1. Tổng quan các sáng kiến (PDF 10–11)

Review điểm qua ontology điện hóa quy mô nhỏ, tiêu chuẩn IEC/ANSI/IEEE và sáng kiến ProZell, rồi tập trung BattINFO và BVCO. Vấn đề cốt lõi là các nguồn uy tín vẫn có định nghĩa lệch nhau. Ontology phải nêu lựa chọn, phạm vi và nguồn; không thể gom mọi câu thành đồng nghĩa hoàn toàn.

BattINFO hướng cấp cell và thấp hơn, gồm vật liệu/interface/process/model/measurement; BVCO hướng chuỗi chế tạo và tái chế. Cả hai sử dụng nền EMMO trong bài, nhưng giữ vai trò khác nhau.

### 5.2. Section 4.1 — Battery Interface Ontology (PDF 11–17)

Bài mô tả mục tiêu chemistry-neutral: không lấy cấu trúc riêng của một cell lithium-ion làm định nghĩa mọi electrode/cell. Figure 4 minh họa annotation của Battery trong Protégé: preferred label, alternative labels, nguồn định nghĩa và liên kết tham khảo. Những nội dung này giúp người đọc tra nghĩa; các link Wikipedia/dbpedia không thay cho axiom hay evidence đo.

### 5.3. Section 4.1.1 — Electrode (PDF 12–13; bài 10–11)

Table 3 so sánh bốn nguồn cho ba thuật ngữ electrode, electrolyte và electrochemical cell. Với electrode, BattINFO chọn cách mô tả làm rõ tiếp xúc và trao đổi hạt tải điện ở interface, đồng thời giữ các định nghĩa khác làm comment. Cần đủ tổng quát cho cả composite electrode có collector/binder/additive và một tấm kim loại đơn giản.

Figure 5 tách hai loại cạnh: isA để phân lớp; hasPart để cấu tạo; hasContactWith cho tiếp xúc active material–electrolyte. BatteryCell là một loại Battery, nhưng BatteryCell **có bộ phận** electrochemical cell. Không biến hasPart thành subclass.

![Ảnh nguyên gốc Figure 5 của Clark et al., PDF 13, trang bài 11](talk_assets/BattINFO_Fig_05.png)

Nguồn ảnh: Clark et al., DOI 10.1002/aenm.202102702, Figure 5; giữ nguyên nội dung crop từ PDF.

Một electrode có thể mang vai trò anode hoặc cathode theo quá trình. Positive/negative electrode tránh gắn tên vai trò của discharge cho mọi thời điểm. **Nguồn có một lỗi diễn đạt ở PDF 13:** câu ghép oxidation với cathode và reduction với anode bị đảo; phần tiếp theo mô tả positive electrode trong charge/discharge lại phù hợp. Khi trình bày dùng định nghĩa đã kiểm tra từ IUPAC: anode gắn quá trình oxy hóa, cathode gắn quá trình khử ([anode](https://goldbook.iupac.org/terms/view/A00370), [cathode](https://goldbook.iupac.org/terms/view/C00905)). Không suy từ một lỗi câu chữ rằng toàn bộ ontology release bất nhất.

### 5.4. Section 4.1.2 — Electrolyte (PDF 13–14; bài 11–12)

Điểm chung trong Table 3 là vận chuyển ion; mô tả BattINFO thêm chức năng cản dòng electron. Figure 6 cho thấy các nhánh dạng vật liệu: lỏng/rắn, dung dịch, dung môi và chất tan, aqueous/organic, cùng charge carrier ion. Việc giữ tổng quát cho solid electrolyte hoặc polymer giúp mô hình chemistry-neutral.

Điện tích toàn hệ được cân bằng bởi ion đối. Đây là tri thức miền; máy không tự tính được độ dẫn, nồng độ hay giới hạn dòng chỉ vì graph có quan hệ IonSpecies. Cần dữ liệu và quan hệ tính toán bổ sung.

### 5.5. Section 4.1.3 — Electrochemical Cell (PDF 14; bài 12)

Cấu trúc phải chấp nhận ít nhất hai electrode, có thể có electrode tham chiếu; không ép đúng hai. Tác giả phân biệt vùng giữ khoảng cách và dẫn ion giữa hai electrode với thành phần separator vật liệu. Khái niệm ion bridge mô tả chức năng miền nối ion; separator là một component có thể nằm trong một kiểu ion bridge. Đây là ví dụ mạnh về việc tên gọi thông thường giấu nhiều nghĩa.

Trong báo cáo BTO high-voltage separator test phải nói rõ đối tượng là separator vật liệu/mẫu thử nào. Không nối mọi dữ liệu có từ “separator” vào IonBridge rồi coi là cùng đối tượng. Việc chọn lớp cần source và scope.

### 5.6. Section 4.1.4 — Battery (PDF 15; bài 13)

BatteryCell và BatteryPack cùng là subclass Battery; pack có cell, cell có electrochemical cell. Các cách phân loại rechargeability, chemistry và format có thể phối hợp. Không vì dữ liệu chỉ ghi “battery” mà tự biết đó là cell, module hay pack. Đây là cơ sở quan trọng để demo từ chối áp giới hạn cell cho pack.

### 5.7. Section 4.1.5 — Measurements, Properties, and Material Relations (PDF 15–17; bài 13–15)

Figure 7 phân biệt observation, measurement, measurement result, measuring system và measuring instrument. Galvanostat/potentiostat/cycler là loại instrument; một máy có serial trong lab là instance tại application layer. Một kết quả đo capacity cần kèm phép đo, mẫu, điều kiện, đại lượng, đơn vị và nguồn; số đo không tự mang đầy đủ ngữ nghĩa chỉ bằng header `capacity`.

![Ảnh nguyên gốc Figure 7 của Clark et al., PDF 15, trang bài 13](talk_assets/BattINFO_Fig_07.png)

Nguồn ảnh: Clark et al., DOI 10.1002/aenm.202102702, Figure 7; giữ nguyên nội dung crop từ PDF.

Table 4 có 11 đại lượng chọn lọc: ChargeNumber, ChargeTransferCoefficient, ElectrodePotential, ElectrodeSurfaceArea, EquilibriumElectrodePotential, ExchangeCurrent, FaradaicCurrent, OpenCircuitPotential, Overpotential, SurfaceOverpotential và TransportNumber. Mỗi hàng có quan hệ phân lớp, diễn giải, thứ nguyên và nguồn. Có nhiều đại lượng cùng đơn vị V nhưng nghĩa khác nhau; kiểm unit không đủ để đồng nhất OCV với equilibrium electrode potential.

![Ảnh nguyên gốc Table 4 của Clark et al., PDF 16, trang bài 14](talk_assets/BattINFO_Table_04.png)

Nguồn ảnh: Clark et al., DOI 10.1002/aenm.202102702, Table 4; giữ nguyên caption và nội dung bảng từ PDF.

Ba phương trình dưới đây là ảnh trích nguyên nội dung từ PDF nguồn, giữ nguyên ký hiệu và số phương trình; không vẽ lại hoặc typeset lại.

![Phương trình Nernst (1), ảnh gốc Clark et al., PDF 16, trang bài 14](equations/Clark_Equation_01_Nernst.png)

Nguồn: Clark et al., DOI 10.1002/aenm.202102702, Equation (1), PDF 16 / trang bài 14.

![Phương trình Butler–Volmer (2), ảnh gốc Clark et al., PDF 16, trang bài 14](equations/Clark_Equation_02_Butler_Volmer.png)

Nguồn: Clark et al., DOI 10.1002/aenm.202102702, Equation (2), PDF 16 / trang bài 14.

![Surface overpotential (3), ảnh gốc Clark et al., PDF 17, trang bài 15](equations/Clark_Equation_03_Surface_Overpotential.png)

Nguồn: Clark et al., DOI 10.1002/aenm.202102702, Equation (3), PDF 17 / trang bài 15. Ba ảnh phương trình là tài sản nguồn bổ sung, không cộng vào số 10 hình / 4 bảng của main paper. Tọa độ crop và SHA-256 nằm trong `equations/manifest.json`.

Figure 8 nối hai material relation qua nhiệt độ nhiệt động, hằng số, charge number và equilibrium potential trong surface overpotential. **T trong phương trình cần Kelvin và Q là reaction quotient**, không phải biến q điện lượng mAh của Oxford. Chỉ quan sát tên chữ cái là đủ gây mapping sai.

![Ảnh nguyên gốc Figure 8 của Clark et al., PDF 17, trang bài 15](talk_assets/BattINFO_Fig_08.png)

Nguồn ảnh: Clark et al., DOI 10.1002/aenm.202102702, Figure 8; giữ nguyên nội dung crop từ PDF.

Graph về phụ thuộc có thể giúp tìm tham số thiếu hoặc chọn model; nó không tự là numerical solver, không tự sinh tham số vật liệu và không tự mô phỏng pin. Muốn tính i hoặc Eeq phải có quy ước dấu, reference, trạng thái, dữ liệu tham số và miền hợp lệ của approximation. Demo EMS không cần dùng Nernst/Butler–Volmer nếu chưa có các tham số ấy.

### 5.8. Section 4.1.6 — BattINFO Outlook (PDF 17; bài 15)

Snapshot tháng 8/2021 bài ghi 271 terms; 205 được tách sang nhánh electrochemistry và khoảng 30 generic terms sang nhánh khác. Đây là số **lịch sử do paper báo cáo**, không phải kết quả đếm phiên bản đang có trong dự án hay release hiện nay. Planned stable release tháng 2/2022 cũng là kế hoạch ở thời điểm viết, không xác nhận sự kiện đã diễn ra.

### 5.9. Section 4.2 — Battery Value Chain Ontology (PDF 17–19; bài 15–17)

Figure 9 nối mining → refining → manufacturing → application → recycling, với dòng vật liệu và chu trình thu hồi. BVCO mở rộng process theo input/output/predecessor/successor và các participant vật chất, năng lượng, thông tin; hỗ trợ mô tả chuỗi giá trị và LCA, không tự tính LCA.

Figure 10 là ví dụ alignment có ý nghĩa theo thời điểm: fabricated electrode trong dây chuyền chưa phải functional electrode theo định nghĩa BattINFO cho đến khi tương tác với electrolyte. Cell filling và electrolyte extraction đổi trạng thái/vai trò. Vì vậy digital twin và passport cần thời điểm hiệu lực của phát biểu; một `rdf:type` tĩnh không đủ diễn tả mọi chuyển đổi nếu không có thiết kế temporal/context phù hợp.

![Ảnh nguyên gốc Figure 10 của Clark et al., PDF 18, trang bài 16](talk_assets/BattINFO_Fig_10.png)

Nguồn ảnh: Clark et al., DOI 10.1002/aenm.202102702, Figure 10; giữ nguyên nội dung crop từ PDF.

**Điểm nối BTO:** prepared sample, raw sample, calibration và measurement workflow phải được phân biệt như fabricated/functional parts. Một dây liên kết ontology không chứng minh traceability thật nếu thiếu source identity, timestamps và quan hệ nguồn dữ liệu.

## 6. Section 5 — Applications (PDF 19–21; bài 17–19)

Phần mở đầu dùng GO, modelling đa tỉ lệ và digital twins để cho thấy loại ứng dụng có thể được hỗ trợ. Digital twin cần thuộc tính vật thật, mô hình hành vi và sensor state; 3D scene đơn lẻ chưa đủ ba thành phần đó. Đề xuất dùng ontology để nối các thành phần là hợp lý; chưa có benchmark điều khiển pin trong bài.

### 6.1. Section 5.1 — Neutral Authoring (PDF 19–20)

Một mô tả chung có thể được parser/API chuyển tới nhiều hệ đích. Người phát triển vẫn cần viết hoặc sinh và kiểm các bộ chuyển đổi. RDF/ontology không tự đọc được mọi proprietary binary. Chuỗi software có thể hưởng lợi từ correspondence với concept, nhưng không nên hiểu bài đã chứng minh dịch Python sang C tự động đúng với mọi chương trình.

Battery passport được nêu như ứng dụng của ngôn ngữ thống nhất. Đây là tầm nhìn tại thời điểm bài, không phải diễn giải quy định pháp luật hiện hành. Báo cáo này không đưa kết luận tuân thủ pháp lý từ ontology.

### 6.2. Section 5.2 — Concept-Based Search (PDF 20)

Ví dụ tomography/LiNiO2 cho thấy truy vấn dựa concept và quan hệ có thể tìm thứ không trùng keyword. Nhưng liên hệ cathode–positive electrode cần ngữ cảnh charge/discharge; không nên biến cách nói thực dụng trong ví dụ tìm kiếm thành axiom tương đương vô điều kiện. Một ontology có mô tả tốt vẫn cần indexing, query engine và retrieval policy.

Hướng đánh giá phù hợp Project 3 là CQ có gold answers về đối tượng/điều kiện, so với keyword, JSON/SQL đã chuẩn hóa và KG. Không chỉ so tổng số dòng hoặc số tài liệu truy xuất.

### 6.3. Section 5.3 — Common Access to Information (PDF 20–21)

Shared API services có thể nối tìm dữ liệu, phân biệt raw/processed, tìm code xử lý và trả kết quả. Annotation cần giữ provenance, phạm vi không gian/thời gian và observable. Với AI, ontology giúp biểu diễn tri thức tường minh để phối hợp dữ liệu; bài dự đoán khả năng giảm nhu cầu dữ liệu, chưa định lượng trên BattINFO.

Phát biểu mô tả formalization như giữ toàn bộ độ phức tạp tri thức không nên diễn đạt thành bảo đảm “không mất thông tin”. Mọi mô hình đều có scope và granularity được chọn. Missing context và nguồn mâu thuẫn phải có trạng thái unresolved thay vì được mặc định hoàn chỉnh.

## 7. Section 6 — Challenges (PDF 21–22; bài 19–20)

Ba thách thức bài nhấn mạnh là hệ sinh thái ontology đủ tốt và tương thích, cộng đồng đóng góp/sử dụng, và tích hợp vào công cụ dữ liệu đang dùng. Scope creep xuất hiện khi miền điện hóa phải tự mô tả cả vật lý, nhiệt động và transport. Cần module, trách nhiệm quản trị và versioning.

Các công cụ Kadi4mat, Battery Archive, BEEP và Galvanalyser được mô tả theo trạng thái lúc viết. Không chuyển trạng thái beta/đang thử năm 2020–2021 thành thông tin hiện tại. UI và conversion tool đơn giản là điều kiện thực tế cho adoption; ontology chỉ hữu ích khi người làm thí nghiệm có thể tạo metadata đúng với công sức chấp nhận được.

Với Project 3, cần đo thêm thời gian mapping, số quy tắc cần sửa khi thêm vendor và thời gian truy nguyên quyết định. Đây là chi phí mà so sánh “ontology nhanh hơn rule” bằng một vài milliseconds query sẽ bỏ sót.

## 8. Section 7 — Summary và phần cuối (PDF 22–28; bài 20–26)

Summary quay lại ba trục: dữ liệu bị cô lập, ngôn ngữ chung cần vừa người đọc vừa máy xử lý, và BattINFO/BVCO bổ sung theo cell-level và value-chain. Các ứng dụng passport, AI và reproducibility là tiềm năng được nêu; không phải tất cả đã được tác giả kiểm chứng thực nghiệm.

PDF 23 có declarations, references bắt đầu; PDF 24–25 tiếp references đến [112]; PDF 26–28 là tiểu sử 11 tác giả, không có thêm kết quả/benchmark. Đọc phần này giúp xác định nguồn định nghĩa [56]/[60]/[67] và repository [65], đồng thời không đếm tiểu sử như nội dung thí nghiệm.

## 9. Kiểm kê toàn bộ hình/bảng và vai trò khi giảng

| Tài sản | PDF / trang bài | Nội dung cần đọc | Giới hạn cần nói |
|---|---|---|---|
| Figure 1 | 5 / 3 | Lõi knowledge, annotations/relations, ứng dụng | Sơ đồ khái niệm, không có hiệu suất đo |
| Figure 2 | 7 / 5 | Top–middle–domain–application | Tổ chức module, không phải toàn bộ subclass tree |
| Figure 3 | 9 / 7 | Vật thật–phép đo–mô hình | Liên kết không tự là calibration/validation |
| Figure 4 | 12 / 10 | Annotation Battery trong Protégé | Nhãn/nguồn không thay axioms |
| Figure 5 | 13 / 11 | Battery/pack/cell/electrode/ion bridge | isA khác hasPart; roles có ngữ cảnh |
| Figure 6 | 14 / 12 | Electrolyte, carrier ions và vật liệu | Không tự tính transport properties |
| Figure 7 | 15 / 13 | Measurement/result/system/instrument | Cần instance và evidence cụ thể |
| Figure 8 | 17 / 15 | Phụ thuộc Nernst–Butler–Volmer | Dependency graph khác numerical solver |
| Figure 9 | 18 / 16 | Chuỗi giá trị battery | Chưa là mô hình LCA có tham số |
| Figure 10 | 18 / 16 | BVCO–BattINFO theo trạng thái chế tạo | Alignment không phải equivalentClass mọi lúc |
| Table 1 | 7 / 5 | Sáu primitive ontology | Annotation, restriction, axiom khác vai trò |
| Table 2 | 10 / 8 | Các module EMMO thời điểm bài | Có hàng mechanical testing gần trùng |
| Table 3 | 12 / 10 | Định nghĩa điện hóa từ bốn nguồn | Nêu lựa chọn, không gom thành synonym |
| Table 4 | 16 / 14 | 11 quantity classes và dimensions | Cùng dimension không có nghĩa đồng nghĩa |

## 10. Sáu ảnh nguồn đề nghị cho tuyến báo cáo 20 phút

Tất cả dưới đây là crop nguyên nội dung từ PDF, không vẽ lại. `source_assets.json` ghi caption gốc, source PDF SHA-256, vùng crop và ảnh SHA-256 để tra cứu nguồn khi trình bày. Nếu dành 5–6 phút cho BattINFO, dùng Figures 3, 5, 7 trên tuyến chính; Figure 8, Figure 10 và Table 4 dùng khi hỏi đáp.

1. **Figure 3, PDF 9 / bài 7:** thuyết minh 40–50 giây: ontology nối vật thật, phép đo và mô hình; scene 3D sẽ chỉ minh họa chuỗi ấy. Câu chốt: cần dữ liệu/điều kiện để nối đúng biến mô hình với số đo.
2. **Figure 5, PDF 13 / bài 11:** 50–60 giây: đọc cạnh BatteryCell isA Battery và BatteryPack hasPart BatteryCell để giải thích scope. Chỉ vào active material tiếp xúc electrolyte, phân biệt ion bridge và separator. Từ đó dẫn sang nguy cơ áp rule của cell cho pack.
3. **Figure 7, PDF 15 / bài 13:** 40–50 giây: đo bằng gì, đo thuộc tính nào, kết quả nằm đâu; BTO bổ sung quy trình calibration/preparation/measurement. Không gọi một kết quả không có provenance là verified.
4. **Figure 8, PDF 17 / bài 15:** backup 40–50 giây: graph tìm biến liên quan; T nhiệt động là K; Q của Nernst là reaction quotient. Không dùng q mAh của Oxford cho phương trình này.
5. **Figure 10, PDF 18 / bài 16:** backup 40–50 giây: fabricated component khác functional component; cần trạng thái theo thời gian. Gắn với hướng second-life/passport mà không tuyên bố đã triển khai.
6. **Table 4, PDF 16 / bài 14:** backup để bảo vệ luận điểm unit/dimension chưa đủ. Phóng to ElectrodePotential, OpenCircuitPotential và EquilibriumElectrodePotential từ cùng ảnh nguồn khi hỏi sâu; không cần đọc 11 hàng trên slide chính.

Ảnh/caption ghi tác giả Clark et al., DOI và trang nguồn. Caption gốc được giữ bên cạnh ảnh; lời giảng tiếng Việt là diễn giải riêng. Một trích đoạn ngắn nêu mục tiêu của bài: **“creating a chemistry-neutral formalized description of batteries”** (PDF 11, Section 4.1).

## 11. Tái lập tối thiểu có thể làm và giới hạn hiện tại

Main paper không cung cấp một bộ benchmark tối ưu để chạy lại. Tái lập ở mức hợp lý gồm lấy đúng release, kiểm imports và định nghĩa, dựng instance với provenance, chạy CQs và công bố dữ liệu/queries/expected outputs. Với thời gian trước buổi báo cáo, không nên cố gộp mọi version hoặc chạy ontology mới nhất rồi gọi là reproduction snapshot tháng 8/2021.

Dự án hiện có nguồn thuật ngữ được pin trong `research/bto_reproduction/pilot/term_sources.json`: battery 0.9.0-beta tại commit `1b4e96c0667ed86d5e1e30d2ba4ef6f8a7937cb5`; electrochemicalquantities 0.12.1-beta tại `e6edd0f75c6add4937248abc204934e9c121034b`; EMMO ISQ/unit beta7 tại `515f2663708bd7017abe614c3017cde66e027dc7`. Các snapshot này phục vụ tra nghĩa; không được gọi là release chính xác của Clark 2021. Chúng chưa được import thành closure của pilot và chưa chứng nhận full EMMO instance model.

Một số IRI đã đọc trực tiếp từ nguồn pin:

| Nhãn | IRI |
|---|---|
| BatteryCell | `https://w3id.org/emmo/domain/battery#battery_68ed592a_7924_45d0_a108_94d6275d57f0` |
| BatteryPack | `https://w3id.org/emmo/domain/battery#battery_be3b35a7_75a3_4be0_9265_beb178ea7b00` |
| PouchCell | `https://w3id.org/emmo/domain/battery#battery_392b3f47_d62a_4bd4_a819_b58b09b8843a` |
| Capacity | `https://w3id.org/emmo/domain/electrochemistry#electrochemistry_791c1915_a791_4450_acd8_7f94764743b5` |
| RatedCapacity | `https://w3id.org/emmo/domain/electrochemistry#electrochemistry_9b3b4668_0795_4a35_9965_2af383497a26` |
| ElectricCharge | `https://w3id.org/emmo#EMMO_1604f495_328a_4f28_9962_f4cc210739dd` |

Pilot Oxford hôm nay giữ năm số đo cùng index và một statement capacity riêng từ README. Không biến `.ch[839]` thành source-provided indexing; không suy C1 là physical Cell1 hay 1-C; không nối cell Oxford với pack BYD. T chưa xác định là cell hay chamber nên phải giữ unresolved. Cùng đơn vị mAh không cho phép đổi accumulated charge thành RatedCapacity hoặc suy SoH. Đây là minh họa khoa học phù hợp nhất cho ý nghĩa BattINFO mà vẫn giữ giới hạn nguồn.

## 12. Hướng nghiên cứu từ BattINFO và BTO có thể bảo vệ

**Câu hỏi chính:** dưới cùng dữ liệu, rules, giới hạn và thuật toán quyết định, một lớp biểu diễn assertion có quantity kind, scope, time và provenance có giảm lỗi chấp nhận dữ liệu không đủ nghĩa khi tích hợp nhiều nguồn pin không?

Kiến trúc đề nghị: raw/source store → assertion có value/unit/context/evidence → mapping có version vào thuật ngữ BattINFO/EMMO → workflow thử nghiệm BTO/CHAMEO → validation theo hồ sơ ứng dụng → truy xuất/ra quyết định → solver → mô hình mô phỏng/3D. Version và source nên đi cùng từng statement; không đẩy mọi thông tin vào một property tên “value”.

Ba baseline cần thiết là rule-base phụ thuộc tên field trực tiếp; JSON/SQL chuẩn hóa có cùng tri thức/validation; và ontology-backed pipeline cùng optimizer. Thêm oracle độc lập cho dữ liệu giả lập. Baseline thứ hai giúp tách lợi ích tổ chức tri thức khỏi lợi ích của việc đơn giản là viết đúng quy tắc.

Các kịch bản giả lập nên gồm: dữ liệu sạch (hai baseline mạnh phải cho cùng quyết định); đơn vị khác nhau (cùng bảng quy đổi cho hai baseline mạnh); cell/pack scope mismatch; nguồn hết hạn hoặc thiếu provenance; nhiệt độ thiếu vị trí sensor; accumulated charge bị gán nhầm capacity. Kết quả mong muốn với hồ sơ thiếu là “chưa đủ căn cứ”, không cần ép mọi trường hợp thành tối ưu hơn về chi phí.

Đo hai nhóm chỉ số riêng: chất lượng tri thức (mapping precision/recall, false acceptance, abstention đúng, coverage CQ, truy nguyên đúng) và vận hành (chi phí, peak, năng lượng không phục vụ, vi phạm ràng buộc, SoC, latency) trong simulator đã khai báo. Ontology không cần thắng baseline chuẩn hóa ở dữ liệu sạch để hữu ích; lợi ích có thể nằm ở khả năng mở rộng nhiều nguồn, bảo trì, truy nguyên và chẩn đoán lỗi.

Đóng góp tiềm năng nên được mô tả là **kiểm tra tính tương thích của bằng chứng thử nghiệm theo điều kiện và phạm vi trước khi dùng trong quyết định BESS**. Chưa có đủ cơ sở để nói ontology tự tối ưu năng lượng hoặc chứng nhận an toàn BESS. Đây là đề xuất nghiên cứu của dự án, không phải kết luận thực nghiệm trong hai paper.

## Nguồn kiểm tra bổ sung ngày 28/10/2026

- Main paper DOI: https://doi.org/10.1002/aenm.202102702 ; publisher PDF via DTU: https://backend.orbit.dtu.dk/ws/files/265250203/aenm.202102702.pdf . Nội dung phân tích dựa trên bản local đã kiểm hash.
- W3C OWL 2 Structural Specification, Section 11: https://www.w3.org/TR/owl2-syntax/#Global_Restrictions_on_Axioms_in_OWL_2_DL . Dùng riêng cho lưu ý simple property/cardinality.
- IUPAC Gold Book anode/cathode: https://goldbook.iupac.org/terms/view/A00370 và https://goldbook.iupac.org/terms/view/C00905 . Dùng để đối chiếu lỗi diễn đạt tại PDF 13.
- SI route thử: https://onlinelibrary.wiley.com/doi/suppl/10.1002/aenm.202102702/supinfo/aenm202102702-sup-0001-suppmat.pdf ; không đọc được, không xem nội dung này như đã phân tích.

