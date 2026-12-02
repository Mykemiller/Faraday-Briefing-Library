# BL4-01 production apply (FDY-569)

- **PR:** #59, merged 2026-12-02 05:49 UTC (commit 41149c9).
- **Applied:** 2026-12-02 ~13:30 UTC with the Supabase connector (`apply_migration`, name
  `bl4_01_foundations`). This is outside the 07:00–09:00 UTC window. The SQL is the merged file with
  its header and inline comments shortened; every statement is unchanged.
- **Inventory before:** `to_regclass('public.bl4_company_queue')`, `public.bl4_company_cluster` and
  `to_regprocedure('public.bl4_build_pack(text,int)')` were all null, and no row in
  `schema_migrations` for this file.
- **DB Lane:** FDY-567 still carried the `DB Lane` label (last updated 02:16 UTC, about 11 hours
  earlier). Myke's instruction to apply took precedence. The migration creates only new `bl4_*`
  objects, so it cannot collide with FDY-567's work.

## Verify (2026-12-02 13:33 UTC)

```json
{
  "migration_recorded": 1,
  "anon_or_authenticated_table_grants_on_bl4": 0,
  "bl4_policies": 5,
  "public_execute_on_bl4_functions": 0,
  "cluster": { "upserted": 7595, "cluster_rows": 7595, "companies_clustered": 4323, "ambiguous_count": 185 },
  "corning_cluster": ["Corning [name]", "Corning Inc [name]", "Corning Incorporated [name]", "Corning Optical Communications [alias]"],
  "corning_pack": {
    "pack_id": "8ee4d2e2-f7ff-4f19-8831-73e792c13591",
    "status": "thin",
    "counts": { "raw_artifacts": 347, "linked_artifacts": 290, "fts_artifacts": 340, "distinct_headlines": 261,
                "distinct_headlines_current_year": 261, "primary_documents": 0, "own_domain_items": 0,
                "by_source_type": { "web_news": 343, "sec_filing": 2, "financial": 1, "academic": 1 } },
    "velocity": [16, 8, 22, 6, 23, 28, 31, 32, 50, 33, 12, 0]
  }
}
```

Against the rolled-back run of 2026-12-01 21:05 CT: the cluster grew from 7,508 rows to 7,595 and
from 4,283 companies to 4,323, with 185 ambiguous entities instead of 183, because the entity tables
grew overnight. Corning's distinct-headline count is unchanged at 261.

The pack stays `thin` because Corning has no `company_cik` row, no `sec_filings` and no
`website_url`. BL4-04 is set to fix that. Both `sec_filing` artifacts in the pack belong to other
issuers that name Corning (Clearfield's 10-K and a QuantumScape exhibit), not to Corning itself.
