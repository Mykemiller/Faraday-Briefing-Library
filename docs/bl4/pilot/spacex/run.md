# BL4-05 pilot run: SpaceX

- Company: SpaceX (Space Exploration Technologies Corp., includes Starlink, xAI/X and Cursor) · queue rank 9 · CIK 1181412
- Start: 2026-12-02 14:42 CT · End: 2026-12-02 15:13 CT (about 31 minutes)
- Result: **G1 PASS on attempt 3** (attempts 1 and 2 FAIL), rendered and stored.

## SEC status check (premise)
EDGAR submissions (fetched 14:42 CT, saved `raw/edgar-submissions.json`) show SpaceX is a **listed reporting company**:
ticker SPCX on Nasdaq, final prospectus under Rule 424(b)(4) filed 2026-06-12, quarterly reports for the quarters ended
30 June and 30 September 2026, results releases as 8-K exhibit 99.1 (4 Aug, 20 Oct 2026). Ran as a reporting company with
those as primary sources. The private-company path was not exercised. Note: in this period SpaceX's SI segment (former
xAI/AI segment) is its largest; the company is now a major AI compute landlord, which made it a strong data-center brief.

## Pack
`bl4_build_pack` → `status: ok`, pack `43eb80e3-e349-4d45-94a9-2329791bed7c` (1.34 MB in `bl4_evidence_packs`).
Counts: 2,020 distinct headlines (2,013 current year), 2,517 raw artifacts, 2,081 linked, 0 own-domain items,
**12 primary documents** (two quarterly reports, ten current reports). `pack.json` holds the head plus the weighted velocity
table; items omitted (too large through the SQL connector). Weighted velocity Jan–Nov 2026 covers 1,929 headlines; December
(84 in two days) excluded. Weights/theme regex in `pack.json` (`weighted_velocity_method`).

## Sources
19 sources: **13 VRF, 6 SRC**. Fetched with `scripts/bl4/fetch-doc.mjs` (via `raw/fetch.mjs`) into `raw/`, `raw/peers/`, `raw/src/`.
- SpaceX VRF: third-quarter release (S1), second-quarter release (S2), final prospectus (S3), quarterly report for Q3 (S4),
  8-K Apollo GPU finance lease (S5), 8-K Cursor merger completion (S6).
- Peers VRF (issuer exhibits): CoreWeave, Nebius, Oracle, Iridium, Viasat, AST SpaceMobile (S13–S18). Evidence pack (S19).
- SRC: SiliconANGLE (S7, share reaction/call remarks), w.media (S8, $44bn GPU notes), TechCrunch (S9, FCC Starmind),
  Converge Digest (S10), DCD x2 (S11, S12). Converge and both DCD pages returned 403 (no Firecrawl key); used the stored
  `public.artifacts.raw_content` text verbatim (`raw/src/*-artifact.txt`). DCD's Apollo article was also 403 and dropped
  in favour of w.media.
- `evidence.json` built by `raw/build_evidence.py` (verbatim slices, whitespace collapsed, passages joined by " [...] ").
  `spec.json` built by `raw/build_spec.py`. 90 derived entries (30 of them no-op "$X million = X" conversions added by
  `raw/precheck.mjs` because SEC tables are in bare millions).

## G1
| Attempt | Result | Blockers |
|---|---|---|
| 1 | FAIL | schema_invalid: a continuation section ("The balance sheet behind the build") had an empty heading; the renderer contract needs empty **kicker**, not heading |
| 2 | FAIL | number_mismatch x4: my rounding — 1,372/48,069 = 2.85% written as 2.9%; 164.05/38.55 = 4.26 written as 4.2 (each failed in derived and in the paragraph) |
| 3 | PASS | none |

Between attempts I ran two local lints (not G1): `raw/precheck.mjs` (number coverage via the exported `extractNumbers`,
auto-adds bare-millions conversions) and, after attempt 2, `raw/fcheck.mjs` (formula vs value at 1%). Final stats: body
**2,445 words**, thesis 70, punchline 38, take position 47, personas 62/61/58, **7 figures** (agreements timeline,
financials, unit economics bridge, where they play, profit pool, peers, signal velocity), 6 watch items after as_of.

