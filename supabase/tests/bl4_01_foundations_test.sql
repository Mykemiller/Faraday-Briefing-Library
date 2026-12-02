-- BL4-01 (FDY-569) acceptance test. Runs entirely inside a rolled-back transaction: nothing persists.
-- Pre-merge: prepend supabase/migrations/20261202025952_bl4_01_foundations.sql after `begin;`.
-- Post-apply: run as-is with the Supabase connector (execute_sql).
begin;

create temp table _bl4_t on commit drop as
select public.bl4_cluster_companies() as cluster,
       public.bl4_build_pack('cmp_d1659d567cb4b8ac') as pack;

do $$
declare
  v_pack jsonb := (select pack from _bl4_t);
  v_n_corning int;
  v_owens int;
  v_year int;
  v_months int;
begin
  select count(*) into v_n_corning
  from public.bl4_company_cluster where company_uid = 'cmp_d1659d567cb4b8ac';
  if v_n_corning < 3 then
    raise exception 'FAIL: % Corning entities clustered, expected >= 3', v_n_corning;
  end if;

  select count(*) into v_owens
  from public.bl4_company_cluster cc join public.entities e on e.entity_id = cc.entity_id
  where cc.company_uid = 'cmp_d1659d567cb4b8ac' and e.canonical_name ilike 'owens corning%';
  if v_owens > 0 then
    raise exception 'FAIL: Owens Corning is in the Corning cluster';
  end if;

  select coalesce(sum((v->>'distinct_headlines')::int), 0) into v_year
  from jsonb_array_elements(v_pack->'velocity') v;
  -- Issue said >= 300 (355 measured 1 Dec 2026), but that count included english-stemming noise
  -- ("Corning" -> "corn", "Cornelis"). With the literal-name re-check the honest count was 261 on
  -- 2026-12-01 21:30 CT, so the floor is 250.
  if v_year < 250 then
    raise exception 'FAIL: % distinct current-year headlines, expected >= 250', v_year;
  end if;

  select count(*) into v_months from jsonb_array_elements(v_pack->'velocity');
  if v_months <> extract(month from current_date)::int then
    raise exception 'FAIL: velocity has % rows, expected one per month to date (%)',
      v_months, extract(month from current_date)::int;
  end if;

  raise notice 'PASS: corning_entities=% year_headlines=% velocity_months=%', v_n_corning, v_year, v_months;
end $$;

select jsonb_build_object(
  'result', 'PASS',
  'cluster', (select cluster - 'ambiguous' from _bl4_t),
  'corning_entities', (select jsonb_agg(e.canonical_name || ' [' || cc.method || ']' order by e.canonical_name)
                       from public.bl4_company_cluster cc join public.entities e on e.entity_id = cc.entity_id
                       where cc.company_uid = 'cmp_d1659d567cb4b8ac'),
  'status', (select pack->'status' from _bl4_t),
  'counts', (select pack->'counts' from _bl4_t),
  'velocity', (select pack->'velocity' from _bl4_t)
) as bl4_01_test;

rollback;
