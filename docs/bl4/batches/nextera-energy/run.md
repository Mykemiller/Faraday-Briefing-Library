# BL4-06 run: NextEra Energy

- Company: NextEra Energy · queue rank 50 · SEC CIK 753308 · public (NYSE: NEE)
- Start: 2026-12-05 20:12 CT · End: 2026-12-05 20:29 CT (about 17 minutes)
- **Result: G1 PASS on attempt 1. Rendered; load.json written (no `bl4_briefs` insert, per the env brief).**

## Pack
`bl4_build_pack('cmp_d052d157aef2a7e2', 12)` returned pack `5d56f926-5696-488c-98d2-03d8d4460f7a`, status `ok`, window 2025-12-06 to 2026-12-06.
- Counts: 419 distinct headlines (400 in the current year), 690 raw artifacts, 615 linked, 314 full-text matches, 12 own-domain items, 12 primary documents (all SEC filings). By source type: web_news 635, permit_utility 47, financial 5, sec_filing 2, regulatory 1.
- `pack.json` was not saved locally (the env brief says not to pull the whole JSON). Read it from the `bl4_evidence_packs` row.
- Weighted velocity computed in SQL (`raw/velocity.sql` → `raw/velocity.json`). January to November 2026: 394 distinct headlines, of which 28 at tier 1.0, 295 at 0.6 and 71 at 0.25. Tier 1.0 includes the pack's `regulatory`, `permit_utility`, `financial` and `sec_filing` items, as in the Dominion run.

## Sources: 21 (16 VRF, 5 SRC)
- **VRF, NextEra (S1–S8):** results releases (8-K exhibit 99) for Q3, Q2, Q1 2026 and Q4/FY 2025; Q3 2026 quarterly report (nine verbatim passages); FY2025 annual report (eight verbatim passages); the Dominion combination release filed under NextEra's own CIK (8-K ex. 99.1, 18 May 2026); the special-meeting 8-K (Item 5.07).
- **VRF, peers (S9–S14, S21):** Q3 2026 releases of Dominion, Southern, Duke, AEP (the same stripped files fetched for the Dominion briefing, copied into `raw/`), Constellation (8-K ex. 99.1) and Brookfield Renewable (6-K ex. 99.1, fetched here); Dominion's Q3 2026 quarterly report excerpt (high-load revenue), copied from the Dominion folder.
- **VRF, pack (S15):** counts only.
- **SRC (S16–S20):** POWER (Paducah campus), Data Center Richness (Google campus agreements), EnkiAI (Meta 2.5 GW), Utility Dive twice (hub funding and Virginia opposition; demand-durability column). Verbatim `artifacts.raw_content`, md5 checked against the database.
- All sec.gov documents fetched through `public.artifact_body_sec_http_get`; HTML stripped by SQL regex; entities decoded with Python `html.unescape`. `raw/evidence_build.py` builds `evidence.json`; `raw/spec_build.py` writes `spec.json`.
- Not used: a NextEra investor-site artifact (`investor.nexteraenergy.com`, Dec 2025) whose `raw_content` is a compiled summary rather than the issuer's text, so it could not honestly be tiered VRF; the Google and Meta figures were taken from named secondary publishers instead (SRC).

## G1 attempts
1. 20:27 CT · **PASS** · 0 blockers · body 2,856 words · thesis 77 · punchline 29 · position 67 · personas 74/75/74 · 7 figures · 4 forward watch items (all estimated) · 80 derived entries.
   Before G1 I ran my own number check (imports only `extractNumbers`/`schemaErrors`, reimplements the matching). It caught two problems that never reached G1: a 2.6% return that was 1.2% off its formula (now 2.63%), and an identity entry whose input `683` the quarterly report prints as "$ 683 million" (the prose matches directly; entry removed).

## DB rows (all read back)
- **`briefing_reviews` `88cd5def-f4ca-47c4-bf30-45684a9ac491`:** G1-AUTO, bl4-g1, PASS, blockers `[]`, briefing `8f31564c-a769-4fc5-95a1-e96114d0c016`, v1. The briefing row already existed with status `planned` and tier **`deep`**, not standard (P8 is still live). It is the only review on that briefing.
- **`bl4_company_queue`:** `g1_pass`, attempts 1, last_run 2026-12-06 02:28 UTC; note appended.
- **Logo:** `bl4_logos` has no row, so `spec.logo` is null (LOGO PARKED).
- **load.json:** html md5 `4034f32ce1c5240cfba035d2975a1449`, spec md5 `f204f1ea5e5c4654a3a7e974180e3cc3`.

## Findings worth noting
- Backlog: approximately 30 GW at the end of 2025, then 33, 35.1 and approximately 36.7 GW after adding 4, 3.6 and 3.7 GW in 2026 (11.3 GW); storage 1.3, 2 and 2.4 GW of that. About 95% of NEER's net capacity was under long-term contracts at year-end 2025. No release publishes a minimum purchase.
- The new model: approximately 16.5 GW of federal hub projects (two Texas, one Pennsylvania) under definitive agreements, $5.7 billion of initial funding, built for fees without investing capital. Paducah: up to 2 GW of gas and up to 2.6 GW of storage NextEra would own (ceilings).
- FPL: roughly 21 GW of large-load interest, 12 GW in advanced discussions (July); tariff for new loads of 50 MW or more at an 85% load factor; FPL's promised first large-load deal by year-end had not been reported by the Q3 release.
- Unit economics (nine months): incremental operating margin 26.5% on reported revenue, 48.0% net of fuel; adjusted earnings rose by 51.3% of the revenue increase. Capex 123.4% of revenue (92.4% a year earlier); operating cash after dividends covers 30.5%; debt issuance $18,232 million. Same-period return on spending about 2.63%, 3.5% annualised (estimates), against FPL's 10.95% authorized ROE. No accretion claim.
- Peers (Q3 revenue growth): Constellation 45.4% (Calpine), Dominion 24.1%, AEP 13.7%, Southern 13.0%, Brookfield Renewable 11.5%, Duke 6.6%, NextEra 1.56%.

## Rule and tooling observations
1. **P8 still live:** the standard-tier PASS attached to an existing `deep` briefings row.
2. **Units (P3):** 45 identity `derived` entries, because release and quarterly-report tables print bare millions. The reverse also happens: the quarterly report prints "$ 683 million" with a scale word, so a bare-number identity input fails.
3. **"Corning" in the render:** `briefing.html` line 424 is a JS comment in the renderer's inlined figure library ("Ported from the approved Corning Optical template"). Not visible on the page and not in the spec or evidence. Same as the Dominion and Equinix renders; the fix belongs to the renderer owner (shared file, not edited here).
4. **Artifact tiering:** some artifacts on issuer URLs carry compiled summaries rather than issuer text; URL alone would let them pass as VRF. I tiered by content and left that one out.
5. **Peer rule update:** 6 other peers plus NextEra, two layers (regulated utilities vs competitive and contracted generators). Every row carries `revenue`; growth is Q3 revenue growth in reporting currency (all USD). No source states market shares, so none are cited.
