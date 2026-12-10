-- FDY-594 — G3 watchdog: a fact check that never finishes now surfaces in the Director Room.
--
-- Finding (2026-12-10): "g3_result = running" is not a state anyone writes. briefing_reviews.result only
-- admits PASS | FAIL; v_bl4_signoff_queue shows 'running' whenever a bl4_briefs row has NO G3-XCHECK row
-- yet. G3 itself is a session following docs/bl4/xcheck-runner.md — there is no automated runner and no
-- queue. So a brief whose check was never started looked "running" indefinitely (Intel v2: since
-- 2026-12-06 02:20 UTC, zero G3 rows).
--
-- What this adds (ADDITIVE; nothing removed):
--   1. briefing_reviews_result_check widened: result may also be 'ERROR', for gate G3-XCHECK only.
--      (Constraint replaced in one transaction; every existing row satisfies the new one.)
--   2. bl4_g3_watchdog — one ledger row per bl4_briefs row the watchdog acted on (RLS on, service_role only).
--   3. v_bl4_g3_pending — the G3 work list: current (not superseded, not published) queue rows with no G3
--      verdict, re-queued rows first. The G3 runner session takes its next brief from here.
--   4. bl4_g3_watchdog_tick(p_stuck interval default '60 minutes') — run every 15 minutes by pg_cron:
--        a. A current queue row with no G3 verdict whose wait (since the bl4_briefs row entered the queue,
--           i.e. bl4_briefs.created_at — no G3 row exists to date it from) exceeds p_stuck is RE-QUEUED
--           once: requeue_count = 1, requeued_at = now(); it moves to the top of v_bl4_g3_pending.
--        b. Still no verdict p_stuck after the re-queue: the watchdog writes a G3-XCHECK row with
--           result 'ERROR', reviewer 'bl4-g3-watchdog' and one blocker note. v_bl_director_queue shows it
--           as director_state 'fact_check_error' (open_findings = 1). It stays unpublishable.
--        c. A later real PASS/FAIL (newer created_at) supersedes the ERROR row; the ledger row is marked
--           resolved_at.
--      Superseded rows (version < live) and published rows are never touched. Idempotent: each stage
--      fires at most once per bl4_briefs row (ledger + requeue_count check).
--   5. pg_cron job 'bl4-g3-watchdog', */15 * * * *, pure SQL (no HTTP, no secrets).
--
-- Rollback (no destructive keyword needed):
--   select cron.unschedule('bl4-g3-watchdog');
--   alter function public.bl4_g3_watchdog_tick(interval) rename to bl4_g3_watchdog_tick_retired_20261210;
--   revoke execute on function public.bl4_g3_watchdog_tick_retired_20261210(interval) from service_role;
--   ERROR rows the watchdog wrote are identifiable by reviewer = 'bl4-g3-watchdog'; a later real verdict
--   supersedes them, so they can stay. Restoring the PASS|FAIL-only check is possible only once no ERROR
--   row remains (and is not needed for rollback).

-- ───────────────────────────── §1 widen the result check ─────────────────────────────
do $$
begin
  if not exists (select 1 from pg_constraint where conrelid = 'public.briefing_reviews'::regclass
                   and conname = 'briefing_reviews_result_check'
                   and pg_get_constraintdef(oid) like '%ERROR%') then
    alter table public.briefing_reviews drop constraint if exists briefing_reviews_result_check;
    alter table public.briefing_reviews add constraint briefing_reviews_result_check
      check (result in ('PASS', 'FAIL') or (result = 'ERROR' and gate = 'G3-XCHECK'));
  end if;
end $$;

-- ───────────────────────────── §2 ledger ─────────────────────────────
create table if not exists public.bl4_g3_watchdog (
  bl4_brief_id     uuid primary key references public.bl4_briefs (id),
  running_since    timestamptz not null,
  requeue_count    int not null default 0 check (requeue_count between 0 and 1),
  requeued_at      timestamptz,
  errored_at       timestamptz,
  error_review_id  uuid references public.briefing_reviews (id),
  resolved_at      timestamptz,
  resolved_result  text,
  updated_at       timestamptz not null default now()
);
comment on table public.bl4_g3_watchdog is
  'FDY-594: G3 watchdog ledger, one row per bl4_briefs row it acted on. requeue_count=1 = re-queued once '
  '(requeued_at); errored_at/error_review_id = the ERROR row it wrote after the second wait; resolved_at = a '
  'real PASS/FAIL arrived later. Written only by bl4_g3_watchdog_tick (pg_cron bl4-g3-watchdog, */15).';
