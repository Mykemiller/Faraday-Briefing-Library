# BL4 briefing profiles

A **profile** is a briefing type that reuses the BL4 company engine (spec → G1 → render) with its own
sections, figures and checks. The company path is not a profile: it stays on `validate-spec.mjs` and
`record-g1.mjs`, both frozen, and its rendered output is byte-identical.

| Profile | Subject | Schema | Checks | Addendum |
|---|---|---|---|---|
| `jurisdiction-state` | US state (`US-XX`) | `jurisdiction-state.schema.json` | `scripts/bl4/profiles/jurisdiction-state.mjs` | `g1-jurisdiction-addendum.md` |
| `topic-theater` | Theme / Theater (`T-004`), deep tier | `topic-theater.schema.json` | `scripts/bl4/profiles/topic-theater.mjs` | `g1-topic-addendum.md` |
| `topic-sector` | Domain / Sector (`D1`), standard tier | `topic-sector.schema.json` | `scripts/bl4/profiles/topic-sector.mjs` | `g1-topic-addendum.md` |

The two topic profiles share `scripts/bl4/profiles/topic-common.mjs` (not a profile itself). Lane briefs:
`docs/bl4/BL4-10/agent-brief-states.md`, `docs/bl4/BL4-10/agent-brief-topics.md`.

## How to run

```
# G1: frozen base checks with the profile schema, plus the profile addendum
node scripts/bl4/validate-profile.mjs <spec.json> <evidence.json>   # exit 0 PASS, 1 FAIL, 2 bad input

# Print the briefing_reviews insert for the EXISTING briefings row (it never creates one)
node scripts/bl4/record-g1-profile.mjs <spec.json> <evidence.json>

# Render. render.mjs detects the profile from spec.profile.
node scripts/bl4/render.mjs --spec <spec.json> --out <file.html>
node scripts/bl4/screenshot.mjs <file.html> <out-dir>

# Albert input (prints profile-only keys too)
node scripts/bl4/albert-text.mjs <spec.json>
```

For example, against the fixture:
`node scripts/bl4/validate-profile.mjs src/tests/fixtures/bl4/state-fixture.spec.json src/tests/fixtures/bl4/state-fixture.evidence.json`

## The spec

A profile spec is a company spec with these changes:

- `"profile": "<name>"`. The dispatcher refuses a spec without it (company specs use `validate-spec.mjs`).
- `"subject": {type, key, name, code}`. For a state: `{"type": "jurisdiction", "key": "US-VA",
  "name": "Virginia", "code": "VA"}`. For a topic: `{"type": "theater"|"sector", "key": "T-004"|"D1",
  "name": "<Theme or Domain name>", "briefing_id": "<briefings.id>"}`.
- Whatever the profile schema adds, overrides or nulls. For a state: `officials`, `momentum_call`, keyed
  `sections`, state figure types, state personas, source and watch `kind`, and null `unit_economics`,
  `company_uid` and `logo`.

## Contract

### 1. Schema — `docs/bl4/profiles/<profile>.schema.json`

The frozen validator's schema checker handles a subset of JSON Schema (no `allOf`/`$ref` merging across
files). So a profile schema is a **full standalone copy** of `docs/bl4/brief-spec.schema.json` with its
changes applied, plus three annotation keys that the validator ignores:

- `x-extends`: the base schema path.
- `x-overrides`:
  - `properties`: base properties that were replaced;
  - `added_properties`, `required_removed`, `required_added`;
  - `added_defs`: new `$defs`.

  The test suite asserts that every base property not listed in `properties`, and every base `$def`, is
  byte-for-byte identical to the base. So when the base schema changes, regenerate the profile schema from
  it; never hand-edit the shared parts.
- `x-render`: what the renderer needs to lay out the page. Keys:

  | Key | Meaning |
  |---|---|
  | `type_label` | Cover and footer type, e.g. "State Briefing". |
  | `cover_tier_label` | Tier line on the cover. |
  | `lead_label` | Lead kicker, e.g. "01 · Thesis". |
  | `section_number_start` | First section number (2). |
  | `personas` | `[[key, html_id, label], …]` in order. |
  | `placement` | `{figure_type: section_key \| "lead"}`. A figure goes after the last section with that key. |
  | `tables` | `{figure_type: [[key, label, numeric?], …]}` for the "View data table" fallback (`numeric` truthy = right-aligned). |
  | `legends` | `{figure_type: [{label, color}, …]}`. Colours are CSS variables or hex. |
  | `callouts` | `[{field, after_section, kind, title, …}]`. `kind: "tier_calls"` renders `{tier: {call, because, cites}}` (with `labels`); `kind: "call"` renders one `{call, because, cites}` (with `label` and `classes` mapping each call to a `.call` CSS class); `kind: "table"` renders an array as a table (with `columns: [[key, label], …]` plus a Source column). |
  | `client_files` | Figure drawer files to inline, e.g. `["figures.topic.client.js"]`. Omitted = every `figures.*.client.js`. |
  | `registries` | `[{field, title, columns}]`, tables after the sources (e.g. officials). |
  | `sources_note`, `method_vrf_label`, `footer` | Static text. `sources_note` is trusted HTML written by us. |

