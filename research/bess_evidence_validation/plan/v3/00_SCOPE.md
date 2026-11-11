# 00 — v3.0 scope: aging-aware claim validation

**Ngày:** 31/10/2026  
**Trạng thái:** **Proposed** — chưa có hiệu lực. Mọi mục dưới đây cần một `DEC-V3-001` do owner (và advisor nếu có) ký trước khi mở task.  
**Căn cứ:** `v2/decisions/DEC-V2-001-scope.md` §35 (SoH/SoC fast-charge là track riêng, mở sau v2 G6, cần BMS/charger + ground truth); kết quả spike `v3_spike/README.md`; yêu cầu của owner 31/10/2026 muốn phát triển song song.

## 1. Câu hỏi nghiên cứu

- **RQ3.1:** Làm thế nào kiểm chứng một **claim về suy giảm** (dung lượng theo chu kỳ, cycle life, knee onset, SoH tại chu kỳ N) dựa trên evidence chuỗi, có phân biệt `consistent / inconsistent / not_comparable / insufficient` và **không** suy diễn từ cell lên pack?
- **RQ3.2 (conditional):** SoH/SoC **ước lượng** có thể được validate không, với điều kiện dữ liệu nào — và khi nào phải từ chối?

RQ3.1 là phần mở rộng tự nhiên của v2 (vẫn là claim vs evidence). RQ3.2 chỉ mở khi có BMS/charger + ground truth; nếu không, dừng ở RQ3.1.

## 2. Đơn vị phân tích

| Thành phần | v2 | v3 |
|---|---|---|
| Claim | một quantity tại một context | **trajectory claim**: quantity + cửa sổ chu kỳ + stage, hoặc cycle-life/knee claim |
| Evidence | một measurement point | **chuỗi đo** (cycle-level) + reference performance test, có locator/hash từng đoạn |
| Context | C-rate/T/SOC window/method | thêm: chu kỳ tham chiếu, protocol fast-charge, định nghĩa SoH, ngưỡng stage |
| Kết luận | 4 trạng thái | giữ nguyên 4 trạng thái + lý do theo giai đoạn |

## 3. Định nghĩa phải freeze trước V1

| ID | Nội dung | Lựa chọn | Đề xuất mặc định | Chốt ở |
|---|---|---|---|---|
| D3-1 | Định nghĩa SoH | D1 ngưỡng danh định (Q/1.1 Ah) hoặc D2 tỉ lệ tham chiếu (Q/Q₁) | **D2** cho claim khoa học; **D1** chỉ khi đối chiếu trực tiếp `cycle_life` của dataset | V0, `DEC-V3-002` |
| D3-2 | Chu kỳ tham chiếu | cycle 1 / trung bình 3 chu kỳ đầu / RPT gần nhất | trung bình 3 chu kỳ hợp lệ đầu tiên, khai báo rõ | V0 |
| D3-3 | Ngưỡng EOL | 80% (chuẩn ngành) / 70% / theo nhà sản xuất | 80%, ghi kèm "không dùng cho warranty" | V0 |
| D3-4 | Ngưỡng stage | BOL/MOL/EOL theo %SoH hay theo chu kỳ tuyệt đối | theo %SoH (90/80), **không** theo chu kỳ | V0 |
| D3-5 | Knee | phát hiện bằng đổi độ dốc / mô hình hai pha | chỉ báo `knee_observed` + phương pháp, không gán cơ chế | V1 |
| D3-6 | Chuẩn hoá so sánh | nhiệt độ, C-rate, DOD, protocol | phải bằng nhau hoặc hiệu chỉnh có công bố; thiếu → `not_comparable` | V0 |
| D3-7 | Evidence tối thiểu | summary scalar / curve / RPT / EIS | tối thiểu summary + RPT; EIS chỉ khi claim về điện trở | V0 |
| D3-8 | Cơ sở tham chiếu SOC | % của dung lượng BOL cố định / % dung lượng còn lại / SoC tuyệt đối từ coulomb count | khai báo cả hai khi so sánh: nhãn protocol là % của dung lượng tham chiếu cố định, còn SoC tái tạo là % dung lượng chu kỳ | V0 |

