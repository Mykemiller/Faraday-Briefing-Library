-- BL3-17 (FDY-567) — company disclosure links: website, IR page, annual reports, investor presentations,
-- SEC filings. ADDITIVE ONLY (no DELETE/DROP/TRUNCATE). A merged PR is the approval to apply it.
--
-- Prior art this builds on (measured 2026-12-01 14:45 CT, ycadmmngkdhvpcsrcuaq) — the issue assumed none:
--   * public.company_cik (527 companies, PK company_uid+cik, confidence high|medium) is the CIK home.
--   * public.sec_filings (517,467 rows linked to a company) is refreshed daily by pg_cron
--     sec-filings-refresh-daily → fn_sec_refresh_tracked_issuers(), which follows company_cik.
--   * public.sec_cik_ticker (10,432 rows) is SEC's company_tickers.json, already loaded.
-- So this migration does NOT add companies.sec_cik and does NOT copy SEC filings into a new table
-- (that would fork two sources of truth and go stale against the daily refresh). Instead:
--   1. companies gets ir_url, exchange, identifiers_verified_at (website_url / ticker already exist).
--   2. company_disclosures holds documents that are NOT in sec_filings: IR-hosted annual reports
--      (non-SEC issuers) and investor presentations. Links + metadata only, never document bodies.
--   3. v_company_identifiers exposes sec_cik (10-digit, from company_cik) beside the company columns.
--   4. v_company_disclosure_links is the one reader: company_disclosures ∪ SEC annual reports ∪
--      24 months of SEC filings of the listed forms, straight from sec_filings.
--
-- Rollback (in this order):
--   drop view if exists public.v_company_disclosure_links; drop view if exists public.v_company_identifiers;
--   drop table if exists public.company_disclosures;
--   alter table public.companies drop column if exists identifiers_verified_at,
--     drop column if exists exchange, drop column if exists ir_url;
-- Idempotent: every statement is IF NOT EXISTS / OR REPLACE.

alter table public.companies
  add column if not exists ir_url text,
  add column if not exists exchange text,
  add column if not exists identifiers_verified_at timestamptz;

comment on column public.companies.ir_url is 'BL3-17: verified investor-relations page (HTTP 200, names investors).';
comment on column public.companies.exchange is 'BL3-17: primary listing exchange (Wikidata P414 or SEC submissions).';
comment on column public.companies.identifiers_verified_at is 'BL3-17: last time website/ticker/ir/exchange were verified by scripts/companies/disclosures.mjs.';

create table if not exists public.company_disclosures (
  id uuid primary key default gen_random_uuid(),
  company_uid text not null references public.companies(company_uid) on delete cascade,
  doc_type text not null check (doc_type in ('annual_report','investor_presentation','sec_filing')),
  form_type text check (form_type is null or form_type in ('10-K','10-Q','8-K','20-F','40-F','6-K','DEF 14A','S-1','F-1')),
  title text,
  url text not null,
  filed_at date,
  period_end date,
  fiscal_year int,
  publisher text,
  source text not null check (source in ('sec_edgar','company_ir','manual')),
  http_status int,
  verified_at timestamptz,
  confidence text check (confidence in ('high','medium','low')),
  created_at timestamptz not null default now(),
  unique (company_uid, url)
);

comment on table public.company_disclosures is
  'BL3-17 (FDY-567): one row per company document link (IR annual reports, investor presentations). Links and metadata only, never document bodies. SEC filings are read from sec_filings via v_company_disclosure_links.';

create index if not exists company_disclosures_company_type_filed_idx
  on public.company_disclosures (company_uid, doc_type, filed_at desc);

alter table public.company_disclosures enable row level security;

do $$ begin
  if not exists (select 1 from pg_policies where schemaname='public' and tablename='company_disclosures'
                  and policyname='company_disclosures_read') then
    create policy company_disclosures_read on public.company_disclosures
      for select to anon, authenticated using (true);
  end if;
end $$;

grant select on public.company_disclosures to anon, authenticated;
grant all on public.company_disclosures to service_role;

create or replace view public.v_company_identifiers with (security_invoker = true) as
select c.company_uid, c.canonical_name, c.ownership_public_private, c.website_url, c.ticker, c.exchange,
       c.ir_url, c.identifiers_verified_at,
       lpad(k.cik::text, 10, '0') as sec_cik, k.confidence as sec_cik_confidence, k.method as sec_cik_method
  from public.companies c
  left join lateral (
    select cik, confidence, method from public.company_cik kk
     where kk.company_uid = c.company_uid
     order by (kk.confidence = 'high') desc, kk.resolved_at desc nulls last
     limit 1) k on true;

create or replace view public.v_company_disclosure_links with (security_invoker = true) as
select d.company_uid, d.doc_type, d.form_type, d.title, d.url, d.filed_at, d.period_end, d.fiscal_year,
       d.publisher, d.source, d.confidence, d.verified_at
  from public.company_disclosures d
union all
-- Latest SEC annual report per company (10-K / 20-F / 40-F, originals only).
select a.company_uid, 'annual_report', a.form_type, a.form_type || ' ' || coalesce(a.report_period::text, a.filing_date::text),
       a.source_url, a.filing_date, a.report_period, extract(year from a.report_period)::int,
       'SEC EDGAR', 'sec_edgar', 'high', a.ingested_at
  from (select distinct on (f.company_uid) f.*
          from public.sec_filings f
         where f.company_uid is not null and f.form_type in ('10-K','20-F','40-F')
         order by f.company_uid, f.filing_date desc) a
union all
-- 24 months of SEC filings of the listed form types.
select f.company_uid, 'sec_filing', f.form_type, f.form_type || ' ' || coalesce(f.report_period::text, f.filing_date::text),
       f.source_url, f.filing_date, f.report_period, null::int,
       'SEC EDGAR', 'sec_edgar', 'high', f.ingested_at
  from public.sec_filings f
 where f.company_uid is not null
   and f.form_type in ('10-K','10-Q','8-K','20-F','40-F','6-K','DEF 14A','S-1','F-1')
   and f.filing_date >= (current_date - interval '24 months');

comment on view public.v_company_disclosure_links is
  'BL3-17: every disclosure link for a company — company_disclosures plus SEC annual reports and 24 months of SEC filings read live from sec_filings.';

-- Views read companies / company_cik / sec_filings, which are service-only to anon and authenticated
-- (measured 2026-12-01: no anon/authenticated SELECT on company_cik or sec_filings; companies has a
-- service-only policy). security_invoker keeps that posture, so grant the views to service_role only.
revoke all on public.v_company_identifiers, public.v_company_disclosure_links from anon, authenticated;
grant select on public.v_company_identifiers, public.v_company_disclosure_links to service_role;

-- Gate: objects exist and the view parses.
do $$ begin
  if to_regclass('public.company_disclosures') is null or to_regclass('public.v_company_disclosure_links') is null
     or to_regclass('public.v_company_identifiers') is null then
    raise exception 'BL3-17 gate failed: objects missing';
  end if;
  perform 1 from public.v_company_disclosure_links limit 1;
  perform 1 from public.v_company_identifiers limit 1;
end $$;
