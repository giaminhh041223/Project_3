# JSON Schema note

`bundle.schema.json` describes a **combined bundle object** with seven properties:

```json
{
  "manifest": {},
  "assets": [],
  "claims": [],
  "evidence": [],
  "contexts": [],
  "policies": [],
  "comparisonGroups": []
}
```

The MVP loader uses the same seven objects split across files under `cases/*/*/input/`:

```text
manifest.json
assets.json
claims.json
evidence.json
contexts.json
policies.json
comparison_groups.json
```

The schema is a specification/export schema; the loader validates the operational constraints in R01–R06. The MVP intentionally does not add a `jsonschema` runtime dependency.

Known limits:

- No JSON Schema validator is bundled.
- `comparison_groups.json` maps to the `comparisonGroups` property; file naming differs.
- Schema is a draft, not a persistent published IRI.
