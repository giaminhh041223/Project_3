# DEC-V2-008 — Provisional W3.2 extension

**Ngày:** 31/10/2026  
**Trạng thái:** Accepted — project owner  
**Liên quan:** `DEC-V2-007`, `v2/schema/measurement_v2.json`, `v2/TASK_STATUS.md`

---

## 1. Quyết định

Mở rộng provisional sang **W3.2 Measurement/Test/SourceRef**:

- Chỉ schema + test; chưa bind ABox/engine/PROV-O.
- G1/G3 vẫn mở; không claim validated.
- W3.3 trở đi chỉ mở sau quyết định tiếp theo.
- W2.2 vẫn blocked bởi G0.5b.
- Human IR cho W1.4 vẫn cần.

## 2. Lý do

- W3.1 claim schema đã có; W3.2 là schema độc lập, không cần dữ liệu thật.
- SourceRef locator/hash là điều kiện evidence cốt lõi; làm sớm giảm critical path.
- Test 10/10 pass; chưa có engine.

## 3. Giới hạn

- `page/table/row` optional; chưa ép trích dẫn cấp dòng.
- `oneOf` SourceRef/Test/Measurement có thể chồng lấn nếu field required thay đổi; W3.4/W3.5 phải kiểm.
- Không thay W1.4 audit, không đóng G1/G3.
- Không dùng schema để claim real-data validation.
