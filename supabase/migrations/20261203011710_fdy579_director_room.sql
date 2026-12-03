-- FDY-579 — Collections Director Room: the human front end for the BL4 sign-off queue (BL4-07) and the
-- publish path (BL2-07). ADDITIVE ONLY: two new tables, one new view, four new functions, grants.
-- Nothing existing is altered: v_bl4_signoff_queue, bl4_sign_brief, briefing_signoff and
-- briefings_version_promote are reused exactly as they are.
--
-- Rules this file enforces in the database (the app enforces them too; this is the backstop):
--   * Only an authorized reviewer can act. bl_director_is_reviewer(email) = the estate owner
--     (estate_is_owner) OR an active, unexpired product_access row on product 'briefinglibrary' with
--     role 'director'. Both RPCs re-check it on every call; the app is never trusted to have checked.
--   * Only a reviewer's click publishes. bl_director_publish is EXECUTE-able by service_role only, takes
--     the reviewer's email and a literal 'PUBLISH' confirmation, and writes the sign-off through the
--     existing bl4_sign_brief (signed_by = the reviewer). No runner calls it; nothing schedules it.
--   * Publishable = BL4-07's rule: latest G3-XCHECK = PASS, and no open "changes requested" feedback.
--   * Idempotent: an advisory lock per briefing serializes concurrent clicks, and a partial unique index
--     allows ONE publish action per bl4_briefs row. A second call replays the first result.
--   * All-or-nothing: the RPC is one transaction. Any failure (e.g. the briefings CHECK on source_refs)
--     rolls back the sign-off with it.
--
-- Objects
--   bl_director_feedback      reviewer comments per bl4_briefs row (= per briefing version). status open
--                             => the item shows "changes requested". The pipeline reads this table with
--                             the service role and sets status='addressed' when it re-renders.
--   bl_director_actions       append-only ledger of reviewer clicks (publish / feedback), with result.
--   bl_director_is_reviewer   the allow-list check (security definer; reads product_access).
--   bl_director_publish       sign + publish one briefing (service_role only).
--   bl_director_feedback_add  store one feedback comment, idempotent per client key (service_role only).
--   v_bl_director_queue       v_bl4_signoff_queue + title, live status, feedback, director_state.
--
-- Publish mechanics for a BL4 row (bl4_briefs.version is the version the reviewer read):
--   1. If a staged briefings_versions draft exists at that version and it is ahead of the live row,
--      briefings_version_promote(briefing, version) — the BL2-07 path, which snapshots first.
--      Otherwise the live row must already be at that version (BL4 rows are written at the live version),
--      and briefings_version_snapshot(briefing, 'promote') takes the same rollback snapshot.
--   2. update briefings set status='published', published_at=now(), source_refs = (live source_refs when
--      present, else bl4_briefs.spec->'sources') where id = $1 and version = $2 and status <> 'published'.
--      The briefings CHECK requires non-empty source_refs on a published row; BL4 rows carry their
--      sources in the spec, so the spec's list is copied only when the live row has none.
--
-- Rollback (rename + revoke; no destructive keyword in this file):
--   alter view public.v_bl_director_queue rename to v_bl_director_queue_retired_20261203;
--   revoke all on public.v_bl_director_queue_retired_20261203 from service_role;
--   alter function public.bl_director_publish(uuid,text,text) rename to bl_director_publish_retired_20261203;
--   alter function public.bl_director_feedback_add(uuid,text,text,text) rename to bl_director_feedback_add_retired_20261203;
--   alter function public.bl_director_is_reviewer(text) rename to bl_director_is_reviewer_retired_20261203;
--   revoke execute on function public.bl_director_publish_retired_20261203(uuid,text,text),
--     public.bl_director_feedback_add_retired_20261203(uuid,text,text,text),
--     public.bl_director_is_reviewer_retired_20261203(text) from service_role;
--   The two tables can stay (RLS on, service_role only; nothing reads them once the functions retire).
--
-- Idempotent: IF NOT EXISTS / OR REPLACE throughout.

-- ───────────────────────────── §1 tables ─────────────────────────────
create table if not exists public.bl_director_feedback (
  id              uuid primary key default gen_random_uuid(),
  bl4_brief_id    uuid not null references public.bl4_briefs (id),
  briefing_id     uuid references public.briefings (id),
  version         int  check (version >= 1),
  reviewer_email  text not null check (btrim(reviewer_email) <> ''),
  comment         text not null check (length(btrim(comment)) between 1 and 10000),
  status          text not null default 'open' check (status in ('open', 'addressed')),
  idempotency_key text not null,
  created_at      timestamptz not null default now(),
  addressed_at    timestamptz,
  addressed_by    text,
  constraint bl_director_feedback_idem_uq unique (idempotency_key)
);
create index if not exists bl_director_feedback_brief_idx
  on public.bl_director_feedback (bl4_brief_id, created_at desc);
