-- Run read-only via mcp__Supabase__execute_sql on 2026-12-03 (project ycadmmngkdhvpcsrcuaq).
-- Scope: Theater T-004 (pack scope.rule: signals.theme_tags names the theme, or a subdomain_tags entry maps to it via faraday_subdomains.theme_tags).
with s as (
  select distinct on (coalesce(sg.artifact_id::text, sg.id::text))
    date_trunc('month', coalesce(sg.event_date, sg.fired_at::date))::date as m, sg.conviction, coalesce(sg.framing, '') as framing
  from public.signals sg
  where coalesce(sg.review_status, '') <> 'rejected'
    and (sg.theme_tags ? 'T-004' or exists (select 1 from jsonb_array_elements_text(sg.subdomain_tags) t
                     join public.faraday_subdomains f on f.subdomain_code = t where f.theme_tags ? 'T-004'))
    and coalesce(sg.event_date, sg.fired_at::date) >= date '2026-07-01'
    and coalesce(sg.event_date, sg.fired_at::date) <  date_trunc('month', date '2026-12-03')
  order by coalesce(sg.artifact_id::text, sg.id::text), sg.conviction
), w as (
  select m, case conviction when 'High' then 1.0 when 'Medium' then 0.5 else 0.25 end as wt,
    case when framing ~* '\m(shares?|stock|price target|ratings?|downgrade|upgrade|valuation|ipo|offering)\M' then 'market'
         when framing ~* '\m(orders?|contracts?|capacity|launch\w*|ship\w*|deliver\w*|results|revenue|plant|factory|deploy\w*|agreements?|partnerships?)\M' then 'operating'
         else 'other' end as theme
  from s)
select 'T-004' scope, to_char(m, 'YYYY-MM') as mon, count(*) as raw, round(sum(wt), 2) as weighted,
  coalesce(round(sum(wt) filter (where theme = 'operating'), 2), 0) as operating,
  coalesce(round(sum(wt) filter (where theme = 'market'), 2), 0) as market,
  coalesce(round(sum(wt) filter (where theme = 'other'), 2), 0) as other
from w group by m order by m;

-- Result (2026-12-03):
-- 2026-07 raw 203 weighted 104.50 (operating 38.00 / market 1.00 / other 65.50)
-- 2026-08 raw 51  weighted 26.50  (14.00 / 1.00 / 11.50)
-- 2026-09 raw 308 weighted 163.00 (67.00 / 21.50 / 74.50)
-- 2026-10 raw 550 weighted 297.50 (129.00 / 24.00 / 144.50)
-- 2026-11 raw 487 weighted 268.50 (122.50 / 13.00 / 133.00)
-- July check: 203 rows, only 4 carry an artifact_id; fired over 2026-07-04 and 2026-07-20..29 (a pre-artifact
-- pipeline run). They cannot be de-duplicated per artifact, so the figure starts at August (4 rows).

-- Companion query (taxonomy counts, last 90 days, fired_at >= 2026-12-03 - 90):
-- all in-scope signals 1383; Hyperscaler Activity 609 (Big 5 Capex & Campus Announcements 499; Build-vs-Lease & Colocation Strategy 56);
-- Real Estate & Site Selection 556 (Campus Portfolio Strategy & Build Models 164; International Markets 82);
-- M&A & Capital Markets 321 (PE & Infrastructure Fund Activity 110; GPU-Backed & Neocloud Financing 67; Private Credit & DC Debt Financing 45);
-- New Entrants 220 (Neocloud Infrastructure 57; AI Labs & Model Developers as Infrastructure Buyers 16).
