# Phòng mô phỏng 3D BTO + BattINFO

Mở `index.html` bằng Edge/Chrome. Tất cả tài nguyên nằm tại chỗ; không cần mạng, API, GPU, server hoặc thiết bị. Demo hiển thị **kết quả do Python tính trước**, không chạy optimizer khi đổi tab trong trình duyệt. Các bộ số không được gán cho cell Oxford hoặc thiết bị BYD.

## Thao tác trong khoảng 3 phút

1. Ở **Metadata đầy đủ**, so sánh ba dòng kết quả: giống nhau về vận hành. Kéo để xoay 3D, cuộn để phóng to. Chạy hoặc kéo thanh thời gian để xem công suất và SOC.
2. Chọn **Khác đơn vị** rồi đổi giữa Raw / Chuẩn hóa / RDF: raw đọc nhiệt độ °F như °C và dừng cả bốn rack; hai chế độ chuẩn hóa cho cùng kết quả. Đây là lỗi đọc dữ liệu, không phải chứng minh RDF tốt hơn mọi rule-base.
3. Chọn **q chưa phải dung lượng** và chọn Rack 4 trong bảng bằng chứng: electric charge chưa đủ để trở thành energy capacity kWh. Đọc cùng SOC cuối, điện chưa cấp và chi phí; hóa đơn raw thấp hơn không xác lập nó tối ưu hơn.
4. Chọn **Sai đối tượng / quá hạn** và Rack 3: nhiệt độ khí buồng cũ không được dùng thay nhiệt độ bề mặt module. Raw có các yêu cầu bị interlock chặn; baseline mạnh và RDF đều từ chối rack trước khi lập lịch.

## Thiết kế và phép so sánh

- Cùng plant tổng hợp 4 rack × 20 kWh, ±8 kW/rack; một ngày 96 bước × 15 phút; hiệu suất mỗi chiều 0,95; SOC từ 10% đến 90%; ban đầu 50%. Bề mặt rack bình thường 27/29/31/33 °C; riêng Rack 3 ở kịch bản sai ngữ cảnh là 58 °C. Ngưỡng nhiệt interlock giả định 45 °C.
- Cùng phụ tải, PV, giá điện và giới hạn lưới 28 kW. Hồ sơ được sinh giải tích, không có nhiễu ngẫu nhiên. Seed/nhãn fixture là `20261028`; thời điểm tham chiếu cố định `2026-10-28T01:00:00Z`.
- Cùng một hàm `plan_dispatch`: quy hoạch động lùi 41 mức SOC 10–90%, bước 2 điểm phần trăm. Năng lượng và công suất được gộp theo tỷ trọng dung lượng đã khai báo. SOC mục tiêu cuối 50%. Hàm mục tiêu: tiền điện + 0,025 USD/kWh throughput AC + 5 USD/kWh chưa cấp. Giá mua 0,10/0,18/0,31 USD/kWh theo giờ; không bán điện. Không sạc pin khi phải bỏ tải để cấp điện sạc.
- Đây là tối ưu toàn cục **trên lưới trạng thái rời rạc đã khai báo**. Không phải optimum liên tục, electrochemical model, degradation model, optimizer của hai bài hay bộ điều khiển BESS đã kiểm định. Residual unserved của nominal khoảng 0,130 kWh tồn tại trong mô hình/lưới rời rạc này.
- `raw` là baseline yếu: số vendor được coi sẵn kWh/kW/°C, không kiểm ngữ cảnh. `normalized` là baseline mạnh JSON: có cùng unit conversion, semantic-kind, provenance, entity/scope, freshness và missingness checks như RDF. `ontology` thực sự tạo graph và chạy SPARQL để nối các trường ấy, rồi dùng chung validator và optimizer.
- Các arithmetic conversion và quy tắc validation là **code ứng dụng**, không được suy ra tự động từ OWL. Không có full reasoner hoặc import closure. BTO/EMMO/BattINFO cung cấp các tham chiếu thuật ngữ đã kiểm trong snapshot khóa version.
- Oracle plant được định nghĩa độc lập trong `physical_oracle`, không lấy từ cấu hình adapter. Oracle áp giới hạn vật lý/interlock cho từng yêu cầu; ledger đếm riêng yêu cầu vi phạm trước interlock và vi phạm sau interlock. Trạng thái sau interlock, energy balance, SOC, nhiệt và công suất được kiểm lại bằng test độc lập.

## Kết quả đã chạy

Mỗi chế độ dùng 96 bước; tổng 4 kịch bản × 3 chế độ = 12 lượt, 1.152 bước ngày và 4.608 rack-step. Số dưới đây làm tròn; dùng `metrics.csv`/`results.json` để đọc chính xác.

