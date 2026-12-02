# Corning Optical — revised content (FDY-577)

Drafted 2026-12-02 for the eight critiques. This is the single source for the revised Corning template
(`corning-optical.index.html`) and the G1 fixture (`src/tests/fixtures/bl4/corning.spec.json`).
Every number is either reported (source id given) or derived from reported numbers with its formula.
Anything that is a judgement on top of the arithmetic is labelled **estimate**. No number here comes
from outside the source report (the 1 December template and its sources S1–S22), except S23 (below),
a secondary report of Corning's own investor-call statements found in Faraday's record.

## 1. Cover (critique 1)

- Title: **Corning Optical: the fiber is spoken for**
- Punchline (cover line, replaces the descriptive subtitle):
  **Five buyers have locked in supply, one to 2032, and are helping pay for the plants. US fiber is allocated
  through at least 2028; what investors now price is whether tenfold capacity earns its cost.**
- Logo: none on the cover unless a verified data-URI logo exists. No placeholder box.

## 2. Unit economics and capital intensity bridge (critique 3) — new section 03

Inputs (all S1–S3 except where noted; $ millions):

| Input | Value | Source |
|---|---|---|
| Optical sales Q3 2025 / Q3 2026 | 1,652 / 2,379 | S1 |
| Optical net income Q3 2025 / Q3 2026 | 295 / 532 | S1 |
| Optical sales 9M 2025 (Q1–Q3) | 4,573 = 1,355 + 1,566 + 1,652 | S1–S3 |
| Optical sales 9M 2026 (Q1–Q3) | 6,297 = 1,846 + 2,072 + 2,379 | S1–S3 |
| Optical net income 9M 2025 / 9M 2026 | 743 = 201 + 247 + 295 / 1,357 = 387 + 438 + 532 | S1–S3 |
| Company capex Q3 2026 / 9M 2026 | 545 / 1,299 | S1 |
| Company core sales Q3 2026 | 5,080 | S1 |
| Customer deposits and government incentives inflow, 9M | 639 | S1 |
| NVIDIA warrant proceeds | 500 | S1, S6 |
| At-the-market equity programme | up to 2,000 | S11 |

Derived metrics:

| Metric | Value | Formula | Kind |
|---|---|---|---|
| Incremental net income margin, Q3 YoY | 32.6% | (532 − 295) ÷ (2,379 − 1,652) = 237 ÷ 727 | derived |
| Incremental net income margin, 9M YoY | 35.6% | (1,357 − 743) ÷ (6,297 − 4,573) = 614 ÷ 1,724 | derived |
| Capex to core sales, company, Q3 | 10.7% | 545 ÷ 5,080 | derived |
| Capex to Optical sales, 9M, ceiling | 20.6% | 1,299 ÷ 6,297 (all company capex charged to Optical; the true share is not disclosed) | derived (ceiling) |
| Capex matched by customer and partner cash, 9M | 87.7% | (639 + 500) ÷ 1,299 = 1,139 ÷ 1,299 | derived; the 639 line also includes government incentives |
| Incremental return on capital, gross (9M basis) | ~47% | Δ9M net income 614 ÷ 9M capex 1,299 | **estimate** |
| Incremental return on capital, net of customer deposits (9M basis) | ~93% | 614 ÷ (1,299 − 639 = 660) | **estimate** |

Why the ROIC figures are estimates, not facts: the numerator is segment net income after Corning's
allocations; the denominator is company-wide capex (not split by segment); and most 2026 capex is for
plants that are not producing yet, so today's incremental return is earned largely on existing capacity.
The real test is the capex for the three NVIDIA-linked plants, whose size and start dates are undisclosed.
No cost of capital is in the source, so the briefing does not claim accretion; it states the hurdle the
next disclosures must clear.

Fixed-cost absorption risk (estimates; assumes the decremental margin equals the 9M incremental margin of
35.6% — margins fall at the rate they rose):

| Scenario vs Q3 2026 run rate (sales 2,379, NI 532) | Sales | Net income | Margin |
|---|---|---|---|
| Q3 2026 actual | 2,379 | 532 | 22.4% |
| Hyperscaler draws lag: sales −10% | 2,141 | 447 | 20.9% (est.) |
| Draws well below "up to" ceilings: sales −25% | 1,784 | 320 | 17.9% (est.) |

