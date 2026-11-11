# Kế hoạch chi tiết giai đoạn nghiên cứu và tái lập BTO

Ngày lập: 07/10/2026. Giai đoạn: 07–27/10/2026. Báo cáo: 13/10, 20/10 và 27/10.

Kế hoạch này cụ thể hóa giai đoạn đầu của `SCOPE_VA_PLAN_PROJECT3_2026-10-07.md`. Không thay mục tiêu cả kỳ. Giả định dành khoảng 10–15 giờ mỗi tuần; thời gian là ước lượng, không phải thời hạn bảo đảm. Phần tái lập có thể cần thêm thời gian nếu không tìm được dữ liệu hoặc môi trường gốc.

## 1 Mục tiêu cần đạt đến ngày 27 tháng 10

Có một baseline BTO có thể chạy lại và một báo cáo chỉ rõ phần khớp, phần khác và phần chưa xác minh; chọn được dữ liệu cho bước mở rộng; thử một ánh xạ metadata pin bằng BattINFO/domain-battery nếu đủ điều kiện.

Sản phẩm cụ thể:

1. Bảng 11 CQ gốc, giải thích từng câu và dữ liệu cần để trả lời.
2. Bộ tệp BTO cùng các phụ thuộc đã xác định phiên bản, nguồn và cách nạp; phần chưa giải quyết có ghi rõ.
3. Đối chiếu từng kết quả truy vấn Hình 9–11, giữ cả binding, kiểu giá trị, đơn vị và chế độ suy luận.
4. Quyết định sử dụng một nguồn thử nghiệm và một hồ sơ BESS tham chiếu dựa trên metadata thực tế.
5. Một mapping pin nhỏ có nguồn và truy vấn kiểm tra, hoặc một ghi nhận cụ thể vì sao chưa thể mapping.
6. Báo cáo giai đoạn và hướng dẫn chạy, đủ để người khác kiểm tra lại kết luận.

Trong giai đoạn này, việc học công cụ phải gắn với các đầu ra trên. Chưa mở rộng sang ứng dụng hỏi đáp, giao diện hoàn chỉnh hay nhiều phép thử.

## 2 Điểm bắt đầu đã có

Đối chiếu từ STATUS và các kết quả lưu ngày 07/10:

| Nội dung | Trạng thái | Cách sử dụng trong kế hoạch |
|---|---|---|
| Clone BTO và khóa commit | Đã thực hiện | Giữ nguyên checkout, không clone thêm bản khác tùy ý |
| Môi trường Python riêng và lock packages | Đã thực hiện | Dùng `.venv-bto`; chỉ bổ sung công cụ khi có nhu cầu đã xác định |
| Parse các TTL | 52/52 đọc được | Dùng manifest hiện có, không coi parse thành công là đủ imports hay nhất quán OWL |
| Hình 9 | Ba đối tượng/giá trị/chuỗi đơn vị khớp ảnh | Đưa vào bảng đối chiếu, còn kiểm tra quan hệ và mức suy luận |
| Hình 10 | RDFS trên combined trả 9 dòng, ảnh gốc 8 | Điều tra HardwareType1 và đơn vị fA còn thiếu |
| Hình 11 | RDFS trên combined trả 7 dòng, ảnh gốc 6 | Điều tra hai tên nhà sản xuất khác language tag |
| Imports và StarDog SL | Chưa xác minh đầy đủ | Là công việc ưu tiên, không gộp với kết quả parse |

Không chạy lại toàn bộ chỉ để có thêm số liệu giống nhau. Chạy lại khi đổi input, query, phụ thuộc hoặc cơ chế suy luận; lưu lý do của thay đổi.

## 3 Thứ tự làm việc

```text
Đọc CQ và sơ đồ BTO
        ↓
Ghi kết quả kỳ vọng từ bài và phân loại các bộ tệp
        ↓
Xác minh imports rồi đối chiếu truy vấn và suy luận
        ↓
Chốt mức tái lập đã đạt và các giới hạn
        ↓
Chọn dữ liệu thử nghiệm và hồ sơ BESS tham chiếu
        ↓
Chọn thuật ngữ BattINFO rồi thử một mapping nhỏ
        ↓
Đóng gói và báo cáo ngày 27/10
```

