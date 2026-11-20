# Kế hoạch nghiên cứu nhánh B — độ nhạy định nghĩa EOL theo giai đoạn sống và chế độ vận hành

**Trạng thái:** kế hoạch hoàn chỉnh của hướng mới, viết 19/11, mở rộng 20/11/2026 để owner báo cáo giảng viên. **Chưa được giảng viên hay chuyên gia pin duyệt. AI-assisted; no human review.**

Tổng hợp từ `PAPER_PLAN_2026-11-11.md`, `PREREG_DRAFT.md` (cập nhật 19/11), `reports/R1` §7–8, `reports/R5_stage_soc_survey.md`, `admissible_sources.csv`, `STATUS.md`. File này không thay các file đó: chỗ nào mâu thuẫn thì `PREREG_DRAFT.md` (giả thuyết, ngưỡng, dữ liệu) và `PAPER_PLAN_2026-11-11.md` (cổng) có hiệu lực. Bản trình bày cho giảng viên: `bao_cao/BTO/2026-11-20_de_xuat_huong_nghien_cuu.md`. Hình: `plan/paper/direction_overview.png` (`direction_figure.py`), `plan/paper/roadmap_6_months.png` (`roadmap_figure.py`).

## 1. Hướng đi trong một câu

**Đo xem ước lượng tuổi thọ pin (EOL) và kết luận về phát biểu của hãng thay đổi bao nhiêu khi đổi giữa các định nghĩa hợp lệ; mức thay đổi đó có vượt độ chênh tự nhiên giữa các cell lặp không; nó lớn nhất ở giai đoạn sống và chế độ vận hành nào; và kết quả có lặp lại trên một bộ dữ liệu niêm phong không.** Cấp cell, nhiều dataset công khai, kế hoạch phân tích đăng ký trước.

Tên làm việc: *Definition sensitivity of battery end-of-life across life stages and operating regimes: a multi-dataset, pre-registered study.*

## 2. Bối cảnh và khoảng trống

EOL = chu kỳ đầu tiên SoH(n) = Q(n)/Q_ref xuống dưới ngưỡng θ. Mọi thành phần là lựa chọn: mẫu số Q_ref, chu kỳ tham chiếu, ngưỡng, dung lượng hay năng lượng, điều kiện đo, cách ước lượng điểm cắt. Nhánh A (bộ kiểm tra hồ sơ BESS) cho thấy phát biểu tuổi thọ là loại phát biểu mà kết luận "phù hợp/không phù hợp" phụ thuộc mạnh vào định nghĩa.

| Công trình | Đã làm | Chưa làm |
|---|---|---|
| Lecu et al. 2026, *Batteries* | Danh định so với đo ban đầu, độ nhạy ước lượng, 124 cell Severson; đối chiếu claim A123 | Một dataset; không so với nhiễu cell lặp |
| Preger et al. 2026, *J. Electrochem. Energy Convers. Storage* | Capacity so với energy, 12 dataset | Một trục; không so với nhiễu |
| Dubarry et al. 2026, *Joule* | Tỷ số energy/capacity phụ thuộc hoá học, chế độ, nhiệt độ, DoD | Chỉ trục capacity/energy; tiền lệ cho H6 trên trục này |
| Attia et al. 2022, *J. Electrochem. Soc.* | Tổng quan knee; chưa có định nghĩa knee chuẩn | Không bàn định nghĩa EOL |

**Phần mới:** phân rã nhiều trục × nhiều dataset (không gộp) × so với nhiễu cell lặp, có đăng ký trước và dataset xác nhận niêm phong. Kiểm bài tương đương 19/11 qua OpenAlex và Semantic Scholar; kiểm lại trước freeze.

## 3. Mục tiêu và giả thuyết

