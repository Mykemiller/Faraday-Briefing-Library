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
