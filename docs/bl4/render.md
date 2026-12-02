# BL4 renderer (FDY-571)

```
node scripts/bl4/render.mjs --spec <spec.json> [--tier standard|profile] [--final] --out <file.html>
node scripts/bl4/screenshot.mjs <file.html> <out-dir>      # cover.png + fig-<n>-<type>.png, headless Chrome
```

One self-contained HTML file per briefing. No model call, no network call; the only remote asset is
the template's Google Fonts link (Newsreader, Inter, IBM Plex Mono, standing in for the Brand Bible's
licensed faces). The stylesheet and font link are read from the approved template,
`docs/bl4/template/corning-optical.index.html`, at render time, so the renderer cannot drift from the
look Myke approved: a change to the template's CSS reaches every briefing on the next render.

Every number is printed in static HTML (tiles, prose and a data table behind each figure), so the page
reads without JavaScript and in print. The figures are drawn in the browser by
`scripts/bl4/figures.client.js` from the spec embedded in the page, with a replay button, entry motion
on first view, no motion under `prefers-reduced-motion`, and hover tooltips.

`--final` drops the "Draft · not signed off" strip; use it only after sign-off.

## Page structure

Cover (forest #1C3424, gold #C4922A rules, wordmark, type and tier, title, subtitle, date, 3.5 × 1.75 in
logo slot `#cover-logo`), then thesis and byline, four tiles, the sections with numbered kickers and
forest-over-gold double rules, figure *k* after section *k*, "What would change this view", Faraday's
Take on the cream callout, the dated watch list, the sources table with VRF/SRC chips, and "How this
briefing was built".

Profile tier: cover, thesis, tiles, one figure (`signal_velocity`, or the first figure when there is
none), Take, the first three watch items, sources.

A figure with fewer than 3 rows is skipped with a warning (`warning: skipped …` on stderr). For a
private company with no reported financials, leave the `financials` figure out of the spec; the G1
four-figure rule is met by the other four.

## Row contract (spec.figures[].rows)

Values may be numbers (the template's data) or sourced strings (`"$2.38 billion"`, `"44%"`): the
figure parses them, and the data table prints them exactly as written, which is what G1 checks.

| Figure type | Row fields | Notes |
|---|---|---|
| `agreements_timeline` | `who, date, value, note, start, end, kind` | `date`/`start`/`end` take `YYYY-MM-DD`, `YYYY-MM`, `YYYY-Qn` or `YYYY`. A row with `end` draws a solid bar; without one, a fading bar labelled "term not disclosed". `kind: "capex"` draws in gold (the company's own capital), anything else in green. |
| `financials` | `period, sales, net_income` | $ millions or money strings. One axis; net income drawn inside the sales bar; margin printed under each period. |
| `peers` | `company, business, growth, revenue, period, note, self` | Ranked by growth. `self: true` is drawn in gold. A row with `growth: null` is listed as "growth not reported" with no bar. |
| `signal_velocity` | `month, n, event` | `month` as `YYYY-MM`. Line with event labels and a pulsing last point. |
| `where_they_play` | `area, role, label, note` | `role` is `plays` (gold, numbered 1…) or `adjacent` (grey, lettered A…). Areas: `rack_row`, `indoor_trunks`, `meet_me`, `campus_backbone`, `carrier_longhaul`, `compute`, `main_distribution`, `storage`, `power_train`, `cooling`, `building_shell`. Only areas present in rows are drawn; an area may appear twice with different roles (the template's meet-me room is both). |

## Storage

The briefing session writes the spec and the rendered HTML to `public.bl4_briefs` through the Supabase
connector (`company_uid, briefing_id, version, tier, as_of, spec, html, g1_result`). The two test
fixtures are not stored: they are tests, and a row would look like a real draft.

## Fixtures

- `src/tests/fixtures/bl4/corning.spec.json`: the G1 fixture from BL4-02, its figure rows reshaped to the
  contract above (every value still traced to `corning.evidence.json`; G1 PASS).
- `src/tests/fixtures/bl4/corning-template.spec.json`: the approved template translated into a spec
  (its text, embedded data and 22 sources), for checking that the renderer reproduces the template.
  Schema-valid, not a G1 fixture.

## Differences from the template

- A figure follows its section's paragraphs, so a paragraph that sat under a figure in the template
  ("Two cautions belong beside the chart") now sits above it.
- The template's sub-headings inside section 03 ("What Corning does not make", "Against the peer set")
  become their own numbered section, because the spec has no sub-heading field.
- Template-only furniture is not reproduced: the IDF placement in the kicker, the "Faraday estate
  query" byline count, the fonts note and the "human inputs" tile. The cover logo placeholder now names
  the company instead of reading "placeholder".
