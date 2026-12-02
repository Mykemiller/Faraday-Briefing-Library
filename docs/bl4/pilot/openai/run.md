# BL4-05 pilot run: OpenAI

- Company: OpenAI · queue rank 5 · private (no SEC CIK; qualifies by newsroom https://openai.com/news/company-announcements/)
- Start: 2026-12-02 14:11 CT · End: 2026-12-02 14:22 CT (about 11 minutes)
- Result: **G1 FAIL on attempt 1, parked.** Only blocker: `unit_economics_missing` (no `capex_to_sales`, no `incremental_roic`).
  Not rendered, no `bl4_briefs` row (the brief renders on PASS only).

## Pack
`bl4_build_pack` returned `status: ok`, pack `cac9118f-32cb-4244-99ac-c88c772ba82c` (built 20:11 UTC).
Counts: 3,648 distinct headlines (3,597 in 2026), 5,184 raw artifacts, 4,658 linked, **299 own-domain items**, 0 primary
documents (`primary: []`; OpenAI files nothing with the SEC). The pack passes the thin test only through its own-domain items.
The full pack is 2.3 MB, too large to bring through the connector, so `pack.json` keeps every top-level key except the item
list, plus the weighted velocity table aggregated in SQL from the stored items (method in `pack.json`). Velocity Jan–Nov:
3,570 headlines, 2,173.5 weighted (operating 1,119.45, market 112.2, other 941.85); December (27) excluded.

## Sources
24 sources: 15 VRF, 9 SRC. All fetched with `scripts/bl4/fetch-doc.mjs` (plain; nothing was bot-walled). Raw text in `raw/`;
`evidence.json` is built by `work/build_evidence.py` as verbatim slices after entity decoding and whitespace collapse.
- VRF, OpenAI's own posts (4): ads format/weekly reach, Project Camellia (3.2 GW Georgia Power), Jalapeño with Broadcom, AWS.
- VRF, counterparty filings (5): Microsoft 10-Q related-party note ($10.0bn revenue from OpenAI, receivables, 24% stake),
  NVIDIA 8-K + CFO commentary + release (PORTS-Pike 4.25 GW, guarantee up to $105bn), Cerebras Q1 release (750 MW, >$20bn).
- VRF, peers (5): Oracle, CoreWeave, Nebius, Alphabet, Amazon releases. VRF, the evidence pack (1).
- SRC (9): TechCrunch ×4, SiliconANGLE ×3, Tom's Hardware (citing FT/Bloomberg/CNBC) for every OpenAI financial figure:
  Q1–Q3 revenue ($5.7bn, $6.7bn, $10bn), adjusted operating margin (-150% Q2, -109% Q3), run rate (~$50bn net vs $68bn gross),
  the 2026–2030 projection ($856bn compute spend, $840bn revenue, -$278bn FCF), funding rounds ($122bn March; $11bn of ~$20bn now).

## G1
| Attempt | Time | Result | Blockers |
|---|---|---|---|
| 1 | 14:20 CT | FAIL | `unit_economics_missing`: metrics lack `capex_to_sales`, `incremental_roic` |

Body 2,284 words; thesis 69; punchline 30; take position 46; 5 forward watch items; 7 figures (agreements timeline,
financials, unit economics bridge, where they play, profit pool, peers, signal velocity); 23 derived entries.
No second attempt: the only blocker cannot be fixed without inventing a capital-spending or invested-capital figure, and
re-running an unchanged spec would only inflate the attempt count. Every other rule passed on the first run.

What the unit economics block does hold (all honest):
- `incremental_margin` -25.8% (derived): change in adjusted operating loss over change in revenue, Q2→Q3, from the
  press-reported margins (losses ≈ $10.05bn and $10.9bn). Same-period basis, but press-sourced and "adjusted".
- `other` 101.9% (estimate): projected compute-and-infrastructure spend / projected revenue, 2026–2030 cumulative (856/840).
  Deliberately **not** keyed `capex_to_sales`: it includes leased capacity and cloud purchases, so calling it capex would be false.
- `customer_funding`: NVIDIA lease guarantees, up to $105bn (reported, a ceiling). `other`: $122bn March equity.
- Two absorption scenarios (revenue -10% / +25%, adjusted cost base ≈ $20.9bn held flat), both estimates.
- The verdict says plainly that value accretion cannot be judged and why.

## DB rows written
- `briefing_reviews` **248d8268-de5c-4a7b-b36e-0bdf8ee12a08** (G1-AUTO, bl4-g1, FAIL, blockers as above), read back.
  It attached to the **existing** OpenAI `briefings` row **0e1edc01-7e1f-49ee-b76d-200939fa62e4** (status planned,
  **tier `deep`**, version 1). No new briefings row was created.
- `bl4_company_queue`: status `g1_fail`, attempts 1, last_run 20:21 UTC, note appended (blocker code + "parked").
- No `bl4_briefs` row, no render (FAIL). `bl4_logos` not checked (render step not reached).
- Notion: three lines appended to page 41389a0c… (PACK PASS, SPEC PASS, G1-AUTO PARKED).

## Rule finding: what a private-company path should look like
1. **`unit_economics_missing` assumes audited segment accounts.** For a private, asset-light buyer the three required keys
   are not all knowable: OpenAI reports no capex (its capacity is leased or bought as cloud), no invested capital, no cash
   flow statement and no cost of capital. Only `incremental_margin` can be derived, and only from press-reported margins.
   The rule can be satisfied today only by mislabelling a proxy (e.g. projected compute spend as "capex") or by writing a
   "not computable" string under the required key; both would pass G1 and both would be dishonest. The rule should not
   reward either.
2. **Proposed private-company variant** (needs Myke's line in the Notion log before the 7 Dec freeze):
   - Allow a metric `kind: "not_disclosed"` (or a `disclosure: "private"` flag on the spec) that satisfies the key
     presence check only when the value is empty, the label names the missing input, and the verdict states no accretion claim.
   - Require instead, for private companies: (a) a revenue-quality line (net vs gross run rate, basis named), (b) a
     cash-burn or funding-runway line from a named source, (c) a counterparty-exposure line (guarantees, receivables,
     backlogs that depend on the company) from counterparty filings, and (d) the absorption table as now.
   - Keep VRF meaning issuer-or-counterparty filing; for a private company the counterparties' 10-Q/8-K notes are the
     only audited data and should be the preferred VRF tier.
3. **Optical layer vocabulary again.** Peers must be `passive`/`active_system` and the profit pool needs a `passive` row and a
   `cpo_effect`. I mapped passive = capacity suppliers that lease compute to OpenAI (Oracle OCI, CoreWeave, Nebius, AWS),
   active/system = model and platform providers (OpenAI, Anthropic, Google Cloud), compute = chips, and used `cpo_effect`
   for the custom-inference-silicon shift (Jalapeño, Cerebras), stated in captions. Peer growth bases also differ
   (OpenAI run rate, Anthropic quarterly revenue, others segment revenue); the note fields say so.
4. **`financials` needs six quarters** by template, but only three OpenAI quarters are public, and only two with a margin;
   Q1 net_income is null. The row contract does not say whether null is allowed.
5. **`net_income` field name** forces "net income" wording on what is here an adjusted operating result (figure caption and
   absorption scenario names say so).
6. **record-g1 attaches to a `deep` briefing** when one exists (same as NVIDIA): a standard-tier FAIL is now logged against
   a deep-tier row.
7. **Unit mismatch** again: CoreWeave's table gives "$ 3,661" (in millions) so "$3,661 million" needed a no-op derived entry.
8. I did not run `validateSpec` before attempt 1; I did check the number regex in the validator source to write formulas
   that evaluate to unsigned values (G1 drops minus signs, so a loss formula must be written as a positive amount).
