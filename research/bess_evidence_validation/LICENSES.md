# Licences / attribution — MVP

## Project code and synthetic fixtures

- Project code: chưa phát hành chính thức; đề xuất MIT nếu advisor/user đồng ý.
- Synthetic cases/labels: đề xuất CC BY 4.0; chưa phát hành ra ngoài.
- Không có PDF, MAT, hay dữ liệu restricted trong package công khai.

## Third-party sources

| Source | Use | Licence / attribution |
|---|---|---|
| BYD HVS BCU2.0 Datasheet V1.0 | facts/locator/hash | public access; không mặc định quyền tái phân phối PDF |
| Oxford Battery Degradation Dataset 1 | facts + sample metadata | ODbL 1.0 (database), DbCL 1.0 (contents); cite DOI `10.5287/bodleian:KO2kdmYGg` and Birkl 2017 thesis |
| BTO 2025 / upstream repo | terms/method | CC BY 4.0; cite Del Nostro et al. 2025 and commit `c4bcc825...` |
| QUDT | quantity/unit IRIs | CC BY 4.0; QUDT terms |
| BattINFO / BDO | vocabulary reference | CC BY 4.0 / Apache 2.0 as per upstream; attribution |
| CIRPASS-2 | deferred reference | Apache 2.0; draft/for exploration; not included in package |
| de la Vega 2025 | deferred | CC BY 4.0 dataset; article CC BY-NC-ND 4.0; not downloaded |
| Lecu et al. 2026 | deferred reference | CC BY 4.0 article; code/data licence not yet verified |

## What is not included

- No BYD/Pylontech PDF.
- No Oxford `.mat` file.
- No de la Vega Parquet.
- No API keys/credentials.
- No third-party figures.

## Required citations in any release

- Del Nostro et al. (2025), DOI `10.1016/j.compind.2024.104203`.
- Oxford dataset DOI and Birkl 2017 thesis.
- QUDT, BTO, BDO/BattINFO attribution.
- CIRPASS-2 NOTICE if CIRPASS artifacts are later included.

## Nguồn dữ liệu v3 (sinh từ register_v3.csv, 02/11/2026)

| source_id | licence | status |
|---|---|---|
| SEVERSON_2019_2018-02-20 | CC-BY-4.0 (data.matr.io: all data released under CC BY 4.0) | verified-hash-measurement |
| SEVERSON_2019_2018-04-03-varcharge | CC-BY-4.0 (data.matr.io project page) | verified-hash-measurement |
| SEVERSON_2019_initialdata | CC-BY-4.0 (data.matr.io project page) | verified-hash-not-usable |
| LECU_2026 | paper CC-BY-4.0; claim/code MIT | claim-side-only |
| SNL_2020 | chưa xác minh — trang study không nêu licence | candidate-licence-pending |
| HUST_2022 | chưa xác minh | candidate-not-downloaded |
| ATTIA_2020 | chưa xác minh | candidate-not-downloaded |
| OXFORD_V1 | ODbL-1.0 (database) + DbCL-1.0 (contents) | rpt-local-verified |
| BYD_HVS_5_1 | no-open-license; public access, không mặc định quyền tái phân phối | published-not-measured |
| ISU_ILCC | CC-BY-4.0 (xác nhận qua figshare API 01/11/2026) | campaign2-rpt-local |
| LECU_KG_EXTERNAL | repo MIT; paper CC-BY-4.0 | external-claim-side |
| NASA_PCOE | NASA public data; terms not stated on archive — verify before redistribution | external-eis-local |
