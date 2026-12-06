-- BL4-10 (FDY-581) — load state (Lane B) and topic (Lane C) briefings into public.bl4_briefs AFTER the PR merges.
--
-- Run order:
--   1. The PR is merged to main and migration 20261203052143_bl4_10_subject_columns.sql is applied
--      (bl4_briefs.subject_type / subject_key exist, company_uid is nullable). The guard below refuses otherwise.
--   2. Fill the VALUES list in section 2 from each subject's load.json (one row per load.json; the
--      sub-agents write them at docs/bl4/states/<xx>/load.json and docs/bl4/topics/<slug>/load.json).
--   3. Run the whole file once (Supabase SQL editor or the MCP execute_sql). Re-running is safe.
--
-- What it does, per row:
--   - skips the row when bl4_briefs already holds (subject_type, subject_key, briefing_id, version)  -> 'exists'
--   - fetches html_path and spec_path from https://raw.githubusercontent.com/Mykemiller/Faraday-Briefing-Library/main/
--     with extensions.http_get (the BL4-08 public-repo pattern, as in scripts/bl4/load-from-repo.mjs)
--   - inserts only when md5(html) = html_md5 AND md5(spec) = spec_md5                                -> 'inserted'
--     (a mismatch means main moved or the load.json is stale: nothing is written)                     -> 'md5 mismatch …'
--   - links briefing_reviews.bl4_brief_id when briefing_review_id is given and that row has none yet
--
-- Paths: the state sub-agents render to docs/bl4/states/<xx>/<xx>.html (agent-brief-states.md §11), not
-- briefing.html, so each row names both files explicitly. Use the exact html_path / spec_path in load.json.
-- To pin a commit instead of main, replace 'main' in v_base with the 40-char sha.
--
-- Writes: public.bl4_briefs (insert only) and public.briefing_reviews.bl4_brief_id (only where NULL).
-- Rollback: rows inserted here carry company_uid NULL and a subject_type in (jurisdiction, theater, sector);
-- retire them by id per docs/bl4/BL4-01-rollback.md (never a bulk delete).
--
-- Tip — generate the VALUES rows from the load.json files (run in the repo root):
--   for f in docs/bl4/states/*/load.json docs/bl4/topics/*/load.json; do
--     jq -r --arg t "$(case $f in *states*) echo jurisdiction;; *capital*) echo theater;; *) echo sector;; esac)" \
--       '"  ('\($t)', '\(.subject_key)', '\(.briefing_id)'::uuid, \(.version), '\(.tier)', '\(.as_of)'::date, '\(.g1_result)', \(if .briefing_review_id then "'\(.briefing_review_id)'::uuid" else "null" end), '\(.html_path)', '\(.spec_path)', '\(.html_md5)', '\(.spec_md5)'),"' "$f"
--   done        # then drop the trailing comma on the last row

select extensions.http_set_curlopt('CURLOPT_TIMEOUT', '60');

-- ---------------------------------------------------------------------------------------------- 1. guard
do $$
begin
  if not exists (select 1 from information_schema.columns
                  where table_schema = 'public' and table_name = 'bl4_briefs' and column_name = 'subject_type')
     or exists (select 1 from information_schema.columns
                  where table_schema = 'public' and table_name = 'bl4_briefs' and column_name = 'company_uid'
                    and is_nullable = 'NO') then
    raise exception 'BL4-10 load: apply 20261203052143_bl4_10_subject_columns.sql first (bl4_briefs has no subject columns yet)';
  end if;
end $$;