| Mã | Mục tiêu | Giả thuyết và tiêu chí (theo `PREREG_DRAFT.md` §2) | Vai trò |
|---|---|---|---|
| O1 | Đo độ lệch EOL khi đổi từng trục định nghĩa, theo từng dataset | **H1:** không tính trục ngưỡng, w = (EOL_max − EOL_min)/EOL_median có p90 ≥ 5% ở ≥ 2/3 dataset dev | Chính |
| O2 | So độ lệch với độ chênh giữa các cell lặp cùng điều kiện | **H2:** ≥ 1 trục ngoài ngưỡng có r = \|ΔEOL\|/SD_lặp với trung vị > 1 và cận dưới CI 95% > 1, ở ≥ 2 dataset | Chính, phần mới nhất |
| — | Mô tả trục ngưỡng | **H3:** đường EOL theo ngưỡng, số cell đổi trạng thái censor, Kendall τ; không coi là phát hiện | Mô tả |
| O3 | Độ lệch lớn nhất ở đâu | **H5** (giai đoạn: tercile độ dốc; trước/sau knee) mô tả; **H6** (tốc độ sạc, DoD) thăm dò; không thuộc cổng | Phụ |
| O4 | Khi nào kết luận về claim bị lật | Đường flip–tolerance, dung sai 0–20%, tách "chắc chắn lật" và "có thể lật"; không báo một con số flip-rate | Phụ |
| O5 | Xác nhận và công bố | **H4:** w trên dataset xác nhận nằm trong vùng dự đoán đăng ký từ dev; checklist báo cáo, bảng nhãn EOL theo biến thể, gói tái lập | Chính |

Cổng G4 = H1 và H2 cùng đạt, kèm một trục ngoài ngưỡng chiếm ≥ 25% phương sai. Không sửa 5%, 25%, 1 sau khi xem kết quả.

**Đã biết trước (khai báo):** thăm dò trên 47 cell Severson cho r trung vị ≤ 0,06 ở trục mẫu số, tham chiếu, ước lượng; chỉ trục ngưỡng quanh 1. H2 nhiều khả năng trượt trên Severson; kết cục phụ thuộc ISU và Oxford. Mọi kết quả trên dev là exploratory.

## 4. Phạm vi

**Làm:** cấp cell; các trục mẫu số SoH, chu kỳ tham chiếu, ngưỡng (báo riêng), capacity/energy (chỉ dataset có V–Q, trích Preger), điều kiện đo (báo riêng như khác biệt vật lý), cách ước lượng (gồm xử lý cell dừng quanh ngưỡng, theo Lecu); trục knee chỉ để phân tầng H5; đối chứng âm (tham chiếu = chu kỳ cuối, ngưỡng 0,50).

**Không làm:** định nghĩa SoC; lão hoá lưu trữ ở SoC cao (hoãn); dự báo SoH/RUL; suy từ cell lên pack; accuracy/F1; kết luận cơ chế lão hoá; tuyên bố "đầu tiên".

## 5. Dữ liệu

| Vai trò | Dataset | Cell | Cụm bootstrap | Trạng thái |
|---|---|---:|---|---|
| dev | Severson 2019 batch 1, 2 | 84 | (batch, policy) | Đọc từ raw, có SHA-256 |
| dev | Severson batch 2018-02-20 | 47 | (batch, policy) | Báo riêng |
| dev | Severson batch 3 (2018-04-12) | 40 | (batch, policy) | **File tải thiếu, cần owner tải lại** |
| dev | ISU-ILCC | 251 | 63 nhóm | Bảng điều kiện đã trích; RPT tuần, C/5 và C/2 |
| dev | Oxford Dataset 1 | 8 | từng cell (8 cell lặp) | Sửa 20/11: có khoảng tin cậy, rộng vì n = 8 |
| xác nhận | Samsung INR18650-25R, Mendeley doi:10.17632/npjy7vdgky.1 | 28 | [MỞ] | **Chưa tải, cần owner cho phép**; không mở trước freeze; một điều kiện nên không xác nhận được H5, H6 |

Giấy phép: Severson CC BY 4.0 (xác minh 19/11), ISU-ILCC CC BY 4.0, Oxford ODbL (share-alike áp lên bảng dẫn xuất), dataset xác nhận CC BY 4.0. Không gộp dataset; không so "chu kỳ" giữa dataset (Severson: chu kỳ; ISU: tuần RPT; Oxford: mốc 100 chu kỳ lái).

