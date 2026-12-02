# FDY-578 — evidence pack finds SEC filings by CIK

Measured 2026-12-02 13:49 CT (19:49 UTC) on `ycadmmngkdhvpcsrcuaq`.

- **Symptom:** in the BL4-05 pilot, Alphabet's pack (cmp_cafc7170ed01c2f5, pack 55bc7596-…) came back
  `thin`. It had 790 distinct headlines but `primary_documents` = 0 and `own_domain_items` = 0.
- **Cause:** CIK 1652044 is mapped in `company_cik` to two records, cmp_2931ec6494bb700e
  ("Google / Alphabet") and cmp_cafc7170ed01c2f5 ("Alphabet"). All 2,749 `sec_filings` rows sit on the
  first (161 of them 8-K/10-Q/10-K, the latest 2026-12-01). `bl4_build_pack` matched filings on
  company_uid only. Estate-wide, 15 `company_cik` pairs share a CIK; 4 companies in `bl4_company_queue`
  are affected.
- **Fix:** migration `20261202194907_bl4_build_pack_cik_primary.sql` patches the body by an asserted
  replace under an md5 guard (`f075014b…` → `767e63d5…`). Filings now match on company_uid OR the
  company's CIK. Separately, `companies.website_url` for cmp_cafc7170ed01c2f5 is set to https://abc.xyz
  (it was empty; the non-empty-overwrite rule doesn't apply), and Alphabet's queue row is set back to
  `queued`.
- **Verified:**
  - In a rolled-back test, Alphabet's pack came back `ok` with 12 primary filings (newest an 8-K dated
    2026-11-24) and 1 own-domain item.
  - After the apply: the body contains the CIK clause, `schema_migrations` logs the migration, and anon
    still has no execute.
- **Not changed:** the 2,749 filings stay on cmp_2931ec6494bb700e. The daily SEC refresh writes there,
  and moving the rows would fight the cron and that record's own links. Merging the duplicate records
  is a separate cleanup.
