# SOC AUDIT v3 — OCV‑lookup vs coulomb count trên Oxford (DEC‑V3‑006)

**Ngày:** 01/11/2026  
**Trạng thái:** audit hẹp đã chạy; **không** phải kiểm SoC đo, không mở RQ3.2.  
**Script:** `v3/analysis/soc_reconstruction_audit.py` (kiểm SHA‑256 dataset trước khi đọc).  
**Dữ liệu:** `v3/data/oxford_soc_audit.csv` — 24 dòng (8 cell × 3 characterization: đầu/giữa/cuối).

## 1. Câu hỏi và cách làm

Trong một chu kỳ **xả 1C** của Oxford, nếu suy SoC bằng cách tra **pseudo‑OCV** (40 mA, cùng cell cùng tuổi) thì lệch bao nhiêu so với **coulomb count**?

- `SoC_cc = |q_dc| / max|q_dc|` (biên chu kỳ xác định).
- `SoC_ocv = interp(V; đường OCV)` từ chính lần characterization đó.
- `Δ = SoC_ocv − SoC_cc` (điểm %); báo median/p90/max của `|Δ|`.

Đây là **sai khác giữa hai phương pháp tái tạo**, không phải sai số so với ground truth (không có BMS).

## 2. Kết quả

| Nhóm | Median \|Δ\| (điểm %) | p90 \|Δ\| | Max \|Δ\| | Khe V tại 50% SoC |
|---|---|---|---:|---:|
| Mới (chu kỳ 0) | **3,34–3,56** | 10,8–11,8 | 12,6–13,5 | −31,6 … −33,2 mV |
| Giữa đời | **5,26–6,55** | 9,9–11,2 | 12,1–13,3 | −40,5 … −47,2 mV |
| Già / cuối | **6,62–11,31** | 11,4–16,3 | 13,1–17,7 | −50,0 … −75,3 mV |

- Toàn bộ 24 điểm: median của các median = **6,12 điểm %**; xấu nhất **11,31** (Cell 2, chu kỳ 7.700); tốt nhất **3,34** (Cell 5, chu kỳ 0).
- **Xu hướng hệ thống:** Δ tăng theo tuổi cell, cùng chiều với khe điện áp tại 50% SoC (−32 mV → −75 mV). Nghĩa là polarization tăng khi cell già, không phải nhiễu ngẫu nhiên.

## 3. Diễn giải

1. Tra OCV trong lúc **đang xả 1C** cho SoC **cao hơn** coulomb count (Δ dương), vì điện áp bị kéo xuống bởi polarization; mức lệch tăng khi cell già (nội trở tăng).
2. Vì vậy **không thể** dùng một bảng OCV tĩnh (hoặc OCV của cell mới) để suy SoC trong cycling; OCV‑lookup chỉ dùng được ở **rest/low‑rate**.
3. Ngược lại, coulomb count trong một chu kỳ đầy đủ là chuẩn nội chu kỳ hợp lý (biên xác định), nhưng **không** kiểm được trôi giữa các chu kỳ — đúng như giới hạn đã ghi ở `EVIDENCE_DEPTH_v3.md` §4.

## 4. Kết luận (negative/limited result)

- Audit **không** ủng hộ việc thay coulomb count bằng OCV‑lookup trong dữ liệu cycling 1C: sai khác median 3–11 điểm %, p90 tới 16 điểm %.
- **Không** mở RQ3.2; **không** tạo claim SoC; **không** sửa D3‑7.
- Giá trị sử dụng: làm **lý do định lượng** để từ chối claim SoC từ dữ liệu lab, và làm tiền đề nếu sau này có BMS + ground truth (khi đó audit này là baseline sai số phương pháp).

## 5. Giới hạn

- Không ground truth; Δ là disagreement, không phải error.
- OCV curve lấy cùng tuổi cell (không kiểm trường hợp dùng OCV cell mới cho cell già — trường hợp đó sẽ tệ hơn).
- Chỉ xả 1C, 40 °C, 8 cell LCO pouch; không suy cho 18650/NMC hay pack.
- Chưa tách polarization khỏi hysteresis; chưa dùng rest period (dataset characterization không có rest dài trong segment này).
