# Sai khác BTO — tổng hợp baseline T13 ngày 24/10/2026

Nguồn kỳ vọng: Hình 9–11, trang 11–12 của PDF BTO đã cung cấp.
Đầu vào và query hashes: `results/source_inventory.json`, `results/query_summary.json`.

**Mốc chốt hiện hành:** [T13](GHI_CHEP_GIAI_DOAN.md#t13--chốt-báo-cáo-baseline-bto-24102026) tổng hợp T08–T11 và HermiT 17/10, giữ nguyên dữ liệu/query/results. Các đoạn cập nhật có ngày dưới đây là lịch sử điều tra, không tự thay thế kết luận mới hơn.

- Hình 10 ở chế độ chính: trả 9 dòng, khớp 7/8 expected; một expected chưa ghép (CurrentSpecification có fA), hai actual chưa ghép (cùng giá trị với đơn vị trống và HardwareType1). Không chỉ có một binding thừa.
- Nhận định không thấy fA chỉ được xác nhận cho **9 snapshot khảo sát ở T09**, không phải mọi dữ liệu công khai hoặc DB tác giả.
- Manifest T08: 52 mục IRI, 51 tham chiếu có tệp, 49 đường dẫn repo/commit/path, **47 nội dung SHA-256 khác nhau**; imports chưa đầy đủ/đồng bộ.
- HermiT nguyên trạng được dẫn theo ghi chép hướng dẫn, chưa có raw log nguyên trạng riêng trong results; typed overlay có raw log false và 9 axiom, là cấu hình khác. Coherence và Stardog SL vẫn chưa kiểm.
- Gaps trên được chốt minh bạch cho baseline đối chiếu chức năng; T13 hoàn thành báo cáo không biến chúng thành đã giải quyết. Bước tiếp theo là mapping nhỏ T14 theo dữ liệu có thật.

## G1 Phiên bản và import IRI

README nêu EMMO beta5/CHAMEO beta3. Root schema khai báo BTO versionIRI 1.0.2 và CHAMEO namespace mới.
File schema-and-individuals dùng BTO beta1 cùng CHAMEO namespace cũ; cá thể riêng cũng dùng namespace cũ.

Đối chiếu chính xác với ontology IDs trong các TTL cục bộ cho thấy root schema còn import không có ứng viên khớp:
`https://w3id.org/emmo/domain/electrochemistry/electrochemistry`.
Tệp `ontologies/electrochemistry.ttl` khai báo ID `https://w3id.org/emmo/domain/electrochemistry`, nên không tự coi hai ID tương đương.
Các phụ thuộc cũ của bộ combined cũng chưa có đầy đủ ứng viên cục bộ đúng IRI. Chưa xác minh import closure đệ quy.

**Cập nhật T05 ngày 08/10:** [ma trận phiên bản/imports](GHI_CHEP_GIAI_DOAN.md) đã tách ontology IRI, version IRI và versionInfo; hash, số triple và metadata của 52/52 TTL khớp inventory khi parse lại.

- B (`schema-and-individuals`) có 1/6 imports trực tiếp có ứng viên đúng IRI, thiếu 5/6. Ứng viên Battery duy nhất khai báo 0.18.6, chưa chứng minh đúng phụ thuộc lịch sử của bài.
- C (root schema) có 5/6 ứng viên trực tiếp; vẫn thiếu electrochemistry đúng ID. Một chuỗi phụ thuộc thấy trong catalog là C → CHAMEO → mereocausality → `https://w3id.org/emmo/1.0.2/contributors`; IRI cuối cũng thiếu ứng viên.
- README ghi EMMO beta5/CHAMEO beta3, nhưng symbolic đi kèm khai báo EMMO 1.0.2 và CHAMEO đi kèm khai báo 1.0.0. Không dùng README để gán phiên bản cho tất cả tệp.
- Các tệp BTO vẫn ghi versionInfo `1.0.0` dù version IRI khác nhau. B và `bto_renamed.ttl` cùng version IRI beta1 nhưng khác CHAMEO namespace/nội dung; C và `ontologies/bto.ttl` cùng version IRI 1.0.2 nhưng khác số triple (654/664).
- Toàn catalog có 9 import IRI phân biệt thiếu ứng viên và 5 IRI nhiều ứng viên. Đây là tình trạng catalog 52 tệp, không phải tất cả đều thuộc import closure cần dùng cho B. Các bảng trong ghi chép liệt kê đầy đủ IRI và tệp liên quan.
- B được giữ làm đầu vào đối chiếu hiện hành vì cùng namespace với cá thể/query cũ; chưa xác nhận đây là snapshot bài báo. C+A giữ riêng để điều tra sai khác. Không dùng `bto_renamed`, `ontologies/bto` hoặc ECB/inferred graph làm bản thay thế tự động.

T05 hoàn thành việc phân loại; chọn nguồn đúng phiên bản, giải quyết ứng viên và kiểm tra closure tiếp tục ở T08. Không sửa upstream, query hoặc kết quả baseline trong T05.

**Cập nhật T08 ngày 16/10:** [import manifest](results/t08_import_manifest.json) cho B có 52 mục / 47 tệp, độ sâu tối đa 5, mỗi tệp ghi repo/commit/path/SHA-256 và IRI khai báo.

- Kết quả khớp: 4 mục khớp ontology IRI, 44 mục khớp versionIRI. Còn 3 mục có tệp nhưng IRI khai báo khác: CHAMEO trực tiếp, symbolic beta5 và domain-chameo beta3.
- 1 mục chưa giải quyết: chemicalsubstance `0.4.0-beta`. Repo chỉ có tag `v0.4.0-beta` và không được tự thay.
- Nhánh được khóa theo ngày thay đổi cuối của B (2024-06-05); tag giữ nguyên. Đây là giả định, chưa phải snapshot DB tác giả.
- Closure gồm EMMO beta5 (`http://emmo.info/emmo#`) và beta7 (`https://w3id.org/emmo#`) cùng lúc.
- Closure **không định nghĩa** 26/26 thuật ngữ CHAMEO namespace cũ, 6/6 battery và 8/8 electrochemistry mà B dùng. Lý do: các repo pinned đã đổi namespace.
- Chi tiết ở [ghi chép T08](GHI_CHEP_GIAI_DOAN.md). G1 chuyển từ "chưa kiểm closure" sang "closure đã xác định có giới hạn"; tái lập môi trường tác giả vẫn mở.

## G2 Truy vấn Hình 9

Chế độ asserted trên cá thể gốc trả ba dòng: AmbientHumidity1 = 65 %, AmbientTemperature1 = 15 C, AmbientPressure1 = 102 kPa.
Đối chiếu thủ công với ảnh bài báo: đối tượng, giá trị và chuỗi đơn vị khớp.
Kết quả này không kiểm tra calibration, đơn vị SI chuẩn hóa hoặc độ đúng của số đo vật lý.

## G3 Truy vấn Hình 10

Query gốc không có điều kiện `?sample a bto:BatterySample`; vì vậy có thể lấy cả thuộc tính của thiết bị.
Đã giữ nguyên query thay vì thêm filter để làm kết quả thuận lợi hơn.

Bộ combined + RDFS trả 9 dòng thay vì 8; dòng HardwareType1 có trong kết quả cục bộ nhưng không thấy trong ảnh gốc.
CurrentSpecification1 = 0.01 không có `unitName`; ảnh gốc hiển thị fA. Query dùng `emmo:LengthUnit` trong OPTIONAL,
nên không tự sửa kiểu đơn vị hoặc query trước khi xác minh input và suy luận gốc.

Hướng xử lý: kiểm tra dữ liệu được dùng để chụp hình và chế độ SL; tách query cải tiến/normalization thành thí nghiệm mới.

**Cập nhật T09 ngày 16/10:** [quét 9 commit × 2 bộ × 4 chế độ](results/t09_snapshot_scan.csv). Trên B@`95934b3`, mọi chế độ có suy luận đều trả 9 dòng, khớp 7/8 dòng ảnh.

- **fA — đã chứng minh không có trong artefact công khai:** không commit nào chứa `fA`. Đơn vị dòng điện muốn hiện qua query phải mang kiểu `emmo:LengthUnit`, tức bất nhất kiểu đơn vị trong DB tác giả hoặc ảnh.
- **HardwareType1 — đã loại trừ mức suy luận:** `hasHardwareType` và `hasHardwareModel` cùng cha asserted và cùng super-property suy ra; query đơn điệu nên suy luận mạnh hơn không bớt dòng. Ảnh Hình 11 có HardwareType1. Giả thuyết còn mở: liên kết khác trong DB tác giả, ảnh đã cắt, hoặc hành vi Stardog.
- Đơn vị mm/μm trong ảnh chỉ khớp từ `95934b3`; trước đó là "nm". Điều này ủng hộ `95934b3` làm cận dưới của snapshot bài.

## G4 Truy vấn Hình 11

Bộ combined + RDFS trả 7 dòng thay vì 6. Tên Keysight Technologies có hai literal:
không language tag và `@en`. CSV có vẻ trùng nhưng JSON giữ language tag cho thấy đây là hai RDF term khác nhau.
Không âm thầm gộp hai literal để tuyên bố tái lập thành công.

Bộ schema mới + cá thể cũ trả 1 dòng, chỉ calibration. Namespace CHAMEO cho super-property hardware specification
trong schema mới khác namespace ở query/cá thể cũ. Cần chốt bộ phiên bản đồng bộ trước khi sửa mapping.

**Cập nhật T09 ngày 16/10 — nguyên nhân 7/6 đã chứng minh:** owlrl `RDFS_Semantics` có luật ẩn coi literal cùng giá trị là `sameAs` bất kể language tag. Luật này chép `"Keysight Technologies"@en` từ `rdfs:label` của Location1 sang `foaf:name` của Manufacturer2.

- Chạy RDFS bỏ riêng luật này (`rdfs_strict_literals`) hoặc chạy OWL RL đều cho **6/6 dòng khớp** trên B@`95934b3`; biến thể có DISTINCT/ORDER BY như ảnh cũng 6/6.
- Kết quả RDFS gốc 7/6 được giữ nguyên làm baseline; 6/6 là chế độ so sánh có tên riêng, không ghi đè.
- C+A trả 1 dòng: root schema đổi namespace CHAMEO tại commit `135c2bf`, trong khi cá thể vẫn dùng namespace cũ. Ở `3a9af93`, C+A còn đạt 6/6.

## G5 Mức suy luận

Chỉ chạy RDFS trên các graph đã chỉ định, không tự nạp imports. Package owlrl hiện được dùng với RDFS_Semantics;
điều này không có nghĩa đã chạy OWL RL hay tương đương StarDog SL. Chưa kiểm tra OWL DL/coherence.

**Cập nhật T10 ngày 16/10:** không có Stardog SL, vì cần licence/tài khoản. Chọn ba chế độ có tên riêng:

- owlrl RDFS: baseline cũ;
- RDFS strict literals: đối chiếu chính;
- owlrl OWL RL: kiểm tra chéo.

Cả ba là đối chiếu chức năng, không tương đương SL; chưa kiểm tra OWL DL/coherence.

Chạy B@`95934b3` + closure T08 (33.666 triple, [log](results/t10_closure_run.log)):

- asserted: 3/3, 3/3, 1/1.
- owlrl RDFS: 4/3, 9/7, 7/6. Dòng Hình 9 thừa do `skos:prefLabel "C"@en` của EMMO bị gộp với đơn vị `"C"`.
- RDFS strict: 3/3, 9/7, 6/6, giống B không closure.
- OWL RL: 3/3, **11**/7, 6/6, chạy khoảng 44 phút. Hai dòng thừa ở Hình 10 vì Length1 và Width1 dùng chung `MeasurementUnit1`, trong khi EMMO `metrology.ttl` khai báo `hasMetrologicalReference` (thuộc tính cha của `hasMeasurementUnit`) là `owl:InverseFunctionalProperty`. Reasoner suy ra `Length1 owl:sameAs Width1`, nên mỗi cá thể nhận cả 50 và 70 mm.
- Vì `hasNumericalValue` là functional, theo ngữ nghĩa OWL 2 thì B + closure không nhất quán. Điểm này chưa kiểm bằng reasoner khác.

Closure không giải thích thêm sai khác nào của Hình 10 (fA, HardwareType1), vì không định nghĩa thuật ngữ CHAMEO cũ. G5 chuyển thành "quyết định có giới hạn"; tái lập reasoning gốc vẫn mở.

**Cập nhật 17/10, kiểm bằng HermiT (OWL 2 DL):** đã nạp B + closure khóa qua [protege/](protege/HUONG_DAN_HERMIT.md), dùng OWL API và HermiT 1.4.3 của Protégé 5.6.5, không tải từ web. Closure có 49 ontology, 21.816 axiom, thiếu chemicalsubstance 0.4.0-beta.

- Kết quả: **nhất quán**; Length1 không `sameAs` Width1.
- Nguyên nhân: OWL API bỏ 16 triple của B. Trong đó có 14/15 `owl:equivalentProperty` nối tên dễ đọc với IRI UUID của EMMO, vì B không khai báo kiểu cho các tên dễ đọc. Do đó `emmo:hasMeasurementUnit` và `emmo:hasNumericalValue` chỉ là annotation property.
- Kết luận "không nhất quán" ở trên chỉ đúng với suy luận dựa trên triple (owlrl). Với OWL 2 DL theo cách Protégé đọc B nguyên trạng thì không đúng.

**Cập nhật 17/10, lớp phủ khai báo kiểu ([protege/typed/](protege/HUONG_DAN_HERMIT.md)):** B không sửa. Lớp phủ chỉ khai báo 15 tên dễ đọc là object/data property, lấy đúng kiểu của IRI UUID tương ứng trong EMMO. Lớp phủ được đưa vào imports closure của B bằng cách cho catalog trỏ import `chameo` của B tới nó, rồi nó import lại đúng tệp chameo đã khóa. Closure có 50 ontology, 21.835 axiom; số triple không dịch được của B giảm từ 16 xuống 2, cả 15 `equivalentProperty` đều thành axiom.

- HermiT: **không nhất quán**. Giả thuyết được xác nhận bằng reasoner DL, không chỉ bằng owlrl.
- owlexplanation 2.0.1 (bên trong plugin Explanation của Protégé) chỉ tìm ra **một** justification, dù được hỏi tối đa 5. Justification có 9 axiom ([kết quả thô](results/protege_typed_hermit_explain.txt)):
  - EMMO: `hasMetrologicalReference` là inverse functional; thuộc tính UUID của `hasMeasurementUnit` là thuộc tính con của nó; thuộc tính UUID của `hasNumericalValue` là functional.
  - B: 2 `equivalentProperty` (`hasMeasurementUnit`, `hasNumericalValue`); Length1 và Width1 cùng có `hasMeasurementUnit MeasurementUnit1`; `hasNumericalValue` là `"50"` và `"70"`.
  - Chuỗi suy luận: inverse functional nên Length1 = Width1, rồi functional buộc `"50"` = `"70"`, vô lý. `hasReferenceUnit` và 12 tương đương còn lại không tham gia.
- Mâu thuẫn chỉ phụ thuộc vào việc hai cá thể dùng chung một cá thể đơn vị, không phụ thuộc kiểu literal: nếu `"50"`, `"70"` là số thì vẫn khác nhau.
- Phạm vi: vẫn thiếu chemicalsubstance 0.4.0-beta. Theo tính đơn điệu, thêm nó vào không làm mất mâu thuẫn. Chưa kiểm coherence (lớp không thỏa mãn).

## G6 Độ trung thành của bản chép query — phát hiện tại T04

Expected độc lập hiện có trong [paper_expected.json](paper_expected.json), chép từ ảnh gốc của PDF; chưa dùng runtime outputs để xác lập kỳ vọng.

- Hình 9: dấu chấm sau triple `?unit emmo:hasStringValue ?unitName` không thấy trong ảnh nhưng có trong query cục bộ. Bản chép phần nhìn thấy không qua parser RDFLib sau khi thêm PREFIX; không suy rộng thành kết luận query trên Stardog không chạy được.
- Hình 10: khác vị trí các dấu chấm cuối OPTIONAL; cả bản chép ảnh và query cục bộ parse được, không thấy graph pattern đổi.
- Hình 11: ảnh có `SELECT DISTINCT ?hs ?hardwareSpecs ?hardwareSpecs ?p ?value` và `ORDER BY ASC(?hardwareSpecs)`; query cục bộ không DISTINCT, không biến lặp và không ORDER BY. Ảnh vẫn chỉ hiện bốn cột kết quả. Giữ riêng bản chép ảnh và query baseline.

Các PREFIX trong query cục bộ không hiện ở ảnh. Đã lưu nguồn PREFIX và hash `.rq` riêng; chưa coi namespace bổ sung là expected IRI quan sát được.

Sai khác này bổ sung giới hạn cho G4: DISTINCT không gộp hai RDF literal khác language tag và ORDER BY không loại dòng. Chưa xác định nguyên nhân đầy đủ của 7/6 dòng; không sửa hoặc ghi đè baseline trong T04. Sau khi rõ phiên bản/imports ở T05, T09 cần điều tra bindings và quản lý query sửa thành phiên bản riêng nếu cần.

## G7 Nguồn dữ liệu mở rộng — khảo sát T06 ngày 08/10

[Danh mục nguồn](data_sources.csv) và [ghi chép T06](GHI_CHEP_GIAI_DOAN.md) phân biệt dữ liệu thử nghiệm cell với hồ sơ công bố stack/pack.

- Oxford: đọc được metadata công bố qua catalog được lập chỉ mục và trang nhóm nghiên cứu, nhưng truy cập ORA trực tiếp trả HTTP 403; chưa lấy README/mẫu `.mat`. Chưa chứng minh tên cột, đơn vị, ID cell nội bộ hoặc protocol từng capacity check. Licence ODC-ODbL mới được tra ở catalog, chưa đối chiếu README gốc.
- Battery Archive/SNL: metadata/study summaries đọc được. Trang chủ hướng dẫn liên hệ để lấy complete CSV; chưa có tệp SNL tải trực tiếp được xác minh và chưa chốt licence study. C-rate/nhiệt độ trong Cell ID không tự thay điều kiện phép kiểm tra dung lượng; portal có thể chuẩn hóa hoặc tính thêm giá trị.
- BYD HVS BCU2.0 V1.0: đã đọc/tải PDF gốc, chọn cấu hình HVS 5.1; thông số là công bố của nhà sản xuất. Có điều kiện DC usable energy nhưng không có raw cycling/log BMS hoặc phép đo pack/BESS tại máy. Không nối các cell Oxford vào pack BYD và không suy diễn hệ lắp đặt thực tế từ cấu hình model.

T06 hoàn thành khảo sát sơ bộ, chưa hoàn thành T11 quyết định dữ liệu. Cần đọc README và mẫu nhỏ của một nguồn cell chính thức, xác minh schema/đơn vị/quyền dùng; nếu nguồn không truy cập được thì chọn ứng viên khác. Không tự điền metadata chưa biết hoặc dùng datasheet làm số đo để evaluate mô hình.

**Cập nhật T11 ngày 16/10:** ORA và 3 URL tệp Oxford trả HTTP 200 (08/10 là 403). Đã đọc `Readme.txt` gốc (5,5 KB, SHA-256 trong [data_sources.csv](data_sources.csv)) dưới dạng văn bản, không lưu tệp.

- **Đối tượng và thiết bị:** 8 cell Kokam SLPB533459H4 740 mAh, Bio-Logic MPG-205, buồng nhiệt 40 °C.
- **Phép đo:** 1-C = 740 mA và pseudo-OCV = 40 mA, đo sau mỗi 100 chu kỳ Artemis Urban.
- **Trường dữ liệu:** `t` [s], `v` [V], `q` [mAh], `T` [°C]. Tệp mẫu ExampleDC có thêm `i` [mA].
- **Licence:** ODbL 1.0 cho cơ sở dữ liệu, DbCL 1.0 cho nội dung.
- **Tệp mẫu (đã kiểm chứng 16/10):** `ExampleDC_C1.mat` tải vào thư mục riêng `external/data_src/oxford_v1/exampledc_c1/`, SHA-256 `144cdf5a…a97d`. Cấu trúc `.ch`/`.dc`, mỗi nhánh có `t, v, q, T, i`, khớp Readme; lấy mẫu 1 s. Tích phân `i` theo `t` khớp `q` với sai lệch dưới 0,15 %, xác nhận đơn vị s/mA/mAh. Xem [ghi chép T11](GHI_CHEP_GIAI_DOAN.md) và [JSON cấu trúc](results/t11_exampledc_c1_structure.json).
- **Còn mở:**
  - Chemistry không có trong Readme.
  - Tệp mẫu chỉ có pha sạc CC đến 4,2 V, khớp mục ExampleDC; CCCV của mô tả chung chưa kiểm chứng.
  - `T` dao động khoảng 1 °C theo tải, gợi ý cảm biến trên cell nhưng chưa xác định cell hay buồng.
  - Ngày bắt đầu "08/01/2015" mơ hồ định dạng; tệp không chứa ngày.
  - Tệp chính 253,8 MB chưa tải.
- **Quyết định T11 (đóng 16/10):** hướng 2. Cell Oxford đủ metadata và tệp mẫu khớp Readme; BYD HVS 5.1 giữ làm hồ sơ pack tham chiếu riêng; không có phép đo pack/BESS.

## G8 Mapping Oxford — T14 ngày 24/10/2026

[Bảng T14](GHI_CHEP_GIAI_DOAN.md#t14--chọn-thuật-ngữ-cho-một-bản-ghi-oxford-24102026) ghi IRI, định nghĩa, phiên bản và hash nguồn cho 8 nhóm trường. Đây là lựa chọn thuật ngữ, chưa phải graph mapping được kiểm chứng.

- **Định danh:** `ExampleDC_C1` là tên biến/tệp; chưa có căn cứ nối tới serial/cell số 1. Locator record do dự án tạo phải có source hash + branch/index, không giả làm Cell ID gốc.
- **740 mAh:** README chưa nêu đủ điều kiện và công bố của nhà sản xuất như định nghĩa RatedCapacity trong EC12. Giữ phát biểu nghiên cứu, không tự gán manufacturer-rated/nominal theo tiêu chuẩn.
- **q:** có ứng viên quantity kind ElectricCharge và đơn vị MilliAmpereHour; vai trò tích lũy, nhánh, dấu và mốc phải đi kèm. Chưa có căn cứ biến endpoint thành capacity đầy đủ, SoH hoặc năng lượng pack.
- **T:** chưa rõ cảm biến đo cell hay buồng. Trong EMMO beta7, elucidation DegreeCelsius hạn chế vào chênh lệch nhưng comment mô tả cả số đọc thang Celsius; tạm giữ cách gán kiểu. Không sửa source hoặc đổi Kelvin để che gap; raw value/unit còn nguyên.
- **Phụ thuộc và quan hệ:** các term có cùng namespace không chứng minh closure tương thích. Đơn vị có khai báo lớp, chưa có instance model; không dùng chung một unit individual qua hasMeasurementUnit mà bỏ qua hệ quả inverse functional của baseline. Không khai báo equivalentClass chỉ vì tên trường gần nhãn lớp.

T14 hoàn thành bảng thiết kế, còn quyết định gán kiểu F03/F08 và phần triển khai T15. Baseline BTO, raw data và các query/results cũ giữ nguyên.

## G9 Pilot metadata và đóng gói T15–T16 (28/10/2026)

[Pilot](pilot/README.md) đã parse/query được, 139 triple/6 dòng khớp expected. Đây là metadata tham chiếu IRI lớp; chưa giải quyết model cá thể EMMO, coherence hoặc validator BESS. Có 5 số đọc từ MAT + 1 phát biểu capacity từ README, không biến chúng thành 6 phép đo cùng ngữ cảnh. 3 ca lỗi synthetic trên graph copy không phải benchmark độc lập hoặc lỗi thật của Oxford.

Readback MAT xác nhận 5 giá trị nhưng SciPy 1.14.1 cảnh báo NumPy 2.4.6 ngoài dải hỗ trợ; warning được giữ trong report. Đọc byte/hash và so cùng giá trị với T11 không chứng minh mọi phép xử lý SciPy đúng. Gói không kèm runtime SciPy/HermiT; khả năng replay pilot/strict dựa trên dependencies Python được cài riêng. Lịch sử 9 snapshot vẫn cần Git refs nếu chạy script gốc.

T16 đóng gói và báo cáo muộn 1 ngày so với 27/10; chưa có xác nhận nộp T07/T12 hoặc giảng viên chấp nhận scope. Ontology BESS tích hợp/validator/benchmark/LLM vẫn là phần việc tiếp theo, không tính phần trăm checkbox giai đoạn đầu thành tiến độ toàn dự án.

Kết luận hiện tại: baseline chức năng, mapping thiết kế và pilot metadata đã có bằng chứng; tái lập đầy đủ và xác minh ngữ nghĩa/phép đo BESS còn mở.
