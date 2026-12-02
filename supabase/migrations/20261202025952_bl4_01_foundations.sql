-- BL4-01 (FDY-569) — briefing engine foundations: tables, entity clustering, evidence pack builder.
-- ADDITIVE ONLY (no destructive statements anywhere in this file). A merged PR is the approval to apply it.
--
-- Why: the old generator composes from public.signals by company tag. Corning has hundreds of artifacts
-- but one tagged Signal, and its name is split across several company rows in public.entities. Evidence
-- now comes from public.artifacts through every clustered alias.
--
-- Objects
--   tables    bl4_company_cluster, bl4_evidence_packs, bl4_company_queue, bl4_briefs, bl4_logos
--             (RLS on, one service_role-only policy each, no anon/authenticated grants — same as briefing_reviews)
--   functions bl4_norm_name(text), bl4_headline_key(text,text)   (immutable helpers)
--             bl4_cluster_companies() -> jsonb                    (fills bl4_company_cluster)
--             bl4_build_pack(text, int default 12) -> jsonb        (writes one bl4_evidence_packs row)
--
-- Re-runs: bl4_cluster_companies() upserts; it never removes rows. A match that later becomes ambiguous
-- stays until a reviewed migration retires it.
--
-- Rollback: see docs/bl4/BL4-01-rollback.md (rename + revoke, per the repo's production protocol; kept out
-- of this file so it contains no destructive keyword).
-- Idempotent: every statement is IF NOT EXISTS / OR REPLACE.

-- ---------------------------------------------------------------------------------------------- tables

create table if not exists public.bl4_company_cluster (
  company_uid text not null references public.companies(company_uid),
  entity_id   uuid not null references public.entities(entity_id),
  method      text not null check (method in ('name','alias','manual')),
  confidence  text not null check (confidence in ('high','medium','low')),
  created_at  timestamptz not null default now(),
  primary key (company_uid, entity_id)
);
create index if not exists bl4_company_cluster_entity_idx on public.bl4_company_cluster (entity_id);

create table if not exists public.bl4_evidence_packs (
  id            uuid primary key default gen_random_uuid(),
  company_uid   text not null references public.companies(company_uid),
  built_at      timestamptz not null default now(),
  evidence_from date not null,
  evidence_to   date not null,
  status        text not null check (status in ('ok','thin')),
  counts        jsonb not null default '{}'::jsonb,
  pack          jsonb not null default '{}'::jsonb
);
create index if not exists bl4_evidence_packs_company_idx on public.bl4_evidence_packs (company_uid, built_at desc);

create table if not exists public.bl4_company_queue (
  rank                    int,
  company_uid             text primary key references public.companies(company_uid),
  name                    text,
  distinct_headlines_2026 int,
  has_cik                 boolean,
  newsroom_url            text,
  status                  text not null default 'queued',
  attempts                int not null default 0,
  last_run                timestamptz,
  note                    text
);

create table if not exists public.bl4_briefs (
  id          uuid primary key default gen_random_uuid(),
  company_uid text not null references public.companies(company_uid),
  briefing_id uuid references public.briefings(id),
  version     int not null default 1,
  tier        text,
  as_of       date,
  spec        jsonb,
  html        text,
  g1_result   text,
  created_at  timestamptz not null default now()
);
create index if not exists bl4_briefs_company_idx on public.bl4_briefs (company_uid, created_at desc);

create table if not exists public.bl4_logos (
  company_uid text primary key references public.companies(company_uid),
  mime        text,
  data_base64 text,
  source_url  text,
  updated_at  timestamptz not null default now()
);

-- RLS + grants: service_role only, matching briefing_reviews.
alter table public.bl4_company_cluster enable row level security;
alter table public.bl4_evidence_packs  enable row level security;
alter table public.bl4_company_queue   enable row level security;
alter table public.bl4_briefs          enable row level security;
alter table public.bl4_logos           enable row level security;

