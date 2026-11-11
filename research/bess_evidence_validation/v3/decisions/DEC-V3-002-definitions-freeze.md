# DEC-V3-002 — Freeze định nghĩa D3-1…D3-8 cho v3.0

**Ngày:** 01/11/2026  
**Trạng thái:** **Approved by owner 01/11/2026 — 8 định nghĩa D3-1…D3-8 có hiệu lực; advisor vắng (không có).**  
**Người đề xuất:** R  
**Phạm vi:** v3.0 — V0.1 (định nghĩa); **không** mở V1, không tạo benchmark, không tạo claim  
**Căn cứ:** `plan/v3/00_SCOPE.md` §3 và §8; `plan/v3/01_WBS.md` V0.1; `v3/decisions/DEC-V3-001-scope.md` (đã ký cùng ngày 01/11/2026); `v3_spike/README.md` và `v3_spike/out/*.json`; `v2/decisions/DEC-V2-001-scope.md` §1, §35  
**Liên quan:** `v3/data/register_v3.csv`; `v3/decisions/RISK_REGISTER_V3.md`; `v3/protocol/freeze_v3.md`; `v3/TASK_STATUS.md`

---

## 1. Freeze này là gì, và không là gì

Đây là bản chốt **giá trị mặc định** cho 8 định nghĩa D3-1…D3-8. Từ sau ngày ghi trên, mọi rule, model, fixture và nhãn của v3 phải dùng đúng các giá trị này và phải ghi lại định danh định nghĩa đã dùng (`sohDefinition`, `referenceCycle`, `eolThreshold`, `stageRule`, `socBasis`, …). Không rule nào được tự chọn định nghĩa khác cho thuận kết quả.

Freeze này **không**:

- mở V1, không pin ontology, không tạo shape/rule/bundle;
- chốt benchmark, salt, ngày freeze hay split (xem `v3/protocol/freeze_v3.md`);
- biến spike thành validation hay benchmark;
- thay `DEC-V3-001` (đã ký ngày 01/11/2026; V1 được mở nhưng V2–V5 chưa);
- cho phép dùng SoH như một **ước lượng**. SoH trong v3 là tỉ lệ dung lượng **đo được** với công thức công bố; RQ3.2 (SoH/SoC ước lượng) vẫn đóng cho đến khi có BMS/charger + ground truth theo `DEC-V2-001` §35.

### 1.1. Tuyên bố chống definition shopping

**Freeze này được chốt trước khi xem bất kỳ status benchmark nào. Tính đến 01/11/2026 chưa có benchmark v3, chưa có bundle, chưa có claim v3, và chưa có status `consistent / inconsistent / not_comparable / insufficient_evidence` nào được tính cho bất kỳ claim nào. Vì vậy đây không phải definition shopping.**

Nói rõ hơn để người review sau kiểm được:

- Spike `v3_spike/` chỉ là phép **mô tả** trên 47 cell (26.904 dòng summary) + 12 trace V/I; spike không tạo claim, không có nhãn, không có status. Các số của spike được trích ở đây để **chứng minh độ nhạy** của định nghĩa (ví dụ D1↔D2 lệch tới 35 chu kỳ), không phải để chọn định nghĩa nào cho kết quả thuận hơn.
- Không có outcome nào để chọn: chưa có rule engine v3, chưa có tập test, chưa có nhãn người.
- Nếu sau này có người lập luận rằng D1 (hoặc D2) "cho kết quả đẹp hơn", lập luận đó **không** phải căn cứ hợp lệ để sửa freeze; muốn sửa phải theo §5 và phải công bố cả hai kết quả (xem RK-V3-01).
- Việc spike được đọc trước khi freeze là **có thật** và được ghi ở đây; điểm tựa chống shopping là không có status/benchmark nào tồn tại ở thời điểm freeze, cộng với nghĩa vụ báo cáo cả D1 và D2 ở V5.2 (ablation) nếu claim liên quan tới EOL/cycle life.

---

## 2. Bảng chốt (giá trị mặc định)