Khảo sát dữ liệu có thể làm song song khi đang chờ một phụ thuộc; mapping chỉ bắt đầu sau khi hiểu trường dữ liệu và định nghĩa thuật ngữ. Không dùng mapping mới để sửa kết quả baseline gốc.

## 4 Tuần đầu từ 07 đến 13 tháng 10

### T01 Xác nhận bộ đầu vào đang dùng

**Mục đích:** biết chính xác lần chạy hiện có dùng bộ tệp nào.

**Đầu vào:** `external/bto`, `results/environment.json`, `source_inventory.json`, `query_summary.json`.

**Cách làm:**

1. Ghi commit, file schema, file cá thể và công cụ của từng cấu hình đã chạy.
2. Phân biệt cá thể riêng, bộ schema-and-individuals cũ và root schema mới cộng cá thể cũ.
3. Ghi rõ imports chưa được tự nạp và suy luận hiện tại chỉ là RDFS cục bộ.

**Đầu ra:** một đoạn mô tả baseline trong ghi chép giai đoạn, dẫn tới manifest đã có.

**Xong khi:** mỗi bảng kết quả xác định được đầu vào và chế độ suy luận; không gọi bộ tệp là bản đúng của bài gốc chỉ vì tên file gần giống.

**Ước lượng:** 30 phút. Đây là kiểm tra ghi chép, không cài lại môi trường đã chạy.

### T02 Lập bảng 11 CQ của BTO

**Mục đích:** hiểu bài gốc muốn trả lời những câu hỏi gì trước khi viết thêm ontology.

**Đầu vào:** Bảng 1 trang 4 của PDF BTO và phần giải thích scope.

**Cách làm:** với mỗi CQ, ghi ID, câu hỏi gốc, giải thích tiếng Việt, in/out/partial theo bài, dữ liệu cần, lớp/quan hệ liên quan và truy vấn minh họa nếu có. Ô chưa xác định phải ghi rõ, không đoán.

**Đầu ra:** `research/bto_reproduction/cq_register.csv` khi thực hiện.

**Xong khi:** đủ 11 CQ, CQ6/9/11 được phân biệt ngoài phạm vi; các CQ chỉ đáp ứng một phần có ghi chú. Không gán cả 11 CQ vào ba truy vấn minh họa.

**Ước lượng:** 2 giờ.

### T03 Giải thích một phép thử bằng sơ đồ của BTO

**Mục đích:** hiểu cách ontology mô tả quá trình, không chỉ thuộc tên lớp.

**Đầu vào:** các hình về quy trình, mẫu, thiết bị và môi trường; cá thể use case separator.

**Cách làm:** lần theo một experiment: phương pháp → chuẩn bị mẫu/hiệu chuẩn/đo → mẫu và thiết bị → môi trường → dữ liệu đầu ra. Với mỗi quan hệ, chỉ ra IRI hoặc một triple trong TTL. Nêu chỗ không có cá thể tương ứng.

**Đầu ra:** phần giải thích ngắn và một sơ đồ trong ghi chép giai đoạn; không cần làm giao diện.

**Xong khi:** giải thích được từng nút/liên kết bằng nguồn hoặc triple; phân biệt lớp, cá thể, thuộc tính và literal.

**Ước lượng:** 1–1,5 giờ.

### T04 Tạo bảng kết quả kỳ vọng từ Hình 9 đến 11

**Mục đích:** có đối chiếu độc lập với kết quả do script trả về.

**Đầu vào:** ảnh truy vấn/kết quả trong PDF, trang 11–12, và các query `.rq` đã chép.

**Cách làm:**

1. Đọc từng dòng và ghi cột, đối tượng, giá trị, đơn vị hoặc ô trống.
2. Kiểm tra lại nội dung query so với ảnh; prefixes bổ sung được ghi riêng.
3. Nếu ảnh không thể hiện datatype, language tag hoặc IRI đầy đủ thì đánh dấu “không quan sát được từ ảnh”.
4. Không lấy output hiện tại làm expected rồi tuyên bố kết quả khớp.

**Đầu ra:** `paper_expected.json` hoặc bảng expected trong ghi chép; chọn một dạng, không duy trì hai bản cùng nội dung.

