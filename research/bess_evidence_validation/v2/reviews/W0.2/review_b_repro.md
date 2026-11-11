# W0.2 Review B — reproducibility/closure

**Verdict ban đầu:** Không đạt W0.2

## Phát hiện chính

1. BTO hash không tái lập; BDO/QUDT thiếu URL/cách tải.
2. QUDT thực tế 3.5.3 nhưng pin ghi “not exposed”.
3. BDO 0.21 battery.ttl 25 triple/0 class; BattINFO 29 triple/0 class → W1.2 blocked.
4. Missing BDO modules/EDO/chemsub/CHAMEO/EMMO.
5. Nguy cơ trộn BDO 0.18.6/0.9.0-beta với 0.21.0.

## Xử lý

- BTO fetch raw, verify hash.
- QUDT 3.5.3; 8 quantity + 21 unit snapshots.
- Fetch BDO 0.21 modules + EDO 0.39 + chemsub 0.15 + CHAMEO 1.0.0 + EMMO 1.0.2 root.
- Pin BTO stack (BDO 0.18.6) và BattINFO stack (BDO 0.21) riêng; cấm trộn.
- Thêm manifest/hash/verify script; 49 file pass.
- Ghi missing closure rõ.

## Kết luận sau sửa

W0.2 chỉ đóng ở mức **pinned stacks, not full closure**; W1.2 dùng term subset từ modules, không claim merged import closure.