| ID | Nội dung | Giá trị chốt | Chốt ở |
|---|---|---|---|
| D3-1 | Định nghĩa SoH | **D2**: `SoH_k = Q_k / Q_ref`; **D1** (`Q_k / 1,1 Ah`) chỉ khi đối chiếu trực tiếp `cycle_life` của dataset | V0, DEC này |
| D3-2 | Chu kỳ tham chiếu | trung bình **3 chu kỳ hợp lệ đầu tiên**, khai báo rõ chỉ số | V0, DEC này |
| D3-3 | Ngưỡng EOL | **80%** `Q_ref`; ghi kèm **"không dùng cho warranty"** | V0, DEC này |
| D3-4 | Ngưỡng stage | theo **%SoH**: BOL > 90%, MOL 80–90%, EOL < 80%; **không** theo chu kỳ tuyệt đối | V0, DEC này |
| D3-5 | Knee | chỉ ghi `knee_observed` + phương pháp + tham số; **cấm** gán cơ chế | nghĩa vụ biểu diễn ở V0; **tham số phương pháp ở V1** |
| D3-6 | Chuẩn hoá so sánh | khớp hoặc hiệu chỉnh **có công bố**; thiếu → `not_comparable`; bắt buộc khai báo **cửa sổ SOC thực đạt** | V0, DEC này |
| D3-7 | Evidence tối thiểu | **summary + RPT**; EIS chỉ khi claim về điện trở | V0, DEC này |
| D3-8 | Cơ sở tham chiếu SOC | khai báo **cả hai**: nhãn protocol = % dung lượng tham chiếu cố định (mức BOL); SoC tái tạo = % dung lượng chu kỳ | V0, DEC này |

Ràng buộc chung: mọi artefact v3 phải ghi `definitionId` (DEC-V3-002) + giá trị định nghĩa đã dùng; thiếu → artefact invalid ở V2, không phải "mặc định ngầm".

---

## 3. Chi tiết từng định nghĩa

### 3.1. D3-1 — Định nghĩa SoH

| Trường | Nội dung |
|---|---|
| **Giá trị chốt** | Mặc định cho claim khoa học là **D2**: `SoH_k = Q_k / Q_ref`, với `Q_ref` theo D3-2. **D1** (`SoH_k = Q_k / 1,1 Ah`, dung lượng danh định) **chỉ** được dùng khi đối chiếu trực tiếp trường `cycle_life` của dataset (vì `cycle_life` được tạo bằng ngưỡng 80% của 1,1 Ah = 0,88 Ah). Mọi artefact phải ghi `sohDefinition` (giá trị D1 hoặc D2) và `referenceCycle`. |
| **Căn cứ** | Spike: 39/47 cell có `cycle_life` xác định; chênh lệch chu kỳ EOL giữa D1 và D2 là **median 2, max 35 chu kỳ** trên 39 cell; `Q₁` đo được 1,06–1,10 Ah, không bằng đúng 1,1 Ah. `DEC-V2-001` §1 cấm SoH/SoC trong core v2; v3 chỉ dùng SoH như tỉ lệ dung lượng có công thức, không phải estimator. |
| **Hệ quả nếu đổi** | EOL của từng cell dịch tới 35 chu kỳ (median 2) → nhãn MOL/EOL, cycle-life claim và mọi so sánh stage đổi theo; so sánh với số công bố dùng D1/nominal trở thành `not_comparable` nếu không khai báo; phải re-label và freeze lại (V4). Không được "chọn D1 cho cell này, D2 cho cell khác". |
| **Ai được đổi** | Chỉ owner (và advisor nếu có) bằng một DEC-V3-00x **supersede**, trước khi mở V1; sau V1 phải mở lại V1/V2, re-freeze và re-label. Rule/model/reviewer không có quyền override. |

### 3.2. D3-2 — Chu kỳ tham chiếu

