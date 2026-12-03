# Run log: Chips & Density (D1) · sector · standard

Briefing id `fabbed91-2811-4664-b2e7-1e3ac8015377` · profile `topic-sector` · as_of 2026-12-03.

## Steps
1. PACK read (`pack.json`): usable_sources 147, signals_180d 1385, velocity months 2026-06 to 2026-12.
2. Velocity query re-run (`raw/velocity.sql`). July has only 4 distinct source documents, so it is excluded and the signal_velocity figure covers August to November 2026 (85 / 264 / 444 / 414 signals; weighted 49.00 / 140.50 / 241.00 / 236.00). Later/earlier ratio 2.52, so the momentum call is "accelerating" (neutral wording).
3. Evidence built with `build/build-evidence.py`: S1 is the Faraday signals database extract; S2 to S25 reuse excerpt text already fetched for the pilot company briefings (NVIDIA, AMD, Broadcom, Samsung, Intel, Anthropic, CoreWeave folders). Each `_note` says how its text was obtained. 25 sources: 22 VRF, 3 SRC (S1 database, S20 and S21 news).
4. Spec built with `build/build-spec.py`: 8 companies (4 winners, 2 enablers, 2 watch), 4 figures (signal_velocity, agreements_timeline, peers, capital_flows), 4 watch items, 13 derived entries.
5. G1 attempt 1: `validate-profile.mjs` PASS, 0 blockers, body 1984 words. Section shares: market 19.8%, shift 20.4%, companies 26.5% (longest), money 15.6%, risks 8.6%.
6. Albert round 1 (`albert-r1.json`, google/gemini-2.5-flash, temp 0.2): score 94 (insight 23, evidence 19, structure 14, actionability 14, balance 10, clarity 9, figures 5). Target 85 met, so no round 2.
7. G1 recorded once: `briefing_reviews` id `df3612ba-3d00-46c7-bcf7-898524bbc7d5`, G1-AUTO PASS, version 1, created 2026-12-03 10:43:36 UTC (read back).
8. Briefings row set to draft (read back: sector, sector_id D1, theme_tags [T-005], standard, draft, version 1). Not published.
9. Rendered `chips-density.html` (md5 4dc484c71ccc50ad0ce8a26c030c085c) and 5 screenshots; each inspected.
10. `load.json` written for the bl4_briefs insert (not inserted here).

## Findings
- Source kinds: the NVIDIA CFO commentary was first labelled filing; the build rule now labels anything titled "exhibit 99" or "release" as company_release. Re-validated, still PASS.
- Albert's optional fixes not applied: clarify "gigawatt" as a contracted capacity unit, explain "signals", describe Vera Rubin NVL72 and Helios, say whether Anthropic's Broadcom and Amazon gigawatts overlap (the sources do not say), and header labels (render metadata, not spec text).
- Renderer (outside this folder, not edited): the peers figure shows "— USD" / "— KRW" when a row has no revenue string, the Micron value label (+379.3%) collides with the currency column, and the layer-median footer reads "Passive · Active / system", vocabulary from another profile, not these layers. In the agreements timeline, the Broadcom label text runs under the bar start. Same "— USD" defect was logged for the theater.
- The 2026 velocity uses distinct source documents; July is excluded and the caption says so.

## Notion lines
- 2026-12-03 04:44 CT · Chips & Density (D1) · sector · standard · PACK · PASS · usable_sources 147, signals_180d 1385, velocity months 2026-06–2026-12.
- 2026-12-03 04:44 CT · Chips & Density (D1) · sector · standard · SPEC · PASS · 1984 words, 25 sources (22 VRF), 8 companies, 4 figures.
- 2026-12-03 04:44 CT · Chips & Density (D1) · sector · standard · G1-AUTO · PASS · Passed on attempt 1 of 3; recorded as briefing_reviews df3612ba-3d00-46c7-bcf7-898524bbc7d5; Albert 94 in one round.
- 2026-12-03 04:44 CT · Chips & Density (D1) · sector · standard · RENDER · PASS · HTML and 5 screenshots written; briefings row set to draft; load.json ready for bl4_briefs.
