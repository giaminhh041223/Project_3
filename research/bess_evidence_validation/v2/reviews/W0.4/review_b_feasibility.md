# W0.4 — Review B (feasibility/reproducibility, độc lập)

**Ngày:** 30/10/2026  
**Bản được review:** `v2/protocol/benchmark_protocol_v2.md` rev.2  
**Verdict:** **MAJOR** — protocol trung thực hơn v1 nhưng target 20/80/60 không dựng được từ inventory hiện tại; contingency 12 bundle sai số học; freeze tooling chưa tồn tại; 12h IAA không đủ.

## Major findings

### M1 — Nguồn hiện có: 4 bundle, 1 real measured, không phải 10/4

`data_register.csv` ghi 0 usable; Oxford chỉ 1 cell/1 segment; BYD facts-only; BTO method-only. `cases/dev/B-002` đã có 5 claim: 4 reading measured + 1 published, tức **1 bundle real measured, 0 cặp claim-vs-measurement**. BYD dựng tối đa 2 bundle, BTO 1 → tổng **4 bundle/16–20 claim**. Thiếu 6 bundle non-synthetic và 3 bundle real measured. Chỉ Lecu/Severson bù được, nhưng Lecu chưa có hash/licence, Severson chưa download.

**Sửa:** W0.4 chỉ ghi “20/80/60 sau G0.5a+b”; trước đó dùng internal, không gọi là target đã đặt.

### M2 — G0.5a kiểm tra sai ràng buộc; thiếu gate cho family thứ hai

`05` G0.5a chỉ đòi “Lecu licence + 10 claim pilot”, không đòi measured record. `protocol §4.1` xếp Severson/HUST/Attia/SNL vào G0.5b, nhưng `05` G0.5b chỉ có de la Vega/Pylontech/CIRPASS. Hệ quả: G0.5a pass với 0 measured, W6 mở, rồi G6 fail. Chưa định nghĩa “source family”; nếu family = measurement campaign thì Lecu/Severson cùng 124 cell là **1 family**, không phải 2.

**Sửa:** G0.5a phải gồm 10 claim Lecu + **≥2 measured record có SHA/locator** + tên second rater + 24h; G0.5b phải gồm Severson download/hash/3 bundle. Ngày đề xuất: G0.5a **14/11/2026**, G0.5b **28/11/2026** (hiện không file nào ghi ngày).

### M3 — Real measured có thể đạt target mà 0 finding thật

`§2.1` chỉ cần giá trị đọc từ record; B-002 đã có 4 reading như vậy. `§2` chỉ đòi ≥10 claim và ≥4 bundle, không đòi finding từ real; valid stratum có 0 finding. Vì vậy 10 reading có thể nằm trong 2 valid bundle, còn 60/60 finding vẫn synthetic/reconstructed.

**Sửa:** real measured claim phải là **cặp (giá trị được assert, giá trị đo độc lập)** với 2 locator; thêm **≥10 real measured finding** và ≥1 real bundle ở ≥3 error stratum.

### M4 — 10 synthetic không phủ 18 bundle lỗi; reconstructed giả lập lỗi làm mất “natural vs injected”

18 error bundle, synthetic ≤10 → ≥8 error bundle non-synthetic. Với inventory hiện tại (1 real bundle), 8 bundle đó là reconstructed do tác giả cài lỗi + 10 synthetic = **18/18 error injected**; natural chỉ còn 2 valid, 0 finding. Ngay cả khi đủ 4 real measured, ít nhất 6 reconstructed + 10 synthetic = **16/18 injected**; natural tối đa 2. `meta.json` không có `errorProvenance`; `§10.3` không định nghĩa natural.

**Sửa:** thêm `errorProvenance: source_native|authored|mutation`, lập natural-error register; nếu không có ≥10 natural finding thì bỏ subgroup và ghi rõ.

### M5 — Contingency 12 bundle/8 stratum bất khả thi

`§2.2` 12 bundle nhưng `§3` đòi mỗi stratum có mặt cả dev/test; 8 stratum × 2 = **16 tối thiểu**. 12 chỉ đủ nếu 4 stratum nằm một bên, trái quy tắc. `04 §10` lại nói <20 real/reconstructed thì dừng V2A, xung đột với internal 12.

**Sửa:** internal là **16 bundle/64 claim/48 finding** (2/stratum), hoặc bỏ yêu cầu both-split và ghi rõ.

### M6 — 12h không đủ

100% real/reconstructed = 10 bundle; 30% synthetic = 3 bundle. Review 13 bundle × 45–60 phút = 10–13h; 20 finding + 10 negative × 10–15 phút = 5–7,5h; training 2h; adjudication 3–5h → **20–27h**. 12h chỉ đủ review, chưa annotation/adjudication; `§7.2` còn ghi 12h “chưa gồm adjudication”.

