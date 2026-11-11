# W0.2 — Review resolution

**Ngày:** 30/10/2026  
**Verdict cuối:** **Done — pinned stacks, not full closure**  
**Điều kiện:** W1.1 dùng BTO stack; W1.2 dùng BattINFO stack; không trộn.

## Đã sửa

- BTO snapshot fetch lại từ raw commit `c4bcc825`; hash `1dfa0b75…`; bỏ CRLF.
- BTO note đúng versionIRI 1.0.2 / versionInfo 1.0.0; bỏ “beta1”; commit là anchor.
- BattINFO pin commit `5617393…`, ghi rõ không có tag 0.8.0; nearest `v0.8.0rc2`.
- QUDT pin 3.5.3; 29 term snapshots.
- BDO 0.21 modules + EDO 0.39 + chemsub 0.15 cho BattINFO stack.
- BTO stack: BDO 0.18.6 + EDO 0.31.1 + CHAMEO 1.0.0 + EMMO 1.0.2 root.
- Hai stack tách biệt; stack guard trong verifier.
- Per-file `source_url`/`license` trong manifest.
- `verify_pins.py`: 50 file, hash/bytes/triples/parse/stack guard pass.

## Còn mở

- Full EMMO/BTO closure chưa đầy đủ.
- Một số BTO-stack modules/dependencies chưa copy.
- QUDT chỉ allowlist term, không full closure.

## Kết luận

W0.2 đóng ở mức **pinned roots/stacks**, không gọi là full import closure. G1 vẫn phải kiểm closure trước W1.2.