## DB rows written
- `briefing_reviews` **19ad9f48-b264-44ea-b56d-64561cb5e567** (G1-AUTO, PASS, blockers []), read back. Attached to the
  **existing** SpaceX `briefings` row **07e52875-74f5-44e0-830b-469a3a7965f3** (status planned, **tier `profile`**,
  version 1, created 2026-11-09). No new briefings row created.
- `bl4_briefs` **efbf6ba8-8c40-4f10-bacd-a9900be0cbd0** (standard, as_of 2026-12-02, g1_result PASS, version 1). HTML sent in
  11 chunked appends, each checked against the local cumulative md5 (one chunk lost a trailing space; fixed with a one-space
  append, md5 then matched). Final `md5(html)` = ce90c7687fb647b3f64c2beba8efd899, length 165,962 = `briefing.html`.
  `spec` set from the JSON embedded in the stored HTML (title, 7 figures, 90 derived read back).
- `bl4_company_queue`: status `g1_pass`, attempts 3, last_run set, note appended.
- No `bl4_logos` row → `logo` null.
- Notion: four gate lines appended to page 41389a0c1680803dbb99e929c19d402d.

## Rule and pipeline observations
1. **Queue flag fine this time, but status context is missing.** `has CIK` was correct; nothing in the queue says the company
   listed in June 2026. The pack did pick up 12 primary documents.
2. **Continuation sections are a trap.** render.md says a continuation has an empty `kicker`; the schema requires a non-empty
   `heading`. I emptied both and lost an attempt. Worth one line in the brief.
3. **1% tolerance on rounded percentages** (again): 2.85→2.9 is 1.7% relative, 4.256→4.2 is 1.3%. Writers are pushed to
   false precision ("2.85%", "4.26 times").
4. **Unit-blind matching**: 30 of 90 derived entries are no-op million conversions. A rule that accepts "$X million" when a
   cited source shows X in a table headed "in millions" would remove most of them.
5. **Signs**: G1 drops minus signs. I wrote losses in prose as "a loss of $273 million". In the absorption table I wrote
   "-$2,237 million (loss)" / "-23.4% (est., loss)" for clarity; G1 matched 2,237/23.4 (sign ignored, so a sign error
   would pass). The renderer's absorption panel draws a negative-height bar (invisible) with an overlapping "-23.4% est"
   label; the caption warns.
6. **Financials figure** plots Adjusted EBITDA in the `net_income` field (GAAP net income was negative in 6 of 7 quarters);
   legend/table still say "Net income" and the margin column says "Net income margin". Caption explains. Needs the coming
   `labels.series` override.
7. **Layer rules assume optical suppliers.** Mapped passive = satellite connectivity (Starlink, Iridium, Viasat, AST),
   active/system = AI compute sold to others (SpaceX SI, CoreWeave, Nebius, Oracle OCI); said so in captions and prose. The
   renderer still prints "Passive layer: fiber, cable, connectivity" / "Active / system layer: transceivers, lasers…", the
   persona card is "Competing equipment and cable vendors", and `profit_pool_missing` forced a `cpo_effect` sentence (written
   as "not applicable").
8. **Bridge panel wording**: "Customer cash" sums deferred-revenue inflow (customer) and supplier rebates (partner) to 13.1%;
   the spec's own customer-funding metric is 10.2%. Tooltip says "segment net income margin" (here operating margin).
9. **Byline renders "Faraday Intelligence desk desk"**: the renderer appends " desk" to `byline`. Left as is to keep the stored
   spec identical to the one G1 validated; set byline to "Faraday Intelligence" in future runs.
10. **record-g1 attached a standard-tier PASS to a `profile` briefings row** (same pattern as NVIDIA/Anthropic `deep`).
11. Not-advice line: not put in `take.basis`; the renderer appends it once.
12. Large HTML through the SQL connector is still the slowest step (~166 KB, 11 calls).

## Content notes (for the editor)
- SiliconANGLE calls Q3 SpaceX's "first-ever profit"; the prospectus shows 2024 net income of $791 million, so the claim was
  not repeated.
- "Customer B" (34.5% of Q3 revenue) is not identified in filings; the brief does not name it as Anthropic.
- The $45 billion "run to term" figure for the Anthropic agreement is Faraday arithmetic (1.25 × 36), labelled; the reading
  that the gap to $14.1 billion reflects the 90-day termination right is flagged as Faraday's interpretation.
