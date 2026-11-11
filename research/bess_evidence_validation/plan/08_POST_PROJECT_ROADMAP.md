# 08 — Post-project roadmap (sau 31/12/2026)

**Trạng thái:** Định hướng có điều kiện, không phải cam kết  
**Mục đích:** nối MVP 31/12/2026 với chương trình nghiên cứu 2027–2028 mà không mở scope hiện tại.

---

## 1. Nguyên tắc

- Chỉ mở rộng sau khi MVP có kết quả và limitations.
- Không thêm dữ liệu/rule trước khi external validation của MVP hoàn tất.
- Mỗi giai đoạn có gate và sản phẩm riêng.
- Không biến project thành ontology BESS vạn năng hoặc digital twin.
- Không hứa Q1; mục tiêu là sản phẩm khoa học trung thực, tái lập.

---

## 2. H1 — MVP (nay–31/12/2026)

**Sản phẩm:**

- 6 rule, 8 bundle, 30 claim, 20 finding.
- Profile + JSON Schema + 1 RDF-authored bundle.
- Evaluation suite + report.
- External feasibility check.

**Gate cuối:** G7 31/12.

**Điều kiện sang H2:**

- MVP chạy end-to-end.
- Labels review, clean replay.
- Kết quả được advisor đọc.
- Không có blocker licence.

---

## 3. H2 — Resource paper + external validation (01–06/2027)

### Mục tiêu

- 8 rule (tách provenance/context).
- 16 bundle, 72 claim, 42 finding.
- External Lecu subset 20–30 claim (nếu code/data/licence).
- B-CIRPASS attribute-level mapping nếu khả thi.
- Resource/applied paper draft.

### Task lớn

| ID | Task | Output | Điều kiện |
|---|---|---|---|
| H2.1 | Mở rộng bundle lên 16 | 16 bundle/72 claim | Dữ liệu mới |
| H2.2 | Chạy external Lecu subset | External result | Code/data dùng được |
| H2.3 | CIRPASS mapping | Attribute-level table | DPP projection |
| H2.4 | 8 rule + test | Rule v2 | MVP ổn |
| H2.5 | Viết resource paper | Draft | Kết quả H2.1–H2.4 |
| H2.6 | Public release | Package + DOI | Licence/consent |

### Gate H2

- External check có kết quả hoặc lý do rõ.
- 42 finding được adjudicate.
- Paper draft có bảng kết quả/limits.
- Không overclaim BESS.

---

## 4. H3 — Pack/module/BESS + ingestion (07–12/2027)

### Mục tiêu

- Thêm dữ liệu pack/module/BESS có kiểm soát.
- Nghiên cứu ingestion/annotation riêng (nếu có nguồn lực).
- Mở rộng entity-level evidence.
- Thesis/2nd paper.

### Hướng

1. **Pack/module:** thêm datasheet/test report có measured data; scale-up evidence.
2. **BESS:** chỉ khi có log BMS/test hệ thống; không suy từ cell.
3. **Ingestion:** PDF/table extraction + human-in-loop; đánh giá extraction riêng, không trộn core.
4. **Passport:** mapping CIRPASS/BatteryPass cho một lát cắt, không full passport.
5. **Uncertainty:** thêm uncertainty vào R06; so sánh policy tolerance.
6. **Temporal:** revision/recall rule nếu dữ liệu có version.

### Gate H3

- Có dữ liệu pack/BESS hợp lệ.
- Ingestion có oracle riêng, không dùng validator làm nhãn.
- Thesis committee/advisor đồng ý scope.

---

## 4b. v3 track — aging-aware validation (Proposed, 31/10/2026)

Mở nhánh song song ở mức **phương pháp** (V0–V3), chưa mở benchmark:

- Scope + định nghĩa SoH/stage: `plan/v3/00_SCOPE.md` (Proposed, cần `DEC-V3-001`).
- WBS/gate: `plan/v3/01_WBS.md` (215h core + ~20% buffer, ước lượng tạm ±40%).
- Bằng chứng khả thi: `v3_spike/` (47 cell Severson; SoH D1 vs D2 lệch tới 35 chu kỳ; pha "bình thường" phẳng ~200 chu kỳ).
- **Không** sửa `v2/`; V4 (benchmark/IAA) chỉ mở sau G0.5b + dữ liệu BMS/charger.
- Ngoại lệ so với `DEC-V2-001` §35 (v3 mở sau v2 G6) phải được ghi rõ trong `DEC-V3-001`.

---

## 5. H4 — 2028 (conditional)

Chỉ nếu có đối tác và dữ liệu:

- Thử nghiệm trên hồ sơ công nghiệp/passport.
- Chuẩn hóa profile với cộng đồng.
- Đánh giá user/workflow.
- Hướng standard/certification support.
- Không tự nhận chứng nhận.

---

## 6. Đóng góp dài hạn

1. Application profile mở cho claim/evidence battery.
2. Benchmark/evaluation suite có negative/insufficient/non-comparable.
3. Phương pháp đánh giá evidence adequacy/comparability.
4. Bộ dữ liệu/tái lập cho cộng đồng.
5. Cầu nối BTO/BattINFO/BDO với battery passport.

---

## 7. Rủi ro chiến lược

| Rủi ro | Giảm thiểu |
|---|---|
| Lecu/CIRPASS mở rộng lấn át | Hợp tác/so sánh, không cạnh tranh trực diện |
| Dữ liệu pack/BESS khó | Đối tác lab/industry; chỉ facts |
| Ingestion LLM quá tốn | Human-in-loop; đánh giá riêng |
| Scope creep | Gate/commitment |
| Publication overlap | Resource paper trước, method sau |
| Thiếu reviewer | Hợp tác học thuật |

---

## 8. Kết luận

Roadmap này chỉ có hiệu lực nếu MVP v1.0 hoàn thành. Nếu MVP thất bại hoặc dữ liệu không đủ, dừng ở case study + bài học phương pháp; không mở rộng để che kết quả yếu.
