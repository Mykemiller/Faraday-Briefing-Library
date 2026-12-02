-- FDY-578 (BL4-01b): bl4_build_pack finds primary SEC filings through company_cik as well as company_uid.
-- Why: Alphabet (cmp_cafc7170ed01c2f5) parked as thin in the BL4-05 pilot because its 2,749 filings
-- (CIK 1652044) are keyed to the duplicate record cmp_2931ec6494bb700e. 15 company_cik pairs share a CIK.
-- Method: patch the deployed body with an asserted replace(), guarded by the body's md5 (CLAUDE.md rule 7).
-- Rollback: the same DO block with the two strings swapped and the new body's md5 as the guard.
do $$
declare d text := pg_get_functiondef('public.bl4_build_pack'::regproc); n text;
begin
  if md5(d) <> 'f075014b84cc9d36cb453cac23a26f8b' then raise exception 'bl4_build_pack drifted from the audited body'; end if;
  n := replace(d, $q$where s.company_uid = p_company_uid and s.form_type in ('8-K','10-Q','10-K')$q$,
    $q$where (s.company_uid = p_company_uid or s.cik in (select k.cik from public.company_cik k where k.company_uid = p_company_uid)) and s.form_type in ('8-K','10-Q','10-K')$q$);
  if n = d then raise exception 'patch did not apply'; end if;
  execute n;
end $$;