revoke all on public.bl4_company_cluster, public.bl4_evidence_packs, public.bl4_company_queue,
  public.bl4_briefs, public.bl4_logos from anon, authenticated;
grant select, insert, update on public.bl4_company_cluster, public.bl4_evidence_packs, public.bl4_company_queue,
  public.bl4_briefs, public.bl4_logos to service_role;

do $$
declare t text;
begin
  foreach t in array array['bl4_company_cluster','bl4_evidence_packs','bl4_company_queue','bl4_briefs','bl4_logos'] loop
    if not exists (select 1 from pg_policies where schemaname='public' and tablename=t and policyname=t||'_service_role_only') then
      execute format('create policy %I on public.%I for all to service_role using (true) with check (true)',
                     t||'_service_role_only', t);
    end if;
  end loop;
end $$;

-- ---------------------------------------------------------------------------------------------- helpers

-- Company-name normaliser: lowercase, strip punctuation, strip trailing legal suffixes (repeatedly).
create or replace function public.bl4_norm_name(p text)
returns text language plpgsql immutable parallel safe set search_path = '' as $$
declare s text;
begin
  if p is null then return null; end if;
  s := lower(p);
  s := regexp_replace(s, '[^[:alnum:] ]+', ' ', 'g');
  s := btrim(regexp_replace(s, '\s+', ' ', 'g'));
  while s ~ ' (inc|incorporated|corp|corporation|co|ltd|plc|llc|group|holdings)$' loop
    s := regexp_replace(s, ' (inc|incorporated|corp|corporation|co|ltd|plc|llc|group|holdings)$', '');
  end loop;
  return nullif(s, '');
end $$;

-- Headline de-dup key: remove a trailing " - <Publisher>" (the publisher's own name when known; any short
-- trailing " - X" segment when the publisher is unknown, the Google News shape), then lowercase and
-- strip punctuation.
create or replace function public.bl4_headline_key(p_title text, p_publisher text)
returns text language plpgsql immutable parallel safe set search_path = '' as $$
declare s text := btrim(coalesce(p_title, ''));
begin
  if s = '' then return null; end if;
  if nullif(btrim(p_publisher), '') is not null
     and lower(right(s, length(btrim(p_publisher)) + 3)) = lower(' - ' || btrim(p_publisher)) then
    s := left(s, length(s) - length(btrim(p_publisher)) - 3);
  elsif nullif(btrim(p_publisher), '') is null then
    s := regexp_replace(s, ' - [^-]{2,60}$', '');
  end if;
  s := lower(s);
  s := regexp_replace(s, '[^[:alnum:] ]+', ' ', 'g');
  s := btrim(regexp_replace(s, '\s+', ' ', 'g'));
  return nullif(s, '');
end $$;

-- ---------------------------------------------------------------------------------------------- clustering

-- Matches company-type entities to companies on normalised canonical name ('name', confidence high) or
-- normalised alias ('alias', confidence medium). An entity that fits more than one company is NOT
-- matched; it is returned in the 'ambiguous' list for human review.
create or replace function public.bl4_cluster_companies()
returns jsonb language plpgsql security invoker set search_path = '' as $$
declare
  v_upserted int;
  v_result jsonb;
