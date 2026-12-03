-- BL4-10 (FDY-581) Lane B — evidence pack builder for state jurisdiction briefings.
-- ADDITIVE ONLY: one new function. A merged PR is the approval to apply it.
--
-- bl4_build_jurisdiction_pack(p_jurisdiction_id text, p_persist boolean default true) returns jsonb
--   p_jurisdiction_id = briefings.jurisdiction_id for a US state, 'US-XX' (e.g. 'US-VA').
--   Gathers, for the state:
--     scores        JW state row (JPS 0-100, JPAS quality/completeness, JDS) + per-tier readings 0-100 from
--                   v_jw_brief_tier_readings. Never jpas_breakdown / jpas_quality_breakdown (JW invariant #2).
--     facilities    dc_facilities resolved to any jurisdiction whose state_abbr is the state (state-, county-,
--                   place- and cousub-grain alike; subdivision_code is NOT used), status + first-seen year.
--     queue         ref_ferc_queue (ISO), state_abbr or county_fips state prefix; ref_noniso_queue (LBNL) when
--                   that table exists (FDY-241 is unapplied at authoring, so the pack says so).
--     generation    eia_generator_inventory, latest report year for the state.
--     water         water_systems (SDWIS) state counts, WTR-* state attributes, county water-stress (WTR-03) and
--                   USGS streamflow/groundwater (WTR-09/10) band distributions. No drought-monitor feed exists;
--                   WTR-03/09/10 are the drought proxies and the pack says so.
--     policy        ref_legiscan_bills, ncsl_moratorium_bills, ncsl_incentive_programs, puc_dockets (dc_relevant),
--                   state-row JPAS attributes for PWR/REG/COM/INC.
--     local         moratorium_nation_inventory, opposition_signals and jurisdiction_agenda_items rolled up from
--                   every county/place/cousub in the state.
--     people        stg_governor_roster (current governor), plus artifacts of the last 180 days that name the
--                   state and "data center" and mention the governor, state lawmakers/regulators (state tier),
--                   members of Congress / FERC / federal agencies (federal tier) or county/city bodies (local tier).
--   Returns {pack_id, subject_type, subject_key, briefing_id, status, counts, momentum_tiers, items[], scores,
--   facilities, queue, generation, water, policy, velocity, data_sources, ...}.
--   status = 'thin' when usable_sources (distinct URLs of citable items) < 15, or any momentum tier is 0.
--   Every item carries kind, title, url, date, publisher (+ momentum tiers where it applies).
--   Lists are capped (caps are reported in counts.caps) so a pack stays well under 200 KB.
--   p_persist: insert into bl4_evidence_packs (subject_type='jurisdiction') when the BL4-10 subject columns
--   exist (20261203052143_bl4_10_subject_columns.sql); otherwise the pack is returned with persisted=false.
--
-- Rollback (rename + revoke, per the production protocol):
--   alter function public.bl4_build_jurisdiction_pack(text, boolean) rename to bl4_build_jurisdiction_pack_retired_bl4_10;
--   revoke execute on function public.bl4_build_jurisdiction_pack_retired_bl4_10(text, boolean) from service_role;
--
-- Verification (after apply; p_persist=false writes nothing):
--   select p->>'status', p->'counts'->>'usable_sources', p->'momentum_tiers'
--     from (select public.bl4_build_jurisdiction_pack('US-VA', false) p) x;
--   select has_function_privilege('anon', 'public.bl4_build_jurisdiction_pack(text,boolean)', 'execute');  -- false
--
-- Before apply this body can be exercised without writing anything by creating it as
-- pg_temp.bl4_build_jurisdiction_pack in the same session (docs/bl4/profiles/pack-rebuild.sql).

create or replace function public.bl4_build_jurisdiction_pack(p_jurisdiction_id text, p_persist boolean default true)
returns jsonb language plpgsql security invoker set search_path = '' as $fn$
declare
  v_key      text := upper(btrim(coalesce(p_jurisdiction_id, '')));
  v_abbr     text;
  v_j        record;
  v_from     date := current_date - 180;
  v_to       date := current_date;
  v_bid      uuid;
  v_btitle   text;
  v_gov      record;
  v_name_re  text;
  v_strip    text;
  v_gov_re   text;
  v_fed_re   text := '(\mcongress|\mu\.?s\.? senat|\mu\.?s\.? sen\.|\mu\.?s\.? rep|\mferc\M|federal energy regulatory|department of energy|\mdoe\M|white house|\mfederal\M|\mepa\M|nuclear regulatory commission|\mnrc\M|trump administration|executive order)';
  v_state_re text := '(governor|\mgov\.|general assembly|legislat|lawmaker|state senat|state sen\.|state rep|house of delegates|\mdelegates?\M|statehouse|state capitol|public service commission|public utilit(y|ies) commission|corporation commission|\mpuc\M|\mscc\M|\mpsc\M|attorney general|\mhb ?[0-9]|\msb ?[0-9]|\mbills?\M|state law|signed into law)';
  v_local_re text := '(\mcount(y|ies)\M|board of supervisors|supervisors|city council|town council|commissioners|zoning|rezon|planning commission|planning board|moratori|residents|neighbors|ordinance|\mmayor\M|township|village board|annex|special use permit|conditional use)';
  v_tsq      tsquery;
  v_scores   jsonb;
  v_fac      jsonb;
  v_queue    jsonb;
  v_noniso   jsonb;
  v_gen      jsonb;
  v_water    jsonb;
  v_ind      jsonb;
  v_policy   jsonb;
  v_vel      jsonb;
  v_src      jsonb;
  v_art      jsonb;  v_art_total int; v_art_fed int; v_art_state int; v_art_local int; v_art_gov int;
  v_bills    jsonb;  v_bills_total int; v_bills_stance jsonb;
  v_ncsl     jsonb;  v_ncsl_total int;
  v_inc      jsonb;
  v_puc      jsonb;  v_puc_total int;
  v_mor      jsonb;  v_mor_total int;
  v_opp      jsonb;  v_opp_total int;
  v_agenda   jsonb;  v_agenda_total int;
  v_govitem  jsonb := '[]'::jsonb;
  v_items    jsonb;
  v_usable   int;
  v_tiers    jsonb;
  v_status   text;
  v_counts   jsonb;
  v_pack     jsonb;
  v_id       uuid;
  v_persisted boolean := false;
  v_persist_note text;
begin
  if v_key !~ '^US-[A-Z]{2}$' then
    raise exception 'bl4_build_jurisdiction_pack: expected US-XX (briefings.jurisdiction_id), got %', p_jurisdiction_id;
  end if;
  v_abbr := substr(v_key, 4, 2);

  select j.id, j.name, j.slug, j.fips_code, j.current_score, j.current_tier::text as current_tier,
         j.jps_trend::text as jps_trend, j.last_scored_date, j.jpas_quality, j.jpas_quality_tier,
         j.jpas_completeness, j.jpas_completeness_grade, j.jpas_quality_computed_at, j.jds_score, j.jds_tier,
         j.jds_computed_at, j.iso_rto, j.is_competitive_market, j.utility_type, j.population
    into v_j
  from public.jurisdictions j
  where j.level = 'state' and j.state_abbr = v_abbr
  order by j.is_active desc nulls last, j.created_at
  limit 1;
  if v_j.id is null then
    raise exception 'bl4_build_jurisdiction_pack: no state-level jurisdictions row for %', v_key;
  end if;

  select b.id, b.title into v_bid, v_btitle
  from public.briefings b
  where b.briefing_type = 'jurisdiction' and b.jurisdiction_id = v_key
  order by (b.status = 'published') desc, b.created_at
  limit 1;

  -- ------------------------------------------------------------------ scores (0-100; no weights)
  v_scores := jsonb_build_object(
    'jurisdiction_id', v_j.id, 'name', v_j.name, 'slug', v_j.slug, 'fips_code', v_j.fips_code,
    'page_url', 'https://www.jurisdiction-watch.com/jurisdiction/' || v_j.slug,
    'jps_score', v_j.current_score, 'jps_tier', v_j.current_tier, 'jps_trend', v_j.jps_trend,
    'jps_last_scored', v_j.last_scored_date,
    'jpas_quality', v_j.jpas_quality, 'jpas_quality_tier', v_j.jpas_quality_tier,
    'jpas_completeness', v_j.jpas_completeness, 'jpas_completeness_grade', v_j.jpas_completeness_grade,
    'jpas_computed_at', v_j.jpas_quality_computed_at,
    'jds_score', v_j.jds_score, 'jds_tier', v_j.jds_tier, 'jds_computed_at', v_j.jds_computed_at,
    'iso_rto', v_j.iso_rto, 'is_competitive_market', v_j.is_competitive_market, 'utility_type', v_j.utility_type,
    'tiers', (select coalesce(jsonb_agg(jsonb_build_object(
                 'tier_code', r.tier_code, 'tier_name', r.tier_name, 'reading', r.tier_quality,
                 'n_attrs', r.n_attrs, 'imputed', r.imputed, 'imputed_from', r.imputed_from,
                 'best_confidence', r.best_confidence, 'attribute_codes', to_jsonb(r.attribute_codes),
                 'latest_captured_at', r.latest_captured_at) order by r.tier_code), '[]'::jsonb)
              from public.v_jw_brief_tier_readings r where r.jurisdiction_id = v_j.id),
    'note', 'JPS, JPAS quality/completeness and per-tier readings are 0-100. Tier weights and the JPS formula are never included (JW invariant #2).');

  -- ------------------------------------------------------------------ facilities (state-resolved via jurisdictions.state_abbr)
  with f as (
    select f.id, f.primary_name, f.lifecycle_status, f.grain, f.publishable, f.city, f.discovered_at,
           f.commissioned_date, j2.name as jname, j2.level::text as jlevel
    from public.dc_facilities f
    join public.jurisdictions j2 on j2.id = f.jurisdiction_id
    where j2.state_abbr = v_abbr and f.superseded_by is null
  ),
  fo as (
    select f.*, o.first_obs, coalesce(o.first_obs, f.discovered_at) as first_seen
    from f
    left join lateral (select min(ob.observed_at) as first_obs from public.dc_facility_observations ob
                       where ob.facility_id = f.id and not ob.retracted) o on true
  ),
  lst as (
    select fo.*, src.source_url, src.source_key,
           row_number() over (order by case fo.lifecycle_status when 'construction' then 1 when 'permitted' then 2
                                         when 'announced' then 3 when 'operational' then 4 else 5 end, fo.primary_name, fo.id) as ord
    from fo
    left join lateral (select ob.source_url, ob.source_key from public.dc_facility_observations ob
                       where ob.facility_id = fo.id and not ob.retracted and ob.source_url is not null
                       order by ob.is_primary_source desc nulls last, ob.observed_at desc nulls last limit 1) src on true
    where fo.publishable
    order by case fo.lifecycle_status when 'construction' then 1 when 'permitted' then 2 when 'announced' then 3
                                      when 'operational' then 4 else 5 end, fo.primary_name, fo.id
    limit 60
  )
  select jsonb_build_object(
    'total', (select count(*) from fo),
    'publishable', (select count(*) from fo where publishable),
    'by_status', (select coalesce(jsonb_object_agg(s, n), '{}'::jsonb) from (select coalesce(lifecycle_status, 'unknown') s, count(*) n from fo group by 1) x),
    'by_status_publishable', (select coalesce(jsonb_object_agg(s, n), '{}'::jsonb) from (select coalesce(lifecycle_status, 'unknown') s, count(*) n from fo where publishable group by 1) x),
    'by_grain', (select coalesce(jsonb_object_agg(s, n), '{}'::jsonb) from (select coalesce(grain, 'unknown') s, count(*) n from fo group by 1) x),
    'by_resolution_level', (select coalesce(jsonb_object_agg(s, n), '{}'::jsonb) from (select jlevel s, count(*) n from fo group by 1) x),
    'first_seen_by_year', (select coalesce(jsonb_object_agg(y, n), '{}'::jsonb) from (select extract(year from first_seen)::int::text y, count(*) n from fo where first_seen is not null group by 1) x),
    'commissioned_by_year_publishable', (select coalesce(jsonb_object_agg(y, n), '{}'::jsonb) from (select extract(year from commissioned_date)::int::text y, count(*) n from fo where publishable and commissioned_date is not null group by 1) x),
    'list', (select coalesce(jsonb_agg(jsonb_build_object(
               'name', primary_name, 'status', lifecycle_status, 'grain', grain, 'city', city,
               'jurisdiction', jname, 'jurisdiction_level', jlevel,
               'first_seen_year', extract(year from first_seen)::int,
               'commissioned_year', extract(year from commissioned_date)::int,
               'source_url', source_url, 'source_key', source_key) order by ord), '[]'::jsonb) from lst),
    'list_cap', 60,
    'note', 'Counts cover every non-superseded dc_facilities row resolved to a jurisdiction in the state. The list holds publishable rows only (construction, permitted, announced, then operational). first_seen = earliest non-retracted observation, else discovered_at.')
  into v_fac;

  -- ------------------------------------------------------------------ interconnection queue
  with q as (
    select q.* from public.ref_ferc_queue q
    where q.state_abbr = v_abbr or (q.state_abbr is null and left(q.county_fips, 2) = v_j.fips_code)
  )
  select jsonb_build_object(
    'iso_rows', (select count(*) from q),
    'current_rows', (select count(*) from q where expired_at is null),
    'expired_from_feed', (select count(*) from q where expired_at is not null),
    'by_iso_status', (select coalesce(jsonb_agg(jsonb_build_object('iso', iso_rto, 'status', queue_status, 'entries', n, 'mw', mw,
                        'earliest_queue_date', d0, 'latest_queue_date', d1, 'last_seen', ls) order by iso_rto, n desc), '[]'::jsonb)
                      from (select iso_rto, queue_status, count(*) n, round(sum(capacity_mw)) mw, min(queue_date) d0, max(queue_date) d1,
                                   max(last_seen_at)::date ls
                            from q where expired_at is null group by 1, 2) x),
    'active_by_fuel', (select coalesce(jsonb_agg(jsonb_build_object('fuel', fuel, 'entries', n, 'mw', mw) order by mw desc nulls last), '[]'::jsonb)
                       from (select coalesce(nullif(fuel_type, ''), nullif(project_type, ''), 'unknown') fuel, count(*) n, round(sum(capacity_mw)) mw
                             from q where expired_at is null and queue_status = 'Active' group by 1 order by 3 desc nulls last limit 12) x),
    'active_queued_by_year', (select coalesce(jsonb_object_agg(y, n), '{}'::jsonb)
                              from (select extract(year from queue_date)::int::text y, count(*) n from q
                                    where expired_at is null and queue_status = 'Active' and queue_date is not null group by 1) x),
    'top_active_projects', (select coalesce(jsonb_agg(jsonb_build_object('iso', iso_rto, 'queue_id', queue_id, 'name', project_name,
                              'county', county_raw, 'mw', capacity_mw, 'fuel', fuel_type, 'type', project_type,
                              'queue_date', queue_date, 'phase', study_phase)), '[]'::jsonb)
                            from (select * from q where expired_at is null and queue_status = 'Active'
                                  order by capacity_mw desc nulls last, queue_id limit 10) x),
    'note', 'ISO generator-interconnection queues (PJM, MISO, ERCOT as ingested in ref_ferc_queue). County rows with no state code are attributed by county FIPS prefix.')
  into v_queue;

  if to_regclass('public.ref_noniso_queue') is not null then
    execute $q$
      select jsonb_build_object('available', true,
        'rows', count(*),
        'by_entity_status', coalesce(jsonb_agg(x) filter (where x is not null), '[]'::jsonb))
      from (select jsonb_build_object('entity', entity, 'status', queue_status, 'entries', count(*), 'mw', round(sum(capacity_mw)),
                                      'vintage', max(data_vintage_year)) x
            from public.ref_noniso_queue
            where state_abbr = $1 or (state_abbr is null and left(county_fips, 2) = $2)
            group by entity, queue_status) s
    $q$ into v_noniso using v_abbr, v_j.fips_code;
  else
    v_noniso := jsonb_build_object('available', false,
      'reason', 'ref_noniso_queue (LBNL Queued Up, FDY-241) is not applied in this database; non-ISO utility queues are not covered.');
  end if;
  v_queue := v_queue || jsonb_build_object('noniso', v_noniso);

  -- ------------------------------------------------------------------ generation (EIA-860)
  with g as (
    select * from public.eia_generator_inventory
    where state = v_abbr and report_year = (select max(report_year) from public.eia_generator_inventory where state = v_abbr)
  )
  select jsonb_build_object(
    'report_year', (select max(report_year) from g),
    'generators', (select count(*) from g),
    'plants', (select count(distinct plant_code) from g),
    'operating_mw', (select round(sum(nameplate_capacity_mw)) from g where status = 'OP'),
    'by_status', (select coalesce(jsonb_object_agg(s, jsonb_build_object('generators', n, 'mw', mw)), '{}'::jsonb)
                  from (select status s, count(*) n, round(sum(nameplate_capacity_mw)) mw from g group by 1) x),
    'operating_by_energy_source', (select coalesce(jsonb_agg(jsonb_build_object('energy_source', es, 'technology', tech, 'generators', n, 'mw', mw) order by mw desc nulls last), '[]'::jsonb)
                                   from (select energy_source es, string_agg(distinct technology, '; ') tech, count(*) n, round(sum(nameplate_capacity_mw)) mw
                                         from g where status = 'OP' group by 1 order by 4 desc nulls last limit 12) x),
    'planned_retirements', (select coalesce(jsonb_object_agg(y, jsonb_build_object('generators', n, 'mw', mw)), '{}'::jsonb)
                            from (select planned_retirement_year::text y, count(*) n, round(sum(nameplate_capacity_mw)) mw
                                  from g where planned_retirement_year >= extract(year from current_date) group by 1) x),
    'top_utilities_mw', (select coalesce(jsonb_agg(jsonb_build_object('utility', u, 'mw', mw) order by mw desc nulls last), '[]'::jsonb)
                         from (select utility_name u, round(sum(nameplate_capacity_mw)) mw from g where status = 'OP' group by 1 order by 2 desc nulls last limit 8) x),
    'note', 'EIA-860 generator inventory, latest report year ingested for the state (status OP = operating, SB = standby, OS = out of service).')
  into v_gen;

  -- ------------------------------------------------------------------ water + drought proxies
  select jsonb_build_object(
    'sdwis', (select jsonb_build_object(
                'active_systems', count(*),
                'active_cws', count(*) filter (where pws_type_code = 'CWS'),
                'cws_population_served', sum(population_served_count) filter (where pws_type_code = 'CWS'))
              from public.water_systems where state_code = v_abbr and pws_activity_code = 'A'),
    'county_water_stress_wtr03', (select coalesce(jsonb_object_agg(band, n), '{}'::jsonb) from (
        select coalesce(a.value->>'band', 'n/a') band, count(*) n
        from (select distinct on (a.jurisdiction_id) a.value from public.jpas_attributes a
              join public.jurisdictions c on c.id = a.jurisdiction_id
              where c.level = 'county' and c.state_abbr = v_abbr and a.attribute_code = 'WTR-03'
              order by a.jurisdiction_id, a.captured_at desc) a group by 1) x),
    'county_streamflow_wtr09_direct', (select coalesce(jsonb_object_agg(band, n), '{}'::jsonb) from (
        select coalesce(a.value->>'band', 'n/a') band, count(*) n from public.jpas_attributes a
        join public.jurisdictions c on c.id = a.jurisdiction_id
        where c.level = 'county' and c.state_abbr = v_abbr and a.attribute_code = 'WTR-09' and a.source = 'usgs:waterdata' group by 1) x),
    'county_groundwater_wtr10_direct', (select coalesce(jsonb_object_agg(band, n), '{}'::jsonb) from (
        select coalesce(a.value->>'band', 'n/a') band, count(*) n from public.jpas_attributes a
        join public.jurisdictions c on c.id = a.jurisdiction_id
        where c.level = 'county' and c.state_abbr = v_abbr and a.attribute_code = 'WTR-10' and a.source = 'usgs:waterdata' group by 1) x),
    'drought_monitor', 'not ingested — no U.S. Drought Monitor feed exists in this database. Use WTR-03 (WRI Aqueduct baseline water stress, county band 1 = most stressed … 5 = least) and WTR-09/10 (USGS streamflow/groundwater percentile bands) as the drought proxies.',
    'note', 'Bands are 1-5 readiness bands (higher = more water headroom).')
  into v_water;

  -- State-row JPAS attributes (values only; no weights live on these rows).
  select coalesce(jsonb_agg(jsonb_build_object(
           'attribute_code', a.attribute_code, 'source', a.source, 'confidence', a.confidence_tier,
           'captured_at', a.captured_at,
           'value', case when octet_length(a.value::text) <= 4000 then a.value end,
           'value_truncated', case when octet_length(a.value::text) > 4000 then left(a.value::text, 4000) end)
         order by a.attribute_code, a.source), '[]'::jsonb)
    into v_ind
  from public.jpas_attributes a
  where a.jurisdiction_id = v_j.id and a.attribute_code ~ '^(WTR|PWR|REG|COM|INC)-';

  -- ------------------------------------------------------------------ state policy: LegiScan, NCSL, PUC
  select coalesce(sum(n), 0)::int, coalesce(jsonb_object_agg(st, n), '{}'::jsonb)
    into v_bills_total, v_bills_stance
  from (select coalesce(stance, 'unclassified') st, count(*) n from public.ref_legiscan_bills where state_abbr = v_abbr group by 1) x;

  select coalesce(jsonb_agg(jsonb_build_object(
           'kind', 'legiscan_bill', 'momentum', jsonb_build_array('state'),
           'title', b.bill_number || ': ' || coalesce(b.title, ''),
           'url', coalesce(nullif(b.state_url, ''), b.url),
           'legiscan_url', b.url,
           'date', coalesce(b.last_action_date, b.status_date),
           'publisher', case when nullif(b.state_url, '') is not null then v_j.name || ' Legislature (via LegiScan)' else 'LegiScan' end,
           'bill_number', b.bill_number, 'session', b.session_name, 'status', b.status, 'last_action', b.last_action,
           'stance', b.stance, 'description', left(b.description, 300))
         order by coalesce(b.last_action_date, b.status_date) desc nulls last, b.bill_id), '[]'::jsonb)
    into v_bills
  from (select * from public.ref_legiscan_bills where state_abbr = v_abbr
        order by coalesce(last_action_date, status_date) desc nulls last, bill_id limit 40) b;

  select count(*), coalesce(jsonb_agg(jsonb_build_object(
           'kind', 'ncsl_bill', 'momentum', jsonb_build_array('state'),
           'title', v_j.name || ' ' || coalesce(n.bill_numbers, n.bill_key) || ' — ' || left(coalesce(n.details, ''), 160),
           'url', coalesce(n.bill_links->0->>'url', n.source_url),
           'date', n.last_seen_at::date,
           'publisher', 'National Conference of State Legislatures',
           'status', n.status, 'details', left(n.details, 400), 'ncsl_page', n.source_url, 'page_updated', n.page_updated)), '[]'::jsonb)
    into v_ncsl_total, v_ncsl
  from public.ncsl_moratorium_bills n where n.state_abbr = v_abbr;

  select coalesce(jsonb_agg(jsonb_build_object(
           'kind', 'ncsl_incentive',
           'title', v_j.name || ' data center incentive program (NCSL Subsidizing Servers)',
           'url', coalesce(nullif(i.t1_citation_url, ''), i.source_url),
           'date', i.last_seen_at::date,
           'publisher', 'National Conference of State Legislatures',
           'has_program', i.has_program, 'sales_tax_incentive', i.sales_tax_incentive,
           'electricity_exemption', i.electricity_exemption, 'property_tax_abatement', i.property_tax_abatement,
           'statute', i.t1_citation_text, 'incentive_length', i.incentive_length, 'program_sunset', i.program_sunset,
           'job_requirements', i.job_requirements, 'capital_requirements', i.capital_requirements,
           'clawbacks', i.clawbacks, 'energy_requirements', i.energy_requirements,
           'ncsl_page', i.source_url, 'page_updated', i.page_updated)), '[]'::jsonb)
    into v_inc
  from public.ncsl_incentive_programs i where i.state_abbr = v_abbr;

  select (select count(*) from public.puc_dockets where state_fips = v_j.fips_code and dc_relevant),
         coalesce(jsonb_agg(jsonb_build_object(
           'kind', 'puc_docket', 'momentum', jsonb_build_array('state'),
           'title', p.docket_number || ': ' || coalesce(p.docket_title, ''),
           'url', p.source_url, 'date', coalesce(p.filed_date, p.last_updated),
           'publisher', v_j.name || ' public utility commission',
           'docket_type', p.docket_type, 'utility', p.utility_name, 'status', p.status,
           'hearing_date', p.hearing_date, 'decision_due_date', p.decision_due_date)
         order by coalesce(p.filed_date, p.last_updated) desc nulls last), '[]'::jsonb)
    into v_puc_total, v_puc
  from (select * from public.puc_dockets where state_fips = v_j.fips_code and dc_relevant
        order by coalesce(filed_date, last_updated) desc nulls last, docket_number limit 25) p;

  -- ------------------------------------------------------------------ local government actions (county/place/cousub roll-up)
  select (select count(*) from public.moratorium_nation_inventory where state_abbr = v_abbr),
         coalesce(jsonb_agg(jsonb_build_object(
           'kind', 'moratorium', 'momentum', jsonb_build_array('local'),
           'title', m.jurisdiction_name || coalesce(' (' || m.jurisdiction_type || ')', '') || ' data center moratorium'
                    || coalesce(', ' || m.current_status, ''),
           'url', coalesce((select r.url from public.jw_data_source_registry r where r.source_key = 'moratorium-nation:inventory'),
                           'https://github.com/mjbommar/moratorium-data-2026'),
           'date', m.date_enacted_iso,
           'publisher', 'Moratorium Nation (mjbommar/moratorium-data-2026, CC-BY-4.0)',
           'moratorium_id', m.moratorium_id, 'jurisdiction', m.jurisdiction_name, 'jurisdiction_type', m.jurisdiction_type,
           'date_enacted', m.date_enacted, 'duration', m.duration, 'status', m.current_status, 'outcome', m.outcome,
           'legal_basis', left(m.legal_basis, 200), 'trigger', left(m.trigger_text, 300), 'activity_level', m.activity_level)
         order by m.date_enacted_iso desc nulls last), '[]'::jsonb)
    into v_mor_total, v_mor
  from (select * from public.moratorium_nation_inventory where state_abbr = v_abbr
        order by date_enacted_iso desc nulls last, moratorium_id limit 40) m;

  with o as (
    select o.*, j2.name as jname, j2.level::text as jlevel
    from public.opposition_signals o join public.jurisdictions j2 on j2.id = o.jurisdiction_id
    where j2.state_abbr = v_abbr and coalesce(o.relevance, '') <> 'irrelevant'
  )
  select (select count(*) from o),
         coalesce(jsonb_agg(jsonb_build_object(
           'kind', 'opposition_signal', 'momentum', jsonb_build_array('local'),
           'title', x.jname || ': ' || left(regexp_replace(coalesce(x.raw_text, x.case_number, x.source_type), '\s+', ' ', 'g'), 160),
           'url', x.source_url, 'date', x.event_date, 'publisher', x.source_type,
           'jurisdiction', x.jname, 'jurisdiction_level', x.jlevel, 'event_class', x.event_class,
           'relevance', x.relevance, 'vote_outcome', x.vote_outcome, 'court', x.court, 'case_number', x.case_number)
         order by x.event_date desc nulls last), '[]'::jsonb)
    into v_opp_total, v_opp
  from (select * from o order by (source_url is not null) desc, event_date desc nulls last limit 25) x;

  with ai as (
    select i.*, j2.name as jname, j2.level::text as jlevel
    from public.jurisdiction_agenda_items i join public.jurisdictions j2 on j2.id = i.jurisdiction_id
    where j2.state_abbr = v_abbr and i.dc_relevant
  )
  select (select count(*) from ai),
         coalesce(jsonb_agg(jsonb_build_object(
           'kind', 'agenda_item', 'momentum', jsonb_build_array('local'),
           'title', x.jname || ' meeting: ' || left(coalesce(x.title, ''), 200),
           'url', x.body_url, 'date', x.meeting_date, 'publisher', x.jname || ' (Legistar agenda)',
           'jurisdiction', x.jname, 'jurisdiction_level', x.jlevel)
         order by x.meeting_date desc nulls last), '[]'::jsonb)
    into v_agenda_total, v_agenda
  from (select * from ai order by meeting_date desc nulls last limit 25) x;

  -- ------------------------------------------------------------------ governor
  select g.governor_name, g.party, g.term_start, g.nga_url, g.source_url, g.retrieved_at
    into v_gov
  from public.stg_governor_roster g
  where g.jurisdiction_name = v_j.name
  order by g.last_seen_at desc nulls last
  limit 1;
  if v_gov.governor_name is not null then
    v_gov_re := '(' || regexp_replace(v_gov.governor_name, '([.*+?^${}()|\[\]\\])', '\\\1', 'g')
                || '|\mgov(ernor|\.)\s+' || regexp_replace(regexp_replace(v_gov.governor_name, '^.*\s', ''), '([.*+?^${}()|\[\]\\])', '\\\1', 'g') || '\M)';
    v_govitem := jsonb_build_array(jsonb_build_object(
      'kind', 'governor',
      'title', 'Governor ' || v_gov.governor_name || coalesce(' (' || v_gov.party || ')', '') || coalesce(', in office since ' || v_gov.term_start, ''),
      'url', coalesce(v_gov.nga_url, v_gov.source_url), 'date', v_gov.retrieved_at::date,
      'publisher', 'National Governors Association', 'name', v_gov.governor_name, 'party', v_gov.party,
      'term_start', v_gov.term_start));
  end if;

  -- ------------------------------------------------------------------ artifacts naming the state + "data center" (180 days)
  v_name_re := '\m' || regexp_replace(v_j.name, '([.*+?^${}()|\[\]\\])', '\\\1', 'g') || '\M';
  v_strip := case v_abbr
    when 'VA' then 'West Virginia'
    when 'WA' then 'Washington,? ?D\.? ?C\.?|Washington Post|Washington Examiner|Washington Business Journal'
    when 'NY' then 'New York Times|New York Post'
    when 'TX' then 'Texas Instruments'
    else null end;
  v_tsq := phraseto_tsquery('english', v_j.name) && phraseto_tsquery('english', 'data center');

  with cand as (
    select a.artifact_id, coalesce(a.published_at, a.discovered_at) as ts, a.source_type::text as st, a.source_url as url,
           a.signal_envelope->>'title' as title, a.signal_envelope->>'publisher' as publisher,
           coalesce(nullif(en.summary, ''), a.signal_envelope->>'summary') as summary,
           left(a.raw_content, 3000) as body
    from public.artifacts a
    left join public.artifact_enrichments en on en.artifact_id = a.artifact_id
    where a.fts @@ v_tsq
      and coalesce(a.published_at, a.discovered_at) >= v_from
      and coalesce(a.published_at, a.discovered_at) < (v_to + 1)
  ),
  chk as (
    select c.*, concat_ws(' ', c.title, c.summary) as cls
    from cand c
    where c.title is not null
      and (case when v_strip is null then concat_ws(' ', c.title, c.summary, c.body)
                else regexp_replace(concat_ws(' ', c.title, c.summary, c.body), v_strip, '', 'gi') end) ~* v_name_re
  ),
  tagged as (
    select c.*,
           c.cls ~* v_fed_re as is_fed,
           (c.cls ~* v_state_re or (v_gov_re is not null and c.cls ~* v_gov_re)) as is_state,
           c.cls ~* v_local_re as is_local,
           (v_gov_re is not null and c.cls ~* v_gov_re) as is_gov,
           coalesce(public.bl4_headline_key(c.title, c.publisher), c.artifact_id::text) as hk,
           (coalesce(c.url, '') ilike '%news.google.com%') as is_google
    from chk c
  ),
  dedup as (
    select * from (select t.*, row_number() over (partition by hk order by is_google, ts, artifact_id) as rn from tagged t) x
    where rn = 1
  ),
  ranked as (
    select d.*,
           row_number() over (order by is_fed desc, ts desc, artifact_id) as r_fed,
           row_number() over (order by is_state desc, ts desc, artifact_id) as r_state,
           row_number() over (order by is_local desc, ts desc, artifact_id) as r_local,
           row_number() over (order by ts desc, artifact_id) as r_all
    from dedup d
  ),
  kept as (
    select r.*, sg.id as signal_id
    from ranked r
    left join lateral (select s.id from public.signals s where s.artifact_id = r.artifact_id order by s.fired_at desc limit 1) sg on true
    where (is_fed and r_fed <= 30) or (is_state and r_state <= 30) or (is_local and r_local <= 30) or r_all <= 30
  )
  select (select count(*) from dedup),
         (select count(*) from dedup where is_fed),
         (select count(*) from dedup where is_state),
         (select count(*) from dedup where is_local),
         (select count(*) from dedup where is_gov),
         (select coalesce(jsonb_agg(jsonb_build_object(
            'kind', 'artifact',
            'momentum', to_jsonb(array_remove(array[case when is_local then 'local' end, case when is_state then 'state' end,
                                                     case when is_fed then 'federal' end], null)),
            'names_governor', is_gov,
            'title', title, 'url', url, 'date', (ts at time zone 'UTC')::date, 'publisher', publisher,
            'summary', left(summary, 400), 'source_type', st, 'artifact_id', artifact_id, 'signal_id', signal_id)
            order by ts desc, artifact_id), '[]'::jsonb) from kept)
    into v_art_total, v_art_fed, v_art_state, v_art_local, v_art_gov, v_art;

  -- Velocity: distinct headlines naming the state + "data center", per month, last 12 months (zero-filled).
  with cand as (
    select coalesce(a.published_at, a.discovered_at) as ts,
           coalesce(public.bl4_headline_key(a.signal_envelope->>'title', a.signal_envelope->>'publisher'), a.artifact_id::text) as hk,
           concat_ws(' ', a.signal_envelope->>'title', coalesce(nullif(en.summary, ''), a.signal_envelope->>'summary'), left(a.raw_content, 3000)) as txt
    from public.artifacts a
    left join public.artifact_enrichments en on en.artifact_id = a.artifact_id
    where a.fts @@ v_tsq
      and coalesce(a.published_at, a.discovered_at) >= date_trunc('month', current_date) - interval '11 months'
      and a.signal_envelope->>'title' is not null
  ),
  m as (
    select date_trunc('month', ts at time zone 'UTC')::date as mm, count(distinct hk) as n
    from cand
    where (case when v_strip is null then txt else regexp_replace(txt, v_strip, '', 'gi') end) ~* v_name_re
    group by 1
  )
  select coalesce(jsonb_agg(jsonb_build_object('month', to_char(g, 'YYYY-MM'), 'distinct_headlines', coalesce(m.n, 0)) order by g), '[]'::jsonb)
    into v_vel
  from generate_series(date_trunc('month', current_date) - interval '11 months', date_trunc('month', current_date), interval '1 month') g
  left join m on m.mm = g::date;

  -- ------------------------------------------------------------------ policy block + data sources
  v_policy := jsonb_build_object(
    'legiscan_bills_total', v_bills_total, 'legiscan_by_stance', v_bills_stance,
    'ncsl_moratorium_bills', v_ncsl_total, 'puc_dc_dockets', v_puc_total,
    'state_attributes', v_ind,
    'note', 'LegiScan bills are those Faraday''s data-center search matched for the state (ref_legiscan_bills); stance is a deterministic keyword classification. State attributes are JW JPAS inputs on the state row (values only).');

  select coalesce(jsonb_agg(jsonb_build_object('source_key', r.source_key, 'name', r.name, 'provider', r.provider,
                                               'url', r.url, 'license', r.license) order by r.source_key), '[]'::jsonb)
    into v_src
  from public.jw_data_source_registry r
  where r.source_key in ('iso:pjm-queue', 'iso:miso-queue', 'iso:ercot-gis', 'iso:caiso-queue', 'eia:860', 'sdwis:echo',
                         'usgs:waterdata', 'ncsl:dc-moratoriums', 'ncsl:subsidizing-servers', 'moratorium-nation:inventory',
                         'puc:dockets', 'agenda:legistar')
     or r.source_key in (select distinct a.source from public.jpas_attributes a
                         where a.jurisdiction_id = v_j.id and a.attribute_code ~ '^(WTR|PWR|REG|COM|INC)-')
     or r.source_key like 'legiscan%';

  -- ------------------------------------------------------------------ items, thin rule, counts
  v_items := v_govitem || v_art || v_bills || v_ncsl || v_inc || v_puc || v_mor || v_opp || v_agenda;

  select count(distinct i->>'url') into v_usable
  from jsonb_array_elements(v_items) i
  where nullif(i->>'url', '') is not null and nullif(i->>'title', '') is not null;

  v_tiers := jsonb_build_object(
    'local',   v_mor_total + v_opp_total + v_agenda_total + v_art_local,
    'state',   v_bills_total + v_ncsl_total + v_puc_total + v_art_state,
    'federal', v_art_fed,
    'detail', jsonb_build_object(
      'local',   jsonb_build_object('moratoria', v_mor_total, 'opposition_signals', v_opp_total, 'agenda_items', v_agenda_total, 'artifacts', v_art_local),
      'state',   jsonb_build_object('legiscan_bills', v_bills_total, 'ncsl_bills', v_ncsl_total, 'puc_dockets', v_puc_total, 'artifacts', v_art_state, 'artifacts_naming_governor', v_art_gov),
      'federal', jsonb_build_object('artifacts', v_art_fed)));

  v_status := case when v_usable < 15
                     or (v_tiers->>'local')::int = 0 or (v_tiers->>'state')::int = 0 or (v_tiers->>'federal')::int = 0
                   then 'thin' else 'ok' end;

  v_counts := jsonb_build_object(
    'usable_sources', v_usable,
    'items_in_pack', jsonb_array_length(v_items),
    'artifacts_matched_180d', v_art_total, 'artifacts_in_pack', jsonb_array_length(v_art),
    'artifacts_federal', v_art_fed, 'artifacts_state', v_art_state, 'artifacts_local', v_art_local, 'artifacts_naming_governor', v_art_gov,
    'legiscan_bills_total', v_bills_total, 'legiscan_bills_in_pack', jsonb_array_length(v_bills),
    'ncsl_moratorium_bills', v_ncsl_total, 'ncsl_incentive_rows', jsonb_array_length(v_inc),
    'puc_dc_dockets_total', v_puc_total, 'puc_dockets_in_pack', jsonb_array_length(v_puc),
    'moratoria_total', v_mor_total, 'moratoria_in_pack', jsonb_array_length(v_mor),
    'opposition_signals_total', v_opp_total, 'opposition_signals_in_pack', jsonb_array_length(v_opp),
    'agenda_items_total', v_agenda_total, 'agenda_items_in_pack', jsonb_array_length(v_agenda),
    'facilities_total', (v_fac->>'total')::int, 'facilities_publishable', (v_fac->>'publishable')::int,
    'queue_current_entries', (v_queue->>'current_rows')::int, 'noniso_available', (v_noniso->>'available')::boolean,
    'eia_generators', (v_gen->>'generators')::int, 'state_attributes', jsonb_array_length(v_ind),
    'caps', jsonb_build_object('artifacts', '30 per momentum tier + 30 most recent (max 120)', 'legiscan_bills', 40,
                               'puc_dockets', 25, 'moratoria', 40, 'opposition_signals', 25, 'agenda_items', 25,
                               'facilities_list', 60, 'top_active_queue_projects', 10, 'attribute_value_bytes', 4000));

  v_pack := jsonb_build_object(
    'pack_version', 'bl4-jurisdiction-1',
    'subject_type', 'jurisdiction', 'subject_key', v_key,
    'briefing_id', v_bid, 'briefing_title', v_btitle,
    'jurisdiction', jsonb_build_object('id', v_j.id, 'name', v_j.name, 'state_abbr', v_abbr, 'fips_code', v_j.fips_code, 'level', 'state'),
    'window', jsonb_build_object('from', v_from, 'to', v_to, 'days', 180, 'velocity_months', 12),
    'built_at', now(),
    'status', v_status,
    'thin_rule', 'thin when usable_sources < 15 or any momentum tier (local, state, federal) is 0',
    'counts', v_counts,
    'momentum_tiers', v_tiers,
    'scores', v_scores,
    'facilities', v_fac,
    'queue', v_queue,
    'generation', v_gen,
    'water', v_water,
    'policy', v_policy,
    'velocity', v_vel,
    'data_sources', v_src,
    'items', v_items,
    'use', 'Counts, scores and velocity are Faraday database aggregates (VRF for the figure only). Every factual claim must still be cited to the primary text at an item url or a data_sources url.');

  if p_persist then
    if exists (select 1 from information_schema.columns where table_schema = 'public'
                 and table_name = 'bl4_evidence_packs' and column_name = 'subject_type')
       and exists (select 1 from information_schema.columns where table_schema = 'public'
                 and table_name = 'bl4_evidence_packs' and column_name = 'company_uid' and is_nullable = 'YES') then
      execute 'insert into public.bl4_evidence_packs (company_uid, subject_type, subject_key, evidence_from, evidence_to, status, counts, pack)
               values (null, $1, $2, $3, $4, $5, $6, $7) returning id'
        into v_id using 'jurisdiction', v_key, v_from, v_to, v_status, v_counts, v_pack;
      v_persisted := true;
    else
      v_persist_note := 'bl4_evidence_packs has no subject columns yet (apply 20261203052143_bl4_10_subject_columns.sql); not persisted';
    end if;
  end if;

  return jsonb_build_object('pack_id', v_id, 'persisted', v_persisted, 'persist_note', v_persist_note) || v_pack
         || jsonb_build_object('counts', v_counts || jsonb_build_object('pack_bytes', octet_length(v_pack::text)));
end $fn$;

revoke all on function public.bl4_build_jurisdiction_pack(text, boolean) from public, anon, authenticated;
grant execute on function public.bl4_build_jurisdiction_pack(text, boolean) to service_role;
comment on function public.bl4_build_jurisdiction_pack(text, boolean) is
  'BL4-10 (FDY-581) Lane B: evidence pack for a US state briefing (US-XX). Scores, facilities, queue, EIA, water, policy, local actions, momentum tiers, cited items. p_persist writes bl4_evidence_packs (subject_type=jurisdiction).';

do $$
begin
  if has_function_privilege('anon', 'public.bl4_build_jurisdiction_pack(text,boolean)', 'execute')
     or has_function_privilege('authenticated', 'public.bl4_build_jurisdiction_pack(text,boolean)', 'execute') then
    raise exception 'BL4-10: bl4_build_jurisdiction_pack executable by anon/authenticated';
  end if;
end $$;
