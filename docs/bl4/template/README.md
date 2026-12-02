# BL4 company briefing — general template (v2, FDY-577)

The template every BL4 company briefing renders from (Standard tier unless noted). The reference
implementation is `corning-optical.index.html`; the data contract is `../brief-spec.schema.json`; the gate
is G1 (`../g1-rules.md`). Version 2 (2 Dec 2026) answers the eight critiques of the 1 December Corning
draft. What it keeps is listed first, because v2 must not lose it.

## Keep (the strengths)

- **Answer first.** Thesis in the opening paragraph; every section opens with its finding.
- **Traceability.** Every figure links to a numbered source carrying a tier: `VRF` (the issuer's own
  filing or release) or `SRC` (a named secondary publisher). The Faraday proprietary record is its own source.
- **Ceilings flagged.** "Up to" headline values are labelled as ceilings, never as take-or-pay floors. If no
  agreement publishes a minimum purchase, the briefing says so.
- **Cash flow as evidence.** Narrative claims (for example "customers share the cost") are checked against
  a cash flow line (for Corning, the $639M customer deposits and incentives inflow).
- **Method on the page.** Cut-offs, de-duplication and caveats sit in captions and the Method block.
- **The build.** Self-contained HTML; figures drawn by code from the embedded `brief-spec` JSON; a data
  table behind every figure (`<details>`); replayable motion that respects reduced-motion; print styles.

## Section order

| # | Block | Required content | Spec field |
|---|---|---|---|
| — | **Cover** | Title, then a **punchline**: one or two sentences carrying the commercial implication, not a description. Logo only if a verified data-URI logo exists; otherwise nothing (no box, no placeholder). Date, publisher, evidence cut-off. | `title`, `punchline`, `logo` |
| — | Lead | Kicker (type, company, listing), thesis, byline with source counts. No internal codes (IDF placement, registry ids). | `thesis`, `byline` |
| — | Tiles | Four at-a-glance figures, each cited. | `tiles` |
| 01 | The order book (or the company's demand evidence) | What the buyers did, with ceilings flagged. | `sections[]` |
| 02 | The numbers | Segment or company financials over at least six quarters. | `figures[financials]` |
| 03 | **Unit economics** | Incremental margin, capex-to-sales intensity, incremental return on capital, customer or partner funding of capex, and a fixed-cost absorption scenario table. Every non-reported figure carries its formula and a kind badge (Derived or Estimate). Ends with a verdict on whether the build looks value-accretive and what would prove it. Make no accretion claim without a cost of capital in the source. | `unit_economics`, `figures[unit_economics_bridge]` |
| 04 | Capacity and the value chain | Where the company plays (diagram) and the **wallet it captures**: revenue or profit pools by layer from named companies, content per unit (per GPU, per link, per MW) where a source gives it, and the effect of the main architecture shift (for optical names: co-packaged optics). Leave unsized cells empty and say what inputs are missing. Peers sit here. | `figures[where_they_play]`, `figures[profit_pool]` |
| — | Peers | **Grouped by layer** (for optical: Passive vs Active/System), never one ranked bar across non-substitutes. Growth in reporting currency (translation-neutral); revenue in its own currency and not converted unless the source gives a rate; organic growth replaces reported growth in layer medians where given. The like-for-like caveat stays visible. | `figures[peers]` |
| 05 | Market dynamics | The market's read against the operating record. | `sections[]` |
| — | **Weighted signal** | Faraday's proprietary signal, **weighted** by source tier and classed by theme (operating vs market commentary); raw counts only in the data table. The weights are published in the caption. | `figures[signal_velocity]` |
| 06 | What would change this view | Three failure modes; quantify with the unit-economics scenarios where possible. | `change_view` |
| — | **Faraday's Take** | One overall position, then **three persona implications**: hyperscale procurement, institutional investors, competing equipment and cable vendors. Then basis, confidence, and the not-investment-advice line. | `take.position`, `take.personas[3]` |
| 07 | What to watch | Dated triggers after the cut-off; estimated dates marked. | `watch` |
| — | Sources and Method | Source table with tiers; Method block (counts, Derived/Estimate legend, ceiling rule). No production notes, font notes, sign-off notes or "draft" language. | `sources`, `derived` |

## Labelling rules

- **Reported**: a number exactly as the source gives it.
- **Derived**: Faraday arithmetic on reported numbers; the formula is shown next to it.
- **Estimate**: arithmetic plus an assumption (for example "margins fall at the rate they rose"); shown
  with "est." and the assumption is stated in the caption.
- **Company estimate**: the issuer's own forward estimate (for example fibers per GPU); tier follows the
  source that reports it.
- **Not sized**: shown as an empty, dashed cell with the missing inputs named. Never filled with a guess.

## Never on a published page

Draft or proof-of-concept banners; "placeholder" boxes; internal codes (`cmp_`, `FDY-C-`, Airtable ids,
IDF placement codes); database table names or "estate query"; font stand-in notes; sign-off or registry
instructions; "how this draft was built" production counts such as human inputs. G1 rejects these in the
spec (`scaffolding_in_body`, `internal_code_in_body`); the renderer must not add them.

## Renderer requirements (BL4-03, FDY-571)

1. Draw the cover punchline from `punchline`; hide the logo container entirely when `logo` is null.
2. Render `unit_economics.metrics` as a table with kind badges and `absorption` as the right-hand panel of
   the bridge figure; estimates are drawn dashed.
3. Group peers by `layer`, draw a dashed median per layer from organic-where-given growth, show organic
   ticks, and print revenue with its currency code.
4. Draw `signal_velocity` as weighted operating vs market lines; raw and "other" counts go in the table;
   the caption prints `method`.
5. Render `take.personas` as three cards in a fixed order: procurement, investors, vendors.
6. Draw `profit_pool` rows by layer; a row of kind `unsized` renders as a dashed empty cell with its note.
7. Keep: data tables, replay buttons, reduced-motion handling, print styles, source tiers.
8. Take figure wording from the spec (`figures[].labels`: layer headings, the architecture-shift name for
   `cpo_effect`, the bridge funding label and panel heads, the per-unit head) with company-neutral defaults
   when absent; never hard-code one company's or industry's wording (contract: `docs/bl4/render.md`).

## Change log

- **v2, 2 Dec 2026 (FDY-577).** Insight-led cover punchline; new Unit economics section and bridge figure;
  value-chain wallet and CPO figure; peers grouped by layer with organic medians and currency labels;
  signal velocity weighted by source tier and theme; Take split into three personas; scaffolding and the
  empty logo box removed. Corning content and arithmetic: `corning-content.md`.
- **v1, 1 Dec 2026.** Corning Optical draft (Myke), supplied to the repo 2 Dec (PR #60).
