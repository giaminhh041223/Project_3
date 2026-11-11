# Kiểm kê và QA hình, bảng gốc

Ngày kiểm tra: 09/10/2026. Phạm vi: trích xuất tài liệu gốc, không phải tái lập thực nghiệm hay kiểm chứng ontology.

## Kết quả

- BTO: đủ 13 hình đánh số (1-13), 1 bảng (Table 1).
- BattINFO: đủ 10 hình đánh số (1-10), 4 bảng (Table 1-4) của bài chính.
- Linked Battery Data: đủ 7 hình bài chính (1-7) và 2 hình bổ sung (S1-S2), không có bảng đánh số.
- Tổng: 32 hình, 5 bảng, 32 caption PNG và TXT; 5 CSV bảng, gồm 58 hàng dữ liệu (chưa tính 5 header).
- Mỗi crop được render chính xác từ PDF ở 360 dpi. Tăng dpi không phục hồi chi tiết vượt quá ảnh raster nhúng của nguồn.
- 3 PDF được quét đầy đủ bằng text và contact sheet toàn trang. 37 crop được kiểm tra qua contact sheet; caption có contact sheet riêng.

## Nguồn và định vị

BattINFO PDF có 28 trang: trang 1 là bìa DTU, trang 2 là quảng cáo Wiley; bài chính bắt đầu ở PDF trang 3. Vì vậy article page = PDF page - 2. BTO và LinkedData dùng PDF page bằng trang bài.

BTO Figure 12 và 13 có page rotation 90 độ trong PDF. Script cắt bằng tọa độ trang chưa xoay, rồi áp dụng đúng hướng xoay của trang để hình PNG đọc được ngang. Không vẽ lại node, cạnh, legend hay sửa nội dung.

LinkedData Figure 2: hình code nằm ở PDF trang 5, caption ở PDF trang 6; giữ hai asset riêng để không bỏ sót code hoặc caption. Các Figures S1 và S2 nằm ở PDF trang 15.

## Kiểm tra trực quan và hiệu chỉnh

- Lượt đầu phát hiện Figure 1 LinkedData thiếu phần cuối URL IEC; mở rộng crop đến y=235 PDF points và kiểm tra ảnh lại.
- Lượt đầu phát hiện Figure 5 LinkedData bị cắt cạnh phải graph icon và phần cuối icon người; mở rộng x1=463, y1=397 và kiểm tra ảnh lại.
- Figure 8 BTO giữ cả panel (a) OOPS! và (b) FOOPS! trong một crop.
- Figure 6 LinkedData giữ đủ hai panel (a), (b), axis, legend, label, và cả 6 model; không coi robustness panel (b) là accuracy.
- Figures 12-13 BTO được kiểm tra sau xoay; các node phía rìa và legend đều còn trong crop.
- Caption Figure 1 LinkedData được lọc dòng trắng trong text block trước cắt để tránh chồng nội dung hình vào caption. Một vệt đường viền gốc có thể còn ở mép trên; không mất từ caption.
- Không phát hiện panel hoặc hàng bảng bị mất ở các crop cuối.

## CSV và ranh giới độ tin cậy

CSV trích từ selectable text theo từng dòng PDF và điểm bắt đầu dòng; không dùng OCR để đoán chữ. Phương pháp chia text bằng rectangle cố định ban đầu đã trộn chữ của cột được căn giữa; đã đổi sang phân loại cả dòng, kiểm tra lại toàn bộ 5 CSV đối chiếu render gốc.

BTO Table 1: 11 câu CQ, 4 cột. BattINFO Table 1: 6 thành phần ontology, 2 cột. Table 2: 18 ontology, 2 cột. Table 3: 12 định nghĩa, 3 cột (term được gộp trong nguồn nên ô lặp lại để trống). Table 4: 11 đại lượng, 5 cột. Table 2 giữ nguyên hai hàng Mechanical testing/Mechanical testing domain ontology đúng bản gốc.

CSV dùng UTF-8 BOM. Các số mũ dimension được giữ ở dạng text, ví dụ T-3 L+2 M+1 I-1 Θ0 N0 J0; không tự chuyển thành ontology hay kiểm tra thứ nguyên bằng reasoner. Hình render vẫn là nguồn quyết định khi có tranh chấp ký tự.

