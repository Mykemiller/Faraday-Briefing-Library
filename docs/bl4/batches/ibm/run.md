# BL4-10 run: IBM

- Company: IBM · queue rank 24 · SEC CIK 51143 · public (NYSE: IBM)
- Start: 2026-12-02 23:41 CT · End: 2026-12-03 00:03 CT (about 23 minutes of wall time after the context break; the session began earlier with source fetching)
- **Result: G1 PASS on attempt 3. Albert scored 97 in round 1. Rendered; load.json written (no `bl4_briefs` insert, per the cloud brief).**

## Pack
`bl4_build_pack('cmp_e757fd4fedc4fe82')` returned pack `3aeda45f-8602-4876-b9bc-3dfa479520ac`, status `ok`, window 2025-12-03 to 2026-12-03.
- Counts: fts 910 · raw 916 (web_news 881, regulatory 25, social 8, academic 1, financial 1) · linked 664 · own-domain 0 · primary 12 · distinct headlines 724 (682 in the current year).
- `pack.json` was not saved locally; read it from the `bl4_evidence_packs` row.
- Weighted velocity was computed in SQL (`raw/velocity.sql` → `raw/velocity.json`). January to November: 673 distinct headlines, of which 79 at tier 1.0, 566 at 0.6 and 28 at 0.25. Issuer hosts: ibm.com and redhat.com.

## Sources: 13 (12 VRF, 1 SRC)
- **VRF, IBM (S1–S5):** 8-K exhibit 99.1 results releases for Q3 2026, Q2 2026, Q1 2026 and Q4/FY 2025, plus passages from the Q3 2026 10-Q (RPO, Confluent purchase price, Consulting signings and backlog, Infrastructure detail).
- **VRF, peers (S6–S11):** Dell Q3 FY27, HPE Q3 FY26, NetApp Q2 FY27, Everpure Q3 FY27 (leading portions); Oracle Q1 FY27 and Microsoft FY27 Q1 reuse the verbatim excerpts the oracle batch fetched on 2026-12-02 (stated in `_note`).
- **VRF, pack (S12):** computed velocity table and counts.
- **SRC (S13):** DatacenterDynamics, 22 October 2026 (executive quotes on z17, the Q2 capex shift, the mainframe and sovereign AI).
- sec.gov documents fetched through `artifact_body_sec_http_get`; HTML stripped with SQL regex; entities decoded with Python `html.unescape`. `raw/evidence_build.py` builds `evidence.json`; `raw/spec_build.py` writes `spec.json` (including auto-generated identity `derived` entries for every "$N million" written in the text).

## G1 attempts
1. 23:59 CT · **FAIL** · 4 × `number_mismatch`: three derived values rounded beyond the 1% tolerance (2.2% for 2.23%, 2.7% for 2.67%, 1.9 times for 1.93 times), and one identity entry for "$500 million" whose bare input "500" is not in S2 (S2 prints "$500 million" directly, so no identity was needed).
2. 23:59 CT · **FAIL** · 3 × `number_mismatch`: "$3,707 million" in paragraphs and figures citing S1–S4 (the scaled form appears only in S5, so the auto-identity step skipped it).
3. 23:59 CT · **PASS** · 0 blockers · body 2,363 words · thesis 83 · punchline 39 · position 44 · 7 figures · 4 forward watch items · 89 derived entries.

After attempt 3, one market-dynamics kicker was reworded without changing any number ("stayed under 5% of the weight" → "made up under 5% of the total weight", because July alone reached 12.7%); the validator was re-run and still PASSes, and that is the spec Albert scored and record-g1 recorded.

## Albert
- Round 1 (`albert-r1.json`): **97** (insight 24 · evidence 19 · structure 15 · actionability 15 · balance 10 · clarity 9 · figures 5). Input was the verbatim `albert-text.mjs` output (31,584 chars). No further rounds needed.
- Albert's one fix (say that $11,364 million is the nine-month cash outflow for acquisitions while $11,602 million is Confluent's total purchase price) was not applied, so the spec stays exactly as scored. The text already follows the 10-Q wording ("invested $11,364 million in acquisitions").

