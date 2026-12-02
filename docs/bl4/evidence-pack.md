# BL4 evidence pack

Built by `public.bl4_build_pack(p_company_uid text, p_months int default 12) returns jsonb`
(migration `20261202025952_bl4_01_foundations.sql`). Every call inserts one row into
`public.bl4_evidence_packs` (`status`, `counts`, `pack`) and returns the pack plus `pack_id`.
Packs live in the jsonb column, not the storage bucket (the MCP connector cannot write storage objects).

## Where evidence comes from

1. **Cluster.** `bl4_cluster_companies()` maps company-type `entities` to `companies` on a normalised
   name (`bl4_norm_name`: lowercase, punctuation stripped, trailing inc / incorporated / corp /
   corporation / co / ltd / plc / llc / group / holdings removed). Canonical-name match = `name`/`high`;
   alias match = `alias`/`medium`. An entity that fits two or more companies is left unmatched and
   returned in `ambiguous` (see `BL4-01-ambiguous-entities.json`).
2. **Linked artifacts.** `artifact_entities` rows for any clustered entity, inside the window.
3. **Full-text artifacts.** `artifacts.fts @@ phraseto_tsquery('english', canonical_name)`, re-checked for
   the literal name on word boundaries. The fts column uses the `english` config, which stems
   "Corning" to "corn": without the re-check, 146 of 485 Corning hits were corn-crop and Cornelis
   Networks stories.
4. **Primary.** Latest 12 `sec_filings` rows (8-K / 10-Q / 10-K) for the company_uid.

Window: `current_date - p_months` to `current_date`, on `coalesce(published_at, discovered_at)`.

## De-duplication

Headline key = `bl4_headline_key(title, publisher)`: drop a trailing `" - <publisher>"` (or, when the
publisher is unknown, any short trailing `" - X"` — the Google News shape), lowercase, strip punctuation.
Within a key group the kept row is the first direct (non-`news.google.com`) URL, then the earliest; the
item `date` is the group's earliest date.

## Status

`thin` when (no primary row **and** no item from the issuer's own domain) **or** distinct headlines < 25;
else `ok`. Own domain = host of `companies.website_url` (or a subdomain of it).

## Shape (trimmed Corning example, rolled-back run 2026-12-01 21:05 CT)

```json
{
  "company": {
    "uid": "cmp_d1659d567cb4b8ac", "name": "Corning", "domain": null,
    "aliases_used": ["Corning", "Corning Inc", "Corning Inc.", "Corning Incorporated",
                     "Corning Optical Communications", "GLW"],
    "entity_ids": ["0d56a8af-…", "60dc2718-…", "744efbf5-…", "e4e9622a-…"]
  },
  "window": { "from": "2025-12-01", "to": "2026-12-01", "months": 12 },
  "status": "thin",
  "counts": {
    "raw_artifacts": 346, "linked_artifacts": 289, "fts_artifacts": 339,
    "distinct_headlines": 261, "distinct_headlines_current_year": 261,
    "primary_documents": 0, "own_domain_items": 0,
    "by_source_type": { "web_news": 342, "sec_filing": 2, "financial": 1, "academic": 1 }
  },
  "items": [
    { "artifact_id": "1eb5cb70-…", "date": "2026-11-27", "publisher": null,
      "title": "Stadium antenna flop costs Corning its insurance coverage bid",
      "url": "https://www.insurancebusinessmag.com/…", "summary": "Corning faced insurance coverage denial…",
      "source_type": "web_news" }
  ],
  "primary": [],
  "velocity": [ { "month": "2026-01", "distinct_headlines": 16 }, "…",
                { "month": "2026-12", "distinct_headlines": 0 } ],
  "co_mentions": [ { "company_uid": "cmp_e9a23cbc45515895", "name": "Meta", "shared_artifacts": 39 }, "…" ],
  "pack_id": "…"
}
```

`items[]`: artifact_id, date, publisher, title, url, summary (enrichment summary, else envelope
summary), source_type — newest first. `co_mentions[]`: top 25 other clustered companies by shared raw
artifacts. `velocity[]`: one row per month of the current year to date, zero-filled.
