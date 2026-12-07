# Vantage Data Centers — BL4-06 run

- Company: Vantage Data Centers (private; no CIK; domain vantage-dc.com)
- Start: 2026-12-05 20:03 CT · End: 2026-12-05 20:05 CT
- Result: **PACK · PARKED (thin)**. No evidence, spec, G1 attempt, render or `bl4_briefs` row.

## Pack
`select public.bl4_build_pack('cmp_e53035beac854f3b')` → pack `555d5d91-b34b-4fd3-a0f5-29d31367bb71`,
status **thin**, window 2025-12-06 to 2026-12-06. Saved as `pack.json`.

| Count | Value |
|---|---|
| raw_artifacts / linked_artifacts | 565 / 565 |
| fts_artifacts | 484 |
| distinct_headlines (current year) | 370 (363) |
| primary_documents | 0 |
| own_domain_items | 0 |
| by_source_type | web_news 527, social 24, financial 10, permit_utility 3, regulatory 1 |

The function's thin rule is `(primary_documents = 0 and own_domain_items = 0) or distinct_headlines < 25`; this
pack fails the first clause. The brief's CIK reload route does not apply (private, `has_cik` false).

## Database writes
- `bl4_company_queue`: `status='thin'`, `last_run=now()`, note
  `BL4-06 2026-12-05: pack thin (primary_documents 0, own_domain_items 0, distinct_headlines 370, raw_artifacts 565; pack 555d5d91-…)`.
  Read back after the update. `attempts` left at 0 (no G1 attempt was made).
- No `briefings`, `briefing_reviews` or `bl4_briefs` rows.

## Observations (possible rule or data problems)
- **309 of 370 pack items (84%) are news.google.com redirect URLs**, which G1's `source_unusable` rejects, so most of
  the pack could not be cited even if it were not thin. The October spike (208 headlines, 202 of them Google News
  redirects) looks like one story syndicated many times rather than 208 signals.
- **A primary document is in the pack but not counted as one.** The WEC Energy Group 10-Q
  (`www.sec.gov/Archives/edgar/data/0000783325/…/wec-20260930.htm`, a counterparty filing on Vantage's Port
  Washington campus) is classed `web_news`, so `primary_documents` reads 0. Counterparty filings on EDGAR could count
  as primary for private companies; even so, one counterparty filing and zero issuer releases would probably not carry
  a Standard-tier P2 briefing (it needs a reported financial metric and a funding/runway number from the sources).
- **Own-domain items are 0** although the queue qualified Vantage "by newsroom" (`vantage-dc.com/company/news-events/`):
  the newsroom has not been crawled into `artifacts`. Crawling it would likely flip the pack to `ok`.
