# Pilot Oxford — T15, 28/10/2026

Một record thông tin từ `ExampleDC_C1.ch[839]` (index dự án từ 0), gồm năm giá trị MAT và một phát biểu 740 mAh riêng lấy từ README. Đây là **lớp metadata ứng dụng tham chiếu thuật ngữ BattINFO/EMMO**, không phải instance model EMMO đầy đủ, ontology BESS, validator hoặc phép kiểm định vật lý.

## Chạy offline

Tại thư mục dự án hoặc thư mục giải nén gói T16:

```powershell
& '.venv-bto\Scripts\python.exe' -X utf8 'research\bto_reproduction\pilot\verify_pilot.py'
```

Máy khác: tạo môi trường và cài `research/bto_reproduction/requirements.lock.txt`, rồi gọi Python môi trường đó. Không cần API, GPU, Git hay mạng để chạy pilot khi các tệp trong gói đã có. Script ghi `pilot/results/query_rows.json` và `verification.json`; có thể chọn thư mục output riêng bằng `--out <path>`.

- `oxford_sample.ttl`: dữ liệu và khai báo vocabulary ứng dụng tối thiểu, không `owl:imports`.
- `inspect_record.rq`: trả record, phạm vi đối tượng, quantity kind, giá trị/đơn vị raw, nguồn/locator và trạng thái chưa rõ.
- `expected.json`: chép tay độc lập từ report T11/README, không sinh từ output query.
- `reference_terms/` và `term_sources.json`: bản nguồn đúng commit/hash phục vụ tra nghĩa và kiểm class IRI; không tự nạp closure. Licence CC BY 4.0 được khai báo tại header các ontology; các repo/commit/URL đã lưu để attribution.
- `check_mat_source.py`: đọc lại MAT độc lập, yêu cầu SciPy. `.venv-bto` không có SciPy; lần chạy 28/10 dùng Python hệ thống 3.13 có SciPy 1.14.1/NumPy 2.4.6, có cảnh báo ngoài dải hỗ trợ. Kết quả/warning nằm tại `results/mat_source_check.json`. So năm giá trị với expected ở sai số 1e-9; không coi việc đọc được là xác nhận mọi phép xử lý SciPy đúng.

## Kết quả và giới hạn

RDF/query được kiểm với sáu dòng expected; ba biến thể chỉ trên graph copy phải bị từ chối: gán q thành RatedCapacity, mất nguồn, và báo nhiệt độ đã chốt dù chưa có căn cứ. Đây là smoke/negative checks của một pilot, không phải precision/recall hay benchmark độc lập.

`p:subjectKind`/`quantityKind`/`unitClass` trỏ tới IRI lớp; không dùng `rdf:type` để giả làm cá thể quantity/unit hoàn chỉnh. Đối tượng là **mô tả nhóm cell nghiên cứu**, physical Cell ID chưa biết. Record và các phát biểu thông tin có provenance từ file; không nói cell được sinh ra từ file. Mô hình pouch được README hỗ trợ nhưng chưa có serial gắn với record. Không tạo Cell1 từ tên C1.

`study_capacity=740 mAh` có nguồn README, không phải số đo cùng index, không gán RatedCapacity. `q=345.193 mAh` là điện lượng tích lũy trong nhánh sạc, không phải dung lượng đầy đủ/SoH. `T=40.663 degC` giữ raw và thiếu quantity kind/unit class; 40 °C của buồng là ngữ cảnh nghiên cứu riêng. Giá trị số decimal trong RDF là bản chép của dự án, không phải byte serialization của MAT. `degC` là cách ghi text đơn vị trong ứng dụng dựa trên README, không phải cột mã đơn vị sẵn có trong MAT.

Nguồn Oxford: DOI https://doi.org/10.5287/bodleian:KO2kdmYGg ; yêu cầu dẫn thêm Christoph R. Birkl, *Diagnosis and Prognosis of Degradation in Lithium-Ion Batteries*, University of Oxford, 2017. ODbL 1.0 cho database và DbCL 1.0 cho contents theo README gốc được giữ trong gói. BYD không liên kết vật lý với các cell Oxford. Tệp characterization chính chưa tải.