| Kịch bản | Chế độ | Tiền điện USD | Chưa cấp kWh | Yêu cầu vi phạm | Rack tạm dừng | SOC cuối lệch tối đa |
|---|---|---:|---:|---:|---:|---:|
| Đầy đủ | Cả 3 | 66,374 | 0,130 | 0 | 0 | 0 điểm % |
| Khác đơn vị | Raw | 71,392 | 24,854 | 0 | 4 | 0 điểm % |
| Khác đơn vị | Chuẩn hóa = RDF | 66,374 | 0,130 | 0 | 0 | 0 điểm % |
| q chưa chốt capacity | Raw | 66,400 | 0,668 | 8 | 0 | 24 điểm % |
| q chưa chốt capacity | Chuẩn hóa = RDF | 67,054 | 0,392 | 0 | 1 | 0 điểm % |
| Sai đối tượng/quá hạn | Raw | 68,192 | 1,152 | 68 | 0 | 0 điểm % |
| Sai đối tượng/quá hạn | Chuẩn hóa = RDF | 67,054 | 0,392 | 0 | 1 | 0 điểm % |

Vi phạm vật lý **sau interlock = 0** cho cả 12 lượt. Kết quả này chứng minh code fixture giữ giới hạn đã khai báo, không chứng minh an toàn thiết bị thật. Metadata timing trong JSON là trung vị 5 lần đo, gồm tạo graph/SPARQL khi dùng RDF, không gồm kiểm nguồn hoặc lập lịch; chỉ là phép đo phụ thuộc máy. Baseline chuẩn hóa và RDF cho lịch và metrics vận hành giống nhau ở cả bốn kịch bản.

## Nguồn thuật ngữ và ranh giới tái lập

- Del Nostro et al. *Battery testing ontology*, Computers in Industry 164 (2025), 104203. DOI: <https://doi.org/10.1016/j.compind.2024.104203>.
- Clark et al. *Toward a Unified Description of Battery Data*, Advanced Energy Materials 12(17) (2022), 2102702. DOI: <https://doi.org/10.1002/aenm.202102702>.
- BTO snapshot: `emmo-repo/application-battery-testing-ontology`, commit `c4bcc82580861e18d08a6e3bebe893caf4c8c314`, tệp root `battery-testing-ontology.ttl`, versionIRI `http://w3id.org/emmo-bto/1.0.2/bto`.
- Battery Domain Ontology: `emmo-repo/domain-battery`, commit `1b4e96c0667ed86d5e1e30d2ba4ef6f8a7937cb5`, version `0.9.0-beta`.
- EMMO ISQ: `emmo-repo/EMMO`, commit `515f2663708bd7017abe614c3017cde66e027dc7`, version `1.0.0-beta7`.

`source_terms.json` chứa SHA-256, versionIRI và IRI từng lớp; `reference_terms/` giữ bản nguồn để kiểm offline (CC BY 4.0 theo nguồn khai báo). Chỉ lấy tham chiếu lớp và nhãn, không nạp closure hoặc tuyên bố tương thích semantic toàn bộ các phiên bản. Những snapshot này không được gọi là byte-identical implementation lịch sử Clark 2022. `app:termReference`/`quantityKind` là metadata tham chiếu lớp; không dùng chúng giả làm instance model EMMO đầy đủ. BTO `AmbientTemperature` chỉ được tham chiếu khi thông tin nói về khí buồng; không đánh đồng với nhiệt độ bề mặt module.

Đồ họa 3D do dự án tạo cho phần mở rộng mô phỏng. Đây không phải hình của hai bài báo; các hình gốc dùng để giảng ontology được cung cấp trong tài liệu báo cáo chính. Không có số phần trăm tối ưu được lấy từ bài rồi áp vào demo.

## Chạy lại

Từ `D:\Project_3`:

```powershell
& '.venv-bto\Scripts\python.exe' -X utf8 'bao_cao\BTO_BattINFO_2026-10-28\demo\simulator.py'
& '.venv-bto\Scripts\python.exe' -X utf8 -m unittest discover -s 'bao_cao\BTO_BattINFO_2026-10-28\demo' -p 'test_simulator.py' -v
```

Máy khác: Python 3.10+ và `rdflib==7.6.0`, chạy `python simulator.py` trong thư mục này rồi `python -m unittest -v test_simulator.py`. Bản nguồn trong `reference_terms` đủ chạy standalone, không cần clone dự án. Không có server ngầm hoặc phần gửi dữ liệu mạng. `simulator.py` chỉ ghi lại artefact trong thư mục demo.

10 nhóm unittest kiểm: equality canonical của strong/RDF; invariance đổi đơn vị; raw nominal equality; từ chối q; 6 nhóm mutation nguồn/đối tượng/vị trí/quá hạn/tương lai/đơn vị lạ trên cả hai adapter; lịch dùng cùng optimizer; oracle interlock + energy balance; output lưu không giả tạo lợi thế strong/RDF; hai bài toán optimizer có expected tính tay (giá cố định và arbitrage hai bước). `run_checks.py` lưu `test_log.txt` và `test_results.json`. Đây là kiểm mô hình tổng hợp, không thay benchmark độc lập hay đánh giá khoa học trên BESS thực.
