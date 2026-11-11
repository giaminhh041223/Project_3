# DEC-V2-003 — Freeze procedure và salt commitment

**Ngày:** 30/10/2026  
**Trạng thái:** Proposed — chưa tạo salt, chưa freeze  
**Liên quan:** `v2/protocol/benchmark_protocol_v2.md` §8; `v2/schema/freeze_manifest.schema.json`; W5.8

---

## 1. Quyết định

1. Salt 32 byte sẽ được sinh tại W5.8, không sớm hơn khi có test set gần đủ.
2. Trước khi gán split, ghi `SHA-256(salt)` + timestamp + người ghi vào decision record/commit log.
3. Split theo cluster `sourceRecordId`; mọi bundle/claim cùng record vào cùng split.
4. Freeze manifest theo schema `bev-freeze-1.0`: JCS payload, per-file hash, meta, code, lockfile, environment, pins, opportunitiesHash.
5. `freezeType = target | internal`; verifier kiểm conditional target/internal, không chỉ JSON Schema.
6. Attestation tách khỏi payload; không ký được thì ghi `signature: null` và limitation.
7. Test label giữ bởi custodian (advisor/IR) hoặc niêm phong hash; author không mở trước freeze.

## 2. Chưa quyết định

- Giá trị salt cụ thể.
- Ngày freeze chính thức; working assumption 28/02/2027, sớm nhất 31/01/2027.
- Tên custodian.
- Có dùng container hay không.

## 3. Điều kiện

- W5.8 `freeze.py build/verify` pass.
- Dry-run trên 8 bundle v1.
- Salt commitment trước split.
- Không đổi test/label sau freeze nếu không tạo freeze mới + deviation log.

## 4. Hệ quả

- R9/RK-V2-11 chỉ đóng khi có salt commitment + verifier pass.
- Không được gọi freeze là “đã có” trước W5.8.
- Mọi thay đổi procedure phải sửa DEC này và tăng revision.
