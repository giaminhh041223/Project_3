# Survey brief: definition sensitivity of SoH, SoC and ageing across operating stages

Written 19/11/2026 for a separate Claude session. AI-assisted; no human review. Read this whole file before starting.

## Context (read these files first, in D:\Project_3)

- `CLAUDE.md` and `ke_hoach/MASTER_PLAN_2026-11-12.md` (rules; section 4 is mandatory).
- `research/bess_evidence_validation/plan/paper/PAPER_PLAN_2026-11-11.md` (current paper plan: sensitivity of EOL to definition choices, multi-dataset, cell level).
- `research/bess_evidence_validation/plan/paper/PREREG_DRAFT.md` (hypotheses H1-H4, datasets, definition axes).
- `research/bess_evidence_validation/plan/paper/reports/R1_lecu_positioning.md` sections 7-8 (Preger 2026 and Lecu 2026 read in full: what they already cover).
- `research/bess_evidence_validation/v3/decisions/DEC-V3-005-rq32-closure.md` (SoH/SoC *estimation* closed: no dataset has BMS or measured SoC ground truth).

## What the owner wants to know

Whether to extend the paper from "EOL definition sensitivity" to "definition sensitivity of SoH, SoC and ageing across operating stages":
normal operation (early life, flat capacity curve), weak battery (late life, after the knee), fast charge, and full battery
((a) high depth of discharge / charging to full, (b) storage at high SoC = calendar ageing).

## Questions to answer (each with sources)

1. **Prior work on stage/regime dependence of definition sensitivity.** Has anyone shown that the EOL or SoH shift caused by a definition choice depends on life stage (curve slope, knee) or operating regime (charge rate, DoD, temperature)? Look at least for: knee definitions and knee-onset (e.g. Fermín-Cueto et al. 2020; Attia et al. 2022 "Knees in lithium-ion battery aging trajectories"), Severson et al. 2019, Attia et al. 2020, Preger et al. 2020 (SNL), Dubarry's work on ageing modes and metrics, and anything citing Preger 2026 or Lecu 2026.
2. **SoC definitions.** How is SoC defined in practice (nominal vs current capacity as denominator; what "100%" means: CV termination current, voltage limit; OCV-based vs coulomb counting)? Is there published work quantifying how SoC values diverge between definitions as a cell ages? Standards or guidelines that define SoC (cite only what you can read; paywalled standards are "typical practice", not a source).
3. **Knee / stage boundary definitions** as a definition axis of their own: list the published methods and whether they disagree.
4. **Datasets** covering each stage, with licence and what they measure: Severson/Attia (fast charge), ISU-ILCC (63 charge/discharge/DoD conditions), Oxford, SNL/Preger 2020 (temperature, DoD, C-rate), and calendar-ageing datasets at high SoC. For each: cell model, chemistry, number of cells, conditions, whether any SoC ground truth (BMS or reference measurement) exists, licence, URL/DOI. Do not download any file.
5. **Gap and risk.** Given 1-4, is "definition sensitivity x stage/regime" new? Is the SoC-definition part feasible without measured SoC? What would a reviewer attack? Does anything trigger the stop criteria in PAPER_PLAN section 6?
6. **Recommendation:** which parts to add to the pre-registration (for example a hypothesis H5 on stage dependence), which to defer, which to drop; rough effort in hours, marked as estimates.

## Rules (from the master plan; mandatory)

- Every factual claim gets a source with DOI or URL and an access label: [FT] full text read, [ABS] abstract only, [SN] search snippet only. Never invent a paper, number, DOI or quote. Unverifiable means write "not verified".
- Do not put the owner's name, email, machine paths or project name in any web query. Do not download files or create accounts. Do not read files containing API keys.
- Do not edit any file except the report below. Do not commit. Do not contact anyone.
- Do not quote the withdrawn numbers listed in the master plan section 2.
- Label the report "AI-assisted; no human review".

## Output

Write one report in Vietnamese to `research/bess_evidence_validation/plan/paper/reports/R5_stage_soc_survey.md` with sections matching questions 1-6, a source table (claim, source, DOI/URL, access label), and a one-paragraph conclusion. Then reply with a 10-line summary.
