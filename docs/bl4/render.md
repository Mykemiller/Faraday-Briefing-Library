# BL4 renderer (FDY-571), template v2

```
node scripts/bl4/render.mjs --spec <spec.json> [--tier standard|profile] [--final] --out <file.html>
node scripts/bl4/screenshot.mjs <file.html> <out-dir>      # cover.png + fig-<n>-<type>.png, headless Chrome
```

One self-contained HTML file per briefing. No model call, no network call; the only remote asset is
the template's Google Fonts link (Newsreader, Inter, IBM Plex Mono). The stylesheet and font link are
read at render time from the approved template, `docs/bl4/template/corning-optical.index.html`
(template v2, FDY-577; the general rules are `docs/bl4/template/README.md`), so a change to the
template's CSS reaches every briefing on the next render. The renderer adds only rules the template
lacks (`.logo-slot[hidden]`, the deck line, the sign-off strip, profit-pool cells, the medians line).

Every number is printed in static HTML (tiles, prose, the unit economics table, a data table behind
every figure, the Method block's calculated figures with their inputs), so the page reads without
JavaScript and in print. The figures are drawn in the browser by `scripts/bl4/figures.client.js` from
the spec embedded in the page, with a replay button, entry motion on first view, no motion under
`prefers-reduced-motion`, and hover tooltips.

Without `--final` the page carries a thin "Not yet signed off · not for distribution" strip under the
cover (no "draft" wording, hidden in print). `--final` drops it; use it only after sign-off.

## Page structure (standard tier)

1. **Cover.** Wordmark, type and tier, title, the subtitle as a small deck line (only if it differs
   from the punchline), the **punchline** (`.punch`, its last sentence in gold), date, publisher,
   evidence cut-off. The logo container `#cover-logo` is rendered `hidden` and empty when `logo` is
   null; a `data:image/` logo is rendered as an `<img>` server-side. No placeholder text anywhere.
2. **Lead.** Kicker, thesis, byline with source counts. **Tiles** (four).
3. **Sections**, numbered 01…n with forest-over-gold double rules. A continuation section has a
   heading and an empty `kicker`: it renders as an unnumbered `<h3>` sub-heading (the heading) inside the
   previous section (no rule, no number). The heading is never empty; the schema requires it (P11, 5 Dec 2026). This is how the template's sub-headings ("Where Corning plays",
   "Against the peer set") are expressed in a spec.
4. **Figures** follow the section they belong to (see placement below), numbered in page order.
5. **Unit economics.** The section whose heading contains "unit economics" (or, if none, a generated
   "Unit economics" section after the second section). The `unit_economics_bridge` figure follows its
   paragraphs and carries the `unit_economics.metrics` table (`.ue`, Reported/Derived/Estimate badges,
   formula column). After the section and its continuations comes the verdict (`.verdict`, first
   sentence bold). With no bridge figure, the metrics table renders on its own before the verdict.
6. **What would change this view** (n+1), three failure modes.
7. **Faraday's Take** (cream callout): the position, then the persona cards (`.personas`) in fixed
   order — `hyperscale_procurement` (Hyperscale procurement), `institutional_investors` (Institutional
   investors), `competing_vendors` (Competing equipment and cable vendors) — then basis, confidence and
   the not-investment-advice line. Missing personas are skipped; the order never changes.
8. **What to watch** (n+2), dated triggers; `estimated` adds "(est.)"; a multi-sentence trigger's
   first sentence is bold.
9. **Sources & method**: the source table with VRF/SRC chips, then **Method** (sources, VRF count,
   distinct headlines in the velocity window, figures drawn), the Derived/Estimate legend and the
   ceiling rule, and the calculated figures with their inputs. No production notes.

**Profile tier:** cover with punchline, thesis, tiles, one figure (`signal_velocity`, or the first
figure when there is none), the Take position (persona cards if present) and basis, the first three
watch items, sources. No unit economics, profit pool, change-view or Method block.

**Figure placement.** Each figure follows the first section whose heading (then kicker) matches its
type, trying patterns in priority order: `agreements_timeline` order book/agreement/contract/demand;
`financials` numbers/financ/results/engine; `unit_economics_bridge` unit economics; `where_they_play`
"where … plays", then value chain/capacity/campus; `profit_pool` wallet/profit pool, then
co-packaged/photonics/value chain; `peers` peer/compet; `signal_velocity` market dynamics/signal, then
market/share price. A figure with no match follows the last section. Several figures after one section
keep spec order.

