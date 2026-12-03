# Run log: The Capital Concentration (Theater, deep) · BL4-10 Lane C pilot

- Subject: Theater "The Capital Concentration", briefing_id `4ec70963-92f9-45ee-afed-499f8a6feec9` (was `planned`, now `draft`, version 1).
- Profile `topic-theater`, tier deep, as_of 2026-12-03, byline Faraday Intelligence topics desk.
- Session date: 2026-12-03 (CT). Nothing published; no commit, no push.

## Steps

| Step | Result | Detail |
|---|---|---|
| PACK | PASS | usable_sources 148, signals_180d 1612, velocity months 2026-07–2026-12 (pack.json, unchanged) |
| Velocity | done | `raw/velocity.sql`: read-only query of `public.signals`, Theater scope = theme tag or a subdomain whose Theme matches. Figure uses Aug–Nov 2026 (4 complete months). July excluded: 203 rows but only 4 carry an artifact_id (pipeline run before artifact tracking), so they cannot be counted once per source. December is partial and excluded. Later/earlier half ratio 2.99 ⇒ accelerating. |
| Evidence | done | 30 excerpts plus `_note`. S1 = this run's database excerpt (velocity + 90-day Sector/Thread counts). S2–S30 = verbatim excerpts reused from tonight's BL4 company runs (pilot/* fetched 2026-12-02 with fetch-doc.mjs; batches/* fetched via the Supabase http extension). Each `raw/*.txt` names its origin. `build/build-evidence.py` rebuilds both. |
| SPEC | PASS | 3064 body words, 30 sources (26 VRF). `build/build-spec.py` rebuilds spec.json. |
| G1 attempt 1 | FAIL | one blocker: length_range (2740 words; deep needs 3000). |
| G1 attempt 2 | PASS | 0 blockers, 3064 body words. Added sourced paragraphs (Alphabet free cash flow and Microsoft depreciation; Thread-to-force map; outside-the-circle losers; CoreWeave international power). |
| Albert r1 | 98 | insight 24 · evidence 20 · structure 15 · actionability 15 · balance 10 · clarity 9 · figures 5. ≥85, so no further rounds. Fixes offered were optional wording; not applied (the internal-terminology note concerns the public vocabulary the profile requires). `albert-r1.json`. |
| G1 recorded | PASS | `briefing_reviews.id = 5b887928-86e9-47e8-93d5-56ffd321878c`, gate G1-AUTO, reviewer bl4-g1-profile, version 1, created 2026-12-03 10:33:14 UTC (read back). |
| briefings row | draft | `update … set status='draft' where id=… and status in ('planned','draft')` → theater · deep · draft · version 1 · theme_tags [T-004]. |
| RENDER | PASS | `capital-concentration.html` (175,528 bytes); 4 figures; screenshots in `screenshots/` (cover + 4 figures), all inspected. |
| load.json | written | `load.json` (not inserted into bl4_briefs; that is the orchestrator's step). |

## Derived numbers (all in spec.derived)
$202.9 billion four-company September-quarter capex (77,259 + 51,400 + 39,367 + 34,910 US$ m); $77.3B, $39.4B, $28.5B, $8.5B, $19.9B, $159.8B, $9.1B, $24.6B, $846M, $709M, $847M = table values in US$ millions rescaled; Microsoft notes $25.0B = sum of ten tranches; NVIDIA Data Center share 92.9%; CoreWeave growth 168.2%; CoreWeave top-two customers 54%; $1.47 trillion three-seller backlog; capital_flows amounts in US$ millions for figures quoted in billions.

## Findings (not fixed; outside this folder)
- Renderer, theater_map: long Thread labels are truncated and the 90-day count overlaps the label text (e.g. "Big 5 Capex & Campus Annou…499", "Build-vs-Lease & Colocation S…56"). Labels must match the database excerpt verbatim, so they cannot be shortened in the spec. Suggest wider thread column or wrapping in `scripts/bl4/render.mjs`.
- Renderer, peers: the right-hand "Revenue, own currency" column prints "— USD" when a row has no revenue string; the legend shows the subject name though no row is the subject.
- Taxonomy: the Theater's 90-day counts come from `signals` tags; a signal may sit in more than one Sector (Sector sum 1,706 > Theater 1,383). Stated in the text and the figure caption.

## Notion lines
- 2026-12-03 04:33 CT · The Capital Concentration (T-004) · theater · deep · PACK · PASS · usable_sources 148, signals_180d 1612, velocity months 2026-07–2026-12.
- 2026-12-03 04:33 CT · The Capital Concentration (T-004) · theater · deep · SPEC · PASS · 3064 words, 30 sources (26 VRF).
- 2026-12-03 04:33 CT · The Capital Concentration (T-004) · theater · deep · G1-AUTO · PASS · Passed on attempt 2 of 3 (attempt 1 was 260 words short); recorded as briefing_reviews 5b887928-86e9-47e8-93d5-56ffd321878c; Albert 98 in one round.
- 2026-12-03 04:33 CT · The Capital Concentration (T-004) · theater · deep · RENDER · PASS · HTML and 5 screenshots written; briefings row set to draft; load.json ready for bl4_briefs.
