# Firmus — BL4-06 run (standard tier)

- Company: Firmus (private; Australian AI data-centre operator). Slug `firmus`.
- Start: 2026-12-05 20:03 CT · End: 2026-12-05 20:04 CT
- Result: **PACK · PARKED (thin)**. No spec, no evidence file, no G1 run, no render.

## Pack
`select public.bl4_build_pack(...)` → pack `af2bcb93-d6c3-45d9-9681-fb2f1f825e63`, status `thin` (saved as `pack.json`).

| Count | Value |
|---|---|
| raw_artifacts | 828 |
| fts_artifacts | 808 |
| linked_artifacts | 650 |
| distinct_headlines (and current year) | 495 |
| by_source_type | web_news 825, financial 3 |
| primary_documents | 0 |
| own_domain_items | 0 |

Window 2025-12-06 → 2026-12-06. The pack function marks a company thin when
`(primary_documents = 0 and own_domain_items = 0) or distinct_headlines < 25`; Firmus is thin on the first
clause. Of the 495 items, 437 are news.google.com redirects (unusable as sources under G1); the named publishers
include DatacenterDynamics (9), w.media (6), iTnews (5), Data Center Knowledge (5).

## Queue
`bl4_company_queue` row set to `status='thin'`, `last_run=now()`, note recording the counts (read back).
`attempts` left at 0 (no G1 attempt was made). No `briefings`, `briefing_reviews` or `bl4_briefs` rows written.

## Rule-problem observations
- **Own-domain items cannot count when the company has no domain.** The pack's `company.domain` is null, while
  the queue row carries a newsroom URL on firmus.co. So `own_domain_items` is structurally 0 for Firmus even if
  firmus.co releases sit in `artifacts`. Setting the company's domain (firmus.co) and rebuilding the pack may
  change the verdict; not done here (outside this run's scope).
- **Private non-US issuers have no primary-document path.** No CIK, so `sec_filings` can never supply
  primary documents; the only VRF route is the company's own newsroom, which the point above blocks.
- The pack items show a story that would test the new P2 private-company rule (reported $1.5bn bond offering,
  $3bn private-equity target, shelved ASX IPO), but those figures exist here only in secondary reports.
