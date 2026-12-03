# BL4-06 run: Broadcom

- Company: Broadcom · `cmp_e7fe7b2de018e182` · CIK 1730168 · queue rank 17 · public (Nasdaq: AVGO; EDGAR filings current, last 8-K 2026-10-27)
- Start: 2026-12-02 19:43 CT · End: 2026-12-02 20:06 CT
- **Result: G1 PASS (2 runs, both PASS, 0 blockers), rendered and stored.**

## Pack
`bl4_build_pack('cmp_e7fe7b2de018e182')` called once: pack `99d3e3b8-6f61-4260-845b-4a01b21ef1f6`, status `ok`, window
2025-12-03 to 2026-12-03 (one row in `bl4_evidence_packs`). Counts: 1,156 distinct headlines (1,147 current year),
2,015 raw artifacts, 1,765 linked, 12 primary documents, 5 own-domain items. `pack.json` keeps the header, primary list
and weighted velocity (the item list stays in the DB row). Weighted velocity was computed in SQL over the pack items
(tier by publisher/host: Broadcom, SEC and wire services 1.0; 412 x.com posts, social and stock-commentary sites 0.25;
other named publishers 0.6; theme by headline regex) → `raw/velocity.json`. Jan–Nov: 1,130 headlines; 59 at 1.0,
562 at 0.6, 509 at 0.25. The per-month tier counts are in S17's evidence text.

## Sources: 25 (17 VRF, 8 SRC)
- VRF: Broadcom results releases for the Nov 2025, Feb, May and Aug 2026 quarters (8-K ex. 99.1); 10-Qs for Feb, May,
  Aug 2026; FY25 10-K; 8-Ks for Google/Anthropic (6 Apr), Apple (6 Jul) and the rack-lease backstop (27 Oct); peer
  releases NVIDIA, AMD, Marvell, Arista, Credo; the evidence pack (S17, counts only).
- SRC: 8 `artifacts.raw_content` excerpts (Converge Digest x7, DatacenterDynamics), all publisher pages 403 to
  fetch-doc. Each excerpt verified verbatim with an md5-of-substring query (17/17 fragments true). No Google News items used.
- Scripts: `raw/get.mjs` (fetch-doc wrapper), `raw/extra_build.py` (S17 + SRC), `raw/evidence_build.py`, `raw/spec_build.py`
  (asserts every derived formula within 1% before writing).

## G1 attempts
1. 19:54 CT · PASS · 0 blockers · body 2,526. (An earlier dry run failed before G1 on my own derived self-check, 1.4% vs
   1.425%, fixed to 1.42%; and one validator pass flagged 99,690 not in S1 because my S1 balance-sheet cut stopped at total
   assets. Fixed by extending the verbatim cut, not by changing the number.)
2. 19:55 CT · PASS · 0 blockers · body 2,530 · thesis 78 · punchline 34 · 7 figures · 5 forward watch items. Wording only:
   removed two unsupported claims (Tomahawk inside the Dell'Oro-ranked systems; capacity "largely spoken for").
   Recorded once, for run 2.

## DB rows (all read back)
- `briefing_reviews` `8756e339-d0a5-4489-822c-85a068cc99d0` (G1-AUTO, PASS, briefing `eb4304f6-47c1-4d1d-8069-2cb3c0816864`, v1).
- `bl4_briefs` `d0896ea7-edb2-40ad-89da-40aa1cbbe3b1`: tier standard, as_of 2026-12-02, g1_result PASS, html 170,937 chars,
  md5 `dd72fe4ce4e91f051d6547762596b296` = local `briefing.html`; spec parsed from the embedded JSON (51 derived, 7 figures, 25 sources).
  Written in 4 md5-guarded calls; the style block and figures script (53,216 chars) copied server-side from Oracle's row
  `3ba72286…` (md5 matched its local file first).
- `bl4_company_queue`: `g1_pass`, attempts 2, last_run 2026-12-03 02:04 UTC. No logo in `bl4_logos`.

## Rule and template problems
1. **P8 still live.** The review attached to the existing `briefings` row, which is tier `deep`; `bl4_briefs` says standard.
2. **Units (P3).** 10 of 51 derived entries are pure scale or identity conversions (e.g. `$29,591 million` = `29591`,
   `$2.65 billion` = 2650.4/1000) because release tables print bare millions.
3. **Loose small-number matching (P7).** I added derived entries for the scenario percentages "10%" and "25%" so they did
   not pass by coincidence; G1 would likely have accepted them anyway.
4. **Optical vocabulary in the renderer.** The persona card still reads "Competing equipment and cable vendors" and the
   profit-pool legend prints "Passive layer / Active / system layer" despite `labels.layers`. Here passive = custom silicon
   and connectivity, active/system = merchant accelerators and switch systems, `cpo_effect` = optics on the package.
5. **Renderer adds "Not yet signed off · not for distribution"** to the page; acceptable pre-publication, but it sits close to
   the never-on-page list.
6. **Backstop arithmetic.** I added the 10-Q maximum ($29 billion, 85%) and the October 8-K maximum ($43 billion, 72.5%) as two
   disclosed maximums; the 8-K describes a new vehicle, but neither filing states the combined figure. The page says "the two
   disclosed maximums add to", not "total exposure is".
