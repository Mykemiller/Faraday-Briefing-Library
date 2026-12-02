-- BL4-07 (FDY-575) — rolling review queue for BL4 company briefings, with the G3 fact checker in parallel.
-- ADDITIVE ONLY: new nullable columns, one new index each, one new view, two new functions. Nothing is
-- removed or rewritten; v_briefing_signoff_queue and the existing briefing_signoff constraint are untouched.
--
-- Myke's flow (2 Dec 2026 14:51 CT): a briefing enters the queue the moment it has G1 PASS and a row in
-- bl4_briefs. The fact checker (gate 'G3-XCHECK', reviewer 'bl4-xcheck') runs in parallel; until it writes
-- a row the queue shows g3 = 'running'. Myke signs per briefing; a batch helper signs only rows whose G3 is
-- PASS. Publishable = signed AND latest G3 PASS. A sign-off given before the checker finished stands only if
-- the checker then passes; if it fails, the row shows needs_relook and is not publishable.
--
-- Objects
--   bl4_briefs.card_html, card_built_at          verification card stored beside the briefing
--   briefing_reviews.bl4_brief_id                which bl4_briefs row a G3-XCHECK row checked
--   briefing_signoff.bl4_brief_id                which bl4_briefs row Myke signed (unique when set)
--   v_bl4_signoff_queue                          the rolling queue (security_invoker, service_role only)
--   bl4_sign_brief(uuid, text, text)             sign one briefing (Myke)
--   bl4_sign_batch(uuid[], text, text)           sign the selected rows that have G3 PASS (Myke)
--
-- Why new link columns: two bl4_briefs rows can stand for the same (briefing, version) — the Corning
-- template and the engine's own Corning are both version 1 of the Corning briefing — so a gate verdict or a
-- sign-off has to name the bl4_briefs row it is about. The existing unique (briefing_id, version) on
-- briefing_signoff stays, so at most one of two such rows can be signed: one sign-off per briefing version.
--
-- Rollback (rename + revoke, per the production protocol; no destructive keyword in this file):
--   alter view public.v_bl4_signoff_queue rename to v_bl4_signoff_queue_retired_20261202;
--   revoke all on public.v_bl4_signoff_queue_retired_20261202 from service_role;
--   alter function public.bl4_sign_brief(uuid,text,text) rename to bl4_sign_brief_retired_20261202;
--   alter function public.bl4_sign_batch(uuid[],text,text) rename to bl4_sign_batch_retired_20261202;
--   revoke execute on function public.bl4_sign_brief_retired_20261202(uuid,text,text),
--     public.bl4_sign_batch_retired_20261202(uuid[],text,text) from service_role;
--   The three nullable columns can stay (nothing reads them once the view is retired).
--
-- Idempotent: IF NOT EXISTS / OR REPLACE throughout.

-- ───────────────────────────── §1 columns ─────────────────────────────
alter table public.bl4_briefs       add column if not exists card_html     text;
alter table public.bl4_briefs       add column if not exists card_built_at timestamptz;
alter table public.briefing_reviews add column if not exists bl4_brief_id  uuid references public.bl4_briefs (id);
alter table public.briefing_signoff add column if not exists bl4_brief_id  uuid references public.bl4_briefs (id);

create index if not exists briefing_reviews_bl4_brief_idx
  on public.briefing_reviews (bl4_brief_id, gate, created_at desc) where bl4_brief_id is not null;
create unique index if not exists briefing_signoff_bl4_brief_uq
  on public.briefing_signoff (bl4_brief_id) where bl4_brief_id is not null;

comment on column public.bl4_briefs.card_html is
  'BL4-07 (FDY-575): one-screen verification card (scripts/bl4/verification-card.mjs). Rebuilt when G3 lands.';
comment on column public.briefing_reviews.bl4_brief_id is
  'BL4-07 (FDY-575): the bl4_briefs row this review checked (set by the G3-XCHECK runner).';
comment on column public.briefing_signoff.bl4_brief_id is
  'BL4-07 (FDY-575): the bl4_briefs row Myke signed (bl4_sign_brief / bl4_sign_batch).';

-- ───────────────────────────── §2 v_bl4_signoff_queue ─────────────────────────────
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
    -- Corning goes first (Myke, 2 Dec 14:57 CT): a template row is pinned at the top; an engine row for a
    -- company that has a template row follows directly after it.
    case
      when b.spec->>'source' like 'template%' then 0
      when exists (select 1 from public.bl4_briefs t
                    where t.company_uid = b.company_uid and t.spec->>'source' like 'template%') then 1
    end                                   as pin_rank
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
  pin_rank is not null                    as pinned
from base
order by coalesce(signoff_approved, false), pin_rank nulls last, g1_passed_at, bl4_brief_id;

comment on view public.v_bl4_signoff_queue is
  'BL4-07 (FDY-575): every BL4 briefing at G1 PASS (plus the Myke-reviewed Corning template), as soon as it '
  'lands. Unsigned first; pinned Corning rows first among those; then oldest G1 pass first. g3_result = '
  'running until the fact checker writes its G3-XCHECK row. publishable = signed AND G3 PASS; needs_relook = '
  'signed AND G3 FAIL.';

revoke all on table public.v_bl4_signoff_queue from public, anon, authenticated;
grant select on table public.v_bl4_signoff_queue to service_role;

