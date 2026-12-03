# BL4-06 run: CoreWeave

- Company: CoreWeave · `cmp_115f2b3f0dc7f35f` · CIK 1769628 · queue rank 14 · public (Nasdaq: CRWV; EDGAR submissions checked 2026-12-02, filings current to the 10-Q of 12 Nov 2026)
- Start: 2026-12-02 19:40 CT · End: 2026-12-02 19:58 CT
- **Result: G1 PASS on attempt 1 (0 blockers), rendered and stored.**

## Pack
`bl4_build_pack('cmp_115f2b3f0dc7f35f')` returned pack `63cb49ab-3e26-462e-9c1d-869b81d30a8d`, status `ok`, window 2025-12-03 to
2026-12-03: 1,354 distinct headlines (1,345 current year), 2,071 raw artifacts, 1,882 linked, 12 primary documents, 3 own-domain items.
The full pack (~914 KB) stays in `bl4_evidence_packs`; `pack.json` is a summary. Weighted velocity was aggregated in SQL over the pack
items with the same tier and theme rules as the Oracle run (`raw/velocity.json`; tier 1.0: 76, 0.6: 700, 0.25: 562 headlines, Jan to Nov).

## Sources: 16 (13 VRF, 3 SRC)
- VRF: CoreWeave results releases for Q4 2025, Q1, Q2 and Q3 2026 (8-K ex. 99.1), the Q3 2026 10-Q, the September convertible pricing
  release, the August DDTL 5.5 release; peers Microsoft, Amazon, Alphabet, Oracle, Nebius (reusing the Oracle run's fetched EDGAR text);
  the evidence pack (S13, counts only).
- SRC: three Converge Digest articles (Texas moratorium letter, 30 October selloff, India AdaniConneX). The publisher pages return 403,
  so the evidence is `artifacts.raw_content`, and each excerpt was checked verbatim with `position()` (9 of 9 true).
- EDGAR documents fetched with `scripts/bl4/fetch-doc.mjs` via `raw/get.mjs`; `raw/evidence_build.py` slices verbatim passages;
  `raw/spec_build.py` writes the spec.

## G1 attempts
1. 19:50 CT · PASS · 0 blockers · body 2,083 words · thesis 67 · punchline 32 · 7 figures · 4 forward watch items. Recorded once.

## DB rows (all read back)
- `briefing_reviews` `85b72de5-703f-4c1d-8d24-0cdef3ef3d52` (G1-AUTO, PASS, briefing `41d4c4e2-53da-4098-8ed4-8b22481857ec`, v1).
- `bl4_briefs` `ca4190a4-3c67-48ad-9717-552061047ddc`: tier standard, as_of 2026-12-02, g1_result PASS, HTML 155,328 chars, md5
  `13d636c027cc486806c69c8cb0fb9aca`, the same as the local `briefing.html`; spec parsed from the embedded JSON (16 sources, 65 derived).
  Stored in 3 md5-guarded writes, reusing the identical stylesheet and figure script from the Oracle row `3ba72286…` (md5-checked).
- `bl4_company_queue`: `g1_pass`, attempts 1, last_run 2026-12-03 01:57 UTC. No logo in `bl4_logos`.

## Rule and template problems
1. **P8 still live.** The review landed on the existing `briefings` row, which is tier `deep` (status draft), not standard.
2. **Matching is exact, not 1%.** Number keys must match exactly after scaling; only derived formulas get 1% tolerance. Release tables are in
   bare millions, so 22 of the 65 derived entries are identity entries ("$207 million" = 207). P3 would remove them.
3. **Minus signs.** Losses had to be written as positive magnitudes in formulas ("3661 * 0.1 - 207"), since a negative formula result
   fails against the unsigned extracted value (P5).
4. **Loose small percentages (P7).** "10%" and "25%" in the absorption paragraph and investor persona pass only because S1 contains
   those digits in unrelated margin lines.
5. **Renderer, unit economics bridge:** negative absorption margins draw as empty slots with an overlapping "-4.8% est." label; the
   capital-panel labels "Capex" and the funding label overlap; the funding ratio is computed from the rounded strings (22.7%) rather than
   the derived 22.5%. Financials draws net losses as small downward bars, which reads correctly.
6. **Optical vocabulary** remains in the persona heading ("Competing equipment and cable vendors") and the profit-pool legend, as Oracle noted.
   For a GPU cloud I mapped passive = GPU clouds, active/system = full-stack hyperscale clouds, cpo_effect = customer prepayments.
7. Most pack secondary items are news.google URLs; only a handful of Converge Digest artifacts carried a usable URL and text.
