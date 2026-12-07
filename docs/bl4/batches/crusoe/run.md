# Crusoe — BL4-06 run

- **Company:** Crusoe (private; no CIK in the queue, `has_cik = false`), standard tier.
- **Start:** 2026-12-05 20:03 CT · **End:** 2026-12-05 20:05 CT
- **Result:** PACK · PARKED (thin). No evidence, spec, G1 run, render or `bl4_briefs` row.

## Pack

`public.bl4_build_pack('cmp_0ace2bc21dc4f03e')` → pack `43a76553-bcf5-4afb-a687-019ab711c243`, **status `thin`**
(head saved in `pack.json`; full pack in `public.bl4_evidence_packs`).

| Count | Value |
|---|---|
| distinct headlines (12 months) | 505 (496 in 2026) |
| raw / linked / FTS artifacts | 912 / 863 / 902 |
| by source type | web_news 846, financial 50, permit_utility 13, regulatory 2, social 1 |
| primary documents | 0 |
| own-domain items | 0 |
| items hosted on news.google.com | 315 of 505 |

The pack function's rule is `thin when (primary_documents = 0 and own_domain_items = 0) or distinct_headlines < 25`.
Crusoe has plenty of headlines but no filings (private) and no company domain on record, so both primary counts are zero.

## DB writes

- `bl4_company_queue`: `status = 'thin'`, `last_run` set (2026-12-06 02:04:44 UTC), note names the pack and counts. Attempts left at 0 (no G1 attempt).
- No `briefing_reviews`, `briefings` or `bl4_briefs` rows written.

## Rule observations

- **The thin test misses the company's own releases because `companies.domain` is null.** The pack items include two
  crusoe.ai pages (newsroom, 2025-12-22; blog, 2026-08-26) and a GlobeNewswire release issued by Crusoe on 2026-06-09
  ("Crusoe's Contracted AI Infrastructure Capacity Approaches 5 Gigawatts…", four items, one URL). With the domain set
  to `crusoe.ai` (the queue already lists newsroom `https://www.crusoe.ai/resources/blog`), `own_domain_items` would be
  at least 2 and the pack would not be thin by this rule. Whether a GlobeNewswire release counts as own-domain is a
  separate question for the pack rule.
- Even un-thinned, a standard-tier pass would still need P2's reported financial metric and a funding/runway figure
  from artifact text; that was not checked because the run stops at a thin pack, as instructed.