A figure with fewer than 3 rows is skipped with a warning (`warning: skipped …` on stderr).

## Row contract (spec.figures[].rows)

Values may be numbers or sourced strings (`"$2.38 billion"`, `"44%"`): the figure parses them, and the
data table prints them exactly as written, which is what G1 checks. `peers`, `signal_velocity` and
`profit_pool` rows are the schema's `$defs` (G1 enforces them); the others are the renderer's contract.

| Figure type | Row fields | Drawing |
|---|---|---|
| `agreements_timeline` | `who, date, value, note, start, end, kind` | `date`/`start`/`end` take `YYYY-MM-DD`, `YYYY-MM`, `YYYY-Qn` or `YYYY`. With `end`: solid bar; without: fading bar "term not disclosed". `kind: "capex"` gold (own capital), else green. |
| `financials` | `period, sales, net_income` | $ millions or money strings. Net income inside the sales bar on one axis; margin printed under each period and in the table. |
| `unit_economics_bridge` | `panel` (`margin` \| `capital` \| `absorption`), `label`, `kind`; `margin`: `value` (%); `capital`: `value` (money), `role` (`capex` or funding); `absorption`: `sales, net_income, margin` | Three panels: margin bars (base vs increment); capex bar against the stacked funding (label: `labels.funding`), labelled with funding ÷ capex; absorption bars = the figure's `absorption` rows (e.g. the reported actual) followed by `unit_economics.absorption`. Estimates are amber and dashed. The `.ue` metrics table sits under the chart. |
| `where_they_play` | `area, role, label, note` | Isometric campus. `role` `plays` (gold, numbered) or `adjacent` (grey, lettered). Areas: `rack_row`, `indoor_trunks`, `meet_me`, `campus_backbone`, `carrier_longhaul`, `compute`, `main_distribution`, `storage`, `power_train`, `cooling`, `building_shell`. Numbered key under the drawing. |
| `profit_pool` | `layer, item, value, unit, kind, shift_effect` (`cpo_effect` is the stored alias) | Left: `reported` rows whose `unit` is a currency code, bars by layer (passive gold, active/system green, compute grey; free layer labels take gold, green, then grey in layer order). Right: the largest group of rows sharing a non-currency count unit (e.g. `fibers`), as bars labelled with the value as written. Every other row is a static cell with its kind badge; a row of kind `unsized` is a **dashed empty cell** reading "Not sized" with its `value` text as the note (and a dashed box in the chart). `shift_effect` texts are listed under the chart and in the table. |
| `peers` | `company, layer, currency, revenue, revenue_period, revenue_cites, market, market_share`, optional `self, segment, share_period, share_cites, growth, growth_basis, note` (5 Dec 2026 contract) | 3 to 6 comparatives chosen for fit plus an optional self row. Grouped by layer (a free label; passive and active/system first), self row first, then by share. The **bar is the market share** in the market named, labelled with the share and its period; a share of "not disclosed" is a **dashed empty bar** reading "Share not disclosed". The right column prints revenue with its currency code (never converted) and the revenue period under it. The `self: true` row (else the first word of the title) is gold. Legend: subject, peers, share not disclosed, and the line "Bar: market share in the market named, for the period given · Right: revenue, latest reported quarter of the segment, reporting currency, not converted". The data table adds Market, Market share, Share period, Revenue period and the row cites; Growth columns appear only when a row has growth. A peers figure with no `market_share` on any row (specs before 5 Dec 2026) still draws the old growth bars with layer medians. |
| `signal_velocity` | `month, raw, weighted, by_theme{operating, market, other}`, optional `event` | Two lines: operating (green) and market commentary (amber), weighted. Raw counts, the weighted total and "other" go in the table only. The figure's `method` (the weights) is printed in the caption. |

Every figure's caption reads "Sources: …" followed by "Method: …" when the figure has a `method`.

## Figure labels (spec `figures[].labels`, optional)

The renderer hard-codes no company- or industry-specific wording. A figure may carry a `labels` object
(schema `$defs/figure_labels`, `additionalProperties: false`); every key is optional and falls back to a
neutral default. Labels are resolved server-side (`figureLabels()` in `render.mjs`) and passed to the
client on each figure as `data-labels`, so the static HTML and the SVG use the same words.

