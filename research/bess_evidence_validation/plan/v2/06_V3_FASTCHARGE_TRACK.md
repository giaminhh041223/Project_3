# 06 — V3 track: SoH/SoC trong fast-charge EV

**Trạng thái:** separate track; **không thuộc v2**  
**Điều kiện mở:** v2 đạt G6 (real data + human labels)  
**Effort dự kiến:** 160h  
**Mục tiêu:** thêm khả năng biểu diễn và đánh giá claim SoC/SoH trong fast-charge, không thay ontology/validator v2.

---

## 1. Vì sao tách?

SoC/SoH không phải claim tĩnh. Chúng là **state estimate** từ:

- time-series V/I/T;
- BMS/charger logs;
- aging history;
- algorithm/model;
- uncertainty.

Ontology có thể định nghĩa state/claim/evidence, nhưng **không tự tính** SoC/SoH. V2 chỉ có claim/evidence validation; v3 cần estimator.

---

## 2. Kiến trúc mở rộng

```text
EV / Charger / BMS
   │
   ├── session metadata
   ├── time-series V/I/T/SOC
   └── BMS limits
        │
        ▼
Time-series store (SOSA/SSN style)
        │
        ▼
State estimator
  SoC: coulomb counting/EKF/ECM/ML
  SoH: capacity fade/resistance growth
        │
        ▼
DerivedClaim
  value + unit + method + algorithm version + uncertainty
        │
        ▼
V2 claim/evidence/context validator
  entity, context, comparability, evidence adequacy, conflict
```

---

## 3. Ontology additions

| Lớp | Ví dụ |
|---|---|
| Vehicle | `EVModel`, `Vehicle`, `VIN` |
| Charging | `FastChargeSession`, `Charger`, `Connector`, `PowerProfile` |
| BMS | `BMS`, `BMSSignal`, `ThermalLimit`, `SOCWindow` |
| Time-series | `Observation`, `Signal`, `SamplingRate` |
| State | `SOCEstimate`, `SOHEstimate`, `CapacityFade`, `ResistanceGrowth` |
| Algorithm | `StateEstimator`, `AlgorithmVersion`, `ModelVersion` |
| Uncertainty | `RMSE`, `ConfidenceInterval`, `ErrorBound` |
| Policy | `WarrantyThreshold`, `FastChargeLimit`, `SafetyLimit` |

Mapping:

- BTO: test method/equipment/calibration;
- BattINFO/BDO: pack/module/cell, quantity;
- QUDT: units;
- PROV-O: derivation;
- SOSA/SSN: observation;
- OWL-Time: window;
- BEV v2: claim/evidence/assessment.

---

## 4. Data cần có

| Dữ liệu | Bắt buộc | Ghi chú |
|---|---|---|
| EV model/vehicle | Có | model ≠ battery pack |
| Pack/module/cell config | Có | topology/serial |
| Charger power profile | Có | kW, voltage/current curve |
| BMS V/I/T/SOC | Có | sampling rate |
| Ambient/thermal | Có | sensor location |
| Fast-charge protocol | Có | SOC window, C-rate, limits |
| Aging/SoH ground truth | Có | capacity check/RPT |
| Service/warranty history | Khuyến nghị | nếu claim warranty |
| Multiple EV models | Có nếu claim generalization | ít nhất 2 |

Nếu không có BMS/time-series/ground truth: **không mở v3**.

---

## 5. Tasks

| ID | Task | h | Output | Acceptance |
|---|---|---:|---|---|
| V3.1 | EV/charger/BMS/session ontology | 12 | TTL/profile | entity test |
| V3.2 | Time-series/SOSA module | 12 | schema + mapping | sampling/units |
| V3.3 | State claim/uncertainty schema | 10 | schema | derived claim |
| V3.4 | SoC estimator baseline | 20 | code+result | MAE/RMSE |
| V3.5 | SoH estimator baseline | 24 | code+result | MAE/RMSE |
| V3.6 | Fast-charge limit rules | 12 | rules | temp/SOC/C-rate |
| V3.7 | Real EV sessions | 16 | data manifest | licence/hash |
| V3.8 | Cross-EV benchmark | 20 | benchmark | ≥2 models |
| V3.9 | Uncertainty/calibration | 12 | report | CI/coverage |
| V3.10 | Integration v2 validator | 10 | E2E | trace |
| V3.11 | External review/paper | 12 | draft | limits |

Tổng: 160h (có thể giảm nếu chỉ 1 EV model/1 estimator).

---

## 6. Evaluation

- SoC MAE/RMSE (percentage points).
- SoH MAE/RMSE (capacity/resistance).
- Uncertainty calibration.
- Fast-charge protocol violations.
- Cross-EV generalization.
- Comparability errors.
- Evidence/trace completeness.
- Runtime.

Không dùng finding F1 thay cho MAE/RMSE.

---

## 7. Gates

| Gate | Điều kiện |
|---|---|
| V3-G0 | v2 G6 pass; data BMS/charger |
| V3-G1 | ontology/time-series parse |
| V3-G2 | estimator baseline có ground truth |
| V3-G3 | cross-EV benchmark |
| V3-G4 | human review/paper |

Nếu không có ground truth hoặc ≥2 EV models: chỉ làm case study, không claim generalization.

---

## 8. Không làm

- Không dùng OWL reasoner để tính SoC/SoH.
- Không gọi estimator output là “ontology reasoning”.
- Không dùng synthetic time-series để chứng minh an toàn.
- Không suy cell→pack.
- Không chứng nhận fast-charge an toàn.
- Không trộn v3 vào v2 benchmark.

---

## 9. Kết luận

V3 là **hybrid ontology + estimator + evidence validation**, không phải mở rộng class OWL đơn thuần. Chỉ mở khi có dữ liệu thật và ground truth; nếu không, giữ v2 ở claim/evidence validation.