### 2. Check module — `scripts/bl4/profiles/<profile>.mjs`

```js
export const NOT_APPLICABLE = [
  "base_code",                                             // drop every blocker with this code
  { code: "base_code", match: "^regex$", reason: "..." },  // drop only blockers whose message matches
];
export const ADDENDUM_CODES = ["..."];                     // every code profileChecks can emit (tests cover each)
export function profileChecks(spec, evidence, helpers) {   // -> [{ code, detail }]
  return [];
}
export const RECORD = {                                    // how record-g1-profile finds the briefings row
  briefing_type: "jurisdiction",
  match_column: "jurisdiction_id",                         // must be in MATCH_COLUMNS in record-g1-profile.mjs
  key: (spec) => spec.subject.key,
};
```

`helpers` provides:

| Helper | What it gives |
|---|---|
| `schema` | The profile schema. |
| `schemaErrors(node, value, root)` | The frozen subset validator. |
| `rowErrors(defName, row)` | Validates against `$defs/<defName>`. |
| `extractNumbers`, `numberKeys(text)` | G1's number extractor and its normalised keys. |
| `wordCount` | G1's word counter. |
| `sources` | `Map<id, source>`. |
| `evidenceText(id)` | The evidence excerpt for a source. |
| `LIMITS`, `BASE_CODES` | From `validate-spec.mjs`. |

`profileChecks` runs only when base G1 found no `schema_invalid` (the checks assume the shape). A profile may
emit base codes (`cite_missing`, `number_mismatch`) for its own fields.

The dispatcher returns `{result, blockers, stats, profile, dropped}`. `dropped` lists the base blockers that
`NOT_APPLICABLE` removed, so a reviewer can see what was waived.

### 3. Figures — `scripts/bl4/figures.<name>.client.js`

The renderer inlines the files named in `x-render.client_files` into profile pages (in a second
`<script>`); with no `client_files` it inlines every `figures.*.client.js`. Company pages never get them.
State pages carry `figures.state.client.js`; topic pages carry `figures.topic.client.js`. A client file is a self-contained IIFE that:

- finds `.fig[data-type="<type>"]` elements;
- reads rows from the embedded `#brief-spec` JSON;
- draws SVG;
- binds its own replay button and IntersectionObserver.

Draw tier labels, scores and values only. Never draw weights.

### 4. Record — `scripts/bl4/record-g1-profile.mjs`

This prints one `briefing_reviews` insert (gate `G1-AUTO`, reviewer `bl4-g1-profile`) against the newest
`briefings` row where `briefing_type = RECORD.briefing_type`, `<RECORD.match_column> = RECORD.key(spec)` and
`tier = spec.tier`. If no row matches, it inserts nothing. It never creates a `briefings` row.
`MATCH_COLUMNS` is the allow-list: `jurisdiction_id`, `sector_id`, `thread_id`, `institution_id`, `company_id`,
`id`. Topic profiles match on `id` (the pack's `briefing_id`), because `briefings` has no `theme_id`.

## Adding a profile

1. Copy the base schema to `docs/bl4/profiles/<name>.schema.json`. Apply the changes, list them in
   `x-overrides`, and add `x-render`.
2. Write `scripts/bl4/profiles/<name>.mjs` with `NOT_APPLICABLE`, `ADDENDUM_CODES`, `profileChecks` and
   `RECORD`. Add the subject's column to `MATCH_COLUMNS` if it is new.
3. Add a `figures.<name>.client.js` if the profile has new figure types.
4. Write `docs/bl4/profiles/g1-<name>-addendum.md` with every code, its fails-when, why and source, and
   flag any code beyond the ticket's list.
5. Add a fixture that passes, plus a test with one mutation per addendum code that fails with exactly that
   code. Keep the Corning byte-identity test green.