create index if not exists bl_director_feedback_open_idx
  on public.bl_director_feedback (briefing_id, version) where status = 'open';
comment on table public.bl_director_feedback is
  'FDY-579: Collections Director Room feedback, one row per reviewer comment on a bl4_briefs row (a '
  'briefing version). status=open marks the item "changes requested" and blocks publish. The BL4 pipeline '
  'reads open rows (service role) and sets status=addressed, addressed_at, addressed_by when it re-renders.';

create table if not exists public.bl_director_actions (
  id              uuid primary key default gen_random_uuid(),
  bl4_brief_id    uuid not null references public.bl4_briefs (id),
  action          text not null check (action in ('publish', 'feedback')),
  reviewer_email  text not null,
  result          jsonb not null,
  created_at      timestamptz not null default now()
);
-- ONE publish per bl4_briefs row, ever: the idempotency ledger.
create unique index if not exists bl_director_actions_one_publish_uq
  on public.bl_director_actions (bl4_brief_id) where action = 'publish';
create index if not exists bl_director_actions_brief_idx
  on public.bl_director_actions (bl4_brief_id, created_at desc);
comment on table public.bl_director_actions is
  'FDY-579: append-only ledger of Director Room clicks. At most one publish row per bl4_briefs row '
  '(partial unique index): a repeat publish replays the stored result instead of acting twice.';

alter table public.bl_director_feedback enable row level security;
alter table public.bl_director_actions  enable row level security;
revoke all on table public.bl_director_feedback from public, anon, authenticated;
revoke all on table public.bl_director_actions  from public, anon, authenticated;
grant select, insert, update on table public.bl_director_feedback to service_role;
grant select, insert         on table public.bl_director_actions  to service_role;
do $$
begin
  if not exists (select 1 from pg_policies where schemaname = 'public' and tablename = 'bl_director_feedback'
                   and policyname = 'bl_director_feedback_service_role_only') then
    create policy bl_director_feedback_service_role_only on public.bl_director_feedback
      for all to service_role using (true) with check (true);
  end if;
  if not exists (select 1 from pg_policies where schemaname = 'public' and tablename = 'bl_director_actions'
                   and policyname = 'bl_director_actions_service_role_only') then
    create policy bl_director_actions_service_role_only on public.bl_director_actions
      for all to service_role using (true) with check (true);
  end if;
end $$;

-- ───────────────────────────── §2 allow-list ─────────────────────────────
create or replace function public.bl_director_is_reviewer(p_email text)
returns boolean language sql stable security definer set search_path = '' as $$
  select coalesce(p_email is not null and btrim(p_email) <> '' and (
    public.estate_is_owner(p_email)
    or exists (
      select 1 from public.product_access a
      join public.estate_people p on p.id = a.person_id
      where p.email_normalised = lower(btrim(p_email))
        and a.product = 'briefinglibrary' and a.role = 'director' and a.status = 'active'
        and (a.expires_at is null or a.expires_at > now()))), false);
$$;
comment on function public.bl_director_is_reviewer(text) is
  'FDY-579: may this email act in the Collections Director Room? Estate owner, or product_access '
  '(briefinglibrary, role director, active, unexpired). Grant with estate_access_set (Myke).';

-- ───────────────────────────── §3 publish ─────────────────────────────
create or replace function public.bl_director_publish(p_bl4_brief_id uuid, p_reviewer_email text, p_confirm text)
returns jsonb language plpgsql security invoker set search_path = '' as $$
declare
  v_email  text := lower(btrim(coalesce(p_reviewer_email, '')));
  v_b      public.bl4_briefs%rowtype;
  v_live   public.briefings%rowtype;
  v_prior  jsonb;
  v_g3     text;
  v_sign   jsonb;
  v_n      int;
  v_res    jsonb;
  v_promoted boolean := false;
