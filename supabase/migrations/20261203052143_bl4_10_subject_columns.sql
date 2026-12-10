-- BL4-10 (FDY-581) — non-company subjects for BL4 briefings: states (Lane B) and theaters/sectors (Lane C).
-- ADDITIVE ONLY. A merged PR is the approval to apply it (FDY-567 holds the DB Lane at authoring time).
--
-- Why: bl4_briefs and bl4_evidence_packs were keyed on company_uid (NOT NULL, FK to companies). A state or a
-- theme briefing has no company, so both tables gain a subject axis:
--   subject_type  text  'company' | 'jurisdiction' | 'theater' | 'sector'
--   subject_key   text  company_uid | 'US-VA' | theme code 'T-004' | domain code 'D1'
-- company_uid becomes nullable. A CHECK requires either company_uid or (subject_type, subject_key).
--
-- Data change (documented, in scope): every existing row is backfilled to subject_type='company',
-- subject_key=company_uid (21 bl4_briefs + 26 bl4_evidence_packs rows at authoring, 2026-12-03). No row is
-- removed; no existing value is changed. A BEFORE INSERT/UPDATE trigger fills the same two columns for any
-- future company row that leaves them empty, so the company scripts (record-g1, xcheck, bl4_build_pack) keep
-- working unchanged.
--
-- Views: v_bl4_signoff_queue and v_bl_director_queue gain three columns APPENDED at the end
-- (subject_type, subject_key, subject_label). Every existing column keeps its name, type, position and
-- expression; a state row (company_uid NULL) already appeared in both views with company = NULL — it now also
-- carries subject_label (company name, else spec.title, else subject_key). Each view is replaced only when
-- its deployed definition still matches the audited md5 (else the migration raises), and skipped when the
-- subject columns are already present (re-run).
--
-- Rollback (rename/restore, no destructive keyword needed for the views):
--   1. Re-run the two view bodies from 20261202210708_bl4_07_review_queue.sql §2 and
--      20261203011710_fdy579_director_room.sql §5 — CREATE OR REPLACE cannot drop columns, so instead:
--      alter view public.v_bl_director_queue rename to v_bl_director_queue_bl4_10;  (then recreate from §5)
--      alter view public.v_bl4_signoff_queue rename to v_bl4_signoff_queue_bl4_10;  (then recreate from §2)
--      and revoke all on the two renamed views from service_role.
--   2. alter table public.bl4_briefs disable trigger bl4_briefs_subject_fill;
--      alter table public.bl4_evidence_packs disable trigger bl4_evidence_packs_subject_fill;
--   3. Constraints and nullable columns can stay (they admit every pre-BL4-10 row). Restoring NOT NULL on
--      company_uid is only possible once no non-company row exists.
--
-- Verification (after apply):
--   select subject_type, count(*), count(*) filter (where subject_key = company_uid) same
--     from public.bl4_briefs group by 1;                       -- expect company | 21 | 21
--   select subject_type, count(*) from public.bl4_evidence_packs group by 1;  -- expect company | 26
--   select column_name from information_schema.columns where table_schema='public'
--     and table_name='v_bl4_signoff_queue' order by ordinal_position desc limit 3;  -- subject_label, subject_key, subject_type
--
-- Idempotent: IF NOT EXISTS / OR REPLACE / guarded DO blocks throughout.

-- ───────────────────────────── §1 columns ─────────────────────────────
alter table public.bl4_briefs         add column if not exists subject_type text;
alter table public.bl4_briefs         add column if not exists subject_key  text;
alter table public.bl4_evidence_packs add column if not exists subject_type text;
alter table public.bl4_evidence_packs add column if not exists subject_key  text;

alter table public.bl4_briefs         alter column company_uid drop not null;
alter table public.bl4_evidence_packs alter column company_uid drop not null;

comment on column public.bl4_briefs.subject_type is
  'BL4-10 (FDY-581): company | jurisdiction | theater | sector. Company rows are filled from company_uid.';
