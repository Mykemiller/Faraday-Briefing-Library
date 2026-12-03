-- BL4-10 (FDY-581) Lane C — evidence pack builder for theater (Theme) and sector (Domain) briefings.
-- ADDITIVE ONLY: one new function. A merged PR is the approval to apply it.
--
-- bl4_build_topic_pack(p_briefing_id uuid, p_persist boolean default true) returns jsonb
--   p_briefing_id = briefings.id of a row with briefing_type 'theater' or 'sector'.
--   Scope (which signals belong to the topic):
--     theater  briefings.theme_tags (e.g. {T-004}). A signal is in scope when signals.theme_tags names one of
--              the themes, OR one of its subdomain_tags is a faraday_subdomains row whose theme_tags names one
--              of the themes. (signals.theme_tags is empty on almost every row today; the subdomain map is
--              what actually carries the theme.)
--     sector   briefings.sector_id (e.g. D1). In scope when signals.domain_tags contains the domain, OR any
--              subdomain_tags entry starts with '<domain>.'. When the row also has thread_id, scope narrows
--              to signals whose subdomain_tags contains that thread.
--   Gathers, over the last 180 days (velocity over 12 months):
--     items             up to 150 signals, de-duplicated by headline (bl4_headline_key), High conviction first
--                       then most recent. Each: kind, title, url, date, publisher, conviction, framing (Faraday's
--                       own words, NOT a citable fact), domain/subdomain codes, company_uids, signal_id, artifact_id.
--     breakdowns        signals by subdomain (top 30, with display names), by domain, by conviction.
--     companies         top 25 companies tagged on in-scope signals: canonical_name, type, ticker, signal count,
--                       latest date and headline, and the latest BL4 company evidence-pack status if one exists.
--     velocity          signals and distinct artifacts per month for 12 months, zero-filled.
--     scope             themes / domain / subdomains that defined the scope (names + taglines).
--     related_briefings briefings rows (sector/thread/theater) that share the scope, for cross-linking.
--   status = 'thin' when usable_sources (distinct URLs of items that carry a title) < 15.
--   p_persist: insert into bl4_evidence_packs (subject_type = briefing_type, subject_key = theme code or
--   sector code) when the BL4-10 subject columns exist (20261203052143_bl4_10_subject_columns.sql); otherwise
--   the pack is returned with persisted=false.
--
-- Rollback (rename + revoke, per the production protocol):
--   alter function public.bl4_build_topic_pack(uuid, boolean) rename to bl4_build_topic_pack_retired_bl4_10;
--   revoke execute on function public.bl4_build_topic_pack_retired_bl4_10(uuid, boolean) from service_role;
--
-- Verification (after apply; p_persist=false writes nothing):
--   select p->>'status', p->'counts'->>'usable_sources', p->'counts'->>'signals_180d'
--     from (select public.bl4_build_topic_pack('4ec70963-92f9-45ee-afed-499f8a6feec9', false) p) x;
--   select has_function_privilege('anon', 'public.bl4_build_topic_pack(uuid,boolean)', 'execute');  -- false
--
-- Idempotent: CREATE OR REPLACE; revoke/grant are repeatable.

create or replace function public.bl4_build_topic_pack(p_briefing_id uuid, p_persist boolean default true)
returns jsonb language plpgsql security invoker set search_path = '' as $fn$
declare
  v_b        record;
  v_mode     text;
  v_key      text;
  v_themes   text[] := '{}';
  v_subs     text[] := '{}';
  v_dom      text;
  v_thread   text;
  v_from     date := current_date - 180;
  v_to       date := current_date;
  v_vfrom    date := (date_trunc('month', current_date) - interval '11 months')::date;
  v_ids12    uuid[];
  v_ids      uuid[];
  v_scope    jsonb;
  v_items    jsonb;
  v_bysub    jsonb;
  v_bydom    jsonb;
  v_byconv   jsonb;
  v_cos      jsonb;
  v_vel      jsonb;
  v_rel      jsonb;
  v_n180     int;
  v_nart     int;
  v_ndedup   int;
  v_ncos     int;
  v_usable   int;
  v_status   text;
  v_counts   jsonb;
  v_pack     jsonb;
  v_id       uuid;
  v_persisted boolean := false;
  v_persist_note text;