BTO Figures 9-11 chứa ảnh raster SPARQL và result table; bảng screenshot được giữ trong figure và không tạo CSV bằng chữ đoán. Đây không phải output truy vấn tái chạy.

## Supporting Information chưa có

Bài BattINFO dẫn Tables S1-S5 trong Supporting Information. Chúng không nằm trong PDF 28 trang đã có. Truy cập URL Wiley chính thức bị HTTP 403; web tool cũng không truy cập được. Vì vậy không có asset S1-S5 BattINFO và không tuyên bố đã xem chúng. Việc kiểm kê đủ áp dụng cho bài chính cùng supplementary figures thực sự có trong PDF LinkedData.

URL đã thử: https://advanced.onlinelibrary.wiley.com/doi/suppl/10.1002/aenm.202102702/supinfo/aenm202102702-sup-0001-suppmat.pdf

BTO 16 trang không có bảng Appendix đánh số; không đặt tên Table_A1 giả định. LinkedData có phần Supplementary Information ở PDF trang 14-15 và hai hình S1-S2, đã trích đủ.

## Kiểm tra cấu trúc

PASS: 37 file crop có tồn tại, kích thước dương, SHA-256 khớp manifest; 32 caption ảnh có tồn tại; 5 CSV đúng số hàng/cột; nguồn được pin bằng SHA-256. Kết quả này chỉ xác nhận tính toàn vẹn và độ phủ trích xuất, không xác nhận kết quả khoa học, hiệu quả RAG, FAIR thực tế hoặc tái lập BTO.

## Danh mục đầy đủ