comment on column public.bl4_briefs.subject_key is
  'BL4-10 (FDY-581): company_uid, US-XX (briefings.jurisdiction_id), theme code (T-004) or domain code (D1).';
comment on column public.bl4_evidence_packs.subject_type is
  'BL4-10 (FDY-581): company | jurisdiction | theater | sector.';
comment on column public.bl4_evidence_packs.subject_key is
  'BL4-10 (FDY-581): company_uid, US-XX, theme code or domain code.';

-- ───────────────────────────── §2 backfill (documented data change) ─────────────────────────────
update public.bl4_briefs
   set subject_type = 'company', subject_key = company_uid
 where subject_type is null and company_uid is not null;
update public.bl4_evidence_packs
   set subject_type = 'company', subject_key = company_uid
 where subject_type is null and company_uid is not null;

-- ───────────────────────────── §3 fill trigger for future company rows ─────────────────────────────
create or replace function public.bl4_subject_fill()
returns trigger language plpgsql security invoker set search_path = '' as $$
begin
  if new.company_uid is not null and new.subject_type is null then
    new.subject_type := 'company';
  end if;
  if new.subject_type = 'company' and new.subject_key is null then
    new.subject_key := new.company_uid;
  end if;
  return new;
end $$;
comment on function public.bl4_subject_fill() is
  'BL4-10 (FDY-581): BEFORE INSERT/UPDATE on bl4_briefs and bl4_evidence_packs — a company row with no subject gets subject_type=company, subject_key=company_uid.';
revoke all on function public.bl4_subject_fill() from public, anon, authenticated;
grant execute on function public.bl4_subject_fill() to service_role;

do $$
begin
  if not exists (select 1 from pg_trigger where tgrelid = 'public.bl4_briefs'::regclass and tgname = 'bl4_briefs_subject_fill') then
    create trigger bl4_briefs_subject_fill before insert or update on public.bl4_briefs
      for each row execute function public.bl4_subject_fill();
  end if;
  if not exists (select 1 from pg_trigger where tgrelid = 'public.bl4_evidence_packs'::regclass and tgname = 'bl4_evidence_packs_subject_fill') then
    create trigger bl4_evidence_packs_subject_fill before insert or update on public.bl4_evidence_packs
      for each row execute function public.bl4_subject_fill();
  end if;
end $$;

-- ───────────────────────────── §4 constraints + indexes ─────────────────────────────
do $$
declare t text;
begin
  foreach t in array array['bl4_briefs','bl4_evidence_packs'] loop
    if not exists (select 1 from pg_constraint where conrelid = ('public.' || t)::regclass and conname = t || '_subject_type_chk') then
      execute format($f$alter table public.%I add constraint %I check
        (subject_type is null or subject_type in ('company','jurisdiction','theater','sector'))$f$, t, t || '_subject_type_chk');
    end if;
    if not exists (select 1 from pg_constraint where conrelid = ('public.' || t)::regclass and conname = t || '_subject_chk') then
      execute format($f$alter table public.%I add constraint %I check
        (company_uid is not null or (subject_type is not null and subject_key is not null))$f$, t, t || '_subject_chk');
    end if;
    if not exists (select 1 from pg_constraint where conrelid = ('public.' || t)::regclass and conname = t || '_company_subject_chk') then
      execute format($f$alter table public.%I add constraint %I check
        (subject_type is distinct from 'company' or (company_uid is not null and subject_key = company_uid))$f$,
        t, t || '_company_subject_chk');
    end if;
  end loop;
end $$;

create index if not exists bl4_briefs_subject_idx
  on public.bl4_briefs (subject_type, subject_key, created_at desc);
create index if not exists bl4_evidence_packs_subject_idx
  on public.bl4_evidence_packs (subject_type, subject_key, built_at desc);

