# Evidence matrix — MVP

## Claim use → evidence requirement

| assertionType | claimUse | Minimum evidenceProfile | Notes |
|---|---|---|---|
| published | descriptive | documented | Official source + model/revision/locator |
| published | comparison | documented | Context still required by R05 |
| measured | descriptive | reported-test | Test record + method/source |
| measured | comparison | reported-test | Context required by R05 |
| measured | quality-qualified | qualified-test | Calibration/equipment/sample |
| derived | descriptive/comparison | derivation | Formula/inputs/units |
| any | quality-qualified | qualified-test | No dataset currently qualifies |

## Evidence profiles

- `none`: no usable evidence.
- `documented`: SourceDocument with publisher/document/locator.
- `reported-test`: MeasurementRecord with testId/subject/method/source.
- `qualified-test`: MeasurementRecord + equipment + calibration + sample.
- `derivation`: DerivationRecord with formula/inputs/units.

## Rules

- `published` cannot be satisfied by a MeasurementRecord alone.
- `measured` cannot be satisfied by a SourceDocument alone.
- `derived` cannot be satisfied without DerivationRecord.
- Evidence subject must match claim subject scope; cell evidence cannot support pack claim.
- Missing evidence → `insufficient_evidence`, never `inconsistent`.
- Calibration is required only for `quality-qualified`.

## Known limits

- Oxford ExampleDC has no calibration; can support `reported-test`, not `qualified-test`.
- BYD datasheet supports `published/documented`, not measured.
- BTO separator is method/paper evidence, not cell/pack measurement.