| Asset | PDF page | Article page | Kích thước px | Đường dẫn |
|---|---:|---:|---|---|
| BTO_Fig_01 | 5 | 5 | 2185 × 1180 | [BTO_Fig_01](../assets/BTO_Fig_01.png) |
| BTO_Fig_02 | 5 | 5 | 2185 × 1365 | [BTO_Fig_02](../assets/BTO_Fig_02.png) |
| BTO_Fig_03 | 7 | 7 | 2185 × 1600 | [BTO_Fig_03](../assets/BTO_Fig_03.png) |
| BTO_Fig_04 | 7 | 7 | 2185 × 1545 | [BTO_Fig_04](../assets/BTO_Fig_04.png) |
| BTO_Fig_05 | 9 | 9 | 1855 × 1810 | [BTO_Fig_05](../assets/BTO_Fig_05.png) |
| BTO_Fig_06 | 10 | 10 | 2185 × 1565 | [BTO_Fig_06](../assets/BTO_Fig_06.png) |
| BTO_Fig_07 | 10 | 10 | 1965 × 1225 | [BTO_Fig_07](../assets/BTO_Fig_07.png) |
| BTO_Fig_08 | 11 | 11 | 2185 × 845 | [BTO_Fig_08](../assets/BTO_Fig_08.png) |
| BTO_Fig_09 | 11 | 11 | 2075 × 1105 | [BTO_Fig_09](../assets/BTO_Fig_09.png) |
| BTO_Fig_10 | 12 | 12 | 2075 × 1505 | [BTO_Fig_10](../assets/BTO_Fig_10.png) |
| BTO_Fig_11 | 12 | 12 | 2075 × 1095 | [BTO_Fig_11](../assets/BTO_Fig_11.png) |
| BTO_Fig_12 | 13 | 13 | 2195 × 1340 | [BTO_Fig_12](../assets/BTO_Fig_12.png) |
| BTO_Fig_13 | 14 | 14 | 2195 × 1545 | [BTO_Fig_13](../assets/BTO_Fig_13.png) |
| BattINFO_Fig_01 | 5 | 3 | 1830 × 1315 | [BattINFO_Fig_01](../assets/BattINFO_Fig_01.png) |
| BattINFO_Fig_02 | 7 | 5 | 1835 × 1065 | [BattINFO_Fig_02](../assets/BattINFO_Fig_02.png) |
| BattINFO_Fig_03 | 9 | 7 | 1830 × 1275 | [BattINFO_Fig_03](../assets/BattINFO_Fig_03.png) |
| BattINFO_Fig_04 | 12 | 10 | 1835 × 1250 | [BattINFO_Fig_04](../assets/BattINFO_Fig_04.png) |
| BattINFO_Fig_05 | 13 | 11 | 1835 × 1275 | [BattINFO_Fig_05](../assets/BattINFO_Fig_05.png) |
| BattINFO_Fig_06 | 14 | 12 | 1835 × 1275 | [BattINFO_Fig_06](../assets/BattINFO_Fig_06.png) |
| BattINFO_Fig_07 | 15 | 13 | 1835 × 1285 | [BattINFO_Fig_07](../assets/BattINFO_Fig_07.png) |
| BattINFO_Fig_08 | 17 | 15 | 1835 × 1275 | [BattINFO_Fig_08](../assets/BattINFO_Fig_08.png) |
| BattINFO_Fig_09 | 18 | 16 | 1835 × 1280 | [BattINFO_Fig_09](../assets/BattINFO_Fig_09.png) |
| BattINFO_Fig_10 | 18 | 16 | 1835 × 1285 | [BattINFO_Fig_10](../assets/BattINFO_Fig_10.png) |
| LinkedData_Fig_01 | 3 | 3 | 1080 × 615 | [LinkedData_Fig_01](../assets/LinkedData_Fig_01.png) |
| LinkedData_Fig_02 | 5 | 5 | 1775 × 905 | [LinkedData_Fig_02](../assets/LinkedData_Fig_02.png) |
| LinkedData_Fig_03 | 6 | 6 | 1490 × 1080 | [LinkedData_Fig_03](../assets/LinkedData_Fig_03.png) |
| LinkedData_Fig_04 | 7 | 7 | 1905 × 960 | [LinkedData_Fig_04](../assets/LinkedData_Fig_04.png) |
| LinkedData_Fig_05 | 9 | 9 | 1645 × 1090 | [LinkedData_Fig_05](../assets/LinkedData_Fig_05.png) |
| LinkedData_Fig_06 | 10 | 10 | 2170 × 700 | [LinkedData_Fig_06](../assets/LinkedData_Fig_06.png) |
| LinkedData_Fig_07 | 11 | 11 | 2245 × 1850 | [LinkedData_Fig_07](../assets/LinkedData_Fig_07.png) |
| LinkedData_Fig_S1 | 15 | 15 | 2195 × 1395 | [LinkedData_Fig_S1](../assets/LinkedData_Fig_S1.png) |
| LinkedData_Fig_S2 | 15 | 15 | 2195 × 1590 | [LinkedData_Fig_S2](../assets/LinkedData_Fig_S2.png) |
| BTO_Table_01 | 4 | 4 | 2625 × 2300 | [BTO_Table_01](../assets/BTO_Table_01.png) |
| BattINFO_Table_01 | 7 | 5 | 2510 × 790 | [BattINFO_Table_01](../assets/BattINFO_Table_01.png) |
| BattINFO_Table_02 | 10 | 8 | 2515 × 1680 | [BattINFO_Table_02](../assets/BattINFO_Table_02.png) |
| BattINFO_Table_03 | 12 | 10 | 2515 × 1290 | [BattINFO_Table_03](../assets/BattINFO_Table_03.png) |
| BattINFO_Table_04 | 16 | 14 | 2515 × 1965 | [BattINFO_Table_04](../assets/BattINFO_Table_04.png) |

## Caption và ghi chú từng asset

### BTO_Fig_01

Fig. 1. The core classes and properties of the Battery Testing Ontology for describing the overall battery testing process. The process is represented as a Bat- teryCharacterizationMethod, which is a subclass of chameo:CharacterisationMethod; instances of this process may have different steps, or tasks, including the calibration (CalibrationForBatteryCharacterization, a subclass of chameo:CalibrationProcess), the preparation of the sample (BatterySamplePreparation, subclass of chameo:SamplePreparation), and the actual measurement process (BatteryMeasurementProcess, subclass of chameo:CharacterisationMeasurementProcess). The latter is temporally subsequent with respect to the former two (calibration and sample preparation, if any, must occur before the measurement).

### BTO_Fig_02

Fig. 2. The task of calibration of the overall battery testing process.

### BTO_Fig_03