begin
  if not public.bl_director_is_reviewer(v_email) then
    return jsonb_build_object('ok', false, 'reason', 'not_authorized');
  end if;
  if p_confirm is distinct from 'PUBLISH' then
    return jsonb_build_object('ok', false, 'reason', 'not_confirmed');
  end if;

  -- Serialize concurrent clicks on the same briefing; the second waits, then replays.
  perform pg_advisory_xact_lock(hashtextextended('bl_director_publish:' || p_bl4_brief_id::text, 0));

  select result into v_prior from public.bl_director_actions
   where bl4_brief_id = p_bl4_brief_id and action = 'publish';
  if found then
    return v_prior || jsonb_build_object('replayed', true);
  end if;

  select * into v_b from public.bl4_briefs where id = p_bl4_brief_id;
  if not found then return jsonb_build_object('ok', false, 'reason', 'not_found'); end if;
  if v_b.briefing_id is null then return jsonb_build_object('ok', false, 'reason', 'no_briefing_row'); end if;

  select * into v_live from public.briefings where id = v_b.briefing_id for update;
  if not found then return jsonb_build_object('ok', false, 'reason', 'no_briefing_row'); end if;
  if v_live.status = 'published' and v_live.version >= v_b.version then
    return jsonb_build_object('ok', false, 'reason', 'already_published', 'briefing_id', v_b.briefing_id);
  end if;

  if exists (select 1 from public.bl_director_feedback f where f.bl4_brief_id = p_bl4_brief_id and f.status = 'open') then
    return jsonb_build_object('ok', false, 'reason', 'changes_requested');
  end if;

  select r.result into v_g3 from public.briefing_reviews r
   where r.bl4_brief_id = p_bl4_brief_id and r.gate = 'G3-XCHECK' order by r.created_at desc limit 1;
  if coalesce(v_g3, '') <> 'PASS' then
    return jsonb_build_object('ok', false, 'reason', 'g3_' || lower(coalesce(v_g3, 'running')));
  end if;

  if not (v_live.version = v_b.version
          or (v_b.version > v_live.version and exists (
                select 1 from public.briefings_versions d
                 where d.briefing_id = v_b.briefing_id and d.version = v_b.version and d.kind = 'draft'))) then
    return jsonb_build_object('ok', false, 'reason', 'version_mismatch',
                              'live_version', v_live.version, 'brief_version', v_b.version);
  end if;

  -- Sign-off, through BL4-07's helper, in the reviewer's name.
  v_sign := public.bl4_sign_brief(p_bl4_brief_id, v_email, 'Collections Director Room (FDY-579)');
  if not coalesce((v_sign->>'ok')::boolean, false) then
    return jsonb_build_object('ok', false, 'reason', coalesce(v_sign->>'reason', 'signoff_failed'), 'signoff', v_sign);
  end if;

  -- Promote (BL2-07 path) when a staged draft is ahead; otherwise snapshot the live row for rollback.
  if v_b.version > v_live.version then
    perform public.briefings_version_promote(v_b.briefing_id, v_b.version);
    v_promoted := true;
  else
    perform public.briefings_version_snapshot(v_b.briefing_id, 'promote');
  end if;

  update public.briefings b set
    status       = 'published',
    published_at = now(),
    source_refs  = case
                     when b.source_refs is null or b.source_refs in ('null'::jsonb, '[]'::jsonb, '{}'::jsonb)
                       then v_b.spec->'sources'
                     else b.source_refs end
  where b.id = v_b.briefing_id and b.version = v_b.version and b.status <> 'published';
  get diagnostics v_n = row_count;
  if v_n <> 1 then
    raise exception 'FDY-579: publish matched % rows for briefing % v% (expected 1)', v_n, v_b.briefing_id, v_b.version;
  end if;

  v_res := jsonb_build_object('ok', true, 'published', true, 'bl4_brief_id', p_bl4_brief_id,
                              'briefing_id', v_b.briefing_id, 'version', v_b.version,
                              'signoff_id', v_sign->>'signoff_id', 'promoted', v_promoted,
                              'reviewer', v_email, 'published_at', now());
  insert into public.bl_director_actions (bl4_brief_id, action, reviewer_email, result)
  values (p_bl4_brief_id, 'publish', v_email, v_res);
  return v_res;
end $$;
comment on function public.bl_director_publish(uuid, text, text) is
  'FDY-579: a reviewer''s Publish click. Re-checks the allow-list, requires p_confirm=''PUBLISH'', G3 PASS '
  'and no open feedback; signs via bl4_sign_brief, promotes or snapshots, flips status=published. One '
  'publish per bl4_briefs row; repeats replay. service_role only; no runner calls it.';

-- ───────────────────────────── §4 feedback ─────────────────────────────
create or replace function public.bl_director_feedback_add(p_bl4_brief_id uuid, p_reviewer_email text,
                                                          p_comment text, p_idempotency_key text)
returns jsonb language plpgsql security invoker set search_path = '' as $$
declare
  v_email text := lower(btrim(coalesce(p_reviewer_email, '')));
  v_txt   text := btrim(coalesce(p_comment, ''));
  v_key   text := btrim(coalesce(p_idempotency_key, ''));
  v_b     public.bl4_briefs%rowtype;
  v_id    uuid;
  v_res   jsonb;
