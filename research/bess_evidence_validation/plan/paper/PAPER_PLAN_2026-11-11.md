# Kế hoạch nhánh paper journal — 11/11/2026

**Trạng thái:** Đề xuất, chờ owner quyết. Lập từ 4 báo cáo nghiên cứu + 2 bản phản biện do subagent AI thực hiện (thư mục `reports/`). **Không có review của người**; mọi nhận định về bài Lecu 2026 và Preger 2026 mới ở mức abstract.

## 1. Kết luận

- **Bỏ** hướng paper framework/ontology (phương án C): trùng Lecu 2026 và Fierro 2026, không có nhãn độc lập, mapping 0 asserted axiom. Cả hai reviewer đều cho "reject".
- **Bỏ** phần "từ chối theo độ ổn định, đánh giá bằng coverage–risk trên claim thật" (lõi của phương án A): đánh giá vòng tròn, và chỉ có khoảng 24 claim độc lập (khoảng 70% là A123).
- **Chọn B+**: nghiên cứu thực nghiệm về độ nhạy của EOL và kết luận claim theo lựa chọn định nghĩa, trên dữ liệu công khai, kèm một case study nhỏ về claim thật. Hai reviewer đều cho "major revision, có thể nhận sau khi sửa".
- **Tuỳ chọn A-lite** (chỉ thêm nếu qua cổng G4b): kiểm tra leave-one-definition-out cho một quy tắc "gate khoảng", không cần người chấm.

Tên làm việc: *Độ nhạy của end-of-life và kết luận về claim suy giảm pin lithium-ion theo lựa chọn định nghĩa: nghiên cứu đa dataset.* Paper nói về **cell**, không dùng chữ BESS.

## 2. Thiết kế nghiên cứu (B+)

**Ba nhóm trục, không gộp chung:**

| Nhóm | Trục | Ghi chú |
|---|---|---|
| Định nghĩa | mẫu số SoH (danh định / tham chiếu đo), quy tắc chu kỳ tham chiếu, ngưỡng EOL khi claim không tự nêu, dung lượng hay năng lượng | Không quét ngưỡng EOL nếu claim đã nêu ngưỡng riêng |
| Điều kiện đo | rate RPT (C/5, C/2), nhiệt độ | Là vật lý, không phải định nghĩa |
| Ước lượng | nội suy, độ phân giải checkpoint, làm trơn | EOL báo dạng khoảng (interval-censored) |

**Thí nghiệm:**

| ID | Nội dung | Cần người |
|---|---|---|
| E0 | Sửa lỗi parse ISU, đọc Severson từ raw, dựng bảng nhóm→điều kiện của ISU | — |
| E1 | Tập định nghĩa "hợp lệ": mỗi mức có ≥2 nguồn độc lập, chốt **trước** khi phân tích | Chuyên gia pin ký |
| E2 | Khoảng EOL không phụ thuộc dung sai, theo dataset × trục; cluster bootstrap (63 nhóm ISU, policy Severson); không gộp dataset | — |
| E3 | Hình chính: độ lệch do định nghĩa **so với độ phân tán giữa các cell lặp**; đường flip–tolerance (quét 0–20%), không có một con số headline | — |
| E4 | Xác nhận trên một dataset chưa mở, sau khi freeze (đề xuất: Mendeley Samsung INR18650-25R, 28 cell, CC BY 4.0) | — |
| E6 | Case study ≤24 claim thật (datasheet A123 đúng phiên bản + claim Lecu-gold), hai người chấm độc lập không xem output engine; chỉ báo mô tả, **không** accuracy | Người chấm thứ hai |
| E8 | Checklist báo cáo + bảng nhãn biến thể phát hành | Chuyên gia duyệt |
| E5 (tuỳ chọn) | Gate khoảng + leave-one-definition-out so với gate ngẫu nhiên cùng coverage | — |

**Dữ liệu:** Severson (47 cell, 39 chạm EOL), ISU-ILCC (251 cell), Oxford (8 cell). Bỏ NASA (giấy phép chưa rõ, không nêu hãng/model).

**Không được tuyên bố:** accuracy/F1, coverage–risk trên claim thật, "đầu tiên", dung sai "theo IEC", cơ chế lão hóa, suy cell→pack.

**Không được trích** các số cũ: 54/54, 52/54, 48/48, 0,875 như accuracy; "2/6 cell" của rev2; ablation 0/24 và 0/66; mọi số ISU hiện tại (40/251 cell bị parse sai); số NASA.

## 3. Bằng chứng hiện có và điểm yếu đã biết

- Severson: đổi mẫu số SoH chỉ lệch EOL trung vị 2 chu kỳ (tối đa 35). Reviewer pin coi đây là **không-kết-quả** vì dung lượng tham chiếu chỉ lệch ≤3% so với danh định.
- Ngưỡng EOL 0,85 so với 0,80: trung vị 26 chu kỳ trên Severson — tác động lớn hơn, nhưng là hệ quả hiển nhiên.
- ISU: RPT C/5 so với C/2 thay đổi 79/251 cell; số kết luận bị lật là 24/245 hay 235/245 tuỳ dung sai → không dùng một con số.
- Kiểm tra thô của reviewer: độ phân tán SoH giữa cell lặp cùng nhóm ISU khoảng 2,1 điểm %, lớn hơn dung sai 1 điểm % đang dùng.
- Rủi ro lớn nhất: nếu chỉ ngưỡng EOL có tác động, paper hạ xuống short communication (cổng G4).

## 4. Việc phải xác minh trước (rẻ, quyết định)

