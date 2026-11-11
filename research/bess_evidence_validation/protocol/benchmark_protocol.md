# Benchmark protocol — MVP

## Scope

8 bundles: 4 dev + 4 test. 30+ claims. 20 expected findings on test.

## Origins

- Real: BYD stack, Oxford cell, BTO separator.
- Reconstructed: dev evidence-insufficiency bundle based on BYD/Oxford.
- Synthetic: 4 test bundles with controlled mutations.
- Synthetic ≤50% bundles.

## Units

- Bundle: one dossier/tình huống.
- Claim: one parameter assertion.
- Assessment/finding: one rule outcome.
- Negative claim: valid claim with no finding.

## Splits

- Dev: B-001..B-004.
- Test: T-001..T-004.
- Split by familyId/base source; no near-duplicate across split.
- Test freeze: 01/12/2026.

## Labels

- Author-adjudicated labels, not independent oracle.
- Labels in `labels/` outside `input/`.
- Validator never reads labels.
- No independent reviewer available at MVP; disclose single-rater.

## Baseline

- B0: R01 only.
- B0′: structural six checks.
- B1: R01+R02+R03.
- B2: B1+R05.
- B3: all six.

## Metrics

- Finding-level precision/recall/F1 by rule.
- False consistency rate.
- False inconsistency rate.
- Missed conflict count.
- Not-comparable accuracy.
- No p-value; descriptive counts/CI.

## Mutation hold-out

- `quantityDefinition` mismatch and `duplicate pair` used only in test.
- Generator must not import rule code.
