# Biên bản review độc lập — 01/11/2026 (3 reviewer)

**Trạng thái:** **Các tuyên bố "đóng gate" và "accuracy 54/54" bị RÚT.** V1–V5 được mở lại ở mức tuyên bố cho đến khi sửa blocker.
**Reviewer:** R1 (V1 ontology/mapping/SHACL/CQ), R2 (V2–V4 model/rules/benchmark), R3 (data/licence/provenance). Không reviewer nào sửa file.

## A. Blocker phải sửa trước mọi con số mới

| # | Vấn đề | Bằng chứng | Sửa |
|---|---|---|---|
| B1 | **Benchmark circular**: claim sinh từ chính trajectory bằng công thức của rule; nhãn là hàm của slot claimId (c1→consistent, c2→inconsistent…). Một classifier chỉ đọc claimId đạt 54/54 mà không đọc dữ liệu | `build_benchmark_v3.py:143-151`; kiểm in-memory của R2 | Đổi tên "conformance test"; bỏ accuracy/F1; báo **52/54 với policy v1.0.0 pre-registered** là kết quả chính, 54/54 là post-hoc; chỉ claim accuracy khi có nhãn độc lập |
| B2 | **6/6 nhãn conflict sai**: so sánh hai cell khác nhau; evaluator gọi `same_cell=True` mặc định, không truyền cellId | `conflict_v3.py:13-24`, `evaluate_v3.py:37-42`, `b-07/claims.json` | Truyền cellId; relabel 6 case thành `abstain`; conflict chỉ cùng cell; freeze lại |
| B3 | **Leakage**: split theo `sha256("b-01")`, không salt/cluster; audit overlap rỗng do cấu trúc bundle; có 2 tham chiếu chéo dev↔test; freeze không hash trajectory/labels | `build_benchmark_v3.py:181-185`, `evaluate_v3.py:77-79`, `freeze_v3.json` | Split theo `clusterId=cell` + salt; hash input+labels+meta+code; audit claim-level; báo dev/test riêng |
| B4 | **Outcome xem trước freeze + chỉnh ngưỡng trên chính 54 claim**: v1.0.0 = 52/54, hạ rel 10%→5% (DEC-V3-009) làm đúng 2 case flip → 54/54 | `review_v4.md:47-49`, `DEC-V3-009` | Báo cả hai; kết quả chính là 52/54; lần sau pre-register trước khi xem outcome |
| B5 | **Tier B/absolute chỉ là nhãn tự khai**: đổi `claimClass` là qua; claim Tier A có thể trỏ evidence Tier B | SHACL probe P1/P2; `v3.ttl:24-37` | Ràng buộc chéo claim↔evidence; `sh:in` claimClass; fixture "sạch" |
| B6 | **Stage-from-cycle_life chỉ kiểm cờ tự khai**: EOL cycle 477 không cờ vẫn hợp lệ | probe P6; `v3.ttl:39-46` | Bắt buộc referenceCycle/sohDefinition + SPARQL derive stage; fixture không tự khai |

## B. Major (tóm tắt)

- **Coverage mất lý do abstain**: evaluator truyền `{"status"}` → `abstainReasons {}`; đúng phải `{MISSING_POINT:12, TIER_B_ABSOLUTE:6}`; coverage phồng vì không trừ `abstain`.
- **Comparability thiếu 4/7 trục D3-6** (SOC window/basis, protocol, sohDefinition, EOL); không có negative `not_comparable` nào.
- **validate_record không thực thi D3-2**: indexes [425,450,475] với `mean-3-cycles` vẫn được nhận; `referenceCycleCount` không thể tồn tại do `additionalProperties:false`.
- **Trace không được sinh** trong evaluation; traceId không chứa policy/evidence; policyVersion đọc live từ file.
- **54/54 claim fail schema claim**: `b-01-c1` sai pattern `^C3-`, thiếu `claimIdV2/stageAtCycle`, thừa field; `validate_claim` ném KeyError.
- **Checkpoint trộn cycle/checkpointIndex**: `stage_at` KeyError; fade lấy nhầm key.
- **Fade OR nở dung sai**: max(1,0; 5%·claimed) → 3,54 điểm % tại fade 70,89%.
- **Ablation rev1 bất khả năng flip** (toán học + cấu trúc); rev2 chỉ giải một phần, và nhãn EOL cũng lấy từ chính dữ liệu.
- **V1 CQ**: chỉ CQ2/CQ4 đo được; CQ3/CQ5/CQ6 chưa có rule; không có `v3/cq/queries/`.
- **Mapping**: thiếu `CapacityFade` (term đúng cho delta tuyệt đối); `degradation` exact là overclaim; trùng target `BatteryCycling`; verifier không bắt.
- **Số liệu stale**: review V1.1/TASK_STATUS ghi 9 term/157 triple, thực tế **15 term/226 triple**.

## C. Dữ liệu/licence (R3)

- Mọi hash kiểm được **khớp** (Oxford, ISU, NASA, Severson, BYD, SNL, Lecu).
- **NASA licence không ghi rõ** nhưng đã dùng mô tả + gọi EIS là "Tier A" → phải hạ: capacity Tier B, "resistance-evidence" không phải Tier A; không xuất bản hình/bảng NASA đến khi có điều khoản.
- Build không verify SHA (`extract_nasa.py`, `summarize_isu_rpt.py`, `build_benchmark_v3.py`); 3 script hardcode `D:\Project_3`; default Oxford trỏ file không tồn tại.
- `LICENSES.md` stale (nói "Lecu licence not verified", "No Oxford .mat" trong khi đã có); corpus Lecu KG không có LICENSE tại chỗ.
- ISU thiếu mapping cell→điều kiện (C-rate/DoD), trộn Release 1.0/2.0; "C/2" chưa được chứng minh trong dữ liệu trích.

## D. Trạng thái đúng sau review

| Gate | Trước review | Sau review |
|---|---|---|
| V1 | "Done — Proposed" | **Mở lại** — F1/F2 blocker, F5/F6/F7 major |
| V2 | "Done" | **Mở lại** — thiếu kiểm D3-2, checkpoint key |
| V3 | "đóng gate" | **Mở lại** — policy bị tune post-hoc, trace không sinh |
| V4 | "đóng có điều kiện, accuracy 1,0" | **Mở lại** — circular, conflict sai, leakage, freeze thiếu |
| V5.1 | "Done" | **Hạ** — mô tả, licence NASA chưa rõ |
| V5.2 | "Done" | **Giữ một phần** — rev1 âm tính; rev2 có EOL/stage nhưng nhãn còn circular |

## E. Thứ tự sửa đề xuất

1. B1–B4 (benchmark/nhãn/leakage/freeze) — nếu không, mọi số đều vô nghĩa.
2. B5–B6 (Tier B/absolute, stage) + coverage bug + trace.
3. Schema/validate (D3-2, checkpoint key, claim schema).
4. Mapping (CapacityFade, RPT target, verifier duplicate-target).
5. Dữ liệu: hạ NASA tier, sinh `LICENSES.md` từ register, verify SHA trong build.
