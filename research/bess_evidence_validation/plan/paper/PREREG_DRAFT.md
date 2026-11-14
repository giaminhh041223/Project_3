# Bản nháp pre-registration — nhánh paper (B2)

**Trạng thái: NHÁP, chưa freeze, chưa có giá trị đăng ký.** AI viết ngày 14/11/2026; no human review; chưa có chuyên gia pin đọc. Mọi mục đánh dấu **[MỞ]** phải được owner hoặc chuyên gia chốt trước khi freeze. Căn cứ: `PAPER_PLAN_2026-11-11.md` (thí nghiệm E2–E4, cổng G4–G5), `reports/C1`, `reports/C2`, `reports/R1` §7–§8, `admissible_sources.csv`.

## 1. Những gì đã bị nhìn trước (khai báo)

Cả ba dataset dev đã được phân tích thăm dò, nên **mọi kết quả trên chúng là exploratory**; phần đăng ký chỉ có hiệu lực trên dataset xác nhận ở mục 3.

- Pilot 11/11 trên Severson 47 cell, ISU 251 cell, Oxford 8 cell (`reports/R3_internal_audit.md`, `reports/pilot_summary.json`).
- Severson 47 cell (batch 2018-02-20): mẫu số SoH lệch EOL trung vị 2 chu kỳ, tối đa 35; ngưỡng 0,85 so với 0,80 lệch trung vị 26–27 chu kỳ (`report/cell_extension_numbers.py`).
- Thăm dò 12–14/11 bằng `explore/severson_axes.py` trên batch 1, 2 (84 cell) và batch 2018-02-20 (47 cell): mỗi trục đổi một lần, so với độ lệch chuẩn EOL giữa các cell lặp cùng (batch, policy). Ở 47 cell: trục mẫu số, quy tắc tham chiếu và ước lượng đều có tỷ số trung vị |ΔEOL|/SD ≤ 0,06; chỉ ngưỡng EOL đạt quanh 1 hoặc hơn. Số này không được trích như kết quả xác nhận.
- Lecu 2026 (Phụ lục A) đã báo danh định so với đo ban đầu và độ nhạy ước lượng trên 124 cell Severson; Preger 2026 đã báo capacity so với energy trên 12 dataset.

Hệ quả phải nói trước: trên Severson, giả thuyết H2 dưới đây **nhiều khả năng không đạt**; kết cục của bài phụ thuộc ISU và Oxford.

## 2. Câu hỏi và giả thuyết

Đơn vị: một cell. Với mỗi cell và mỗi bộ định nghĩa, EOL là một **khoảng** (lần đo cuối còn trên ngưỡng, lần đo đầu dưới ngưỡng]; cell không chạm ngưỡng là right-censored, không loại bỏ.

- **H1 (độ rộng do định nghĩa).** Trên tập mức *core* của nhóm định nghĩa, **không tính trục ngưỡng EOL**, độ rộng tương đối w = (EOL_max − EOL_min)/EOL_median của một cell có p90 ≥ 5% ở ít nhất 2 trong 3 dataset dev.
- **H2 (lớn hơn nhiễu cell lặp).** Có ít nhất một trục ngoài ngưỡng mà tỷ số r = |ΔEOL do đổi mức| / SD của EOL giữa các cell lặp cùng nhóm có trung vị > 1, với cận dưới khoảng tin cậy 95% > 1, ở ít nhất 2 dataset. **[MỞ]** cách đo nhiễu (SD hay range trong nhóm; số cell tối thiểu mỗi nhóm) cần chuyên gia xác nhận.
- **H3 (ngưỡng EOL).** Chỉ báo mô tả: đường EOL theo ngưỡng, số cell đổi trạng thái censor, độ ổn định thứ hạng (Kendall τ). Không coi là phát hiện.
- **H4 (xác nhận).** Trên dataset xác nhận, w theo từng trục nằm trong vùng dự đoán đăng ký từ dev. **[MỞ]** hệ số của vùng dự đoán chốt sau E2 trên dev và trước freeze.

Cổng G4 của PAPER_PLAN = H1 và H2 cùng đạt, kèm điều kiện một trục ngoài ngưỡng chiếm ≥ 25% phương sai. Không đạt thì hạ xuống short communication, đúng như kế hoạch; **không sửa ngưỡng 5%, 25% hay 1 sau khi xem kết quả**.

## 3. Dữ liệu

