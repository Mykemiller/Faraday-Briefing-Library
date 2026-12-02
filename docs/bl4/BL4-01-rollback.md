# BL4-01 rollback

For migration `supabase/migrations/20261202025952_bl4_01_foundations.sql`. Per the repo protocol,
functions are retired by rename + revoke (never dropped); the new tables are empty of anything other
than BL4 output, so they are renamed out of the way too. Run in one transaction:

```sql
begin;
alter function public.bl4_build_pack(text, int) rename to bl4_build_pack_retired_20261202;
alter function public.bl4_cluster_companies() rename to bl4_cluster_companies_retired_20261202;
alter function public.bl4_headline_key(text, text) rename to bl4_headline_key_retired_20261202;
alter function public.bl4_norm_name(text) rename to bl4_norm_name_retired_20261202;
revoke all on function public.bl4_build_pack_retired_20261202(text, int) from service_role;
revoke all on function public.bl4_cluster_companies_retired_20261202() from service_role;
alter table public.bl4_logos rename to bl4_logos_retired_20261202;
alter table public.bl4_briefs rename to bl4_briefs_retired_20261202;
alter table public.bl4_company_queue rename to bl4_company_queue_retired_20261202;
alter table public.bl4_evidence_packs rename to bl4_evidence_packs_retired_20261202;
alter table public.bl4_company_cluster rename to bl4_company_cluster_retired_20261202;
commit;
```

Confirm with `select to_regclass('public.bl4_company_queue')` → null.
