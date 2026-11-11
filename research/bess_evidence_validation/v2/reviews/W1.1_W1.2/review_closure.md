# W1.1/W1.2 — Closure check

**Ngày:** 31/10/2026  
**Verdict:** **CLOSE W1.1, CLOSE W1.2**; mở W1.3 với scope DEC-V2-006.

- BTO: 711 triple, 68 class, 38 property, 32/32 restriction resolved (gồm `owl:onClass`); CHAMEO Laboratory/Operator có trong subset; 8 legacy equivalence demoted, không còn `owl:equivalentClass` legacy.
- BTO map 7 key (gồm BDO 0.18.6 dependencies); BATTINFO map 7 key (EMMO, BDO 0.21 deps/quantities); missingImports EDO 0.39 deps/reference.
- BDO: 264 triple, 18 restriction (12 resolved; 6 dính 4 EDO refs unique); 26 seed owl:Class; không SoC/SoH.
- Bridge CSV 8 dòng; Fixture demoted; candidate_defined nhất quán; 4 EDO unresolved.
- Verifier recompute restriction stats, required keys, seed class, SoC hyphen, candidate defined; Failures 0.
- README rev.4 khớp 711/68/38/32 và 264/18/12/6/4; không claim full closure/electrode/capacity.
- DEC-V2-006 Accepted — đủ scope cho W1.3; W1.3 phải ghi stack/status/source_file và defer bridge EDO nếu chưa pin.

W1.1/W1.2 đóng **Done — Proposed**; W1.3 được mở.
