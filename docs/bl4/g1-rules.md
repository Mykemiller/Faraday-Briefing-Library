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
| `number_mismatch` | A number in a tile, paragraph, figure row (including peers, signal velocity and profit pool rows), watch item, the Take, a Take persona, or the unit economics block (metric labels and values, absorption sales, net income and margin, the verdict) appears neither in the text of a source that element cites nor among the derived values. The Take has no cites, so its numbers may come from any source; a persona or unit economics metric with empty cites falls back to the unit economics cites, then to any source. Two fields are not checked, by design: a unit economics metric's `formula` text (the arithmetic is checked through the matching `derived` entry instead) and an absorption row's `scenario` name, which states the assumption ("sales -10%") rather than a fact. A derived value counts only if every input appears in its named source, and, when the formula is plain arithmetic, the formula reproduces the value to within 1%. Numbers are compared after removing thousands separators, currency signs and B/M/bn/mn/billion/million suffixes ($2.38B = $2.38 billion = 2,380 million). Years, ISO dates, written dates like "31 December 2026", and numbers attached to letters (Q3, 200G, NVL576) are labels, not figures. |
| `cite_missing` | A paragraph, tile or figure has no cites, or any cite anywhere (including watch items and derived inputs) is not a source id. An element with no cites is reported only here, not again as a number mismatch. |
| `no_primary` | No source has tier `VRF`. |
| `source_unusable` | A source URL is a news.google.com redirect, a site home page, an index page, a tag, topic, category, archive or author page, or a search results page. SEC EDGAR `/Archives/` paths are primary documents and pass. `faraday:evidence-pack/<uuid>` is accepted for figures built from a BL4 evidence pack (signal velocity). |
| `internal_code_in_body` | The thesis, a section heading, kicker or paragraph, the Take or a watch item contains `cmp_`, `FDY-C-`, or an Airtable record id (`rec` plus 14 letters and digits, at least one a capital or digit). |
| `figures_short` | A standard-tier spec has fewer than 4 figures, any spec has no `signal_velocity` figure, or a figure has fewer than 3 rows. |
| `length_range` | The body is under 1,800 or over 3,200 words for the standard tier, or under 450 or over 800 for the profile tier. The body is the thesis, every section paragraph, the Take's position and basis, the Take's persona implications, the unit economics verdict, and the change-view texts. |
| `future_dated` | A full date (ISO, or "Month D, YYYY") after `as_of` appears anywhere except the watch list, the `start`/`end` of an `agreements_timeline` row (a contracted term runs into the future), and `change_log`. |
| `punchline_missing` | The cover punchline is empty, shorter than 12 words or longer than 40, or the same as the subtitle (ignoring case). |
| `persona_take_missing` | Standard tier only. The Take does not have exactly three personas, one each for hyperscale procurement, institutional investors and competing vendors, or any persona's implication is shorter than 25 words. A profile may leave `personas` empty. |
| `unit_economics_missing` | Standard tier only. `unit_economics` is null, or its metrics have no `incremental_margin`, no `capex_to_sales` or no `incremental_roic`, or it has fewer than 2 absorption scenarios. A profile may set it to null. |
| `estimate_unlabeled` | A unit economics metric that is not `reported` has an empty formula; an absorption scenario is not marked `estimate`; or a profit pool row of kind `estimate` or `company_estimate` has a value that does not contain "est" (any case, e.g. "about 16 (company est.)"). |
| `peers_ungrouped` | A peers figure does not contain both a `passive` and an `active_system` row, or any peers row does not match `$defs/peers_row` (it needs `company`, `layer`, a three-letter `currency`, a numeric `growth` and `growth_basis` of `reported` or `organic`; no other fields than `segment`, `revenue` and `note`). |
| `velocity_unweighted` | A signal velocity figure has no `method` text describing its weights, or any row does not match `$defs/signal_velocity_row` (it needs `month`, `raw`, `weighted` and `by_theme` with `operating`, `market` and `other` numbers). |
| `profit_pool_missing` | Standard tier: there is no profit pool figure, or it has no `passive` row, or no row has a non-empty `cpo_effect`. Any tier: a profit pool row does not match `$defs/profit_pool_row` (`layer`, `item`, `value`, `unit`, `kind`, `cpo_effect`). |
| `scaffolding_in_body` | Any text anywhere in the spec, except source titles and URLs, contains template scaffolding: "IDF placement", "estate query", "proof of concept", "placeholder", "stand-in(s) for", "lorem ipsum", "TODO", "TBD", "Tiempos", "Söhne" or "DRAFT" (any case, whole words). Write "demonstration" for a vendor proof of concept. `internal_code_in_body` still covers internal ids. |

