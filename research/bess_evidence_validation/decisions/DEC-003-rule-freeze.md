# DEC-003 — Rule freeze

**Ngày:** 28/10/2026  
**Trạng thái:** Accepted cho MVP snapshot  
**Phạm vi:** 6 rule R01–R06, version `1.0.0`.

## Quyết định

- Freeze 6 rule và assessment schema tại snapshot 28/10.
- Không đổi labels sau khi chạy benchmark.
- R07 provenance và R08 context là target, không thuộc MVP.
- Mọi thay đổi rule sau snapshot phải tạo version mới và chạy lại toàn bộ test.

## Bằng chứng

- `src/bev/rules.py`
- `tests/test_engine.py`
- `results/E1/benchmark.json`
- `bench/snapshot_2026-10-28.json`