## 6. Phương pháp

1. **Đọc:** kiểm SHA-256; quy tắc loại cell Severson theo danh sách tác giả, bỏ điểm Q ngoài (0,5; 1,3) Ah; quy tắc ISU, Oxford [MỞ].
2. **Engine EOL tham số hoá** (viết mới 01/2027): vào (bộ định nghĩa, cell), ra khoảng EOL (lần đo cuối trên ngưỡng; lần đo đầu dưới ngưỡng] và trạng thái right-censor.
3. **Quét:** đổi một trục mỗi lần, và đủ tổ hợp trên tập core; báo cả core và extended.
4. **Thước đo:** trung vị và p90 của w theo dataset × trục; r; số cell đổi censor; Kendall τ; kiểm ΔN ≈ ΔSoH/độ dốc.
5. **Phân tầng H5:** (a) tercile của |dSoH/dN| tại điểm cắt (hồi quy 5 điểm quanh điểm cắt, trong từng dataset); (b) trước/sau knee, knee bằng Bacon–Watts và Kneedle, kiểm độ nhạy bằng bisector hoặc tangent-ratio; báo bất đồng và số cell không có knee. Đề xuất làm trơn: Severson trung vị trượt 5 chu kỳ, ISU không làm trơn [MỞ].
6. **Phân tầng H6:** ISU theo tốc độ sạc ≤ 1C / (1; 2]C / > 2C và DoD trung bình < 40% / 40–80% / > 80% [MỞ]; Severson theo (batch, policy). Ở Severson giai đoạn và chế độ bị trộn: báo song song, không quy nguyên nhân.
7. **Suy diễn:** bootstrap bách phân vị theo cụm, B = 2000, seed cố định; báo cỡ hiệu ứng, không p-value. ISU 3–4 cell mỗi nhóm: không diễn giải khác biệt khi CI chồng nhau.
8. **Flip–tolerance:** lưới claim tổng hợp (claim/EOL 0,5–1,5), dung sai 0–20%.
9. **Freeze:** một commit gồm bản đăng ký, bảng nguồn, mã, manifest SHA-256; sau đó mới mở dataset xác nhận; thay đổi sau freeze ghi "deviation".

## 7. Verification (tính có đúng không)

| Kiểm tra | Cách làm | Trạng thái |
|---|---|---|
| Toàn vẹn dữ liệu | SHA-256 trước khi đọc mọi file thô | Đã có (Severson, bảng ISU) |
| Bộ đọc đúng | Tái tạo `cycle_life` của dataset: 43/43 (batch 1+2) và 39/39 (batch 2018-02-20), sai ≤ 1 chu kỳ | **Đạt 14/11** |
| Engine đúng | Quỹ đạo tổng hợp có EOL biết trước; kiểm ΔN ≈ ΔSoH/độ dốc | Viết cùng engine 01/2027 |
| Phân biệt được | Đối chứng âm phải cho w lớn | Đã đăng ký trong bản nháp |
| Phân tầng vững | Knee bằng ≥ 2 phương pháp; báo bất đồng | Bài gốc [META] + Attia 2022 [FT]; đếm chặt 0/4 |
| Tái lập | Chạy lại sạch, seed cố định, manifest hash | Quy trình có sẵn từ nhánh A |

## 8. Validation (kết luận có đúng và tổng quát không)

| Kiểm tra | Cách làm | Trạng thái |
|---|---|---|
| Không chỉnh sau khi xem | Đăng ký trước giả thuyết, ngưỡng, điểm cắt, tham số làm trơn; deviation ghi rõ | Bản nháp; còn mục [MỞ] |
| Định nghĩa hợp lệ | ≥ 2 nguồn độc lập mỗi mức; chuyên gia pin ký. G2 tính trên cả 28 mức, đếm thường, báo kèm đếm chặt (PREREG §4) | 18/28 = 64% (chặt 14/28 = 50%); chưa có chuyên gia |
| Lặp ngoài dữ liệu dev | Dataset Samsung 25R mở sau freeze | Chưa tải |
| Nhất quán văn liệu | Capacity/energy cùng chiều Preger, Dubarry; hai mẫu số trên Severson khớp Lecu | Đã đọc (Preger, Lecu toàn văn, nhưng số trong bảng của Lecu chưa trích được nên chưa so khớp được; Dubarry tóm tắt) |
| Đánh giá độc lập | Chuyên gia, giảng viên, phản biện tạp chí | Chưa có |

