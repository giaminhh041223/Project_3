# Ghi chép giai đoạn nghiên cứu và tái lập BTO

## Ngày 07/10/2026 — T01: Xác nhận baseline và cấu hình đã chạy

**Trạng thái:** hoàn thành việc xác nhận bộ đầu vào và truy vết các kết quả hiện có. Chưa hoàn thành tái lập bài báo; chưa có xác nhận của giảng viên.

### 1. Mục đích và cách kiểm tra

Xác định từng bảng kết quả đã dùng tệp nào, phiên bản nào và chế độ suy luận nào. Đọc script và manifest hiện có; kiểm tra lại hash nguồn, hash truy vấn, Git và các đầu ra đã lưu. Không chạy lại truy vấn hoặc cài lại môi trường trong T01.

Các bằng chứng được sử dụng:

- [Môi trường của lần chạy đã lưu](results/environment.json).
- [Danh mục nguồn, hash và imports](results/source_inventory.json).
- [Tổng hợp 15 lần truy vấn](results/query_summary.json).
- [Script thực thi](smoke.py) và [lệnh chạy bằng PowerShell](Run.ps1).
- [Các phiên bản thư viện đã khóa](requirements.lock.txt).

Thời điểm ghi trong manifest: `2026-10-07T03:58:50.373961+00:00`, tương ứng khoảng **10:58:50 ngày 07/10/2026 giờ Việt Nam**. Đây là thời điểm script ghi thông tin môi trường sau khi thực hiện truy vấn, không phải thời điểm bắt đầu chạy hay thời điểm kiểm tra T01.

### 2. Nguồn và môi trường

- Kho nguồn: `D:\Project_3\external\bto`.
- Commit: `c4bcc82580861e18d08a6e3bebe893caf4c8c314`.
- Kiểm tra hiện tại: HEAD khớp manifest; `git status --porcelain` không có thay đổi.
- Python: **3.12.14**, executable `D:\Project_3\.venv-bto\Scripts\python.exe`.
- Thư viện liên quan: **rdflib 7.6.0**, **owlrl 7.6.2**, **pyshacl 0.40.1**; các phiên bản này khớp manifest.
- Đã đối chiếu SHA-256 của **52/52 tệp TTL** trong danh mục với tệp hiện tại: không có sai khác. Manifest lần chạy trước ghi cả 52 tệp parse được; T01 kiểm tra hash, không parse lại cả 52 tệp.

Ba tệp thực sự tham gia các cấu hình truy vấn:

| Ký hiệu | Tệp trong kho BTO | Triple đã ghi trong manifest | Vai trò |
|---|---|---:|---|
| A | `battery-testing-ontology-individuals.ttl` | 138 | Tệp cá thể; không chứa toàn bộ schema |
| B | `battery-testing-ontology-schema-and-individuals.ttl` | 752 | Tệp kết hợp schema và cá thể; có version IRI `http://w3id.org/emmo-bto/1.0.0-beta1/bto` |
| C | `battery-testing-ontology.ttl` | 654 | Root schema; có version IRI `http://w3id.org/emmo-bto/1.0.2/bto` |

SHA-256 để kiểm tra lại ba đầu vào:

```text
A  ea354593be9f8595756f828af8874e5308db5ceb786c716f82b870c7804e4f4f
B  95c0c038cf7d35aa58036d4b402ca20bdaea9d0b5ee599f81a3c5fc1340ff681
C  3c99b498f0084832bebd3ed5c40547575d596dd25b1a76d4f4893f81d7664839
```

Version IRI là thông tin khai báo trong tệp. Tên `paper_era_combined` trong script chỉ là nhãn cấu hình; chưa có căn cứ xác nhận B là đúng bộ tệp mà tác giả đã dùng để tạo các hình trong bài báo.

### 3. Ma trận cấu hình và kết quả

`asserted` nghĩa là truy vấn trực tiếp các triple đã nạp. `rdfs_local_only` nghĩa là bổ sung các triple suy ra theo RDFS trên chính graph cục bộ đó rồi mới truy vấn.

| Nhãn cấu hình trong thư mục results | Đầu vào | Chế độ | Triple trong graph truy vấn | Hình 9: số dòng | Hình 10: số dòng | Hình 11: số dòng |
|---|---|---|---:|---:|---:|---:|
| `individuals_only` | A | `asserted` | 138 | 3 | 3 | 1 |
| `paper_era_combined` | B | `asserted` | 752 | 3 | 3 | 1 |
| `paper_era_combined` | B | `rdfs_local_only` | 1.579 | 3 | 9 | 7 |
| `current_root_plus_individuals` | Hợp C và A | `asserted` | 792 | 3 | 3 | 1 |
| `current_root_plus_individuals` | Hợp C và A | `rdfs_local_only` | 1.622 | 3 | 9 | 1 |

Tệp B được nạp riêng, không cộng thêm A. Với cấu hình C và A, script lấy hợp hai graph RDF; các triple trùng được tính một lần. Cấu hình A chưa có lần chạy RDFS trong bộ kết quả này.

Ba truy vấn, giữ nguyên trong T01:

| Truy vấn | Nội dung | Số dòng kỳ vọng được script ghi từ hình trong PDF |
|---|---|---:|
| [figure09_environment.rq](queries/figure09_environment.rq) | Điều kiện môi trường | 3 |
| [figure10_sample.rq](queries/figure10_sample.rq) | Thông tin mẫu | 8 |
| [figure11_hardware.rq](queries/figure11_hardware.rq) | Thông tin thiết bị | 6 |

Đã kiểm tra hash của cả ba truy vấn khớp `query_sha256` trong cả 15 bản ghi. Đường dẫn của mỗi đầu ra được xác định từ bản ghi tương ứng:

```text
results/<dataset>/<inference>/<query>.json
results/<dataset>/<inference>/<query>.csv
```

Ví dụ: [JSON của Hình 10 với B và RDFS](results/paper_era_combined/rdfs_local_only/figure10_sample.json). Đã kiểm tra đủ **15 cặp JSON/CSV**: tồn tại, số dòng và tên cột khớp bảng tổng hợp. Cờ `row_count_matches` trong cả 15 bản ghi nhất quán với phép so sánh số dòng. Kiểm tra này không xác nhận mỗi binding khớp bài báo.

### 4. Giới hạn phải giữ khi báo cáo

1. **Kiểm kê 52 tệp không có nghĩa là nạp 52 tệp vào graph truy vấn.** Chỉ A, B, C tham gia như ma trận trên. Các tệp trong `ontologies/` và tệp inferred của upstream được kiểm kê nhưng không được đưa thêm vào các cấu hình này.
2. **Chưa nạp imports.** Script ghi `owl:imports` và tìm ứng viên cục bộ theo IRI, nhưng không tải hoặc hợp các graph phụ thuộc. Có ứng viên trong manifest cũng chưa chứng minh đã giải quyết đầy đủ import closure.
3. **Chỉ có RDFS cục bộ.** Lệnh dùng `DeductiveClosure(RDFS_Semantics, axiomatic_triples=False, datatype_axioms=False)`. Cài thư viện `owlrl` không có nghĩa đã chạy OWL RL; cũng chưa chạy Stardog SL hay kiểm tra nhất quán OWL DL. pySHACL đã cài nhưng script này không thực hiện SHACL validation.
4. **Khớp số dòng chưa đủ để kết luận khớp kết quả.** Chưa đối chiếu đầy đủ URI, giá trị, datatype, language tag và đơn vị với bài báo. JSON giữ thông tin datatype/language; CSV chỉ giữ chuỗi giá trị nên có thể che khác biệt giữa hai literal.
5. **Chưa chứng minh phiên bản đầu vào trùng bài gốc.** Hai bộ schema khai báo version IRI khác nhau. Cần xử lý phiên bản/imports và so sánh binding ở các task tiếp theo trước khi kết luận về mức tái lập.

Hash của script hiện tại được ghi để có mốc cho các thay đổi sau:

```text
smoke.py               d5f521761913362d7463c63ac57162bd3b87468486420a4db386295e448fe0ae
Run.ps1                14a7c2f737401f6e7a61d7b28982feee20e243d171ca82bc0931688ecf92ba67
requirements.lock.txt  22514dae7b8b2d5aa003555f7223da92129e469431c303b497391a57adedcc02
```

Manifest cũ không lưu hash script. Script hiện tại phù hợp với cấu trúc và thông tin đầu ra đã kiểm tra, nhưng chưa có bằng chứng hash để xác nhận script ở thời điểm chạy trước hoàn toàn giống hiện tại.

### 5. Kết luận và bước tiếp theo

T01 đạt tiêu chí: mỗi nhóm kết quả đã có bộ đầu vào, commit, truy vấn và chế độ suy luận xác định; kiểm tra hiện tại không phát hiện sai khác hash nguồn/truy vấn hoặc thiếu đầu ra. Giữ baseline này để điều tra sai khác, chưa sửa query hay dữ liệu nhằm làm số dòng khớp hình.

**Bước tiếp theo — T02:** đọc Bảng 1 trong PDF BTO, lập bảng 11 competency questions (CQ), giải thích bằng tiếng Việt và phân biệt câu hỏi trong phạm vi, ngoài phạm vi hoặc được đáp ứng một phần. T02 chưa được thực hiện trong ghi chép T01 này.

**Đoạn ngắn có thể dùng trong báo cáo tuần:**

> Trong buổi làm việc ngày 07/10, em đã kiểm tra lại bộ mã nguồn BTO và môi trường đang sử dụng, đồng thời xác định đầu vào của năm cấu hình truy vấn đã lưu. Các tệp nguồn và truy vấn hiện tại khớp hash trong manifest; 15 cặp kết quả JSON/CSV có số dòng và tên cột nhất quán với bảng tổng hợp. Em đã phân biệt bộ cá thể riêng, bộ schema kết hợp cá thể và bộ root schema cộng cá thể. Kết quả hiện tại mới sử dụng suy luận RDFS trên dữ liệu cục bộ, chưa nạp đầy đủ imports và chưa đủ cơ sở kết luận đã tái lập bài báo. Công việc tiếp theo là lập bảng các CQ gốc để hiểu rõ yêu cầu và phạm vi của BTO.

## Ngày 07/10/2026 — T02: Lập bảng 11 CQ của BTO

**Trạng thái:** hoàn thành bảng CQ ở mức đọc, diễn giải và đối chiếu sơ bộ với TTL. Chưa kiểm thử toàn bộ CQ, chưa xác nhận giảng viên đã duyệt cách diễn giải.

### 1. Tài liệu và đầu ra

Nguồn chính là **Bảng 1, trang 4** của [Battery testing ontology.pdf](../../Battery%20testing%20ontology.pdf), kết hợp Mục 3, Mục 5.1 và Mục 6.2 để hiểu câu hỏi, mô hình và truy vấn minh họa. Đã xem trực tiếp ảnh trang 4 để kiểm tra các cột Question, Addressed by/comments và In scope, không chỉ dựa vào văn bản trích xuất.

Thông tin bài: Del Nostro và cộng sự, *Battery testing ontology: An EMMO-based semantic framework for representing knowledge in battery testing and battery quality control*, Computers in Industry 164 (2025), 104203. DOI: `10.1016/j.compind.2024.104203`.

SHA-256 của PDF đã đọc: `82c34c7d36167e8fb7c8eec670659d67dc6850ccedaef17c11284c9bc87cd4ea`.

Đầu ra chính: [cq_register.csv](cq_register.csv), gồm **11 dòng CQ và 13 cột**, dùng UTF-8 có BOM để mở bằng Excel. Mỗi dòng giữ câu hỏi tiếng Anh, diễn giải tiếng Việt, phạm vi theo bài, phần bao phủ, dữ liệu cần, lớp/quan hệ, truy vấn liên quan, bằng chứng cục bộ và giới hạn còn lại.

Đối chiếu cục bộ sử dụng tệp A và B của T01 tại commit đã ghi. Chỉ đọc các triple asserted và khai báo schema/restriction; không nạp imports, không sửa ontology, không tạo truy vấn mới hoặc chạy lại ba truy vấn baseline trong T02.

### 2. CQ dùng để làm gì?

CQ là câu hỏi mà ontology dự kiến giúp trả lời. Nó giúp xác định cần mô tả những đối tượng, quan hệ và dữ liệu nào, đồng thời giới hạn những chức năng không thuộc phạm vi.

Ví dụ, câu hỏi “mẫu dày bao nhiêu?” dẫn tới nhu cầu nhận diện đúng mẫu, liên kết mẫu với đặc trưng chiều dày, rồi ghi giá trị và đơn vị. Chỉ tạo một lớp tên BatterySample chưa đủ để trả lời câu hỏi này.

Trong bảng CSV, cần đọc riêng ba mức:

1. **Phạm vi theo tác giả:** cột `paper_in_scope` giữ nguyên Yes/No của Bảng 1.
2. **Bao phủ nội dung câu hỏi:** cột `coverage_interpretation_vi` giải thích phần được mô hình hóa và phần bài nêu chưa hỗ trợ. Đây là diễn giải khi đọc bài, không phải sửa nhãn của tác giả.
3. **Bằng chứng ở bộ cá thể hiện tại:** cột `local_evidence_vi` ghi dữ liệu nhìn thấy trong A/B; cột `limitations_vi` ghi điều chưa biết. Có lớp hoặc restriction trong schema không đồng nghĩa đã có đủ cá thể, giá trị, đơn vị hay dữ liệu đo thực tế.

### 3. Bảng tóm tắt phạm vi

| CQ | Nội dung dễ hiểu | In scope theo bài | Phần bao phủ và điều cần lưu ý |
|---|---|---|---|
| CQ1 | Phép thử đang đo đại lượng nào? | Yes | Một phần danh sách: có dữ liệu dòng điện, điện áp, thời gian; môi trường được mô tả riêng. Bảng 1 chưa xét công suất, trở kháng, điện dung. |
| CQ2 | Phép thử cụ thể chọn đại lượng đo nào? | Yes | Nhận diện qua kiểu dữ liệu đầu ra và dataset; không dùng thông số thiết bị thay cho đại lượng đo. |
| CQ3 | Thiết bị đã được hiệu chuẩn chưa? | Yes | Mô tả quá trình hiệu chuẩn và các liên kết. Bộ cá thể có ngày hiệu chuẩn nhưng chưa đủ hồ sơ để kết luận trạng thái hoặc hiệu lực. |
| CQ4 | Thông số dòng điện và điện áp của thiết bị là gì? | Yes | Có lớp và cá thể minh họa; còn phải kiểm tra đơn vị, datatype và kết quả truy vấn. |
| CQ5 | Tham số thiết lập và độ chính xác của phép đo là gì? | Yes | Schema có các khái niệm cần thiết; phần cá thể hiện mới thấy SamplingTime, chưa đủ các tham số và Accuracy. |
| CQ6 | Mẫu là cell/module/pack, separator một hay nhiều lớp? | No | Thuộc mô tả pin ở ontology domain. BTO gốc chưa tự giải quyết câu hỏi phân loại này. |
| CQ7 | Mẫu được đặt và đồ gá được kết nối như thế nào? | Yes | Có quá trình chuẩn bị, fixture và thành phần; dữ liệu hiện tại chưa mô tả đầy đủ vị trí và cách nối. |
| CQ8 | Độ dày separator bao nhiêu? | Yes | Bài dùng đặc trưng Height của mẫu; ví dụ có chuỗi giá trị 23 và đơn vị μm. |
| CQ9 | Áp lực trên đồ gá ảnh hưởng đến kết quả ra sao? | No | Ghi áp suất môi trường không giải quyết tác động của áp lực đồ gá; cần dữ liệu và mô hình phân tích. |
| CQ10 | Môi trường thử nghiệm có đặc điểm gì? | Yes | Bao phủ một phần: nhiệt độ, độ ẩm, ánh sáng, áp suất; chưa mô tả air và noise. |
| CQ11 | Sau hậu xử lý, mẫu được xếp tốt/trung bình/kém? | No | BTO chưa định nghĩa phân loại chất lượng này; mô tả hậu xử lý không tự tạo ra nhãn chất lượng. |

Theo đúng cột In scope của bài: **8 Yes, 3 No**. Trong 8 câu được đánh dấu Yes, **CQ1 và CQ10 có phần chưa được bao phủ ngay trong mô tả của Bảng 1**. Đây không phải kết quả đo accuracy và cũng không phải tỷ lệ CQ đã được kiểm thử thành công.

### 4. Ba truy vấn minh họa liên quan đến CQ nào?

| Truy vấn hiện có | CQ liên quan | Mức liên quan |
|---|---|---|
| [Hình 9 — môi trường](queries/figure09_environment.rq) | CQ10 | Truy xuất các đặc trưng có giá trị số và đơn vị; chưa lấy mô tả ánh sáng dạng chuỗi. Không trả lời ảnh hưởng áp lực ở CQ9. |
| [Hình 10 — mẫu](queries/figure10_sample.rq) | CQ8 | Có thể truy xuất chiều cao/độ dày cùng đặc trưng mẫu. Query gốc không lọc kiểu BatterySample nên cần kiểm tra phạm vi từng binding. Metadata mẫu có liên quan CQ6 nhưng không giải quyết phân loại. |
| [Hình 11 — thiết bị](queries/figure11_hardware.rq) | CQ4; một phần CQ3 | Truy xuất thông số và ngày hiệu chuẩn. Không kiểm tra đầy đủ quá trình/hiệu lực hiệu chuẩn; không trả lời tham số thiết lập của CQ5. |

Các CQ1, CQ2, CQ5 và CQ7 chưa có truy vấn riêng trong bộ ba tệp minh họa đang dùng. CQ6, CQ9, CQ11 được giữ ở nhóm ngoài phạm vi, không tạo phép kiểm thử đạt/không đạt cho BTO gốc chỉ dựa vào việc thiếu đáp án.

### 5. Những điểm cần hiểu rõ trước khi làm tiếp

**Thông số thiết bị và tham số phép đo khác nhau.** Thiết bị có VoltageSpecification không chứng minh lần đo đã áp dụng đúng điện áp đó. CQ4 hỏi khả năng/thông số thiết bị; CQ5 hỏi cấu hình của phép đo cụ thể. MaxVoltage và VoltageSpecification phải được đọc riêng.

**Ngày hiệu chuẩn chưa đủ để xác nhận hiệu chuẩn.** Bộ cá thể có ngày `2020-01-25T00:00:00`, nhưng không thấy cá thể asserted thuộc CalibrationForBatteryCharacterization trong A/B. Kết luận phù hợp là “chưa đủ bằng chứng”, không phải “thiết bị chưa hiệu chuẩn” hoặc “thiết bị vẫn được hiệu chuẩn hợp lệ”.

**Có OWL restriction chưa đủ để có giá trị thực tế.** B có restriction của BatteryMeasurementProcess về MaxVoltage, EndTime và Accuracy, nhưng phần cá thể đã đọc không có các cá thể/giá trị tương ứng được khai báo rõ. T02 không dùng restriction để điền các trường còn thiếu.

**Bốn đặc trưng môi trường nhưng Hình 9 chỉ trả ba dòng.** Ambient1 liên kết tới nhiệt độ, độ ẩm, áp suất và ánh sáng. AmbientLight1 có mô tả `room light`; query Hình 9 yêu cầu số và đơn vị nên không lấy mô tả này. Vì vậy ba dòng không chứng minh CQ10 đã được trả lời trọn vẹn.

**Áp suất môi trường và áp lực đồ gá cần được phân biệt.** Giá trị 102 kPa của AmbientPressure1 không được tự chuyển thành áp lực nén separator. CQ9 hỏi ảnh hưởng tới kết quả, cần dữ liệu hoặc mô hình vượt ngoài việc lưu thuộc tính môi trường.

**Tên trong bài và IRI trong mã có chỗ khác.** Bảng 1 viết Sampling-Time; TTL và Mục 5.1.4 dùng SamplingTime. Với CQ8, trong TTL `emmo:Height` là lớp của đặc trưng và `emmo:hasProperty` là quan hệ nối mẫu với đặc trưng. CSV giữ nguyên câu hỏi và ghi tên mã được kiểm tra, không tự đặt thêm IRI.

Quy ước prefix trong bảng CSV dành cho nhánh A/B:

```text
bto:                    http://w3id.org/emmo-bto/bto#
chameo:                 http://w3id.org/emmo-chameo/chameo#
emmo:                   https://w3id.org/emmo#
domain-battery:         https://w3id.org/emmo/domain/battery/battery#
domain-electrochemistry: https://w3id.org/emmo/domain/electrochemistry/electrochemistry#
rdf:                    http://www.w3.org/1999/02/22-rdf-syntax-ns#
```