Arithmetic: −10% → ΔS = −237.9, ΔNI = −237.9 × 614 ÷ 1,724 = −84.7 → 447.3 ÷ 2,141.1 = 20.9%.
−25% → ΔS = −594.75, ΔNI = −594.75 × 614 ÷ 1,724 = −211.8 → 320.2 ÷ 1,784.25 = 17.9%. Both stay above the 14.8% of Q1 2025, but
new plants add fixed cost that these scenarios do not include, so the downside is understated (stated).

Section verdict (text): So far the expansion is largely customer-funded and the incremental business is
far more profitable than the base, which is what a value-accretive build looks like. The proof is still
to come: none of the three new plants has a start date, the $2 billion share programme would fund the
gap if customer money slows, and a 25% shortfall in draws would take segment margin back to about 17.9%
(estimate) before the new plants' fixed costs.

## 3. Peers, grouped and normalised (critique 4)

Layers: **Passive layer** (fiber, cable, connectivity): Corning, Fujikura, Prysmian, Amphenol
Communications Solutions. **Active / system layer** (transceivers, lasers, optical systems): Lumentum,
Coherent Datacenter and Communications, Ciena.

Normalisation: growth is compared in each company's reporting currency (a ratio, so currency-neutral
for translation; Fujikura ¥ and Prysmian € are not converted, and no FX rate is in the source). Where the
company gives organic growth it replaces reported growth in the layer median (Amphenol 51% organic
against 99% reported; Prysmian 17.3% organic against 21.5% reported). Revenue stays in reporting
currency and is not ranked.

| Layer | Median growth (organic where given) | Members |
|---|---|---|
| Passive | 47.5% — median of 17.3, 44, 51, 83.9 | Prysmian 17.3 (org.), Corning 44, Amphenol 51 (org.), Fujikura 83.9 |
| Active / system | 79% — median of 37, 79, 136.5 | Ciena 37, Coherent 79, Lumentum 136.5 |