Fig. 3. The classes and properties involved in the process of preparing a battery sample for the testing.

### BTO_Fig_04

Fig. 4. The battery measurement process. The prefix ‘‘battery’’ in the diagram refers to the Battery Domain Ontology.

### BTO_Fig_05

Fig. 5. The classes and properties used for representing the characterization environment for battery testing.

### BTO_Fig_06

Fig. 6. The classes and properties used for representing the characterization hardware for battery testing.

### BTO_Fig_07

Fig. 7. The representation of a battery sample.

### BTO_Fig_08

Fig. 8. Results from the OOPS! (https://oops.linkeddata.es/index.jsp) and FOOPS! https://foops.linkeddata.es/FAIR_validator.html tools.

### BTO_Fig_09

Fig. 9. Query in the SPARQL language, executed with reasoning active, meant to retrieve the properties of battery characterization environment for a battery testing experiment. The query has been carried out within the StarDog Studio environment against a StarDog 7+ triplestore where BTO’s schema and individuals have been stored, setting the ‘‘SL’’ level for reasoning. The query is shown in the uppermost section of the figure, whereas its results are shown in the lowermost section.

### BTO_Fig_10

Fig. 10. Query in the SPARQL language, executed with reasoning active, meant to retrieve the properties of battery samples for a battery testing experiment. The query has been carried out within the StarDog Studio environment against a StarDog 7+ triplestore where BTO’s schema and individuals have been stored, setting the ‘‘SL’’ level for reasoning. The query is shown in the uppermost section of the figure, whereas its results are shown in the lowermost section.

### BTO_Fig_11

Fig. 11. Query in the SPARQL language, executed with reasoning active, meant to retrieve the properties of the characterization hardware for a battery testing experiment. The query has been carried out within the StarDog Studio environment against a StarDog 7+ triplestore where BTO’s schema and individuals have been stored, setting the ‘‘SL’’ level for reasoning. The query is shown in the uppermost section of the figure, whereas its results are shown in the lowermost section.

### BTO_Fig_12

Fig. 12. Summary of BTO’s classes, object properties and datatype properties in a taxonomical display. All of the elements in bold are those defined in BTO; the elements in plain font are those from the aligned ontologies (EMMO, CHAMEO, etc.).

### BTO_Fig_13

Fig. 13. Instantiation of a number of ontological classes and properties for a sample discharge test scenario.

### BattINFO_Fig_01

Figure 1. Conceptual overview of an ontology, its aspects, and applications. The core of an ontology is knowledge, which can be expressed as a map of concepts and relations, expressed in machine-readable code. Aspects of an ontology include annotations, which provide context and elucidations of concepts and relations that support the arrangement of concepts in a logical hierarchy. An ontology defines a consistent vocabulary and common conceptualization, which has applications that include software design, data interoperability, and automation.

### BattINFO_Fig_02

Figure 2. Overview of a hierarchical collection of ontologies, using the metaphor of a grapevine. The top-level contains relatively few core concepts, that are universally applicable, for example, physical units. Middle-level ontologies branch from the top-level and include concepts shared between many domains, for example, a measurement. Domain ontologies extend the middle level with concepts specific to some technical field, for example, a battery cycling measurement. The application ontology is the final level describing some specific use case for the ontology, for example, a specific laboratory with specific measurement equipment.

### BattINFO_Fig_03

Figure 3. A simplified conceptual overview of the multidisciplinary links between the physical, material characterization, and modelling worlds in defined in EMMO. Terms are shown in blocks connected by arrows indicating relations. Arrows point from the subject to the object.

### BattINFO_Fig_04

Figure 4. Example of annotations for an entity in BattINFO as visualized in Protégé.

### BattINFO_Fig_05

Figure 5. Simplified overview of some core concepts describing a battery in BattINFO. Arrows point from the subject to the object.

### BattINFO_Fig_06

Figure 6. Overview of some electrolyte relations in BattINFO.

### BattINFO_Fig_07

Figure 7. Overview of relations ontologizing the measurement process in BattINFO. Arrows point from the subject to the object.

### BattINFO_Fig_08

Figure 8. Simplified overview of quantities coupling the electrochemical relations in the Butler–Volmer equation and the Nernst equation.

### BattINFO_Fig_09

Figure 9. Overview of the battery value chain definition. Arrows point from the subject to the object.

### BattINFO_Fig_10

Figure 10. BVCO-BattINFO alignment.

### LinkedData_Fig_01

Figure 1: Data ontologies define consistent, standard frameworks for data, for example this entry for “RatedCapacity” in BattINFO. It also creates a node within the EMMO universe and in knowledge graphs. For example, machines know it is a physical quantity, with a given dimensionality, and accepts a certain set of units.

### LinkedData_Fig_02

Figure 2: Minimal example of a standardised test procedure written in the battery cycler language (BCL) with a constant current charge at 1C until the upper cut-off voltage of 4.2 V is reached.

### LinkedData_Fig_03

Figure 3: Battery cell data sheets contain useful information that can be parsed and organised in a knowledge graph. This example shows the connections between a specific LG Chem cell, its manufacturer, and its active materials (nickel manganese cobalt oxide (NMC) and graphite).

### LinkedData_Fig_04

Figure 4: Information from articles was gathered and organised into a useful and searchable format by constructing a database from article text and metadata. Key structured data was then extracted and organised into a knowledge graph.

### LinkedData_Fig_05

Figure 5: Battery-related example of a simple query being translated into SPARQL by the large language model and the answer being translated back into readable prose. Language models enable non-expert users to query complex structured databases and receive answers in human-readable form.

### LinkedData_Fig_06

Figure 6: Adding structured data alongside a language model improves accuracy in response to battery queries, but overall results need further improvement. A set of 314 questions about batteries was evaluated with different LLMs in a retrieval augment generation setting with the battery graph data, as well as gpt-4o without the graph database; (a) shows the proportion of correct answers over all questions asked and (b) the hallucination robustness as the ratio of identifiable non answers (e.g. the model returns “I don’t know the answer”) to all non-correct answers.

### LinkedData_Fig_07

Figure 7: Codifying the test protocol used for life testing yields insights into whether a cell is suitable for an application or not. The battery cycler language gives a manufacturer-independent description of cycling conditions here from the datasheet of the LG Chem MJ1 cell. It specifies how the cell should be cycled, the discharge depth and currents for example, as well as a definition of a reference test in cycle 401 to determine that the capacity has not dropped below 80% of the rated capacity.

### LinkedData_Fig_S1

Figure S1: Example query for Retrieval augmented generation on the questions of which papers cover the LG M50 cell.

### LinkedData_Fig_S2

Figure S2: Example query for Retrieval augmented generation on the questions of which cell have a capacity of 3 to 4 Ah.

### BTO_Table_01

Table 1 Competency questions.

CSV: [bảng cấu trúc](../assets/BTO_Table_01.csv).

### BattINFO_Table_01

Table 1. Primitive elements of ontologies.

CSV: [bảng cấu trúc](../assets/BattINFO_Table_01.csv).

### BattINFO_Table_02

Table 2. Overview of public domain and application ontologies based using the EMMO as top-level ontology.

CSV: [bảng cấu trúc](../assets/BattINFO_Table_02.csv).

### BattINFO_Table_03

Table 3. Definitions of some foundational terms in electrochemistry from authoritative sources.

CSV: [bảng cấu trúc](../assets/BattINFO_Table_03.csv).

### BattINFO_Table_04

Table 4. Overview of selected quantities used in the battery domain, as defined in BattINFO; A more extensive list and a guide to interpreting the physical dimensions are provided in Tables S4 and S5, Supporting Information.

CSV: [bảng cấu trúc](../assets/BattINFO_Table_04.csv).

## Giấy phép được thấy trong PDF

- BTO: CC BY-NC-ND 4.0, stated on PDF page 1. Exact unaltered figure extracts with attribution; rotation only for orientation.
- BattINFO: Creative Commons Attribution, stated on article page 1 (PDF page 3); licence version is not explicit in the PDF. Publisher version via DTU Orbit; PDF includes 2 front pages.
- LinkedData: CC BY 4.0, verified via the arXiv v1 record https://arxiv.org/abs/2410.23303v1 and its View license link https://creativecommons.org/licenses/by/4.0/. The supplied PDF does not display the licence text.
