-- FDY-594 — Director Room: a superseded version can no longer show as "ready".
--
-- Bug: v_bl_director_queue set director_state = 'ready' whenever the row's latest G3 was PASS, without
-- comparing the bl4_briefs version with the live briefings.version. All 14 'ready' rows on 2026-12-10 were
-- v1 rows whose briefing was already at v2, so every Publish click hit bl_director_publish's (correct)
-- version guard: "The version you read is no longer the version in the library." (reason version_mismatch).
--
-- Change: ONLY the director_state expression. Every column keeps its name, type, position and expression.
--   published          live row published at or above this version            (unchanged, first)
--   superseded         this version < live_version                            (NEW)
--   changes_requested  open reviewer feedback                                 (unchanged)
--   ready              G3 PASS AND version = live_version                     (was: G3 PASS)
--   not_in_library     G3 PASS but no live row at this version (ahead of it)  (NEW; 0 rows today)
--   fact_check_failed  G3 FAIL                                                (unchanged)
--   fact_check_error   G3 ERROR — written by the FDY-594 watchdog              (NEW)
--   awaiting_fact_check no G3 verdict yet                                     (unchanged, last)
-- bl_director_publish is NOT changed: its version guard is correct and stays the backstop.
-- No row in any table is written or removed; v1 rows stay exactly as they are.
--
-- Interplay: 20261203052143_bl4_10_subject_columns.sql (merged, not applied on 2026-12-10) replaces this
-- view only when its md5 matches the FDY-579 body. This file updates that migration's guard and body in
-- the same PR so it carries the new director_state when it is applied.
--
-- Rollback: re-run 20261203011710_fdy579_director_room.sql §5 (the CREATE OR REPLACE VIEW and its grants).
-- Same columns, so CREATE OR REPLACE restores it exactly (md5 aac9ee5166bd805e1d673747493f25de).

do $$
declare v_md5 text := md5(pg_get_viewdef('public.v_bl_director_queue'::regclass));
begin
  if exists (select 1 from information_schema.columns where table_schema = 'public'
               and table_name = 'v_bl_director_queue' and column_name = 'subject_label') then
    raise exception 'FDY-594: v_bl_director_queue already carries the BL4-10 subject columns; apply the updated BL4-10 body instead';
  end if;
  if v_md5 not in ('aac9ee5166bd805e1d673747493f25de') and pg_get_viewdef('public.v_bl_director_queue'::regclass) not like '%superseded%' then
    raise exception 'FDY-594: v_bl_director_queue drifted from the audited FDY-579 body (md5 %)', v_md5;
  end if;
end $$;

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
  end                                                as director_state
from public.v_bl4_signoff_queue q
join public.bl4_briefs b on b.id = q.bl4_brief_id
left join public.briefings l on l.id = q.briefing_id
left join lateral (
  select count(*) filter (where f.status = 'open') as open_count,
         count(*)                                   as total_count,
         max(f.created_at)                          as last_feedback_at
  from public.bl_director_feedback f where f.bl4_brief_id = q.bl4_brief_id
) fb on true;
comment on view public.v_bl_director_queue is
  'FDY-579 + FDY-594: the Collections Director Room queue = v_bl4_signoff_queue plus title, live status and '
  'reviewer feedback. director_state: published | superseded | changes_requested | ready | not_in_library | '
  'fact_check_failed | fact_check_error | awaiting_fact_check. Only version = live_version can be ready.';

revoke all on table public.v_bl_director_queue from public, anon, authenticated;
grant select on table public.v_bl_director_queue to service_role;

-- ───────────────────────────── verification gate ─────────────────────────────
do $$
declare n int;
begin
  select count(*) into n from public.v_bl_director_queue
   where director_state = 'ready' and version is distinct from live_version;
  if n > 0 then raise exception 'FDY-594: % ready rows are not at the live version', n; end if;
  select count(*) into n from public.v_bl_director_queue
   where director_state <> 'published' and live_version is not null and version < live_version
     and director_state <> 'superseded';
  if n > 0 then raise exception 'FDY-594: % rows below the live version are not superseded', n; end if;
  if exists (select 1 from information_schema.role_table_grants where table_schema = 'public'
               and table_name = 'v_bl_director_queue' and grantee in ('anon', 'authenticated')) then
    raise exception 'FDY-594: anon/authenticated hold grants on v_bl_director_queue';
  end if;
end $$;
