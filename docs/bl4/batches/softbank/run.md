# BL4-10 run: SoftBank Group

- Company: SoftBank Group · `cmp_5e6b3e7c4ac796fe` · queue rank 31 · not an SEC filer (TSE: 9984); fiscal year ends 31 March. Sources are SoftBank's English IR materials, yen as printed.
- Start: 2026-12-03 04:39 CT · End: 2026-12-03 05:01 CT
- **Result: G1 PASS on attempt 1 (0 blockers). Albert 98 in round 1. Rendered; load.json written (no `bl4_briefs` insert, per the cloud brief).**

## Pack
`bl4_build_pack('cmp_5e6b3e7c4ac796fe')` → pack `cd08eb7b-4089-447b-a294-03fcb2baeb20`, status `ok`: fts 162 · raw 755 (web_news 715, regulatory 21, financial 12, permit_utility 5, social 1, academic 1) · linked 703 · own-domain 12 · primary 0 · distinct headlines 548 (535 current year).
Weighted velocity in SQL (`raw/velocity.sql` → `raw/velocity.json`): Jan–Nov 2026, 533 distinct headlines (14 tier 1.0, 434 tier 0.6, 85 tier 0.25); weighted 295.65 (operating 223.95, market 25.55, other 46.15). Method change vs HPE: "stake", "investor" and "valuation" removed from the market regex (SoftBank is an investment company, so those words are operating news); tier-1 hosts group.softbank, softbank.jp, arm.com, openai.com, sec.gov.

## Sources: 12 (12 VRF, 0 SRC)
- **S1–S5 SoftBank IR PDFs** (group.softbank), fetched via `abf_http_get` through the r.jina.ai PDF reader and stored in `public.artifacts` (crawler `bl4-issuer-release-ingest_v1.0`, auto_id `MANUAL-FDY-581`, source_key `issuer:softbank-group-ir`, VRF): investor briefing presentation (incl. finance, SVF and Arm sections), consolidated financial report H1 FY2026, Q2 FY2026 data sheet, Q2 earnings call Q&A, U.S. AI data center slide. Nine artifacts ingested in total (also the stand-alone finance and SVF decks and the Q1 finance deck/report, not cited; their content is in S1 or not needed). The Q1/Q2 earnings presentations came back empty from the reader (394 chars) and were not ingested.
- **S6–S11 peers**, verbatim texts reused read-only from other BL4-10 folders (blackstone S1/S9/S10, oracle S1, coreweave S1, broadcom S1): Blackstone, Equinix, Digital Realty, Oracle, CoreWeave, Broadcom.
- **S12** pack velocity computation.
- No SRC article used. "Stargate" appears in no SoftBank IR document fetched; the only pack items naming it are a capitalandcompute.net post stored as 0.4–0.7 KB snippets. The brief says the half-year materials do not use the name and describes the disclosed projects (Milam County, PORTS-Pike, Silver Bands 7, DigitalBridge).
- `raw/evidence_build.py` → `evidence.json`; `raw/spec_build.py` → `spec.json` (71 derived entries, incl. auto identity entries for every "¥N billion/million/trillion" or "$N billion/million" amount that a source prints only bare in a table; identity source order is S3/S2/S1 for millions and S1/S3/S2 otherwise, and only fires when no source prints the scaled form).

## Unit economics basis (as printed)
- AI Computing segment (Arm, Graphcore, Ampere) from the data sheet, ¥ millions: H1 net sales 275,780 → 373,595; segment income −46,955 → −322,050; incremental margin −281.2% (the report itself says segment income deteriorated ¥275.1 billion). Q2 vs Q1 the loss narrowed ¥79.6 billion.
- Capex-to-sales: purchase of PP&E and intangibles ¥2,117,609 million / net sales ¥4,235,037 million = 50.0% (12.7% a year earlier).
- Incremental return (estimate): (total gain on investments ¥1,725.8 billion − finance cost ¥790.7 billion) / rise in stand-alone interest-bearing debt ¥6,157.1 billion = ~15.2% for the half; ~−2.07% excluding the ¥1,062.8 billion Intel gain.
- LTV: 15.9% reported at end-September; ~20.2% estimated on the 9 November pro forma NAV ¥44.7 trillion with net debt held at ¥11.3 trillion (the call confirms current LTV is above 15.9%). Absorption scenarios move Arm (¥38.16 trillion) and OpenAI (21% of equity value) against ¥71.14 trillion equity value.
- Commitments kept separate from results: the $30.0 billion OpenAI follow-on is completed but recorded no gain (valuation unchanged since March 2026); Arm AGI CPU revenue "up to $2 billion" is labelled a ceiling.