| Vai trò | Dataset | Cell | Cụm cho bootstrap | Ghi chú |
|---|---|---:|---|---|
| dev | Severson 2019, batch 1 và 2 | 84 | (batch, policy) | đọc từ raw, có SHA-256 trong `explore/severson_axes.py` |
| dev | Severson, batch 2018-02-20 | 47 | (batch, policy) | báo riêng, không gộp vào bộ 124 |
| dev | Severson, batch 3 (2018-04-12) | 40 | (batch, policy) | **file trên máy tải thiếu, chưa dùng được**; cần owner tải lại |
| dev | ISU-ILCC | 251 | 63 nhóm (`data/isu_group_conditions.csv`) | RPT hằng tuần; C/5 và C/2 |
| dev | Oxford Dataset 1 | 8 | không có (một điều kiện) | chỉ mô tả, không khoảng tin cậy suy diễn |
| xác nhận | Mendeley doi:10.17632/npjy7vdgky.1, Dataset 3 (Samsung INR18650-25R) | 28 | **[MỞ]** | CC BY 4.0; **chưa tải, cần owner cho phép**; không mở trước freeze |

Quy tắc loại cell (đã cài trong script thăm dò, giữ nguyên): Severson theo đúng danh sách loại và ghép của tác giả dataset; bỏ điểm có dung lượng xả ngoài (0,5; 1,3) Ah. **[MỞ]** quy tắc loại cho ISU và Oxford (thiếu RPT, cell hỏng) phải viết trước khi chạy E2.

Không gộp dataset. Không so "chu kỳ" giữa dataset: Severson tính theo chu kỳ, ISU theo tuần RPT, Oxford theo mốc 100 chu kỳ lái.

## 4. Tập định nghĩa

Nguồn: `admissible_sources.csv` (59 dòng; đếm bằng `python plan/paper/data/count_admissible.py`). Ngày 14/11: 16/28 mức có ≥ 2 nguồn độc lập (57%); nếu chỉ tính nguồn đã đọc toàn văn hoặc có file trên máy: 14/28 (50%). **Chưa đạt 70% của cổng G2.**

- **Core** = mức có ≥ 2 nguồn độc lập theo cách đếm chặt tại thời điểm freeze, và được chuyên gia chấp nhận. **Extended** = mọi mức còn lại có ít nhất 1 nguồn; báo cả hai.
- Mức chưa có nguồn nào (`mean_first_k`, `max_early_cycles`, `sustained_k_below`) bị loại khi freeze nếu không tìm được nguồn.
- Trục **ngưỡng EOL** chỉ áp dụng cho claim không tự nêu ngưỡng; không nằm trong w của H1.
- Trục **điều kiện đo** (rate RPT C/5 so với C/2 trên ISU, nhiệt độ) báo riêng như khác biệt vật lý, không nằm trong w.
- Trục **capacity so với energy** chỉ báo ở dataset có V–Q, và trích Preger 2026; không tính là đóng góp.
- Mẫu số danh định trên ISU được giữ vì chính bài mô tả dataset dùng 80% dung lượng định mức; kèm tỷ số Q đầu/Q danh định của từng cell. **[MỞ]** có đặt giới hạn |Q đầu/Q danh định − 1| hay không là việc của chuyên gia.
- Đối chứng âm (phải cho w lớn, để kiểm phương pháp phân biệt được): tham chiếu = chu kỳ cuối; ngưỡng 0,50.
- Sau Lecu 2026: quy tắc xử lý cell dừng ngay tại ngưỡng (right-censor, "trong 1% quanh ngưỡng", ngoại suy) là một trục ước lượng bắt buộc trên Severson.

## 5. Thước đo và suy diễn

- **Chính:** trung vị và p90 của w theo dataset × trục và theo toàn bộ tập core; đổi một trục mỗi lần và đầy đủ tổ hợp.
- **Phụ:** tỷ số r của H2; số cell đổi trạng thái censor; Kendall τ của EOL giữa các bộ định nghĩa; kiểm công thức bậc nhất ΔN ≈ ΔSoH / độ dốc; đường flip–tolerance trên lưới claim tổng hợp (claim/EOL từ 0,5 đến 1,5; dung sai quét 0–20%), tách "chắc chắn lật" (hai khoảng EOL rời nhau) với "có thể lật". Không có một con số flip-rate ở phần tóm tắt.
- **Khoảng tin cậy:** bootstrap bách phân vị theo cụm, B = 2000, seed cố định; cụm như bảng mục 3. Báo cỡ hiệu ứng, không báo p-value.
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
