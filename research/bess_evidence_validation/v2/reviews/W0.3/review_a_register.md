# W0.3 Review A — register/licence

**Verdict ban đầu:** Không đạt (conditional)

## Phát hiện

1. CSV thiếu cột hash/retrievedAt/allowedForRelease; 12/17 dòng lệch field.
2. Licence evidence yếu: Lecu, HUST/Attia/SNL; BTO separator gắn CC BY paper sai.
3. Thiếu BTO stack components/BDO modules; module license unknown.
4. Pending trong core/external baseline.
5. 0 real measured verified; 10 measured chưa khả thi.

## Xử lý

- Rewrite CSV 20 cột/22 dòng; hash/licence/stack/allowed_for_release.
- Tách stack BTO/BattINFO; thêm BDO 0.18.6/0.21 modules, EDO 0.31.1/0.39, CHAMEO, EMMO.
- Sửa licence BTO separator thành method-only; BTO paper license verify.
- Ghi 0 real measured usable; Oxford partial; Lecu/Severson/... pending.
- Sửa G0.5a/b dependency trong WBS.
- Bỏ builder lỗi thời; CSV là source of truth.

## Kết luận

W0.3 đóng ở mức **inventory**; W6 bị chặn bởi G0.5a; không gọi real-data validation.
