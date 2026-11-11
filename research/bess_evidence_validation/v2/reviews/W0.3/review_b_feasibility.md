# W0.3 Review B — feasibility

**Verdict ban đầu:** Không đạt

## Phát hiện

1. 17 nguồn không đồng nghĩa 17 nguồn dữ liệu; 0 usable measured.
2. Lecu là single point; Severson/HUST/Attia/SNL secondary/pending.
3. Không có measured pack/BESS; de la Vega EV pack, Pylontech datasheet.
4. G0.5a/b không được encode vào WBS.
5. 31/12 không thể là real validation.

## Xử lý

- Register 22 dòng, phân biệt verified/pending/partial/facts-only/reference-only.
- Ghi rõ 0 usable measured; Oxford 1 partial artifact.
- G0.5a trước W6; G0.5b trước W2.2/W7.2; W6.1/W6.2/W6.4 deps.
- Không dùng CIRPASS/Pylontech/BYD như measured/external finding-level.
- 31/12 chỉ v1+W0; v2 sau 31/12.

## Kết luận

W0.3 đóng **inventory**, không đóng feasibility. W6 blocked; V2B phụ thuộc Lecu/data licence.
