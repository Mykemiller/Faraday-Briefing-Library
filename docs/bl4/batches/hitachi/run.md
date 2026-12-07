# Hitachi (Hitachi, Ltd.) — BL4-06 batch 2026-12-05 run: PARKED (no primary results text)

- company_uid `cmp_0cc1cbed16536761` · queue rank 53 · CIK 47710 · tier standard · as_of 2026-12-05
- Started 2026-12-05 ~20:20 CT · stopped 2026-12-05 20:31 CT
- Outcome: **stopped at the primary-text check, per the env brief stop rule.** No spec, no evidence, no G1 run,
  no render, no `briefing_reviews` row. Nothing was fabricated.

## What was checked
1. **EDGAR** (`public.artifact_body_sec_http_get('https://data.sec.gov/submissions/CIK0000047710.json')`, HTTP 200,
   54,939 bytes): HITACHI LTD (tickers HTHIY, HTHIF). Most recent filings: 2025-01-31 EFFECT, 2025-01-24 F-6,
   2018-10-01 424B3, 2015-12-02 SC 13G/A. **No 2026 filing and no results filing of any kind** — Hitachi deregistered
   from SEC reporting; its results are published only on hitachi.com (IR), which this container cannot reach
   (no internet; non-SEC hosts are not permitted via `extensions.http`).
2. **PACK:** `select public.bl4_build_pack('cmp_0cc1cbed16536761', 12)` → pack **e76366ce-97d0-4807-a8cc-d8c219cd7898**,
   status `ok`. Counts: fts_artifacts 1,018 · raw_artifacts 1,018 (web_news 1,016, regulatory 2) · linked 149 ·
   own_domain_items **1** · primary_documents **0** · distinct headlines 588 (583 current year).
3. **Own-domain item:** the single own-domain artifact (50136099…, `hitachi.com/en/press/articles/2026/09/0903c/`) is
   a 534-character summary of the HMAX Data Center product launch — no revenue, profit, orders or capex figures.
4. **Artifacts search for issuer text:** no artifact on any Hitachi / Hitachi Energy / GlobalLogic / Hitachi Vantara
   host other than the one above; full-text searches for Hitachi consolidated results ("Adjusted EBITA", "billion
   yen" revenues, Lumada/EBITA, "consolidated financial results") returned **zero** rows. The only results-flavoured
   items are secondary headlines about **Hitachi Energy India Limited** (a separately listed subsidiary; Google News
   stubs of 173–321 characters) and stock-commentary headlines — not Hitachi, Ltd.'s own reported figures and not VRF.

## Why stop
The angle (Hitachi as an AI-infrastructure supplier: Hitachi Energy orders/backlog, DSS, Connective Industries,
capacity and pricing) needs Hitachi's own reported revenue, profit, orders and capex/cash flow for recent quarters
as VRF evidence, plus unit economics derived from them. None of that text is obtainable in this environment, so the
financials, unit_economics_bridge and profit_pool figures could only be built from secondary or invented numbers.
Per the env brief: queue row set to `thin` with note `BL4-06 2026-12-05: no fetchable primary results text`
(verified read-back: status `thin`, attempts 0, last_run 2026-12-06 02:30:57 UTC).

## What would unblock it
Ingest Hitachi IR documents into `public.artifacts` from a machine with internet (the NTT precedent: issuer-release
ingest, crawler `bl4-issuer-release-ingest_v1.0`): the latest four quarterly results releases / presentations from
hitachi.com/IR (FY2026 Q2 released late October 2026, FY2026 Q1, FY2025 full year, FY2025 Q3), ideally with the
segment pages for Energy (Hitachi Energy orders/backlog) and Digital Systems & Services. Then rebuild the pack once
and rerun. The pack's news flow is rich (Nesma 3,000 MW HVDC, $528 million Mississippi transformer plant, Enedis
$398 M, Bechtel lead-time partnership, Ansaldo MoU, Bloom Energy Japan, NVIDIA BESS qualification) and would support
the order-book and agreements_timeline sections once primary financials exist.

## Rule / tool observations
- For non-SEC foreign issuers (Hitachi, NTT, Siemens, Schneider, Samsung class), this environment's no-internet +
  SEC-only fetch path makes the brief's step 2 impossible unless issuer IR text was ingested beforehand. Worth a
  pre-batch ingest pass for non-SEC names on the queue.
- `companies` flags the CIK as qualifying (queue note "qualifies by company_cik"), but the CIK is dormant since
  2025 — a CIK alone does not mean fetchable SEC results.

## Notion line
2026-12-05 20:31 CT · Hitachi · companies · standard · PACK · PARKED · Pack e76366ce built (588 distinct headlines) but no verbatim Hitachi results text is reachable: EDGAR has no filing since 2025-01-31 and artifacts hold no Hitachi IR release, so the queue row is set to thin.