**Sửa:** **24h tối thiểu, 28h kế hoạch**; nếu không có người thì author-adjudicated và G6 fail, xóa “single-rater” khỏi `05 §8`.

### M7 — Freeze chưa có tooling, người ngoài không replay được

`run_all.py` chỉ hash file vào `results/run_manifest.json` (gitignored), không canonical hash, salt, freezeId, attestation. `bench/freeze_2026-10-28.json` chỉ test, không salt/canonical/pin hash, và ghi freeze **01/12/2026**. `audit_cases.py` signature thiếu `context`; `meta.json` không được hash; `v2/schema` và `v2/rules` rỗng. Lecu `local_path=tmp/lecu2026/paper.txt`, hash “not-in-package”; Oxford/BYD path không tồn tại. `fetch_data.py` chưa có SHA.

**Sửa:** viết `freeze.py build/verify` + canonical JSON + salt + manifest schema + hash meta + `fetch_data.py` có SHA; dry-run trên 8 bundle v1; freeze **28/02/2027**, không phải 01/12/2026.

### M8 — Số liệu và tuyên bố chéo mâu thuẫn

Protocol 20/80/60/30; `04`, `05`, `DEC` ghi 20–30/80–120/60–100/30–40. `04 §8` E5 “20–30 real cases” nhưng tổng chỉ 20 bundle; `05 §3` fallback “40 cases” lớn hơn target. `05` G6 bỏ ≥10 non-synthetic, ≥4 real measured, ≥2 family; `04` chỉ cần ≥1 dataset. `05 §8` cho single-rater đóng DoD, trái G6 fail. Header protocol ghi “rev.2 sau review độc lập A/B” nhưng `v2/reviews/W0.4` rỗng.

**Sửa:** một bảng target duy nhất, cập nhật 04/05/DEC; xóa claim review cho đến khi có file review.

## Minor findings

- Split 8/12 đúng số học ở target (2-bundle stratum 1/1, 3-bundle 1/2) nhưng hash chỉ là quota, salt chỉ chọn một trong hai; không có rule cho stratum 1 bundle. Hiện 4 bundle non-synthetic → ít nhất 5 stratum trống, 3 stratum chỉ 1; không thể cả hai bên. Cần rule: stratum <2 thì đặt dev và báo gap.
- IAA internal: 20/36 = 56%, không phải ≥30%; minimum 20 lấn át tỷ lệ. Cần scale hoặc ghi absolute.
- `audit_cases.py` signature dùng `quantityDefinition/rawUnitText`, thiếu `context`, khác `§6.3`.
- CSV path `research/bess_evidence_validation/...` không resolve từ repo; QUDT hash là directory; Lecu dùng `tmp/` gitignored. Cần path tương đối + file-level hash.
- Family chưa định nghĩa: Lecu/Severson cùng 124 cell; Attia có thể overlap; de la Vega là EV pack, không phải BESS. Đếm Lecu+Severson là 2 family sẽ sai independence.
- v1 meta `origin: real` không thuộc enum v2; thiếu `sourceFamily`; cần migration.

## Đã cải thiện đúng

- Bảng 20/80/60 cộng đúng 20 bundle/60 finding/30 negative; split 8/12 đúng.
- Một target, bỏ Floor/Target/Preferred; contingency là downgrade, không phải target 2.
- Real measured 4 tiêu chí; datasheet không tính measured; reconstructed không được nâng nhãn.
- Lecu chống circular; CIRPASS chỉ structural; B0P-S6 cùng check-count; báo rule-count confound.
- κ chỉ khi đủ n; LLM không làm final label; freeze trước outcome; không p-hack; bootstrap theo bundle.
- Data README/TASK_STATUS ghi đúng “0 usable real measured”, không gọi v2 là validated.

## Điều kiện tối thiểu để W0.4 đóng mà không tự lừa

1. Chốt một bảng target binding: 20/80/60/30, thêm ≥10 non-synthetic, ≥4 real measured bundle, ≥2 family độc lập, ≥10 real finding; sửa 04/05/DEC và G6.
2. Gate có ngày: G0.5a 14/11/2026 (10 Lecu claim + 2 measured record + SHA + second rater + 24h); G0.5b 28/11/2026 (Severson 3 bundle + de la Vega/Pylontech/CIRPASS); freeze 28/02/2027; internal fallback 31/01/2027.
3. Freeze artifact: `freeze.py build/verify`, canonical JSON, per-file hash gồm `meta.json`, salt, pin hash, attestation; dry-run v1; `fetch_data.py` có SHA.
4. IAA: 24h + second rater có tên; nếu không, author-adjudicated, G6 fail, xóa single-rater khỏi DoD.
5. Real measured là cặp claim-vs-measurement; thêm `errorProvenance`; internal 16 không phải 12.
6. Xóa “review A/B” cho đến khi `v2/reviews/W0.4` có file; đóng W0.4 là “protocol proposed, feasibility conditional”, không phải “target approved”.