-- ───────────────────────────── §3 sign-off helpers (Myke runs these) ─────────────────────────────
-- Sign one briefing. Allowed before the fact checker finishes; such a sign-off makes the row publishable
-- only once G3 passes. Returns {ok, bl4_brief_id, signoff_id, g3_result, publishable_now} or {ok:false, reason}.
create or replace function public.bl4_sign_brief(p_bl4_brief_id uuid, p_signed_by text default 'Myke', p_note text default null)
returns jsonb language plpgsql security invoker set search_path = '' as $$
declare
  v_b   public.bl4_briefs%rowtype;
  v_g3  text;
  v_id  uuid;
  v_other uuid;
begin
  select * into v_b from public.bl4_briefs where id = p_bl4_brief_id;
  if not found then return jsonb_build_object('ok', false, 'bl4_brief_id', p_bl4_brief_id, 'reason', 'not_found'); end if;
  if not (v_b.g1_result = 'PASS' or v_b.spec->>'source' like 'template%') then
    return jsonb_build_object('ok', false, 'bl4_brief_id', p_bl4_brief_id, 'reason', 'not_g1_pass');
  end if;
  if v_b.briefing_id is null then
    return jsonb_build_object('ok', false, 'bl4_brief_id', p_bl4_brief_id, 'reason', 'no_briefing_row');
  end if;
  select id into v_id from public.briefing_signoff where bl4_brief_id = p_bl4_brief_id;
  if v_id is not null then
    return jsonb_build_object('ok', true, 'bl4_brief_id', p_bl4_brief_id, 'signoff_id', v_id, 'already_signed', true);
  end if;
  select bl4_brief_id into v_other from public.briefing_signoff
   where briefing_id = v_b.briefing_id and version = v_b.version;
  if found then
    return jsonb_build_object('ok', false, 'bl4_brief_id', p_bl4_brief_id, 'reason', 'version_already_signed',
                              'signed_bl4_brief_id', v_other);
  end if;
  insert into public.briefing_signoff (briefing_id, version, approved, signed_by, note, bl4_brief_id)
  values (v_b.briefing_id, v_b.version, true, coalesce(nullif(btrim(p_signed_by), ''), 'Myke'), p_note, p_bl4_brief_id)
  returning id into v_id;
  select r.result into v_g3 from public.briefing_reviews r
   where r.bl4_brief_id = p_bl4_brief_id and r.gate = 'G3-XCHECK' order by r.created_at desc limit 1;
  return jsonb_build_object('ok', true, 'bl4_brief_id', p_bl4_brief_id, 'signoff_id', v_id,
                            'g3_result', coalesce(v_g3, 'running'), 'publishable_now', coalesce(v_g3, '') = 'PASS');
end $$;

-- Batch: sign the selected rows whose latest G3 is PASS; every other row is skipped with its reason.
create or replace function public.bl4_sign_batch(p_bl4_brief_ids uuid[], p_signed_by text default 'Myke', p_note text default null)
returns jsonb language plpgsql security invoker set search_path = '' as $$
declare
  v_id   uuid;
  v_g3   text;
  v_res  jsonb;
  v_signed  jsonb := '[]'::jsonb;
  v_skipped jsonb := '[]'::jsonb;
begin
  foreach v_id in array coalesce(p_bl4_brief_ids, '{}'::uuid[]) loop
    select r.result into v_g3 from public.briefing_reviews r
     where r.bl4_brief_id = v_id and r.gate = 'G3-XCHECK' order by r.created_at desc limit 1;
    if coalesce(v_g3, '') <> 'PASS' then
      v_skipped := v_skipped || jsonb_build_object('bl4_brief_id', v_id, 'reason', 'g3_' || lower(coalesce(v_g3, 'running')));
      continue;
    end if;
    v_res := public.bl4_sign_brief(v_id, p_signed_by, p_note);
    if (v_res->>'ok')::boolean then v_signed := v_signed || v_res;
    else v_skipped := v_skipped || v_res; end if;
  end loop;
  return jsonb_build_object('signed', v_signed, 'skipped', v_skipped,
                            'signed_count', jsonb_array_length(v_signed), 'skipped_count', jsonb_array_length(v_skipped));
end $$;

revoke all on function public.bl4_sign_brief(uuid, text, text) from public, anon, authenticated;
revoke all on function public.bl4_sign_batch(uuid[], text, text) from public, anon, authenticated;
grant execute on function public.bl4_sign_brief(uuid, text, text) to service_role;
grant execute on function public.bl4_sign_batch(uuid[], text, text) to service_role;

-- ───────────────────────────── verification gate ─────────────────────────────
do $$
declare bad text;
begin
  if to_regclass('public.v_bl4_signoff_queue') is null then raise exception 'BL4-07: view missing'; end if;
  if to_regclass('public.v_briefing_signoff_queue') is null then raise exception 'BL4-07: old queue view missing'; end if;
  select string_agg(distinct table_name, ', ') into bad
    from information_schema.role_table_grants
   where table_schema = 'public' and table_name = 'v_bl4_signoff_queue' and grantee in ('anon', 'authenticated');
  if bad is not null then raise exception 'BL4-07: anon/authenticated hold grants on %', bad; end if;
  if has_function_privilege('anon', 'public.bl4_sign_brief(uuid,text,text)', 'execute')
     or has_function_privilege('authenticated', 'public.bl4_sign_batch(uuid[],text,text)', 'execute') then
    raise exception 'BL4-07: sign-off helpers are executable by anon/authenticated';
  end if;
end $$;
