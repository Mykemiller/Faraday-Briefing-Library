# BL4-06 run: Samsung Electronics (cmp_fe546279a62683de, queue rank 15)

- First pass 19:41–19:42 CT: PACK · PARKED (thin, pack 4f841daf: no primary, no own-domain item). The orchestrator then ingested
  Samsung's five issuer releases as artifacts and rebuilt the pack.
- Second pass: start 2026-12-02 20:02 CT · end 20:24 CT (about 22 minutes).
- **Result: G1 PASS (attempt 1 FAIL, attempt 2 PASS; attempt 2 recorded), rendered and stored.**

## Pack
Pack `a217863e-987d-400b-80ed-de6ded2d2561` (built 2026-12-03 02:02 UTC, status ok; `bl4_build_pack` NOT re-called).
Counts: 2,315 distinct headlines (2,284 current year), 3,377 raw artifacts, 1,707 linked, 5 own-domain items, 0 primary documents.
`pack.json` holds the full pack (1,490,768 chars in DB, md5 2692669a…; the stored pack has no `pack_id` key, so one was added
locally, which changes the local file's hash). Weighted velocity: `work/velocity.py` → `work/velocity.json` (Jan–Nov, 2,260
headlines; tier counts 49 at 1.0, 1,924 at 0.6, 287 at 0.25; December's 24 excluded). Per-month tier counts are in the S16 text.

## Sources: 16 (12 VRF, 4 SRC)
- VRF: Samsung Q4/FY2025, Q1, Q2 results, Q3 guidance, Q3 results (S1–S5; text = `issuer-releases.json`, md5-identical to
  `artifacts.raw_content` for all five); Micron FQ4 2026 and Sandisk FQ1 2027 8-K ex. 99.1 (fetched now); TSMC, GlobalFoundries,
  Intel, NVIDIA slices reused verbatim from the Intel evidence; the pack (S16, velocity only).
- SRC (verbatim `raw_content`, non-Google URLs): Manufacturing Magazine (2027 HBM sold out, flagged as secondary), Cloudnews
  (Apple DRAM deal, flagged unconfirmed), Mobile World Live (China shipments), heise (memory market, ~$73bn Samsung, third-party est.).
- Figures in KRW trillion as published; nothing converted. Build: `work/build.py` (evidence + spec, every derived value computed).

## G1 attempts
| # | Time | Result | Blockers |
|---|---|---|---|
| 1 | 20:10 CT | FAIL | `number_mismatch` ×1: "193 billion" (heise) — source prints "193 Milliarden", which parses as bare 193. |
| 2 | 20:11 CT | PASS | none. Fix: identity derived "193 billion" = 193 (S15); plus accuracy-only wording edits (dropped unsupported "largest" claims, base-die sentence re-anchored on S1). Recorded. |

Final: body 2,015 words; thesis 65; punchline 32; take position 45; 7 figures; 51 derived; 4 forward watch items (all estimated).

## DB rows (all read back)
- `briefing_reviews` **9396ee2f-4ab1-4fd6-9753-2e2e18e37020** (G1-AUTO, PASS, bl4-g1). record-g1 created a new `briefings` row
  **a2addcd3-d037-41e8-9568-6a41259dde57** (tier standard, status planned, v1) — none existed.
- `bl4_briefs` **62d9d0e6-bafc-41a6-b089-93e67869662d** (standard, as_of 2026-12-02, PASS, v1). HTML 154,073 chars, md5
  d5d51787115b93f22a11d69e0faecf93 = local `briefing.html`. Written as head + Intel row's identical stylesheet + 4 md5-guarded
  chunks + Intel row's identical script tail; spec parsed from the embedded JSON (7 figures, 51 derived, 16 sources).
- `bl4_company_queue`: g1_pass, attempts 2, last_run 2026-12-03 02:22 UTC, note appended. No `bl4_logos` row → logo null.
- Notion: four gate lines appended to page 41389a0c….

## Rule and pipeline observations
1. **Foreign-language secondary numbers.** "193 Milliarden US-Dollar" parses as bare 193; quoting it as "193 billion" needs an
   identity derived. Same class as P3 (units), for non-English scale words.
2. **KRW trillion tables.** The guidance release prints bare "86.06 / 12.17 (in trillion won)" while prose prints "KRW x trillion",
   so figure rows needed 10 identity derived entries (P3 again).
3. **No net income, no tax rate.** Samsung's releases give operating profit only, so incremental ROIC is pre-tax and measures
   repricing of existing plant (405.3% nine-month). The rule accepts it; a reader could misread a 400%+ "return on capital".
4. **No year-ago segment data**: DS growth year over year is not derivable, so the peer row is whole-company Samsung.
5. **Renderer still optical-flavoured** (persona card "Competing equipment and cable vendors"; capital panel has no funding rows
   because none is disclosed). The page also carries the renderer's "Not yet signed off" banner, as other rows do.
6. P8 did not bite here only because Samsung had no `briefings` row; the pack thin rule (non-SEC issuers) was fixed by ingest, not by rule.