-- ---------------------------------------------------------------------------------------------- 2. load
with v (subject_type, subject_key, briefing_id, version, tier, as_of, g1_result, briefing_review_id,
        html_path, spec_path, html_md5, spec_md5) as (
  values
  -- ===== ORCHESTRATOR: replace the placeholder row with one row per load.json. Examples of the shape: =====
  -- ('jurisdiction', 'US-VA', 'dc4a5cb3-d1e1-4f80-9338-e652480576e5'::uuid, 1, 'standard', '2026-12-03'::date, 'PASS',
  --  '<briefing_reviews.id>'::uuid, 'docs/bl4/states/va/va.html', 'docs/bl4/states/va/spec.json', '<html md5>', '<spec md5>'),
  -- ('theater', 'T-004', '4ec70963-92f9-45ee-afed-499f8a6feec9'::uuid, 1, 'deep', '2026-12-03'::date, 'PASS',
  --  null, 'docs/bl4/topics/capital-concentration/capital-concentration.html',
  --  'docs/bl4/topics/capital-concentration/spec.json', '<html md5>', '<spec md5>'),
  -- ('sector', 'D1', 'fabbed91-2811-4664-b2e7-1e3ac8015377'::uuid, 1, 'standard', '2026-12-03'::date, 'PASS',
  --  null, 'docs/bl4/topics/chips-density/chips-density.html',
  --  'docs/bl4/topics/chips-density/spec.json', '<html md5>', '<spec md5>'),
  -- BEGIN generated rows (scripts/bl4/fill-load-after-merge.mjs)
  ('jurisdiction', 'US-AZ', '90ad95a5-e30e-4486-858c-4a965c3d6261'::uuid, 1, 'standard', '2026-12-03'::date, 'PASS',
   'e5c88aac-b6e6-4297-86e0-0bbd901419d0'::uuid, 'docs/bl4/states/az/az.html', 'docs/bl4/states/az/spec.json', '9e4353ee2615182f487190b3f0f8e135', '3a0f7916010aaca11cb8ea9e1ff71a45'),
  ('jurisdiction', 'US-CA', '0f132f75-637b-43d6-80cb-8af1beaf1227'::uuid, 1, 'standard', '2026-12-03'::date, 'PASS',
   '353ba1ee-2a65-4b55-bb02-6f677c56c0cb'::uuid, 'docs/bl4/states/ca/ca.html', 'docs/bl4/states/ca/spec.json', '0d9efcdf5390dd166e806a7feb659eb7', '34890cadcf731629209c33aa53021a55'),
  ('jurisdiction', 'US-GA', 'c76af9f3-2767-40e1-ae51-594a06395f4e'::uuid, 1, 'standard', '2026-12-03'::date, 'PASS',
   'd9bcbd93-4b21-4217-97cc-3632eb4515df'::uuid, 'docs/bl4/states/ga/ga.html', 'docs/bl4/states/ga/spec.json', 'cbfa767cb146d7d9b347f437d92fa555', '26fa12303a150c3a36e2bf0d7e5c3715'),
  ('jurisdiction', 'US-IA', '601f3287-bf57-4436-8fb1-2f6cb30522d5'::uuid, 1, 'standard', '2026-12-03'::date, 'PASS',
   '6be7b02d-9327-472f-8591-842160efe217'::uuid, 'docs/bl4/states/ia/ia.html', 'docs/bl4/states/ia/spec.json', '2ace1109d5e723f93e8eafca79f683c2', 'a73d9b6b364d1e2488075fa883a38f03'),
  ('jurisdiction', 'US-IL', 'e659a7e9-3259-46be-8283-6819b6dfe5db'::uuid, 1, 'standard', '2026-12-03'::date, 'PASS',
   '2085fad6-65fc-4313-8075-a98028f88643'::uuid, 'docs/bl4/states/il/il.html', 'docs/bl4/states/il/spec.json', '5a0d54a2f10af2a1785354464d22f8b7', '38b08bae908cc9e1531c7282555030f9'),
  ('jurisdiction', 'US-IN', '262e7f05-12a2-4577-8a8b-3be58862f961'::uuid, 1, 'standard', '2026-12-03'::date, 'PASS',
   '9b1e10e1-e8ee-4a72-b5a8-2325f869099f'::uuid, 'docs/bl4/states/in/in.html', 'docs/bl4/states/in/spec.json', 'd705d58a7f161d402c733fafa472f702', 'bc37ec3eb01b6d4faf1b894b3774db35'),
  ('jurisdiction', 'US-MN', 'b7cc3fd2-b749-4f9b-993b-64467ba0ab20'::uuid, 1, 'standard', '2026-12-03'::date, 'PASS',
   '5ccc71f1-28c9-4f95-af35-fc1581e219d6'::uuid, 'docs/bl4/states/mn/mn.html', 'docs/bl4/states/mn/spec.json', 'b6ae1aab0106cb48d12d43b1344e0267', 'dd4d74f0e37f4e84e810cb7a4ac15c33'),
  ('jurisdiction', 'US-NC', '7cd6dc6b-a4cd-41e5-ad89-c42ecea54a99'::uuid, 1, 'standard', '2026-12-03'::date, 'PASS',
   '73219e72-9d9a-43d4-bf4e-c021262c4861'::uuid, 'docs/bl4/states/nc/nc.html', 'docs/bl4/states/nc/spec.json', '4d88af37fdbb430bfac267d7d0acf935', 'd7e0437369b726a32106226a90953e19'),
  ('jurisdiction', 'US-NJ', '5a8f3e35-bfa5-4381-b553-2266b59c5a28'::uuid, 1, 'standard', '2026-12-03'::date, 'PASS',
   '4763785c-767e-4f16-9510-04967b2c2063'::uuid, 'docs/bl4/states/nj/nj.html', 'docs/bl4/states/nj/spec.json', 'f7afd97c95a6803bd3fceab67844a6bd', '8477ac4db6f7de55aa0258a17bb74cc0'),
  ('jurisdiction', 'US-NV', '850476cd-6211-4851-916c-03848d37103f'::uuid, 1, 'standard', '2026-12-03'::date, 'PASS',
   '0ad5d417-c803-4be2-bc13-b0467a31a8a3'::uuid, 'docs/bl4/states/nv/nv.html', 'docs/bl4/states/nv/spec.json', '01d08c992e587c58070500e824e8be68', 'e0d5e6266815c671d3700112931ebe0a'),
  ('jurisdiction', 'US-NY', 'f9f5118a-d28e-49fb-9abd-af7788b9b9b9'::uuid, 1, 'standard', '2026-12-03'::date, 'PASS',
   '9b3fe8b6-2316-45e1-828e-af27d353ee05'::uuid, 'docs/bl4/states/ny/ny.html', 'docs/bl4/states/ny/spec.json', '623f6f8fbf7ac04fb14f5757429addbd', '1bee7ee1bc937e57228c4fa3d5b26546'),
  ('jurisdiction', 'US-OH', 'afafc6b1-4041-4e1c-bedb-766ceca6dc9e'::uuid, 1, 'standard', '2026-12-03'::date, 'PASS',
   'be8e512b-9dfd-4510-82d2-c3dd5858d53d'::uuid, 'docs/bl4/states/oh/oh.html', 'docs/bl4/states/oh/spec.json', 'f1850e80e84c21ec8203613e6339b1b1', '5d949b357d55bffbf409b0ec4683e57e'),
  ('jurisdiction', 'US-OR', 'dc7abbb9-c385-4baf-a595-6f6c259d8455'::uuid, 1, 'standard', '2026-12-03'::date, 'PASS',
   '13d71365-0d45-4a84-8651-96ad38f7c57d'::uuid, 'docs/bl4/states/or/or.html', 'docs/bl4/states/or/spec.json', '6495b834cf64b6f1eecc5aecc942590e', 'eb47bbaf03314d8188886b92f1f1cab3'),
  ('jurisdiction', 'US-PA', 'eed97585-59e0-4eba-aeeb-1ad1d9790002'::uuid, 1, 'standard', '2026-12-03'::date, 'PASS',
   '6160271d-f6b1-4bd6-b263-7de720759c8e'::uuid, 'docs/bl4/states/pa/pa.html', 'docs/bl4/states/pa/spec.json', '4c8fe9f1e2b5c3268e449b730f293c89', '9001c16fc81a0e373f142b448d37954c'),
  ('jurisdiction', 'US-TN', '1a3ac7e1-d54e-4753-80af-a7d9b2759686'::uuid, 1, 'standard', '2026-12-03'::date, 'PASS',
   'a8b4d4f8-2882-46df-ba41-4ae17bc59d86'::uuid, 'docs/bl4/states/tn/tn.html', 'docs/bl4/states/tn/spec.json', 'bce4ac612e8d61424147a48d8bd8e099', '30eb2624147c33f348484adb0a5d2197'),
  ('jurisdiction', 'US-TX', '0f7921e2-9d6e-40c4-b578-452f272be459'::uuid, 1, 'standard', '2026-12-03'::date, 'PASS',
   'fe8e5c48-2d44-43af-86b5-39b29029a16b'::uuid, 'docs/bl4/states/tx/tx.html', 'docs/bl4/states/tx/spec.json', '74e1ab0f6c85b3c16afe41f63b09afbb', '237a2c47aa473f6a318a31d8d4228157'),
  ('jurisdiction', 'US-UT', 'd13871d3-ce0d-462b-952b-f9cee7a5c7d2'::uuid, 1, 'standard', '2026-12-03'::date, 'PASS',
   '42ce43cd-1bbe-4072-85de-298d1044994a'::uuid, 'docs/bl4/states/ut/ut.html', 'docs/bl4/states/ut/spec.json', '5b46379b133c5115a3d09a3306a70979', '70620282698dd4ffde259757c95bd7b4'),
  ('jurisdiction', 'US-VA', 'dc4a5cb3-d1e1-4f80-9338-e652480576e5'::uuid, 1, 'standard', '2026-12-03'::date, 'PASS',
   '5a2f2518-a277-434d-9337-9b537d8728be'::uuid, 'docs/bl4/states/va/va.html', 'docs/bl4/states/va/spec.json', 'bbb0fd5d7f9a990adc206a4e54f3f906', '0f38d0aaba46765fa7bfb9d52d596284'),
  ('jurisdiction', 'US-WA', '7540e187-c1fb-4691-ac57-e00da1dcb45a'::uuid, 1, 'standard', '2026-12-03'::date, 'PASS',
   '6ccb007b-4486-4153-8623-94ca6d1093b7'::uuid, 'docs/bl4/states/wa/wa.html', 'docs/bl4/states/wa/spec.json', 'd808bf11d82b9649d9da20c2c8202996', 'd2d79aade5bb31ecf3ce0653af995ba9'),
  ('jurisdiction', 'US-WI', 'cbe301c6-e6a5-42bc-9f55-d9514cd234bf'::uuid, 1, 'standard', '2026-12-03'::date, 'PASS',
   '166b321d-5844-460d-870f-e1c29d880edf'::uuid, 'docs/bl4/states/wi/wi.html', 'docs/bl4/states/wi/spec.json', '5669a7e42c4a9ffba88d984eaf25cbae', 'e1debf988ad9defe61ed0d0a913f0e01'),
  ('theater', 'T-004', '4ec70963-92f9-45ee-afed-499f8a6feec9'::uuid, 1, 'deep', '2026-12-03'::date, 'PASS',
   '5b887928-86e9-47e8-93d5-56ffd321878c'::uuid, 'docs/bl4/topics/capital-concentration/capital-concentration.html', 'docs/bl4/topics/capital-concentration/spec.json', '2b579cdd5c34d9a87f034609a0982303', '9da8b9f491a59532c2b4f8903e7117b9'),
  ('sector', 'D1', 'fabbed91-2811-4664-b2e7-1e3ac8015377'::uuid, 1, 'standard', '2026-12-03'::date, 'PASS',
   'df3612ba-3d00-46c7-bcf7-898524bbc7d5'::uuid, 'docs/bl4/topics/chips-density/chips-density.html', 'docs/bl4/topics/chips-density/spec.json', '4dc484c71ccc50ad0ce8a26c030c085c', '9fbfe889a072a1ea2533d5cfc82da398'),
  -- END generated rows
  (null::text, null::text, null::uuid, null::int, null::text, null::date, null::text, null::uuid,
   null::text, null::text, null::text, null::text)   -- placeholder: filtered out below; delete once rows are added
),
cfg as (select 'https://raw.githubusercontent.com/Mykemiller/Faraday-Briefing-Library/main/'::text as v_base),
vrows as (
  select v.* from v
  where v.subject_type is not null
    and v.subject_type in ('jurisdiction', 'theater', 'sector')
),
todo as (
  select r.* from vrows r
  where not exists (select 1 from public.bl4_briefs b
                     where b.subject_type = r.subject_type and b.subject_key = r.subject_key
                       and b.briefing_id = r.briefing_id and b.version = r.version)
),
fetched as materialized (
  select t.*,
         (extensions.http_get(cfg.v_base || t.html_path)).content as html,
         (extensions.http_get(cfg.v_base || t.spec_path)).content as spec
  from todo t cross join cfg
),
ins as (
  insert into public.bl4_briefs (company_uid, subject_type, subject_key, briefing_id, version, tier, as_of, spec, html, g1_result)
  select null, f.subject_type, f.subject_key, f.briefing_id, f.version, f.tier, f.as_of, f.spec::jsonb, f.html, f.g1_result
  from fetched f
  where md5(f.html) = f.html_md5 and md5(f.spec) = f.spec_md5
  returning id, subject_type, subject_key, briefing_id, version
),
link as (
  update public.briefing_reviews br set bl4_brief_id = i.id
  from ins i join vrows r using (subject_type, subject_key, briefing_id, version)
  where r.briefing_review_id is not null and br.id = r.briefing_review_id and br.bl4_brief_id is null
  returning br.id as review_id, i.id as bl4_brief_id
)
select r.subject_type, r.subject_key, r.briefing_id, r.version,
       case when f.subject_key is null then 'exists'
            when i.id is not null then 'inserted'
            when f.html is null or f.spec is null then 'fetch failed'
            when md5(f.html) <> f.html_md5 then 'md5 mismatch (html)'
            else 'md5 mismatch (spec)' end as outcome,
       i.id as bl4_brief_id,
       (select l.review_id from link l where l.bl4_brief_id = i.id) as linked_review_id
from vrows r
left join fetched f using (subject_type, subject_key, briefing_id, version)
left join ins i using (subject_type, subject_key, briefing_id, version)
order by r.subject_type, r.subject_key;

select extensions.http_reset_curlopt();

-- ---------------------------------------------------------------------------------------------- 3. verify
-- select subject_type, subject_key, briefing_id, version, tier, as_of, g1_result, octet_length(html) html_bytes
--   from public.bl4_briefs where company_uid is null order by subject_type, subject_key;
-- select subject_type, subject_key, subject_label from public.v_bl4_signoff_queue where subject_type <> 'company';