**Xong khi:** truy ngược được mỗi kỳ vọng về hình/trang; người đọc biết phần nào nhìn thấy và phần nào chưa biết.

**Ước lượng:** 1,5–2 giờ.

### T05 Phân loại phiên bản và kiểm kê imports

**Mục đích:** tránh ghép schema mới với cá thể cũ mà không biết thay đổi nghĩa.

**Đầu vào:** README, ontology/version IRIs, imports và manifest hiện có.

**Cách làm:** lập bảng cho các bộ tệp đã chạy, gồm namespace BTO/CHAMEO, ontology ID, versionIRI và dependencies. Liệt kê IRI được import nhưng chưa có tệp tương ứng đúng ID. Dùng kiểm kê sẵn có thay vì viết một loader mới ngay.

**Đầu ra:** ma trận phiên bản và danh sách imports cần xử lý trong ghi chép; liên kết tới inventory.

**Xong khi:** phân biệt rõ phiên bản ghi trong README, phiên bản trong TTL và phiên bản dùng để chạy; có danh sách thiếu/nhập nhằng.

**Ước lượng:** 1–1,5 giờ.

### T06 Khởi tạo khảo sát dữ liệu có mục tiêu

**Mục đích:** biết một nguồn có phù hợp trước khi tải nhiều dữ liệu.

**Đầu vào:** trang nguồn Oxford, metadata Battery Archive và một datasheet pack/BESS từ nhà sản xuất.

**Cách làm:** ưu tiên đọc Readme/metadata của một nguồn cell; tìm một hồ sơ BESS có model và phiên bản. Ghi URL, cấp đối tượng, định dạng, quyền sử dụng, các trường có và thiếu. Chưa tải tất cả nguồn hoặc tự chuyển số đo cell thành pack.

**Đầu ra:** `research/bto_reproduction/data_sources.csv` khi thực hiện.

**Xong khi:** có ít nhất một ứng viên thử nghiệm và một ứng viên hồ sơ tham chiếu, hoặc ghi được lý do chưa tìm thấy nguồn đáp ứng.

**Ước lượng:** 2 giờ.

### T07 Nộp báo cáo ngày 13 tháng 10

**Cách làm:** tổng hợp T01–T06 và outputs đã có; trình bày một truy vấn chạy được, hai truy vấn còn sai khác, những imports đang cần xử lý và danh sách nguồn sơ bộ.

**Đầu ra:** báo cáo tuần có hình/nguồn khi cần và tối đa ba câu hỏi cụ thể cho thầy.

**Xong khi:** việc đã làm có đường dẫn bằng chứng; phần chưa chạy không được ghi là hoàn thành. Ba câu hỏi ưu tiên là mức tái lập, môi trường suy luận và cấp dữ liệu cell/pack được chấp nhận.

**Ước lượng:** 1 giờ. Tổng tuần khoảng 10–11,5 giờ.

## 5 Tuần thứ hai từ 14 đến 20 tháng 10

### T08 Xử lý phụ thuộc của bộ baseline được chọn

**Mục đích:** biết những ontology nào được nạp và vì sao.

**Đầu vào:** ma trận T05 và danh sách imports.

**Cách làm:**

1. Tìm nguồn/version của imports trong lịch sử repository hoặc bản phát hành phù hợp.
2. Với mỗi import, kiểm tra ontology ID/versionIRI và SHA-256 của tệp sẽ dùng.
3. Kiểm tra tiếp imports của các tệp đó; một tầng khớp chưa có nghĩa closure hoàn chỉnh.
4. Ghi mapping IRI → file local được sử dụng và căn cứ cho mọi redirect/alias. Không tự đổi http thành https hoặc bỏ đoạn path để ép khớp.

**Đầu ra:** import manifest cho baseline; mục thiếu có trạng thái và lý do rõ.

**Xong khi:** tất cả imports mà baseline cần đều được giải quyết có căn cứ, hoặc phần chưa giải quyết được khoanh lại với giới hạn của lần chạy. Trường hợp thứ hai chỉ hoàn thành việc điều tra, chưa hoàn thành import closure.

**Ước lượng:** 2–3 giờ ban đầu. Nếu quá 3 giờ chưa tiến triển, ghi điểm thiếu, tiếp tục việc độc lập và xin hướng dẫn trong báo cáo; không kéo dài vô hạn.

