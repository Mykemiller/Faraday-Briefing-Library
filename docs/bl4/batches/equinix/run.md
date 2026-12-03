# BL4-10 run: Equinix

- Company: Equinix · queue rank 19 · SEC CIK 1101239 · public (Nasdaq: EQIX)
- Start: 2026-12-02 23:13 CT · End: 2026-12-02 23:36 CT (about 23 minutes)
- **Result: G1 PASS on attempt 2. Albert scored 89 in round 1. Rendered; load.json written (no `bl4_briefs` insert, per the cloud brief).**

## Pack
`bl4_build_pack` returned pack `171ba5dd-550e-4f15-81b6-a0751baad653`, status `ok`, window 2025-12-03 to 2026-12-03.
- Counts: 907 distinct headlines (899 in the current year), 1,795 raw artifacts, 1,682 linked, 92 own-domain items, 12 primary documents.
- `pack.json` was not saved locally (about 622 KB). Read it from the `bl4_evidence_packs` row instead (md5 `0c689e6de3e34a43fd69aeee14cb3a91`).
- Weighted velocity was computed in SQL (`raw/velocity.sql` → `raw/velocity.json`). January to November: 801 headlines, of which 145 at tier 1.0, 500 at 0.6 and 156 at 0.25. My distinct-headline key (month + lower-cased title) gives slightly different monthly raw counts from the pack's own velocity array; the method is in the `_note`.

## Sources: 15 (11 VRF, 4 SRC)
- **VRF, Equinix (S1–S5):** results releases (8-K exhibit 99.1) for Q3 2026, Q2 2026, Q1 2026 and Q4/FY 2025, plus the Q3 2026 10-Q (eight verbatim passages).
- **VRF, peer releases (S6–S10):** American Tower, Digital Realty, Iron Mountain, Applied Digital, CoreWeave.
- **VRF, pack (S11):** counts only.
- **SRC (S12–S15):** W.Media (twice), Frontier Enterprise and POWER Magazine; verbatim `artifacts.raw_content`.
- All sec.gov documents were fetched through the database (`artifact_body_sec_http_get`); HTML stripped with SQL regex; entities decoded with Python `html.unescape`. `raw/evidence_build.py` builds `evidence.json`; `raw/spec_build.py` writes `spec.json`.

## G1 attempts
1. 23:31 CT · **FAIL** · 3 codes:
   - `number_mismatch`: the 53.2% derived formula mixed billions and millions, and the 28.1% inputs were bare numbers that the 10-Q prints as "$ 129 million".
   - `estimate_unlabeled`: the American Tower outlook row was `company_estimate` without "est.".
2. 23:32 CT · **PASS** · 0 blockers · body 2,297 words · thesis 84 · punchline 37 · position 51 · 7 figures · 4 forward watch items · 50 derived entries.

## Albert
- Round 1 (`albert-r1.json`): **89** (insight 20 · evidence 16 · structure 15 · actionability 15 · balance 10 · clarity 8 · figures 5). No further rounds needed. Albert's minor fixes (punchline aimed at procurement, a rationale for "moderate" confidence, one tightened sentence) were not applied, so the spec stays exactly as scored.
- Deviation: the user message was the `albert-text.mjs` output with figure rows condensed to one line per figure (same values); the narrative text was verbatim.

## DB rows (all read back)
- **`briefing_reviews` `19d35c12-ff98-4998-a800-e1aa95b3e32e`:** G1-AUTO, bl4-g1, PASS, blockers `[]`, briefing `d3eec7e5-d8d2-472a-a215-7cff3f983e95`, v1. That briefing row already existed: status `planned`, tier **`deep`**, not standard (proposal P8 still live). It is the only review on that briefing.
- **`bl4_company_queue`:** `g1_pass`, attempts 2, last_run 2026-12-03 05:34 UTC; note appended.
- **Logo:** `bl4_logos` has no row → `spec.logo` null (LOGO PARKED).
- **load.json:** html md5 `ab2ef28edb890da49d7b0cc87a395640`, spec md5 `0006ae8505df78efc6663532df2f7015`.

## Findings worth noting
- Capital spending was 57.5% of revenue over nine months (42.3% a year earlier). 2026 capital guidance went from $3.655–4.155 billion (February) to $5–6 billion. The 2027–2029 outlook is $5,000–7,000 million a year, excluding xScale and real estate.
- The increment is very profitable (49.4% incremental operating margin), but the nine-month pre-tax return on capital spending is about 9.5% (estimate), against the 26% cash-on-cash return the company reports on stabilized assets. Nine-month free cash flow was −$801 million, and $5,399 million of senior notes were raised.
- xScale is partner-funded: Equinix holds 20% of each JV. Hampton sold to AMER 3 for $459 million, of which only $129 million was cash.
- Q2 and Q3 earnings carry one-time JV fees (xScale fees in Q2, the atNorth fee in Q3); recurring revenue (+10.2%) is the clean series.

## Rule and tooling problems
1. **Postgres regex greediness trap.** In a Postgres ARE, `<script[^>]*>.*?</script>` makes `.*?` greedy, because the first quantifier fixes greediness for the whole pattern. Applied to the release, it erased the whole document (47 chars left). Use `(?is)<script.*?</script>`.
2. **P8 is still live.** record-g1 attached a standard-tier PASS to the existing `deep` briefings row.
3. **Units (P3).** 16 identity `derived` entries ("$X million" = X), because the release tables print bare millions. The 10-Q prints "$ 129 million" with a space, which the extractor scales; bare derived inputs then fail.
4. **Year-range trap.** "2027-2029" would be read as an ISO month ("2027-20") and leave a stray "29", so the text says "2027 to 2029".
5. **Validator gap.** `checkNumbers` does not cover thesis, punchline, kickers or change_view text. They were kept accurate by hand.