-- ───────────────────────────── §5 views: append subject columns ─────────────────────────────
-- v_bl4_signoff_queue: body identical to 20261202210708 §2 (deployed md5 179bbe07bff017986b5eef57297bac8f)
-- with three columns appended. v_bl_director_queue: body identical to 20261210150705 (FDY-594, deployed md5
-- 9ecce0dd539512b5d7f32cf3d3a63fcf; FDY-579's aac9ee5166bd805e1d673747493f25de before it) with three columns
-- appended. FDY-594 updated this section on 2026-12-10 so applying BL4-10 does not revert director_state.
do $$
declare
  v_sq_has boolean := exists (select 1 from information_schema.columns where table_schema = 'public'
                               and table_name = 'v_bl4_signoff_queue' and column_name = 'subject_label');
  v_dq_has boolean := exists (select 1 from information_schema.columns where table_schema = 'public'
                               and table_name = 'v_bl_director_queue' and column_name = 'subject_label');
begin
  if not v_sq_has then
    if md5(pg_get_viewdef('public.v_bl4_signoff_queue'::regclass)) <> '179bbe07bff017986b5eef57297bac8f' then
      raise exception 'BL4-10: v_bl4_signoff_queue drifted from the audited BL4-07 body';
    end if;
    execute $v$
create or replace view public.v_bl4_signoff_queue
with (security_invoker = true) as
with base as (
  select
    b.id                                  as bl4_brief_id,
    b.company_uid,
    c.canonical_name                      as company,
    b.tier,
    b.as_of,
    b.version,
    b.briefing_id,
    case when b.spec->>'source' like 'template%' then 'template' else 'engine' end as source,
    b.g1_result,
    b.created_at                          as g1_passed_at,
    g3.result                             as g3_latest,
    g3.created_at                         as g3_checked_at,
    coalesce(jsonb_array_length(case when jsonb_typeof(g3.blockers) = 'array' then g3.blockers end), 0) as open_findings,
    s.approved                            as signoff_approved,
    s.signed_by,
    s.signed_at,
    b.card_html is not null               as card_ready,
    case
      when b.spec->>'source' like 'template%' then 0
      when exists (select 1 from public.bl4_briefs t
                    where t.company_uid = b.company_uid and t.spec->>'source' like 'template%') then 1
    end                                   as pin_rank,
    coalesce(b.subject_type, case when b.company_uid is not null then 'company' end) as subject_type,
    coalesce(b.subject_key, b.company_uid)                                            as subject_key,
    coalesce(c.canonical_name, nullif(b.spec->>'title', ''), b.subject_key)           as subject_label
  from public.bl4_briefs b
  left join public.companies c on c.company_uid = b.company_uid
  left join lateral (
    select r.result, r.created_at, r.blockers
    from public.briefing_reviews r
    where r.bl4_brief_id = b.id and r.gate = 'G3-XCHECK'
    order by r.created_at desc limit 1
  ) g3 on true
  left join public.briefing_signoff s on s.bl4_brief_id = b.id
  where b.g1_result = 'PASS' or b.spec->>'source' like 'template%'
)
select
  row_number() over (order by coalesce(signoff_approved, false), pin_rank nulls last, g1_passed_at, bl4_brief_id)
                                          as queue_position,
  bl4_brief_id, company_uid, company, tier, as_of, version, briefing_id, source,
  g1_result,
  g1_passed_at,
  coalesce(g3_latest, 'running')          as g3_result,
  g3_checked_at,
  open_findings,
  open_findings > 0                       as has_open_findings,
  coalesce(signoff_approved, false)       as signed,
  signed_by,
  signed_at,
  coalesce(signoff_approved, false) and g3_latest = 'FAIL'           as needs_relook,
  coalesce(signoff_approved, false) and coalesce(g3_latest, '') = 'PASS' as publishable,
  card_ready,
  pin_rank is not null                    as pinned,
  subject_type,
  subject_key,
  subject_label
from base
order by coalesce(signoff_approved, false), pin_rank nulls last, g1_passed_at, bl4_brief_id
$v$;
  end if;

  if not v_dq_has then
    -- FDY-594 (2026-12-10): the deployed body is now 20261210150705_fdy594_director_superseded.sql
    -- (md5 9ecce0dd539512b5d7f32cf3d3a63fcf); the FDY-579 md5 is still accepted for a fresh database.
    if md5(pg_get_viewdef('public.v_bl_director_queue'::regclass))
         not in ('aac9ee5166bd805e1d673747493f25de', '9ecce0dd539512b5d7f32cf3d3a63fcf') then
      raise exception 'BL4-10: v_bl_director_queue drifted from the audited FDY-579/FDY-594 body';
    end if;
    execute $v$
create or replace view public.v_bl_director_queue
with (security_invoker = true) as
select
  q.queue_position,
  q.bl4_brief_id,
  coalesce(nullif(b.spec->>'title', ''), q.company)  as title,
  q.company,
  q.company_uid,
  q.tier,
  q.as_of,
  q.version,
  q.briefing_id,
  q.source,
  q.g1_result,
  q.g1_passed_at,
  q.g3_result,
  q.g3_checked_at,
  q.open_findings,
  q.signed,
  q.signed_by,
  q.signed_at,
  q.card_ready,
  b.html is not null                                 as html_ready,
  l.status                                           as live_status,
  l.version                                          as live_version,
  l.published_at,
  coalesce(fb.open_count, 0)                         as open_feedback,
  coalesce(fb.total_count, 0)                        as total_feedback,
  fb.last_feedback_at,
  case
    when l.status = 'published' and l.version >= q.version then 'published'
    when l.version is not null and q.version < l.version     then 'superseded'
    when coalesce(fb.open_count, 0) > 0                     then 'changes_requested'
    when q.g3_result = 'PASS' and q.version = l.version     then 'ready'
    when q.g3_result = 'PASS'                               then 'not_in_library'
    when q.g3_result = 'FAIL'                               then 'fact_check_failed'
    when q.g3_result = 'ERROR'                              then 'fact_check_error'
    else 'awaiting_fact_check'
  end                                                as director_state,
  q.subject_type,
  q.subject_key,
  q.subject_label
from public.v_bl4_signoff_queue q
join public.bl4_briefs b on b.id = q.bl4_brief_id
left join public.briefings l on l.id = q.briefing_id
left join lateral (
  select count(*) filter (where f.status = 'open') as open_count,
         count(*)                                   as total_count,
         max(f.created_at)                          as last_feedback_at
  from public.bl_director_feedback f where f.bl4_brief_id = q.bl4_brief_id
) fb on true
$v$;
  end if;
end $$;

revoke all on table public.v_bl4_signoff_queue from public, anon, authenticated;
revoke all on table public.v_bl_director_queue from public, anon, authenticated;
grant select on table public.v_bl4_signoff_queue to service_role;
grant select on table public.v_bl_director_queue to service_role;

-- ───────────────────────────── verification gate ─────────────────────────────
do $$
declare n int; bad text;
begin
  select count(*) into n from public.bl4_briefs where company_uid is not null and (subject_type is distinct from 'company' or subject_key is distinct from company_uid);
  if n > 0 then raise exception 'BL4-10: % bl4_briefs company rows not backfilled', n; end if;
  select count(*) into n from public.bl4_evidence_packs where company_uid is not null and (subject_type is distinct from 'company' or subject_key is distinct from company_uid);
  if n > 0 then raise exception 'BL4-10: % bl4_evidence_packs company rows not backfilled', n; end if;
  if not exists (select 1 from information_schema.columns where table_schema = 'public' and table_name = 'v_bl4_signoff_queue' and column_name = 'subject_label')
     or not exists (select 1 from information_schema.columns where table_schema = 'public' and table_name = 'v_bl_director_queue' and column_name = 'subject_label') then
    raise exception 'BL4-10: queue views missing subject columns';
  end if;
  select string_agg(distinct table_name, ', ') into bad
    from information_schema.role_table_grants
   where table_schema = 'public' and table_name in ('v_bl4_signoff_queue', 'v_bl_director_queue', 'bl4_briefs', 'bl4_evidence_packs')
     and grantee in ('anon', 'authenticated');
  if bad is not null then raise exception 'BL4-10: anon/authenticated hold grants on %', bad; end if;
end $$;
