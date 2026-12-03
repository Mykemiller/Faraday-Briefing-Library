# BL4-10 run: Nokia

- Company: Nokia Corporation · queue rank 25 · SEC CIK 924613 · foreign private issuer (20-F annual; quarterly reports furnished on Form 6-K; NYSE: NOK)
- Start: 2026-12-03 00:01 CT · End: 2026-12-03 00:26 CT (the session was continued once after a context reset)
- Angle: Nokia as supplier of data-center networking and optical interconnect (Network Infrastructure, incl. Infinera optical) to the AI and cloud build; unit economics from Nokia's own segment numbers, in EUR as printed.
- **Result: G1 PASS on attempt 2. Albert scored 99 in round 1. Rendered; load.json written (no `bl4_briefs` insert, per the cloud brief).**

## Pack
- First build: pack `d759596f-9101-4c56-9bd6-d5d41b64bce8`, status `ok` (778 distinct headlines, raw 974, linked 777, own-domain 1, **primary 0**).
- With no primary documents, four Nokia 6-K documents were ingested into `public.artifacts` server-side (INSERT…SELECT; crawler `bl4-issuer-release-ingest_v1.0`, auto_id `MANUAL-FDY-581`, source_type `financial`, sec_form_type `6-K`, url checked absent first): Q3 2026 interim report `4703ed7d-777d-4856-8b86-dfc52d8861c5` · Q2/H1 2026 report `930b6e1a-5d96-4aee-bffe-ceed67377307` · Q4/FY2025 report `805b8df6-a165-4ade-b837-342549632411` · recast segment release `9a50bb43-76b8-4d80-89c7-001bac73402b`. (No Q1 2026 interim report 6-K exists on EDGAR; Q1 figures are derived as H1 less Q2.)
- Rebuilt once as instructed: pack **`39966e47-0be9-4e03-a10e-6aa5d508b15f`**, status `ok`, 782 distinct headlines (775 current year), raw 978 (financial 8, sec_filing 2, web_news 968), primary still 0 (the ingested rows are source_type `financial`). Summary in `raw/pack.json`.
- Weighted velocity in SQL (`raw/velocity.sql` → `raw/velocity.json`), January to November 2026: 759 distinct headlines, 70 at tier 1.0, 652 at 0.6, 37 at 0.25; weighted 26.45 (Jan) → 100.00 (Oct) → 83.25 (Nov).

## Sources: 17 (12 VRF, 5 SRC)
- **VRF, Nokia (S1–S5):** Q3 2026 interim report, Q2/H1 2026 report, Q4/FY2025 report, January 2026 recast release, 2027 financial calendar (all Form 6-K, sec.gov fetched only via `artifact_body_sec_http_get`; HTML stripped by SQL regex; entities decoded with Python `html.unescape`; excerpts joined with [...]).
- **VRF, peers (S6–S11):** Corning, Coherent, Lumentum, Ciena reused verbatim from `pilot/corning/evidence.json`; Marvell, Arista from `broadcom/evidence.json`.
- **VRF, pack (S12):** counts only. **SRC (S13–S17):** Converge Digest (Dell'Oro; Yole; AI Gigafactory Northern), TelecomTalk and Intelligent Data Centres (Neysa) — verbatim `artifacts.raw_content`; `rb_fetch_text` returned empty bodies for the publisher pages.
- Nokia prints thousands with a space ("2 158"), which the validator reads as two numbers; every such figure is restated through an identity `derived` entry (e.g. "EUR 2,158 million" ← "2 158").
- `raw/evidence_build.py` → `evidence.json`; `raw/spec_build.py` → `spec.json`.

## G1 attempts
1. 2026-12-03 00:21 CT · **FAIL** · `number_mismatch` ×2: the "EUR 1.1 billion" restructuring derived entry cited input "1 100", which the validator scales as "100 million"; fixed by citing "1 100 million".
2. 2026-12-03 00:21 CT · **PASS** · 0 blockers · body 2,602 words · thesis 75 · punchline 36 · position 51 · 7 figures · 5 forward watch items.

## Albert
- Round 1 (`albert-r1.json`): **99** (insight 24 · evidence 20 · structure 15 · actionability 15 · balance 10 · clarity 10 · figures 5). Input = "BRIEFING TYPE: company" + the exact `albert-text.mjs` output (md5 `4ebd462d626ab1b407bf62872df7481f`, not condensed). No further rounds; Albert's minor fixes (wording, "AI & Cloud" consistency) were not applied, so the spec stays exactly as scored.

## DB rows (all read back)
- **`briefing_reviews` `bb1bdf31-0d03-4e27-9460-b33de65d5d68`:** G1-AUTO, bl4-g1, PASS, blockers `[]`, created 2026-12-03 06:24 UTC, on briefing `afe048bb-d3ff-427a-9008-28e601b5b568` v1. That row pre-existed (created 2026-11-09): tier **`profile`**, status `planned`, title "Nokia" — record-g1 attached a standard-tier PASS to it (P8 class); `briefings.tier` not altered.
- **`bl4_company_queue`:** `g1_pass`, attempts 2, last_run 2026-12-03 06:24 UTC; note appended.
- **`public.artifacts`:** 4 rows inserted (above). **`bl4_evidence_packs`:** 2 rows (build + one rebuild).
- **Logo:** `bl4_logos` has no row → `spec.logo` null (LOGO PARKED).
- **load.json:** html md5 `ca8ded9196f35b91a0d564f398d9c1b1`, spec md5 `5ccee2336df745f218768e70b6c781d0`.

## Findings worth noting
- AI & Cloud sales EUR 631 million in Q3 2026 (+126%), 12.2% of group sales (5.9% a year earlier); AI & Cloud orders EUR 2.8 billion (Q2) and EUR 1.5 billion (Q3); 2027 guide for combined Optical and IP Networks +25% to 30%.
- Network Infrastructure EUR 2,158 million (+17%), operating margin 10.0% (7.7%), but gross margin fell to 41.2% (42.7%); incremental operating margin 23.7%, incremental gross margin 32.1%.
- Growth funded by working capital: EUR 1,315 million in nine months (EUR 654 million inventory), contract liabilities only +EUR 120 million, nine-month operating cash flow EUR 254 million vs EUR 1,696 million.
- Capacity: San Jose InP fab ramp Q4 2026; Pennsylvania test/packaging tenfold; NXP Chandler lease early 2027, close Q1 2029.

## Rule and tooling problems
1. **P8 still live:** record-g1 attached a standard-tier PASS to an existing `profile`/`planned` briefings row.
2. **Space-separated thousands:** Nordic issuers print "2 158"; the validator splits it, so every table figure needs an identity derived entry. A future validator could accept a thin-space/space thousands group.

## Notion lines
2026-12-03 00:05 CT · Nokia · companies · standard · PACK · PASS · Pack built ok (0 primary); four 6-K reports ingested into artifacts and the pack rebuilt once as 39966e47 (782 distinct headlines).
2026-12-03 00:21 CT · Nokia · companies · standard · SPEC · PASS · Spec written from 17 sources (12 VRF), 2,602 body words, 7 figures.
2026-12-03 00:24 CT · Nokia · companies · standard · G1-AUTO · PASS · Passed on attempt 2 after one derived-input fix; Albert 99 in round 1; briefing_reviews bb1bdf31 (attached to existing profile-tier row, P8).
2026-12-03 00:24 CT · Nokia · companies · standard · LOGO · PARKED · No bl4_logos row for the company; spec.logo null.
2026-12-03 00:25 CT · Nokia · companies · standard · RENDER · PASS · briefing.html rendered (7 figures) and load.json written with md5s.
