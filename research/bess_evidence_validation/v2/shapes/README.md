# SHACL shapes v2 — W1.6

**Ngày:** 31/10/2026  
**File:** `v2/shapes/v2.ttl`  
**Phạm vi:** structural / evidence / context / scope guard. Chưa phải full semantic validation.

## 1. Shapes

| Shape | Target | Nội dung |
|---|---|---|
| `V2ClaimShape` | `bev:TechnicalClaim` | subject, quantityKind, quantityDefinition, rawValue, unit, assertionType, claimUse, origin, context, evidence |
| `V2AssetShape` | `bev:Asset` | entityLevel cell/module/pack/stack/system/sample; partOf tối đa 1 |
| `V2EvidenceShape` | `bev:EvidenceItem` | evidenceType, sourceLocator, hash |
| `V2ContextShape` | `bev:ComparisonContext` | policyId, temperatureC, cRate, socWindow (context axis) |
| `V2ComparisonGroupShape` | `bev:ComparisonGroup` | ≥2 claim, policyId |
| `V2ForbiddenQuantityShape` | `bev:TechnicalClaim` | SHACL-SPARQL chặn quantityKind SoC/SoH |

## 2. Liên kết

- `V2ClaimShape` → CQ1/CQ4, R01–R03.
- `V2AssetShape` → CQ1, R03; chỉ kiểm structural level/partOf, **không** kiểm cell→pack/cycle.
- `V2EvidenceShape` → CQ2/CQ6, R04.
- `V2ContextShape`/`V2ComparisonGroupShape` → CQ3, R05.
- `V2ForbiddenQuantityShape` → DEC-V2-001 scope guard.

## 3. Giới hạn

- Đã chạy pySHACL 0.40.1: valid fixture conforms; fixture quantityKind `StateOfCharge` bị reject. Thêm fixture/report tại W5.2.
- Chưa có SHACL cho entity cycle/cell→pack, unit dimension, evidence adequacy; R03–R06 xử lý; CQ7 hiện là Target, không phải MVP.
- Target class `bev:Asset`/`bev:TechnicalClaim` là profile v1/v2; W2/W3 có thể thêm subclass.
- Không dùng shape để thay rule engine hoặc human review.
