# Bản nháp pre-registration — nhánh paper (B2)

**Trạng thái: NHÁP, chưa freeze, chưa có giá trị đăng ký.** AI viết ngày 14/11/2026; no human review; chưa có chuyên gia pin đọc. Mọi mục đánh dấu **[MỞ]** phải được owner hoặc chuyên gia chốt trước khi freeze. Căn cứ: `PAPER_PLAN_2026-11-11.md` (thí nghiệm E2–E4, cổng G4–G5), `reports/C1`, `reports/C2`, `reports/R1` §7–§8, `reports/R5_stage_soc_survey.md`, `admissible_sources.csv`.

**Cập nhật 19/11/2026 (owner đồng ý theo khuyến nghị của R5):** thêm H5 (theo giai đoạn) và H6 (theo chế độ vận hành) ở dạng mô tả và thăm dò, không thuộc cổng G4; thêm trục định nghĩa knee để phân tầng; bỏ phần định nghĩa SoC và hoãn lão hoá lưu trữ ở SoC cao (mục 8).

## 1. Những gì đã bị nhìn trước (khai báo)

Cả ba dataset dev đã được phân tích thăm dò, nên **mọi kết quả trên chúng là exploratory**; phần đăng ký chỉ có hiệu lực trên dataset xác nhận ở mục 3.

- Pilot 11/11 trên Severson 47 cell, ISU 251 cell, Oxford 8 cell (`reports/R3_internal_audit.md`, `reports/pilot_summary.json`).
- Severson 47 cell (batch 2018-02-20): mẫu số SoH lệch EOL trung vị 2 chu kỳ, tối đa 35; ngưỡng 0,85 so với 0,80 lệch trung vị 26–27 chu kỳ (`report/cell_extension_numbers.py`).
- Thăm dò 12–14/11 bằng `explore/severson_axes.py` trên batch 1, 2 (84 cell) và batch 2018-02-20 (47 cell): mỗi trục đổi một lần, so với độ lệch chuẩn EOL giữa các cell lặp cùng (batch, policy). Ở 47 cell: trục mẫu số, quy tắc tham chiếu và ước lượng đều có tỷ số trung vị |ΔEOL|/SD ≤ 0,06; chỉ ngưỡng EOL đạt quanh 1 hoặc hơn. Số này không được trích như kết quả xác nhận.
- Lecu 2026 (Phụ lục A) đã báo danh định so với đo ban đầu và độ nhạy ước lượng trên 124 cell Severson; Preger 2026 đã báo capacity so với energy trên 12 dataset.

- Khảo sát văn liệu R5 (19/11) đã đọc Attia 2022 (định nghĩa knee phụ thuộc quy ước và điều kiện) và Preger 2026 (capacity so với energy phụ thuộc chế độ). **Chưa** chạy phân tầng theo giai đoạn hay chế độ trên dữ liệu nào; bảng điều kiện 63 nhóm ISU (`data/isu_group_conditions.csv`) đã được trích nhưng chưa ghép với kết quả EOL.

Hệ quả phải nói trước: trên Severson, giả thuyết H2 dưới đây **nhiều khả năng không đạt**; kết cục của bài phụ thuộc ISU và Oxford.

## 2. Câu hỏi và giả thuyết

Đơn vị: một cell. Với mỗi cell và mỗi bộ định nghĩa, EOL là một **khoảng** (lần đo cuối còn trên ngưỡng, lần đo đầu dưới ngưỡng]; cell không chạm ngưỡng là right-censored, không loại bỏ.

- **H1 (độ rộng do định nghĩa).** Trên tập mức *core* của nhóm định nghĩa, **không tính trục ngưỡng EOL**, độ rộng tương đối w = (EOL_max − EOL_min)/EOL_median của một cell có p90 ≥ 5% ở ít nhất 2 trong 3 dataset dev.
- **H2 (lớn hơn nhiễu cell lặp).** Có ít nhất một trục ngoài ngưỡng mà tỷ số r = |ΔEOL do đổi mức| / SD của EOL giữa các cell lặp cùng nhóm có trung vị > 1, với cận dưới khoảng tin cậy 95% > 1, ở ít nhất 2 dataset. **[MỞ]** cách đo nhiễu (SD hay range trong nhóm; số cell tối thiểu mỗi nhóm) cần chuyên gia xác nhận.
- **H3 (ngưỡng EOL).** Chỉ báo mô tả: đường EOL theo ngưỡng, số cell đổi trạng thái censor, độ ổn định thứ hạng (Kendall τ). Không coi là phát hiện.
- **H4 (xác nhận).** Trên dataset xác nhận, w theo từng trục nằm trong vùng dự đoán đăng ký từ dev. **[MỞ]** hệ số của vùng dự đoán chốt sau E2 trên dev và trước freeze.