Read: Corning grows about in line with the passive layer (44% against a 47.5% median, −3.5 points) and,
as expected, slower than the active layer, where the transceiver and laser cycle is steeper. Margins are
not comparable from the source (only Corning's segment margin is reported here); the figure says so.

## 4. Value chain with content per GPU and the CPO effect (critique 5)

S23 (new, SRC): Converge Digest, "Corning CEO Outlines CPO and NPO for Scale-Up, Scale-Out AI",
29 Jul 2026 (Faraday artifact), reporting Corning's Q2 2026 investor call:
https://convergedigest.com/corning-ceo-outlines-cpo-and-npo-for-scale-up-scale-out-ai/

Facts from S23 (Corning's own estimates, so tier SRC and labelled company estimate):
- Per GPU today, with copper scale-up: about **16 fibers** (scale-out only).
- Theoretical fully optical GPU: **144 fibers scale-up + 16 scale-out = 160 fibers**, ten times today.
- Corning estimates optical content per GPU rising **1.3× to 1.5× by 2028**.
- Clusters above about **130,000 accelerators** may need a third switching layer, adding about **50%**
  optical content in very large clusters.
- Corning sizes its Photonics market-access platform at **$10 billion of revenue by 2030** (company
  estimate). CPO and near-package optics appear first in scale-out; optical scale-up is the larger
  long-term content opportunity.

Revenue pools in the named peer set, latest quarter (reported; USD reporters only; not a market size):

| Layer | Company | Quarter revenue | Margin in source |
|---|---|---|---|
| Passive | Corning Optical Communications | $2.38B | 22.4% net income margin |
| Passive | Amphenol Communications Solutions (broader segment) | $6.58B | not in source |
| Active / system | Coherent Datacenter and Communications | $1.95B | not in source |
| Active / system | Ciena (whole company) | $1.67B | not in source |
| Active / system | Lumentum (whole company) | $1.26B | not in source |

Corning's own profit pool, last four quarters: net income 1,662 = 305 + 387 + 438 + 532 on sales 7,998
(derived, S1–S3).

Dollar content per MW: **not sized.** It needs two inputs no source discloses: fiber links (or dollars)
per MW and GPUs per MW. The figure shows the method and leaves the cell empty rather than invent it.

CPO effect (text): co-packaged optics moves the transceiver off the faceplate and into the switch
package. That shrinks the pluggable-transceiver pool, which Corning does not sell, and concentrates the
active wallet with switch and package makers. Corning's exposure runs the other way: its fiber count
rises with optical links, from 16 toward as many as 160 per GPU if scale-up goes optical (company
estimate, S23). The risk is mix, not displacement: part of the passive dollar moves inside the package,
which is why the Photonics platform and the OCP demonstration matter.

## 5. Weighted signal velocity (critique 6)

Source: BL4 evidence pack 8ee4d2e2-f7ff-4f19-8831-73e792c13591 (built 2026-12-02 07:33 CT), distinct
headlines Jan–Nov 2026: 261 in total.

Method (published in the figure): each distinct headline is weighted by source tier — issuer or partner
release or filing 1.0; named trade or business publisher 0.6; aggregator or stock-commentary site 0.25 —
and classed by theme from its headline: operating (contracts, capacity, results), market commentary
(share price, ratings, offering), other. The chart plots tier-weighted operating signal against
tier-weighted market commentary; raw counts stay in the data table.

| Month | Raw | Weighted total | Operating | Market | Other |
|---|---|---|---|---|---|
| Jan | 16 | 4.35 | 4.10 | 0.00 | 0.25 |
| Feb | 8 | 3.05 | 1.10 | 0.50 | 1.45 |
| Mar | 22 | 7.70 | 1.75 | 1.25 | 4.70 |
| Apr | 6 | 2.20 | 0.75 | 0.00 | 1.45 |
| May | 23 | 13.60 | 11.10 | 0.25 | 2.25 |
| Jun | 28 | 7.70 | 4.25 | 1.00 | 2.45 |
| Jul | 31 | 14.40 | 4.85 | 0.75 | 8.80 |
| Aug | 32 | 13.60 | 4.75 | 2.95 | 5.90 |
| Sep | 50 | 21.95 | 11.65 | 1.00 | 9.30 |
| Oct | 33 | 16.35 | 7.50 | 0.50 | 8.35 |
| Nov | 12 | 4.80 | 0.50 | 1.85 | 2.45 |

Read: operating signal peaked in May (NVIDIA) and September (Verizon, AT&T); in November market
commentary outweighed operating news almost four to one (1.85 against 0.50), the only month it did. That
is the split the briefing argues: the share price moved on sentiment while the operating record was
quiet. Caveat kept: the week of 2 November holds a single item, a possible ingestion gap.

## 6. Faraday's Take by persona (critique 7)

Overall position: Treat US-made fiber and connectivity as allocated through at least 2028;
read November's fall as a verdict on AI sentiment, not on the order book. Confidence: moderate.

- **Hyperscale procurement.** Assume allocation, not spot supply, through at least 2028: five named
  buyers hold long-term agreements, Verizon's run to 2032, and none of the three new plants has a start
  date. Buyers without an agreement should expect longer lead times and should price in the cost-sharing
  model, since the $639 million of deposits and incentives shows that customers are paying for capacity
  up front.
- **Institutional investors.** The demand case is contracted; the debate is returns and dilution. The
  incremental business earns a 32.6–35.6% net margin and nine-month 2026 capex was largely matched by customer and
  partner cash, which is what an accretive build looks like. Watch the $2 billion share programme, the
  "up to" ceilings with no published minimums, and fixed-cost absorption: a 25% shortfall in draws would
  take segment margin to about 17.9% (estimate).
- **Competing equipment and cable vendors.** Corning's allocation is the opening. Its growth runs with
  the passive layer (44% against a 47.5% median), so Fujikura, Prysmian and Amphenol compete for the
  demand Corning cannot ship before its plants open, chiefly buyers outside the long-term agreements. For
  active-optics vendors, co-packaged optics moves the transceiver into the switch package, and Corning is
  moving toward that boundary with its Photonics platform.

## 7. Scaffolding removed (critique 8)

Removed: "DRAFT v0.2 · proof of concept" banner; "IDF placement D1" kicker; "1 Faraday estate query"
byline; "Faraday estate: public.artifacts…" source title (now "Faraday proprietary signal record");
the Tiempos/Söhne stand-in note; the empty logo box and its placeholder text; "How this draft was built"
(now "Method"), "4 human inputs"; the footer line "Draft produced to illustrate the proposed briefing
engine".
