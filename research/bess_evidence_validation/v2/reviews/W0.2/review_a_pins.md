# W0.2 Review A — pins/versions

**Verdict ban đầu:** Major

## Phát hiện chính

1. BTO snapshot bị CRLF, hash khác upstream; pin không tái lập.
2. BTO versionInfo 1.0.0 vs versionIRI 1.0.2; pins ghi sai “beta1”.
3. BattINFO 0.8.0 không có tag/release; chỉ commit main.
4. QUDT chưa pin version; chỉ hai term.
5. BDO/BattINFO snapshots chỉ là manifest, thiếu modules/closure.

## Xử lý

- Fetch lại BTO raw tại commit → hash `1dfa0b75…`, LF.
- Ghi đúng 1.0.0/1.0.2, bỏ beta1; commit là anchor.
- BattINFO pin commit main + ghi chú không có tag 0.8.0.
- QUDT pin 3.5.3 + 31 term snapshots.
- Fetch BDO 0.21 modules + BTO stack BDO 0.18.6; tách hai stack.
- Thêm `verify_pins.py`; 49 file hash/parse OK.
- Ghi rõ closure chưa đầy đủ.

## Kết luận sau sửa

W0.2 đủ để mở W1.1 (BTO stack) và W1.2 (BattINFO stack) với subset; **không** claim full closure.
