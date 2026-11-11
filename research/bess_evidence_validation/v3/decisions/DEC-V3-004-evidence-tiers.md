# DEC-V3-004 — Sửa D3-7: hai mức evidence (Tier A / Tier B)

**Ngày:** 01/11/2026  
**Trạng thái:** **Withdrawn — owner chọn phương án C ngày 01/11/2026** (lấy Tier A trước, giữ D3-7 strict). Bản này không có hiệu lực; có thể mở lại sau khi có Tier A nếu vẫn cần dùng Severson cho claim trajectory.  
**Sửa (nếu được mở lại):** D3-7 trong `DEC-V3-002` (evidence tối thiểu). Không sửa D3-1…D3-6, D3-8.  
**Căn cứ:** `v3/analysis/EVIDENCE_DEPTH_v3.md`; trace 12/12 của Severson (xả 4,0 A, cut-off 2,0 V, 29,0–34,6 °C); mô tả study Oxford/SNL trên BatteryArchive (01/11/2026).

---

## 1. Vấn đề

D3-7 hiện viết "evidence tối thiểu = summary + RPT". Nhưng:

- nguồn duy nhất dùng được ngay (**Severson**) **không có RPT** — chỉ có capacity check **mỗi chu kỳ ở 4C**, cut-off 2,0 V, trong buồng điều nhiệt;
- tại thời điểm soạn (01/11/2026 sáng), hai nguồn có RPT (**Oxford**: characterization mỗi 100 chu kỳ, 40 °C; **SNL**: capacity check 3 chu kỳ 0,5C mỗi vòng) **chưa có file gốc** trong workspace, SNL còn thiếu licence. **Cập nhật cùng ngày:** Oxford đã tải và kiểm (Tier A local), nên lý do chính của bản sửa này không còn; DEC bị **withdrawn** theo lựa chọn C của owner.

Vì vậy D3-7 hiện biến **mọi** claim trajectory trên Severson thành `insufficient_evidence`, dù dữ liệu trả lời được câu hỏi trajectory. Đây là lệch định nghĩa, không phải thiếu dữ liệu.

## 2. Nội dung sửa (nếu được ký)

Thay D3-7 bằng bảng hai mức:

| Mức | Định nghĩa | Ví dụ trong register | Dùng được cho | Không dùng được cho |
|---|---|---|---|---|
| **Tier A — reference measurement** | phép đo dung lượng ở **rate/T/cut-off chuẩn khai báo**, tách khỏi chuỗi cycling (RPT/characterization định kỳ), có locator | Oxford (characterization 100 chu kỳ, 40 °C) — *đã tải 01/11/2026*; SNL (capacity check 0,5C) — *chưa có raw* | claim dung lượng tuyệt đối; so datasheet/1C; so khác protocol; mọi claim cần "reference capacity" | — |
| **Tier B — in-protocol capacity check** | dung lượng **mỗi chu kỳ** ở đúng rate/T/cut-off của protocol đang chạy, lặp lại được, có locator | Severson (4C, 2,0 V, 29–35 °C) | trajectory/fade/stage/knee/cycle-life **trong cùng protocol**; so sánh tương đối giữa cell cùng protocol | capacity tuyệt đối; so datasheet 1C; so khác protocol/rate; suy SoH ước lượng |

Quy tắc bắt buộc:

1. Mọi evidence phải ghi `evidenceTier` (`A`/`B`), `measurementRate`, `cutoffVoltage`, `temperatureBasis`, `locator`.
2. Claim phải khai báo mức tối thiểu; **thiếu Tier A thì claim tuyệt đối/1C là `insufficient_evidence`**, không được hạ xuống Tier B.
3. **Cấm** gọi Tier B là "capacity at 1C", "rated capacity", "RPT".
4. So sánh hai protocol khác rate/T **không** được coi là comparable nếu không có hiệu chỉnh công bố (D3-6 giữ nguyên).
5. Không thay đổi D3-1/D3-2: SoH vẫn là tỉ lệ với `Q_ref` theo D3-2, **cùng rate** với chuỗi đang xét — nếu `Q_ref` lấy từ chu kỳ 4C thì SoH là "SoH ở 4C", phải ghi rõ.

## 3. Hệ quả nếu ký

- RQ3.1 chạy được trên Severson ngay với nhãn Tier B; benchmark v3 có thể có finding dương **trong phạm vi protocol**, không tuyên bố capacity chuẩn.
- **0 claim Tier A** hiện có → mọi claim tuyệt đối/1C sẽ `insufficient_evidence` cho đến khi tải Oxford/SNL raw.
- RQ3.2 (SoH/SoC ước lượng) **không đổi**: vẫn đóng, vì không có BMS.
- Ablation V5.2 phải báo cả Tier A (nếu có) và Tier B.

## 4. Không thuộc phạm vi DEC này

- Không tải dữ liệu, không xin licence, không mở V4.
- Không sửa D3-1/D3-2/D3-6/D3-8.
- Không cho phép dùng Tier B để so datasheet hay công bố "validated".

## 5. Ký

| Vai trò | Tên | Ngày | Chữ ký |
|---|---|---|---|
| Owner | ________________ | ______ | ________ |
| Advisor (nếu có) | — không có advisor | — | — |

**Chưa ký — đang là Proposed.** Nếu owner chọn phương án B (giữ D3-7 strict) thì DEC này bị huỷ, không sửa gì.
