# BL4 G1 rules

G1 is the automated gate every BL4 company briefing must pass before it is rendered. It reads the
brief spec (`docs/bl4/brief-spec.schema.json`) and an evidence file holding the text of each cited
source, and returns `PASS` or `FAIL` with a list of blockers.

```
node scripts/bl4/validate-spec.mjs <spec.json> <evidence.json>   # prints the verdict; exit 0 PASS, 1 FAIL
node scripts/bl4/record-g1.mjs     <spec.json> <evidence.json>   # prints the SQL that records it
```

Run the printed SQL through the Supabase connector. It writes one `briefing_reviews` row with
`gate = 'G1-AUTO'`, `reviewer = 'bl4-g1'` and `result = 'PASS'` or `'FAIL'`, which is what the BL
Tracking Dashboard counts. If the company has no `briefings` row yet, the SQL first creates one with
`status 'planned'`, which puts it on the shelf as Coming Soon.

**Rules freeze on 7 December 2026. After that a rule changes only with a line from Myke in the Notion log.**

## The rules

| Code | Fails when |
|---|---|
| `schema_invalid` | The spec does not match the JSON Schema: a field is missing or unexpected, or has the wrong type or value (for example, a tier that is not `standard` or `profile`, or not exactly 4 tiles). No other rule runs, because every other rule assumes the shape is right. |
| `thesis_missing` | The thesis is absent, or shorter than 30 words or longer than 90. |
| `take_no_position` | The Take has no position, a position shorter than 20 words, or no confidence. |
| `watch_backward` | Fewer than 3 watch items are dated after `as_of`. Estimated dates count. Items with no date do not. |
| `number_mismatch` | A number in a tile, paragraph, figure row, watch item or the Take appears neither in the text of a source that element cites nor among the derived values. The Take has no cites, so its numbers may come from any source. A derived value counts only if every input appears in its named source, and, when the formula is plain arithmetic, the formula reproduces the value to within 1%. Numbers are compared after removing thousands separators, currency signs and B/M/bn/mn/billion/million suffixes ($2.38B = $2.38 billion = 2,380 million). Years, ISO dates, written dates like "31 December 2026", and numbers attached to letters (Q3, 200G, NVL576) are labels, not figures. |
| `cite_missing` | A paragraph, tile or figure has no cites, or any cite anywhere (including watch items and derived inputs) is not a source id. An element with no cites is reported only here, not again as a number mismatch. |
| `no_primary` | No source has tier `VRF`. |
| `source_unusable` | A source URL is a news.google.com redirect, a site home page, an index page, a tag, topic, category, archive or author page, or a search results page. SEC EDGAR `/Archives/` paths are primary documents and pass. `faraday:evidence-pack/<uuid>` is accepted for figures built from a BL4 evidence pack (signal velocity). |
| `internal_code_in_body` | The thesis, a section heading, kicker or paragraph, the Take or a watch item contains `cmp_`, `FDY-C-`, or an Airtable record id (`rec` plus 14 letters and digits, at least one a capital or digit). |
| `figures_short` | A standard-tier spec has fewer than 4 figures, any spec has no `signal_velocity` figure, or a figure has fewer than 3 rows. |
| `length_range` | The body is under 1,800 or over 3,200 words for the standard tier, or under 450 or over 800 for the profile tier. The body is the thesis, every section paragraph, the Take's position and basis, and the change-view texts. |
| `future_dated` | A full date (ISO, or "Month D, YYYY") after `as_of` appears anywhere except the watch list, the `start`/`end` of an `agreements_timeline` row (a contracted term runs into the future), and `change_log`. |

## Decisions applied (FDY-570)

- Thesis length is 30 to 90 words.
- Numbers in the Take must also be sourced or derived.
- `briefings.company_id` holds `company_uid`: it is a foreign key to `companies(company_uid)`,
  verified 2026-12-02 07:45 CT. The SQL matches on it directly and also writes `company_uid` into the
  review's `notes`.
- The profile tier uses the same spec with the shorter word limits, so a Profile can be cut from a
  Standard spec.
- Schema validation uses a small subset validator inside `validate-spec.mjs`, so G1 adds no dependency.

## Test fixture

`src/tests/fixtures/bl4/corning.spec.json` and `corning.evidence.json`. The Corning Optical template
was not available when the fixture was written; Myke supplied it at 2026-12-02 11:58 CT and it is now
`docs/bl4/template/corning-optical.index.html` (sha256 `20198554…c988`, 61,446 bytes). The template
and the fixture use the same five figure types (agreements timeline, financials, where-they-play,
peers, signal velocity). Their section structure differs (template: six numbered sections, Take,
watch list, sources); BL4-03 aligns the renderer to the template. The fixture was written from BL4 evidence pack
`8ee4d2e2-f7ff-4f19-8831-73e792c13591` and eight cited artifacts, quoted verbatim in the evidence
file. It passes with a 2,218-word body. `src/tests/bl4-02-validate-spec.test.ts` mutates one copy per
rule and checks that each fails with exactly that rule's code.