| Key | Used in | Default |
|---|---|---|
| `layers.<label>` | peers group headings, profit pool legend and tooltips; any layer label may be a key (P1) | `Passive layer` / `Active / system layer` / `Compute` for the stored keys; other labels show themselves |
| `shift` | profit pool: table header "`<shift>` effect", cell and key prefixes "`<shift>:`", tooltips (it names what `shift_effect` describes) | `Architecture shift` |
| `funding` | unit_economics_bridge: label under the funding bar | `Funding` |
| `capital_head` | unit_economics_bridge: capital panel heading | `Capital: capex vs funding` |
| `absorption_head` | unit_economics_bridge: absorption panel heading | `Absorption: margin if demand lags` |
| `per_unit_head` | profit pool: per-unit (right) panel heading | `<Unit> per unit` (the count group's `unit`, capitalised) |
| `series.sales` / `series.net_income` | financials: legend, table headers, tooltips; unit_economics_bridge: table headers and margin tooltip (set `net_income` to e.g. "Google Cloud operating income" when that field carries operating income) | `Net sales` / `Net income` |
| `margin` | financials: margin row label under the axis, table header and tooltip (capitalised there); bridge margin tooltip | `net income margin` |

The Corning fixtures set the template wording explicitly (`Co-packaged optics`, `Customer cash`,
`Fibers per GPU (company estimates)`, the optical layer headings), so their render is unchanged.

Other spec-driven text rules:

- **Byline:** `byline`, then ` · Faraday Intelligence` only when the byline does not already contain
  "Faraday Intelligence". No suffix is added; a spec that wants "desk" writes it.
- **Take basis:** basis, `Confidence: …`, then "This is market intelligence, not investment advice." exactly
  once: if the basis already contains that sentence (any case), it is moved to the end rather than repeated.
- **Per-unit values** keep their scale words (`thousand`/`million`/`billion`/`trillion`, `k`/`m`/`mn`/`bn`/`b`/`t`/`tn`):
  `"~1 million (company est.)"` plots as 1,000,000 and its bar is labelled `~1 million` (the value as
  written, minus a trailing parenthetical).
- **Unit economics:** a metric of kind `not_disclosed` (P2, private companies) shows a "Not disclosed" badge and its
  `reason` in the "How it is worked out" column.
- The financials axis widens its left margin to fit its longest tick label (e.g. `100,000`).

## Storage

The briefing session writes the spec and the rendered HTML to `public.bl4_briefs` through the Supabase
connector (`company_uid, briefing_id, version, tier, as_of, spec, html, g1_result`). The two test
fixtures are not stored: they are tests, and a row would look like a real briefing.

## Fixtures

- `src/tests/fixtures/bl4/corning.spec.json`: the G1 fixture (v2, G1 PASS, 2,987-word body, 7 figures).
  BL4-03 put its agreements, financials (seven quarters, S10–S12) and where-they-play rows in the
  contract above and added the `unit_economics_bridge` figure (with two derived entries, 16.2% and
  21.5%); every value is still traced to `corning.evidence.json`.
- `src/tests/fixtures/bl4/corning-template.spec.json`: template v2 translated into a spec (its text,
  embedded data and 23 sources), for checking that the renderer reproduces the template. Schema-valid,
  not a G1 fixture (no evidence file). Body 1,887 words by G1's count.

## Differences from the template

- A figure follows its section's paragraphs, so a paragraph that sat under a figure in the template
  ("Two cautions belong beside the chart", "Management guided fourth-quarter core sales…") sits above it.
- The where-they-play key has no "+ Transceivers" line: the row contract has no un-numbered entry.
- Peer reporting periods live in the row `note` (the v2 peers row has no `period` field).
- The Method block shows what the spec can support (sources, VRF count, distinct headlines, figures);
  the template's "595 artifacts mentioning Corning" count has no spec field and is not shown.

## Profiles (BL4-10)

A spec with `profile` (e.g. `jurisdiction-state`) renders through `renderProfileBriefing`, driven by the
profile schema's `x-render` block. That block controls:

- the cover type label and mark (the state name and USPS code, not a logo);
- the section numbers and the placement of each figure;
- the data-table columns and legends;
- callouts (the momentum call) and registries (officials).

Every `scripts/bl4/figures.*.client.js` file is inlined into profile pages only. Company specs never reach
this path, and Corning output is byte-identical (md5s are pinned in
`src/tests/bl4-10-validate-profile.test.ts`). Contract: `docs/bl4/profiles/README.md`.
