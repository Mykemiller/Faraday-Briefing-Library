# Qualcomm · BL4-10 run (FDY-581, Lane A)

- Start: 2026-12-03 04:16 CT · End: 2026-12-03 04:40 CT
- Company: Qualcomm, CIK 804328, queue rank 29. Fiscal year ends late September (fiscal 2026 = year to September 27, 2026).
- Folder: `docs/bl4/batches/qualcomm/` (builders `raw/evidence_build.py`, `raw/spec_build.py`; velocity `raw/velocity.sql`, `raw/velocity.json`).

## PACK
`bl4_build_pack` → pack `e7e827d8-c1ec-468f-b054-20a1aad955e2`, status `ok`. Counts: fts 1019; raw 1033 (web_news 1019,
financial 6, sec_filing 4, regulatory 2, social 2); linked 777; own-domain 4; primary 12; distinct headlines 762 (742 in
2026). The pack itself is the `bl4_evidence_packs` row (no pack.json saved). Weighted velocity, January to November 2026:
729 distinct headlines (30 at tier 1.0, 578 at 0.6, 121 at 0.25), weighted total 407.05.

## Sources (16: 15 VRF, 1 SRC)
- S1–S5: Qualcomm 8-K exhibit 99.1 results releases, fiscal Q4 2025 to fiscal Q4 2026 (SEC EDGAR via `artifact_body_sec_http_get`).
- S6: fiscal 2026 10-K excerpts (segment reconciliation, nonreportable segments, Data Center outlook, acquisitions, Amazon warrant accounting, revenue by country).
- S7: Amazon warrant 8-K (2026-09-08). S16: Modular agreement 8-K (2026-06-24).
- S8: qualcomm.com Dragonfly roadmap release (2026-06-24), fetched through r.jina.ai via `abf_http_get` because `rb_fetch_text` returned an empty body.
- S9–S13: peer releases (NVIDIA, AMD, Marvell, Broadcom, Intel) reused verbatim from the broadcom and intel batch evidence.
- S14: the evidence pack's weighted velocity table.
- S15 (SRC): Converge Digest results write-up (2026-11-05), fetched through r.jina.ai; used for Q1 FY27 Data Center guidance, targets, design wins, QCT margin guidance.

## G1 (local validator)
- Attempt 1: FAIL · `number_mismatch` ×2 (derived "1.4 times" = 650/476 = 1.37, outside 1%; the same figure in section 01). Fixed to "1.37 times".
- Attempt 2: PASS · 0 blockers · body 2,698 words · 7 figures · thesis 80 words · punchline 35 words · 4 forward watch items.
- Hand checks (not number-checked by the validator): thesis, punchline, kickers and change_view numbers all trace to S1/S6/S7/S15 or to derived entries (e.g. 13% × $24,072 million ≈ $3.1 billion).
- Two claims removed before PASS because no source said them: an Alphawave "bought to strengthen connectivity" clause, and calling the C1000 an Arm CPU (S8 says custom Oryon cores).

## Albert
- Round 1: **96** (insight 24, evidence 20, structure 15, actionability 15, balance 9, clarity 8, figures 5). ≥ 85, so no further rounds. Fixes suggested were stylistic (fewer "(derived)" tags, likelihood phrases in change-view); not applied, since the tags are house labelling for computed numbers. Raw reply: `albert-r1.json`.

## Database writes
- `briefing_reviews` id `857c2d09-8585-41c1-901d-ff625e2bd0b9` (briefing `6c8dcf50-1ea7-4e8e-ba7d-ed8255c862c3`, version 1, G1-AUTO, PASS, blockers `[]`), read back.
- P8: record-g1 attached to the existing `briefings` row, which is tier `profile`, status `planned`; tier left unchanged as instructed.
- `bl4_company_queue`: status `g1_pass`, attempts 2, last_run set, note appended "| BL4-10 2026-12-03: G1 PASS" (read back).
- No `bl4_briefs` insert (orchestrator loads from `load.json`). No Notion calls.

## Render
`briefing.html` 177,676 bytes, all 7 figures rendered. md5 html `7844debc974de1c093cb7eedbec984bb`, spec `40493418190d5a71b16226f6826c7cf7` (in `load.json`). Logo: no `bl4_logos` row, so `spec.logo` is null (LOGO parked).

## Notes and rule observations
- Announced deals are kept apart from reported revenue throughout: the Amazon $60 billion is a vesting ceiling, Meta's agreement has no disclosed value, and the $5 billion fiscal 2027 target is a company target. Fiscal 2026 Data Center revenue is not reported on its own; the only filed figure is the nonreportable segments total ($476 million, incl. government and Modular) plus the +$235 million Data Center revenue increase.
- GAAP net income is distorted by the $5.7 billion valuation-allowance charge (Q4 FY25) and release (Q2 FY26), so the financials figure plots earnings before taxes (labelled).
- Absorption scenarios use a stated cost model (fiscal 2026 nonreportable costs fixed; QCT cost-of-revenue ratio variable). They flatter custom silicon, which the text says.
- Tooling: `rb_fetch_text` returns empty bodies for qualcomm.com and convergedigest.com; the r.jina.ai route through `abf_http_get` worked. The 10-K prints negatives as "( 607 )" with spaces; the validator reads them fine.

## Notion lines
2026-12-03 04:21 CT · Qualcomm · companies · standard · PACK · PASS · Pack e7e827d8 built with status ok: 762 distinct headlines, 12 primary documents, 777 linked artifacts.
2026-12-03 04:36 CT · Qualcomm · companies · standard · SPEC · PASS · Standard spec written from 16 sources (15 VRF) with 7 figures, 2,698 body words, and Data Center deals kept apart from reported revenue.
2026-12-03 04:38 CT · Qualcomm · companies · standard · G1-AUTO · PASS · G1 passed on attempt 2 (attempt 1: 2 number_mismatch on one rounded ratio), Albert scored 96 in round 1, briefing_reviews 857c2d09 recorded.
2026-12-03 04:38 CT · Qualcomm · companies · standard · LOGO · PARKED · No bl4_logos row for Qualcomm, so the page renders without a logo.
2026-12-03 04:39 CT · Qualcomm · companies · standard · RENDER · PASS · briefing.html rendered (177,676 bytes, 7 figures) and load.json written with md5s for the orchestrator.
