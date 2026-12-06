# Goldman Sachs — BL4-06 batch run (FDY-574)

- Subject: Goldman Sachs (company_uid cmp_a2e4726b7457ff85, queue rank 44, CIK 886982, NYSE: GS)
- Start: 2026-12-05 18:55 CT · End: 2026-12-05 19:11 CT
- Angle: Goldman as financier, adviser and investor in the AI and data-center build; unit economics from Goldman's own filed results (8-K exhibit 99.1 releases, Q3 2026 10-Q).

## PACK
- `bl4_build_pack('cmp_a2e4726b7457ff85', 12)` → pack `f69fb214-cdcf-47a9-8899-5ce0d58b3026`, status **ok** (no rebuild or filing load needed).
- Counts: fts 1,051 · raw 1,124 · linked 907 · own-domain 26 · primary documents 12 · distinct headlines 563 (554 current year). Summary in pack.json.
- Weighted velocity (raw/velocity.sql → raw/velocity.json): Jan–Nov 2026, 529 distinct headlines (66 at tier 1.0, 371 at 0.6, 92 at 0.25); weighted 6.5 (Jan) → 47.35 (Oct peak) → 39.1 (Nov).

## Sources
- 22 sources: **11 VRF** (Goldman Q4 2025, Q1/Q2/Q3 2026 8-K ex99.1 releases; Q3 2026 10-Q; Morgan Stanley, JPMorgan, Bank of America, Citigroup Q3 2026 ex99.1; Apollo Q3 2026 ex99.2; the Faraday evidence pack) and **11 SRC** (artifact raw_content: W.Media, Converge Digest, DCD, Dataconomy, Coinpaper, Sulat, Crypto Briefing, FourWeekMBA, Bloomberg, BigGo Finance, ValueAdd VC).
- SEC text fetched via `artifact_body_sec_http_get`; scripts removed with `<script[^<]*</script>` (the brief's `(?is)<script.*?</script>` stripped the 831 KB Goldman release to 71 characters here), tags stripped in SQL, entities decoded with Python html.unescape (raw/*.txt). MCP results were recovered verbatim from the session transcript JSONL rather than retyped.
- Evidence: raw/evidence_build.py → evidence.json (S1–S22 + `_note`). Spec: raw/spec_build.py → spec.json (65 derived entries).

## G1
- Attempt 1: **PASS**, 0 blockers (body 2,292 words, 7 figures, thesis 72 words, punchline 36 words, 4 forward watch items).
- Hand edits after attempt 1 (no number changes: "faster than every bank" instead of "every large peer", since Apollo's 23.0% equals Goldman's 23%; removed unsupported "rated"/"insurers" wording on the SpaceX notes; marked the GPU-obsolescence point as our view; softened Goldman's three earning points to "can earn"; widened the signal-velocity reading to operating news) → attempt 2 **PASS**, 0 blockers (body 2,309 words). This is the version recorded and rendered. 2 of 3 allowed runs used.
- `record-g1.mjs` SQL run once: `briefing_reviews` **ad589e4b-5362-4e02-9920-ab0b1f1f196d** (briefing 3e8c4119-e5a2-4d62-a43e-ca5ebe4b7745, version 1, G1-AUTO, PASS, blockers []), read back. The briefings row was created by that SQL (status planned, tier standard).

## LOGO
- `bl4_logos` has no row for this company → `spec.logo = null` (PARKED).

## RENDER
- briefing.html 163,475 bytes, all 7 figures rendered. md5 html 5a40eed41c07dfffe13691439af56a21, spec 1e8c2fe682d8c8eb3ccc36b88156aeb8. load.json written. No bl4_briefs insert (orchestrator).

## DB rows
- briefings 3e8c4119-e5a2-4d62-a43e-ca5ebe4b7745 (insert, status planned; never published).
- briefing_reviews ad589e4b-5362-4e02-9920-ab0b1f1f196d (insert).
- bl4_company_queue: status g1_pass, attempts 1, last_run 2026-12-06 01:10 UTC, note appended.

## Findings / rule and tooling notes
- **Bank fit.** The template's capex-vs-customer-funding frame fits a bank awkwardly. Margin = pre-tax earnings over net revenues (no operating margin is reported); capex = purchases of property, leasehold improvements and equipment; operating cash flow is negative (−$21,582 million on $184,916 million of trading-asset growth), so the bridge funds capex from nine-month net earnings; "customer funding" = liabilities (94.3%) and deposits (26.0%) as shares of total assets; incremental return (16.6%, estimate) uses capex plus net new lending as capital deployed. No cost of capital in the sources, so no accretion claim.
- **AI exposure is not in Goldman's filings.** The Q3 10-Q never says "data center"; it names a focus on AI investment in the operating environment and gives a 27% technology, media & telecom share of corporate loans ($10.55 billion estimate). Goldman's AI-specific fees and lending are unsized; the only AI deal with a public amount (SpaceX GPU lease/notes) comes from secondary publishers.
- **Peer rule update applied (Myke 18:48 CT):** 5 other companies (Morgan Stanley, Apollo, JPMorgan, Citigroup, Bank of America) plus Goldman; `revenue` in every row; the one market-share figure (JPMorgan 9.2% investment banking fee wallet share) is cited in prose only because S7 states it. Apollo is measured on fee related earnings (GAAP revenue swings with its insurance business). No Corning content in the spec; the rendered HTML carries "Corning" only inside the shared renderer's inlined JavaScript comment (present in every briefing, e.g. Blackstone's), not on the page.
- G1 number matching needs `derived` entries for every unit restatement ($X million from bare-millions tables, $X billion from bare-billions balance sheet and AUS tables); 27 of the 65 derived entries are restatements (pilot proposal P3 would remove them).
- Goldman's own research figures conflict across secondary publishers (2027 hyperscaler capex $1.14 trillion vs $1.2–$1.4 trillion; data center power growth 160% vs 170% by 2030); the spec uses the later or names both.

## Notion lines
2026-12-05 19:00 CT · Goldman Sachs · companies · standard · PACK · PASS · Pack f69fb214 status ok: 1,124 raw artifacts, 907 linked, 12 primary documents, 563 distinct headlines.
2026-12-05 19:09 CT · Goldman Sachs · companies · standard · SPEC · PASS · Spec written from 11 VRF and 11 SRC sources: 7 figures, 2,309 body words, 65 derived entries.
2026-12-05 19:10 CT · Goldman Sachs · companies · standard · G1-AUTO · PASS · G1 passed on attempt 2 of 3 with 0 blockers (attempt 1 also passed; wording-only edits); briefing_reviews ad589e4b recorded against briefing 3e8c4119 v1.
2026-12-05 19:10 CT · Goldman Sachs · companies · standard · LOGO · PARKED · No bl4_logos row for Goldman Sachs; logo left null.
2026-12-05 19:11 CT · Goldman Sachs · companies · standard · RENDER · PASS · briefing.html rendered (163,475 bytes, 7 figures); load.json written with md5s for the orchestrator.