begin
  with co as (
    select company_uid, public.bl4_norm_name(canonical_name) n
    from public.companies
    where public.bl4_norm_name(canonical_name) is not null
  ),
  ent as (
    select entity_id, canonical_name, aliases
    from public.entities
    where entity_type::text = 'company'
  ),
  cand as (
    select e.entity_id, c.company_uid, 'name'::text as method
    from ent e join co c on c.n = public.bl4_norm_name(e.canonical_name)
    union
    select e.entity_id, c.company_uid, 'alias'::text
    from ent e cross join lateral unnest(coalesce(e.aliases, '{}'::text[])) a(alias)
    join co c on c.n = public.bl4_norm_name(a.alias)
  ),
  per_entity as (
    select entity_id,
           count(distinct company_uid) n_companies,
           min(company_uid) company_uid,
           bool_or(method = 'name') has_name
    from cand group by entity_id
  ),
  ins as (
    insert into public.bl4_company_cluster (company_uid, entity_id, method, confidence)
    select company_uid, entity_id,
           case when has_name then 'name' else 'alias' end,
           case when has_name then 'high' else 'medium' end
    from per_entity where n_companies = 1
    on conflict (company_uid, entity_id) do update
      set method = excluded.method, confidence = excluded.confidence
    returning 1
  )
  select count(*) into v_upserted from ins;

  with co as (
    select company_uid, canonical_name, public.bl4_norm_name(canonical_name) n
    from public.companies where public.bl4_norm_name(canonical_name) is not null
  ),
  ent as (
    select entity_id, canonical_name, aliases from public.entities where entity_type::text = 'company'
  ),
  cand as (
    select e.entity_id, e.canonical_name ename, c.company_uid, c.canonical_name cname
    from ent e join co c on c.n = public.bl4_norm_name(e.canonical_name)
    union
    select e.entity_id, e.canonical_name, c.company_uid, c.canonical_name
    from ent e cross join lateral unnest(coalesce(e.aliases, '{}'::text[])) a(alias)
    join co c on c.n = public.bl4_norm_name(a.alias)
  ),
  amb as (
    select entity_id, min(ename) entity_name,
           jsonb_agg(jsonb_build_object('company_uid', company_uid, 'name', cname) order by company_uid) companies
    from cand group by entity_id having count(distinct company_uid) > 1
  )
  select jsonb_build_object(
           'upserted', v_upserted,
           'cluster_rows', (select count(*) from public.bl4_company_cluster),
           'companies_clustered', (select count(distinct company_uid) from public.bl4_company_cluster),
           'ambiguous_count', (select count(*) from amb),
           'ambiguous', coalesce((select jsonb_agg(to_jsonb(amb) order by entity_name)
                                  from (select * from amb order by entity_name limit 500) amb), '[]'::jsonb))
    into v_result;
  return v_result;
end $$;

-- ---------------------------------------------------------------------------------------------- pack builder

create or replace function public.bl4_build_pack(p_company_uid text, p_months int default 12)
returns jsonb language plpgsql security invoker set search_path = '' as $$
declare
  v_name     text;
  v_domain   text;
  v_from     date := (current_date - make_interval(months => greatest(coalesce(p_months, 12), 1)))::date;
  v_to       date := current_date;
  v_entities uuid[];
  v_aliases  text[];
  v_linked   uuid[];
  v_fts      uuid[];
  v_ids      uuid[];
  v_items    jsonb;
  v_primary  jsonb;
  v_velocity jsonb;
  v_co       jsonb;
  v_bysrc    jsonb;
  v_distinct int;
  v_distinct_year int;
  v_prim     int;
  v_own      int;
  v_status   text;
  v_counts   jsonb;
  v_pack     jsonb;
  v_id       uuid;