- **H5 (theo giai đoạn; mô tả, không thuộc G4).** Tỷ số r của H2 khác nhau giữa các tầng giai đoạn sống của cell, xác định trước khi xem kết quả theo hai cách: (a) tercile của độ dốc |dSoH/dN| tại điểm cắt ngưỡng, tính riêng trong từng dataset; (b) điểm cắt nằm trước hay sau knee, với knee xác định bằng ít nhất 2 phương pháp ở mục 4. Cell không có knee theo một phương pháp được báo là mức "không áp dụng", không loại bỏ. Nói trước phần hiển nhiên: với trục ngưỡng và trục mẫu số, ΔN ≈ ΔSoH / độ dốc, nên w nhỏ ở đoạn dốc là hệ quả toán học, không phải phát hiện; phần cần dữ liệu là r (so với nhiễu cell lặp, mà nhiễu cũng đổi theo giai đoạn) và các trục ước lượng.
- **H6 (theo chế độ vận hành; thăm dò, không thuộc G4).** r và w khác nhau theo tốc độ sạc và độ sâu xả. ISU: phân nhóm theo `data/isu_group_conditions.csv`, tốc độ sạc ≤ 1,0C / (1,0; 2,0]C / > 2,0C và độ sâu xả trung bình < 40% / 40–80% / > 80%. Severson: theo policy sạc, báo theo cụm (batch, policy). **[MỞ]** các điểm cắt trên là đề xuất, phải chốt trước E2 và không sửa sau khi xem kết quả. Ở Severson, tốc độ sạc quyết định cả độ dốc lẫn vị trí knee, nên H5 và H6 bị trộn; chỉ báo song song, không quy nguyên nhân. Dataset xác nhận Samsung 25R chỉ có một điều kiện nên **không** xác nhận được H6.

Cổng G4 của PAPER_PLAN = H1 và H2 cùng đạt, kèm điều kiện một trục ngoài ngưỡng chiếm ≥ 25% phương sai. Không đạt thì hạ xuống short communication, đúng như kế hoạch; **không sửa ngưỡng 5%, 25% hay 1 sau khi xem kết quả**.

## 3. Dữ liệu

| Vai trò | Dataset | Cell | Cụm cho bootstrap | Ghi chú |
|---|---|---:|---|---|
| dev | Severson 2019, batch 1 và 2 | 84 | (batch, policy) | đọc từ raw, có SHA-256 trong `explore/severson_axes.py` |
| dev | Severson, batch 2018-02-20 | 47 | (batch, policy) | báo riêng, không gộp vào bộ 124 |
| dev | Severson, batch 3 (2018-04-12) | 40 | (batch, policy) | **file trên máy tải thiếu, chưa dùng được**; cần owner tải lại |
| dev | ISU-ILCC | 251 | 63 nhóm (`data/isu_group_conditions.csv`) | RPT hằng tuần; C/5 và C/2 |
| dev | Oxford Dataset 1 | 8 | từng cell (8 cell lặp cùng một điều kiện) | sửa 20/11: bootstrap theo cell, vì 8 cell cùng điều kiện chính là cell lặp; n = 8 nên khoảng tin cậy rộng. Trước đó ghi "chỉ mô tả", khiến H2 không thể đạt ở 2 dataset nếu Severson trượt |
| xác nhận | Mendeley doi:10.17632/npjy7vdgky.1, Dataset 3 (Samsung INR18650-25R) | 28 | **[MỞ]** | CC BY 4.0; **chưa tải, cần owner cho phép**; không mở trước freeze |

Quy tắc loại cell (đã cài trong script thăm dò, giữ nguyên): Severson theo đúng danh sách loại và ghép của tác giả dataset; bỏ điểm có dung lượng xả ngoài (0,5; 1,3) Ah. **[MỞ]** quy tắc loại cho ISU và Oxford (thiếu RPT, cell hỏng) phải viết trước khi chạy E2.

Không gộp dataset. Không so "chu kỳ" giữa dataset: Severson tính theo chu kỳ, ISU theo tuần RPT, Oxford theo mốc 100 chu kỳ lái.

## 4. Tập định nghĩa