| Trường | Nội dung |
|---|---|
| **Giá trị chốt** | `Q_ref` = trung bình **3 chu kỳ hợp lệ đầu tiên**. "Hợp lệ" = có `Q_discharge` hữu hạn, > 0, không phải chu kỳ checkpoint/RPT, không thuộc chu kỳ khởi động đã bị loại vì lỗi ghi. Nếu < 3 chu kỳ hợp lệ: dùng số hợp lệ và ghi `referenceCycleCount`; nếu 0: `insufficient_evidence`, **không** fallback về dung lượng danh định. Phải ghi rõ chỉ số chu kỳ đã dùng trong evidence, không chỉ ghi "3 chu kỳ đầu". |
| **Căn cứ** | `00_SCOPE` §3 (đề xuất mặc định). Spike dùng `Q₁` **đơn lẻ**; độ nhạy của việc lấy trung bình 3 chu kỳ **chưa được đo** — chưa xác minh. `Q₁` giữa các cell là 1,06–1,10 Ah, cho thấy biến thiên giữa cell là đáng kể, nhưng không nói gì về biến thiên giữa 3 chu kỳ đầu của cùng một cell. |
| **Hệ quả nếu đổi** | `SoH` dịch theo `(Q₁ − mean₃)/Q_ref`; cell có chu kỳ đầu bất thường có thể đổi stage; so sánh với dataset/bài báo dùng cycle-1 reference phải khai báo sai lệch; nếu đổi sang RPT gần nhất thì mọi claim dựa trên trajectory cycle-level phải xét lại. |
| **Ai được đổi** | Owner + advisor bằng DEC supersede trước V1; sau V1 phải re-freeze và re-label. |

### 3.3. D3-3 — Ngưỡng EOL

| Trường | Nội dung |
|---|---|
| **Giá trị chốt** | **EOL = 80%** của `Q_ref` theo D2. Ghi kèm nhãn **"không dùng cho warranty"**. `cycle_life` của dataset (80% của 1,1 Ah) chỉ dùng khi đối chiếu trực tiếp, theo D3-1/D1. Không suy warranty, không suy tuổi thọ dịch vụ, không suy RUL từ ngưỡng này. |
| **Căn cứ** | `00_SCOPE` §3; spike: 39 cell đạt 80% trong dữ liệu; `cycle_life` min/median/max = 392/472/1.186 chu kỳ; ngưỡng 80% nominal chính là quy ước tạo ra `cycle_life`. Warranty cần điều kiện vận hành (T, C-rate, cửa sổ SOC, calendar aging, chuẩn đo) mà register v3 **không có** cho bất kỳ nguồn nào. |
| **Hệ quả nếu đổi** | 70% → EOL muộn hơn, số cell ở EOL giảm, so sánh với tài liệu dùng 80% thành `not_comparable`; 80% theo D1 khác D2 tới 35 chu kỳ; dùng ngưỡng làm warranty là overclaim (xem RK-V2-14 tương ứng ở v2). |
| **Ai được đổi** | Owner + advisor bằng DEC supersede trước V1; không được đổi riêng cho từng claim. |

### 3.4. D3-4 — Ngưỡng stage

| Trường | Nội dung |
|---|---|
| **Giá trị chốt** | Stage theo **%SoH**: **BOL** `SoH > 0,90`; **MOL** `0,80 ≤ SoH ≤ 0,90`; **EOL** `SoH < 0,80`. Quy ước biên: đúng 0,90 thuộc MOL; đúng 0,80 thuộc MOL (EOL là bất đẳng thức ngặt). **Không** dùng chu kỳ tuyệt đối. Nhãn stage phải lưu kèm `SoH` tại chu kỳ đó, `sohDefinition`, `referenceCycle`, và chu kỳ đầu tiên vượt ngưỡng. |
| **Căn cứ** | Spike: tại cùng chu kỳ 400, `SoH` D2 p10/median/p90 = 0,828/0,915/0,995 — cùng một chu kỳ tuyệt đối, các cell trải từ MOL tới BOL; `cycle_life` 392–1.186 (chênh ~3×) nên ngưỡng theo chu kỳ tuyệt đối không so sánh được giữa cell; "giai đoạn bình thường" gần phẳng trong ~200 chu kỳ đầu. Lưu ý: spike dùng "BOL = chu kỳ 1–100" như quy ước **mô tả**; quy ước đó **không** phải nhãn stage v3 và không được kế thừa. |
| **Hệ quả nếu đổi** | Stage distribution lệch mạnh (cell dài như cell 34, `cycle_life` 1.186, ở MOL lâu hơn nhiều); mọi stratum stage trong benchmark đổi; so sánh BOL/MOL/EOL giữa cell đổi nghĩa; ngưỡng 90/80 khác đi phải re-label toàn bộ. |
| **Ai được đổi** | Owner + advisor bằng DEC supersede trước V1; sau V1 re-freeze + re-label. |

