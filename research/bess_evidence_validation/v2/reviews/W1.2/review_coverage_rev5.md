# W1.2 rev.5 — Re-review import coverage (sau HOLD của DEC-V2-009)

**Ngày:** 01/11/2026  
**Phạm vi:** `v2/tbox/` — subset BTO 711 triple / BDO 1982 triple; không rebuild, không đổi hash subset.  
**Verdict:** **W1.2 rev.5 — Done — Proposed ở mức kỹ thuật.** Đây là **re-review kỹ thuật do AI hỗ trợ**, **không phải IR người**; G1 vẫn mở.  
**Artefact mới:** `v2/tbox/audit_imports.py`, `v2/tbox/import_coverage.json`, `v2/tbox/verify_imports.py`.

## 1. Vì sao mở lại

Sau `DEC-V2-009` (pin EDO 0.39, mở rộng W1.2), `v2/TASK_STATUS.md` giữ W1.2 ở **HOLD** với 4 điểm: (a) import map thiếu module IRI; (b) restriction dangling; (c) bridge/mapping chưa pin; (d) metadata stale.

Điểm (a) không thể phát hiện bằng `verify_subsets.py`: verifier so map với **tập key hard-code**, nên một import mới của upstream không làm fail. Đó là lỗ hổng thật, không phải chuyện số liệu.

## 2. Cách kiểm mới

- `audit_imports.py` đọc **owl:imports thực tế** của 27 file pin, phân loại từng IRI:
  - `mapped` — có key đúng trong map của stack;
  - `alias_exact` — không có key, nhưng file pin khai cùng ontology IRI sau khi bỏ đoạn version **và** tên file mang đúng version được import;
  - `alias_version` — chỉ có file **khác version** (gap provenance thật);
  - `absent` — không có file pin, phải có lý do viết tay.
- `import_coverage.json` ghi kết quả + lý do cho từng `absent` + note cho từng gap.
- `verify_imports.py` tính lại từ file pin và fail khi: số liệu lệch, `absent` không có lý do, gap mất file/note, hoặc profile dangling đổi. Có `--self-test` để chứng minh verifier không pass rỗng.

## 3. Kết quả trên bộ pin hiện tại

| Trạng thái | Số IRI duy nhất |
|---|---:|
| `mapped` (key đúng trong map) | 13 |
| `mapped_other_stack` | 1 |
| `alias_exact` (file pin đúng version, IRI không version) | 11 |
| `alias_version` (chỉ có file khác version) | 7 |
| `absent` (không có file pin, có lý do) | 15 |
| **Tổng import duy nhất** | **47** |

- 65 dòng import trên 27 file; 47 IRI duy nhất.
- `alias_exact` chứng minh nguyên nhân gốc của "map thiếu module": file module pin khai IRI **unversioned** (`.../battery/modules/battery-testing`) trong khi import dùng IRI **versioned** (`.../battery/0.21.0/modules/battery-testing`). Đây là quan hệ alias của w3id, không phải file thiếu.
- 7 gap version: BTO stack gọi BDO 0.18.6 module manufacturing/reference (pin chỉ có 0.21.0), CHAMEO 1.0.2 (pin 1.0.0), EDO 0.31.1 dependencies/module testing (pin 0.39.0), và hai module manufacturing mà EDO 0.39 phát hành dưới IRI `manufacturing/0.1.0-beta` (lệch nhãn, không lệch nội dung).
- 15 `absent`: 14 module con của EMMO 1.0.2 (pin gộp một file) + 1 `chemical-substance/0.15.0/dependencies` (không có file pin).

## 4. Dangling restriction — phân loại, không giấu

`verify_subsets.py` vẫn báo **28 ref** chưa định nghĩa trong subset; nay được phân loại:

| Loại | Số |
|---|---:|
| `xsd:string` (datatype) | 1 |
| EMMO core (`w3id.org/emmo#…`) | 12 |
| EMMO domain (`w3id.org/emmo/domain/...#…`) | 15 |

Đây là hệ quả của việc chọn **profile subset**, không phải import closure: 27 ref EMMO chỉ resolve khi nạp `emmo_1.0.2.ttl`, file đã pin. Claim đúng phải là "closure ở mức import, không phải self-contained graph", không phải "closure đầy đủ".

## 5. Đã kiểm chứng

```powershell
python v2\tbox\verify_subsets.py     # BTO 711/32, BDO 1982/116/26, Failures 0
python v2\tbox\verify_imports.py --self-test
python -m unittest v2.tests.test_claim_schema v2.tests.test_derived v2.tests.test_entity v2.tests.test_evidence_v2 v2.tests.test_measurement_schema v2.tests.test_prov_mapping  # 52/52 OK
```

`verify_imports.py`: `Failures 0`, và mutation tự tạo bị bắt (2 failure) → không phải pass rỗng.

## 6. Còn mở (không đóng G1)

1. **7 gap version** cần quyết định: pin thêm file đúng version, hoặc chấp nhận alias có ghi chú (owner/IR).
2. **1 thiếu**: `chemical-substance/0.15.0/dependencies`.
3. **Key-level alias** (map key versioned → file khai IRI unversioned) chưa được máy kiểm; hiện chỉ ghi trong review. Đề xuất đưa vào W1.4/IR hoặc một verifier riêng ở V1.
4. **IR người** vẫn chưa có; mọi kết luận ở đây là kỹ thuật, không phải chấp thuận học thuật.
5. `bridge_candidates.csv`/`bridge_mapping_v2.csv` vẫn `needs_review` — thuộc W1.3/W1.4, không sửa trong lần này.
6. **A3/A5 (stub EDO) có lối ra:** file pin `v2/tbox/upstream/edo_0.39.0_reference_electrochemistry-reference.ttl` (621.491 B) parse được **476 `owl:Class`**, có `Electrode` (`electrochemistry_0f007072_a8dd_4798_b865_1bf9363be627`) cùng `Anode`/`Cathode`/`Electrolyte`/`Separator`. Không cần tải thêm để thay stub; nhưng phải làm qua mapping review + IR, không sửa subset tay trong lần này.

## 7. Kết luận

- HOLD cũ có cơ sở: lỗ hổng verifier là thật. Đã thay bằng kiểm dẫn xuất từ upstream + lý do bắt buộc.
- "Map thiếu 7 module" hoá ra là **alias versioned/unversioned**, không phải thiếu file; 7 trường hợp còn lại là gap version thật và được ghi rõ.
- W1.2 đủ điều kiện để **W1.3/W2/W3 dùng tiếp phần đã accepted**, nhưng **G1 chưa đóng**: còn 7 gap + 1 thiếu + IR người.