## 9. Điều kiện cần, điều kiện đủ và kịch bản

**Cần** (thiếu thì dừng hoặc hạ mục tiêu): (1) chuyên gia pin ký bộ định nghĩa (G2: 15/12, muộn nhất 31/01); (2) ≥ 70% mức có ≥ 2 nguồn, hoặc loại mức thiếu nguồn và ghi rõ; (3) tải lại Severson batch 3, được phép tải dataset xác nhận; (4) giấy phép như mục 5; (5) chưa có bài tương đương; (6) môn học xong trước, nhánh B ≤ 1/3 số giờ đến 31/12 (G3).

**Đủ:**

| Cổng | Hạn | Điều kiện | Đạt | Không đạt |
|---|---|---|---|---|
| G4 | 31/01/2027 | H1 + H2, một trục ngoài ngưỡng ≥ 25% phương sai | Bài đầy đủ | Short communication |
| G4b | 31/01/2027 | Tuỳ chọn: gate theo khoảng EOL tốt hơn gate ngẫu nhiên cùng coverage (CI không chứa 0) | Giữ E5 | Bỏ E5 |
| G5 | 28/02/2027 | H4 lặp lại | Tuyên bố tổng quát | Case study 3 dataset |
| G6 | 01/03/2027 | Có người chấm thứ hai cho case study claim thật | Giữ | Bỏ (đang nghiêng về bỏ, Lecu đã làm A123) |
| G7 | 15/04/2027 | Bản thảo + chạy lại sạch | Nộp tạp chí | arXiv + Data in Brief |

**Kịch bản:** (tốt, khó vì CI Oxford rộng) H2 đạt trên ISU/Oxford, trượt trên Severson, H4 lặp lại → "độ nhạy phụ thuộc hình dạng đường suy giảm", H5 giải thích; (trung bình) H1 đạt, H2 trượt → kết quả âm có ích, short communication; (xấu) không có chuyên gia → báo cáo kỹ thuật + bảng nhãn EOL (Data in Brief). Mọi kịch bản đều có sản phẩm công bố.

## 10. Kế hoạch công việc

Giờ là **ước lượng sơ bộ, chưa đo** (PAPER_PLAN §5: lõi 106–192 h; kèm xác nhận 116–216 h; R5: giai đoạn/chế độ +15–25 h).

| Gói | Thời gian | Việc | Sản phẩm | Giờ ước lượng | Cổng |
|---|---|---|---|---|---|
| WP1 Nền dữ liệu | 11/2026 | Sửa parser ISU, lock môi trường (xong); bộ đọc Severson có SHA (xong); bảng 63 nhóm ISU (xong); đọc Lecu, Preger (xong); khảo sát giai đoạn/chế độ R5 (xong); tải lại Severson batch 3 | Bộ đọc, bảng điều kiện | phần lớn đã dùng | G1 (đạt 11/11) |
| WP2 Bộ định nghĩa | 26/11–31/12 | Bảng nguồn lên ≥ 70%; tập core/extended; đối chứng âm; nguồn knee; điểm cắt tầng và tham số làm trơn; quy tắc loại ISU/Oxford; bản đăng ký hoàn chỉnh; chuyên gia ký | Bảng nguồn, bản đăng ký | phần còn lại của trần 25–35 h, trần tính cho cả 11 và 12/2026 | G2, G3 |
| WP3 Engine và phân tích dev | 01/2027 | Engine tham số hoá; test quỹ đạo tổng hợp; E2/E3 trên 3 dataset; H1, H2, H3; phân tầng H5, H6; flip–tolerance | Bảng w, r; hình theo tầng | 40–70 | G4, G4b |
| WP4 Freeze và xác nhận | 02/2027 | Freeze commit; tải và mở Samsung 25R; H4; ghi deviation | Kết quả xác nhận | 20–40 | G5 |
| WP5 Đóng gói và viết | 03/2027 | Gói tái lập, checklist báo cáo, bảng nhãn EOL; quyết case study; viết bản thảo | Bản thảo, gói | 25–45 | G6 |
| WP6 Hoàn thiện và nộp | 04/2027 | Chạy lại sạch; giảng viên/chuyên gia đọc; nộp + preprint | Bài nộp | 15–25 | G7 |