### 3.5. D3-5 — Knee

| Trường | Nội dung |
|---|---|
| **Giá trị chốt** | Chỉ được ghi `knee_observed` (bool) + `kneeMethod` + `kneeParams` (+ `kneeCycle`/`kneeSoH` nếu xác định được). **Cấm** gán cơ chế lão hóa (LLI/LAM/SEI/…), cấm kết luận nhân quả "knee do protocol" hay "knee do chuyển pha". **Phương pháp và tham số phát hiện knee chốt ở V1** (đúng cột "Chốt ở" của `00_SCOPE` §3) và phải pre-register trước khi xem outcome. |
| **Căn cứ** | Spike: hệ số tăng tốc fade median **20,8×** (p10–p90 3,5×–111×) → một tốc độ fade tuyến tính duy nhất không bảo vệ được, nhưng cũng cho thấy ngưỡng knee rất nhạy với tham số; 12 trace cho thấy ở EOL **3/4 cell mất bước chuyển rate** và chạm 3,6 V khi mới 19–46% SoC, nên "knee" quan sát được có thể phản ánh **cách protocol được thực thi**, không phải cơ chế; không có EIS, dQ/dV, half-cell, post-mortem → không có evidence loại. |
| **Hệ quả nếu đổi** | Cho phép gán cơ chế = ontology overreach (RK-V3-05) và claim không kiểm chứng được; đổi phương pháp/tham số knee phải re-label knee và ảnh hưởng mọi finding về knee; đổi sau khi xem outcome là vi phạm RK-V3-01/02. |
| **Ai được đổi** | Nghĩa vụ biểu diễn: owner ký ở DEC này. Tham số phương pháp: R đề xuất, owner chốt ở V1 **trước** outcome; sau đó chỉ supersede bằng DEC. |

### 3.6. D3-6 — Chuẩn hoá so sánh

| Trường | Nội dung |
|---|---|
| **Giá trị chốt** | Hai phía so sánh phải khớp trên các trục: nhiệt độ, C-rate (**kèm cơ sở C-rate**, xem D3-8), DOD/cửa sổ SOC **thực đạt**, protocol, reference cycle, ngưỡng EOL, định nghĩa SoH. Khác nhau thì phải có **hiệu chỉnh có công bố** (công thức + tham chiếu + áp dụng cho cả hai phía). Thiếu trục hoặc thiếu hiệu chỉnh → `not_comparable`; **không** nội suy, không "gần đúng", không im lặng bỏ trục. Bắt buộc khai báo **cửa sổ SOC thực đạt**, không chỉ nominal C-rate. |
| **Căn cứ** | Spike §3.5.3: ở EOL, 3/4 cell mất bước chuyển rate và chạm 3,6 V khi mới 19–46% SoC (cell 0: 32,47%; cell 19: 18,75%; cell 16: 45,61%); CV kéo dài (cell 0: 18,2 → 30,1 phút); độ nhạy mẫu số SoC tới **6,33 điểm** ở EOL. Nghĩa là "fast charge" ở BOL và ở EOL là hai chế độ sạc khác nhau nếu không khai báo cửa sổ SOC. |
| **Hệ quả nếu đổi** | Nhiều claim fast-charge sẽ thành `not_comparable` → coverage giảm; đó là hệ quả **có chủ ý**. Bỏ yêu cầu cửa sổ SOC sẽ tạo false comparability (so BOL với EOL) — lỗi nghiêm trọng hơn coverage thấp; nới "gần đúng" sẽ làm status phụ thuộc người chấm. |
| **Ai được đổi** | Owner + advisor bằng DEC supersede trước V1; mọi hiệu chỉnh phải được công bố trong trace của rule, không được giấu trong code. |

