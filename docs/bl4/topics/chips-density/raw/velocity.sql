-- Run read-only via mcp__Supabase__execute_sql on 2026-12-03 (project ycadmmngkdhvpcsrcuaq).
-- Scope: Sector Chips & Density (pack scope.rule: signals.domain_tags contains the domain, or a subdomain_tags entry starts with the domain code and a dot).
with s as (
  select distinct on (coalesce(sg.artifact_id::text, sg.id::text))
    date_trunc('month', coalesce(sg.event_date, sg.fired_at::date))::date as m, sg.conviction, coalesce(sg.framing, '') as framing
  from public.signals sg
  where coalesce(sg.review_status, '') <> 'rejected'
    and (sg.domain_tags ? 'D1' or exists (select 1 from jsonb_array_elements_text(sg.subdomain_tags) t where t like 'D1.%'))
    and coalesce(sg.event_date, sg.fired_at::date) >= date '2026-07-01'
    and coalesce(sg.event_date, sg.fired_at::date) <  date_trunc('month', date '2026-12-03')
  order by coalesce(sg.artifact_id::text, sg.id::text), sg.conviction
), w as (
  select m, case conviction when 'High' then 1.0 when 'Medium' then 0.5 else 0.25 end as wt,
    case when framing ~* '\m(shares?|stock|price target|ratings?|downgrade|upgrade|valuation|ipo|offering)\M' then 'market'
         when framing ~* '\m(orders?|contracts?|capacity|launch\w*|ship\w*|deliver\w*|results|revenue|plant|factory|deploy\w*|agreements?|partnerships?)\M' then 'operating'
         else 'other' end as theme
  from s)
select 'D1' scope, to_char(m, 'YYYY-MM') as mon, count(*) as raw, round(sum(wt), 2) as weighted,
  coalesce(round(sum(wt) filter (where theme = 'operating'), 2), 0) as operating,
  coalesce(round(sum(wt) filter (where theme = 'market'), 2), 0) as market,
  coalesce(round(sum(wt) filter (where theme = 'other'), 2), 0) as other
from w group by m order by m;

-- Result (2026-12-03):
-- 2026-07 raw 167 weighted 98.50  (operating 47.00 / market 12.50 / other 39.00)
-- 2026-08 raw 85  weighted 49.00  (28.00 / 5.00 / 16.00)
-- 2026-09 raw 264 weighted 140.50 (68.00 / 14.50 / 58.00)
-- 2026-10 raw 444 weighted 241.00 (109.50 / 24.50 / 107.00)
-- 2026-11 raw 414 weighted 236.00 (109.00 / 24.50 / 102.50)
-- July: 167 rows but the pack shows only 4 distinct artifacts for July (pre-artifact pipeline run), so July cannot
-- be counted once per source; the figure starts at August (4 rows). Later/earlier half ratio 2.52 => accelerating.
-- Months bucket on event_date (else fired_at), so they differ slightly from pack.velocity, which buckets on fired_at.

-- Companion query (Thread counts, last 90 days, fired_at >= 2026-12-03 - 90, distinct signals):
-- with s as (select sg.id, sg.subdomain_tags from public.signals sg where coalesce(sg.review_status,'') <> 'rejected'
--   and sg.fired_at >= date '2026-12-03' - 90 and (sg.domain_tags ? 'D1' or exists (select 1 from
--   jsonb_array_elements_text(sg.subdomain_tags) t where t like 'D1.%')))
-- select 'ALL', count(*) from s union all select t, count(distinct s.id) from s cross join lateral
--   jsonb_array_elements_text(s.subdomain_tags) t where t like 'D1.%' group by 1 order by 2 desc;
-- ALL 1161; GPU Architecture & Roadmap 728; Competing Silicon & Merchant Accelerators 88;
-- Hyperscaler-Class Silicon & Custom Accelerators 45; Memory (HBM & Next-Gen) 36; Rack & Power Density Progression 35;
-- Inference-Class Silicon & Economics 31; Chip Allocation & Supply Politics 30; Advanced Packaging & Substrate Capacity 16.