Tạp chí (chưa xác minh trên trang tạp chí): Journal of Energy Storage hoặc Batteries & Supercaps; dự phòng Batteries (MDPI, rủi ro trùng nơi đăng với Lecu); Data in Brief nếu chỉ phát hành bảng nhãn.

## 11. Tài nguyên

| Loại | Cụ thể |
|---|---|
| Người | Owner (thực hiện chính); một chuyên gia pin (ký bộ định nghĩa, điểm cắt, tham số); giảng viên/đồng tác giả đọc bản thảo; người chấm thứ hai chỉ khi giữ case study |
| Thời gian | Như mục 10; dồn vào 01–04/2027 |
| Dữ liệu | Severson, ISU-ILCC, Oxford, Samsung 25R; không cần đo mới |
| Tính toán | Laptop hiện có, không GPU; đĩa đủ cho vài GB dữ liệu thô |
| Phần mềm | `.venv-bev` khoá; engine viết mới; không tái dùng code benchmark cũ (PAPER_PLAN §9) |
| Văn liệu | Một số bài trả phí; kiểm Google Scholar thủ công trước freeze |
| Chi phí xuất bản | Chưa xác định |

## 12. Rủi ro

| Rủi ro | Khả năng | Tác động | Giảm thiểu | Dấu hiệu kích hoạt |
|---|---|---|---|---|
| Không có chuyên gia pin | Trung bình | Cao | Hỏi giảng viên giới thiệu ngay; xem mục 13 | 15/12 chưa có người nhận |
| H2 trượt diện rộng | Trung bình | Trung bình | Đường lui short communication đã đăng ký | Kết quả E2 01/2027 |
| Bảng nguồn không đạt 70% | Trung bình | Trung bình | Loại mức thiếu nguồn, ghi rõ | 31/12 |
| Bài tương đương xuất hiện | Thấp | Cao | Kiểm lại trước freeze; tiêu chí dừng PAPER_PLAN §6 | Kết quả tìm kiếm |
| Dataset xác nhận lỗi hoặc thiếu | Thấp–trung bình | Trung bình | Case study 3 dataset | Khi tải sau freeze |
| Phình phạm vi (thêm SoC, lưu trữ, dữ liệu mới) | Trung bình | Cao | Mọi thêm mới ngoài bản đăng ký thành bài sau | Đề xuất thêm việc trước freeze |
| Môn học trễ | Thấp | Cao | Trần 1/3 giờ đến 31/12 (G3) | Báo cáo cuối kỳ trễ |

## 13. Đề xuất hợp tác (chờ giảng viên duyệt; không thuộc bản đăng ký)

Nguồn: đề cương "Research on Lithium Plating Threshold for Fast-Charging Protocol Design of Lithium-Ion Batteries" của Vo Duy Thanh (VinUniversity; hướng dẫn Ahmad Hajjar, Hai Hung Pham), owner nhận 20/11; file ở máy owner, không đưa vào repo. Hai câu hỏi của họ: RQ1 ngưỡng điện thế điện cực âm suy từ mô hình điện hoá–nhiệt–lão hoá (PyBaMM) đã hiệu chỉnh bằng dữ liệu giữ dung lượng, so với 0 và 15 mV; RQ2 các protocol tối ưu (iL-SHADE) chạy dài hạn thế nào về thời gian sạc, nguy cơ plating, suy giảm. Cell lăng trụ 122 Ah, Arbin; RPT định kỳ (dung lượng, DCIR); SEM/XPS sau chu kỳ. Mô phỏng sơ bộ 26–30 phút sạc; dài hạn đang chạy.