Nguồn: `admissible_sources.csv` (đếm bằng `python plan/paper/data/count_admissible.py`). Ngày 15/11: 18/28 mức có ≥ 2 nguồn độc lập (64%); nếu chỉ tính nguồn đã đọc toàn văn hoặc có file trên máy: 14/28 (50%). **Chưa đạt 70% của cổng G2.**

- **Cách đếm cổng G2** (ghi rõ 20/11, theo đúng cách STATUS đã báo từ 14/11): tỷ lệ 70% tính trên **toàn bộ 28 mức** của ba nhóm `definition`, `condition`, `estimation`, theo cách đếm thường (`[any]`) của `count_admissible.py`; luôn báo kèm số đếm chặt. Nhóm `stratification` không tính. Nếu loại mức thiếu nguồn thì mẫu số giảm theo, và phải ghi rõ đã loại mức nào.
- **Core** = mức có ≥ 2 nguồn độc lập theo cách đếm chặt tại thời điểm freeze, và được chuyên gia chấp nhận. **Extended** = mọi mức còn lại có ít nhất 1 nguồn; báo cả hai.
- Mức chưa có nguồn nào (`mean_first_k`, `max_early_cycles`, `sustained_k_below`) bị loại khi freeze nếu không tìm được nguồn.
- Trục **ngưỡng EOL** chỉ áp dụng cho claim không tự nêu ngưỡng; không nằm trong w của H1.
- Trục **điều kiện đo** (rate RPT C/5 so với C/2 trên ISU, nhiệt độ) báo riêng như khác biệt vật lý, không nằm trong w.
- Trục **capacity so với energy** chỉ báo ở dataset có V–Q, và trích Preger 2026; không tính là đóng góp.
- Mẫu số danh định trên ISU được giữ vì chính bài mô tả dataset dùng 80% dung lượng định mức; kèm tỷ số Q đầu/Q danh định của từng cell. **[MỞ]** có đặt giới hạn |Q đầu/Q danh định − 1| hay không là việc của chuyên gia.
- Đối chứng âm (phải cho w lớn, để kiểm phương pháp phân biệt được): tham chiếu = chu kỳ cuối; ngưỡng 0,50.
- Sau Lecu 2026: quy tắc xử lý cell dừng ngay tại ngưỡng (right-censor, "trong 1% quanh ngưỡng", ngoại suy) là một trục ước lượng bắt buộc trên Severson.
- **Trục định nghĩa knee** (thêm 19/11, chỉ để phân tầng cho H5, không phải đóng góp): Bacon–Watts hoặc double Bacon–Watts (Fermín-Cueto et al. 2020, doi:10.1016/j.egyai.2020.100006), Kneedle (Satopää et al. 2011) là hai phương pháp chính; bisector (Greenbank & Howey 2021) hoặc tangent-ratio (Diao et al. 2019) làm kiểm tra độ nhạy. Báo mức bất đồng giữa các phương pháp và số cell không có knee. Căn cứ: Attia et al. 2022 (doi:10.1149/1945-7111/ac6d13), so sánh phương pháp chỉ trên một cell và nêu cộng đồng chưa có định nghĩa chuẩn. **[MỞ]** tham số làm trơn của từng phương pháp, chốt trước E2.

## 5. Thước đo và suy diễn

- **Chính:** trung vị và p90 của w theo dataset × trục và theo toàn bộ tập core; đổi một trục mỗi lần và đầy đủ tổ hợp.
- **Phụ:** tỷ số r của H2; số cell đổi trạng thái censor; Kendall τ của EOL giữa các bộ định nghĩa; kiểm công thức bậc nhất ΔN ≈ ΔSoH / độ dốc; đường flip–tolerance trên lưới claim tổng hợp (claim/EOL từ 0,5 đến 1,5; dung sai quét 0–20%), tách "chắc chắn lật" (hai khoảng EOL rời nhau) với "có thể lật". Không có một con số flip-rate ở phần tóm tắt.
- **H5, H6:** báo trung vị và p90 của w và r theo từng tầng, kèm khoảng tin cậy; ghi rõ là mô tả hoặc thăm dò. ISU chỉ có 3–4 cell mỗi nhóm, nên khoảng tin cậy theo tầng sẽ rộng; không diễn giải khác biệt khi khoảng tin cậy chồng nhau.
- **Khoảng tin cậy:** bootstrap bách phân vị theo cụm, B = 2000, seed cố định; cụm như bảng mục 3 (Oxford: lấy lại từng cell trong 8 cell). Báo cỡ hiệu ứng, không báo p-value.
- **"Dataset" khi đếm H1, H2:** Severson (batch 1, 2 và batch 3 khi có; batch 2018-02-20 báo riêng nhưng không tính là dataset thứ hai), ISU, Oxford. Tức là H1 cần 2/3 và H2 cần 2 trong 3 dataset này.
- **Không làm:** accuracy/F1; coverage–risk trên claim thật; kết luận về cơ chế lão hoá; suy từ cell lên pack.