1. Đọc **toàn văn Lecu et al. 2026** (MDPI chặn công cụ tự động; cần owner mở trình duyệt). Dừng hướng nếu họ đã có comparability + abstention cho kết luận claim–đo.
2. Đọc **toàn văn Preger et al. 2026** (doi:10.1115/1.4071224). Dừng hoặc thu hẹp nếu họ đã phủ nhiều trục trên nhiều dataset.
3. Đọc được Severson raw (cần `h5py`).
4. Dựng được bảng điều kiện ISU từ bài mô tả dataset.

## 5. Ngân sách và lịch

Ước lượng của reviewer phương pháp (không đo): B lõi 106–192 giờ; thêm xác nhận 116–216 giờ; A-lite 138–262 giờ. Nộp sớm nhất đáng tin: **tháng 3–4/2027** cho B+, với điều kiện có chuyên gia pin và dataset xác nhận rõ giấy phép.

Trước 31/12, nhánh paper chỉ dùng **25–35 giờ** (không quá 1/3 giờ mỗi tuần); phần còn lại cho môn học.

| Giai đoạn | Việc | Cổng |
|---|---|---|
| 11–25/11 | Git + lock (thêm jsonschema, numpy, scipy, h5py); sửa parse ISU; cách ly code benchmark vòng tròn; mục 4 (≤10 giờ) | G1 |
| 26/11–15/12 | Bảng nguồn cho tập định nghĩa; bảng điều kiện ISU; tìm chuyên gia pin (≤12 giờ) | G2 |
| 16–31/12 | Ưu tiên môn học; chỉ phác pre-registration (≤8 giờ) | G3 |
| 01/2027 | Engine tham số hoá tối giản (viết mới, không refactor rule engine); E2/E3 trên dữ liệu dev | G4, G4b |
| 02/2027 | Freeze; E4 trên dataset xác nhận | G5 |
| 03/2027 | E6 nếu có người chấm thứ hai; gói tái lập; viết | G6 |
| 04/2027 | Hoàn thiện, nộp | G7 |

## 6. Cổng quyết định

| Cổng | Hạn | Điều kiện | Nếu không đạt |
|---|---|---|---|
| G1 | 25/11 | ISU parse sửa xong, khớp bảng audit (median RPT 19); git + lock chạy được, 40 test pass | Dừng nhánh paper tới 01/01 |
| G2 | 15/12 (muộn nhất 31/01) | ≥2 nguồn cho ≥70% mức định nghĩa; có ≥1 chuyên gia pin đồng ý đọc và ký | Hạ xuống Data in Brief / báo cáo kỹ thuật |
| G3 | 31/12 | Môn học xong; giờ paper ≤1/3 | Đóng băng paper |
| G4 | 31/01 | Trục ngoài ngưỡng EOL có tác động đáng kể (p90 độ rộng khoảng EOL ≥5% ở ≥2/3 dataset) **và** lớn hơn nhiễu cell lặp | Hạ xuống short communication |
| G4b | 31/01 | Gate khoảng tốt hơn gate ngẫu nhiên (CI không chứa 0) | Bỏ E5 |
| G5 | 28/02 | Hiệu ứng tái hiện trên dataset xác nhận | Bỏ tuyên bố tổng quát, thành case study 3 dataset |
| G6 | 01/03 | Có người chấm thứ hai; ≥12 claim quyết định được; đồng thuận cận dưới ≥0,6 | Bỏ E6 |
| G7 | 15/04 | Bản thảo + gói tái lập chạy sạch | Đăng arXiv + Data in Brief |

Dừng hẳn nếu: xuất hiện bài tương đương (đa dataset + phân rã trục); lỗi dữ liệu thứ hai không sửa được trong 15 giờ; giấy phép chặn phát hành mà không có phương án chỉ phát hành script.

## 7. Việc chỉ owner làm được

- Tìm **một chuyên gia pin** (giảng viên hoặc đồng tác giả): ký tập định nghĩa, phân biệt vật lý với định nghĩa, nguồn dung sai, đọc protocol dataset, cách tính năng lượng.
- Tìm **người chấm thứ hai** cho E6 (6–12 giờ của họ).
- Lấy toàn văn Lecu 2026 và Preger 2026.
- Quyết định có tải dataset xác nhận hay không.

## 8. Tạp chí

Lựa chọn đầu: Journal of Energy Storage hoặc Batteries & Supercaps; dự phòng: Batteries (MDPI, có rủi ro trùng nơi đăng với Lecu). Energy and AI chỉ khi E5 đạt. Data in Brief nếu chỉ phát hành bảng nhãn biến thể. Thông tin tạp chí lấy từ trích đoạn tìm kiếm, chưa xác minh trên trang tạp chí.

## 9. Code phải bỏ, không tái dùng

`v3/bench/build_benchmark_v3.py` (dựng nhãn 150–175, parse ISU 43–49, lấy mẫu thưa 78–80, split 185–192); `v3/bench/evaluate_v3.py` (55–63, 94–96); `v3/bench/rev2_eol_stage.py` (61–65, 81–83); `v3/bench/ablation_v3.py` (43–50). Lỗi cần sửa ở engine nếu còn dùng: `v3/rules/eol_v3.py` (EOL 80% và D1 = 1,1 Ah cố định, dung sai `max(5,…)` không đơn vị), `v3/model/stage.py:66`.

## 10. Phần dùng chung với môn học

Git + lock, bộ đọc dữ liệu có kiểm SHA, phát hiện và sửa lỗi parse ISU, và bảng tổng quan định nghĩa SoH/EOL đều dùng được cho báo cáo môn học. Phần pre-registration và dataset xác nhận giữ riêng cho paper.