Các thuật ngữ CHAMEO/EMMO được sử dụng hoặc tham chiếu trong A/B không có nghĩa toàn bộ định nghĩa của chúng đã được nạp. Bảng này không chốt import closure và không trộn namespace CHAMEO của root schema C vào nhánh A/B.

### 6. Kiểm tra hoàn thành và vấn đề còn mở

- Đủ 11 CQ, đúng thứ tự CQ1–CQ11; câu hỏi tiếng Anh đối chiếu với Bảng 1.
- Nhãn scope đúng theo bài: CQ6/CQ9/CQ11 là No; tám câu còn lại là Yes.
- CQ1/CQ10 có ghi chú phần chưa hỗ trợ; các dòng khác phân biệt khả năng mô hình với dữ liệu thực có.
- Mỗi dòng có dữ liệu cần, lớp/quan hệ liên quan và trang nguồn; chỗ chưa chốt IRI hoặc chưa có query được ghi rõ.
- Liên kết tới ba truy vấn được ghi theo mức liên quan, không coi ba truy vấn là bộ kiểm thử đủ 11 CQ.

Các vấn đề còn mở cần trao đổi khi làm các bước sau:

1. CQ3 sẽ chỉ ghi nhận hồ sơ hiệu chuẩn hay cần kiểm tra hiệu lực? Nếu cần kiểm tra, phải lấy quy tắc và thời hạn từ đâu?
2. Với CQ5, EndTime được hiểu là thời điểm kết thúc hay khoảng thời gian áp điện áp trong metadata nguồn? Bộ cá thể thiếu tham số là do ví dụ rút gọn hay thiếu dữ liệu?
3. Có cần phân biệt trạng thái “chưa có dữ liệu” với “có dữ liệu nhưng không đáp ứng” trong tiêu chí đánh giá mở rộng? Đây là đề xuất, chưa phải quy tắc đã được duyệt.
4. Nếu sau này cần phân loại cell/module/pack, phần kế thừa ontology domain sẽ bổ sung CQ6 như thế nào? T02 chỉ ghi ranh giới, chưa bắt đầu mapping BattINFO hoặc mở rộng scope.

**Bước tiếp theo — T03:** lần theo một phép thử trong TTL để giải thích phương pháp → chuẩn bị/hiệu chuẩn → đo → mẫu, thiết bị và môi trường → đầu ra. Mỗi cạnh trong sơ đồ phải có triple hoặc được đánh dấu chỉ tồn tại ở schema, không tự bổ sung bước hiệu chuẩn còn thiếu vào cá thể.

**Đoạn ngắn có thể dùng trong báo cáo tuần:**

> Em đã đọc và lập bảng 11 câu hỏi năng lực của BTO từ Bảng 1 trong bài báo, kèm diễn giải tiếng Việt, dữ liệu cần thiết và các lớp, quan hệ liên quan. Theo bài, 8 câu nằm trong phạm vi và 3 câu ngoài phạm vi; CQ1 và CQ10 chỉ được bao phủ một phần các nội dung được hỏi. Em cũng đối chiếu sơ bộ với các tệp TTL và nhận thấy có những khái niệm trong schema nhưng phần cá thể chưa cung cấp đủ dữ liệu, như quá trình hiệu chuẩn, một số tham số đo và độ chính xác. Công việc tiếp theo là giải thích một phép thử qua các quan hệ cụ thể để hiểu cách BTO liên kết mẫu, thiết bị, môi trường và dữ liệu đầu ra.

## Ngày 07/10/2026 — T03: Lần theo một phép thử trong BTO

**Trạng thái:** hoàn thành việc giải thích chuỗi cá thể và đối chiếu với schema. Đây là kiểm tra biểu diễn của use case trong TTL; chưa xác nhận việc thực hiện thí nghiệm, chất lượng mẫu hoặc tái lập toàn bộ bài báo.

### 1. Nguồn, phạm vi và cách đọc

Use case: phép thử cao áp separator được bài mô tả ở Mục 6.1. Đối chiếu Hình 1–2 trang 5, Hình 3–4 trang 7 và phần mô tả Mục 5.1 trang 6, 8 của [PDF BTO](../../Battery%20testing%20ontology.pdf).

Tệp nguồn được đọc trực tiếp:

- **A — cá thể:** [battery-testing-ontology-individuals.ttl](../../external/bto/battery-testing-ontology-individuals.ttl).
- **B — schema và cá thể:** [battery-testing-ontology-schema-and-individuals.ttl](../../external/bto/battery-testing-ontology-schema-and-individuals.ttl).

Commit vẫn là `c4bcc82580861e18d08a6e3bebe893caf4c8c314`; kho upstream sạch và 52 hash nguồn vẫn khớp manifest T01. SHA-256 PDF vẫn khớp mốc T02. T03 chỉ parse A/B để đọc và kiểm tra triple, không sửa dữ liệu, không nạp imports hoặc chạy thêm suy luận.

Các prefix giữ nguyên nhánh A/B đã ghi ở T02. Lưu ý tên cá thể là **BatteryCharacterisationMethod1** (chữ s), còn tên lớp là **BatteryCharacterizationMethod** (chữ z). Không chuẩn hóa lại tên khi truy vết IRI.

| Loại thành phần | Ví dụ trong nguồn | Cách hiểu |
|---|---|---|
| Lớp | `bto:BatteryMeasurementProcess` | Khái niệm quá trình đo; B khai báo đây là `owl:Class` |
| Cá thể | `bto:BatteryMeasurementProcess1` | Quá trình đo cụ thể được khai báo thuộc lớp trên |
| Quan hệ RDF | `emmo:hasOutput` | Predicate nối quá trình đo với dữ liệu đầu ra |
| Đối tượng đặc trưng | `bto:BatterySampleHeight1` | Một cá thể đặc trưng của mẫu, thuộc lớp `emmo:Height` |
| Literal | `"23"`, `"μm"` | Giá trị dạng chuỗi; khác với IRI của mẫu, đặc trưng hoặc đơn vị |
| Literal có datatype | `"0.0001"^^xsd:decimal` | Giá trị số thập phân, nhưng vẫn cần biết đơn vị và ngữ nghĩa |

Trong đoạn Turtle, `a` là cách viết ngắn của `rdf:type`; dấu `;` giữ nguyên subject cho predicate tiếp theo. Nêu một predicate được dùng trong A/B chưa chứng minh toàn bộ định nghĩa OWL của predicate từ ontology phụ thuộc đã được nạp.

### 2. Sơ đồ chuỗi cá thể đã có

**Tất cả 11 nút dưới đây là cá thể và cả 12 mũi tên là triple asserted có trong A và B.** Tên nút được rút gọn để dễ đọc; IRI đầy đủ theo prefix nằm ở bảng sau. Nhãn E01–E12 dẫn tới các triple ngay dưới sơ đồ. Sơ đồ không bổ sung một cá thể hiệu chuẩn hoặc một dataset IRI chưa có trong nguồn.

```mermaid
flowchart TD
    M["M: Phương pháp thử"] -->|"E01: emmo:hasTask"| P["P: Chuẩn bị mẫu"]
    M -->|"E02: emmo:hasTask"| Q["Q: Quá trình đo"]
    P -->|"E03: emmo:hasNext"| Q
    P -->|"E04: emmo:hasTemporaryParticipant"| S["S: Mẫu"]
    P -->|"E05: emmo:hasTemporaryParticipant"| F["F: Đồ gá"]
    Q -->|"E06: emmo:hasTemporaryParticipant"| S
    Q -->|"E07: emmo:hasTemporaryParticipant"| H["H: Thiết bị"]
    Q -->|"E08: chameo:hasCharacterisationEnvironment"| E["E: Môi trường"]
    Q -->|"E09: chameo:hasMeasurementParameter"| T["T: Thời gian lấy mẫu"]
    Q -->|"E10: emmo:hasOutput"| I["I: Dữ liệu dòng điện"]
    Q -->|"E11: emmo:hasOutput"| V["V: Dữ liệu điện áp"]
    Q -->|"E12: emmo:hasOutput"| D["D: Dữ liệu thời gian"]
```

| Nút | Cá thể | Lớp được khai báo trong A/B |
|---|---|---|
| M | `bto:BatteryCharacterisationMethod1` | `bto:BatteryCharacterizationMethod` |
| P | `bto:BatterySamplePreparation1` | `bto:BatterySamplePreparation` |
| Q | `bto:BatteryMeasurementProcess1` | `bto:BatteryMeasurementProcess` |
| S | `bto:BatterySample1` | `bto:BatterySample` |
| F | `bto:Fixture1` | `bto:Fixture` |
| H | `bto:BatteryCharacterizationHardware1` | `bto:BatteryCharacterizationHardware` |
| E | `bto:Ambient1` | `bto:BatteryCharacterizationEnvironment` |
| T | `bto:SamplingTime1` | `bto:SamplingTime` |
| I | `bto:CurrentData1` | `bto:CurrentData` |
| V | `bto:VoltageData1` | `bto:VoltageData` |
| D | `bto:TimeData1` | `bto:TimeData` |

Các triple làm bằng chứng cho 12 mũi tên, giữ đúng hướng subject → predicate → object:

```turtle
# E01
bto:BatteryCharacterisationMethod1 emmo:hasTask bto:BatterySamplePreparation1 .
# E02
bto:BatteryCharacterisationMethod1 emmo:hasTask bto:BatteryMeasurementProcess1 .
# E03
bto:BatterySamplePreparation1 emmo:hasNext bto:BatteryMeasurementProcess1 .
# E04
bto:BatterySamplePreparation1 emmo:hasTemporaryParticipant bto:BatterySample1 .
# E05
bto:BatterySamplePreparation1 emmo:hasTemporaryParticipant bto:Fixture1 .
# E06
bto:BatteryMeasurementProcess1 emmo:hasTemporaryParticipant bto:BatterySample1 .
# E07
bto:BatteryMeasurementProcess1 emmo:hasTemporaryParticipant bto:BatteryCharacterizationHardware1 .
# E08
bto:BatteryMeasurementProcess1 chameo:hasCharacterisationEnvironment bto:Ambient1 .
# E09
bto:BatteryMeasurementProcess1 chameo:hasMeasurementParameter bto:SamplingTime1 .
# E10
bto:BatteryMeasurementProcess1 emmo:hasOutput bto:CurrentData1 .
# E11
bto:BatteryMeasurementProcess1 emmo:hasOutput bto:VoltageData1 .
# E12
bto:BatteryMeasurementProcess1 emmo:hasOutput bto:TimeData1 .
```

**Cách kể lại chuỗi này:** phương pháp thử gồm bước chuẩn bị và bước đo. Bước chuẩn bị có mẫu và đồ gá tham gia, đồng thời khai báo bước đo theo sau. Khi đo, mẫu và thiết bị cùng tham gia; quá trình đo liên kết với môi trường, một tham số thời gian lấy mẫu và ba loại đầu ra. `hasTask` cho biết các bước thuộc phương pháp; thứ tự ở ví dụ này được thể hiện bằng cạnh `hasNext`, không phải bằng thứ tự dòng trong file TTL.

### 3. Đi sâu vào đồ gá, mẫu, thiết bị, môi trường và đầu ra

Các triple trong khối sau đều có trong A và B; chúng giải thích những nút rút gọn trong sơ đồ:

```turtle
# Đồ gá và thành phần — CQ7
bto:Fixture1 emmo:hasProperPart bto:AlligatorClamps1, bto:HipotCable1 .
bto:AlligatorClamps1 a bto:AlligatorClamps .
bto:HipotCable1 a bto:HipotCable .

# Độ dày của mẫu theo use case separator — CQ8
bto:BatterySample1 emmo:hasProperty bto:BatterySampleHeight1 .
bto:BatterySampleHeight1 a emmo:Height ;
    emmo:hasNumericalValue "23" ;
    emmo:hasMeasurementUnit bto:MeasurementUnit2 .
bto:MeasurementUnit2 a emmo:LengthUnit ; emmo:hasStringValue "μm" .

# Thông số thiết bị — CQ4
bto:BatteryCharacterizationHardware1
    bto:hasHardwareModel bto:HardwareModel1 ;
    bto:hasCurrentSpecification bto:CurrentSpecification1 ;
    bto:hasVoltageSpecification bto:VoltageSpecification1 ;
    chameo:hasDateOfCalibration "2020-01-25T00:00:00"^^xsd:dateTime .
bto:HardwareModel1 a bto:HardwareModel ; emmo:hasStringValue "B2985A" .
bto:CurrentSpecification1 a bto:CurrentSpecification ; emmo:hasNumericalValue "0.01" .
bto:VoltageSpecification1 a bto:VoltageSpecification ; emmo:hasNumericalValue "1000" .

# Tham số phép đo — CQ5
bto:SamplingTime1 emmo:hasNumericalValue 0.0001 .

# Môi trường — CQ10
bto:Ambient1 chameo:hasCharacterisationEnvironmentProperty
    bto:AmbientTemperature1, bto:AmbientHumidity1, bto:AmbientPressure1, bto:AmbientLight1 .
bto:AmbientTemperature1 a bto:AmbientTemperature ;
    emmo:hasNumericalValue 15 ; emmo:hasReferenceUnit bto:AmbientTemperatureUnit1 .
bto:AmbientTemperatureUnit1 emmo:hasStringValue "C" .
bto:AmbientLight1 a bto:AmbientLight ; emmo:hasStringValue "room light" .

# Tham chiếu dataset của đầu ra — CQ1/CQ2
bto:CurrentData1 chameo:hasDataset "http://www.computationalbiology.it/datasets/" .

# Lab được nối với phương pháp trong bộ cá thể
bto:BatteryCharacterisationMethod1 chameo:hasLab bto:Lab1 .
bto:Lab1 a chameo:Lab .
```

- **Đồ gá:** `Fixture1` có kẹp cá sấu và cáp là thành phần. `BatteryHolder1` cũng được khai báo trong nguồn, nhưng không có cạnh asserted ngoài `rdf:type` nối nó vào chuỗi đang xét; không tự thay `Fixture1` bằng `BatteryHolder1`. B khai báo `Fixture rdfs:subClassOf BatteryHolder`, là thông tin ở schema chứ không phải một cạnh nối hai cá thể.
- **Mẫu:** đặc trưng Height có giá trị chuỗi `"23"` và đơn vị có chuỗi `"μm"`. Bài dùng height/thickness với nghĩa độ dày separator trong use case này. Không diễn giải Height thành độ dày cho mọi loại mẫu; cũng không tự đổi chuỗi thành số.
- **Thiết bị:** có mô hình B2985A, giá trị thông số dòng/áp và ngày hiệu chuẩn. Bài nêu 0,01 fA và 1.000 V, nhưng các triple cá thể nêu trên chưa có cạnh đơn vị tương ứng cho hai thông số; không thêm cạnh để khớp bài. Ngày hiệu chuẩn không thay một hồ sơ quá trình hiệu chuẩn.
- **Tham số đo:** `SamplingTime1` có decimal 0.0001, chưa có cạnh đơn vị trong phần cá thể đã đọc. Giá trị 1000 của VoltageSpecification thuộc thiết bị, không được chuyển sang làm MaxVoltage của lần đo.
- **Môi trường:** quá trình đo nối với Ambient1; Ambient1 nối với bốn đặc trưng. Ánh sáng dùng chuỗi `room light`, không phải một số đo có đơn vị. Các giá trị nhiệt độ/độ ẩm/áp suất còn được giữ như T02, không diễn giải áp suất môi trường thành áp lực đồ gá.
- **Đầu ra:** quá trình đo có ba cá thể CurrentData1/VoltageData1/TimeData1. URL ở `hasDataset` của CurrentData1 là **literal chuỗi**, không phải một dataset node được khai báo bằng IRI. Chưa truy cập URL hoặc kiểm tra nội dung; không dựng thêm bảng time series từ tên các cá thể này.
- **Lab:** có Lab1 nối với phương pháp. Schema có restriction nối quá trình đo với Lab, nhưng cá thể BatteryMeasurementProcess1 chưa có cạnh `hasLab`; hai vị trí gắn thông tin không được tự coi là tương đương.

### 4. Quan hệ có ở schema nhưng chưa hiện đầy đủ trong cá thể

Bảng dưới mô tả đường restriction trong B. Cột schema không phải triple trực tiếp nối một lớp với lớp khác bằng predicate của cá thể, và không phải dữ liệu đo thực tế. Các blank node chứa restriction được xác định bằng `owl:onProperty` và lớp đích; không dùng ID blank node sinh tạm khi parse làm định danh ổn định.

| Mục | Chủ thể restriction trong B | Predicate và lớp đích | Loại restriction | Trạng thái ở cá thể A/B |
|---|---|---|---|---|
| S01 | `bto:BatteryCharacterizationMethod` | `emmo:hasTask` → `bto:CalibrationForBatteryCharacterization` | `owl:someValuesFrom` | Không thấy cá thể được khai báo rõ thuộc lớp hiệu chuẩn; hai task có tên của Method1 là chuẩn bị và đo |
| S02 | `bto:CalibrationForBatteryCharacterization` | `emmo:hasTemporaryParticipant` → `bto:BatteryCharacterizationHardware` | `owl:qualifiedCardinality 1` + `owl:onClass` | Chưa có cá thể hiệu chuẩn có tên để lần theo thiết bị tham gia |
| S03 | `bto:CalibrationForBatteryCharacterization` | `emmo:hasTemporaryParticipant` → `bto:VoltageSource` | `owl:qualifiedCardinality 1` + `owl:onClass` | Không thấy cá thể được khai báo rõ thuộc VoltageSource |
| S04 | `bto:CalibrationForBatteryCharacterization` | `emmo:hasOutput` → `bto:VoltageData` | `owl:someValuesFrom` | VoltageData1 hiện là đầu ra của phép đo; không có cạnh từ một cá thể hiệu chuẩn để chứng minh đây là dữ liệu hiệu chuẩn |
| S05 | `bto:BatterySamplePreparation` | `emmo:hasInput` → `bto:RawBatterySample` | `owl:qualifiedCardinality 1` + `owl:onClass` | Preparation1 không có cạnh hasInput và không thấy cá thể RawBatterySample được khai báo rõ |
| S06 | `bto:BatterySamplePreparation` | `emmo:hasOutput` → `bto:PreparedBatterySample` | `owl:qualifiedCardinality 1` + `owl:onClass` | Preparation1 không có cạnh hasOutput và không thấy cá thể PreparedBatterySample được khai báo rõ |
| S07 | `bto:BatteryMeasurementProcess` | `chameo:hasMeasurementSample` → `bto:BatterySample` | `owl:qualifiedCardinality 1` + `owl:onClass` | Cá thể đo hiện nối với mẫu qua hasTemporaryParticipant; không có cạnh hasMeasurementSample được khai báo rõ |
| S08 | `bto:BatteryMeasurementProcess` | `chameo:hasMeasurementParameter` → `bto:MaxVoltage` | `owl:qualifiedCardinality 1` + `owl:onClass` | Không thấy cá thể MaxVoltage được khai báo rõ |
| S09 | `bto:BatteryMeasurementProcess` | `chameo:hasMeasurementParameter` → `bto:EndTime` | `owl:qualifiedCardinality 1` + `owl:onClass` | Không thấy cá thể EndTime được khai báo rõ |
| S10 | `bto:BatteryMeasurementProcess` | `chameo:hasAccuracy` → `chameo:Accuracy` | `owl:qualifiedCardinality 1` + `owl:onClass` | Không có cạnh hasAccuracy tại cá thể đo, không thấy cá thể Accuracy được khai báo rõ |
| S11 | `bto:BatteryMeasurementProcess` | `chameo:hasLab` → `chameo:Lab` | `owl:qualifiedCardinality 1` + `owl:onClass` | Lab1 tồn tại nhưng được nối với phương pháp; chưa có cạnh tương ứng ở cá thể đo |
| S12 | `bto:BatteryMeasurementProcess` | `chameo:hasOperator` → `chameo:Operator` | `owl:qualifiedCardinality 1` + `owl:onClass` | Không có cạnh hasOperator tại cá thể đo, không thấy cá thể Operator được khai báo rõ |

Ví dụ restriction S01 trong B có dạng sau; khác với một triple khẳng định rằng Method1 có một task hiệu chuẩn cụ thể:

```turtle
bto:BatteryCharacterizationMethod rdfs:subClassOf [
    a owl:Restriction ;
    owl:onProperty emmo:hasTask ;
    owl:someValuesFrom bto:CalibrationForBatteryCharacterization
] .
```

