# BL4-06 run: Intel

- Company: Intel · `cmp_4e5bbaeafc82ab7a` · CIK 50863 · queue rank 11 · listed on Nasdaq (EDGAR filings current through the 10-Q of 2026-10-30)
- Start: 2026-12-02 19:18 CT · End: 2026-12-02 19:42 CT (about 24 minutes)
- Result: **G1 PASS** (attempt 1 FAIL, attempts 2 and 3 PASS; attempt 3 recorded), rendered and stored.

## Pack
`bl4_build_pack` returned `status: ok`, pack `3ee9764c-2d4c-4735-a1ac-3b185bcd364f` (1.2 MB in `bl4_evidence_packs`;
`pack.json` keeps the header, primary list and weighted velocity). Counts: 1,770 distinct headlines (1,747 current year),
2,564 raw artifacts, 2,079 linked, 48 own-domain items, 12 primary documents.

Weighted velocity was computed in SQL over `pack->'items'` for Jan–Nov 2026 (1,731 headlines; December's 16 excluded).
Publisher = `publisher`, else the " - Publisher" title suffix, else the URL host. Tier 1.0 = sec_filing/regulatory or
Intel / Business Wire / PR Newswire / GlobeNewswire (117 headlines); 0.25 = social, unknown, or an aggregator/stock-commentary
list (Yahoo Finance, 24/7 Wall St., TradingView, Motley Fool, BigGo, Seeking Alpha, Trefis, Simply Wall St, Benzinga, Moomoo,
MarketBeat, Globe and Mail, etc.; 558); else 0.6 (1,056). Theme by headline regex: market first (stock, shares, price target,
rating, analyst, offering, INTC…), then operating (contract, foundry, fab, capacity, results, earnings, customer, wafer, 18A/14A,
Xeon, data center, chip…), else other.

## Sources
14 sources, **14 VRF, 0 SRC**. Intel: Q3, Q2, Q1 2026 and Q4 2025 results releases (8-K ex. 99.1), Q3 2026 10-Q, Fab 34
repurchase 8-K, offering pricing release + 8-K, Fortinet release (newsroom.intel.com). Peers: TSMC and GlobalFoundries Q3
releases (6-K ex. 99.1, fetched now); AMD, NVIDIA, Broadcom slices reused verbatim from the BL4-05 AMD pilot evidence (same
EDGAR documents). Plus the evidence pack. All fetched with `scripts/bl4/fetch-doc.mjs` (plain; none bot-walled). Two candidate
SRC items (Data Center Dynamics on Tesla/Terafab 14A and the $5.7bn Ireland fab) were dropped: their artifacts carry only a
headline and a news.google.com URL, which `source_unusable` rejects. `raw/*.txt` are entity-decoded fetches;
`raw/evidence_build.py` slices them verbatim; `raw/spec_build.py` computes every derived value.

## G1 attempts
| # | Time | Result | Blockers |
|---|---|---|---|
| 1 | 19:30 CT | FAIL | `number_mismatch` ×1: "141" (November aggregator headlines) was not in the S14 velocity text, which had only month totals. |
| 2 | 19:30 CT | PASS | none. Fix: per-month tier counts added to the S14 computed table (data from the same SQL). |
| 3 | 19:31 CT | PASS | none. Wording-only accuracy edits after the pass: dropped "and the Oracle collaboration" from the October peak (the release does not date the Oracle announcement), Oracle row dated 2026-10 as reported in the Q3 release, softened a competing-vendors inference. No numbers changed. Recorded this attempt. |

Final: body 1,945 words; thesis 74; punchline 36; take position 43; 7 figures (agreements timeline, financials, unit economics
bridge, where they play, profit pool, peers, signal velocity); 29 derived entries; 4 forward watch items (all estimated dates).

## DB rows written (all read back)
- `briefing_reviews` **f21cb061-2dc7-43f6-aeec-bdbc4e89df4f** (G1-AUTO, PASS, bl4-g1, body_words=1945). Attached to the existing
  Intel `briefings` row **98a75293-4ece-4a91-b9d5-44a2fe942e28** (status planned, **tier `deep`**, version 1); no new briefings row.
- `bl4_briefs` **4dde3d99-4094-4d79-b9c2-01f05ce7365e** (standard, as_of 2026-12-02, g1_result PASS, version 1). HTML inserted in
  4 chunked calls, each chunk md5-checked; final `md5(html)` = b52097d7c0d4e3ccbe85a039fbe571d6 = local `briefing.html`
  (147,524 chars). `spec` set from the JSON embedded in the stored HTML (7 figures, 29 derived read back).
- `bl4_company_queue`: status `g1_pass`, attempts 3, last_run set, note appended.
- No `bl4_logos` row, so `logo` is null. Notion: four gate lines appended to page 41389a0c…

## Rule and pipeline observations
1. **Optical vocabulary again (P1).** Intel's natural layers are compute vs foundry. Mapped passive = manufacturing (foundry),
   active_system = CPU/GPU/custom silicon, compute = GPU accelerators in the profit pool, with `labels` carrying the real names.
   `cpo_effect` was used for advanced packaging/substrates, the shift that actually binds Intel.
2. **Bare-millions tables (P3).** Intel's release tables are in millions, so prose reads "7,318 (in millions)" instead of
   "$7.3 billion" to satisfy exact-key matching; "$7.3 billion" would fail even though "7.3" appears in the billions column.
   Readability cost is real.
3. **Pack-only facts need the computed table to carry them.** Any count quoted from the pack (here 141 of 319) must be in the
   S14 text; the brief could say so explicitly.
4. **record-g1 attached to the `deep` tier row (P8)**, as in the pilot.
5. **SRC sources are hard to use from the pack.** Most trade-press artifacts are Google News redirects with headline-only
   `raw_content`, so the only usable secondary sources are ones fetched directly; this briefing ended up all-VRF.
6. **HTML storage remains the main time sink** (~150 KB through four connector calls).
