# BL4-10 run: Hewlett Packard Enterprise

- Company: Hewlett Packard Enterprise · `cmp_852f8601626f44eb` · queue rank 30 · SEC CIK 1645590 · public (NYSE: HPE) · fiscal year ends 31 October
- Start: 2026-12-03 04:16 CT · End: 2026-12-03 04:38 CT (about 22 minutes)
- **Result: G1 PASS on attempt 1. Albert scored 95 in round 1. Rendered; load.json written (no `bl4_briefs` insert, per the cloud brief).**

## Pack
`bl4_build_pack('cmp_852f8601626f44eb')` returned pack `aeb52329-e957-4cab-b15a-2fd0085d93dd`, status `ok`.
- Counts: fts 194 · raw 675 (web_news 667, sec_filing 5, social 3) · linked 623 · own-domain 1 · primary 12 · distinct headlines 542 (529 in the current year).
- `pack.json` was not saved locally; read it from the `bl4_evidence_packs` row.
- Weighted velocity was computed in SQL (`raw/velocity.sql` → `raw/velocity.json`). January to November: 507 distinct headlines, of which 13 at tier 1.0, 390 at 0.6 and 104 at 0.25.

## Sources: 14 (11 VRF, 3 SRC)
- **VRF, HPE (S1–S6):** 8-K exhibit 99.1 results releases for Q4, Q3, Q2 and Q1 of fiscal 2026; passages from the Q3 fiscal 2026 10-Q (supply constraints, inventory drivers, legacy-priced contracts, segment MD&A, working-capital metrics); the 30 September 2026 Networking Investor Day exhibit 99.1.
- **VRF, peers (S7–S10):** Dell Q3 FY27 (the verbatim text the IBM run fetched on 2026-12-03, stated in `_note`), Cisco Q1 FY27, Arista Q3 2026, Supermicro Q1 FY27.
- **VRF, pack (S11):** computed velocity table and counts.
- **SRC (S12–S14):** Converge Digest on the Q4 results and on the investor day; SiliconANGLE on the share-price reaction. `rb_fetch_text` returned empty bodies for both hosts, so the stored `public.artifacts.raw_content` copies were used verbatim (stated in `_note`).
- sec.gov documents fetched through `artifact_body_sec_http_get`; HTML stripped with SQL regex; entities decoded with Python `html.unescape`. `raw/evidence_build.py` builds `evidence.json`; `raw/spec_build.py` writes `spec.json` (91 derived entries, including auto-generated identity entries for every "$N million" in the text, drawn from a source that prints N bare).
- The IBM folder's `raw/peer-hpe-q3-fy26.txt` was used only as a pointer; every HPE figure here is cited to HPE's own filing.

## Unit economics basis (as printed)
HPE no longer reports Server, Hybrid Cloud and Financial Services as separate segments: since Q1 fiscal 2026 they are merged into **Cloud & AI** (recast retrospectively). Segment profit is the filing's "Earnings Before Taxes". Server and Storage revenue are product lines inside Cloud & AI; there is no separate Hybrid Cloud figure to quote, so the brief uses Cloud & AI and Networking segment numbers exactly as printed.

## G1 attempts
1. 04:34 CT · **PASS** · 0 blockers · body 2,514 words · thesis 71 · punchline 36 · position 57 · 7 figures · 4 forward watch items · 91 derived entries.

Before attempt 1 the spec's derived inputs and the fields the validator does not check (thesis, punchline, subtitle, kickers, headings, change_view) were pre-checked with the validator's exported `extractNumbers` (scratch script); that found one bad identity entry ("$800 million" from S13, caused by "800GbE" in that text), fixed in the builder's matcher before the first G1 run.

## Albert
- Round 1 (`albert-r1.json`): **95** (insight 24 · evidence 20 · structure 15 · actionability 15 · balance 10 · clarity 8 · figures 5). Input was the verbatim `albert-text.mjs` output (32,678 chars). No further rounds needed.
- Albert's three fixes (shorter sentences; justify "moderate" confidence in the Take; a sentence on Juniper's strategic position against Arista and Cisco) were not applied, so the spec stays exactly as scored and recorded.