### T09 Điều tra từng sai khác của Hình 10 và 11

**Đầu vào:** expected T04, CSV/JSON hiện có và GAPS.md.

**Cách làm:**

- Hình 10: truy nguyên HardwareType1 qua các quan hệ đã khai báo/suy ra; kiểm tra tại sao CurrentSpecification1 chưa có fA và tác động của điều kiện `LengthUnit`.
- Hình 11: truy nguyên literal tên nhà sản xuất không language tag và `@en`; phân biệt hai RDF terms dù CSV hiển thị giống nhau.
- Bộ schema mới/cá thể cũ: kiểm tra namespace CHAMEO khiến thuộc tính tổng quát không khớp query cũ.
- Phân loại kết luận: nguyên nhân đã chứng minh, giả thuyết cần thử, hoặc chưa rõ. Mỗi nguyên nhân đã chứng minh cần dẫn triple/query/output.

**Đầu ra:** cập nhật GAPS.md và bảng actual/expected, không viết lại dữ liệu gốc.

**Xong khi:** mỗi sai khác có vị trí và phân tích cụ thể; điều chưa biết giữ trạng thái chưa biết. Không xóa dòng hay sửa đơn vị chỉ để đủ 8/6 dòng.

**Ước lượng:** 3 giờ.

### T10 Quyết định mức suy luận và chạy kiểm tra cần thiết

**Mục đích:** xác định mức tái lập có thể đạt bằng môi trường thực tế.

**Đầu vào:** phần cài đặt của bài, kết quả T08–T09 và môi trường sẵn có.

**Cách làm:** xác minh khả năng dùng StarDog SL theo bài. Nếu có quyền dùng và phiên bản phù hợp, chạy trên input đã khóa. Nếu chưa có, giữ kết quả RDFS và mô tả đó là đối chiếu chức năng có giới hạn; không tự xem RDFS/OWL RL/OWL DL tương đương nhau. Chỉ thêm công cụ khi đã xác định câu hỏi mà công cụ hiện tại không giải quyết được.

**Đầu ra:** quyết định công cụ/chế độ suy luận, input manifest và outputs mới nếu đã chạy được.

**Xong khi:** mọi kết quả ghi đúng engine/profile/input; mức tái lập được gọi tên đúng. Một quyết định có giới hạn là đầu ra hợp lệ của bước này, nhưng không chứng nhận reasoning gốc đã khớp.

**Ước lượng:** 1,5–2 giờ cho việc xác minh và thử ban đầu; việc cài/chạy công cụ mới, nếu cần, phải được ước lượng lại.

### T11 Kiểm tra dữ liệu và chốt quyết định ngày 20 tháng 10

**Đầu vào:** ứng viên nguồn T06.

**Cách làm:** kiểm tra trực tiếp Readme và một mẫu dữ liệu nhỏ, gồm ID pin, đại lượng, giá trị, đơn vị, phương pháp, điều kiện và nguồn. Với datasheet, ghi model/cấp đối tượng và phân biệt giá trị công bố với giá trị đo. Nếu có điều kiện thử không được ghi, giữ là thiếu.

**Đầu ra:** cập nhật data_sources.csv và quyết định nguồn/cấp đối tượng.

**Xong khi:** chọn một trong ba hướng có lý do:

1. Có nguồn pack/BESS đủ metadata: chọn làm use case mở rộng.
2. Chỉ có cell đủ metadata: giữ thử nghiệm ở cấp cell, BESS tham chiếu riêng.
3. Chưa đủ dữ liệu: chọn nguồn khác hoặc giảm CQ dự kiến; không tự điền dữ liệu thực.

**Ước lượng:** 2 giờ.

### T12 Nộp báo cáo ngày 20 tháng 10

**Đầu ra:** kết quả mới so với 13/10, sai khác đã giải thích, phần imports/reasoning còn mở và quyết định dữ liệu T11.

**Xong khi:** có thể chỉ rõ thay đổi nào dẫn đến thay đổi kết quả; có quyết định dữ liệu trước khi mở rộng mô hình.