Phương án, xếp theo giá trị trên chi phí:

1. **Khoá trước cách đánh giá lão hoá của RQ2** (sớm, rẻ): chỉ số giữ dung lượng, mẫu số, rate RPT, số chu kỳ so sánh, xử lý cell chưa chạm 80% (censor hay ngoại suy). Đóng góp: mẫu pre-registration và bảng định nghĩa có nguồn.
2. **Độ vững thứ hạng protocol** (khi có dữ liệu dài hạn): áp tập định nghĩa đã đăng ký (mẫu số, ngưỡng, Ah/Wh nếu có V–Q, EOL theo DCIR); báo Kendall τ và kết luận "ngưỡng suy từ mô hình tốt hơn 0 mV" có giữ không. Chỉ mô tả.
3. **Độ nhạy của ngưỡng suy từ mô hình** (cần họ chạy lại mô hình): đổi định nghĩa đại lượng dùng để hiệu chỉnh (rate RPT, mẫu số) thì ngưỡng RQ1 có dịch không.
4. **Khác biệt protocol so với nhiễu cell lặp:** nhiều khả năng 1 cell mỗi protocol; dùng nhiễu cell lặp từ dữ liệu sạc nhanh công khai (Severson; Attia 2020 *Nature* trên cùng nền dữ liệu) làm mốc tham khảo, hoặc gợi ý lặp 2 cell cho 2 protocol chính.

Không sửa H1–H6; không gộp dữ liệu; bài 1 không phụ thuộc dữ liệu của họ. Trước 31/12 chỉ phương án 1 ở mức một buổi trao đổi và một bản mẫu, trong trần 1/3 giờ. Phương án 2–3 thành bài chung sau. Nếu anh Thanh là đồng tác giả, chuyên gia ký bộ định nghĩa vẫn phải là người độc lập.

Cần hỏi: hoá học cell (cắt 3,65 V trong hình gợi ý LFP, chưa xác nhận); số cell mỗi protocol; lịch và nội dung RPT (rate, SoC đo DCIR, có V–Q); số chu kỳ dự kiến và thời điểm có dữ liệu; định nghĩa giữ dung lượng/EOL họ dùng; quyền dùng dữ liệu; sự đồng ý của các thầy hướng dẫn.

Nhận xét về đề cương (để owner chuyển nếu thấy phù hợp; AI-assisted): tập ngưỡng không thống nhất (RQ1 nói 0 và 15 mV, mục 5 nói 0, 10, 15 mV, chú giải Hình 2 ghi 0, 15, 30 mV); "capacity retention" chưa định nghĩa; chưa nêu số cell mỗi protocol và hoá học; RQ1 hiệu chỉnh mô hình bằng dữ liệu giữ dung lượng, RQ2 lại so protocol bằng chính đại lượng đó, cần tách dữ liệu hiệu chỉnh và dữ liệu đánh giá để tránh vòng tròn; chưa trích Attia et al. 2020 (*Nature*, tối ưu protocol sạc nhanh).

## 14. Việc cần làm ngay và quyết định cần giảng viên

**Owner, sớm nhất:** tìm chuyên gia pin (hạn mềm 15/12); cho phép tải lại Severson batch 3 và tải dataset xác nhận; chốt hoặc nhờ chuyên gia chốt các mục [MỞ] trong `PREREG_DRAFT.md`.

**Xin giảng viên:** (1) duyệt hướng nghiên cứu và phạm vi; (2) giới thiệu chuyên gia pin hoặc nhận vai trò đồng tác giả; (3) ý kiến về hợp tác với anh Thành theo mục 13; (4) có công bố hash đăng ký ra ngoài (OSF) không; (5) tạp chí mục tiêu.