## DB rows (all read back)
- **`briefing_reviews` `98168ec7-a076-4550-9257-2931b22cd420`:** G1-AUTO, bl4-g1, PASS, blockers `[]`, briefing `584949ab-3c76-46a9-8972-e8980f863bbb`, v1, created 2026-12-03 10:36 UTC. That briefing row already existed: status `planned`, tier **`profile`**, not standard (known issue P8). It is the only review on that briefing. `briefings.tier` was not changed.
- **`bl4_company_queue`:** `g1_pass`, attempts 1, last_run 2026-12-03 10:37 UTC; note appended.
- **Logo:** `bl4_logos` has no row → `spec.logo` null (LOGO PARKED).
- **load.json:** html md5 `bc811b35e15e24c4c49bb74a89a93a94`, spec md5 `990df02d1bfa22a2aa3e27621beb8a0a`.

## Findings worth noting
- Cloud & AI revenue grew 68.6% in Q4 to $11.3 billion at an 18.4% operating margin (9.3% a year earlier); the incremental margin was 31.8% (Q4), 56.6% (Q3) and 40.8% (full year).
- The 10-Q says Server growth came "predominantly" from higher average selling prices driven by memory and SSD costs; Converge Digest reports management guiding the Cloud & AI margin to about 14% in fiscal 2027.
- Inventory more than doubled to $14,094 million; accounts payable of $17,358 million covered it 1.23 times. Net capex was only 4.31% of revenue.
- AI backlog $10.5 billion (SRC) against Dell's $132.3 billion; networking orders up 56% against 12.3% revenue growth; first Helios order $1.2 billion from Vultr.

## Rule and tooling problems
1. **P8 is still live.** record-g1 attached a standard-tier PASS to the existing `profile` briefings row (`584949ab…`).
2. **AI orders and backlog appear only in a secondary source.** HPE's 8-K releases do not print the $5.7 billion / $10.5 billion figures (they come from the call); the brief marks them as Converge Digest's account and keeps them SRC.
3. **Identity matcher trap.** A text like "800GbE" contains a bare-looking 800 that the validator correctly ignores; a naive matcher would build an identity entry the validator rejects. Matching must mirror `NUM_RE` (no letters glued after the number).
4. **Validator gap (unchanged).** `checkNumbers` does not cover thesis, punchline, kickers or change_view; checked by hand and by the pre-check script.
5. **Segment naming in the task.** The task mentions Server, Networking and Hybrid Cloud segments; HPE now reports Networking and Cloud & AI (see the basis note above).

## Notion lines
- 2026-12-03 04:16 CT · Hewlett Packard Enterprise · companies · standard · PACK · PASS · Pack aeb52329 ok: 542 distinct headlines, 675 raw artifacts, 623 linked, 12 primary documents, 1 own-domain item.
- 2026-12-03 04:33 CT · Hewlett Packard Enterprise · companies · standard · SPEC · PASS · Spec written from 14 sources (11 VRF, 3 SRC): four HPE results releases, the Q3 10-Q, the Networking investor day, four peer releases, the pack and three trade articles.
- 2026-12-03 04:36 CT · Hewlett Packard Enterprise · companies · standard · G1-AUTO · PASS · Passed on attempt 1 with 0 blockers; 2,514 body words, 7 figures, Albert 95 in round 1; review 98168ec7.
- 2026-12-03 04:37 CT · Hewlett Packard Enterprise · companies · standard · LOGO · PARKED · No bl4_logos row for HPE, so the cover renders without a logo.
- 2026-12-03 04:37 CT · Hewlett Packard Enterprise · companies · standard · RENDER · PASS · briefing.html rendered (172,492 bytes, 7 figures); load.json written for the orchestrator.
