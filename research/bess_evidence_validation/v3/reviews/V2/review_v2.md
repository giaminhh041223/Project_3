# V2 — Review kỹ thuật trajectory/stage model + fixtures

**Ngày:** 01/11/2026  
**Trạng thái:** **V2.1–V2.4 Done — Proposed (technical); gate V2 đóng ở mức kỹ thuật.**  
**Quyết định định nghĩa:** `DEC-V3-007` (owner ký 01/11/2026) — thêm nhánh checkpoint cho D3-2.  
**Artefact:** `v3/schema/trajectory.v1.json`, `v3/schema/claim_trajectory_v3.json`, `v3/model/trajectory.py`, `v3/model/stage.py`, `v3/fixtures/stage/` (10 JSON), `v3/tests/test_trajectory_stage.py`.

## 1. Model

| Thành phần | Nội dung |
|---|---|
| `trajectory.py` | schema + ngữ nghĩa; hai nhánh `per-cycle` (mean-3-cycles) và `checkpoint` (first-checkpoint, bắt buộc `amendmentId = DEC-V3-007`); reference phải nằm trong points và khớp mean; `soh = capacityAh / reference.value` (≤1e-6); point tăng ngặt; knee không được có mechanism |
| `stage.py` | BOL > 0,90; MOL 0,80–0,90; EOL < 0,80; biên thuộc MOL; `stage_at` chỉ nhận điểm có đo; cấm `cycle_life`/`chargetime`/outcome; `knee_flag` chỉ observed+method+params |
| `claim_trajectory_v3.json` | backlink `claimIdV2`, `stageAtCycle`, `window`; model kiểm window trong trajectory và stage khớp SoH đã freeze |

## 2. Fixtures (dữ liệu thật)

| Fixture | Nội dung | Kỳ vọng |
|---|---|---|
| `valid_trajectory.json` | Severson cell 0, **22 điểm** cycle 1–476, Q_ref 1,101581 Ah, Tier B | hợp lệ |
| `valid_checkpoint_trajectory.json` | **Oxford cell 1**, **78 checkpoint** (cycle 0–8200), Q_ref 0,739111 Ah, Tier A | hợp lệ |
| `invalid_missing_reference.json` | thiếu referenceCycle | SCHEMA |
| `invalid_soh_mismatch.json` | D1 SoH nhưng reference D2 | SOH_MISMATCH |
| `invalid_knee_mechanism.json` | knee gán "LLI" | SCHEMA |
| `invalid_pack_level.json` | subjectLevel pack | SCHEMA |
| `invalid_checkpoint_no_amendment.json` | checkpoint thiếu DEC-V3-007 | AMENDMENT_MISSING |
| `valid_claim.json` / `invalid_claim_window.json` | claim BOL tại cycle 400 / window vượt 476 | hợp lệ / WINDOW_OUT_OF_RANGE |

## 3. Kiểm chứng

```
python -m unittest discover -s v3/tests -p "test_*.py"    # 17/17 OK
```

## 4. Giới hạn

- Chưa có rule engine (V3): model chỉ validate/parse, chưa trả 4 trạng thái.
- Chưa có instance ngoài fixture; chưa nối RDF export.
- `first-checkpoint` dùng checkpoint tươi làm Q_ref; so sánh checkpoint vs per-cycle vẫn `not_comparable` nếu khác rate–T (D3-6).
- Chưa có IR người; mọi thứ là **Proposed**.

## 5. Kết luận

Gate V2 đóng ở mức kỹ thuật: model hai nhánh + fixtures dương/âm + claim backlink + 17 test. Bước tiếp: **V3 — rule engine** (comparability, fade, conflict, abstention, trace) theo WBS.