**Ước lượng:** 1 giờ. Tổng tuần khoảng 9,5–11 giờ, cộng phần cài công cụ mới nếu phát sinh.

## 6 Tuần thứ ba từ 21 đến 27 tháng 10

### T13 Chốt báo cáo baseline BTO

**Đầu vào:** CQ register, expected/actual, manifests và gap log.

**Cách làm:** tổng hợp mức đáp ứng từng truy vấn. Phân biệt bốn trạng thái: đã đối chiếu khớp ở mức quan sát được; có sai khác giải thích được; sai khác chưa rõ; chưa chạy/thiếu nguồn. Ghi đúng mức đã kiểm tra, không kết luận mọi CQ được tái lập chỉ từ ba truy vấn.

**Đầu ra:** báo cáo baseline trong ghi chép giai đoạn, links tới outputs và cách chạy.

**Xong khi:** người khác xác định được kết luận nào có bằng chứng và có thể chạy lại phần đã làm. Không có lỗi bị che bằng việc đổi query/input âm thầm.

**Ước lượng:** 2 giờ.

### T14 Chọn thuật ngữ BattINFO cho một bản ghi pin

**Đầu vào:** phiên bản BattINFO/domain-battery được chọn và dữ liệu đã kiểm tra T11.

**Cách làm:** chọn khoảng 5–8 trường cần dùng, như ID, loại đối tượng, dung lượng công bố/đo, điện áp, đơn vị, nguồn và điều kiện khi có. Với mỗi trường, ghi khái niệm/IRI, định nghĩa, phiên bản và lý do dùng. Không thay khái niệm dung lượng đo bằng RatedCapacity chỉ vì cùng đơn vị Ah.

**Đầu ra:** bảng mapping trong ghi chép giai đoạn; trường chưa có thuật ngữ phù hợp được đánh dấu cần xem tiếp.

**Xong khi:** mapping dựa trên nghĩa của thuật ngữ và nguồn dữ liệu, không chỉ nhãn; không thêm ontology phụ thuộc chưa xác định chỉ để đầy đủ tên.

**Ước lượng:** 1,5–2 giờ.

### T15 Thử mapping một bản ghi nhỏ

**Đầu vào:** T14 và một bản ghi nguồn có thể truy vết.

**Cách làm:** tạo RDF cho một đối tượng và các thông số đã có; liên kết nguồn và điều kiện; viết một truy vấn trả đúng đối tượng, loại giá trị, số, đơn vị và nguồn. Phân biệt trường thật từ nguồn với trường minh họa. Mã ánh xạ đơn giản hoặc nhập tay có ghi nhận là đủ cho pilot; chưa cần pipeline trích xuất bằng LLM.

**Đầu ra:** một TTL pilot và một query trong thư mục làm việc của dự án, không đặt trong external/bto.

**Xong khi:** TTL đọc được; query trả đúng các giá trị kỳ vọng từ nguồn; thiếu dữ liệu được thể hiện rõ. Đây là pilot ánh xạ, chưa phải ontology BESS hoàn chỉnh hoặc kiểm định vật lý.

**Nếu phụ thuộc chưa tương thích:** thực hiện pilot riêng của BattINFO; giữ liên kết với BTO ở mức bảng thiết kế, không ép merge để hoàn thành.

**Ước lượng:** 2–3 giờ.

### T16 Đóng gói và báo cáo ngày 27 tháng 10

**Cách làm:** rà đường dẫn, versions và instructions. Chạy lại đúng phần đã thay đổi hoặc kiểm tra lần cuối quy trình đã đóng gói khi cần. Viết báo cáo gồm baseline, gap log, nguồn dữ liệu được chọn, pilot mapping và việc chuyển sang thiết kế CQ mở rộng.

**Đầu ra:** gói baseline và báo cáo giai đoạn. Dùng lại README, Run.ps1 và thư mục results hiện có.

**Xong khi:** hướng dẫn chạy phù hợp outputs hiện hành; không thiếu đầu vào thiết yếu; báo cáo phân biệt rõ kết quả và kế hoạch. Chỉ chuyển sang triển khai kiểm tra mở rộng theo mức dữ liệu/phiên bản đã chốt.

**Ước lượng:** 2–3 giờ. Tổng tuần khoảng 7,5–10 giờ; phần thời gian còn lại dành cho gaps có tiến triển và góp ý của thầy.