## G1 attempts
1. 04:56 CT · **PASS** · 0 blockers · body 2,622 words · thesis 71 · punchline 31 · position 55 · 7 figures · 4 forward watch items · 71 derived entries.
Before attempt 1 the validator was run locally while building (it flagged a sign-convention formula, a missing "2.81" derived entry, a cite gap on ¥1,078.3 billion and $5.6 billion; all fixed honestly before the recorded attempt), and the fields G1 does not check (thesis, punchline, subtitle, title, headings, kickers, change_view, figure captions/methods, scenario names, metric formulas) were pre-checked with the validator's exported `extractNumbers` (scratch `softbank-precheck.mjs`): only two formula inputs (1,062.8 and 44.7) flagged, both present in S1 in scaled form (¥1,062.8B, ¥44.7T).

## Albert
- Round 1 (`albert-r1.json`): **98** (insight 24 · evidence 20 · structure 14 · actionability 15 · balance 10 · clarity 10 · figures 5). Input was the `albert-text.mjs` output (md5 1a68a18f…). Fixes were stylistic (transitions, ordering, a clarifying "of equity value"); none applied, so the spec stays exactly as scored and recorded.

## DB rows (all read back)
- **`briefing_reviews` `8c3815f4-64d3-4061-845b-b4710c01c612`:** G1-AUTO, bl4-g1, PASS, blockers `[]`, briefing `dd60b7b9-0af1-4063-a8af-f2eb329187e9`, v1, created 2026-12-03 11:00 UTC. That briefing row already existed (created 2026-11-06): status `planned`, tier **`deep`**, not standard (known issue P8). It is the only review on that briefing. `briefings.tier` not changed.
- **`bl4_company_queue`:** `g1_pass`, attempts 1, last_run 2026-12-03 11:00 UTC; note appended.
- **Logo:** no `bl4_logos` row → `spec.logo` null (LOGO PARKED).
- **load.json:** html md5 `a634d1e097c4792edbb13a7558d10bcf`, spec md5 `13a40025d4f1d0565ab64d7971e3aefe`.

## Findings worth noting
- Arm is 54% and OpenAI 21% of the ¥71.1 trillion equity value of holdings; stand-alone debt rose ¥6,157.1 billion in six months to ¥23,949.1 billion; Q2 financings $57B, much of it secured on Arm, Intel and OpenAI shares.
- Net loss ¥768.0 billion in H1 (Q2 −¥1,115,337 million); finance cost ¥790.7 billion; ¥597.2 billion power-equipment loss at Silver Bands 7.
- NAV ¥59.8 trillion (Sep) → ¥44.7 trillion pro forma (9 Nov), −25.3%; estimated LTV ~20.2% vs the 25% policy line.

## Rule and tooling problems
1. **P8 still live:** record-g1 attached a standard-tier PASS to an existing `deep` briefings row.
2. **Yen scale vs NUM_RE:** NUM_RE has no ¥ sign, so "¥4,235.0 billion" scales to 4.235e12 while SoftBank's tables print 4,235.0 in ¥ billions; every such figure needs an identity derived entry. The data sheet prints millions of yen, so the same figure appears at three scales across sources.
3. **Signed values in derived formulas:** extractNumbers drops the minus sign, so a negative derived value (e.g. −281.2%) must use a positive formula; a negative formula fails the check.
4. **Validator gap (unchanged):** thesis, punchline, kickers and change_view are not number-checked; covered by the pre-check script.
5. **Entity naming:** the call uses "SB Energy" while the reports use "Energy Global" and say Silver Bands 7 is separate from SB Energy; the brief keeps each name where its source uses it.

## Notion lines
- 2026-12-03 04:41 CT · SoftBank Group · companies · standard · PACK · PASS · Pack cd08eb7b ok: 548 distinct headlines, 755 raw artifacts, 703 linked, 12 own-domain items.
- 2026-12-03 04:56 CT · SoftBank Group · companies · standard · SPEC · PASS · Spec written from 12 VRF sources: five SoftBank IR documents (yen as printed), six peer releases and the pack.
- 2026-12-03 05:00 CT · SoftBank Group · companies · standard · G1-AUTO · PASS · Passed on attempt 1 with 0 blockers; 2,622 body words, 7 figures, Albert 98 in round 1; review 8c3815f4.
- 2026-12-03 05:00 CT · SoftBank Group · companies · standard · LOGO · PARKED · No bl4_logos row for SoftBank Group, so the cover renders without a logo.
- 2026-12-03 05:00 CT · SoftBank Group · companies · standard · RENDER · PASS · briefing.html rendered (167,751 bytes, 7 figures); load.json written for the orchestrator.