alter table public.bl4_g3_watchdog enable row level security;
revoke all on table public.bl4_g3_watchdog from public, anon, authenticated;
grant select, insert, update on table public.bl4_g3_watchdog to service_role;
do $$
begin
  if not exists (select 1 from pg_policies where schemaname = 'public' and tablename = 'bl4_g3_watchdog'
                   and policyname = 'bl4_g3_watchdog_service_role_only') then
    create policy bl4_g3_watchdog_service_role_only on public.bl4_g3_watchdog
      for all to service_role using (true) with check (true);
  end if;
end $$;

-- ───────────────────────────── §3 work list ─────────────────────────────
create or replace view public.v_bl4_g3_pending
with (security_invoker = true) as
select
  b.id                                        as bl4_brief_id,
  c.canonical_name                            as company,
  coalesce(nullif(b.spec->>'title', ''), c.canonical_name) as title,
  b.version,
  l.version                                   as live_version,
  b.briefing_id,
  b.created_at                                as queued_at,
  coalesce(w.requeue_count, 0) + 1            as attempt,
  w.requeued_at,
  now() - coalesce(w.requeued_at, b.created_at) as waiting
from public.bl4_briefs b
left join public.companies c on c.company_uid = b.company_uid
left join public.briefings l on l.id = b.briefing_id
left join public.bl4_g3_watchdog w on w.bl4_brief_id = b.id
where (b.g1_result = 'PASS' or b.spec->>'source' like 'template%')
  and b.briefing_id is not null
  and not (l.status = 'published' and l.version >= b.version)
  and not (l.version is not null and b.version < l.version)
  and not exists (select 1 from public.briefing_reviews r where r.bl4_brief_id = b.id and r.gate = 'G3-XCHECK')
order by (w.requeued_at is not null) desc, coalesce(w.requeued_at, b.created_at), b.id;
comment on view public.v_bl4_g3_pending is
  'FDY-594: briefs waiting for a G3-XCHECK verdict (current version, not published, no G3 row). Re-queued '
  'rows (attempt 2) first. Take the next brief for docs/bl4/xcheck-runner.md from the top.';
revoke all on table public.v_bl4_g3_pending from public, anon, authenticated;
grant select on table public.v_bl4_g3_pending to service_role;

-- ───────────────────────────── §4 tick ─────────────────────────────
create or replace function public.bl4_g3_watchdog_tick(p_stuck interval default interval '60 minutes')
returns jsonb language plpgsql security invoker set search_path = '' as $$
declare
  v_requeued int := 0;
  v_errored  int := 0;
  v_resolved int := 0;
  v_rec      record;
  v_rid      uuid;