Restriction thể hiện yêu cầu tồn tại ở mức ngữ nghĩa OWL, nhưng không cung cấp tên cá thể, ngày hiệu chuẩn hay giá trị thực tế. T03 chưa thực hiện suy luận OWL để đánh giá các hệ quả/nhất quán của những khai báo này. Không thấy dữ liệu asserted chưa đủ để kết luận thí nghiệm bỏ qua hiệu chuẩn hoặc ontology không nhất quán; cũng chưa phải một kết quả SHACL validation.

Hình 1 của bài mô tả hiệu chuẩn và chuẩn bị trước phép đo. Chuỗi cá thể hiện có chỉ cho thấy rõ cạnh chuẩn bị → đo, chưa có cạnh hiệu chuẩn → đo từ một cá thể hiệu chuẩn. Không điền bước còn thiếu bằng một tên tự tạo.

Một sai khác cần giữ lại cho bước phiên bản: Hình 4/Mục 5.1.4 dùng quan hệ tương đương với `battery:BatteryMeasurement`, còn B hiện khai báo `rdfs:subClassOf domain-battery:BatteryMeasurement`, không có triple `owl:equivalentClass` tương ứng tại lớp này. T03 ghi nhận sai khác; chưa thay tiên đề hoặc kết luận phiên bản nào đúng. Chuyển việc đối chiếu phiên bản sang T05.

### 5. Kiểm tra đầu ra và kết luận

- Đã kiểm tra 11 khai báo kiểu của các nút và 12 triple của mũi tên trong sơ đồ đều có trong A và B.
- Các khối Turtle minh họa cá thể được kiểm tra với nguồn, giữ nguyên loại term và datatype; bảng S01–S12 đối chiếu đúng restriction trong B.
- Các chỗ thiếu cạnh/cá thể được kiểm tra trên graph asserted A/B, không suy rộng thành thiếu trong mọi phiên bản hoặc không tồn tại ngoài thực tế.
- Không sửa upstream, ba query baseline, kết quả T01, CQ register hoặc imports để bổ sung những bước còn thiếu.

T03 đạt tiêu chí giải thích từng nút, liên kết bằng triple hoặc nguồn và phân biệt lớp, cá thể, predicate, literal. Chuỗi này mô tả được một phần use case thử nghiệm, nhưng chưa có đầy đủ hồ sơ hiệu chuẩn, trạng thái raw/prepared, tham số đo và liên kết dữ liệu đầu ra.

**Bước tiếp theo — T04:** đọc từng dòng kết quả kỳ vọng trong Hình 9–11 từ PDF, ghi phần nhìn thấy và phần không quan sát được. Không lấy kết quả chạy hiện tại làm expected.

**Đoạn ngắn có thể dùng trong báo cáo tuần:**

> Em đã lần theo một phép thử cao áp separator trong bộ cá thể BTO và dựng sơ đồ từ các triple có thật. Chuỗi mô tả phương pháp gồm bước chuẩn bị và bước đo, liên kết với mẫu, đồ gá, thiết bị, môi trường, tham số lấy mẫu và ba loại dữ liệu đầu ra. Em đã đối chiếu 11 nút và 12 liên kết với hai tệp nguồn, đồng thời ghi riêng các quan hệ có ở schema nhưng chưa được khai báo đầy đủ trong cá thể, như hiệu chuẩn, mẫu trước/sau chuẩn bị và một số tham số đo. Công việc tiếp theo là lập bảng kết quả kỳ vọng từ các hình trong bài để phục vụ đối chiếu truy vấn.

## T04 — Expected độc lập từ Hình 9–11 (07/10/2026)

### 1. Đầu vào và cách đọc

Đã đọc trực tiếp ảnh gốc nhúng trong [PDF BTO](../../Battery%20testing%20ontology.pdf), Hình 9 trang 11 và Hình 10–11 trang 12. Dùng ảnh nguyên kích thước để đọc query, tên cột và từng ô kết quả; không lấy JSON/CSV đã chạy làm expected. Hash PDF và hash ba ảnh nhúng được lưu để truy nguyên nguồn.

**Đầu ra duy nhất chứa toàn bộ bảng expected:** [paper_expected.json](paper_expected.json). Ghi chép này chỉ giải thích cách đọc và sai khác; không duy trì thêm một bản bảng kết quả đầy đủ.

| Nguồn | Trang PDF | Số dòng trong ảnh | Số cột | Ô trống nhìn thấy |
|---|---:|---:|---:|---:|
| Hình 9 — môi trường | 11 | 3 | 3 | 0 |
| Hình 10 — thuộc tính mẫu và các thuộc tính khác do query rộng | 12 | 8 | 4 | 4 |
| Hình 11 — thiết bị | 12 | 6 | 4 | 2 |

Tổng: **17 dòng, 65 ô**, gồm **6 ô trống**, **1 tên tài nguyên bị cắt** và **1 ô đơn vị có codepoint Unicode chưa xác định**. Mỗi dòng mang `source_row`, thuộc một hình và trang cụ thể; mỗi ô có `display_text` và trạng thái quan sát. Caption ba hình ghi Stardog 7+ với reasoning mức SL; đây là bối cảnh của bài, chưa phải cấu hình đã chạy ở máy cục bộ.

### 2. Ranh giới thông tin có thể đọc được

- Giữ dấu ngoặc kép đúng cách hiển thị. Hình 9 hiện 65/15/102 không có ngoặc kép; Hình 10/11 có nhiều số nằm trong ngoặc kép. Không suy ra datatype từ khác biệt trình bày này.
- Ảnh không hiện khai báo PREFIX, datatype hoặc language tag. Namespace trong `.rq` được lưu riêng như thông tin hỗ trợ chạy/parser, không dùng để khẳng định full IRI của expected từ ảnh.
- Ô trống trong `unitName`, hoặc `p`/`value` tại dòng ngày hiệu chuẩn, không được tự chuyển thành RDF null, 0 hay kết luận chắc chắn unbound.
- Hình 11 hiển thị `bto:VoltageSpecificatio...`. Giữ đúng tên bị cắt; không mở rộng thành tên đầy đủ từ Turtle hay output cục bộ.
- Đơn vị micro ở Hình 10 được chép là `"μm"`, nhưng ảnh raster không đủ phân biệt chắc chắn `μ` (U+03BC) với `µ` (U+00B5). Chưa dùng codepoint này làm tiêu chí exact lexical match.
- Giá trị `"1000"` ở Hình 10 không có đơn vị trong cột; không tự thêm V từ văn xuôi. Ngày hiệu chuẩn cũng chưa có datatype/timezone quan sát được.

### 3. Đối chiếu query trong ảnh với bản cục bộ

Ba tệp `.rq` hiện hành **được giữ nguyên**; hash được lưu trong `query_audit`. Đây là kiểm tra độ trung thành của bản chép, không phải sửa baseline để đạt số dòng mong muốn.

| Hình | Sai khác quan sát được | Kết luận giới hạn |
|---|---|---|
| 9 | Ảnh không cho thấy dấu chấm sau triple `?unit emmo:hasStringValue ?unitName` ở dòng 6; `.rq` có dấu chấm | Bản chép phần nhìn thấy, sau khi thêm PREFIX cục bộ, không qua parser RDFLib. Chưa xác minh query nguyên bản tác giả dùng hoặc hành vi Stardog |
| 10 | Ảnh không có dấu chấm cuối triple cuối OPTIONAL và có dấu chấm sau `}` của OPTIONAL; `.rq` đặt dấu chấm cuối triple và bỏ dấu chấm sau nhóm | Cả hai bản qua parser RDFLib; không thấy thay đổi graph pattern |
| 11 | Ảnh có `SELECT DISTINCT`, lặp `?hardwareSpecs` hai lần và có `ORDER BY ASC(?hardwareSpecs)`; `.rq` không DISTINCT, chỉ chiếu biến này một lần và không ORDER BY | Có sai khác cần quản lý phiên bản query; chưa được coi query hiện hành là bản chép đầy đủ của ảnh |

Hình 11 có năm vị trí biến trong SELECT nhưng bảng chỉ hiển thị bốn cột. Expected giữ bốn cột thực sự nhìn thấy và lưu nguyên phần SELECT đọc từ ảnh; không âm thầm xóa biến lặp trong bản chép.

Đã kiểm tra cú pháp bằng `rdflib.plugins.sparql.parser.parseQuery`, phiên bản ghi trong JSON: bản chép ảnh Hình 10/11 và ba query cục bộ parse được; bản chép ảnh Hình 9 báo lỗi tại triple tiếp theo. **Chỉ kiểm tra parse, không thực thi query, không kiểm chứng tương đương với Stardog SL.**

`DISTINCT` có thể loại binding trùng hoàn toàn, nhưng không tự gộp hai literal khác language tag. `ORDER BY` thay đổi thứ tự, tự nó không loại dòng. Vì vậy chưa quy sai khác 7/6 dòng của baseline Hình 11 cho việc thiếu DISTINCT. Cần đối chiếu đầy đủ RDF term, phiên bản dữ liệu/imports và query ở T09.

### 4. Kiểm tra và kết luận T04

- JSON đọc lại được, đủ ba hình, đúng cột và số dòng; mọi ô có nội dung/trạng thái, ô trống được đánh dấu chưa xác định binding.
- Hash PDF và ba ảnh nhúng khớp nguồn; hash ba `.rq` khớp trước T04.
- Bảng expected không sinh từ runtime output; không sửa query, upstream hoặc các kết quả baseline đã lưu.
- T04 hoàn thành theo tiêu chí có expected độc lập, truy nguyên được và phân biệt phần quan sát/chưa biết. **Chưa xác nhận tái lập đầy đủ BTO hoặc đạt exact RDF-term match.**

**Bước tiếp theo — T05:** lập ma trận phiên bản, ontology/version IRI, namespace và imports từ inventory hiện có. Giữ sai khác query vào gap log; việc tạo query chạy mới và so binding thuộc bước điều tra sau, không ghi đè baseline.

**Đoạn ngắn có thể dùng trong báo cáo tuần:**

> Em đã đọc trực tiếp Hình 9–11 của bài BTO và lập bộ kết quả kỳ vọng gồm 17 dòng, tách biệt với kết quả chạy cục bộ. Em giữ nguyên các ô trống, tên tài nguyên bị cắt và ghi rõ những thông tin ảnh không thể hiện như datatype, language tag và IRI đầy đủ. Khi đối chiếu truy vấn, em phát hiện bản cục bộ của Hình 11 chưa giữ đủ DISTINCT, ORDER BY và biến lặp trong SELECT; đồng thời ghi nhận khác biệt dấu phân cách ở Hình 9–10. Bước tiếp theo là kiểm kê phiên bản và imports trước khi điều tra nguyên nhân sai khác từng binding.

## T05 — Ma trận phiên bản và kiểm kê imports (08/10/2026)

### 1. Mục đích, bằng chứng và giới hạn

Xác định phiên bản thực sự có trong các tệp đã dùng, thay vì chọn theo tên tệp hoặc README. Dùng [inventory hiện có](results/source_inventory.json), [manifest môi trường](results/environment.json), [tổng hợp cấu hình đã chạy](results/query_summary.json), [smoke.py](smoke.py) và [README upstream](../../external/bto/README.md). Không tải ontology mới, nạp imports hoặc chạy lại 15 truy vấn trong T05.

Đã kiểm tra lại commit `c4bcc82580861e18d08a6e3bebe893caf4c8c314`, checkout upstream sạch. Parse lại **52/52 TTL** trong inventory: hash, số triple, ontology/version IRI, imports và danh sách ứng viên khớp inventory. Kết quả này xác nhận danh mục cục bộ, không xác nhận import closure đã được nạp hay phiên bản đúng với cơ sở dữ liệu tác giả dùng.

Inventory gộp ontology IRI và version IRI vào trường `ontology_ids`. Trong ma trận dưới đây, hai loại IRI được tách riêng bằng cách đọc `rdf:type owl:Ontology` và `owl:versionIRI` từ nguồn.

### 2. README và phiên bản khai báo trong TTL

README upstream ghi tương thích **EMMO 1.0.0-beta5 / CHAMEO 1.0.0-beta3**. Đây là phát biểu của README, không phải chứng nhận tất cả tệp trong checkout thuộc hai phiên bản này.

Các tệp BTO có khai báo ontology dưới đây dùng chung ontology IRI **`http://w3id.org/emmo-bto/bto`**. Prefix BTO ở A/B/C đều là `http://w3id.org/emmo-bto/bto#`; prefix EMMO đều là `https://w3id.org/emmo#`. Prefix ổn định không đủ để khóa phiên bản.

Quy ước namespace CHAMEO: **cũ** = `http://w3id.org/emmo-chameo/chameo#`; **mới** = `https://w3id.org/emmo/domain/characterisation-methodology/chameo#`.

| Ký hiệu/tệp, tương đối với `external/bto` | Triple asserted | Ontology IRI | Version IRI | `versionInfo` | CHAMEO | Vai trò trong lần chạy |
|---|---:|---|---|---|---|---|
| A — `battery-testing-ontology-individuals.ttl` | 138 | Không khai báo | Không khai báo | Không khai báo | Cũ | Cá thể riêng; đồng thời được ghép với C |
| B — `battery-testing-ontology-schema-and-individuals.ttl` | 752 | IRI BTO nêu trên | `http://w3id.org/emmo-bto/1.0.0-beta1/bto` | `1.0.0` | Cũ | Đầu vào `paper_era_combined` |
| C — `battery-testing-ontology.ttl` | 654 | IRI BTO nêu trên | `http://w3id.org/emmo-bto/1.0.2/bto` | `1.0.0` | Mới | Ghép A, tạo `current_root_plus_individuals` |
| D — `bto_renamed.ttl` | 674 | IRI BTO nêu trên | `http://w3id.org/emmo-bto/1.0.0-beta1/bto` | `1.0.0` | Mới | Có trong inventory, không dùng trong baseline |
| E — `ontologies/bto.ttl` | 664 | IRI BTO nêu trên | `http://w3id.org/emmo-bto/1.0.2/bto` | `1.0.0` | Mới | Có trong inventory, không dùng trong baseline |

**Điểm cần giữ lại:** B, C, D và E cùng ghi `versionInfo = "1.0.0"`, nhưng version IRI không giống nhau. B/D cùng version IRI mà CHAMEO namespace và số triple khác; C/E cùng version IRI mà số triple khác. Không tự sửa metadata hoặc coi các tệp này thay thế cho nhau. A không khai báo version không có nghĩa A thuộc phiên bản C.

### 3. Phiên bản thực sự dùng trong năm cấu hình

| Tên dataset trong manifest | Tệp thực sự nạp | Chế độ đã chạy | Triple trước/sau RDFS đã lưu | Hình 9/10/11 đã lưu |
|---|---|---|---|---|
| `individuals_only` | A | asserted | 138 | 3/3/1 |
| `paper_era_combined` | B | asserted; RDFS local only | 752 / 1.579 | 3/3/1; 3/9/7 |
| `current_root_plus_individuals` | C + A | asserted; RDFS local only | 792 / 1.622 | 3/3/1; 3/9/1 |

Các con số trên được đọc từ lần chạy đã lưu ngày 07/10, không phải thực nghiệm mới ngày 08/10. Script chỉ nạp các tệp chỉ định; **không nạp `ontologies/chameo.ttl`, các module EMMO hoặc imports một cách tự động**. 52 tệp parse được không có nghĩa cả 52 tệp tham gia suy luận. Nhãn `paper_era_combined` là tên cấu hình cục bộ; chưa chứng minh B là đúng snapshot dùng để chụp hình bài báo.

Ví dụ có thể truy nguyên về nguồn:

```turtle
# B: CHAMEO namespace cũ
bto:hasBatteryCharacterizationHardwareSpecification rdfs:subPropertyOf
    <http://w3id.org/emmo-chameo/chameo#hasHardwareSpecification> .

# C: CHAMEO namespace mới
bto:hasBatteryCharacterizationHardwareSpecification rdfs:subPropertyOf
    <https://w3id.org/emmo/domain/characterisation-methodology/chameo#hasHardwareSpecification> .
```

Query Hình 11 cục bộ lọc theo IRI CHAMEO cũ. Hai IRI nêu trên khác nhau; cùng tên `hasHardwareSpecification` không làm chúng tự tương đương. Đây là bằng chứng cấu trúc cho việc C+A không đồng bộ với query cũ, nhưng chưa phải lời giải đầy đủ cho mọi binding/sai khác số dòng.

### 4. Imports trực tiếp của B và C

“Có ứng viên” dưới đây chỉ có nghĩa import IRI khớp chính xác ontology IRI hoặc version IRI được khai báo trong một tệp cục bộ. Không phải xác nhận phụ thuộc đó đã nạp, đủ closure hoặc tương thích với snapshot của bài. Không tự chuẩn hóa http/https, đổi đường dẫn hoặc lấy tệp theo tên gần giống.

**B: 6 imports trực tiếp; 1 có ứng viên duy nhất, 5 thiếu ứng viên đúng IRI.**

| Import IRI nguyên văn | Ứng viên tương đối với `external/bto` | Trạng thái |
|---|---|---|
| `http://w3id.org/emmo-chameo/chameo` | Không có | Thiếu |
| `https://w3id.org/emmo/1.0.0-beta5/multiperspective/symbolic` | Không có | Thiếu |
| `https://w3id.org/emmo/domain/battery/battery` | `ontologies/battery.ttl` | Duy nhất |
| `https://w3id.org/emmo/domain/battery/batteryquantities` | Không có | Thiếu |
| `https://w3id.org/emmo/domain/electrochemistry/electrochemicalquantities` | Không có | Thiếu |
| `https://w3id.org/emmo/domain/electrochemistry/electrochemistry` | Không có | Thiếu |

**C: 6 imports trực tiếp; 5 có ứng viên duy nhất, 1 thiếu ứng viên đúng IRI.**

| Import IRI nguyên văn | Ứng viên tương đối với `external/bto` | Trạng thái |
|---|---|---|
| `https://w3id.org/emmo/1.0.2/reference/symbolic` | `ontologies/symbolic.ttl` | Duy nhất |
| `https://w3id.org/emmo/domain/battery/battery` | `ontologies/battery.ttl` | Duy nhất |
| `https://w3id.org/emmo/domain/battery/reference/battery-quantities` | `ontologies/battery-quantities.ttl` | Duy nhất |
| `https://w3id.org/emmo/domain/characterisation-methodology/chameo` | `ontologies/chameo.ttl` | Duy nhất |
| `https://w3id.org/emmo/domain/electrochemistry/electrochemistry` | Không có | Thiếu |
| `https://w3id.org/emmo/domain/electrochemistry/reference/electrochemistry-quantities` | `ontologies/electrochemistry-quantities.ttl` | Duy nhất |

B có ứng viên `battery.ttl`, nhưng tệp này khai báo phiên bản 0.18.6; import theo ontology IRI không khóa một phiên bản lịch sử cụ thể. Vì vậy “1/6 có ứng viên” không có nghĩa “1/6 tương thích với bài gốc”. D có 2/6 imports trực tiếp có ứng viên, 4/6 thiếu; D không khắc phục được toàn bộ phụ thuộc của B chỉ bằng việc đổi namespace CHAMEO.

### 5. Phiên bản các ứng viên và các gaps phía sau

| Tệp ứng viên | Ontology IRI khai báo | Version IRI khai báo | Nhận xét |
|---|---|---|---|
| `ontologies/symbolic.ttl` | `https://w3id.org/emmo/reference/symbolic` | `https://w3id.org/emmo/1.0.2/reference/symbolic` | EMMO 1.0.2, không phải symbolic beta5. |
| `ontologies/chameo.ttl` | `https://w3id.org/emmo/domain/characterisation-methodology/chameo` | `https://w3id.org/emmo/domain/characterisation-methodology/1.0.0/chameo` | CHAMEO 1.0.0, không phải beta3; namespace mới. |
| `ontologies/battery.ttl` | `https://w3id.org/emmo/domain/battery/battery` | `https://w3id.org/emmo/domain/battery/0.18.6/battery` | Battery 0.18.6; import không version của B/C chưa chứng minh tương thích lịch sử. |
| `ontologies/battery-quantities.ttl` | `https://w3id.org/emmo/domain/battery/reference/battery-quantities` | `https://w3id.org/emmo/domain/battery/0.18.6/reference/battery-quantities` | Đường ontology IRI mới; không khớp batteryquantities cũ. |
| `ontologies/electrochemistry-quantities.ttl` | `https://w3id.org/emmo/domain/electrochemistry/reference/electrochemistry-quantities` | `https://w3id.org/emmo/domain/electrochemistry/0.31.1/reference/electrochemistry-quantities` | Electrochemistry 0.31.1; không khớp electrochemicalquantities cũ. |
| `ontologies/electrochemistry.ttl` | `https://w3id.org/emmo/domain/electrochemistry` | `https://w3id.org/emmo/domain/electrochemistry/0.31.1/electrochemistry` | ID không có hậu tố /electrochemistry; không khớp import nguyên văn của B/C. |

