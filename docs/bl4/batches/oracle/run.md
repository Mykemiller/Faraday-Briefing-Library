# BL4-06 run: Oracle

- Company: Oracle · `cmp_a189c633d9995e11` · CIK 1341439 · queue rank 12 · public (NYSE: ORCL; EDGAR filings current)
- Start: 2026-12-02 19:18 CT · End: 2026-12-02 19:40 CT
- **Result: G1 PASS (2 runs, both PASS, 0 blockers), rendered and stored.**

## Pack
`bl4_build_pack('cmp_a189c633d9995e11')` returned pack `1ae8b433-ce69-474d-a688-bc3b800b4063`, status `ok`, window
2025-12-03 to 2026-12-03. Counts: 1,882 distinct headlines (1,846 current year), 3,469 raw artifacts, 2,282 linked,
12 primary documents, 4 own-domain items. `pack.json` holds the full pack (1.3 MB). Weighted velocity is computed
by `raw/velocity.py` → `raw/velocity.json` (tier 1.0: 147 headlines, 0.6: 1,291, 0.25: 396; Jan to Nov).

## Sources: 18 (13 VRF, 5 SRC)
- VRF: Oracle results releases for the Nov 2025, Feb 2026, May 2026 and Aug 2026 quarters (8-K ex. 99.1), the Aug 2026
  10-Q, the Investor Day release (28 Oct 2026), the 4 Nov 2026 offerings 8-K; peers Microsoft, Amazon, Alphabet,
  CoreWeave, Nebius (results releases); the evidence pack (S13, counts only).
- SRC (verbatim `artifacts.raw_content`, checked with a `position()` match): Mobile World Live (Microsoft ending the
  rental), MarketScreener (OpenAI sites slipping to 2028), Capacity (Project Jupiter force majeure), Securities.io
  (OpenAI contract fully funded), Converge Digest (AI World).
- EDGAR documents fetched with `scripts/bl4/fetch-doc.mjs` (plain) via `raw/get.mjs`; text in `raw/*.txt` with numeric
  entities decoded. `raw/evidence_build.py` slices verbatim passages; `raw/spec_build.py` writes the spec.

## G1 attempts
1. 19:28 CT · PASS · 0 blockers · body 2,244 words.
2. 19:29 CT · PASS · 0 blockers · body 2,255 words · thesis 71 · punchline 32 · 7 figures · 5 forward watch items.
   Run 2 only fixed wording: an unsupported superlative in the thesis ("largest capital programme"), the kicker
   "nearly tenfold" and the RPO-versus-guidance comparison. Recorded once, for run 2.

## DB rows (all read back)
- `briefing_reviews` `125b7868-0147-4b7b-a8c5-ae26d8d882ea` (G1-AUTO, PASS, briefing `41b23420-8f80-4394-bc7c-9817d7a947ae`, v1).
- `bl4_briefs` `3ba72286-7d0f-4cf7-9506-41ffd8fdbd82`: tier standard, as_of 2026-12-02, g1_result PASS, HTML 157,323
  chars, md5 `d707ccc8951dcedc653c06c6afe44dcd`, the same as the local `briefing.html`; spec parsed from the embedded JSON.
- `bl4_company_queue`: `g1_pass`, attempts 2, last_run 2026-12-03 01:39 UTC. No logo in `bl4_logos`.

## Rule and template problems
1. **record-g1 attached to the wrong tier (P8 still live).** The review landed on the existing `briefings` row, which is
   tier `deep`, not standard. `bl4_briefs` says standard, so the two disagree.
2. **Optical vocabulary is still in the renderer.** The persona card heading reads "Competing equipment and cable vendors",
   and the profit-pool legend prints "Passive layer / Active / system layer / Compute" even though `labels.layers` is
   set (the table and peers figure do use the labels). For a cloud company I mapped passive = GPU clouds, active/system =
   full-stack hyperscale clouds and `cpo_effect` = customer-funded hardware, and said so in the captions.
3. **Units (P3).** The numbers are matched exactly, with no tolerance. A bare "28,499" in a release table does not match
   "28,499 million" or "$28.5 billion", so I had to add 13 identity or scale `derived` entries (46 in total).
4. **Loose matching on small percentages (P7).** "10%" and "25%" in the absorption paragraph passed only because S1
   happens to contain those digits elsewhere. The check is too loose for small values.
5. **Pack source tier (P9).** I followed the brief and tiered the pack VRF, but used it only for the velocity counts and
   no other fact.
6. **Storage cost.** Writing 157 KB through the connector took 4 chunked calls. I cut it down by reusing the identical
   CSS and JS blocks from another `bl4_briefs` row (`efbf6ba8…`, md5-checked), and each chunk was guarded by an md5 check.
   A server-side writer is still the fix.
7. Most secondary artifacts are headline-only with news.google URLs, which are unusable as sources. Only five had a
   publisher URL and text, so most of the market narrative rests on filings.