begin
  if p_stuck is null or p_stuck < interval '5 minutes' then
    raise exception 'FDY-594: p_stuck must be at least 5 minutes';
  end if;

  -- c. resolve: a real verdict newer than anything the watchdog wrote.
  with verdict as (
    select distinct on (w.bl4_brief_id) w.bl4_brief_id, x.result
      from public.bl4_g3_watchdog w
      join public.briefing_reviews x
        on x.bl4_brief_id = w.bl4_brief_id and x.gate = 'G3-XCHECK' and x.result in ('PASS', 'FAIL')
       and x.created_at > coalesce(w.errored_at, w.requeued_at, w.running_since)
     where w.resolved_at is null
     order by w.bl4_brief_id, x.created_at desc
  ), done as (
    update public.bl4_g3_watchdog w
       set resolved_at = now(), resolved_result = v.result, updated_at = now()
      from verdict v
     where w.bl4_brief_id = v.bl4_brief_id
    returning 1)
  select count(*) into v_resolved from done;

  -- b. second wait expired after the re-queue: write the ERROR verdict.
  for v_rec in
    select p.bl4_brief_id, b.briefing_id, b.version, b.company_uid, w.requeued_at, w.running_since
      from public.v_bl4_g3_pending p
      join public.bl4_briefs b on b.id = p.bl4_brief_id
      join public.bl4_g3_watchdog w on w.bl4_brief_id = p.bl4_brief_id
     where w.requeue_count = 1 and w.errored_at is null and w.requeued_at < now() - p_stuck
  loop
    insert into public.briefing_reviews (briefing_id, version, gate, reviewer, result, score, blockers, notes, bl4_brief_id)
    values (v_rec.briefing_id, v_rec.version, 'G3-XCHECK', 'bl4-g3-watchdog', 'ERROR', 1,
            jsonb_build_array(jsonb_build_object(
              'code', 'g3_stuck', 'verdict', 'error',
              'message', format('No G3 fact-check verdict %s after this version entered the queue (%s UTC) and %s after the '
                                'watchdog re-queued it (%s UTC). Run G3 for this brief per docs/bl4/xcheck-runner.md; '
                                'a new PASS/FAIL replaces this row.',
                                p_stuck, to_char(v_rec.running_since at time zone 'UTC', 'YYYY-MM-DD HH24:MI'),
                                p_stuck, to_char(v_rec.requeued_at at time zone 'UTC', 'YYYY-MM-DD HH24:MI')))),
            jsonb_build_object('bl4_brief_id', v_rec.bl4_brief_id, 'company_uid', v_rec.company_uid,
                               'watchdog', 'FDY-594', 'running_since', v_rec.running_since,
                               'requeued_at', v_rec.requeued_at, 'errored_at', now())::text,
            v_rec.bl4_brief_id)
    returning id into v_rid;
    update public.bl4_g3_watchdog
       set errored_at = now(), error_review_id = v_rid, updated_at = now()
     where bl4_brief_id = v_rec.bl4_brief_id;
    v_errored := v_errored + 1;
  end loop;

  -- a. first wait expired: re-queue once.
  with ins as (
    insert into public.bl4_g3_watchdog (bl4_brief_id, running_since, requeue_count, requeued_at)
    select p.bl4_brief_id, p.queued_at, 1, now()
      from public.v_bl4_g3_pending p
     where p.attempt = 1 and p.queued_at < now() - p_stuck
    on conflict (bl4_brief_id) do update
      set requeue_count = 1, requeued_at = now(), updated_at = now()
      where public.bl4_g3_watchdog.requeue_count = 0
    returning 1)
  select count(*) into v_requeued from ins;

  return jsonb_build_object('ok', true, 'at', now(), 'stuck_after', p_stuck::text,
                            'requeued', v_requeued, 'errored', v_errored, 'resolved', v_resolved,
                            'pending', (select count(*) from public.v_bl4_g3_pending));
end $$;
comment on function public.bl4_g3_watchdog_tick(interval) is
  'FDY-594: G3 watchdog, every 15 min (pg_cron bl4-g3-watchdog). No verdict p_stuck after queueing -> '
  're-queue once; still none p_stuck after the re-queue -> G3-XCHECK ERROR row with a blocker note. '
  'Superseded and published rows are skipped. service_role only.';
revoke all on function public.bl4_g3_watchdog_tick(interval) from public, anon, authenticated;
grant execute on function public.bl4_g3_watchdog_tick(interval) to service_role;

-- ───────────────────────────── §5 schedule ─────────────────────────────
do $$
begin
  if not exists (select 1 from cron.job where jobname = 'bl4-g3-watchdog') then
    perform cron.schedule('bl4-g3-watchdog', '*/15 * * * *', 'select public.bl4_g3_watchdog_tick()');
  end if;
end $$;

-- ───────────────────────────── verification gate ─────────────────────────────
do $$
begin
  if to_regclass('public.bl4_g3_watchdog') is null or to_regclass('public.v_bl4_g3_pending') is null
     or to_regprocedure('public.bl4_g3_watchdog_tick(interval)') is null then
    raise exception 'FDY-594: watchdog objects missing';
  end if;
  if not (select relrowsecurity from pg_class where oid = 'public.bl4_g3_watchdog'::regclass) then
    raise exception 'FDY-594: RLS not enabled on bl4_g3_watchdog';
  end if;
  if exists (select 1 from information_schema.role_table_grants where table_schema = 'public'
               and table_name in ('bl4_g3_watchdog', 'v_bl4_g3_pending') and grantee in ('anon', 'authenticated')) then
    raise exception 'FDY-594: anon/authenticated hold grants on watchdog objects';
  end if;
  if has_function_privilege('anon', 'public.bl4_g3_watchdog_tick(interval)', 'execute')
     or has_function_privilege('authenticated', 'public.bl4_g3_watchdog_tick(interval)', 'execute') then
    raise exception 'FDY-594: watchdog tick executable by anon/authenticated';
  end if;
  if not exists (select 1 from cron.job where jobname = 'bl4-g3-watchdog' and schedule = '*/15 * * * *' and active) then
    raise exception 'FDY-594: cron job bl4-g3-watchdog missing or inactive';
  end if;
  if exists (select 1 from public.v_bl4_g3_pending p join public.briefings l on l.id = p.briefing_id
              where p.version < l.version) then
    raise exception 'FDY-594: superseded rows leaked into v_bl4_g3_pending';
  end if;
end $$;
