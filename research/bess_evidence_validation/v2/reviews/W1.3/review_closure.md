# W1.3 — Closure check

**Ngày:** 31/10/2026  
**Verdict:** **CLOSE W1.3**; mở W1.4 audit.

- 50 row = 36 asserted + 9 alias + 5 bridge; source 22 BTO/23 BDO/5 legacy; target 13 CHAMEO/21 EMMO/11 BDO/5 EDO-unpinned.
- Fixture: `EDO-unpinned`, version `0.31.1/0.39`, `bridge_needs_review`, status `needs_review`.
- 4 EDO deferred (Anode/Cathode/FormFactor/OutputCable); 3 BDO bridge trong `unmappedBridgeCandidates`.
- Property alias `hasBatterySampleProperty -> EMMO_e109...` có 2-edge verify.
- Verifier fail được khi bridge stack/version/test sai, alias edge sai, hash BDO ref/testing sai.
- Manifest 8 input hash + build script + reviewStatus + mapping hash khớp; selection không claim all asserted.
- Rebuild idempotent; ID stable; review status/reviewer/notes preserved.

W1.3 đóng **Done — Proposed**; W1.4 audit độc lập được mở. W1.4 cần IR người; AI chỉ chuẩn bị audit pack, không ký thay.
