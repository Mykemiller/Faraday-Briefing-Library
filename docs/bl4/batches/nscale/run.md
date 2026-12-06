# BL4-06 run: Nscale

- Company: Nscale (`cmp_1cc31ddab4cfb12a`). Queued as private. On EDGAR it is **Nscale plc, CIK 2110365**, with an
  S-1 filed 2026-09-18 and an S-1/A filed 2026-11-12. The S-1/A carries KPMG-audited FY2024/2025 statements, so the P2
  private-company path (`not_disclosed`) does not apply and real metrics were computed (`audited_statements: true`).
- Start: 2026-12-05 20:03 CT · End: 2026-12-05 20:31 CT
- Tier: standard · as_of 2026-12-05 · byline Faraday Intelligence

## Pack

- `pack_id` db235596-bfc6-4ad3-bbdc-fd784c0f9660, status `ok`, window 2025-12-06 to 2026-12-06.
- Counts: 808 distinct headlines (796 in the current year), 1,347 fts, 1,355 raw and 1,267 linked artifacts, 2 own-domain items, 0 primary documents.
- Velocity: 808 items were classified with `raw/classify_velocity.py`:
  - tier: aggregator 655 · trade 107 · issuer 27 · partner 19
  - theme: operating 389 · market 349 · other 70
  - Google News URLs are keyed by publisher for the once-per-day domain cap.
  - `velocity.mjs` ran Jan–Nov 2026 and dropped 4 items. December was excluded as a partial month.

## Sources

The spec cites 20 sources: 7 VRF and 13 SRC.

| Source | Content | How it was obtained |
|---|---|---|
| S1 | The Nscale S-1/A, 16 verbatim slices | Fetched DB-side with `public.artifact_body_sec_http_get` (sec.gov only, read-only GET); tags stripped and entities decoded locally (`raw/s1a-20261112.txt`) |
| S2–S6 | CoreWeave, Nebius, Applied Digital, Microsoft and Oracle results releases | Reused verbatim from `nebius/evidence.json` |
| S7 | The velocity table | Computed from the pack |
| S8–S20 | Secondary coverage | Pack artifact `raw_content` |

## G1

- Run 1: FAIL, 1 blocker, `number_mismatch`: "figures[1].rows[4]: -671.8 is not in S1 or derived".
  - Fix: bare-number derived entries `-671.8` (= -1691.9 + 1020.1) and `166.9` (= 307.5 - 140.6). The scaled
    "$ million" derived entries already existed, but financials figure rows are bare numbers.
- Run 2: PASS, 0 blockers.
- Run 3: PASS, 0 blockers. Accuracy-only wording edits:
  - "late October" changed to "at the turn of November"
  - Loughton wording in the procurement persona
  - "Capacity Media" changed to "Capacity"
  - "pending Anyscale acquisition"
  - watch 3 and watch 4 trigger wording
  - profit-pool shift_effect
  - No numbers changed.
- `record-g1.mjs` SQL was executed once, for run 3. `briefing_reviews` 76a0ca96-d07c-4fc8-b297-94f8d1d28f98 has
  G1-AUTO PASS with blockers `[]`. It created a new `briefings` row, 058f167b-1df4-47e7-984a-9d922c2660b2 (v1,
  standard, status `planned`).
- Final stats: thesis 67 words, punchline 29 words, take position 48 words, body 2,211 words, 7 figures, 3 personas, 4 forward watch items.

## Render and DB

- No `bl4_logos` row, so `logo: null`.
- `briefing.html`: 161,763 chars, md5 74789615e130866be3d11796780a9ba2. The embedded spec equals `spec.json`.
- `bl4_briefs` 22ef40a4-bbde-4fe5-9675-a4613b125e3e (v1, standard, g1_result PASS).
  - The HTML was inserted in five guarded steps. Literal segments plus `substr()` of shared CSS and JS from reference
    row 7194a913. Each step checked the prefix length and md5.
  - Read back: md5(html) matches the local file; the spec was set from the embedded JSON, title correct, 7 figures.
- `briefing_reviews.bl4_brief_id` is linked.
- `bl4_company_queue`: status `g1_pass`, attempts 3, last_run set.

## Rule observations

- The queue's private flag was stale (the agent brief's warning holds). An S-1 filer with audited statements must not
  take the P2 not-disclosed path.
- Override deviation: the artifact-only text plus `fetch-doc` path had no primary document for Nscale (pack
  `primary_documents` 0, artifacts mostly stubs). The S-1/A was fetched through the DB-side sec.gov GET function.
- Derived matching is literal about form. A figure row needs a bare-number derived entry (`-671.8`) even when the
  scaled "$ million" entry for the same arithmetic already exists. This is mildly redundant.
- The reported IPO delay to 2027 exists in the pack only as Google News redirect stubs. There was no citable publisher
  URL or body text, so it was omitted.