begin
  select c.canonical_name,
         nullif(lower(regexp_replace(regexp_replace(coalesce(c.website_url, ''), '^https?://(www\.)?', '', 'i'),
                                     '[/:?#].*$', '')), '')
    into v_name, v_domain
  from public.companies c where c.company_uid = p_company_uid;
  if v_name is null then
    raise exception 'bl4_build_pack: unknown company_uid %', p_company_uid;
  end if;

  select coalesce(array_agg(cc.entity_id order by cc.entity_id), '{}'::uuid[])
    into v_entities
  from public.bl4_company_cluster cc where cc.company_uid = p_company_uid;

  select coalesce(array_agg(distinct x order by x), '{}'::text[]) into v_aliases
  from (
    select e.canonical_name x from public.entities e where e.entity_id = any(v_entities)
    union
    select unnest(coalesce(e.aliases, '{}'::text[])) from public.entities e where e.entity_id = any(v_entities)
  ) s where x is not null;

  -- Artifacts linked through any clustered entity, within the window.
  select coalesce(array_agg(distinct a.artifact_id), '{}'::uuid[]) into v_linked
  from public.artifact_entities ae
  join public.artifacts a on a.artifact_id = ae.artifact_id
  where ae.entity_id = any(v_entities)
    and coalesce(a.published_at, a.discovered_at) >= v_from
    and coalesce(a.published_at, a.discovered_at) < (v_to + 1);

  -- Artifacts whose full-text vector matches the canonical name as a phrase, within the window.
  -- The fts column is built with the 'english' config, which stems ("Corning" -> "corn"), so the GIN
  -- match is re-checked for the literal name on word boundaries in title, summary or raw content.
  select coalesce(array_agg(a.artifact_id), '{}'::uuid[]) into v_fts
  from public.artifacts a
  where a.fts @@ phraseto_tsquery('english', v_name)
    and coalesce(a.published_at, a.discovered_at) >= v_from
    and coalesce(a.published_at, a.discovered_at) < (v_to + 1)
    and concat_ws(' ', a.signal_envelope->>'title', a.signal_envelope->>'summary', a.raw_content)
        ~* ('\m' || regexp_replace(v_name, '([.*+?^${}()|\[\]\\])', '\\\1', 'g') || '\M');

  select coalesce(array_agg(distinct u), '{}'::uuid[]) into v_ids
  from unnest(v_linked || v_fts) u;

  -- Items: de-duplicate on headline key; prefer a direct URL over a news.google.com redirect, then earliest.
  with raw as (
    select a.artifact_id,
           coalesce(a.published_at, a.discovered_at) ts,
           a.source_type::text st,
           a.source_url url,
           a.signal_envelope->>'title' title,
           a.signal_envelope->>'publisher' publisher,
           coalesce(nullif(en.summary, ''), a.signal_envelope->>'summary') summary
    from public.artifacts a
    left join public.artifact_enrichments en on en.artifact_id = a.artifact_id
    where a.artifact_id = any(v_ids)
  ),
  keyed as (
    select r.*,
           coalesce(public.bl4_headline_key(r.title, r.publisher), r.artifact_id::text) hk,
           (coalesce(r.url, '') ilike '%news.google.com%') is_google
    from raw r
  ),
  ranked as (
    select k.*,
           row_number() over (partition by hk order by is_google, ts, artifact_id) rn,
           min(ts) over (partition by hk) first_ts
    from keyed k
  ),
  items as (
    select artifact_id, first_ts, st, url, title, publisher, summary
    from ranked where rn = 1
  )
  select coalesce(jsonb_agg(jsonb_build_object(
             'artifact_id', artifact_id,
             'date', (first_ts at time zone 'UTC')::date,
             'publisher', publisher,
             'title', title,
             'url', url,
             'summary', summary,
             'source_type', st) order by first_ts desc, artifact_id), '[]'::jsonb),
         count(*),
         count(*) filter (where extract(year from first_ts at time zone 'UTC') = extract(year from current_date)),
         count(*) filter (where v_domain is not null and (
             lower(regexp_replace(regexp_replace(coalesce(url, ''), '^https?://(www\.)?', '', 'i'), '[/:?#].*$', '')) = v_domain
             or lower(regexp_replace(regexp_replace(coalesce(url, ''), '^https?://', '', 'i'), '[/:?#].*$', '')) like '%.' || v_domain))
    into v_items, v_distinct, v_distinct_year, v_own
  from items;

  -- Velocity: distinct headlines per calendar month of the current year (zero-filled to this month).
  select coalesce(jsonb_agg(jsonb_build_object('month', to_char(m, 'YYYY-MM'),
                                               'distinct_headlines', coalesce(n, 0)) order by m), '[]'::jsonb)
    into v_velocity
  from generate_series(date_trunc('year', current_date)::date, date_trunc('month', current_date)::date,
                       interval '1 month') m
  left join (
    select date_trunc('month', (i->>'date')::date)::date mm, count(*) n
    from jsonb_array_elements(v_items) i
    group by 1
  ) v on v.mm = m::date;

  -- Primary documents: latest 12 SEC 8-K / 10-Q / 10-K.
  select coalesce(jsonb_agg(to_jsonb(p) order by p.filing_date desc), '[]'::jsonb), count(*)
    into v_primary, v_prim
  from (
    select s.form_type, s.filing_date, s.title, s.source_url, s.accession_number
    from public.sec_filings s
    where s.company_uid = p_company_uid and s.form_type in ('8-K','10-Q','10-K')
    order by s.filing_date desc, s.accession_number desc
    limit 12
  ) p;

  -- Co-mentions: other clustered companies sharing artifacts in the raw set.
  select coalesce(jsonb_agg(to_jsonb(x) order by x.shared_artifacts desc, x.company_uid), '[]'::jsonb)
    into v_co
  from (
    select cc.company_uid, c.canonical_name as name, count(distinct ae.artifact_id) shared_artifacts
    from public.artifact_entities ae
    join public.bl4_company_cluster cc on cc.entity_id = ae.entity_id
    join public.companies c on c.company_uid = cc.company_uid
    where ae.artifact_id = any(v_ids) and cc.company_uid <> p_company_uid
    group by cc.company_uid, c.canonical_name
    order by count(distinct ae.artifact_id) desc, cc.company_uid
    limit 25
  ) x;

  select coalesce(jsonb_object_agg(st, n), '{}'::jsonb) into v_bysrc
  from (select a.source_type::text st, count(*) n from public.artifacts a
        where a.artifact_id = any(v_ids) group by 1) s;

  v_status := case when (v_prim = 0 and v_own = 0) or v_distinct < 25 then 'thin' else 'ok' end;

  v_counts := jsonb_build_object(
    'raw_artifacts', cardinality(v_ids),
    'linked_artifacts', cardinality(v_linked),
    'fts_artifacts', cardinality(v_fts),
    'distinct_headlines', v_distinct,
    'distinct_headlines_current_year', v_distinct_year,
    'primary_documents', v_prim,
    'own_domain_items', v_own,
    'by_source_type', v_bysrc);

  v_pack := jsonb_build_object(
    'company', jsonb_build_object('uid', p_company_uid, 'name', v_name, 'domain', v_domain,
                                  'aliases_used', to_jsonb(v_aliases), 'entity_ids', to_jsonb(v_entities)),
    'window', jsonb_build_object('from', v_from, 'to', v_to, 'months', p_months),
    'status', v_status,
    'counts', v_counts,
    'items', v_items,
    'primary', v_primary,
    'velocity', v_velocity,
    'co_mentions', v_co);

  insert into public.bl4_evidence_packs (company_uid, evidence_from, evidence_to, status, counts, pack)
  values (p_company_uid, v_from, v_to, v_status, v_counts, v_pack)
  returning id into v_id;

  return v_pack || jsonb_build_object('pack_id', v_id);
end $$;

revoke all on function public.bl4_cluster_companies() from public, anon, authenticated;
revoke all on function public.bl4_build_pack(text, int) from public, anon, authenticated;
grant execute on function public.bl4_cluster_companies() to service_role;
grant execute on function public.bl4_build_pack(text, int) to service_role;

comment on function public.bl4_cluster_companies() is 'BL4-01: cluster company-type entities to companies (name/alias). Ambiguous entities are returned, not matched.';
comment on function public.bl4_build_pack(text, int) is 'BL4-01: build and store an evidence pack for one company from artifacts through every clustered alias.';
