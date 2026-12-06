# KKR — BL4-06 batch run, 2026-12-05 (FDY-574)

- Subject: KKR (company_uid cmp_18b38bcbe603c320, queue rank 43). Current SEC filer is KKR & Co. Inc. under CIK 1404912 (checked on EDGAR submissions: the 2026 10-Qs, the 2025 10-K and the 2026 results 8-Ks all file under it).
- Start: 2026-12-05 18:54 CT · End: 2026-12-05 19:08 CT
- Angle: KKR as owner, financier and investor of digital infrastructure (Helix Digital Infrastructure, STT GDC, SK Horizon, GTR, CoolIT exit), unit economics from KKR's own Asset Management segment numbers. Modelled on `docs/bl4/batches/blackstone/`.

## PACK
- `bl4_build_pack('cmp_18b38bcbe603c320', 12)` → pack `0b773201-31c0-4279-be03-dc5a6f945243`, status **ok**.
- Counts: fts 1,023 · raw 1,034 · linked 807 · own-domain 0 · primary documents 12 · distinct headlines 534 (519 current year).
- Weighted velocity (raw/velocity.sql → raw/velocity.json): Jan–Nov 2026, 506 distinct headlines (14 at tier 1.0, 423 at 0.6, 69 at 0.25); weighted 13.1 (Jan) → 40.45 (Jun) → 30.35 (Nov).

## Sources
- 25 sources: **10 VRF** (KKR Q3, Q2, Q1 2026 10-Q and 2025 10-K; Blackstone, Apollo, Blue Owl, Equinix, Digital Realty 8-K exhibits; the Faraday evidence pack) and **15 SRC** (artifact raw_content, direct publisher URLs only).
- **Deviation:** KKR's 8-K exhibit 99.1 earnings releases (q326/q226/q126/q425 earningsrelease_vf.htm) are image-only pages (49–50 jpgs each, stripped text = the exhibit header only). The 10-Q and 10-K segment tables are therefore the verbatim primary results text (four quarters plus the full year, giving seven quarters with Q4 2025 derived as full year less nine months).
- SEC text fetched via `artifact_body_sec_http_get`; inline XBRL header (`(?s)<ix:header>.*</ix:header>`) and tags stripped in SQL, whitespace collapsed; HTML entities decoded with Python html.unescape. The Q3 10-Q (16 MB HTML, 658,915 chars of text) was pulled in three contiguous chunks and concatenated (raw/q3-2026-10q.txt); raw/excerpt_10q.py cuts 15 verbatim passages into S1.
- Peer exhibits copied verbatim from the Blackstone batch raw files (raw/peer-*.txt).
- Evidence: raw/evidence_build.py → evidence.json (S1–S25 + `_note`). Spec: raw/spec_build.py → spec.json (80 derived entries).

## G1
- Attempt 1: **FAIL**, 3 blockers, all `number_mismatch`: a negative derived value (`-47.8%`; G1 drops the minus, so the formula's −47.83 never matches 47.8), and `3.5%` rounded too far from 3.549 (beyond 1%).
- Fix: formula reversed to give a positive 47.8% decline; 3.55% used. No evidence changed, no number invented.
- Attempt 2: **PASS**, 0 blockers (body 2,258 words, 7 figures, thesis 71 words, punchline 35 words, 4 forward watch items, 3 personas).
- Thesis, punchline, kickers and change-view numbers (not G1-checked) checked by hand against S1, S10, S11, S13, S20.
- `record-g1.mjs` SQL run once: `briefing_reviews` **279fc757-b72c-4dd5-8efd-1204a31c8fd5** (briefing acf86f2f-9acc-4482-94e7-797e690ba793, version 1, G1-AUTO, PASS, blockers []), read back.

## Peer rule update (Myke, 2026-12-05 18:48 CT)
- Six peers rows = KKR plus five others (Apollo, Blue Owl, Blackstone; Equinix, Digital Realty), every row carries `revenue`, `growth` and `growth_basis`. The only market-share figure in prose is S&P Global's private-equity share of U.S. data center investment (72%), which the source states. Corning appears nowhere in the spec or evidence; the rendered HTML carries the word only inside the shared renderer's JavaScript comment ("Ported from the approved Corning Optical template"), identical in every rendered briefing.

## LOGO
- `bl4_logos` has no row for this company → `spec.logo = null` (PARKED).

## RENDER
- briefing.html 177,844 bytes, all 7 figures rendered. md5 html 91926e2e1fd82d8f01ee94886d82eabd, spec 3f3a5efe0e7ae312bb32996d0cd20293. load.json written.

## DB rows
- briefing_reviews 279fc757-b72c-4dd5-8efd-1204a31c8fd5 (insert).
- bl4_company_queue: status g1_pass, attempts 1, last_run 2026-12-06 01:07 UTC, note appended.
- No bl4_briefs insert (orchestrator loads from load.json). briefings.status untouched (planned).

## Findings / rule and tooling notes
- **Tier mismatch (again):** record-g1 attached the review to the existing briefings row acf86f2f…, whose `tier` is **deep**, while the spec and review note say standard (proposal P8).
- **Sign loss (P5) bit a derived entry:** G1 strips the minus from a derived value but not from the formula result, so any negative derived value fails. Write declines as positive percentages.
- **Image-only issuer releases:** KKR's results exhibits carry no text. The brief's "latest four 8-K ex99.1" requirement cannot be met verbatim for such issuers; the 10-Q/10-K segment tables carry the same segment figures.
- **Reclassification risk in the numbers:** from Q2 2026 KKR books K-Series private equity performance fees (about $220 million in Q3, $380 million over nine months) in fee related performance revenues without recasting prior periods; the briefing shows reported and ex-reclassification incremental margins (72.5% vs about 37.0%, estimate).
- Ecolab's 8-K exhibit for the CoolIT sale is also image-only; the artifact text at that SEC URL is a crawler summary, so it was not used as a VRF source (CoolIT figures cite Memoori and Data Center Richness as SRC, plus KKR's own 10-Q for the realized performance income).
- Tooling: large MCP outputs that did not overflow to a file were recovered verbatim from the session transcript JSONL (tool_result lines), as in the Blackstone run.

## Notion lines
2026-12-05 18:58 CT · KKR · companies · standard · PACK · PASS · Pack 0b773201 status ok: 1,034 raw artifacts, 807 linked, 12 primary documents, 534 distinct headlines.
2026-12-05 19:05 CT · KKR · companies · standard · SPEC · PASS · Spec written from 10 VRF and 15 SRC sources: 7 figures, 2,258 body words, 80 derived entries; 10-Q/10-K segment tables used because KKR's results exhibits are image-only.
2026-12-05 19:07 CT · KKR · companies · standard · G1-AUTO · PASS · G1 passed on attempt 2 (attempt 1: 3 number_mismatch, a negative derived value and an over-rounded 3.5%); briefing_reviews 279fc757 recorded against briefing acf86f2f v1.
2026-12-05 19:07 CT · KKR · companies · standard · LOGO · PARKED · No bl4_logos row for KKR; logo left null.
2026-12-05 19:08 CT · KKR · companies · standard · RENDER · PASS · briefing.html rendered (177,844 bytes, 7 figures); load.json written with md5s for the orchestrator.