begin
  select b.id, b.title, b.briefing_type, b.tier, b.status, b.version, b.sector_id, b.thread_id, b.theme_tags
    into v_b
  from public.briefings b where b.id = p_briefing_id;
  if v_b.id is null then
    raise exception 'bl4_build_topic_pack: no briefings row %', p_briefing_id;
  end if;
  if v_b.briefing_type is distinct from 'theater' and v_b.briefing_type is distinct from 'sector' then
    raise exception 'bl4_build_topic_pack: briefing % is %, expected theater or sector', p_briefing_id, v_b.briefing_type;
  end if;

  if v_b.briefing_type = 'theater' then
    v_themes := coalesce(v_b.theme_tags, '{}');
    if cardinality(v_themes) = 0 then
      raise exception 'bl4_build_topic_pack: theater briefing % has no theme_tags', p_briefing_id;
    end if;
    v_mode := 'theme';
    v_key  := array_to_string(v_themes, '+');
    select coalesce(array_agg(s.subdomain_code order by s.subdomain_code), '{}') into v_subs
    from public.faraday_subdomains s where s.theme_tags ?| v_themes;
  else
    v_dom    := v_b.sector_id;
    v_thread := v_b.thread_id;
    if v_dom is null and v_thread is null then
      raise exception 'bl4_build_topic_pack: sector briefing % has neither sector_id nor thread_id', p_briefing_id;
    end if;
    v_dom  := coalesce(v_dom, split_part(v_thread, '.', 1));
    v_mode := case when v_thread is null then 'sector' else 'sector_thread' end;
    v_key  := v_dom;
    select coalesce(array_agg(s.subdomain_code order by s.subdomain_code), '{}') into v_subs
    from public.faraday_subdomains s
    where s.domain_code = v_dom and (v_thread is null or s.subdomain_code = v_thread);
  end if;

  -- ------------------------------------------------------------------ in-scope signals (12 months; 180-day subset)
  select coalesce(array_agg(s.id), '{}') into v_ids12
  from public.signals s
  where s.fired_at >= v_vfrom and s.fired_at < (v_to + 1)
    and coalesce(s.review_status, 'approved') <> 'rejected'
    and case v_mode
          when 'theme' then (s.theme_tags ?| v_themes or s.subdomain_tags ?| v_subs)
          when 'sector' then (s.domain_tags ? v_dom
                              or exists (select 1 from jsonb_array_elements_text(s.subdomain_tags) t(x) where t.x like v_dom || '.%'))
          else s.subdomain_tags ? v_thread
        end;

  select coalesce(array_agg(s.id), '{}') into v_ids
  from public.signals s where s.id = any(v_ids12) and s.fired_at >= v_from;
  v_n180 := cardinality(v_ids);

  -- ------------------------------------------------------------------ scope description
  v_scope := jsonb_build_object(
    'mode', v_mode,
    'themes', (select coalesce(jsonb_agg(jsonb_build_object('code', t.theme_code, 'name', t.name, 'tagline', t.tagline)
                                         order by t.theme_code), '[]'::jsonb)
               from public.faraday_themes t
               where t.theme_code = any(case when v_mode = 'theme' then v_themes else coalesce(v_b.theme_tags, '{}') end)),
    'domain', (select jsonb_build_object('code', d.domain_code, 'name', d.domain_name, 'type', d.domain_type, 'short_desc', d.short_desc)
               from public.faraday_domains d where d.domain_code = v_dom),
    'thread', v_thread,
    'subdomains', (select coalesce(jsonb_agg(jsonb_build_object('code', s.subdomain_code, 'name', s.display_name)
                                             order by s.subdomain_code), '[]'::jsonb)
                   from public.faraday_subdomains s where s.subdomain_code = any(v_subs)),
    'rule', case v_mode
              when 'theme' then 'signals.theme_tags names a theme, or signals.subdomain_tags holds a subdomain whose faraday_subdomains.theme_tags names a theme'
              when 'sector' then 'signals.domain_tags contains the domain, or a subdomain_tags entry starts with "<domain>."'
              else 'signals.subdomain_tags contains the thread' end);

  -- ------------------------------------------------------------------ items (180 days, de-duplicated by headline)
  with base as (
    select s.id as signal_id, s.artifact_id, s.fired_at, s.conviction, s.framing,
           s.domain_tags, s.subdomain_tags, s.company_tags,
           a.signal_envelope->>'title' as title, a.signal_envelope->>'publisher' as publisher,
           coalesce(a.source_url, s.source_url) as url,
           coalesce(s.event_date, (a.published_at at time zone 'UTC')::date, (s.fired_at at time zone 'UTC')::date) as d
    from public.signals s
    left join public.artifacts a on a.artifact_id = s.artifact_id
    where s.id = any(v_ids)
  ),
  keyed as (
    select b.*,
           coalesce(public.bl4_headline_key(b.title, b.publisher), b.artifact_id::text, b.signal_id::text) as hk,
           (coalesce(b.url, '') ilike '%news.google.com%') as is_google
    from base b
  ),
  dedup as (
    select * from (
      select k.*, row_number() over (partition by hk order by is_google, (conviction = 'High') desc, fired_at desc, signal_id) as rn
      from keyed k) x
    where rn = 1
  ),
  kept as (
    select * from dedup
    where nullif(url, '') is not null
    order by (conviction = 'High') desc, d desc nulls last, fired_at desc, signal_id
    limit 150
  )
  select (select count(*) from dedup),
         (select count(distinct artifact_id) from base where artifact_id is not null),
         coalesce(jsonb_agg(jsonb_build_object(
           'kind', 'signal', 'title', k.title, 'url', k.url, 'date', k.d, 'publisher', k.publisher,
           'conviction', k.conviction, 'framing', left(k.framing, 300),
           'domains', k.domain_tags, 'subdomains', k.subdomain_tags, 'company_uids', k.company_tags,
           'signal_id', k.signal_id, 'artifact_id', k.artifact_id)
           order by (k.conviction = 'High') desc, k.d desc nulls last, k.fired_at desc, k.signal_id), '[]'::jsonb)
    into v_ndedup, v_nart, v_items
  from kept k;

  -- ------------------------------------------------------------------ breakdowns
  select coalesce(jsonb_agg(jsonb_build_object('code', x.code, 'name', fs.display_name, 'signals', x.n)
                            order by x.n desc, x.code), '[]'::jsonb)
    into v_bysub
  from (select t.code, count(*) n
        from public.signals s, jsonb_array_elements_text(s.subdomain_tags) t(code)
        where s.id = any(v_ids) group by 1 order by 2 desc, 1 limit 30) x
  left join public.faraday_subdomains fs on fs.subdomain_code = x.code;

  select coalesce(jsonb_agg(jsonb_build_object('code', x.code, 'name', fd.domain_name, 'signals', x.n)
                            order by x.n desc, x.code), '[]'::jsonb)
    into v_bydom
  from (select t.code, count(*) n
        from public.signals s, jsonb_array_elements_text(s.domain_tags) t(code)
        where s.id = any(v_ids) group by 1) x
  left join public.faraday_domains fd on fd.domain_code = x.code;

  select coalesce(jsonb_object_agg(c, n), '{}'::jsonb) into v_byconv
  from (select coalesce(s.conviction, 'unset') c, count(*) n from public.signals s where s.id = any(v_ids) group by 1) x;

  -- ------------------------------------------------------------------ linked companies (light summaries)
  with tagged as (
    select t.uid, s.id, s.fired_at, s.artifact_id
    from public.signals s, jsonb_array_elements_text(s.company_tags) t(uid)
    where s.id = any(v_ids)
  ),
  agg as (
    select uid, count(distinct id) n, max(fired_at) last_at from tagged group by uid
  ),
  topc as (
    select * from agg order by n desc, last_at desc, uid limit 25
  )
  select (select count(*) from agg),
         coalesce(jsonb_agg(jsonb_build_object(
           'company_uid', tp.uid, 'name', c.canonical_name, 'company_type', c.company_type, 'ticker', c.ticker,
           'hq_country', c.hq_country, 'signals_180d', tp.n, 'latest_signal_date', (tp.last_at at time zone 'UTC')::date,
           'latest_headline', lh.title, 'latest_url', lh.url,
           'bl4_pack', case when ep.status is not null then jsonb_build_object('status', ep.status, 'built_at', ep.built_at,
                                                                               'usable_sources', ep.counts->'usable_sources') end)
           order by tp.n desc, tp.last_at desc, tp.uid), '[]'::jsonb)
    into v_ncos, v_cos
  from topc tp
  left join public.companies c on c.company_uid = tp.uid
  left join lateral (select a.signal_envelope->>'title' as title, coalesce(a.source_url, s.source_url) as url
                     from public.signals s left join public.artifacts a on a.artifact_id = s.artifact_id
                     where s.id = any(v_ids) and s.company_tags ? tp.uid
                     order by s.fired_at desc limit 1) lh on true
  left join lateral (select e.status, e.built_at, e.counts from public.bl4_evidence_packs e
                     where e.company_uid = tp.uid order by e.built_at desc limit 1) ep on true;

  -- ------------------------------------------------------------------ velocity (12 months, zero-filled)
  with m as (
    select date_trunc('month', s.fired_at at time zone 'UTC')::date as mm, count(*) n, count(distinct s.artifact_id) na
    from public.signals s where s.id = any(v_ids12) group by 1
  )
  select coalesce(jsonb_agg(jsonb_build_object('month', to_char(g, 'YYYY-MM'), 'signals', coalesce(m.n, 0),
                                               'distinct_artifacts', coalesce(m.na, 0)) order by g), '[]'::jsonb)
    into v_vel
  from generate_series(v_vfrom, date_trunc('month', current_date)::date, interval '1 month') g
  left join m on m.mm = g::date;

  -- ------------------------------------------------------------------ related briefings (same scope)
  select coalesce(jsonb_agg(jsonb_build_object('briefing_id', r.id, 'title', r.title, 'briefing_type', r.briefing_type,
                                               'status', r.status, 'sector_id', r.sector_id, 'thread_id', r.thread_id)
                            order by r.briefing_type, r.sector_id nulls last, r.thread_id nulls last, r.title), '[]'::jsonb)
    into v_rel
  from (select * from public.briefings r
        where r.id <> v_b.id
          and r.briefing_type in ('theater', 'sector', 'thread')
          and r.status in ('planned', 'published')
          and case when v_mode = 'theme' then (r.theme_tags && v_themes or r.sector_id = any(
                                                 select distinct s.domain_code from public.faraday_subdomains s
                                                 where s.subdomain_code = any(v_subs)))
                   else (r.sector_id = v_dom or r.thread_id like v_dom || '.%') end
        order by r.briefing_type, r.title
        limit 40) r;

  -- ------------------------------------------------------------------ usable sources, thin rule, counts
  select count(distinct i->>'url') into v_usable
  from jsonb_array_elements(v_items) i
  where nullif(i->>'url', '') is not null and nullif(i->>'title', '') is not null;

  v_status := case when v_usable < 15 then 'thin' else 'ok' end;

  v_counts := jsonb_build_object(
    'usable_sources', v_usable,
    'signals_180d', v_n180,
    'signals_12m', cardinality(v_ids12),
    'distinct_headlines_180d', v_ndedup,
    'distinct_artifacts_180d', v_nart,
    'items_in_pack', jsonb_array_length(v_items),
    'companies_tagged', v_ncos,
    'companies_in_pack', jsonb_array_length(v_cos),
    'subdomains_in_scope', cardinality(v_subs),
    'related_briefings', jsonb_array_length(v_rel),
    'caps', jsonb_build_object('items', 150, 'subdomain_breakdown', 30, 'companies', 25, 'related_briefings', 40, 'framing_chars', 300));

  v_pack := jsonb_build_object(
    'pack_version', 'bl4-topic-1',
    'subject_type', v_b.briefing_type, 'subject_key', v_key,
    'briefing_id', v_b.id, 'briefing_title', v_b.title, 'briefing_tier', v_b.tier, 'briefing_status', v_b.status,
    'window', jsonb_build_object('from', v_from, 'to', v_to, 'days', 180, 'velocity_from', v_vfrom, 'velocity_months', 12),
    'built_at', now(),
    'status', v_status,
    'thin_rule', 'thin when usable_sources < 15',
    'counts', v_counts,
    'scope', v_scope,
    'breakdowns', jsonb_build_object('by_subdomain', v_bysub, 'by_domain', v_bydom, 'by_conviction', v_byconv),
    'companies', v_cos,
    'velocity', v_vel,
    'related_briefings', v_rel,
    'items', v_items,
    'use', 'Counts, breakdowns and velocity are Faraday database aggregates (VRF for the figure only). framing is Faraday''s own reading of a signal, never a citable fact. Every factual claim must be cited to the primary text at an item url.');

  if p_persist then
    if exists (select 1 from information_schema.columns where table_schema = 'public'
                 and table_name = 'bl4_evidence_packs' and column_name = 'subject_type')
       and exists (select 1 from information_schema.columns where table_schema = 'public'
                 and table_name = 'bl4_evidence_packs' and column_name = 'company_uid' and is_nullable = 'YES') then
      execute 'insert into public.bl4_evidence_packs (company_uid, subject_type, subject_key, evidence_from, evidence_to, status, counts, pack)
               values (null, $1, $2, $3, $4, $5, $6, $7) returning id'
        into v_id using v_b.briefing_type, v_key, v_from, v_to, v_status, v_counts, v_pack;
      v_persisted := true;
    else
      v_persist_note := 'bl4_evidence_packs has no subject columns yet (apply 20261203052143_bl4_10_subject_columns.sql); not persisted';
    end if;
  end if;

  return jsonb_build_object('pack_id', v_id, 'persisted', v_persisted, 'persist_note', v_persist_note) || v_pack
         || jsonb_build_object('counts', v_counts || jsonb_build_object('pack_bytes', octet_length(v_pack::text)));
end $fn$;

revoke all on function public.bl4_build_topic_pack(uuid, boolean) from public, anon, authenticated;
grant execute on function public.bl4_build_topic_pack(uuid, boolean) to service_role;
comment on function public.bl4_build_topic_pack(uuid, boolean) is
  'BL4-10 (FDY-581) Lane C: evidence pack for a theater (Theme) or sector (Domain) briefing. In-scope signals 180d, breakdowns, linked companies, 12-month velocity, cited items. p_persist writes bl4_evidence_packs (subject_type = briefing_type).';

do $$
begin
  if has_function_privilege('anon', 'public.bl4_build_topic_pack(uuid,boolean)', 'execute')
     or has_function_privilege('authenticated', 'public.bl4_build_topic_pack(uuid,boolean)', 'execute') then
    raise exception 'BL4-10: bl4_build_topic_pack executable by anon/authenticated';
  end if;
end $$;
