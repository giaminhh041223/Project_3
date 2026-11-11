# Package — BEV-BESS MVP

**Snapshot:** 28/10/2026  
**Trạng thái:** pre-gate implementation snapshot; G0/G1 chưa đóng, external validation chưa làm.  
**Nội dung:** code, schema/profile, 8 bundle, labels, tests, kết quả, report và audit.

## Chạy

```powershell
python -m pip install -r requirements.lock.txt
python -m unittest discover -s tests -v
python run_all.py
```

Nếu dùng venv hiện có của Project 3:

```powershell
& 'D:\Project_3\.venv-bto\Scripts\python.exe' -m unittest discover -s tests -v
& 'D:\Project_3\.venv-bto\Scripts\python.exe' run_all.py
```

## Không có trong package

- BYD/Pylontech PDF.
- Oxford `.mat`.
- de la Vega Parquet.
- API key/credentials.
- Dữ liệu restricted.

## Kết quả

- 8 bundle, 48 claim, 24 finding.
- Test: 4 bundle, 28 claim, 20 finding.
- B3 micro-F1 1.0000 trên fixture có kiểm soát.
- B0 0.1818; B0′ 0.3333; B1 0.7500; B2 0.8571.
- 29/29 test pass; SHACL conforms trên RDF export B-001.

## Giới hạn

B3 perfect score là implementation verification, không phải external validation. Xem `report/MVP_REPORT.md`, `report/ERROR_ANALYSIS.md`, `STATUS.md`.