### 3.7. D3-7 — Evidence tối thiểu

| Trường | Nội dung |
|---|---|
| **Giá trị chốt** | Tối thiểu **summary + RPT** (reference performance test) cho claim về suy giảm/reference performance; **EIS chỉ khi claim về điện trở**. Mọi evidence phải có locator + SHA-256. Cấm dùng summary đơn lẻ để thay RPT; cấm dùng EIS để nâng một claim không phải về điện trở. |
| **Căn cứ** | `00_SCOPE` §3. Spike có 26.904 dòng summary nhưng **không thấy RPT riêng** (chưa xác minh), không có EIS, không có SoC đo; trường `ir_ohm` có theo chu kỳ nhưng **chưa xác minh** đó là RPT hay ước lượng trong chu kỳ. Register v3 hiện **0 nguồn** khai báo có RPT. |
| **Hệ quả nếu đổi** | Với register hiện tại, claim cần RPT sẽ trả `insufficient_evidence` — kể cả khi trajectory summary đọc được. Đây là hệ quả đã biết, không phải lỗi engine. Nếu owner muốn dùng summary-only cho claim trajectory, phải có **DEC mới**; rule/model **không** được tự nới ở V2/V3. Nếu hạ chuẩn evidence, nguy cơ trộn protocol/SoC và false consistency tăng. |
| **Ai được đổi** | Owner + advisor, bằng DEC supersede **trước V1** (vì V2 fixtures phụ thuộc). Sau V2 phải re-freeze + chạy lại fixtures. |

### 3.8. D3-8 — Cơ sở tham chiếu SOC

| Trường | Nội dung |
|---|---|
| **Giá trị chốt** | Mọi claim/evidence liên quan SOC phải khai báo **cả ba** cơ sở: (i) **nhãn protocol** là % của **dung lượng tham chiếu cố định** ở mức BOL (không phải % dung lượng còn lại của chu kỳ); (ii) **SoC tái tạo** là `Q(t)/Q_charge` của **chính chu kỳ đó**; (iii) **cơ sở C-rate** là dung lượng danh định ~1,0 Ah, không phải `Q₁` đo được. Cấm so sánh hai nhãn khác cơ sở; cấm gọi SoC tái tạo là "SoC đo"; cấm dùng SoC tái tạo để suy module/pack/BESS. |
| **Căn cứ** | Spike: nhãn protocol khớp điểm chuyển rate ở BOL **4/4, Δ ≤ 0,65 điểm**; trên 43 cell có nhãn: median trị tuyệt đối Δ = **0,64 điểm**, max **1,99**, **43/43 trong 2 điểm**, **26/43 trong 0,65 điểm**, **0 lỗi Qc/Qd**. Điểm chuyển nằm ở **Ah tuyệt đối không đổi** qua các giai đoạn: 0,6361 / 0,6601 / 0,2801 Ah (độ lệch 0,0000). Vì vậy cùng một điểm chuyển, khi cell già, ứng với % cao hơn trên dung lượng hiện tại (cell 34: 26,27% → 31,69% ở EOL). Dòng đặt 5,2/6,0/4,8/5,6 A khớp C-rate nếu lấy **1,0 Ah** làm chuẩn, trong khi `Q₁` = 1,06–1,10 Ah → "5.2C" tương đương ~4,7–4,9C trên dung lượng đo (sai 5–10%). Không có BMS/ground truth. |
| **Hệ quả nếu đổi** | Chỉ khai báo một cơ sở → claim "fast charge ở 58% SoC" mơ hồ; so BOL với EOL sai vì cùng nhãn ứng cửa sổ SOC khác; đổi cơ sở phải đọc lại trace và re-freeze. Nếu bỏ yêu cầu khai báo, mọi so sánh fast-charge giữa stage thành không kiểm chứng được. |
| **Ai được đổi** | Owner + advisor bằng DEC supersede trước V1; không được đổi theo từng nguồn dữ liệu mà không ghi lý do. |

