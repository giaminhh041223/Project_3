# Analysis plan — MVP

## Primary

1. Finding-level macro-F1 (strict) by rule.
2. False consistency rate on expected insufficient/inconsistent.
3. False inconsistency rate on expected consistent/not_comparable.
4. Missed conflict count.
5. Not-comparable accuracy.

## Secondary

- Coverage: evaluated/not-applicable.
- Trace completeness: rule/policy/evidence/missing fields.
- Runtime.
- Source-locator audit.
- RDF round-trip fidelity.

## Comparisons

- B0 structural.
- B0′ six structural checks.
- B1 entity.
- B2 comparability.
- B3 full.

## Statistics

- Descriptive counts, denominators, Wilson/bootstrap CI by bundle.
- No McNemar/p-value with n=20–24 findings.
- No status-level macro-F1.
- No claim that B3 is statistically superior.

## Error analysis

- ER1 rule false positive.
- ER2 rule false negative.
- ER3 label ambiguity.
- ER4 data insufficiency.
- ER5 implementation bug.
- ER6 trace gap.
- ER7 normalization/derivation.
- ER8 licence/source.
