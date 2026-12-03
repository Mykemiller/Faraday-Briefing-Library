# Texas (US-TX) · BL4-10 Lane B (FDY-581) · run log

Session 2026-12-02 23:39 CT to 2026-12-03 00:17 CT. as_of 2026-12-03. Tier standard. Byline "Faraday Intelligence jurisdiction desk".

## Steps
1. PACK: `pack.json` (186 items; momentum local/state/federal 335/486/47). Not thin.
2. PRIMARY TEXT: 25 verbatim excerpts in `raw/` (fetched with `abf_http_get` + the non-greedy `(?is)<script.*?</script>` strip; PDFs through r.jina.ai). `evidence.json` = S1–S36, built by `build/build-evidence.mjs`.
3. OFFICIALS: senate.gov senators_cfm.xml HTTP 200 (Cornyn, Cruz); clerk.house.gov MemberData.xml HTTP 200 (TX12 Craig Goldman, Fort Worth); nga.org/governors/texas HTTP 200 (Greg Abbott).
4. JPAS: the two canonical queries from the agent brief (state_abbr 'TX'), saved in `derived`. Per-tier readings only; no breakdown/weight column read.
5. SPEC: `spec.json`, built by `build/build-spec.mjs`. 2,326 body words; 5 figures; 36 sources (29 VRF).
6. G1 (`validate-profile.mjs`): attempt 1 FAIL (5 blockers): S22/S23 pointed at PUC Interchange search pages; derived 3.1% outside 1% of 7502/238600 (3.144); "SB 296" not in evidence (pack carries "SB296", glued). Fixes: fetched the actual filings (59142 item 53 order PDF, 58482 item 30 PFP PDF, and new S36 = 59142 item 78 ERCOT update PDF) and re-pointed S22/S23; 3.1% → 3.14%; dropped the SB 296 companion claim. Attempt 2 PASS (0 blockers). 2 of 3 attempts used.
7. Albert round 1: 96 (insight 23, evidence 20, structure 14, actionability 15, balance 9, clarity 10, figures 5). ≥85, so no further rounds. Fixes not applied (optional polish; moving Historical footprint would break the frozen profile section order).
8. RECORD G1: `briefing_reviews` id fe8e5c48-2d44-43af-86b5-39b29029a16b (G1-AUTO, PASS, version 1), read back.
9. RENDER: `tx.html` + 6 screenshots in `screenshots/`. All five figures checked by eye.
10. briefings 0f7921e2-9d6e-40c4-b578-452f272be459: planned → draft (briefing_type jurisdiction, jurisdiction_id US-TX, tier standard, version 1). Not published.
11. `load.json` written (no `bl4_briefs` insert, per cloud override).

## Deviations and flags
- Albert input: `albert-text.mjs` output, with figure rows condensed from JSON objects to one-line prose (same values) and officials/momentum calls flattened. Content unchanged.
- Austin County moratorium order (S20) is a scanned PDF with no text layer; evidence is the document's metadata (title, posted 27 Jul 2026, 13 pages). Its terms are not stated in the brief.
- Footprint timeline uses ERCOT planning-report utility-load MW (all large loads incl. crypto, industrial, oil and gas; not data-center-only), because no Faraday facility record carries MW. Series = approved to energize / studies approved (2023 only) / remaining requests (derived). The renderer's legend labels these Operating / Under construction / Announced; the caption gives the true meaning. Zeros for 2024–25 "studies approved" mean "not reported separately".
- Energy figure mix is nameplate capacity share (EIA-860), but the renderer's heading reads "share of in-state output". Caption states nameplate share.
- Water figure uses county counts per Aqueduct band (no county named); no drought feed held.
- Goldman's district is tied to Fort Worth (the brief's main local campus examples); a specific campus inside TX-12 was not verified.
- Bill filing dates (HB 1271, HB 1273, SB 34) come from the LegiScan feed; bill text from capitol.texas.gov.
- PUC Project 58482 comment filings (Google, DCC, ERCOT) are not cited: only the filing index carried them, and the index is a search page.
- No rule in the frozen validator was found wrong.

## Notion lines
2026-12-02 23:39 CT · Texas (US-TX) · jurisdiction · standard · PACK · PASS · 186 items, momentum local/state/federal 335/486/47
2026-12-03 00:12 CT · Texas (US-TX) · jurisdiction · standard · SPEC · PASS · Spec built: 2,326 body words, 5 figures, 36 sources (29 VRF), momentum calls local headwind / state headwind / federal mixed.
2026-12-03 00:14 CT · Texas (US-TX) · jurisdiction · standard · G1-AUTO · PASS · G1 passed on attempt 2 of 3 after re-pointing two PUC docket sources from search pages to the filed PDFs; Albert 96 in one round; review fe8e5c48 recorded.
2026-12-03 00:15 CT · Texas (US-TX) · jurisdiction · standard · RENDER · PASS · tx.html rendered with all five figures checked; briefings row set to draft and load.json written.

(PACK timestamp = session start; the exact PACK pass time was not logged.)
