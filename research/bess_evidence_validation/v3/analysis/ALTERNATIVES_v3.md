# ALTERNATIVES v3 — hướng thay thế cho các nút thắt còn lại

**Ngày:** 01/11/2026  
**Bối cảnh:** Oxford Tier A đã có (8 cell, 519 dòng characterization); SNL chờ email/licence; **0 nguồn BMS**; Severson không có RPT và không thể có.  
**Mục đích:** đề xuất hướng thay thế có thể quyết trong tuần, không đổi kết luận đã công bố.

---

## 1. Campaign 2 — bốn phương án dự phòng

| # | Nguồn | Quy mô / nội dung | Ưu | Nhược / việc phải kiểm | Trạng thái licence |
|---|---|---|---|---|---|
| 1 | **ISU‑ILCC** (Iowa State) — DOI `10.25380/iastate.22582234` | **238 pouch 502030**, 30 °C, **63 điều kiện** C‑rate/DOD khác nhau | n lớn, nhiều điều kiện → đủ stratum; DOI rõ; cùng phòng thí nghiệm | pouch ≠ 18650; chưa rõ có capacity check định kỳ hay chỉ per-cycle; phải kiểm licence trên figshare | **cần xác minh** (chưa đọc được licence text) |
| 2 | **CALCE** (Univ. of Maryland) | CS2/CX2 18650 (LCO/NMC), nhiều cell, có capacity check định kỳ | phổ biến, có RPT‑like; 18650 gần Severson hơn | điều kiện truy cập riêng; licence/terms phải đọc trang CALCE | **cần xác minh** |
| 3 | **NASA PCoE** Randomized Battery Usage (+ RPT/EIS) | n nhỏ (vài cell), có **RPT + EIS** định kỳ | Tier A bổ sung; dữ liệu công khai của NASA | không đủ quy mô campaign 2; cell LCO 18650 cũ | public (cần ghi nguồn) |
| 4 | **Oxford Path Dependent Dataset Part 1** (ORA) | cùng lab Oxford, protocol khác | dễ tải, licence giống Oxford | **không độc lập** (cùng lab, cùng thiết bị) → không được gọi campaign 2 | ODbL/DbCL (dự kiến) |

**Khuyến nghị:** thử **ISU‑ILCC** trước (n lớn nhất, DOI rõ, cùng loại pouch nhưng khác cell); nếu licence không ổn → **CALCE**; **NASA PCoE** chỉ dùng bổ sung RPT/EIS, không thay campaign 2; **Path Dependent** dùng làm "protocol 2" chứ không gọi independent campaign.

## 2. BMS / SoC — ba hướng, không hướng nào tạo ground truth

| # | Hướng | Nội dung | Đánh giá |
|---|---|---|---|
| a | **Descope RQ3.2** bằng DEC | Ghi rõ: không có BMS/charger + ground truth trong phạm vi; RQ3.2 chuyển future work | **Khuyến nghị** — trung thực, không mất gì đã có |
| b | **SoC reconstruction audit** (thay thế hẹp) | Dùng pseudo‑OCV của Oxford để kiểm sai số của tái tạo SoC bằng coulomb count + mốc OCV; **không** gọi là "SoC đo", không suy module/pack | Làm được ngay, phạm vi rõ, nhưng **không** trả lời RQ3.2 |
| c | Đối tác BMS | Xin log BMS + capacity check độc lập từ lab/công ty | Ngoài 31/12; chỉ mở nếu có đối tác |

**Khuyến nghị:** (a) + tuỳ chọn (b) nếu cần một mục thực nghiệm cho phần SoC.

## 3. "Tier A cho Severson" — không có; thay bằng chiến lược hai nguồn

- Severson **không thể** thành Tier A (không có phép đo 1C/RPT; đã kiểm 12/12 trace).
- Cách thay thế **không sửa D3-7**: claim chia hai lớp nguồn —
  - claim dung lượng tuyệt đối / 1C → **Oxford** (Tier A, 40 °C, 740 mAh);
  - claim trajectory/fade/cycle‑life → **Severson** (Tier B, 4C) hoặc **Oxford** (characterization trajectory);
  - so chéo hai nguồn → `not_comparable` trừ khi khai báo/hiệu chỉnh rate–T (D3-6).
- Đây là lý do C vẫn đúng: có Tier A để "neo", không cần nới định nghĩa.

## 4. Điều không nên làm

- Gọi Oxford Path Dependent là "campaign 2 độc lập" (cùng lab).
- Ghép Severson 4C với Oxford 1C thành một "capacity" duy nhất.
- Dùng pseudo‑OCV để tuyên bố SoC đo.
- Nới D3-7 chỉ để có kết quả dương.

## 5. Thứ tự thực hiện đề xuất

1. **Kiểm licence ISU‑ILCC** (đọc trang figshare + file license) — nếu OK: tải, hash, thêm register, đánh dấu `campaign2-candidate`.
2. Nếu ISU fail → **CALCE** (đọc terms trước khi tải).
3. Viết **DEC‑V3‑005** descope RQ3.2 (nếu anh đồng ý) + ghi future work.
4. (tuỳ chọn) **DEC‑V3‑006** phạm vi "SoC reconstruction audit" trên pseudo‑OCV Oxford.
5. Giữ email SNL (không mất gì); nếu SNL trả lời thì ưu tiên SNL vì có 0,5C check.

## 6. Điều kiện dừng

- Không nguồn nào trong 1–4 có licence rõ → **không** gọi campaign 2; V4 chuyển thành case study 1 campaign (Severson + Oxford khác protocol) và ghi rõ.
- Không có BMS → RQ3.2 đóng vĩnh viễn trong phạm vi đồ án.
