# Demo — MVP alpha

## 1. Validate một bundle

```powershell
& 'D:\Project_3\.venv-bto\Scripts\python.exe' run.py validate `
  --bundle cases/dev/B-001/input --out results/demo_B001 --profile B3
```

Kết quả: 24 assessment consistent; không có finding. RDF export và Markdown report được sinh trong `results/demo_B001/`.

## 2. Validate bundle có lỗi

```powershell
& 'D:\Project_3\.venv-bto\Scripts\python.exe' run.py validate `
  --bundle cases/test/T-003/input --out results/demo_T003 --profile B3
```

Kết quả: 2 `not_comparable`, 3 `insufficient_evidence`, 30 consistent. Đây là ví dụ phân biệt “không so sánh được” với “mâu thuẫn”.

## 3. Benchmark

```powershell
& 'D:\Project_3\.venv-bto\Scripts\python.exe' run.py benchmark `
  --cases cases --split test --out results/demo_benchmark --profiles B0 B0P B1 B2 B3
```

Output: `benchmark.json`, `benchmark.md`.

## 4. RDF export

```powershell
& 'D:\Project_3\.venv-bto\Scripts\python.exe' run.py export-rdf `
  --bundle cases/dev/B-001/input --out results/demo_B001/bundle.ttl --profile B3
```

RDF parse + SHACL structural shapes conforms trên B-001.

## 5. RDF round-trip

`tests/test_engine.py::RDFTests.test_rdf_roundtrip_preserves_bundle_and_counts` export T-004 sang TTL, load lại qua `rdf_import.py`, chạy B3 và so counts. Đây là round-trip mức bundle input/assessment, không phải full OWL round-trip.

## 6. Giới hạn

Không demo external Lecu/CIRPASS/de la Vega; không demo BESS thực tế; không demo ingestion/LLM.
