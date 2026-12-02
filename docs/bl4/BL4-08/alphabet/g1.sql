-- G1 PASS for cmp_cafc7170ed01c2f5 (0 blockers)
with existing as (
  select b.id, b.version
  from public.briefings b
  where b.briefing_type = 'company' and b.company_id = 'cmp_cafc7170ed01c2f5' and b.tier = 'profile'
  order by (b.tier = 'standard') desc, b.updated_at desc, b.id
  limit 1
),
created as (
  insert into public.briefings (title, status, tier, briefing_type, company_id)
  select c.canonical_name, 'planned', 'profile', 'company', c.company_uid
  from public.companies c
  where c.company_uid = 'cmp_cafc7170ed01c2f5' and not exists (select 1 from existing)
  returning id, version
),
target as (
  select id, version from existing
  union all
  select id, version from created
)
insert into public.briefing_reviews (briefing_id, version, gate, reviewer, result, blockers, notes)
select t.id, t.version, 'G1-AUTO', 'bl4-g1', 'PASS', '[]'::jsonb, 'bl4 G1 · company_uid=cmp_cafc7170ed01c2f5 · as_of=2026-12-02 · tier=profile · body_words=523'
from target t
returning id, briefing_id, version, gate, result;