Đã thấy một gap nằm sau import trực tiếp: C → `ontologies/chameo.ttl` → `ontologies/mereocausality.ttl` → **`https://w3id.org/emmo/1.0.2/contributors`**, IRI cuối không có ứng viên trong inventory. Có 5/6 ứng viên trực tiếp cho C vẫn chưa đủ để kết luận import closure hoàn chỉnh. T05 chỉ ghi chuỗi có bằng chứng trong inventory; việc chọn, nạp và kiểm tra closure đệ quy thuộc T08.

Trên toàn bộ 52 tệp, catalog hiện có **9 import IRI phân biệt không có ứng viên**. Năm IRI thiếu trực tiếp của B đã có trong bảng; thêm contributors nêu trên và ba IRI ở các tệp chưa dùng trong baseline:

| Import IRI ngoài ba đầu vào baseline | Tệp khai báo | Trạng thái |
|---|---|---|
| `https://w3id.org/emmo-bto/bto` | Hai tệp `emmo-chameo-battery-chemicalsubstance-electrochemistry-bto.ttl` ở root/ontologies | Không khớp BTO ontology IRI dùng http; không tự đổi scheme |
| `https://w3id.org/emmo/domain/manufacturing/0.1.0-beta/modules/manufacturing-equipment` | `ontologies/electrochemistry-manufacturing.ttl` | Không có ứng viên đúng IRI |
| `https://w3id.org/emmo/domain/manufacturing/0.1.0-beta/modules/manufacturing-processes` | `ontologies/electrochemistry-manufacturing.ttl` | Không có ứng viên đúng IRI |

Ba IRI này được ghi để phân loại catalog; không kết luận chúng đều là phụ thuộc cần nạp cho baseline B. “Thiếu” ở đây là thiếu ứng viên trong 52 tệp, không phải xác nhận IRI không tồn tại trên Internet.

### 6. Các IRI có nhiều ứng viên

Toàn catalog có **5 IRI** được khai báo ở nhiều tệp. Đây là nhập nhằng khi chọn tệp, không tự suy ra lỗi logic OWL hoặc xung đột khi chưa nạp. Không có import trực tiếp nào của B/C có nhiều ứng viên trong catalog hiện tại.

| IRI được tra cứu | Các tệp ứng viên tương đối với `external/bto` |
|---|---|
| `http://w3id.org/emmo-bto/1.0.0-beta1/bto` | `battery-testing-ontology-schema-and-individuals.ttl`; `bto_renamed.ttl` |
| `http://w3id.org/emmo-bto/1.0.2/bto` | `battery-testing-ontology.ttl`; `ontologies/bto.ttl` |
| `http://w3id.org/emmo-bto/bto` | `battery-testing-ontology-schema-and-individuals.ttl`; `battery-testing-ontology.ttl`; `bto_renamed.ttl`; `ontologies/bto.ttl` |
| `https://w3id.org/emmo/application/batcat/1.0.0/ecb` | `emmo-chameo-battery-chemicalsubstance-electrochemistry-bto.ttl`; `ontologies/emmo-chameo-battery-chemicalsubstance-electrochemistry-bto.ttl` |
| `https://w3id.org/emmo/application/batcat/ecb` | `emmo-chameo-battery-chemicalsubstance-electrochemistry-bto.ttl`; `ontologies/ecb-inferred.ttl`; `ontologies/emmo-chameo-battery-chemicalsubstance-electrochemistry-bto.ttl` |

B/D và C/E khác số triple nên không phải graph giống nhau. Hai tệp ECB nguồn ở root và ontologies đều có 32 triple và cùng ontology/version IRI, nhưng khác SHA-256 và kiểm tra RDF graph isomorphism trả **False**. Tệp `ecb-inferred.ttl` có 60.965 triple, không khai báo version IRI tại ontology ECB và có nhiều giá trị versionInfo tại đó; chưa xác minh quy trình tạo inferred graph. Không lấy graph này làm bản thay thế mặc định hoặc gộp mọi ứng viên cùng ID.

### 7. Kết luận làm việc và bước tiếp theo

- **B được giữ làm đầu vào đối chiếu hiện hành** với ảnh Hình 9–11 vì schema/cá thể/query dùng namespace CHAMEO cũ. Đây là lựa chọn phục vụ điều tra, chưa phải xác nhận đúng snapshot tác giả và chưa đạt tái lập đầy đủ.
- **C+A được giữ như cấu hình khác phiên bản để phân tích gap**, chưa dùng làm cấu hình chấp nhận tái lập. Không ghi đè A, đổi namespace hàng loạt hoặc thêm equivalence để ép kết quả khớp.
- **D/E và ECB chỉ là ứng viên cần phân biệt**, chưa tham gia baseline. Khóa tệp bằng đường dẫn + SHA-256 + commit + ontology/version IRI; chỉ versionInfo hoặc tên tệp là không đủ.
- T08 cần giải quyết 5 imports trực tiếp thiếu của B, xác minh ứng viên Battery đúng phiên bản và đi tiếp qua phụ thuộc đệ quy. Nếu không lấy được phụ thuộc phù hợp, ghi giới hạn của baseline chỉ dùng graph cục bộ; không thay bằng ontology mới mà giữ nhãn tái lập bài gốc.
- Sai khác query của T04 vẫn mở. T09 cần dùng query có phiên bản riêng nếu chỉnh, so RDF bindings và không gộp literal khác language tag chỉ để đạt 3/8/6 dòng.

**T05 hoàn thành:** đã phân biệt README, metadata TTL và tệp thực sự dùng trong lần chạy; có ma trận và danh sách thiếu/nhập nhằng truy về inventory. **Import closure, Stardog SL, OWL consistency và tái lập đầy đủ vẫn chưa hoàn thành.**

**Bước tiếp theo theo kế hoạch — T06:** khảo sát nguồn dữ liệu công khai có mục tiêu, chọn nguồn cell và hồ sơ pack/BESS để kiểm tra metadata trước khi tải nhiều dữ liệu; phần giải quyết imports tiếp tục ở T08.

**Đoạn ngắn có thể dùng trong báo cáo tuần:**

> Em đã kiểm kê lại 52 tệp TTL của kho BTO và lập ma trận phiên bản cho các cấu hình đã chạy. Kết quả cho thấy README và các tệp đi kèm chưa đồng nhất về phiên bản EMMO/CHAMEO; một số tệp BTO cùng version IRI nhưng khác namespace hoặc nội dung. Bộ schema/cá thể cũ còn thiếu 5/6 imports trực tiếp đúng IRI trong catalog, còn bộ schema root mới có 5/6 ứng viên nhưng vẫn chưa đủ import closure. Em giữ nguyên baseline, ghi riêng các phụ thuộc thiếu và ứng viên nhập nhằng. Công việc tiếp theo là khảo sát metadata của dữ liệu công khai để xác định phạm vi mở rộng phù hợp.

## T06 — Khảo sát nguồn dữ liệu cell và hồ sơ pack tham chiếu (08/10/2026)

### 1. Phạm vi và đầu ra

Khảo sát có mục tiêu ba nguồn: Oxford Battery Degradation Dataset 1, metadata một study cycling SNL trên Battery Archive và datasheet BYD Battery-Box Premium HVS. Chưa tải toàn bộ dataset, chưa tính dung lượng/SoH, chưa chuyển số đo cell thành pack và chưa thực hiện mapping RDF.

**Bảng nguồn chính:** [data_sources.csv](data_sources.csv), gồm 3 bản ghi và 26 trường: ID, URL/DOI, version, ngày kiểm tra, cấp đối tượng, loại bằng chứng, định dạng, trạng thái truy cập, quyền sử dụng, trường có/chưa kiểm chứng, điều kiện, vai trò, giới hạn và bước kiểm tra tiếp. CSV là danh mục nguồn, không phải ba dataset đã nạp thành công.