Spike cho thấy D3-1 không trung tính: đổi D1↔D2 lệch tới **35 chu kỳ** ở EOL (median 2) trên 39 cell. Vì vậy định nghĩa là **quyết định scope**, không phải chi tiết kỹ thuật.

## 4. Non-goals

- Không xây estimator production, không tích hợp BMS, không RUL production.
- Không gán **loại** lão hóa (LLI/LAM/SEI…) khi thiếu evidence loại (half-cell, dQ/dV, EIS, post-mortem).
- Không suy diễn cell → module/pack/BESS (giữ nguyên luật W2.4).
- Không sửa `v2/` (schema, shapes, mapping, benchmark, freeze) — chỉ **mở rộng** bằng artefact v3.
- Không chứng nhận, không tuyên bố "validated" khi chưa có V4 + IAA người.

## 5. Điều kiện dữ liệu

| Điều kiện | Trạng thái hiện tại | Chặn |
|---|---|---|
| Trajectory cell-level có locator/hash | **Có** (Severson 47 cell, CC BY 4.0, spike đã đọc) | — |
| ≥2 campaign độc lập | **Chưa** (G0.5b) | V4 (benchmark), mọi claim generalization |
| BMS/charger + ground truth cho SoC | **Chưa có** | RQ3.2, mọi claim SoC |
| Metadata cell (hoá học, format, nhà SX) | Một phần (Severson: A123 18650) | V2 fixtures |
| Licence rõ cho campaign 2 | Chưa (SNL candidate) | V4 |

Hệ quả: **V0–V3 chạy song song được** (phương pháp/ontology/model, không cần benchmark); **V4 phải chờ** G0.5b + dữ liệu BMS. Mở V0–V3 trước v2 G6 là ngoại lệ so với `DEC-V2-001` §35 → phải ghi trong `DEC-V3-001`.

## 6. Điều kiện ontology

1. **Sửa stub pin** (A3/A5 của `v2/reviews/W1.4/mapping_review.md`): pin module EDO thật thay `edo_0.39.0_electrochemistry.ttl` (28 triple, 0 class), hoặc khai báo electrode/electrolyte ngoài phạm vi.
2. Thêm term cho: degradation/aging process, capacity fade, resistance growth, knee, reference performance test — **chỉ term có nguồn**, không tự chế IRI.
3. Nếu dùng vocabulary lão hóa ngoài BTO/BattINFO (ví dụ bộ degradation-mode trong literature): phải là **stack riêng**, có pin + licence + audit như W1.4; không trộn namespace.
4. Giữ `stack_guard`: BTO-stack ≠ BattINFO-stack; không dùng IRI legacy chưa pin cho term mới.

## 7. Hợp đồng tích hợp với v2

| Loại | Nội dung |
|---|---|
| **Dùng lại nguyên trạng** | pin ontology + hash; `claim_v2`/`measurement_v2` schema; cơ chế freeze JCS/salt/cluster split; quy trình IAA; kỷ luật gate + review độc lập |
| **Mở rộng (file mới, không sửa)** | `v3/schema/claim_trajectory_v3.json` (tham chiếu `claimId` v2, thêm cửa sổ chu kỳ/stage); `v3/schema/context_v3.json` (**v2 chưa có context schema**); `v3/shapes/`; `v3/rules/`; `v3/cases/`; `v3/bench/freeze_v3.json` |
| **Không được đổi** | ngữ nghĩa R01–R06; `v2/shapes/v2.ttl`; nhãn/benchmark v2; `mapping_v2.csv` ngoài action A1–A9; bất kỳ file nào đang chờ IR của W1.4 |
| **Điểm nối dữ liệu** | v3 claim trỏ tới `claimId` v2 khi claim gốc là claim tĩnh; v3 evidence trỏ tới cùng `sourceId`/hash; không tạo bản sao nguồn |

