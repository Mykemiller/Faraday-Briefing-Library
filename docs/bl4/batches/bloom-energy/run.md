# Bloom Energy — BL4-10 run (Lane A)

- Subject: Bloom Energy, company_uid `cmp_80917ea994b96de6`, SEC CIK 1664703, queue rank 20.
- Start: 2026-12-02 23:13 CT. End: 2026-12-02 23:40 CT. About 27 minutes.
- Tier: standard. as_of: 2026-12-03. Byline: Faraday Intelligence.

## Result
- **G1: PASS** on local validator run 2 (run 1 also PASS; wording was edited between runs and re-validated). 0 blockers on both runs. Body 2,364 words, 7 figures, 4 forward watch items, 3 personas.
- `record-g1` SQL run once; read back `briefing_reviews` id **e5d34a14-8eb0-4970-95fc-a88d7906232b** (gate G1-AUTO, reviewer bl4-g1, result PASS, blockers [], version 1) on briefing **a4c2bcef-b87f-4e3f-b2a1-51c3242d5b05** (status planned).
- Albert: round 1 = **90** (insight 20, evidence 19, structure 14, actionability 14, balance 10, clarity 8, figures 5). Target 85 met, so no further rounds. Reply saved as `albert-r1.json`.
- LOGO: **PARKED** — no `bl4_logos` row for the company_uid; `spec.logo = null`.
- Render: `briefing.html` (all 7 figures; no NaN/undefined in output).
- Queue: `bl4_company_queue` status g1_pass, attempts 0 → 2, note appended.
- `load.json` written (no `bl4_briefs` insert, per the cloud brief).

## Pack
`bl4_build_pack` called once → `f58bb661-7514-4361-9d53-56e4bd62aa97`, status ok, window 2025-12-03 to 2026-12-03. fts_artifacts 1,543; raw_artifacts 1,609 (web_news 1,603, social 3, academic 2, financial 1); linked 1,342; own-domain items 3; primary documents 12; distinct headlines 967 (965 current year). Summary in `pack.json`; full pack stays in the table.

Weighted velocity (`raw/velocity.json`, S15): Jan–Nov 2026 911 distinct headlines (26 at tier 1.0, 86 at 0.6, 799 at 0.25); raw 15 → 239, weighted 5.6 → 69.25; market share of the weighted signal 28.6% (Jan) → 63.5% (Nov).

## Sources (20: 15 VRF, 5 SRC)
- VRF issuer: S1 Q3 2026 release, S2 Q2 2026 release, S3 Q1 2026 release, S4 Q4/FY2025 release, S5 Q3 2026 10-Q, S6 8-K of 2026-07-09 (Hunterbrook response).
- VRF counterparty: S7 AEP 8-K (Item 8.01, 2026-01-08), S8 NTT DATA release (2026-11-05), S9 Oracle release (2026-04-27).
- VRF peers: S10 GE Vernova, S11 Caterpillar, S12 Cummins, S13 Generac, S14 FuelCell Energy (each the issuer's own results exhibit).
- VRF counts only: S15 evidence pack.
- SRC: S16 Power Engineering (Brookfield 5 billion framework), S17 DCD (Google/AEP 702MW Cheyenne), S18 DCD (Nebius 328MW), S19 DCD (California Resources MOU), S20 POWER Magazine (SpaceX permit filing, unconfirmed).

All excerpts in `evidence.json` are verbatim from `raw/*.txt`. 55 derived values (unit conversions from $ thousands, ratios, scenarios), each formula plain arithmetic and checked by the validator.

## G1 attempts
| Run | Result | Blockers |
|---|---|---|
| 1 | PASS | none |
| 2 (final, after wording fixes and the backlog sentence) | PASS | none |

## Albert rounds
| Round | Score | Main fixes suggested (not applied: target already met) |
|---|---|---|
| 1 | 90 | why SOFC wins vs other onsite options; plainer wording for contract assets; explain the backlog-vs-RPO shift; give a factory output rate; name the related-party customer; mention SMRs/batteries as future rivals |

Several of those fixes are not supportable from the sources (no factory rate is disclosed; the 10-Q concentration note does not name the related party), so they were deliberately left out.

## Rule and tooling problems (with evidence)
1. **Number matching is exact, not 1% tolerant.** `validate-spec.mjs` compares `canon(value)` keys (6 significant figures); the 1% tolerance applies only to `derived` formulas. Bloom reports its tables in $ thousands, so every $ millions figure in prose or figure rows that is not also printed in the text needed a `derived` conversion entry (financials figure: 14 entries).
2. **`money()` in figures.client.js misreads "$12.6 B"** (space before B) as $12.6 million; "$12.6B" works and still matches the evidence key. Worth a note in the template README.
3. **Brief's script-strip regex is greedy in PostgreSQL** (`(?is)<script[^>]*>.*?</script>` — the first quantifier fixes greediness for the whole ARE), which wiped the document to 57 characters; used `(?is)<script.*?</script>` instead. Same class as the CLAUDE.md REG-11 note.
4. **`rb_fetch_text` returned only the page title** for nttdata.com, oracle.com and the trade sites; those were fetched with `extensions.http_get` and stripped with the same SQL regex (noted in `evidence._note`).
5. **Google News URLs are rejected** (`source_unusable`), and pack artifacts for the SpaceX/Brookfield/Nebius stories carry only headline text, so publisher pages were fetched directly.
6. **record-g1 attached the review to a pre-existing briefings row with tier = 'deep'** (no standard row existed), because its matcher prefers standard then falls back to the newest company row. The spec is standard tier; the orchestrator may want to reconcile that row's tier.
7. Supabase MCP returned two transient 502 Bad Gateway errors (read-only queries); retried once each without effect on data.
8. The 2026 results releases mention "backlog" only in forward-looking boilerplate (checked by full-text search of all three), which supports the "not restated since February" line.

## Notion
All five lines (PACK, SPEC, G1-AUTO, LOGO, RENDER) posted to page 41389a0c1680803dbb99e929c19d402d.
