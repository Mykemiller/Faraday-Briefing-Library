-- FDY-579 harness: appended after the migration inside one transaction; ends by RAISING its results so
-- the whole thing (migration + probes) rolls back. Run: begin; <migration>; <this file>
set local role service_role;
do $$
declare
  v_owner text := (select p.email_normalised from public.product_access a join public.estate_people p on p.id = a.person_id
                    where a.product = 'workbench' and a.role = 'owner' and a.status = 'active' limit 1);
  nvidia uuid := '3c32ee65-3a78-4ef4-b617-9505031e82cb';  -- G3 PASS, live v1 planned
  meta   uuid := '69b71a52-d6b5-49a2-a7dc-bc1c90ccb653';  -- G3 FAIL
  tmpl   uuid := '3a94fe3e-4f85-49c8-9127-f4b9c02fdd9e';  -- Corning template, G3 FAIL
  r jsonb := '{}'::jsonb;
  k text := 'harness-key-0001';
begin
  r := r || jsonb_build_object('t01_unknown_publish', public.bl_director_publish(nvidia, 'nobody@example.invalid', 'PUBLISH'));
  r := r || jsonb_build_object('t02_unknown_feedback', public.bl_director_feedback_add(meta, 'nobody@example.invalid', 'x', k));
  r := r || jsonb_build_object('t03_null_email', public.bl_director_publish(nvidia, null, 'PUBLISH'));
  r := r || jsonb_build_object('t04_owner_is_reviewer', public.bl_director_is_reviewer(v_owner));
  r := r || jsonb_build_object('t05_not_confirmed', public.bl_director_publish(nvidia, v_owner, 'yes'));
  r := r || jsonb_build_object('t06_empty_feedback', public.bl_director_feedback_add(meta, v_owner, '   ', k));
  r := r || jsonb_build_object('t07_feedback', public.bl_director_feedback_add(meta, v_owner, 'Peer paragraph: cited sources do not name Meta as a customer.', k) - 'reviewer');
  r := r || jsonb_build_object('t08_feedback_replay', public.bl_director_feedback_add(meta, v_owner, 'double click', k) ? 'replayed');
  r := r || jsonb_build_object('t09_feedback_rows', (select count(*) from public.bl_director_feedback where bl4_brief_id = meta));
  r := r || jsonb_build_object('t10_meta_state', (select director_state from public.v_bl_director_queue where bl4_brief_id = meta));
  r := r || jsonb_build_object('t11_meta_publish', public.bl_director_publish(meta, v_owner, 'PUBLISH'));
  r := r || jsonb_build_object('t12_template_publish', public.bl_director_publish(tmpl, v_owner, 'PUBLISH'));
  r := r || jsonb_build_object('t13_nvidia_state_before', (select director_state from public.v_bl_director_queue where bl4_brief_id = nvidia));
  r := r || jsonb_build_object('t14_nvidia_publish', public.bl_director_publish(nvidia, v_owner, 'PUBLISH') - 'reviewer' - 'published_at');
  r := r || jsonb_build_object('t15_nvidia_replay', public.bl_director_publish(nvidia, v_owner, 'PUBLISH') ? 'replayed');
  r := r || jsonb_build_object('t16_publish_actions', (select count(*) from public.bl_director_actions where bl4_brief_id = nvidia and action = 'publish'));
  r := r || jsonb_build_object('t17_signoffs', (select count(*) from public.briefing_signoff where bl4_brief_id = nvidia));
  r := r || jsonb_build_object('t18_live', (select jsonb_build_object('status', status, 'version', version, 'refs', jsonb_array_length(source_refs)) from public.briefings where id = '3feb40ac-2fab-47a9-bcec-b9657353eb8e'));
  r := r || jsonb_build_object('t19_snapshots', (select count(*) from public.briefings_versions where briefing_id = '3feb40ac-2fab-47a9-bcec-b9657353eb8e' and kind = 'snapshot'));
  r := r || jsonb_build_object('t20_nvidia_state_after', (select director_state from public.v_bl_director_queue where bl4_brief_id = nvidia));
  r := r || jsonb_build_object('t21_feedback_after_publish', public.bl_director_feedback_add(nvidia, v_owner, 'late', 'harness-key-0002'));
  r := r || jsonb_build_object('t22_queue_rows', (select count(*) from public.v_bl_director_queue));
  raise exception 'HARNESS_RESULT %', r;
end $$;