## 6. Freeze và lệch kế hoạch

- Freeze = một commit chứa file này (bỏ chữ NHÁP), `admissible_sources.csv`, mã phân tích, và manifest SHA-256 của mọi file dữ liệu dev và xác nhận. **[MỞ]** có công bố hash ra ngoài (ví dụ OSF) hay không do owner quyết.
- Trước freeze không tải, không mở dataset xác nhận. Sau freeze, mọi thay đổi ghi là "deviation" kèm lý do; báo cả kết quả trước và sau.
- Engine tham số hoá viết mới trong tháng 01/2027; `explore/severson_axes.py` chỉ là mã thăm dò.

## 7. Việc phải xong trước khi freeze

1. Chuyên gia pin đọc và ký tập định nghĩa (cổng G2); không có thì dừng ở báo cáo kỹ thuật.
2. Nâng số mức có ≥ 2 nguồn lên ≥ 70%, hoặc loại các mức thiếu nguồn và ghi rõ.
3. Owner tải lại batch 3 của Severson và cho phép (hoặc từ chối) tải dataset xác nhận.
4. Chốt các mục **[MỞ]** ở trên.
5. Owner quyết số phận case study claim thật (E6): sau khi đọc toàn văn Lecu, kết luận dự kiến của E6 trên A123 đã được Lecu công bố (`reports/R1` §8).
6. ~~Kiểm danh sách bài trích Preger 2026 và Lecu 2026~~ **Xong 19/11:** Google Scholar chặn bằng CAPTCHA; dùng OpenAlex và Semantic Scholar, hai nguồn cho cùng kết quả. Preger 2026 có 5 bài trích, Lecu 2026 có 1. Bài liên quan duy nhất: Dubarry, Harris, Wittman, Preger 2026, *Joule*, doi:10.1016/j.joule.2026.102540 [ABS], cho thấy tỷ số năng lượng/dung lượng phụ thuộc hoá học, chế độ vận hành, nhiệt độ và độ sâu xả trên nhiều dataset. Đây là tiền lệ cho H6 **chỉ trên trục capacity so với energy**, phải trích; không phân rã nhiều trục, không so với nhiễu cell lặp, nên tiêu chí dừng không kích hoạt. Bốn bài còn lại không nghiên cứu lựa chọn định nghĩa. Kiểm lại ngay trước freeze.
7. Nguồn cho bốn phương pháp knee đã thêm vào `admissible_sources.csv` (nhóm `stratification`, đếm riêng, không vào G2): mỗi phương pháp có bài gốc [META] và Attia 2022 [FT]. **Đề xuất, chờ chuyên gia** (vẫn **[MỞ]**): điểm cắt H6 như mục 2; knee tính trên dung lượng theo chu kỳ (Severson) hoặc theo tuần RPT C/5 (ISU), Severson làm trơn bằng trung vị trượt cửa sổ 5 chu kỳ, ISU không làm trơn vì RPT thưa; tercile độ dốc của H5 tính trên độ dốc tuyến tính của 5 điểm đo quanh điểm cắt.
8. ~~Xác minh giấy phép dữ liệu Severson~~ **Xong 19/11:** trang data.matr.io ghi "All data is released under CC BY 4" (áp dụng cho cả Severson 2019 và Attia 2020 trên nền tảng này).

## 8. Ngoài phạm vi (quyết định 19/11/2026)

- **Định nghĩa SoC: bỏ khỏi bài.** Không dataset nào có SoC đo hoặc BMS làm chuẩn (DEC-V3-005); phần chỉ đổi mẫu số là phép nhân đã biết (SoC theo danh định = SoC theo dung lượng hiện tại × SoH); phần định nghĩa "đầy" và OCV so với đếm dòng cần SoC chuẩn. Tối đa một đoạn trong phần thảo luận.
- **Lão hoá lưu trữ ở SoC cao: hoãn** sang sau bài này. Cần tải dataset mới (ví dụ Stanford/Sandia, WMG LGM50, KIT; phải có owner cho phép và xác minh giấy phép) và định nghĩa EOL theo thời gian, khác hẳn bài này.
- "Pin đầy" theo nghĩa xả sâu hoặc sạc đầy nằm trong H6 qua các nhóm độ sâu xả cao của ISU.
