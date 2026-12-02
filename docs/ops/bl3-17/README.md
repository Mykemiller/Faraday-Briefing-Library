# BL3-17 (FDY-567) — company disclosure links

`scripts/companies/disclosures.mjs` + migration `20261201203401_bl3_17_company_disclosures.sql`.

## What was already there (the issue assumed none)

Measured 2026-12-01 14:45 CT on `ycadmmngkdhvpcsrcuaq`:

| Object | State | Fed by |
|---|---|---|
| `company_cik` | 527 companies (422 of the 1,977 mentioned in 30 days) | EDGAR CIK ingest (CC-EDGAR-CIK-INGEST-1.0) |
| `sec_filings` | 517,467 rows linked to a company; latest filing 2026-11-30 | pg_cron `sec-filings-refresh-daily` → `fn_sec_refresh_tracked_issuers()` (follows `company_cik`) |
| `sec_cik_ticker` | 10,432 rows (SEC `company_tickers.json`) | same ingest |
| `company_url_probe_log` | 394 mentioned companies with a found origin URL | earlier enrichment |

So SEC filings and SEC annual reports are **not copied** into `company_disclosures`; that would fork a
second source of truth that goes stale against the daily refresh. `v_company_disclosure_links` reads them
live, and a new `company_cik` row written by this script enrols the issuer in the daily refresh.
`companies.sec_cik` is not added; `v_company_identifiers.sec_cik` (10-digit) comes from `company_cik`.

## Rules the script enforces

| Rule | Code |
|---|---|
| Dry run by default; `--apply` writes | `parseArgs` |
| Order: mentioned-in-30-days by `mentions_30d` desc, then `artifact_count` desc, then the rest | `orderWork` |
| Website accepted only after a fetch returns 200 and title / og:site_name / application-name / og:title names the company (h1-only ⇒ review) | `verifyHomepage`, `textNamesCompany` |
| Website evidence order: SEC submissions `website` → Wikidata P856 (exact label/alias match) → `company_url_probe_log` | `processCompany` |
| CIK: existing → ticker exact in `sec_cik_ticker` with SEC title naming the company → Wikidata P5531 corroborated by SEC title → unique SEC-name match only with `hq_country`/`domicile_country` = US. Anything else ⇒ `review.csv` | `resolveCik` |
| Never overwrite a non-empty `website_url` / `ticker` / `ir_url` / `exchange`; differences ⇒ `review.csv` | `planCompanyUpdate` |
| IR page, IR annual report (non-SEC only) and ≤4 presentations come only from the verified homepage's own links (plus known IR CDNs); each link re-fetched for HTTP 200 | `findIrPage`, `harvestIrDocs`, `linkStatus` |
| Dates: day precision ⇒ `confidence high`; month/quarter stored as the 1st of the month/quarter-end month ⇒ `confidence medium`; year-only ⇒ `filed_at` null, `fiscal_year` set | `extractDocDate` |
| `review_state` and `ownership_public_private` are never changed | — |
| SEC: `data.sec.gov` only, ≤ 8 req/s, retries on 429/5xx; **no SEC call without `SEC_USER_AGENT`** (recorded as `sec_blocked`) | `secSubmissions`, `limiter(8)` |

## Outputs (under this folder)

`proposed.csv` / `applied.csv` (one row per company), `proposed-disclosures.csv`, `review.csv`,
`*-summary.json`, and `cursor.json` (advanced after every company on `--apply`; resume with
`--since-cursor`).

## Running

```bash
node scripts/companies/disclosures.mjs --limit 200 --dry-run
node scripts/companies/disclosures.mjs --limit 200 --apply --since-cursor   # after the migration is applied
```

Env: `SUPABASE_URL`, `SUPABASE_SERVICE_ROLE_KEY` (service_role JWT), optional `SEC_USER_AGENT`.

## Dry run — first 200 companies (2026-12-01 16:41 CT)

Three passes; the committed CSVs are the third. Nothing written to Supabase (migration not applied).

| Measure (top 200 by mentions_30d) | Before | Proposed after | Original target | Amended target (2026-12-01) |
|---|---|---|---|---|
| `website_url` filled | 86 (43%) | 139 (69.5%) — 53 new, all verified 200 + page names company | 90% | ≥ 65% |
| `company_cik` | 101 | 116 (+15 unambiguous) | every SEC filer | every unambiguous SEC filer |
| Public with an IR page | — | 63 of 142 | — | — |
| Public with a latest investor presentation | 0 | 34 of 142 (24%) | 70% | ≥ 20% |
| Non-SEC Public with an IR annual report | 0 | 12 of 29 (41%; 16 rows) | 80% | ≥ 35% |
| Review rows (never written) | — | 76 (37 website, 23 Wikidata ambiguity, 9 ticker disagreement, 7 CIK) | — | — |

Pass 1 → 2 → 3 changes: a URL in the User-Agent tripped CDN bot rules (equinix.com 403) → plain UA;
same-named Wikidata entities are disambiguated only by which entity's own site verifies; Wikidata
candidates must carry an organisation property (pass 2 matched "Snowflake" to snowflake.torproject.org);
Wikidata ticker strings cleaned ("AVGO — NASDAQ" → "AVGO"); a ticker hit whose SEC title is an expansion
(IBM) is accepted only when Wikidata P5531 agrees.

**Targets amended 2026-12-01 19:59 CT (Myke: "Lower to measured").** Amended targets are floors set just under the measured dry run, so a regression fails them; raising them needs a search API or a browser-rendering fetcher (new vendor + secret).

Why the targets are not reachable with this design (honest read, not a tuning gap):
- **Bot walls.** ~31 of 200 have no candidate that returns 200 (oracle.com, vertiv.com, dell, blackstone, abc.xyz
  403 every non-browser client). The rule "200 + page names the company" cannot pass them without
  impersonating a browser, which this script will not do.
- **No search fallback.** Decision 5's "web search for `<name> official site`" needs a search API; none is
  provisioned. Wikidata covers large companies well and long-tail private companies poorly.
- **JS-rendered IR sites.** Presentations and annual reports on Q4/Notified/EQS-hosted IR pages are injected
  by script; static HTML shows no links. That caps presentations near ~25% of Public companies.
- **SEC `website` field** needs `SEC_USER_AGENT` (unset → 116 SEC calls skipped and counted `sec_blocked`).
  SEC filings themselves are unaffected: they are already in `sec_filings` (daily cron).

Run time: ~60 minutes per 200 companies at concurrency 8 (IR crawling dominates).