**Tài liệu tham chiếu đã lấy được:** [BYD HVS BCU2.0 V1.0](source_documents/BYD_HVS_BCU2_0_V1_0_250328.pdf), 2 trang, 416.245 bytes. Tải nguyên bản từ link trên [Downloads của nhà sản xuất](https://www.bydbatterybox.com/downloads), đọc bảng/chú thích trang 2 và kiểm tra trực quan cả hai trang. SHA-256: `c3de612d4595cab0c43170e315f88dc43589670e08ce84b9337999ba4d16735d`.

### 2. Trạng thái bằng chứng và truy cập

| ID | Cấp đối tượng và vai trò | Đã đọc được | Chưa kiểm chứng |
|---|---|---|---|
| DS01 — Oxford V1 | Phép thử cấp cell; ứng viên ưu tiên có điều kiện | Catalog ORA qua kết quả tìm kiếm được lập chỉ mục; trang nhóm nghiên cứu; mô tả Oxford trên Battery Archive | README gốc và tệp `.mat`; ORA trực tiếp trả HTTP 403 trong lần kiểm tra |
| DS02 — Battery Archive/SNL cycling | Metadata bổ sung về cell và điều kiện phép thử | Trang metadata, study summaries mục SNL và trang chủ | Một Cell ID cụ thể, schema/tệp CSV đầy đủ, licence của study và version/hash tệp |
| DS03 — BYD HVS 5.1, BCU2.0 | Hồ sơ công bố battery stack/pack tham chiếu | PDF gốc, model, bảng thông số, điều kiện footnotes, version qua tên tài liệu và PDF Title | Raw measurement/log của pack hoặc BESS, topology cell nội bộ, serial và cấu hình inverter cụ thể |

Không dùng bản README được sao chép trong kho của bên khác để khẳng định đã đọc README gốc Oxford. Nguồn ORA được lập chỉ mục có ích cho khảo sát sơ bộ, nhưng không thay việc đọc mẫu tệp tại T11. Metadata Oxford trên Battery Archive là mô tả lại cùng dataset; không tính thành một dataset thực nghiệm độc lập thứ hai. DS02 chọn study SNL làm nguồn bổ sung riêng.

### 3. Oxford — có thể dùng cho phép thử nào?

[Trang nhóm Oxford](https://battery-intelligence-lab.github.io/data-and-code/) xác nhận bộ dữ liệu gồm 8 cell pouch Kokam SLPB533459H4, 740 mAh. [Catalog ORA](https://ora.ox.ac.uk/objects/uuid:03ba4b01-cfed-46d3-9b1a-7d4a7bdf6fac) công bố version 1, DOI `10.5287/bodleian:KO2kdmYGg`, các tệp `Readme.txt`, `ExampleDC_C1.mat` và `Oxford_Battery_Degradation_Dataset_1.mat`, licence ODC-ODbL. Đây là thông tin catalog, chưa xác minh licence đầy đủ trong README gốc.

[Battery Archive, mục Oxford](https://www.batteryarchive.org/study_summaries.html) mô tả buồng nhiệt 40 °C, sạc CCCV, xả theo urban Artemis và characterization mỗi 100 chu kỳ. Những điều kiện này được ghi theo nguồn; chưa áp làm protocol chi tiết cho từng phép đo dung lượng.

**Ứng dụng dự kiến:** sau khi đọc được README và một mẫu nhỏ, chọn một cell cùng một lần characterization để mô tả đối tượng, đại lượng đo, đơn vị, điều kiện và nguồn. Chưa khẳng định các tên trường `t/v/i/q/T`, đơn vị, sampling interval hoặc Cell ID nội bộ vì chưa mở tệp. Giá trị 740 mAh trong mô tả không được coi là dung lượng đo tại một chu kỳ cụ thể.

Đây là ứng viên mở rộng về thử nghiệm cell, không phải dữ liệu để tái lập phép thử cao áp separator của bài BTO. Dữ liệu thiết bị, hiệu chuẩn và người vận hành chưa được kiểm chứng; không kết luận các thông tin này chắc chắn vắng trong dataset khi chưa đọc tài liệu gốc.

### 4. Battery Archive — metadata hữu ích và giới hạn

[Quy ước metadata](https://www.batteryarchive.org/metadata.html) cho biết Cell ID có thể chứa institution, original ID, form factor, cathode, nhiệt độ, khoảng SOC, C-rate và ký hiệu replicate. ID chủ yếu mô tả bulk cycling; điều kiện capacity check/reference performance test có thể khác. [Study SNL](https://www.batteryarchive.org/study_summaries.html) nêu capacity check gồm ba chu kỳ sạc/xả 0–100% SOC ở 0.5C; không dùng C-rate trong Cell ID để thay protocol này.

Một điểm cần ghi provenance: portal có thể gán 21 °C khi bài chỉ ghi room temperature. Giá trị đó là cách chuẩn hóa metadata, không tự trở thành nhiệt độ đo chính xác. Study summaries cũng nói dữ liệu được chuẩn hóa và một số đại lượng thống kê có thể được tính thêm khi nguồn ban đầu thiếu; cần phân biệt original/derived khi dùng.

[Trang chủ](https://www.batteryarchive.org/) hướng dẫn liên hệ để lấy complete CSV. T06 chưa xác minh một tệp CSV study SNL tải trực tiếp được và không gửi email. Trang study yêu cầu dẫn bài gốc/Battery Archive và lưu ý chính sách từng nhóm; chưa có căn cứ coi mọi dữ liệu dùng chung một licence hoặc lấy licence phần mềm làm licence dữ liệu.

**Ứng dụng dự kiến:** học cách biểu diễn điều kiện, nguồn giá trị và các trường thiếu; làm ứng viên bổ sung sau khi truy cập tệp/licence được kiểm chứng. Chưa coi trang metadata là dataset đã sẵn sàng chạy hoặc ground truth để evaluate ontology.

### 5. BYD — một hồ sơ pack có model và phiên bản

Nguồn chính thức: [PDF BYD HVS BCU2.0 V1.0](https://www.bydbatterybox.com/uploads/downloads/BCU2.0_BBOX_HVS_Datasheet_EN_V1.0_250328-67ee42d4ced21.pdf). Chọn **cấu hình HVS 5.1** trong bảng trang 2 để giữ pilot nhỏ. Version V1.0/BCU2.0 được tra từ mục Downloads, tên tệp và PDF Title `250328_Datasheet_Battery-Box HVS(BCU2.0)_V1.0_EN`; không suy ra ngày xuất bản từ label 250328 hoặc metadata CreationDate của PDF.

| Phát biểu trong tài liệu | Đối tượng/ngữ cảnh | Cách dùng dự kiến |
|---|---|---|
| HVS 5.1 có 2 module HVS; điện áp danh định 204,8 V | Cấu hình stack/pack công bố | Mô tả model, loại thành phần và số module; chưa tạo serial/cá thể lắp đặt thật |
| Usable energy 5,12 kWh | DC usable energy của HVS 5.1 | Lưu đại lượng năng lượng, loại giá trị công bố, đơn vị và footnote [1] |
| Footnote [1]: 100% DOD, sạc/xả 0,2C tại +25 °C; system usable energy tùy inverter | Điều kiện của phát biểu DC usable energy | Giữ điều kiện đi cùng phát biểu; chưa xác nhận năng lượng AC của hệ lắp đặt |
| Operating temperature −10 đến +50 °C | Giới hạn vận hành công bố | Không thay cho nhiệt độ thử +25 °C |
| Peak output 50 A trong 3 giây | Thông số đỉnh | Không thay bằng dòng liên tục; footnote [2] nêu derating giữa −10 và +5 °C |
| Module HVS có 2,56 kWh, 102,4 V, 38 kg | Thông số module | Giữ cấp module; không chuyển thành thông số cell |

Các thông số khác như kích thước, khối lượng, dòng tối đa, chemistry LFP, communication/IP cũng có trong PDF; danh mục chi tiết nằm ở CSV. Đây là thông số nhà sản xuất công bố, không phải phép đo do dự án thực hiện. Tài liệu công khai truy cập nhưng không thấy licence open-data/reuse trong hai trang đã đọc; chưa coi quyền tải là quyền tái phân phối toàn bộ tài liệu.

**Ứng dụng dự kiến:** hồ sơ tham chiếu cấp stack/pack cho phần mở rộng BESS, giúp kiểm tra nhầm cấp đối tượng và mất điều kiện của phát biểu. PDF chưa cung cấp raw cycling/log BMS, Cell ID, topology cell, serial, hồ sơ hiệu chuẩn hay kết quả capacity test của một hệ cụ thể. Không nối các cell Oxford thành thành phần của BYD, không gán hồ sơ này là hệ VinUni và không dùng nó để đánh giá lập lịch hoặc chứng nhận an toàn.

### 6. Điều dữ liệu hiện tại cho phép và chưa cho phép

- Có ứng viên phép thử cấp cell và hồ sơ công bố cấp pack có nguồn/phiên bản. **Chưa có bộ đo cell được nạp và chưa có thử nghiệm BESS thực tế đã kiểm chứng.**
- Có căn cứ để đề xuất các ca kiểm tra ngữ nghĩa: cell/module/pack, mAh/kWh, giá trị công bố/đo, nhiệt độ thử/giới hạn vận hành, dòng đỉnh/liên tục và điều kiện cycling/capacity check. Chưa xây dựng shapes, mapping hoặc xác nhận các ca này đã pass/fail.
- Không so trực tiếp 740 mAh của cell Oxford với 5,12 kWh của stack BYD như cùng một đại lượng. Không chuyển dung lượng thành năng lượng bằng một điện áp tự chọn; không suy ra liên hệ vật lý giữa hai nguồn.
- Dữ liệu real do nguồn mô tả vẫn cần kiểm tra bản tệp; ca lỗi chủ động tạo sau này phải ghi reconstructed/synthetic, không gọi là lỗi thật của dataset hoặc ground truth đã được giảng viên duyệt.

### 7. Kiểm tra, kết luận và bước tiếp theo

Đã đọc lại CSV bằng parser độc lập, kiểm tra ba ID, 26 trường, URL, trạng thái chưa tải của hai nguồn cell và hash PDF BYD. Kết quả T01–T05, query, expected và CQ register được giữ nguyên. Không thay nguồn upstream, không cài gói mới hoặc dùng API LLM trong T06.

**T06 hoàn thành theo tiêu chí khảo sát sơ bộ:** có một ứng viên thực nghiệm và một hồ sơ tham chiếu, với thông tin truy nguyên và gaps cụ thể. **Chưa hoàn thành quyết định nguồn dữ liệu T11.** Oxford được giữ ở mức ứng viên ưu tiên có điều kiện; nếu không đọc được README/mẫu từ nguồn chính thức, cần chọn nguồn cell khác có tệp và quyền dùng rõ, không tự thay bằng bản sao rồi gọi là nguồn gốc.

**Bước tiếp theo — T07:** tổng hợp T01–T06 cho báo cáo 13/10 và giữ tối đa ba câu hỏi cho thầy: mức tái lập được chấp nhận, môi trường suy luận, và có chấp nhận phép thử cấp cell cùng hồ sơ pack tham chiếu hay không. **T11:** đọc README và mẫu nhỏ, xác nhận fields/units/licence; quyết định nguồn trước khi tải tệp lớn. Mapping BattINFO/BESS thuộc T14–T15 sau khi chốt phiên bản.

**Đoạn ngắn có thể dùng trong báo cáo tuần:**

> Em đã khảo sát nguồn Oxford, metadata một study SNL trên Battery Archive và datasheet BYD HVS có phiên bản, lập bảng nguồn với các trường có/chưa kiểm chứng. Oxford là ứng viên thử nghiệm cấp cell nhưng hiện chưa lấy được README và tệp gốc do lỗi truy cập; CSV đầy đủ của Battery Archive cũng chưa được xác minh tải trực tiếp. Em đã đọc datasheet BYD và chọn HVS 5.1 làm hồ sơ công bố tham chiếu cấp pack, tách thông số/điều kiện thử khỏi số đo thực. Công việc tiếp theo là tổng hợp báo cáo và kiểm tra một mẫu dữ liệu nhỏ trước khi quyết định nguồn dùng cho pilot.

## T08 — Import manifest cho baseline B (16/10/2026)

### 1. Phạm vi và cách làm

Baseline B = `battery-testing-ontology-schema-and-individuals.ttl` tại checkout `c4bcc82` (thay đổi cuối ở commit `95934b3`, 2024-06-05), SHA-256 `95c0c038…f681`. Script [import_closure.py](import_closure.py) đi BFS từ 6 imports trực tiếp của B và ghi [t08_import_manifest.json](results/t08_import_manifest.json).

Quy tắc chọn tệp, ghi trong manifest:

- Chỉ dùng redirect w3id **hiện tại** (quan sát 16/10, lưu ở `results/t08_w3id_redirects.json`) để biết repo/ref/path; chưa xác minh redirect rules lịch sử.
- Ref là **tag** thì giữ nguyên. Ref là **nhánh** (master/main hoặc nhánh mang tên phiên bản như `1.0.0-beta3`) thì lấy commit cuối trước hoặc bằng `2024-06-05T23:59:59+02:00`, ngày thay đổi cuối của B. Đây là giả định khóa thời điểm, **không phải snapshot đã xác nhận của cơ sở dữ liệu Stardog của tác giả**.
- Chỉ chấp nhận tệp khi tệp khai báo đúng IRI được import (ontology IRI hoặc versionIRI); không đổi http/https hay bỏ path để ép khớp.
- `http://emmo.info/emmo/...` không truy cập được qua https (curl báo chứng chỉ hết hạn). Fallback: đoán path trong `emmo-repo/EMMO` cùng tag và **chỉ nhận khi versionIRI trong tệp trùng chính xác** IRI import. 20 mục dùng fallback, cả 20 khớp versionIRI.
- Repo nguồn là partial clone trong `external/imports_src`; nội dung đọc bằng `git show`, chỉ parse TTL, không thực thi.

### 2. Kết quả

| Trạng thái | Số mục |
|---|---|
| Khớp ontology IRI | 4 |
| Khớp versionIRI | 44 |
| Có tệp nhưng IRI khai báo khác IRI import | 3 |
| Chưa giải quyết | 1 |
| **Tổng** | **52 mục / 47 tệp phân biệt, độ sâu tối đa 5** |

Closure được nạp: 32.929 triple; cộng B là 33.666 triple. Nguồn: EMMO tag 1.0.0-beta5 (21 mục), EMMO tag 1.0.0-beta7 (21), domain-battery master@`1b4e96c` (2024-05-07), domain-electrochemistry master@`e6edd0f` (2024-05-23) và tag 0.12.1-beta, domain-characterisation-methodology main@`3ea9ff3` (2024-06-05), domain-chameo nhánh 1.0.0-beta3@`41397d5` (2023-10-30), domain-chemicalsubstance.

Bốn imports trực tiếp battery, batteryquantities, electrochemistry và electrochemicalquantities khớp **đúng ontology IRI**. Hai imports trực tiếp còn lại chỉ ở mức "có tệp, IRI khác":

| IRI import | Tệp theo redirect | IRI khai báo trong tệp |
|---|---|---|
| `http://w3id.org/emmo-chameo/chameo` | domain-characterisation-methodology main@`3ea9ff3` | `https://w3id.org/emmo/domain/characterisation-methodology/chameo`; versionIRI `http://w3id.org/emmo-chameo/1.0.0-beta5/chameo` |
| `https://w3id.org/emmo/1.0.0-beta5/multiperspective/symbolic` | EMMO tag 1.0.0-beta5@`90d2abe` | `http://emmo.info/emmo/multiperspective/symbolic`; versionIRI `http://emmo.info/emmo/1.0.0-beta5/multiperspective/symbolic` |
| `https://w3id.org/emmo/domain/chameo/1.0.0-beta3/chameo` (độ sâu 2) | domain-chameo 1.0.0-beta3@`41397d5` | `http://emmo.info/emmo/domain/chameo/chameo`; version `.../chameo/1.0.0-beta3` |

Mục chưa giải quyết: `https://w3id.org/emmo/domain/chemicalsubstance/0.4.0-beta/chemicalsubstance`. Redirect trỏ tới ref `0.4.0-beta`, raw URL trả 404; repo chỉ có tag `v0.4.0-beta`. **Không tự thay `0.4.0-beta` bằng `v0.4.0-beta`.**

### 3. Phát hiện ảnh hưởng tới tái lập

- **Closure chứa hai phiên bản EMMO khác namespace:** beta5 dùng `http://emmo.info/emmo#`, beta7 dùng `https://w3id.org/emmo#`. Query/B dùng `https://w3id.org/emmo#`.
- **Closure không định nghĩa các thuật ngữ CHAMEO/battery/electrochemistry mà B dùng.** Đếm IRI B dùng có xuất hiện làm subject trong closure:

  | Namespace | B dùng | Có trong closure |
  |---|---|---|
  | `https://w3id.org/emmo#` | 49 | 23 |
  | CHAMEO cũ `http://w3id.org/emmo-chameo/chameo#` | 26 | 0 |
  | `.../domain/battery/battery#` | 6 | 0 |
  | `.../electrochemistry/electrochemistry#` | 8 | 0 |

  CHAMEO pinned dùng namespace mới (221 IRI, 0 IRI namespace cũ); domain-battery/electrochemistry pinned dùng `https://w3id.org/emmo/domain/battery#` và `.../electrochemistry#`, khác dạng `.../battery/battery#` mà B tham chiếu.
- Vì vậy closure theo quy tắc trên **không bổ sung được super-property/class cho các thuộc tính CHAMEO cũ** mà Hình 10/11 dựa vào. Kết quả chạy lại ở T10.

### 4. Kết luận

**T08 hoàn thành ở mức điều tra, chưa hoàn thành import closure.** Manifest có đầy đủ IRI → repo/commit/path/SHA-256/IRI khai báo cho 51/52 mục; ba mục có tệp nhưng khác IRI và một mục thiếu được khoanh lại. Việc khóa theo ngày là giả định có lý do (khớp ngày thay đổi cuối của B), chưa phải bằng chứng về DB tác giả.

**Đoạn ngắn có thể dùng trong báo cáo tuần:**

> Em đã lập import manifest cho bộ schema-and-individuals (B): 52 mục, 47 tệp, khóa commit theo ngày thay đổi cuối của B và ghi SHA-256 từng tệp. 48 mục khớp đúng ontology IRI hoặc versionIRI, 3 mục có tệp nhưng IRI khai báo khác, 1 mục (chemicalsubstance 0.4.0-beta) không tìm thấy và em không tự thay tên tag. Phát hiện chính là các tệp import theo redirect hiện tại dùng namespace CHAMEO/battery mới, không định nghĩa 26 thuật ngữ CHAMEO cũ mà B và query dùng, nên nạp closure không thay thế được môi trường gốc của tác giả.

## T09 — Phân tích sai khác Hình 10–11 ở mức binding (16/10/2026)

### 1. Cách làm

Script [snapshot_scan.py](snapshot_scan.py) chạy query Hình 9, 10, 11 và một biến thể Hình 11 sát ảnh hơn ([figure11_hardware_image_distinct_order.rq](queries/variants/figure11_hardware_image_distinct_order.rq): thêm DISTINCT và ORDER BY, bỏ biến chiếu lặp; query baseline giữ nguyên). Các trục:

- 9 commit lịch sử của kho BTO, từ `76c278e` (2024-04-12) đến `02ea225` (2025-11-21), đọc bằng `git show`, không đổi checkout;
- hai bộ dữ liệu: combined (schema-and-individuals) và root+individuals;
- bốn chế độ: asserted, owlrl RDFS, RDFS không gộp literal khác language tag (`rdfs_strict_literals`), OWL RL.

So khớp dùng chính sách hiển thị riêng của T09: IRI rút gọn bằng prefix, literal số/dateTime để trần, literal khác để trong ngoặc kép có `@lang`, ô bị cắt khớp theo tiền tố; không chuẩn hóa unicode hoặc số. Đầu ra: [t09_snapshot_scan.csv](results/t09_snapshot_scan.csv), [t09_snapshot_rows.json](results/t09_snapshot_rows.json). Script có `demo()` dùng assert kiểm tra hành vi gộp literal và định dạng hiển thị.

### 2. Kết quả trên B@`95934b3` (combined)

| Chế độ | Hình 9 (dòng/khớp) | Hình 10 | Hình 11 | Hình 11 biến thể ảnh |
|---|---|---|---|---|
| asserted | 3/3 | 3/3 | 1/1 | 1/1 |
| RDFS (owlrl) | 3/3 | 9/7 | 7/6 | 7/6 |
| RDFS strict literals | 3/3 | 9/7 | **6/6** | **6/6** |
| OWL RL (owlrl) | 3/3 | 9/7 | **6/6** | **6/6** |

Mẫu kết quả giống hệt ở d9709c6, c3d3d3f và 02ea225 (combined). Expected: 3/8/6 dòng.

### 3. Hình 11: 7/6 dòng — nguyên nhân đã chứng minh

Dòng thừa là `chameo:hasHardwareSpecification | bto:Manufacturer2 | foaf:name | "Keysight Technologies"@en`. Trong B, Manufacturer2 có `foaf:name "Keysight Technologies"` (không tag); literal `@en` chỉ có ở `rdfs:label` của Location1.

owlrl `RDFS_Semantics` có luật ẩn coi các literal cùng giá trị là `sameAs` bất kể language tag (`RDFSClosure.py`, khoảng dòng 112–145), nên sinh thêm `foaf:name "Keysight Technologies"@en` cho Manufacturer2. Theo RDF 1.1 hai literal này khác nhau. Bằng chứng:

- `StrictRDFS` chỉ thêm điều kiện cùng language tag → 6/6.
- OWL RL của owlrl không dùng luật này → 6/6.
- `demo()` tái hiện bằng graph 2 triple.
- DISTINCT không loại dòng thừa vì hai literal là hai RDF term khác nhau.

**Kết luận:** chênh 7/6 là artefact của luật gộp literal trong owlrl RDFS, không do dữ liệu BTO hay query. Không xóa dòng; báo cáo cả hai chế độ.

### 4. Hình 10: 9 dòng, khớp 7/8

Đối chiếu từng dòng: 7 dòng khớp đúng, 1 dòng chỉ khác ô đơn vị, 1 dòng thừa.

| Sai khác | Phân tích | Trạng thái |
|---|---|---|
| Thiếu `CurrentSpecification1 \| 0.01 \| "fA"`; thay bằng cùng dòng với đơn vị trống | Không commit nào trong 9 commit chứa chuỗi `fA`. Query lấy đơn vị qua `?unit a emmo:LengthUnit` trong OPTIONAL; đơn vị dòng điện fA nếu khai báo đúng kiểu sẽ không thỏa điều kiện này | **Đã chứng minh:** không tái lập được từ artefact công khai. Ảnh cho thấy DB tác giả có dữ liệu khác bản công bố; đơn vị dòng điện mang kiểu LengthUnit là bất nhất kiểu đơn vị |
| Thừa `HardwareType1 \| emmo:hasStringValue \| "Femto/Picoammeter…"` | `hasHardwareType` và `hasHardwareModel` cùng cha asserted `bto:hasBatteryCharacterizationHardwareSpecification` và cùng tập super-property suy ra; cả hai giá trị có `emmo:hasStringValue`. Query không có phủ định nên suy luận mạnh hơn chỉ có thể thêm dòng | **Đã loại trừ** nguyên nhân do mức suy luận trên dữ liệu B. Ảnh Hình 11 có HardwareType1, nên cá thể này có trong DB tác giả |

Giả thuyết cho HardwareType1, **chưa kiểm chứng:**

- H1: trong DB tác giả, HardwareType1 nối với sample theo cách khác;
- H2: ảnh Hình 10 đã cắt hoặc chọn lọc dòng;
- H3: hành vi riêng của Stardog SL.

Không kiểm tra được H1–H3 khi không có DB/Stardog của tác giả.

### 5. Lịch sử commit cho thấy gì

- Trước `95934b3`, Length/Width mang đơn vị "nm" (b354227 còn có dòng μm trùng), nên Hình 10 chỉ khớp 5/8 ở 3a9af93/135c2bf. Giá trị mm/μm trong ảnh chỉ khớp từ `95934b3`. Điều này **ủng hộ dùng 95934b3 làm cận dưới** của snapshot bài, chưa chứng minh là snapshot chính xác.
- Ngày hiệu chuẩn 2020-01-25T00:00:00 chỉ khớp từ 3a9af93; b354227/9587aa6 có `"25/01/2020"^^xsd:dateTime`, rdflib cảnh báo lexical form không hợp lệ. Đây là ghi chú chất lượng dữ liệu lịch sử.
- 76c278e root+individuals không parse được (BadSyntax), ghi `parse_error`.
- **root+individuals:** Hình 11 đạt 6/6 strict ở 3a9af93 nhưng chỉ còn 1 dòng từ 135c2bf. Root schema chuyển sang namespace CHAMEO mới ở 135c2bf, còn cá thể/B/query vẫn dùng namespace cũ. Nguyên nhân 1 dòng của C+A đã được chứng minh qua commit.

### 6. Kết luận

**T09 hoàn thành:** mỗi sai khác có vị trí, triple/commit dẫn chứng và phân loại. Đã chứng minh:

- Hình 11: 7/6 là artefact literal của owlrl RDFS;
- fA: không có trong artefact công khai;
- C+A: 1 dòng do đổi namespace CHAMEO.

Đã loại trừ mức suy luận là nguyên nhân của HardwareType1; nguồn gốc dòng này trong ảnh vẫn là giả thuyết. Không sửa dữ liệu gốc, query baseline hoặc kết quả cũ.

**Đoạn ngắn có thể dùng trong báo cáo tuần:**

> Em quét 9 commit lịch sử của BTO với 4 chế độ suy luận. Hình 11 thừa một dòng là do luật gộp literal trong RDFS của owlrl, coi "Keysight Technologies" và "Keysight Technologies"@en là một; khi bỏ luật đó hoặc dùng OWL RL, Hình 11 khớp 6/6. Hình 10 khớp 7/8 dòng mong đợi: đơn vị fA không có trong bất kỳ commit công khai nào, còn dòng HardwareType1 thừa không do mức suy luận vì query đơn điệu. Đơn vị mm/μm trong ảnh chỉ khớp từ commit 95934b3, ủng hộ chọn commit này làm cận dưới cho snapshot bài báo.

## T10 — Quyết định mức suy luận và chạy B + import closure (16/10/2026)

### 1. Stardog SL

Bài dùng Stardog với reasoning SL. Môi trường hiện có không có Stardog. Dùng Stardog cần licence/tài khoản, và lượt này không tạo tài khoản. **Không chạy được SL**; mọi kết quả dưới đây không được gọi là tái lập reasoning gốc.

### 2. Chế độ được chọn

| Chế độ | Vai trò | Ghi chú |
|---|---|---|
| owlrl `RDFS_Semantics` | Baseline cũ, so với lần chạy 07/10 | Có luật gộp literal khác language tag, không theo RDF 1.1 |
| `rdfs_strict_literals` | **Đối chiếu chính** | RDFS của owlrl, chỉ thêm điều kiện cùng language tag khi gộp literal (`StrictRDFS` trong [snapshot_scan.py](snapshot_scan.py)) |
| owlrl `OWLRL_Semantics` | Kiểm tra chéo | OWL 2 RL theo owlrl; không phải OWL DL, không kiểm tra coherence |

Cả ba là **đối chiếu chức năng**; không coi RDFS, OWL RL và Stardog SL tương đương nhau. Output luôn ghi tên chế độ.

### 3. Chạy B@`95934b3` + closure T08

Lệnh: `snapshot_scan.py --closure`, đầu vào là 51 tệp đã khóa trong manifest (kiểm SHA-256 khi nạp) cộng B, tổng 33.666 triple. Bằng chứng: [log](results/t10_closure_run.log), [CSV tổng hợp](results/t09_snapshot_scan_closure.csv) và [JSON các dòng](results/t09_snapshot_rows_closure.json). Hai tệp sau được ghi lúc 17:08, khi chạy xong cả bốn chế độ.

| Chế độ | Hình 9 | Hình 10 | Hình 11 | So với B không closure |
|---|---|---|---|---|
| asserted | 3/3 | 3/3 | 1/1 | Không đổi |
| owlrl RDFS | **4**/3 | 9/7 | 7/6 | Hình 9 thêm 1 dòng |
| RDFS strict literals | 3/3 | 9/7 | 6/6 | Không đổi |
| OWL RL | 3/3 | **11**/7 | 6/6 | Hình 10 thêm 2 dòng |

Dòng thừa ở Hình 9 khi có closure:

- EMMO beta5 và beta7 đều có `skos:prefLabel "C"@en` (`EMMO_36a9bf69…`); domain-battery có `skos:altLabel "C"@en`.
- owlrl RDFS gộp các literal này với `emmo:hasStringValue "C"` của đơn vị AmbientTemperature1, sinh thêm dòng `"C"@en`.
- Đây là cùng cơ chế với Hình 11 ở T09; strict và OWL RL đều không có dòng này.

Hai dòng thừa ở Hình 10 khi chạy OWL RL trên closure: `BatterySampleLength1` nhận cả 50 và 70 mm, `BatterySampleWidth1` cũng vậy. Nguyên nhân đã kiểm tra bằng truy vấn tĩnh trên closure + B, không chạy lại suy luận:

- Trong B, cả Length1 và Width1 đều có `emmo:hasMeasurementUnit bto:MeasurementUnit1`. Không cá thể nào khác dùng MeasurementUnit1.
- Trong closure, `hasMeasurementUnit` là thuộc tính con của `hasMetrologicalReference` (`EMMO_67fc0a36…`), qua chuỗi `owl:equivalentProperty`/`rdfs:subPropertyOf` có `hasReferenceUnit`.
- `hasMetrologicalReference` là `owl:InverseFunctionalProperty` trong `disciplines/metrology.ttl` của EMMO, ở cả beta7 (`515f266`) và beta5 (`90d2abe`).
- Luật OWL RL `prp-ifp` suy ra `Length1 owl:sameAs Width1`. Luật thay thế bằng nhau chép giá trị 50 và 70 sang cả hai cá thể, sinh 2 dòng thừa. B không closure không có tiên đề này, nên OWL RL trên B chỉ cho 9/7.

Đây là tương tác giữa cách mô hình hóa của B (hai đại lượng dùng chung một cá thể đơn vị) và tiên đề của EMMO, không phải lỗi của owlrl.

Hệ quả cần kiểm chứng thêm:

- `hasNumericalValue` là `owl:FunctionalProperty` trong closure. Theo ngữ nghĩa OWL 2, cá thể đã gộp có hai giá trị 50 và 70 thì B + closure **không nhất quán**. Log của owlrl không báo lỗi; điểm này suy ra từ đặc tả, chưa kiểm bằng reasoner khác.
- Chưa biết Stardog SL có suy luận `owl:sameAs` hay không, nên không dùng kết quả này để giải thích ảnh Hình 10 của bài.

Kết quả phù hợp hai lập luận đã nêu:

- Query không có phủ định, nên thêm triple hoặc suy luận mạnh hơn không thể bớt dòng.
- Closure không định nghĩa thuật ngữ CHAMEO namespace cũ (T08), nên không thêm được chuỗi super-property cho các thuộc tính phần cứng/mẫu.

### 4. Kết luận

**T10 có quyết định với giới hạn rõ**, là đầu ra hợp lệ theo plan:

- dùng RDFS strict literals làm chế độ đối chiếu chính, OWL RL làm kiểm tra chéo, giữ owlrl RDFS làm baseline cũ;
- không có Stardog SL;
- nạp import closure theo manifest không giải thích thêm sai khác nào của Hình 10 (fA, HardwareType1). Ở OWL RL, closure còn sinh 2 dòng thừa mới do gộp Length1/Width1.

Mức đạt được với B@`95934b3`: Hình 9 3/3, Hình 10 7/8, Hình 11 6/6 ở chế độ chính. Đây là **đối chiếu chức năng có gap log, không phải tái lập đầy đủ**.

**Thời gian chạy:**

- Mỗi chế độ RDFS trên closure mất khoảng 3,5 phút.
- OWL RL của owlrl trên closure chạy từ 16:24 đến 17:08, khoảng 44 phút; đồ thị sau suy luận có 167.955 triple.
- Kết quả không bớt dòng nào so với OWL RL trên B (9/7 thành 11/7), phù hợp lập luận đơn điệu.

**Đoạn ngắn có thể dùng trong báo cáo tuần:**

> Em không có Stardog SL nên dùng ba chế độ có tên riêng: RDFS của owlrl (baseline cũ), RDFS không gộp literal khác language tag (chế độ chính) và OWL RL (kiểm tra chéo). Khi nạp thêm import closure 33.666 triple, chế độ chính cho kết quả không đổi. RDFS của owlrl thêm một dòng ở Hình 9 do cùng lỗi gộp literal với nhãn "C"@en của EMMO. OWL RL thêm hai dòng ở Hình 10: EMMO khai báo `hasMetrologicalReference` là inverse functional, và B dùng chung một cá thể đơn vị cho chiều dài và chiều rộng mẫu, nên reasoner gộp hai đại lượng này. Mức đạt được là Hình 9 3/3, Hình 10 7/8 và Hình 11 6/6 ở chế độ chính, gọi là đối chiếu chức năng chứ không phải tái lập đầy đủ môi trường Stardog của bài.

## T11 — Kiểm tra Readme Oxford và quyết định dữ liệu (16/10/2026)

### 1. Truy cập và cách đọc

Ngày 16/10, [trang ORA](https://ora.ox.ac.uk/objects/uuid:03ba4b01-cfed-46d3-9b1a-7d4a7bdf6fac) và 3 URL tệp trả HTTP 200 (08/10 bị 403).

- Metadata tệp lấy từ JSON-LD distribution trên trang; licence/năm lấy qua DataCite.
- `Readme.txt` (5,5 KB) lần đầu được đọc trực tiếp qua HTTPS dưới dạng văn bản, không lưu xuống đĩa. Sau khi người thực hiện đồng ý, tệp này và `ExampleDC_C1.mat` đã được tải về (mục 3).
- Tệp chính 253,8 MB **chưa tải**. Không cần cho quyết định T11.

### 2. Readme xác nhận gì

| Mục cần kiểm (plan T11) | Theo Readme | Mức xác minh |
|---|---|---|
| ID pin | Cell 1–8, Kokam SLPB533459H4, 740 mAh | Danh định do nguồn khai báo, không phải dung lượng đo |
| Đại lượng và đơn vị | `t` [s], `v` [V], `q` [mAh], `T` [°C]; ExampleDC có thêm `i` [mA] | Tên biến và đơn vị đã kiểm trên `ExampleDC_C1.mat` (mục 3); tệp chính chưa đọc |
| Phương pháp | Đặc tính hóa 1-C (740 mA) và pseudo-OCV (40 mA) sau mỗi 100 chu kỳ Artemis Urban; cấu trúc `cyc0100`, `C1ch/C1dc/OCVch/OCVdc` | Theo Readme; tệp chính không có cột dòng điện cho 1-C/pseudo-OCV, chỉ có dòng danh định |
| Điều kiện | Buồng nhiệt Binder 40 °C; thiết bị Bio-Logic MPG-205, 8 kênh; ngày bắt đầu "08/01/2015" | Không rõ định dạng ngày; không rõ `T` là nhiệt độ cell hay buồng |
| Nguồn và quyền dùng | DOI `10.5287/bodleian:KO2kdmYGg`; ODbL 1.0 cho database, DbCL 1.0 cho nội dung; trích DOI và luận án Birkl 2017 | Từ Readme gốc, khớp DataCite |

Điểm chưa nhất quán hoặc còn thiếu:

- Chemistry không ghi trong Readme; không lấy từ Battery Archive để điền.
- Mô tả chung ghi sạc CCCV, nhưng phần ExampleDC ghi "2-C constant current charge" (1480 mA). Tệp mẫu chỉ có pha CC (mục 3).
- Chưa có thông tin hiệu chuẩn thiết bị.

### 3. Đọc tệp mẫu `ExampleDC_C1.mat` (16/10, sau khi người thực hiện đồng ý)

**Lưu trữ và hash:**

- Hai tệp tải lúc 17:25 ngày 16/10 từ `contentUrl` trên trang ORA, HTTP 200. Mỗi tệp nằm trong một thư mục mới riêng: `external/data_src/oxford_v1/readme/` và `external/data_src/oxford_v1/exampledc_c1/`.
- Kích thước khớp `contentSize` của ORA: 5.643 B và 72.593 B.
- SHA-256:
  - `Readme.txt`: `f04c8bda…0def`, trùng hash của lần đọc qua stream trước đó;
  - `ExampleDC_C1.mat`: `144cdf5aec7467bcce5445e132495e8477f4e08d9963c221d8ba5d7970a7a97d`.
- Đọc bằng [inspect_mat.py](inspect_mat.py) với `python -I`, đường dẫn truyền qua tham số; có self-check `--demo`. Kết quả ở [t11_exampledc_c1_structure.json](results/t11_exampledc_c1_structure.json).
- Môi trường đọc: Python hệ thống 3.13, scipy 1.14.1, numpy 2.4.6; `.venv-bto` không có scipy. Scipy cảnh báo numpy nằm ngoài dải hỗ trợ, nên có thêm phép kiểm tích phân dòng bên dưới để phát hiện đọc sai.

**Cấu trúc và giá trị:**

| Mục | Trong tệp | So với Readme |
|---|---|---|
| Định dạng | MAT 5.0, PCWIN64, tạo ngày 19/06/2017 | Matlab binary: khớp |
| Cấu trúc | `ExampleDC_C1.ch` (840 mẫu) và `.dc` (3.145 mẫu); mỗi nhánh có `t, v, q, T, i` | Khớp "Layer 1: .ch/.dc; Layer 2: t, v, q, T, i" |
| `t` | int32, bước 1 s; bắt đầu ở 188.484 s, không phải 0; `ch` có 1 bước trùng thời điểm | Đơn vị s; gốc thời gian không ghi |
| `v` | `ch` 3,78–4,20 V; `dc` 3,60–4,18 V | Đơn vị V |
| `i` | `ch`: 99,8 % mẫu trong ±15 mA quanh 1.480 mA, max 1.483 mA; `dc`: −4.999 đến +1.596 mA, đổi liên tục | Khớp 2-C = 1.480 mA và xả theo drive cycle |
| `q` | `ch` 0 → 345,2 mAh; `dc` 0 → −483,4 mAh | Đơn vị mAh |
| `T` | 39,9–41,1 °C | Đơn vị °C, quanh mức buồng 40 °C |

**Kiểm đơn vị độc lập (đã kiểm chứng):** tích phân `i` theo `t` (hình thang, chia 3.600) cho q cuối 344,95 mAh ở `ch` và −483,10 mAh ở `dc`. Sai lệch tối đa so với `q` trong tệp là 0,24 và 0,69 mAh (dưới 0,15 %); nếu `i` là A hoặc `q` là Ah thì phải lệch 1.000 lần. Vậy **`t` [s], `i` [mA], `q` [mAh] nhất quán với nhau và với Readme.**

**Quan sát, chưa diễn giải:**

- `ch` chỉ có pha dòng không đổi, dừng khi `v` chạm 4,20 V; **không có pha áp không đổi**. Điều này khớp mục ExampleDC. Mô tả chung "constant-current-constant-voltage" chưa kiểm chứng được từ tệp này.
- Sạc bắt đầu ở 3,78 V với q = 0 và nạp 345 mAh, trong khi xả lấy ra 483 mAh. Tệp không phải một chu kỳ cân bằng điện lượng; không rõ trước đó có bước nào.
- Nhánh `dc` có dòng dương tới +1.596 mA, trong khi quy ước dấu âm là xả (q giảm). Giả thuyết: đây là đoạn hãm tái sinh của drive cycle; Readme không mô tả.
- `T` thay đổi khoảng 1 °C theo tải, ví dụ `ch` tăng từ 40,19 lên 40,66 °C. Điều này **gợi ý** cảm biến đặt trên cell, nhưng dao động điều khiển buồng cũng có thể gây ra. Vẫn chưa xác định `T` là nhiệt độ cell hay buồng.
- Tệp không chứa ngày thử, nên định dạng "08/01/2015" vẫn chưa rõ.

### 4. Quyết định

**Hướng 2, đã kiểm điều kiện:** giữ thử nghiệm ở cấp cell với Oxford V1; BYD HVS 5.1 (BCU2.0 V1.0, T06) làm hồ sơ BESS/pack tham chiếu riêng; ghi rõ **không có xác thực thực nghiệm pack/BESS**.

- **Loại hướng 1:** không có nguồn pack/BESS nào có số đo; BYD chỉ là thông số công bố.
- **Không chọn hướng 3:** cấu trúc, tên biến và đơn vị trong tệp mẫu khớp Readme (mục 3). Các điểm còn mở (chemistry, vị trí đo `T`, định dạng ngày, CV trong sạc lão hóa) được ghi là giới hạn và không chặn mapping T14–T15.

**Độ khớp với BTO (sơ bộ, chưa mapping):** Oxford có đủ các khối như Hình 9–11:

- môi trường: 40 °C;
- thiết bị: MPG-205;
- mẫu: SLPB533459H4;
- dữ liệu đầu ra: `TimeData`, `VoltageData`, `CurrentData` có trong B.

B **chưa có lớp** cho chuỗi nhiệt độ đo hoặc điện lượng `q`; `AmbientTemperature` là nhiệt độ môi trường. Gap này để T14 tìm trong BattINFO/EMMO.

### 5. Kết luận

**T11 đóng ngày 16/10 với hướng 2.** Gate 20/10:

- hồ sơ pack công khai đã xác minh (T06);
- metadata thử dung lượng cấp cell đủ ở mức Readme;
- tệp mẫu đã xác minh cấu trúc và đơn vị, có hash.

Chưa xác minh: chemistry, vị trí đo `T`, định dạng ngày bắt đầu và tệp chính 253,8 MB. Nếu T15 cần dữ liệu đặc tính hóa thật từ tệp chính, việc tải sẽ hỏi lại người thực hiện.

**Đoạn ngắn có thể dùng trong báo cáo tuần:**

> Trang ORA của bộ dữ liệu Oxford đã truy cập được. Em đọc Readme gốc và xác nhận đối tượng (8 cell Kokam 740 mAh danh định), thiết bị Bio-Logic MPG-205, buồng 40 °C, phép đặc tính hóa 1-C và pseudo-OCV sau mỗi 100 chu kỳ, cùng licence ODbL/DbCL. Em đã tải tệp mẫu ExampleDC_C1.mat, ghi SHA-256 và đọc cấu trúc: hai nhánh sạc/xả, mỗi nhánh có t, v, q, T, i đúng như Readme. Tích phân dòng điện theo thời gian khớp điện lượng q với sai lệch dưới 0,15 %, xác nhận đơn vị s, mA, mAh. Em giữ hướng 2: thử nghiệm ở cấp cell, BYD HVS 5.1 làm hồ sơ pack tham chiếu riêng, không tuyên bố xác thực pack/BESS. Còn chưa rõ chemistry, T là nhiệt độ cell hay buồng, và định dạng ngày bắt đầu.

## T13 — Chốt báo cáo baseline BTO (24/10/2026)

### 1. Kết luận baseline và phạm vi chấp nhận

**Đã chốt baseline để đối chiếu chức năng, có sai khác và giới hạn công khai. Chưa tái lập đầy đủ bài BTO hoặc môi trường Stardog SL.** Đây là kết luận giai đoạn đầu, không phải xác nhận giảng viên chấp nhận mức tái lập hoặc toàn bộ ontology/CQ đạt.

- Đầu vào chính là **B**: `battery-testing-ontology-schema-and-individuals.ttl`, giữ nguyên nội dung. Dùng B riêng và B cộng tập imports T08 làm hai cấu hình khác nhau.
- `rdfs_strict_literals` là chế độ đối chiếu chính; owlrl RDFS giữ làm baseline cũ, OWL RL làm kiểm tra chéo. Tên strict chỉ mô tả guard cùng language tag thêm vào một luật của owlrl, **không phải chứng nhận bộ reasoner tuân thủ đầy đủ mọi đặc tả RDFS/RDF**.
- Với B ở chế độ chính, Hình 9 trả 3 dòng, khớp 3/3; Hình 10 trả 9 dòng, khớp 7/8; Hình 11 trả 6 dòng, khớp 6/6 theo chính sách hiển thị T09. Hình 10 chưa khớp không được che bằng xóa HardwareType1 hoặc thêm đơn vị fA.
- **Hoàn thành T13** là hoàn thành báo cáo baseline có bằng chứng/cách chạy và phân loại gaps. Không chuyển trạng thái import closure, Stardog SL, toàn bộ CQ, mapping BESS hoặc validator sang đã đạt.

### 2. Khóa đầu vào, môi trường và phiên bản query

| Thành phần | Định danh/nguồn đã kiểm tra ngày 24/10 |
|---|---|
| Checkout upstream | `c4bcc82580861e18d08a6e3bebe893caf4c8c314`; `git status --porcelain` rỗng |
| Commit chứa lần đổi cuối của B được dùng | `95934b31615640723a81e27cb9980ae3a9d5ffd8`; bytes của B tại commit này khớp tệp B trong checkout hiện tại |
| B SHA-256 | `95c0c038cf7d35aa58036d4b402ca20bdaea9d0b5ee599f81a3c5fc1340ff681` |
| B asserted / B + tập imports | 752 / 33.666 triple theo outputs T09/T10; không coi tập imports là closure tác giả đã xác nhận |
| Môi trường kiểm tra | Python 3.12.14; rdflib 7.6.0; owlrl 7.6.2; pyshacl 0.40.1. [Lock](requirements.lock.txt); [manifest lần chạy gốc](results/environment.json) chỉ phản ánh chạy 07/10 |
| Expected | [paper_expected.json](paper_expected.json), chép độc lập từ Hình 9–11, 17 dòng/65 ô; source PDF hash khớp ngày 24/10 |
| Script thực thi T09/T10 | [snapshot_scan.py](snapshot_scan.py); không dùng [Run.ps1](Run.ps1) để đại diện cho T09/T10 vì Run gọi smoke.py của baseline 07/10 |
| Imports | [t08_import_manifest.json](results/t08_import_manifest.json), khóa repo/commit/path/SHA-256; quy tắc khóa theo ngày là giả định có ghi nhận, chưa phải snapshot DB tác giả |

**Phân biệt cách đếm imports:** manifest có 52 mục IRI; 51 mục có tệp, 1 mục chưa giải quyết. Trong 51 tham chiếu đó có **49 bộ repo/commit/path khác nhau, nhưng chỉ 47 nội dung SHA-256 khác nhau**. Hai phiên bản electrochemistry có đường dẫn commit khác nhưng bytes giống nhau. “47 tệp” ở T08 là số nội dung khác nhau; không phải số đường dẫn vật lý của bộ Protégé. T13 kiểm lại 49 blob Git và 49 bản sao TTL trong `protege/imports`: hash khớp manifest. Chưa giải quyết ba mục khác IRI hoặc import chemicalsubstance bị thiếu.

| Query | SHA-256 | Quan hệ với ảnh bài |
|---|---|---|
| [figure09_environment.rq](queries/figure09_environment.rq) | `acfa7272c78bffabb45f4669080d710c9d50243a32969e4adfec3ba827b3d480` | Bổ sung PREFIX và dấu chấm không thấy trong ảnh; bản chạy không đồng nhất từng ký tự với ảnh |
| [figure10_sample.rq](queries/figure10_sample.rq) | `78f0976aa9c62fc4df212e2abc2fc5a8036558c18daa877e314c5b26445a1a9e` | Giữ graph pattern rộng; có khác dấu phân cách OPTIONAL đã ghi T04 |
| [figure11_hardware.rq](queries/figure11_hardware.rq) | `b5004a147e3e037ea48c0d946f9a2d2c9c87f2c8ee813766f8f399d1014f26f5` | Baseline cũ thiếu DISTINCT/ORDER BY và không lặp biến projection như ảnh |
| [Biến thể Hình 11](queries/variants/figure11_hardware_image_distinct_order.rq) | `fa496d6b22c950e7776e48280f84c1be8d4a1e8cec881419d4ec797406b77245` | Thêm DISTINCT/ORDER BY; bỏ biến chiếu lặp một cách tường minh. Là biến thể chạy riêng, không tuyên bố bản chép nguyên xi ảnh |

T13 không đổi query hoặc input. Bằng chứng cho query cũ/biến thể được giữ thành các record `11`/`11_image` riêng; cả hai cho cùng kết quả trong các cấu hình B đối chiếu dưới đây.

### 3. Bảng kết quả chốt

Quy ước mỗi ô: **dòng trả về ; dòng expected khớp / tổng expected**. Ví dụ `9 ; 7/8` có một dòng expected chưa khớp và hai dòng actual chưa ghép cặp; không phải “chỉ thừa một binding”. Một dòng có sai một ô được tính là một expected thiếu và một actual khác. Đây không phải accuracy của CQ hoặc độ đúng vật lý.

| Input | Chế độ | Hình 9 | Hình 10 | Hình 11 |
|---|---|---|---|---|
| B | owlrl RDFS, baseline cũ | 3 ; 3/3 | 9 ; 7/8 | 7 ; 6/6 |
| B | RDFS strict literals, chính | 3 ; 3/3 | 9 ; 7/8 | 6 ; 6/6 |
| B | owlrl OWL RL, kiểm tra chéo | 3 ; 3/3 | 9 ; 7/8 | 6 ; 6/6 |
| B + tập imports T08 | owlrl RDFS | 4 ; 3/3 | 9 ; 7/8 | 7 ; 6/6 |
| B + tập imports T08 | RDFS strict literals | 3 ; 3/3 | 9 ; 7/8 | 6 ; 6/6 |
| B + tập imports T08 | owlrl OWL RL | 3 ; 3/3 | 11 ; 7/8 | 6 ; 6/6 |

Nguồn actual: [CSV không imports](results/t09_snapshot_scan.csv), [JSON từng dòng](results/t09_snapshot_rows.json), [CSV có imports](results/t09_snapshot_scan_closure.csv), [JSON có imports](results/t09_snapshot_rows_closure.json), [log chạy T10](results/t10_closure_run.log). Các hàng asserted vẫn có trong outputs để đối chứng; không lược bỏ chúng khỏi dữ liệu.

**Giới hạn phép so:** script T09 chuyển RDF terms thành chuỗi hiển thị, giữ language tag hiện có, không chuẩn hóa Unicode hoặc số; ô có `...` khớp theo tiền tố. Khi so, ô trống được đối chiếu như chuỗi hiển thị trống, không chứng nhận binding status. Prefix được gán từ query cục bộ, datatype/language không thấy trong ảnh không trở thành ground truth. Vì vậy 3/3 hoặc 6/6 nghĩa là khớp theo chính sách này; **không phải exact RDF-term reproduction**. Đơn vị micro được so theo codepoint chép ở T04 dù glyph raster không xác định chắc chắn μ/µ.

### 4. Bốn trạng thái và gap log của baseline

Một query có thể có cả phần khớp và phần chưa rõ; không ép một nhãn chung để làm mất gaps.

| Trạng thái | Kết luận có thể sử dụng | Bằng chứng và giới hạn |
|---|---|---|
| **Đã đối chiếu khớp ở mức quan sát được** | Hình 9 và Hình 11 trên B ở chế độ chính; 7 dòng Hình 10 ghép cặp được | JSON/CSV và expected nêu trên; không suy ra mọi datatype/IRI/đơn vị đúng hoặc toàn bộ CQ đạt |
| **Có sai khác giải thích được** | owlrl RDFS thêm literal `@en` ở Hình 11; khi có imports thêm dòng đơn vị `C` ở Hình 9 | T09/T10 cùng mẫu demo trong script; guard language tag loại được artefact. DISTINCT không gộp hai RDF literal khác nhau |
| **Có sai khác giải thích được** | OWL RL + imports thêm hai dòng ở Hình 10 so với B do gộp Length/Width | Chung `MeasurementUnit1`, chuỗi inverse-functional/sameAs/functional; kết quả HermiT phụ thuộc parsing và typed overlay, xem mục 6 |
| **Có sai khác giải thích được** | C+A trả một dòng Hình 11 sau đổi namespace CHAMEO | Lịch sử commit `135c2bf` và quét T09; giữ cấu hình C+A riêng, không dùng thay B chỉ vì root có version mới |
| **Sai khác chưa rõ đầy đủ** | Hình 10: một dòng CurrentSpecification có đơn vị trống thay fA; thêm HardwareType1 | Không thấy fA trong **9 snapshot đã khảo sát**. Có chứng cứ query yêu cầu LengthUnit; chưa có DB/SL của tác giả để xác định nguồn gốc ảnh. Không tự kết luận toàn bộ dữ liệu công khai/DB tác giả đã được kiểm hết |
| **Chưa chạy/thiếu nguồn** | Snapshot DB tác giả, Stardog SL, import closure đầy đủ/đồng bộ, OOPS/FOOPS chạy lại, kiểm coherence toàn bộ lớp | Không lấy kiểm tra file/hash, lý luận đơn điệu hoặc kết quả bài gốc làm kết quả chạy của dự án |

Trong chế độ chính, các actual Hình 10 chưa ghép được là dòng CurrentSpecification có `unitName` trống và dòng HardwareType1. Expected chưa ghép là dòng CurrentSpecification có `"fA"`. HardwareType1 có trong graph công khai và được query rộng lấy ra; điều chưa biết là tại sao bảng Hình 10 của tác giả không hiển thị nó. Các giả thuyết DB khác liên kết/ảnh chọn lọc/hành vi SL vẫn là giả thuyết.

### 5. Mức đáp ứng CQ — không suy từ số query

[CQ register](cq_register.csv) vẫn là nguồn duy nhất chứa đủ 11 câu gốc và diễn giải. Bài đánh dấu CQ1/2/3/4/5/7/8/10 trong scope; CQ6/9/11 ngoài scope. Trong scope cũng có câu chỉ được đáp ứng một phần theo bài.

- **CQ3/CQ4:** Hình 11 truy xuất ngày hiệu chuẩn/thông số thiết bị, chưa kiểm đủ quá trình hoặc hiệu lực hiệu chuẩn, độ đúng vật lý, đơn vị và toàn bộ yêu cầu CQ.
- **CQ8:** Hình 10 liên quan đặc tính mẫu, nhưng graph pattern rộng lấy cả thuộc tính thiết bị; một phần expected còn sai khác.
- **CQ10:** Hình 9 truy xuất ba đặc trưng môi trường số có đơn vị, chưa chứng minh mọi điều kiện môi trường hoặc phép đo đều đầy đủ.
- **CQ1/CQ2/CQ5/CQ7:** có phân tích nguồn/TTL ở T02–T03; chưa có bộ query riêng + expected độc lập được kiểm thử đầy đủ cho từng CQ.
- **CQ6/CQ9/CQ11:** giữ ngoài scope của bài; tham chiếu một query liên quan ngữ cảnh không biến chúng thành CQ được BTO giải quyết.

**Không công bố tỷ lệ “8/8 CQ đạt” hay “11/11 tái lập”.** T13 chốt mức truy vấn minh họa và giới hạn của register, chưa phải nghiệm thu CQ toàn ontology.

### 6. HermiT: giữ riêng hai cấu hình và hai mức bằng chứng

| Cấu hình | Kết quả đã ghi nhận | Nguồn và điều không được suy rộng |
|---|---|---|
| B nguyên trạng + bộ catalog khóa | Hướng dẫn ghi HermiT `isConsistent = true`; 49 ontology/21.816 axiom; 16 triple B không dịch được thành axiom logic | [HUONG_DAN_HERMIT.md](protege/HUONG_DAN_HERMIT.md), mục kết quả 17/10. Đây là **ghi chép kết quả**, chưa có raw log nguyên trạng riêng trong results; T13 không chạy lại. Không dùng true để khẳng định mọi tiên đề dự định của B đều được kiểm |
| Cấu hình riêng có `typed/bto_typed_properties.ttl` | Raw log ghi `isConsistent = false`; 50 ontology/21.835 axiom; một justification 9 axiom | [Log thô](results/protege_typed_hermit_explain.txt); lớp phủ thêm 15 khai báo kiểu (11 object, 4 data) được catalog đưa vào imports closure của B; không chỉ đơn giản nạp một sibling ontology |

Theo hướng dẫn, các alias dễ đọc như `hasMeasurementUnit`/`hasNumericalValue` của B thiếu khai báo kiểu, nên cách OWL API đọc bản nguyên trạng không kích hoạt nhiều equivalence như owlrl xử lý triple. Thêm kiểu trong cấu hình riêng làm chuỗi inverse-functional gộp Length/Width, rồi hai giá trị khác nhau trên thuộc tính functional gây bất nhất. T13 đã đọc chín axiom của log và kiểm 15 khai báo, **không diễn giải false thành kết quả trên B nguyên trạng**.

Cả hai cấu hình vẫn thiếu chemicalsubstance. Một kết quả nhất quán trên tập chưa đầy đủ không chứng minh tập đầy đủ nhất quán; đối với tập typed đã bất nhất, thêm tiên đề theo OWL không loại được mâu thuẫn hiện có. Chưa đánh giá coherence, chưa dùng HermiT như validator hồ sơ BESS hoặc chứng nhận an toàn pin.

### 7. Cách đọc lại và chạy lại phần đã làm

**Đọc lại không chạy inference:** mở expected và JSON/CSV bằng các link trên, lọc `commit=95934b3`, `dataset=combined` hoặc `combined+t08_closure`, rồi chọn `mode`/`figure`. Xem `rows`, `matched`, `missing`, `extra`; không chỉ đọc `row_count_matches` của smoke run cũ.

**Chạy lại query khi cần:** môi trường hiện có là `.venv-bto`, Git trên PATH và các repo `external/bto`, `external/imports_src`. Không cần API/LLM. Script `snapshot_scan.py` mặc định chạy lại quét lịch sử, **ghi đè hai outputs T09**; `--closure` chạy quét lịch sử cộng tập imports và ghi hai outputs có hậu tố `_closure`. Sao lưu results trước khi chạy; lệnh dưới là hướng dẫn, **không thực thi trong T13**:

```powershell
$ErrorActionPreference = 'Stop'
Set-Location -LiteralPath 'D:\Project_3'
$t13ReplayRoot = 'D:\Project_3\research\bto_reproduction'
$t13BackupPath = Join-Path $t13ReplayRoot 'results_before_manual_replay_2026-10-24'
if (Test-Path -LiteralPath $t13BackupPath) {
    throw 'Thu muc backup da ton tai. Chon ten backup moi truoc khi chay.'
}
Copy-Item -LiteralPath (Join-Path $t13ReplayRoot 'results') -Destination $t13BackupPath -Recurse
Get-Command git -ErrorAction Stop | Select-Object Source
& 'D:\Project_3\.venv-bto\Scripts\python.exe' -X utf8 'D:\Project_3\research\bto_reproduction\snapshot_scan.py'
if ($LASTEXITCODE -ne 0) { throw 'Snapshot scan failed; inspect output and preserved results.' }
```

Nếu thật sự cần kiểm tra lại tương tác imports, thêm `--closure` vào lệnh Python sau khi bảo toàn kết quả trước đó; lần OWL RL trước mất khoảng 44 phút. Không gọi kết quả chạy lại là kiểm chứng độc lập bằng engine khác. Muốn kiểm HermiT, dùng catalog/wrapper cùng lệnh trong [hướng dẫn HermiT](protege/HUONG_DAN_HERMIT.md), tách bản nguyên trạng và typed; không thay imports tự động bằng bản web khác.

**Hash đầu ra và chính sách dùng để chốt:** ghi hash cho các artefact nguồn của kết luận, không tạo bản sao bảng expected/actual mới.

| Artefact | SHA-256 ngày 24/10 |
|---|---|
| `paper_expected.json` | `845c6b9d2b230815919408dd939e3f99edd8d99ffbb51a160ebf008b43d02e5a` |
| `snapshot_scan.py` | `1ff395f46f4a1753c7d890156011dcaa44bc28521799f150969b8f2eacb327c2` |
| `results/t08_import_manifest.json` | `f67443d397e386c9c3f079c8098498f7d4b4fc5953e328680f414aef8a0b4de9` |
| `results/t09_snapshot_scan.csv` | `6b25d1a301c8e24767f8d08a46a801955dfaf57d1507af3fa8e03fed2c1121f9` |
| `results/t09_snapshot_rows.json` | `28d974f923c6300f8b76bbfb4073bb72e6d312841a40959e912a7ed4bfae41d9` |
| `results/t09_snapshot_scan_closure.csv` | `27a480828fece8452f2cc9783d1361fdd1818663639ff9da59f817294ec873ed` |
| `results/t09_snapshot_rows_closure.json` | `0da5f04e3643a52fa8a8e3ed635389f5408b0600ca81e0d2086410d340d1ba8e` |
| `results/protege_typed_hermit_explain.txt` | `140cdaf882db71dc581d671634340d6613fc287017a42d1fa3f20bf410e56c38` |

### 8. Kiểm tra T13, đánh giá và bước tiếp theo

Ngày 24/10 đã kiểm tra bằng cách đọc artefact, không chạy lại quét lịch sử hoặc suy luận trên closure:

- So từng record JSON với CSV, tính lại số dòng ghép expected bằng phép đối chiếu chuỗi độc lập: **224 record query** không imports và **240 record** trong output có imports khớp số dòng/`matched`. Output thứ hai chứa lại 224 record và thêm 16 record của cấu hình imports; **không cộng 224 + 240 thành số thí nghiệm khác nhau**. Mỗi CSV còn có một record parse lỗi lịch sử, không tính là query chạy thành công.
- Kiểm 49 blob theo repo/commit/path và 49 bản sao `protege/imports`, hash khớp manifest; 51 tham chiếu có hash rút thành 47 nội dung SHA-256 khác nhau.
- Kiểm bytes B@`95934b3` khớp B hiện tại, checkout upstream sạch; expected còn khớp source PDF hash; đối chiếu hash query, script và outputs.
- Kiểm typed overlay có 11 object/4 data property và raw log có 9 axiom. Không coi đọc log là một lần chạy reasoner mới.
- Giữ nguyên 110 tệp được bảo toàn trước/sau T13 gồm results, queries, cấu hình/TTL Protégé, expected, CQ/data-source registers và các script nghiên cứu.

**Đánh giá:** baseline đủ làm mốc đối chứng có giới hạn cho phần mở rộng, chưa đủ làm tuyên bố tái lập toàn bài hoặc ontology luôn đúng. Lợi ích học thuật đã có là tách sai khác engine, namespace, query, phiên bản và cách OWL API dịch RDF; kết quả không được đổi thành claim BTO yếu hơn một mô hình BESS mới chưa triển khai.

**T13 hoàn thành ở mức báo cáo baseline. Bước tiếp theo — T14:** chọn khoảng 5–8 trường từ nguồn Oxford đã kiểm ở T11, tra định nghĩa/IRI/phiên bản BattINFO hoặc EMMO cho từng trường. Tệp mẫu chỉ là một lượt sạc/xả; không gọi là kết quả characterization trong tệp chính chưa tải. Giữ 740 mAh công bố riêng với điện lượng `q` tích lũy; vị trí đo `T` chưa xác định thì giữ thiếu. Chưa cần tải tệp chính hoặc triển khai LLM.

**Đoạn ngắn có thể dùng trong báo cáo tuần:**

> Em đã chốt báo cáo baseline BTO từ expected, output truy vấn và import manifest đã lưu. Ở chế độ đối chiếu chính, Hình 9 khớp 3/3 dòng, Hình 10 khớp 7/8 và Hình 11 khớp 6/6 theo chính sách hiển thị; Hình 10 còn thiếu đơn vị fA và có thêm HardwareType1. Em phân loại phần đã giải thích, phần chưa rõ và phần chưa chạy, đồng thời tách kết quả HermiT của B nguyên trạng với biến thể thêm khai báo kiểu. Em đã kiểm lại số dòng JSON/CSV, hash nguồn và imports, không sửa baseline để ép khớp. Bước tiếp theo là lập bảng mapping một số trường Oxford sang thuật ngữ BattINFO/EMMO dựa trên định nghĩa và phiên bản.

## T14 — Chọn thuật ngữ cho một bản ghi Oxford (24/10/2026)

### 1. Phạm vi, nguồn và bản ghi được chọn

**Đầu ra T14 là bảng thiết kế mapping 8 nhóm trường, chưa phải TTL pilot hoặc mapping đã được suy luận kiểm chứng.** Dùng một mẫu trong `ExampleDC_C1.mat` đã kiểm ở T11, không tải tệp đặc tính hóa chính và không ghép ontology mới vào baseline BTO.

Nguồn dữ liệu:

- [Readme gốc](../../external/data_src/oxford_v1/readme/Readme.txt): hash `f04c8bdae97e98632b9daeaa7c71631990dbf5ecbf38711347fc470baefc0def`.
- [Tệp mẫu](../../external/data_src/oxford_v1/exampledc_c1/ExampleDC_C1.mat): hash `144cdf5aec7467bcce5445e132495e8477f4e08d9963c221d8ba5d7970a7a97d`.
- [Structure report T11](results/t11_exampledc_c1_structure.json): dùng các giá trị `last` của nhánh `.ch` làm ví dụ cùng một vị trí. Nhánh có 840 phần tử nên vị trí cuối là **index 839 nếu đánh số từ 0**, tương ứng phần tử 840 nếu đánh số từ 1. Đây là chỉ số locator của dự án, không phải một cột index có sẵn trong MAT.
- [Danh mục nguồn DS01](data_sources.csv) chứa DOI, licence ODbL/DbCL và đường truy nguyên. Dataset và luận án Birkl 2017 vẫn cần được trích khi dùng dữ liệu; không gán licence dữ liệu thành licence ontology.

Các giá trị tại `.ch[839]` theo report T11: `t=189322 s`, `v=4.19986 V`, `i=1482.74 mA`, `q=345.193 mAh`, `T=40.663 °C`. T14 kiểm lại hash MAT/Readme và đọc report đã có; **không tuyên bố đã giải mã lại MAT hoặc kiểm một phép đo mới**. Đây là mẫu của đoạn sạc theo tải, không phải kết quả đặc tính hóa sau 100 chu kỳ hay dung lượng đầy đủ.

Tên `ExampleDC_C1` là biến/tên tệp; README chưa cho ánh xạ tường minh tới một Cell ID/serial. Không tự hiểu `C1` là cell số 1 hoặc 1-C. Phần ExampleDC mô tả sạc **2-C**; phần tệp chính mới có phép đo 1-C/pseudo-OCV.

### 2. Phiên bản thuật ngữ được chọn

Chọn các nguồn đã có trong repo khóa của T08, **không chọn latest từ web**. Việc tra nguồn trực tuyến chỉ dùng để đối chiếu nguồn chính thức; các IRI/định nghĩa bên dưới được đọc từ đúng nội dung Git đã khóa. Đây là lựa chọn cho pilot, không phải chứng minh chúng là release dùng trong bài Clark 2022 hay toàn bộ dependencies tương thích với BTO.

| Mã nguồn | Ontology/module, phiên bản | Commit và vị trí nguồn |
|---|---|---|
| B09 | Battery Domain Ontology, `0.9.0-beta`; ontology IRI `https://w3id.org/emmo/domain/battery/battery` | `1b4e96c0667ed86d5e1e30d2ba4ef6f8a7937cb5`, [battery.ttl cục bộ](protege/imports/domain-battery/1b4e96c066/battery.ttl); [Git nguồn](https://github.com/emmo-repo/domain-battery/blob/1b4e96c0667ed86d5e1e30d2ba4ef6f8a7937cb5/battery.ttl) |
| EC12 | Electrochemical quantities, `0.12.1-beta`; ontology IRI `https://w3id.org/emmo/domain/electrochemistry/electrochemicalquantities` | `e6edd0f75c6add4937248abc204934e9c121034b`, [bản cục bộ](protege/imports/domain-electrochemistry/e6edd0f75c/electrochemicalquantities.ttl); [Git nguồn](https://github.com/emmo-repo/domain-electrochemistry/blob/e6edd0f75c6add4937248abc204934e9c121034b/electrochemicalquantities.ttl) |
| E7 | EMMO ISQ, `1.0.0-beta7`; version IRI `https://w3id.org/emmo/1.0.0-beta7/disciplines/isq` | `515f2663708bd7017abe614c3017cde66e027dc7`, [isq.ttl cục bộ](protege/imports/EMMO/515f266370/disciplines/isq.ttl); [Git nguồn](https://github.com/emmo-repo/EMMO/blob/515f2663708bd7017abe614c3017cde66e027dc7/disciplines/isq.ttl) |
| U7 | Các module đơn vị EMMO cùng commit E7 | `disciplines/units/siunits.ttl`, `prefixedunits.ttl`, `siacceptedunits.ttl`; chỉ đọc blob Git, chưa nạp vào baseline hoặc tạo bản sao module mới |
| DC/PROV | DCMI Metadata Terms, bản tài liệu 20/01/2020; PROV-O Recommendation 30/04/2013 | [DCMI identifier](https://www.dublincore.org/specifications/dublin-core/dcmi-terms/#identifier), [PROV-O](https://www.w3.org/TR/2013/REC-prov-o-20130430/). Dùng cho định danh record/provenance, không thay khái niệm vật lý bằng metadata |

Namespace dùng trong phần dưới: `battery:` = `https://w3id.org/emmo/domain/battery#`; `ec:` = `https://w3id.org/emmo/domain/electrochemistry#`; `emmo:` = `https://w3id.org/emmo#`; `dcterms:` = `http://purl.org/dc/terms/`; `prov:` = `http://www.w3.org/ns/prov#`.

**Không dùng nhãn như IRI:** ví dụ nhãn BatteryCell có IRI UUID, không tự viết `battery:BatteryCell`. Các mã Kxx dưới đây chỉ là ID tham chiếu của bảng thiết kế, không phải lớp ontology mới.

### 3. Danh mục khái niệm và căn cứ nghĩa

Định nghĩa được diễn giải ngắn bằng tiếng Việt từ annotation của nguồn khóa; đây chưa phải bản dịch chuẩn được cộng đồng ontology duyệt.

| Mã | Nhãn / IRI chính xác | Nghĩa đã đối chiếu và vai trò | Nguồn |
|---|---|---|---|
| K01 | BatteryCell — `battery:battery_68ed592a_7924_45d0_a108_94d6275d57f0` | Đơn vị điện hóa chức năng cơ bản gồm điện cực, điện ly, vỏ, đầu cực và thường có separator. Chọn cấp cell, không phải module/pack | B09 |
| K02 | PouchCell — `battery:battery_392b3f47_d62a_4bd4_a819_b58b09b8843a` | Cell có vỏ pouch; nguồn có cạnh `rdfs:subClassOf` tới K01. README mô tả pouch nên phù hợp loại đối tượng ở cấp nghiên cứu | B09 |
| K03 | Capacity — `ec:electrochemistry_791c1915_a791_4450_acd8_7f94764743b5` | Điện lượng cell/battery có thể cung cấp dưới điều kiện xác định. Chỉ dùng làm khái niệm ứng viên của phát biểu dung lượng, không đồng nhất mọi q với capacity | EC12 |
| K04 | RatedCapacity — `ec:electrochemistry_9b3b4668_0795_4a35_9965_2af383497a26` | Dung lượng được xác định dưới điều kiện quy định và do nhà sản xuất công bố. README chưa đủ để khẳng định 740 mAh đáp ứng các yếu tố này; **chưa chọn để gán kiểu** | EC12 |
| K05 | Voltage — `emmo:EMMO_17b031fb_4695_49b6_bb69_189ec63df3ee` | Hiệu điện thế giữa hai điểm; phù hợp đại lượng v [V]. Không gán thành nominal voltage/OCV khi nguồn chưa nói | E7 |
| K06 | ElectricCurrent — `emmo:EMMO_c995ae70_3b84_4ebb_bcfc_69e6a281bb88` | Dòng điện tích; phù hợp i [mA]. Giữ giá trị có dấu và ngữ cảnh nhánh | E7 |
| K07 | ElectricCharge — `emmo:EMMO_1604f495_328a_4f28_9962_f4cc210739dd` | Khái niệm điện tích/điện lượng tổng quát. Với q, chỉ chọn quantity kind tổng quát, bổ sung vai trò “điện lượng tích lũy trong nhánh” ở metadata ứng dụng; không khẳng định lớp này tự mã hóa được quá trình tích phân | E7 |
| K08 | Time — `emmo:EMMO_d4f7d378_5e3b_468a_baa1_a7e98358cda7` | Đại lượng thời gian, có thể diễn giải như số đọc đồng hồ; phù hợp t [s] nhưng chưa xác định gốc thời gian. Không ép thành ngày/UTC | E7 |
| K09 | CelsiusTemperature — `emmo:EMMO_66bc9029_f473_45ff_bab9_c3509ff37a22` | Ứng viên nhiệt độ Celsius. Annotation bản beta7 nhấn mạnh tính tương đối và hạn chế so với nhiệt độ nhiệt động; cần xem cùng đơn vị K14 trước khi dùng cho số đọc T | E7; **tạm giữ** |
| K10 | Identifier — `dcterms:identifier` | Định danh không nhập nhằng trong một ngữ cảnh. Chọn cho record do dự án đặt tên, không biến locator thành serial cell | DC |

Trong EC12 được khảo sát không thấy lớp có prefLabel chính xác `NominalCapacity`, `CumulativeCapacity` hoặc `NetCapacity`; không suy ra các thuật ngữ này không tồn tại ở mọi phiên bản. Không lấy lớp từ tài liệu latest rồi gán rằng đã có trong EC12.

### 4. Bảng mapping 8 nhóm trường

“Chọn” nghĩa là có căn cứ ở mức thiết kế; không phải đã tạo cá thể, chạy query hay reasoner. Hai mục giữ thiếu vẫn là đầu ra hợp lệ của T14.

| ID | Trường nguồn / giá trị minh họa | Khái niệm và đơn vị chọn | Lý do, phạm vi và trạng thái |
|---|---|---|---|
| F01 | Locator `ExampleDC_C1.ch[839]`; MAT hash + branch + index | K10 cho record, ví dụ ID cục bộ `oxford-v1:ExampleDC_C1:ch:839` | **Chọn.** ID do dự án tạo, không phải cột/serial của nguồn; phải đi với MAT hash. Định danh model Kokam không được dùng thay ID cell vật lý |
| F02 | README: pouch cell; model `SLPB533459H4` | K02/K01 cho loại đối tượng trong mô tả nghiên cứu; model giữ chuỗi theo nguồn | **Chọn ở cấp loại.** Chưa biết record thuộc cá thể/serial nào; không gán `Cell1`, chemistry hoặc liên kết với BYD từ tên tệp |
| F03 | README: `740 mAh` của 8 cell | K03 là ứng viên; K04 chưa đủ căn cứ; đơn vị K13 | **Giữ phát biểu nguồn, tạm chưa gán RatedCapacity.** Nhãn ứng dụng dự kiến là `study_reported_capacity`; không khẳng định manufacturer-rated, nominal theo tiêu chuẩn hay measured capacity. Không ghép vào số đọc `.ch[839]` như giá trị đồng thời được đo |
| F04 | `.ch.v[839] = 4.19986 V` | K05 + K11 | **Chọn.** Giá trị v trong nhánh sạc ở locator xác định; không suy thành điện áp danh định hoặc điện áp hở mạch |
| F05 | `.ch.i[839] = 1482.74 mA` | K06 + K12 | **Chọn.** Số đo theo tệp, khác dòng đặt danh định 1480 mA trong README; không thay một giá trị bằng giá trị kia |
| F06 | `.ch.q[839] = 345.193 mAh` | K07 tổng quát + K13; vai trò tích lũy của nhánh giữ riêng | **Chọn có điều kiện ngữ cảnh.** q có gốc theo nhánh, nhánh dc có thể âm; không lấy trị tuyệt đối/điểm cuối làm dung lượng đầy đủ, không chia cho 740 để báo SoH |
| F07 | `.ch.t[839] = 189322 s` | K08 + K15 | **Chọn.** Giữ số đọc đồng hồ có gốc chưa rõ; không tự trừ t đầu để thay raw t hoặc diễn giải thành Unix time |
| F08 | `.ch.T[839] = 40.663 °C`; README có buồng 40 °C | K09/K14 là ứng viên chưa chốt, raw T và unit text vẫn được giữ | **Tạm giữ gán kiểu chính thức.** T chưa rõ là nhiệt độ cell hay buồng; chú giải Celsius beta7 cần review. 40.663 không được tự sửa thành 40 hoặc dùng thay setpoint; chưa gán BTO AmbientTemperature |

Tổng: **6 nhóm có lựa chọn dùng được trong thiết kế, 2 nhóm còn giữ quyết định gán kiểu (F03/F08)**. F02 chưa giải quyết định danh cá thể; F06 chỉ là mapping quantity kind có điều kiện. Đây là coverage của bảng thiết kế 8 trường, **không phải accuracy, số CQ đạt hoặc số bản ghi RDF đã kiểm chứng**.

### 5. Đơn vị: IRI lớp, version và điểm cần review

Các IRI sau có khai báo `owl:Class` trong đúng commit E7. Chúng không phải cá thể đơn vị dùng chung mặc định, cũng không phải IRI được tự suy ra từ nhãn. Chỉ tra thêm module cùng phiên bản bằng `git show`; **không thay import manifest T08 hoặc nạp các module này vào B**.

| Mã | Nhãn / IRI | Căn cứ và quyết định | Module U7 |
|---|---|---|---|
| K11 | Volt — `emmo:Volt` | Đơn vị hiệu điện thế; symbol V, restriction nguồn cũng có V. Chọn cho v | `siunits.ttl` |
| K12 | MilliAmpere — `emmo:MilliAmpere` | Symbol mA; restriction có hệ số 0,001 với Ampere. Chọn cho i, giữ raw mA | `prefixedunits.ttl` |
| K13 | MilliAmpereHour — `emmo:MilliAmpereHour` | Định nghĩa đơn vị là tích milliampere × hour; hệ số nguồn 3,6 theo hệ SI. Phù hợp raw mAh nhưng **đơn vị không xác định q là capacity** | `prefixedunits.ttl`; đối chiếu AmpereHour trong `siacceptedunits.ttl` |
| K14 | DegreeCelsius — `emmo:DegreeCelsius` | Elucidation beta7 ghi chỉ dùng biểu diễn chênh lệch nhiệt độ, trong khi comment lại mô tả cả số đọc trên thang Celsius. **Tạm giữ cách gán kiểu**, không làm như chú giải hoàn toàn nhất quán | `siunits.ttl` |
| K15 | Second — `emmo:Second` | Symbol/restriction s, lớp đơn vị thời gian. Chọn cho t; không cung cấp gốc thời gian | `siunits.ttl` |

Version IRI phải đọc nguyên văn từ từng module:

- `siunits.ttl`: `https://w3id.org/emmo/1.0.0-beta7/disciplines/units/siunits`.
- `prefixedunits.ttl`: **`https://w3id.org/emmo/1.0.0-beta7/disciplines/prefixedunits`**, không có `/units/` dù đường tệp có. Không tự “sửa” IRI theo đường tệp.
- `siacceptedunits.ttl`: `https://w3id.org/emmo/1.0.0-beta7/disciplines/units/siacceptedunits`.

Với F08, pilot có thể giữ `rawValue=40.663`, `rawUnitText="degC"` theo README cùng nguồn, còn vị trí cảm biến/type interpretation để thiếu; chưa đổi Kelvin hoặc import release mới để lấp gap. Nếu chọn biểu diễn chính thức sau review thì ghi version mới và lý do; không sửa source beta7.

### 6. Provenance, quan hệ và ranh giới với BTO

Quy ước thiết kế cho T15, **chưa triển khai TTL trong T14**:

- Record trích từ MAT được mô tả là thông tin dẫn xuất, nối `prov:wasDerivedFrom` tới source-file entity. PROV-O định nghĩa quan hệ dẫn xuất giữa các entity; **không dùng nó để nói cell vật lý được tạo ra từ file**.
- Mỗi số đọc gắn locator gồm MAT hash, biến/nhánh, index, raw value/unit, và liên kết README chứa định nghĩa trường. Giá trị nghiên cứu công bố 740 mAh lấy từ README, không giả làm trường đo trong MAT.
- Các tên dự kiến như `rawValue`, `rawUnitText`, `quantityKind`, `unitClass`, `sourceLocator`, `valueOrigin` là **trường ứng dụng cần khai báo riêng nếu dùng**, không phải nhãn alias được cho là có sẵn trong BattINFO. Các status/source của diễn giải cũng không được gọi là số đo gốc.
- Nếu pilot dùng `quantityKind`/`unitClass` tham chiếu tới IRI lớp trong bảng, phải ghi đây là lớp metadata của ứng dụng, **không phải đã có một EMMO instance model hoàn chỉnh**. Không tự tạo `owl:equivalentClass`/`equivalentProperty` giữa tên trường CSV và lớp/predicate ontology.
- Không dùng chung một cá thể measurement unit qua `hasMeasurementUnit` cho nhiều quantity rồi tuyên bố không có hệ quả; T13 đã cho thấy chuỗi inverse functional có thể gộp quantity. Thiết kế cá thể/quan hệ metrology đầy đủ cần review riêng; bảng T14 chỉ xác định loại đại lượng và lớp đơn vị.
- BTO cung cấp ngữ cảnh method/sample/device/environment/data; các lớp như TimeData/VoltageData là lớp dữ liệu, **không tự tương đương** Time/Voltage là đại lượng. Với mẫu Oxford, không sửa use case separator gốc hoặc gộp closure để ép tái sử dụng toàn bộ BTO.
- BYD là hồ sơ stack/pack độc lập; chưa có nguồn để nối cell Oxford vào thành phần BYD. Không có bằng chứng hiệu chuẩn hoặc vị trí cảm biến thì giữ thiếu, không suy từ model tester hoặc giá trị T gần 40 °C.

### 7. Khóa nguồn thuật ngữ và kiểm tra T14

| Nội dung nguồn | SHA-256 |
|---|---|
| B09 `battery.ttl` | `955e72b8c8ea80e2310a362ef814caa5934ee1272fe0f88173406a1b834d0884` |
| EC12 `electrochemicalquantities.ttl` | `3ca8c5c7010abf527ac37ef1b36ca38e0359a05c3668c8b5f2543952716f0566` |
| E7 `disciplines/isq.ttl` | `a81213f2f1373bc6995f583c14265360665e00186dfffa4d7ff3b02bcb598bfa` |
| U7 `siunits.ttl` | `4aeab026387cfa23444c6cafe1b22cf42c7fb80d6fdd13508af75b0d75fd0bfd` |
| U7 `prefixedunits.ttl` | `0085f0a789d3773f4cc5c71c27549e32054bdb2d7a8cc8772da5fd07bf6139ff` |
| U7 `siacceptedunits.ttl` | `e36d8fab08c0efdb1b1b339695bd8e66dc561fb8ff579bdf699c94aed5da44bd` |

Các tệp U7 đọc từ repo `external/imports_src/EMMO` bằng `git show 515f2663708bd7017abe614c3017cde66e027dc7:disciplines/units/<ten-tep>`. Nguồn trực tuyến có pin: [siunits](https://github.com/emmo-repo/EMMO/blob/515f2663708bd7017abe614c3017cde66e027dc7/disciplines/units/siunits.ttl), [prefixedunits](https://github.com/emmo-repo/EMMO/blob/515f2663708bd7017abe614c3017cde66e027dc7/disciplines/units/prefixedunits.ttl), [siacceptedunits](https://github.com/emmo-repo/EMMO/blob/515f2663708bd7017abe614c3017cde66e027dc7/disciplines/units/siacceptedunits.ttl). Dùng commit/path/hash để truy lại, không cần lưu một bản register trùng với bảng này.

Đã kiểm tra: thuật ngữ lớp/label/definition và cạnh PouchCell subclass BatteryCell trong nguồn khóa; version IRI từ từng header; đơn vị qua class/symbol/restrictions; giá trị cùng vị trí `.ch[839]` từ report; hash MAT/Readme và tệp nguồn. Không dựa duy nhất vào nhãn, kết quả tìm kiếm hoặc tài liệu latest.

Giữ nguyên **113 tệp** được bảo toàn trước/sau bước này gồm dữ liệu nguồn đã tải, script/results, query, config/TTL Protégé và registers. Không thêm dependency runtime, không sửa upstream hoặc tạo ontology/RDF instance trong T14. Kiểm tra này xác nhận tính truy nguyên của lựa chọn, **chưa xác nhận mapping đủ ngữ nghĩa OWL, coherence, đơn vị đo đúng vật lý hoặc giảng viên đã duyệt**.

### 8. Kết luận và task tiếp theo

**T14 hoàn thành ở mức bảng mapping có căn cứ và các quyết định còn thiếu rõ ràng.** Đã giải quyết việc tra thuật ngữ cho q ở cấp đại lượng tổng quát; chưa giải quyết trọn vẹn vai trò điện lượng tích lũy hoặc gán lớp Celsius. “740 mAh danh định” trong ghi chép cũ được hiểu thận trọng hơn: README nêu một thông số dung lượng, chưa đủ điều kiện chứng nhận RatedCapacity.

**T15 tiếp theo:** tạo pilot riêng bằng dữ liệu đã tải, ưu tiên các trường F01/F02/F04/F05/F06/F07; F03/F08 giữ phát biểu/raw value có status chưa chốt. Dùng một locator rõ ràng, provenance đúng chủ thể và expected độc lập cho query; không gọi pilot là ontology BESS hoàn chỉnh. Nếu import chưa tương thích, làm lớp metadata pilot có tham chiếu thuật ngữ, giữ liên kết BTO ở bảng thiết kế và công bố giới hạn; chưa ép merge để đóng task.

**Đoạn ngắn có thể dùng trong báo cáo tuần:**

> Em đã chọn 8 nhóm trường từ dữ liệu mẫu Oxford và đối chiếu thuật ngữ với các phiên bản Battery Domain Ontology, electrochemistry và EMMO đã khóa. Em xác định được IRI cho cell dạng pouch, điện áp, dòng điện, điện lượng, thời gian và các đơn vị tương ứng. Điện lượng q được giữ là giá trị tích lũy của đoạn sạc/xả, không đồng nhất với dung lượng đầy đủ; thông số 740 mAh chưa được gán RatedCapacity vì thiếu căn cứ điều kiện và công bố nhà sản xuất. Với nhiệt độ T, em giữ giá trị nguồn và đánh dấu cần làm rõ vị trí cảm biến cùng cách dùng thuật ngữ Celsius. Bước tiếp theo là dựng một pilot RDF nhỏ có nguồn và query kiểm tra theo bảng mapping này.

## T15 — Pilot RDF có provenance từ mẫu Oxford (28/10/2026)

**Đã chạy pilot metadata riêng**, không merge BTO/import closure hoặc dựng instance model EMMO đầy đủ. [README pilot](pilot/README.md) ghi cách chạy, attribution và giới hạn; [TTL](pilot/oxford_sample.ttl), [query](pilot/inspect_record.rq), [expected độc lập](pilot/expected.json), [kiểm tra](pilot/verify_pilot.py) và [report chạy](pilot/results/verification.json) là bộ đầu ra thực thi.

### Đối tượng và thông tin thực sự biểu diễn

- Một record có ID ứng dụng `oxford-v1:ExampleDC_C1:ch:839`, dẫn tới **mô tả nhóm cell trong nghiên cứu**. Physical Cell ID/serial chưa biết; không tạo cell số 1 từ tên C1. `subjectKind` trỏ tới lớp PouchCell của phiên bản khóa, chưa khẳng định một cá thể pin được định danh.
- Năm số đọc cùng vị trí MAT: t = 189322 s, v = 4.19986 V, i = 1482.74 mA, q = 345.193 mAh, T = 40.663 degC. Một phát biểu **study_capacity = 740 mAh** lấy từ README, gắn với mô tả đối tượng, không làm như số đo thứ sáu của cùng index.
- `q` là điện lượng tích lũy theo nhánh; T và 740 mAh giữ trạng thái chưa chốt diễn giải. T chưa có quantity kind/unit class, còn 740 chỉ có lớp đơn vị mAh; không có type RatedCapacity hoặc phép tính SoH.
- Record/assertion thông tin được `prov:wasDerivedFrom` file; không nói cell vật lý được chế tạo từ file. Từng phát biểu có source hash/locator và README làm nguồn định nghĩa trường. 40 °C của buồng là context nghiên cứu riêng, không sửa số đọc 40.663.

Các predicate `quantityKind`, `unitClass`, `rawValue`… là vocabulary ứng dụng được khai báo rõ, tham chiếu IRI lớp đã tra ở T14. **Không dùng tham chiếu lớp như bằng chứng đã dựng EMMO instance model**, không thêm sameAs/equivalentClass hoặc shared unit individual qua hasMeasurementUnit.

### Kiểm tra và kết quả chạy

| Kiểm tra | Kết quả | Phạm vi kết luận |
|---|---|---|
| Parse/query bằng rdflib 7.6.0, không inference/network | **139 triple, 1 record, 6 dòng khớp expected** | Chạy được lớp metadata và truy vết nguồn; không xác thực vật lý |
| Đọc trực tiếp MAT bằng [check_mat_source.py](pilot/check_mat_source.py) | **5/5 số đọc khớp expected**, nhánh có 840 mẫu | Report tại [mat_source_check.json](pilot/results/mat_source_check.json); SciPy 1.14.1/NumPy 2.4.6 có cảnh báo dải hỗ trợ, được giữ trong report. Không lấy việc đọc được làm bằng chứng mọi xử lý SciPy đúng |
| IRI/class source | **9 lớp tham chiếu** có khai báo class trong **5 tệp nguồn khóa commit/hash** | Các bản nguồn nằm ở [term_sources.json](pilot/term_sources.json); chỉ phục vụ lookup, không nạp imports |
| Ba ca lỗi trên graph copy | Cả ba bị kiểm tra từ chối | q bị gán RatedCapacity; mất provenance của v; T bị ghi đã resolved. Đây là negative checks của pilot, không phải bộ benchmark/validator BESS |

Expected được chép riêng từ T11/README trước khi đọc output RDF; script nguồn đọc lại số thực trong MAT, không đọc TTL để tạo expected. Giá trị decimal trong TTL là bản chép có provenance của dự án; raw MAT được giữ nguyên. Các ca lỗi là **synthetic chỉ trên graph copy**, không gọi là lỗi thật trong dữ liệu Oxford.

**T15 hoàn thành theo tiêu chí pilot nhỏ và giới hạn phụ thuộc trong kế hoạch.** Chưa có mô hình BESS tích hợp, SHACL, oracle chuyên gia, thí nghiệm LLM hoặc kết quả capacity characterization từ tệp chính. Không tải thêm dataset, không thay baseline và chưa chạy lại inference dài của T10.

## T16 — Đóng gói và báo cáo giai đoạn (28/10/2026)

### Phạm vi gói và cách chạy lại

Đầu ra gói là `bao_cao/BTO/Project3_BTO_pilot_2026-10-28.zip`; report giai đoạn tại [báo cáo 28/10](../../bao_cao/BTO/2026-10-28_bao_cao_tuan.md), **muộn một ngày so với mốc 27/10**, không ghi là đã nộp. Gói giữ cấu trúc đường dẫn nguồn cần thiết, source attribution, expected, query, results, bản sao imports/catalogs, mapping notes, kế hoạch và hướng dẫn; không chứa API key, toàn bộ Git history hoặc dữ liệu nội bộ.

- [PACKAGE_README.md](PACKAGE_README.md) là điểm vào của gói; file manifest tại root gói ghi path/size/SHA-256. `verify_stage_package.py` kiểm tính toàn vẹn, không tự inference.
- [replay_saved_baseline.py](replay_saved_baseline.py) kiểm B + 49 bản sao imports theo hash; tùy chọn chạy **một mode/cấu hình** từ file local, ghi ra thư mục mới. Không cần repo Git hoặc tải imports để replay phần được đóng gói. Thí nghiệm lịch sử đầy đủ vẫn cần repo/refs nếu chạy snapshot_scan.py gốc.
- Đã chạy lại **B riêng + RDFS strict literals** bằng script replay mới, output mới ở [verification replay](results/t16_replay_strict_2026-10-28/verification.json): Hình 9 trả 3, khớp 3/3; Hình 10 trả 9, khớp 7/8; Hình 11 trả 6, khớp 6/6. Biến thể Hình 11 cũng 6/6. Không ghi đè results 07/10/T09/T10.
- Gói có raw MAT/README, five pinned term-source files, B/root/individuals, local import copies và query/results. Không đóng gói Python môi trường, scipy hoặc jar HermiT. Chạy offline sau khi đã cài các dependencies khóa; source-check MAT/HermiT là workflow có môi trường riêng được mô tả rõ.

### Tiến độ và việc còn lại

Sau T15–T16, **14/16 task của checklist giai đoạn đầu hoàn thành theo phạm vi tương ứng**. T07/T12 còn mở ở khâu **nộp/xác nhận báo cáo**, dù bản nội dung đã có; không tự đánh dấu đã nộp thay người thực hiện. T08 đóng ở mức điều tra và T13 đóng ở mức báo cáo baseline, không đổi thành import closure/tái lập đầy đủ.

**14/16 = 87,5% chỉ là tỷ lệ checkbox của giai đoạn đầu, không phải 87,5% toàn Project 3.** Kế hoạch cả kỳ còn 10 mốc đầu ra sau mốc 27/10: 03/11, 10/11, 17/11, 24/11, 01/12, 08/12, 15/12, 22/12, 29/12 và 31/12. Đây là mốc lịch, chưa phải 10 task bằng nhau về khối lượng. Trọng tâm tiếp theo: chốt CQ/context/evidence schema, mô hình tham chiếu BESS và liên kết bằng chứng; rồi SHACL/validator, benchmark/oracle, hỏi đáp LLM, thực nghiệm và báo cáo.

Baseline và pilot đã có code/output; mapping còn ở lớp metadata và schema ứng dụng tối thiểu. Chưa có bằng chứng triển khai toàn bộ BESS ontology/validator/LLM; cần giảm claim thay vì dùng smoke checks làm kết quả đánh giá học thuật.