## 8. Gate

| Gate | Điều kiện đóng | Ghi chú |
|---|---|---|
| **V0** | D3-1…D3-4, D3-6…D3-8 freeze + data register v3 + `DEC-V3-001/002` ký | owner; advisor nếu có |
| **V1** | ontology mở rộng đã pin + audit kiểu W1.4 (có IR người) + shapes/CQ v3 | chặn bởi A3/A5 |
| **V2** | model trajectory/stage + fixtures positive/negative; không cell→pack | |
| **V3** | rule engine v3 + regression + abstention | trước benchmark |
| **V4** | benchmark **freeze** + IAA người + coverage | chặn bởi G0.5b + BMS data |
| **V5** | external comparison + error/ablation + draft | |

## 9. Tiêu chí thành công / dừng

**Thành công tối thiểu (V3):** với 8–12 bundle cell-level từ ≥2 campaign, engine trả đúng stage-aware status; ≥3 finding `source_native` (ví dụ claim cycle-life không kèm protocol vs measurement có protocol → `not_comparable`); 100% claim thiếu reference cycle → `insufficient_evidence` chứ không đoán.

**Dừng nếu:** không pin được term lão hóa có nguồn (→ chỉ làm RQ3.1 mức quantity, bỏ stage ontology); hoặc chỉ có 1 campaign (→ báo cáo case study, không gọi benchmark); hoặc không có IR/IAA người (→ không gọi validated).

## 10. Rủi ro đặc thù

| ID | Rủi ro | Giảm thiểu |
|---|---|---|
| RK-V3-01 | Definition shopping (chọn D1/D2 theo kết quả) | freeze D3-1 trước khi xem status; ghi cả hai nếu lệch |
| RK-V3-02 | Stage leakage (nhãn stage suy từ chính outcome) | stage chỉ từ SoH đã freeze + reference cycle, không từ cycle_life |
| RK-V3-03 | Protocol confounding (20 policy, 1–vài cell/policy) | stratum theo policy; không pool; báo cell-level variance |
| RK-V3-04 | Pseudoreplication (coi chu kỳ là mẫu độc lập) | đơn vị thống kê = cell; cluster split theo cell |
| RK-V3-05 | Ontology overreach (gán cơ chế lão hóa không evidence) | D3-5 chỉ ghi `knee_observed`; cấm LLI/LAM/SEI không evidence |
| RK-V3-06 | SoC không có ground truth | RQ3.2 đóng băng đến khi có BMS; không suy SoC từ coulomb counting rồi gọi là đo |
| RK-V3-07 | Trộn stack pin | stack_guard + audit như W1.4 |
| RK-V3-08 | Scope creep ngược vào v2 | integration contract §7; mọi thay đổi v2 phải qua owner + IR |

## 11. Quan hệ với spike

`v3_spike/` chỉ là **bằng chứng khả thi** cho §2–§5 (trajectory đọc được, D1/D2 lệch tới 35 chu kỳ, "giai đoạn bình thường" phẳng ~200 chu kỳ, charge-time trôi +7,4 phút). Spike **không** tạo claim, **không** là V4, và không được trích như validation.

Bổ sung 31/10/2026 (đào sâu SoC): 12 trace V/I cho thấy nhãn protocol khớp điểm chuyển rate ở BOL (4/4, Δ ≤ 0,65 điểm) và điểm chuyển nằm ở **Ah tuyệt đối không đổi** qua các giai đoạn (0,6361 / 0,6601 / 0,2801 Ah) → xác nhận D3-8 là quyết định bắt buộc, không phải chi tiết. Ở EOL, 3/4 cell mất bước chuyển rate và chạm 3,6 V khi mới 19–46% SoC → "fast charge" không còn là protocol thiết kế; do đó D3-6 phải bao gồm **cửa sổ SOC thực đạt**, không chỉ nominal C-rate.
