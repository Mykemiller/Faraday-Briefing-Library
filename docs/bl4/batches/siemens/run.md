# Siemens — BL4-10 (FDY-581) run

- Company: Siemens AG · company_uid cmp_1c8491a30d62d3d3 · queue rank 33 · not an SEC filer
- Start: 2026-12-03 04:41 CT · End: 2026-12-03 05:05 CT
- Result: **G1 PASS** (attempt 1 of 3) · Albert **93** (round 1) · tier standard · as_of 2026-12-03

## Pack
- `bl4_build_pack` once → pack f399ea3c-d7a5-4892-9b03-f2d534f9351b, status ok, window 2025-12-03 → 2026-12-03 (summary in `pack.json`).
- Counts: fts_artifacts 1,550 · raw 1,557 · linked 959 · own-domain items 10 · primary documents 0 · distinct headlines 901 (891 current year).
- No results releases in the pack, so the four fiscal 2026 earnings releases and the Q4 FY26 investor presentation were inserted into `public.artifacts` (crawler bl4-issuer-release-ingest_v1.0, auto_id MANUAL-FDY-581, source_type financial, sha256 content_hash): b7b1702f (Q4, 12 Nov 2026) · 1099903b (Q3, 6 Aug) · b0ebb878 (Q2, 13 May) · 2f634b39 (Q1, 12 Feb) · 3969e84e (Q4 presentation). Pack not rebuilt (status ok).

## Primary text
- PDFs fetched via `public.abf_http_get('https://r.jina.ai/<pdf>')` (rb_fetch_text gave no usable body), stored server-side, excerpts written to `raw/s1–s5*.txt`, each md5-verified against the stored text.
- Peer texts (Schneider, Vertiv, Eaton, GE Vernova, Hubbell, Modine, Johnson Controls) and the two Converge Digest items copied verbatim from `schneider-electric/evidence.json`; DCNN blueprint article from `artifacts.raw_content`.
- Sources: 16 (13 VRF, 3 SRC). Builders: `raw/siemens-build-evidence.py`, `raw/siemens-build-spec.py`.

## Weighted velocity
- `raw/velocity.sql` → `raw/velocity.json`. **205 of 901 pack headlines name Siemens Energy or Siemens Healthineers (separately listed) and were excluded.** Jan–Nov 2026: 652 headlines (36 at 1.0, 579 at 0.6, 37 at 0.25), weighted 392.65, operating 280.65.

## G1 attempts
- Numbers pre-checked with `extractNumbers` (`raw/siemens-precheck.mjs`, also covering thesis, punchline, kickers, captions, change-view) before the first run: clean.
1. PASS — 0 blockers, body 2,376 words, 6 figures.
- After Albert: three wording edits (thesis names the ~6% estimate; wallet paragraph notes profit definitions differ; one sentence split). No new numbers. Re-validated PASS, body **2,421 words** (record-g1 counts 2,420), thesis 88, punchline 38, 4 forward watch items.

## Albert
- Round 1: **93** (insight 23, evidence 18, structure 14, actionability 14, balance 10, clarity 9, figures 5). `albert-r1.json`. Exact albert-text.mjs output sent. Fix 1 (estimate a euro value for data center orders) not applied: no source gives one.

## Logo
- No `bl4_logos` row → `logo: null` · LOGO PARKED.

## DB rows
- `briefing_reviews` 6e8f78e0-9b42-4210-8ef3-ccb8d31bf443 (G1-AUTO, bl4-g1, PASS, 11:04:07 UTC) on briefing a96cbfb0-4eac-4f4b-acd6-d2965e00a9e2 v1.
  - **P8:** record-g1 attached to the only existing company row, which is **deep** tier ("Siemens", planned). Tier not changed.
- `bl4_company_queue`: status g1_pass, attempts 1, note appended.
- `artifacts`: 5 rows inserted; Q1 `published_at` corrected to 2026-02-12.
- No `bl4_briefs` insert (load.json written).

## Outputs
- spec.json (md5 359c6e61fe23372bd3399a08a528900d) · evidence.json · briefing.html (md5 6e4e4155b66344b83207f10d8d577fd3, 164,776 bytes) · load.json · albert-r1.json · pack.json · raw/

## Findings and rule notes
- Siemens gives a triple-digit **rate** for data center orders but no euro value; data centers are 20% of Smart Infrastructure revenue exposure, about 6% of group revenue on our estimate.
- Capex is group-only; contract-liability inflow includes Mobility, so customer funding cannot be tied to data centers.
- Same G1 behaviour as Schneider: "€N million" in prose needs a source printing "million", so release tables (bare € million) need identity derived entries. 46 were generated mechanically, each only when the cited source prints the bare figure. P3 (scaled match) would remove them.
- Validator gap: 50bps-style values ("+50bps") yield no number, so a derived input written that way is not checked.
- Pack noise: 23% of headlines were about Siemens Energy/Healthineers; the pack builder does not separate same-name listed companies.

## Notion lines
2026-12-03 04:48 CT · Siemens · companies · standard · PACK · PASS · Pack f399ea3c built once (901 distinct headlines, status ok); five Siemens IR PDFs added as primary sources because the pack held none.
2026-12-03 05:01 CT · Siemens · companies · standard · SPEC · PASS · Standard spec written from Siemens' own segment figures: 7 sections, 6 figures, 16 sources (13 VRF).
2026-12-03 05:01 CT · Siemens · companies · standard · G1-AUTO · PASS · G1 passed on attempt 1 with 0 blockers (Albert 93 in one round); review 6e8f78e0 recorded on the existing deep-tier row.
2026-12-03 05:04 CT · Siemens · companies · standard · LOGO · PARKED · No bl4_logos row for Siemens, so the cover renders without a logo.
2026-12-03 05:04 CT · Siemens · companies · standard · RENDER · PASS · briefing.html rendered (164,776 bytes, 6 figures) and load.json written for the orchestrator.