## DB rows (all read back)
- **`briefing_reviews` `dea4a529-ae90-4e9e-b721-7ba87d59d31a`:** G1-AUTO, bl4-g1, PASS, blockers `[]`, briefing `7800dd07-dc7e-47e8-8066-829a1698498c`, v1, created 2026-12-03 06:02 UTC. That briefing row already existed: status `planned`, tier **`profile`**, not standard (proposal P8 still live). It is the only review on that briefing.
- **`bl4_company_queue`:** `g1_pass`, attempts 3, last_run 2026-12-03 06:02 UTC; note appended.
- **Logo:** `bl4_logos` has no row → `spec.logo` null (LOGO PARKED).
- **load.json:** html md5 `4d3ac12e8c7689bfc4cf23cce82c8fa3`, spec md5 `751b736b8524944fac576f06a8fabd88`.

## Findings worth noting
- IBM is capital-light: net capital expenditure was 2.4% of nine-month revenue, and payments for plant were 0.48 times depreciation. The big outlay is acquisitions ($11,364 million in nine months, Confluent $11,602 million).
- Infrastructure grew 4.2% in Q3 after a 7.4% fall in Q2, against 198% for Dell's infrastructure group. Krishna attributed Q2 to clients shifting capex to AI servers, storage and memory. IBM Z swung from +67% to −42%; Distributed Infrastructure (Power and Storage) accelerated to +31% to +37%.
- Infrastructure incremental margin 48.0% (Q3) and decremental 42.3% (Q2). Software supplied 94.0% of the Q3 rise in segment profit.
- RPO approximately $69 billion, about a tenth of Oracle's $664 billion or Microsoft's $677 billion.

## Rule and tooling problems
1. **`rb_fetch_text` returned an empty body for datacenterdynamics.com.** `extensions.http_get` from Postgres (with `CURLOPT_TIMEOUT` raised) worked. The large MCP result was spilled to a tool-results file and parsed with Python, so the page text never passed through the context.
2. **P8 is still live.** record-g1 attached a standard-tier PASS to the existing `profile` briefings row.
3. **Units (P3).** 37 identity `derived` entries ("$X million" = X), because the release tables print bare millions. An identity is wrong when the source already prints the scaled form ("$500 million"), and a scaled form in one source does not cover paragraphs that cite another (the $3,707 million case). Both cost a G1 attempt.
4. **The 1% tolerance bites on short roundings.** 2.23% written as "2.2%" is 1.4% off and fails; write two decimals for small percentages.
5. **Validator gap.** `checkNumbers` does not cover thesis, punchline, kickers or change_view. They were checked by hand.
6. **DCD misreports one figure** (gross profit margin "up 0.5 percentage points"; IBM's release says down 50 basis points). That figure is not used.

## Notion lines
- 2026-12-02 23:41 CT · IBM · companies · standard · PACK · PASS · Pack 3aeda45f ok: 724 distinct headlines, 916 raw artifacts, 664 linked, 12 primary documents, no own-domain items.
- 2026-12-02 23:59 CT · IBM · companies · standard · SPEC · PASS · Spec written from 13 sources (12 VRF, 1 SRC): four IBM results releases, the Q3 10-Q, six peer releases, the pack and DatacenterDynamics.
- 2026-12-02 23:59 CT · IBM · companies · standard · G1-AUTO · PASS · Passed on attempt 3 after number_mismatch fixes; 2,363 body words, 7 figures, Albert 97 in round 1; review dea4a529.
- 2026-12-03 00:02 CT · IBM · companies · standard · LOGO · PARKED · No bl4_logos row for IBM, so the cover renders without a logo.
- 2026-12-03 00:02 CT · IBM · companies · standard · RENDER · PASS · briefing.html rendered (172,703 bytes, 7 figures); load.json written for the orchestrator.