## 7 Checklist theo dõi

Không đổi ô sang hoàn thành chỉ vì có file. Mỗi ô cần đáp ứng tiêu chí ở phần chi tiết.

- [x] T01 Xác nhận baseline và cấu hình đã chạy — kiểm tra ngày 07/10; xem [ghi chép T01](../research/bto_reproduction/GHI_CHEP_GIAI_DOAN.md). Chưa đồng nghĩa tái lập đầy đủ bài báo.
- [x] T02 Bảng 11 CQ gốc — ngày 07/10; xem [bảng CQ](../research/bto_reproduction/cq_register.csv) và ghi chép T02. Đã đọc/đối chiếu sơ bộ, chưa kiểm thử đầy đủ CQ.
- [x] T03 Giải thích các quan hệ của một experiment — ngày 07/10; xem [ghi chép T03](../research/bto_reproduction/GHI_CHEP_GIAI_DOAN.md). Sơ đồ 11 cá thể/12 cạnh được đối chiếu với A/B; phần schema và dữ liệu còn thiếu được ghi riêng.
- [x] T04 Expected từ ba hình của bài — ngày 07/10; [paper_expected.json](../research/bto_reproduction/paper_expected.json) chứa 17 dòng/65 ô đọc độc lập từ PDF và audit sai khác query. Chưa xác nhận tái lập đầy đủ.
- [x] T05 Ma trận phiên bản/imports — ngày 08/10; xem [ghi chép T05](../research/bto_reproduction/GHI_CHEP_GIAI_DOAN.md). Đã phân biệt README/TTL/cấu hình chạy và liệt kê imports thiếu/IRI nhiều ứng viên; chưa hoàn tất import closure.
- [x] T06 Danh sách nguồn sơ bộ — ngày 08/10; [data_sources.csv](../research/bto_reproduction/data_sources.csv) ghi 3 nguồn, có ứng viên cell và hồ sơ BYD stack/pack tham chiếu. README/tệp cell và licence chưa kiểm chứng được ghi riêng; chưa hoàn thành quyết định nguồn T11.
- [ ] T07 Báo cáo 13/10 — bản [báo cáo tuần](../bao_cao/BTO/2026-10-14_bao_cao_tuan.md) lập ngày 14/10; chưa có ghi nhận đã nộp.
- [x] T08 Điều tra và xác định import manifest — ngày 16/10; [manifest](../research/bto_reproduction/results/t08_import_manifest.json) 52 mục/47 tệp, 48 khớp IRI, 3 khác IRI, 1 thiếu. Hoàn thành điều tra, **chưa hoàn thành import closure**; xem ghi chép T08.
- [x] T09 Phân tích sai khác từng binding — ngày 16/10; [quét 9 commit × 4 chế độ](../research/bto_reproduction/results/t09_snapshot_scan.csv). Hình 11 7/6 do luật literal owlrl (đã chứng minh), Hình 10 7/8 với fA/HardwareType1 đã khoanh; xem GAPS G3/G4.
- [x] T10 Quyết định và kiểm tra mức suy luận — ngày 16/10; không có Stardog SL. Dùng owlrl RDFS (baseline cũ), RDFS strict literals (chính), OWL RL (kiểm tra chéo); đối chiếu chức năng có giới hạn, không chứng nhận reasoning gốc.
- [x] T11 Quyết định dữ liệu 20/10 — 16/10: Readme Oxford đã đọc; `ExampleDC_C1.mat` đã tải (có SHA-256) và đọc cấu trúc, biến/đơn vị khớp Readme. Chốt hướng 2; chemistry, vị trí đo `T` và định dạng ngày còn mở.
- [ ] T12 Báo cáo 20/10 — [bản lập ngày 16/10](../bao_cao/BTO/2026-10-20_bao_cao_tuan.md), chưa nộp.
- [x] T13 Báo cáo baseline BTO — ngày 24/10; [ghi chép T13](../research/bto_reproduction/GHI_CHEP_GIAI_DOAN.md#t13--chốt-báo-cáo-baseline-bto-24102026) chốt input/query/engine, ma trận kết quả, bốn trạng thái bằng chứng, CQ, HermiT và cách chạy lại. Đã kiểm outputs/hash; chưa tái lập đầy đủ hoặc đóng import closure.
- [x] T14 Bảng mapping BattINFO theo nghĩa — ngày 24/10; [ghi chép T14](../research/bto_reproduction/GHI_CHEP_GIAI_DOAN.md#t14--chọn-thuật-ngữ-cho-một-bản-ghi-oxford-24102026) có 8 nhóm trường với IRI/định nghĩa/phiên bản/nguồn; 6 nhóm được chọn ở mức thiết kế, RatedCapacity và Celsius còn giữ quyết định. Chưa tạo RDF pilot hoặc xác nhận coherence mapping.
- [x] T15 Một pilot RDF/truy vấn nhỏ — 28/10; [pilot](../research/bto_reproduction/pilot/README.md) 139 triple/6 query rows khớp expected độc lập; 3 negative checks. Metadata tham chiếu thuật ngữ, chưa phải instance model EMMO/BESS hoàn chỉnh.
- [x] T16 Gói baseline và báo cáo 27/10 — hoàn thành ngày 28/10, muộn 1 ngày; [báo cáo](../bao_cao/BTO/2026-10-28_bao_cao_tuan.md), [hướng dẫn gói](../research/bto_reproduction/PACKAGE_README.md), ZIP/manifest và replay strict local có outputs riêng. Chưa gửi/nộp cho giảng viên.

Các ô trên là việc được giao trong kế hoạch, chưa tự động xem là hoàn thành. Clone/venv/parse/query smoke đã hoàn thành ở phần điểm bắt đầu, không nằm lại trong checklist như việc phải làm mới.

## 8 Cách ghi công việc hằng ngày

Sau mỗi buổi, ghi ngắn bốn dòng vào cùng một ghi chép giai đoạn:

```text
Ngày và task ID:
Đã làm và file/result liên quan:
Kết luận đã kiểm tra hoặc điều chưa rõ:
Bước tiếp theo:
```

Khi sửa query/input, ghi thêm vì sao và version mới. Chỉ lưu log/ảnh giúp kiểm tra một kết luận; không tạo thêm dashboard, hệ thống quản lý task hoặc các bản tài liệu trùng nhau. Một plan, một ghi chép, bảng CQ và bảng nguồn là đủ ở giai đoạn này.

## 9 Việc ưu tiên ngay trong buổi tiếp theo

1. T01 trong 30 phút: đọc environment.json và xác định ba bộ input đã chạy.
2. Bắt đầu T02 trong 90 phút: lập bảng 11 CQ, đánh dấu phạm vi và những dòng chưa hiểu.
3. Nếu còn thời gian, T03: lần theo các cá thể của một phép thử trong TTL.

Sau buổi này, bạn cần có một bảng CQ ban đầu và giải thích được vì sao Hình 9 đang khớp còn Hình 10/11 chưa khớp. Đây là cơ sở để buổi sau làm T04–T05.

## 10 Điều kiện chuyển sang giai đoạn mở rộng

- Đã xác định được baseline/version và giới hạn của cơ chế suy luận.
- Ba truy vấn có bảng đối chiếu; phần chưa khớp có gap log và không bị che.
- Có một nguồn thử nghiệm dùng được và quyết định cấp cell/pack/hệ được ghi rõ; nếu chưa có thì giảm use case trước.
- Pilot mapping có đủ căn cứ hoặc đã nêu cụ thể rào cản tương thích.
- CQ và quy tắc mở rộng bắt đầu từ dữ liệu thực có, không từ chức năng dự kiến của LLM.

Sau mốc này mới triển khai KG mở rộng và kiểm tra dữ liệu trong tháng 11. OOPS/FOOPS hoặc kiểm tra OWL là hạng mục đánh giá riêng khi môi trường/phiên bản đã ổn; không cần chạy mọi công cụ ngay để mở rộng số lượng việc.

Nguồn làm việc: PDF BTO đã cung cấp; kho BTO và manifests cục bộ; tài liệu BattINFO/domain-battery theo phiên bản được chọn. Đây là kế hoạch thực hiện, chưa phải ghi nhận giảng viên đã chấp thuận mức tái lập hoặc phần mở rộng.