## Template v2 (FDY-577, 2 Dec 2026)

Myke approved a template revision answering eight critiques; the content is
`docs/bl4/template/corning-content.md`. What changed in the spec and in G1:

- **Punchline.** New required `punchline`: the cover line carrying the commercial implication (rule `punchline_missing`).
- **Unit economics.** New required `unit_economics` block (null allowed on profile): metrics keyed
  `incremental_margin`, `capex_to_sales`, `incremental_roic`, `customer_funding` or `other`, each `reported`,
  `derived` or `estimate` with its formula; at least two fixed-cost absorption scenarios, all `estimate`; a
  verdict. New figure type `unit_economics_bridge` (rules `unit_economics_missing`, `estimate_unlabeled`).
- **Take by persona.** New required `take.personas`: three implications, one each for hyperscale procurement,
  institutional investors and competing vendors; empty allowed on profile (rule `persona_take_missing`).
- **Peers grouped and normalised.** Peers rows carry `layer` (passive or active/system), reporting `currency`, a
  numeric `growth` and `growth_basis` (reported or organic) (rule `peers_ungrouped`).
- **Weighted signal velocity.** Velocity rows carry raw count, tier-weighted total and the weighted split by theme
  (operating, market, other), and the figure states its weights in a new optional figure field `method`
  (rule `velocity_unweighted`).
- **Profit pool.** New figure type `profit_pool`: rows by layer (passive, active/system, compute) with kind
  (`reported`, `derived`, `estimate`, `company_estimate`, `unsized`) and the effect of co-packaged optics
  (rules `profit_pool_missing`, `estimate_unlabeled`).
- **Scaffolding removed.** New rule `scaffolding_in_body`.
- **Row shapes live in the schema.** `$defs/peers_row`, `$defs/signal_velocity_row` and `$defs/profit_pool_row`
  define the rows. The top-level schema check leaves figure rows free-form; G1 checks each row against its def
  inside the matching rule, so a bad row fails with that rule's code instead of `schema_invalid`. For the same
  reason an absorption row's `kind` is an enum in the schema, not a constant, and `estimate_unlabeled` requires
  `estimate`.
- **Number checks extended** to Take personas, the unit economics block and the new rows (see `number_mismatch`).
- **Body words** now include the persona implications and the unit economics verdict.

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
file. It passed with a 2,218-word body. For template v2 (FDY-577) the fixture gained the punchline, a unit
economics section and block, Take personas, layered peers (the template's seven), weighted velocity rows and a
profit pool figure; it now passes with a 2,987-word body and 7 figures (BL4-03 added the unit economics bridge figure and put the agreements, financials and where-they-play rows in the renderer's contract, `render.md`). The new numbers come from S10–S20,
whose evidence text is compiled from the releases and reports the template cites (not verbatim; the evidence
file's `_note` says so), and from 19 new `derived` entries. The Converge Digest CEO article (29 July 2026) the
content calls S23 is already the fixture's S6, so it is reused rather than duplicated. Fixture source ids do not
match the template's: fixture S1 is the Clearfield 10-K, and the Corning Q3, Q2 and Q1 releases are S10, S11 and S12.
`src/tests/bl4-02-validate-spec.test.ts` mutates one copy per rule and checks that each fails with exactly that
rule's code.