begin
  if not public.bl_director_is_reviewer(v_email) then
    return jsonb_build_object('ok', false, 'reason', 'not_authorized');
  end if;
  if v_txt = '' then return jsonb_build_object('ok', false, 'reason', 'empty_comment'); end if;
  if length(v_txt) > 10000 then return jsonb_build_object('ok', false, 'reason', 'comment_too_long'); end if;
  if length(v_key) < 8 then return jsonb_build_object('ok', false, 'reason', 'bad_idempotency_key'); end if;

  select id into v_id from public.bl_director_feedback where idempotency_key = v_key;
  if found then
    return jsonb_build_object('ok', true, 'feedback_id', v_id, 'replayed', true);
  end if;

  select * into v_b from public.bl4_briefs where id = p_bl4_brief_id;
  if not found then return jsonb_build_object('ok', false, 'reason', 'not_found'); end if;
  if exists (select 1 from public.bl_director_actions a where a.bl4_brief_id = p_bl4_brief_id and a.action = 'publish') then
    return jsonb_build_object('ok', false, 'reason', 'already_published');
  end if;

  insert into public.bl_director_feedback (bl4_brief_id, briefing_id, version, reviewer_email, comment, idempotency_key)
  values (p_bl4_brief_id, v_b.briefing_id, v_b.version, v_email, v_txt, v_key)
  on conflict (idempotency_key) do nothing
  returning id into v_id;
  if v_id is null then
    select id into v_id from public.bl_director_feedback where idempotency_key = v_key;
    return jsonb_build_object('ok', true, 'feedback_id', v_id, 'replayed', true);
  end if;

  v_res := jsonb_build_object('ok', true, 'feedback_id', v_id, 'bl4_brief_id', p_bl4_brief_id,
                              'changes_requested', true, 'reviewer', v_email);
  insert into public.bl_director_actions (bl4_brief_id, action, reviewer_email, result)
  values (p_bl4_brief_id, 'feedback', v_email, v_res);
  return v_res;
end $$;
comment on function public.bl_director_feedback_add(uuid, text, text, text) is
  'FDY-579: a reviewer''s Provide-feedback submit. Stores the comment against the bl4_briefs row (open = '
  'changes requested); one row per client idempotency key. service_role only.';

-- ───────────────────────────── §5 queue view ─────────────────────────────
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
    when coalesce(fb.open_count, 0) > 0                     then 'changes_requested'
    when q.g3_result = 'PASS'                               then 'ready'
    when q.g3_result = 'FAIL'                               then 'fact_check_failed'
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
  'FDY-579: the Collections Director Room queue = v_bl4_signoff_queue plus title, live status and '
  'reviewer feedback. director_state: ready | awaiting_fact_check | fact_check_failed | changes_requested | published.';

revoke all on table public.v_bl_director_queue from public, anon, authenticated;
grant select on table public.v_bl_director_queue to service_role;

revoke all on function public.bl_director_is_reviewer(text) from public, anon, authenticated;
revoke all on function public.bl_director_publish(uuid, text, text) from public, anon, authenticated;
revoke all on function public.bl_director_feedback_add(uuid, text, text, text) from public, anon, authenticated;
grant execute on function public.bl_director_is_reviewer(text) to service_role;
grant execute on function public.bl_director_publish(uuid, text, text) to service_role;
grant execute on function public.bl_director_feedback_add(uuid, text, text, text) to service_role;

-- ───────────────────────────── verification gate ─────────────────────────────
do $$
declare bad text;
begin
  if to_regclass('public.v_bl_director_queue') is null then raise exception 'FDY-579: view missing'; end if;
  if to_regclass('public.v_bl4_signoff_queue') is null then raise exception 'FDY-579: BL4-07 view missing'; end if;
  if not (select relrowsecurity from pg_class where oid = 'public.bl_director_feedback'::regclass)
     or not (select relrowsecurity from pg_class where oid = 'public.bl_director_actions'::regclass) then
    raise exception 'FDY-579: RLS not enabled';
  end if;
  select string_agg(distinct table_name, ', ') into bad
    from information_schema.role_table_grants
   where table_schema = 'public'
     and table_name in ('bl_director_feedback', 'bl_director_actions', 'v_bl_director_queue')
     and grantee in ('anon', 'authenticated');
  if bad is not null then raise exception 'FDY-579: anon/authenticated hold grants on %', bad; end if;
  if has_function_privilege('anon', 'public.bl_director_publish(uuid,text,text)', 'execute')
     or has_function_privilege('authenticated', 'public.bl_director_publish(uuid,text,text)', 'execute')
     or has_function_privilege('anon', 'public.bl_director_feedback_add(uuid,text,text,text)', 'execute')
     or has_function_privilege('authenticated', 'public.bl_director_feedback_add(uuid,text,text,text)', 'execute')
     or has_function_privilege('anon', 'public.bl_director_is_reviewer(text)', 'execute')
     or has_function_privilege('authenticated', 'public.bl_director_is_reviewer(text)', 'execute') then
    raise exception 'FDY-579: director functions executable by anon/authenticated';
  end if;
  if public.bl_director_is_reviewer('nobody@example.invalid') then
    raise exception 'FDY-579: allow-list admits an unknown email';
  end if;
end $$;