---

## 4. Freeze đã đáp ứng gì, chưa đáp ứng gì

| Điều kiện | Trạng thái tại 01/11/2026 |
|---|---|
| Chốt trước khi xem status benchmark | **Đạt** — chưa có benchmark, bundle, claim hay status v3 nào |
| Giá trị lấy đúng từ `00_SCOPE` §3 | **Đạt** — không có giá trị nào bị đổi khác đề xuất |
| Có ghi hệ quả nếu đổi | **Đạt** — §3, từng định nghĩa |
| Có ghi thẩm quyền thay đổi | **Đạt** — §5 |
| Owner ký | **Đã ký 01/11/2026** (chủ dự án, xác nhận qua phiên làm việc) |
| Advisor xác nhận | **Chưa có advisor** |
| `DEC-V3-001` có hiệu lực | **Đã ký 01/11/2026** — V0/V1 được mở; V2–V5 chưa |

Hệ quả: DEC này **đã được owner ký ngày 01/11/2026**, nên D3-1…D3-8 có hiệu lực cho V1–V3. Gate V0 chỉ đóng **có điều kiện** vì IR người của V0.3 chưa có (xem `DEC-V3-003`), không đóng tuyệt đối.

---

## 5. Thẩm quyền và thủ tục thay đổi (supersede)

1. Chỉ owner (và advisor nếu có) được đổi. R được đề xuất, IR được phản biện, nhưng không ai được tự đổi trong rule/model/fixture/nhãn.
2. Thay đổi phải bằng **DEC mới** (ví dụ `DEC-V3-00x`), ghi rõ: định nghĩa bị thay, giá trị cũ/mới, lý do, artefact bị ảnh hưởng, có phải re-label/re-freeze hay không.
3. Thay đổi phải thực hiện **trước khi mở V1**. Sau V1, mọi thay đổi định nghĩa buộc mở lại V1/V2, re-freeze, re-label và ghi deviation log.
4. Không được đổi định nghĩa sau khi đã xem outcome của bất kỳ claim/bundle nào; nếu buộc phải đổi vì lỗi, phải công bố cả kết quả trước và sau (chống definition shopping).
5. Repo chưa có `DECISION_LOG` cho v3; DEC mới phải tự khai ID, quan hệ supersede và được liệt kê lại trong `v3/TASK_STATUS.md`. Việc thiếu decision log v3 là **khoảng trống quản trị**, không phải cho phép đổi ngầm.

---

## 6. Việc phải làm ngay sau freeze (chưa thuộc V0)

- **Trước V1:** chốt phương pháp/tham số knee (D3-5) và pre-register; pin term lão hóa có nguồn; xác nhận có/không có RPT trong nguồn measurement.
- **Trước V2:** schema trajectory phải bắt buộc `referenceCycle`, `sohDefinition`, `socBasis`, `socWindowAchieved`; thiếu → invalid.
- **Trước V4:** nếu vẫn không có nguồn RPT, owner phải quyết định bằng DEC: giữ D3-7 (nhiều claim `insufficient_evidence`) hay hạ chuẩn evidence. Không được để V3 tự quyết.
- **V5.2:** ablation D1 vs D2 phải báo cả hai, không chỉ báo cái thuận.

---

## 7. Ký

| Vai trò | Tên | Ngày | Chữ ký |
|---|---|---|---|
| Owner | Chủ dự án (R) — xác nhận qua phiên làm việc | 01/11/2026 | đã xác nhận (phiên 01/11/2026) |
| Advisor (nếu có) | — không có advisor | — | — |

**Đã ký bởi owner ngày 01/11/2026.** Không có chữ ký advisor vì không có advisor; cột này để trống, không suy diễn là đã xác nhận.
