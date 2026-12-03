# Iowa (US-IA) · BL4-10 Lane B run notes

- Ticket: FDY-581 (BL4-10), Lane B, state briefing.
- Briefing: `601f3287-bf57-4436-8fb1-2f6cb30522d5`, version 1, tier standard, as_of 2026-12-03.
- Start: 2026-12-03 07:30 CT (13:30 UTC). Close: 2026-12-03 07:57 CT (13:57 UTC). The session spanned a
  context reset, so these times are a lower bound on the work.
- Result: G1-AUTO PASS on validator attempt 2 (attempt 1 failed on number and citation blockers, listed
  below). Albert scored 92 in round 1 (target 85), so no further rounds were run.
- Body: 2,174 words by the validator count. 5 figures. 26 sources cited, 19 VRF and 7 SRC.
- Section shares (thesis + sections + change view, 1,880 words): energy 27.1%, water 12.7%, footprint
  11.9%, legislative 30.4%, tax 6.8%.
- Status: the briefings row is `draft` (was `planned`). Nothing is published.

## Pack
`pack.json` (status ok) holds 104 items and 60 usable sources. Momentum items: local 155, state 14,
federal 8. Not thin under the pack's rule. The federal tier is weak, as the pack warned; the brief says so.

## Fetch log (primary text, all fetched 2026-12-03)
Each excerpt is in `raw/<name>.txt`, with a header giving the source, URL and fetch method. Each
`evidence.json` excerpt is exactly the body of its raw file.

| Ref | Source | Method | Status |
|---|---|---|---|
| S1 | Alliant / IPL / WPL 10-Q, Q3 2026 (filed 2026-10-30) | `artifact_body_sec_http_get` | 200 |
| S2 | Berkshire Hathaway Energy / MidAmerican 10-Q, Q3 2026 (filed 2026-11-09) | `artifact_body_sec_http_get` | 200 |
| S3 | EIA Iowa Electricity Profile 2024 | `abf_http_get` (rb_fetch_text gave only the title) | 200 |
| S4 | EIA-860 generator inventory, Iowa | Faraday database (pack generation block) | n/a |
| S5 | MISO/SPP/PJM queue, Iowa rows | Faraday database (`ref_ferc_queue`, pack queue block) | n/a |
| S6 | Iowa Admin. Code 567 ch. 50 (DNR water use rules) | `abf_http_get` via r.jina.ai (PDF) | 200 |
| S7 | WRI Aqueduct county bands, SDWIS, USGS gauge bands | Faraday database query (`jpas_attributes` WTR-03) | n/a |
| S8 | Facility capacity (`jw_facilities`, `dc_facilities` via pack) | Faraday database query | n/a |
| S9 | Iowa Code 423.3(95) | `abf_http_get` via r.jina.ai (PDF) | 200 |
| S10–S13 | Bill histories HF 2757 / SSB 3181 / SF 2498, HF 2690, HF 2688, HF 2198 / HF 2001 | `abf_http_get` on the legis.iowa.gov billHistory endpoint | 200 |
| S14 | Woodbury County Resolution 14064 | `abf_http_get` via r.jina.ai | 200 |
| S15 | Iowa County Board minutes, 2026-07-31 | `abf_http_get` via r.jina.ai (PDF) | 200 |
| S16 | Dubuque Ordinance No. 37-26 (amlegal) | `abf_http_get` via r.jina.ai | 200 |
| S17 | Clinton City Council proceedings, 2026-06-23 (published notice) | `abf_http_get` via r.jina.ai | 200 |
| S18 | NRC, Duane Arnold licensing board (FR 2026-13004) | `rb_fetch_text` on the FR full-text file | 200 |
| S19 | NRC, Duane Arnold environmental assessment (FR 2026-15629) | `rb_fetch_text` on the FR JSON API | 200 |
| S20 | Iowa Public Radio, 2026-07-21 (Google, Palo, Linn County) | `abf_http_get` via r.jina.ai | 200 |
| S21 | Moratorium Nation inventory, Iowa rows | Faraday database query | n/a |
| S22 | Iowa Code 2.1 (session date) | `abf_http_get` via r.jina.ai (PDF) | 200 |
| S26 | JPAS tier readings and state medians | the two canonical read-only queries; no `jpas_breakdown` or `jpas_quality_breakdown` selected | n/a |

## Officials sources (all HTTP 200, fetched 2026-12-03)
- S23 `https://www.senate.gov/general/contact_information/senators_cfm.xml` (`rb_fetch_text`): Chuck Grassley
  and Joni Ernst (IA).
- S24 `https://clerk.house.gov/xml/lists/MemberData.xml` (`abf_http_get`): IA03 Zachary Nunn (district holding
  Polk, Dallas and Pottawattamie counties: the Altoona, West Des Moines, Waukee and Council Bluffs campuses)
  and IA02 Ashley Hinson (district holding Linn County: Duane Arnold and Alliant's Linn County gas plant).
  The district-to-county mapping is not printed in the XML; it is stated in the raw header as background.
- S25 `https://www.nga.org/governors/iowa/` (`abf_http_get`): Governor Kim Reynolds (re-fetched; the pack's
  nga row dated 2026-08-28 was older than 30 days).

## G1 attempts
1. FAIL. Blockers: `number_mismatch` ×11 (short dates such as "31 July" were read as numbers; footprint
   zeros not printed in S8; the "14064" instrument number appears only in the raw header, not the
   excerpt); `legislative_claim_unsourced` ×3 (moratorium tile cited only the database; the word
   "tariffs" in a price sentence; a Linn County sunset watch item backed only by news and the database).
   Fixes: added years to dates, added the true "undated operational facilities with a capacity figure: 0"
   line to the S8 query result, dropped the instrument number, cited S14–S16 on the tile, reworded
   "tariffs" to "prices", dropped the Linn County watch item.
2. PASS, 0 blockers. A later wording fix moved the S19 source URL to the Federal Register JSON API URL
   that was actually fetched (the HTML URL contains the lower-case word "draft"). Re-validated: PASS.
3. Re-validated after the two Albert-driven edits below: PASS, body 2,174 words.

G1 is recorded as `briefing_reviews` id `6be7b02d-9327-472f-8591-842160efe217` (G1-AUTO, PASS, version 1,
reviewer bl4-g1-profile, blockers [], created 2026-12-03 13:54:32 UTC). I read it back. The briefings row
was set from `planned` to `draft` first (`update … where status in ('planned','draft')`), confirmed by
`returning`.

Numbers in the thesis, punchline and change view: the thesis and punchline carry none except years; the
change view carries "2690", which S11 prints.

## Albert
Round 1 scored **92**, saved in `albert-r1.json` (input = exact `albert-text.mjs` output). Sub-scores:
insight 22, evidence 19, structure 14, actionability 14, balance 9, clarity 9, figures 5.

Fixes applied after round 1 (both honest, both re-validated):
- Clinton paragraph now names the residents' stated concerns (water use, energy demand, noise, traffic,
  farmland, property values), from S17.
- Utility-investor persona now names the commission decisions that matter (720 MW Linn County and 1,200 MW
  Riverhawk gas plants, the data center customer rate), from S1.

Fixes not applied: a Meta/Apple MW estimate ("several hundred MW each") has no source; evidence of
moratoria slowing announcements or load forecasts is not in what we hold; tile/punchline rewording is style.

## Momentum call
- Local: **headwind**. S14 Woodbury County moratorium (2026-06-23), S15 Iowa County (2026-07-31), S16 Dubuque
  hyperscale moratorium (2026-09-21), S17 Clinton regulation path (mixed), S21 inventory of 61 entries.
- State: **mixed**. S10 HF 2757 nuclear generation exemptions signed 2026-06-01 and SF 2498 withdrawn
  (tailwinds); S11 HF 2690 and S12 HF 2688 stalled after committee, S13 HF 2001 introduced (headwinds).
- Federal: **tailwind**. S19 NRC environmental assessment and proposed no-significant-impact finding for the
  Duane Arnold restart (tailwind); S18 licensing board after a hearing request (mixed). The tier is thin:
  these are the only dated federal actions found; the brief says so.

## Render
- `ia.html`: 162,391 bytes. Figures: jpas_profile, energy_posture, water_stress, footprint_timeline,
  momentum_matrix. Screenshots in `screenshots/` (cover plus 5 figures), each read and checked. The cover
  shows "Iowa" and "IA".
- Renderer quirks, noted and not fixed (renderer out of scope): figure 2's sub-heading reads "share of
  in-state output" while rows are capacity shares (caption is correct); generation segments under ~7% carry
  no in-bar label; figure 3's "Share of state data center MW" column is empty; momentum cells truncate long
  event text with an ellipsis.

## Deviations and judgment calls
- **Linn County moratorium has no primary record here.** It rests on Iowa Public Radio (S20) and the
  moratorium inventory (S21). It stays out of the momentum matrix and the watch list; the prose mentions it
  with those cites. The footprint paragraph that mentions it also cites S1 for the 370 MW contract, which is
  what makes that paragraph pass `legislative_claim_unsourced`; flagged here so a reviewer knows the Linn
  claim itself is SRC.
- **Water agency source** is the DNR's water use rule (Iowa Admin. Code 567-50.1, 25,000 gallons in 24
  hours). The DNR Water Summary Update page returned only navigation through every reader tried.
- **No drought-monitor feed** exists in the database; water uses Aqueduct county bands, SDWIS and USGS
  gauge bands, and the text says so.
- **Facility capacity understates the footprint**: Meta Altoona, Apple Waukee and Google's original Council
  Bluffs campus carry no MW in our records; 75 of 87 facility records have no status. Stated in text and
  caption.
- **MidAmerican capex figures** are printed in the 10-Q table "in millions" without a suffix, so the brief
  writes them as "in millions of dollars, 672 … 2,519" to keep the numbers checkable.
- **Woodbury and Iowa County sunsets** are twelve months from adoption (S14 states effect on passage; the
  Iowa County 2027-07-31 end date is from S21 alongside S15). The 2027 session date follows from Iowa Code
  2.1 (second Monday in January = 11 January 2027).
- **IUC decision dates** are quarter estimates from Alliant (S1), so that watch item is `estimated: true`.
- **NCSL's summary** (in the pack) lists a 30-job requirement that the statute excerpt we hold does not
  show; the brief relies on the statute and does not cite NCSL.
- No validator, schema, frozen file or renderer was edited. Nothing outside `docs/bl4/states/ia/` was
  touched.

## Notion lines
- 2026-12-03 07:30 CT · Iowa (US-IA) · jurisdiction · standard · PACK · PASS · 104 items, 60 usable sources, momentum local/state/federal 155/14/8.
- 2026-12-03 07:52 CT · Iowa (US-IA) · jurisdiction · standard · SPEC · PASS · 2,174 words, 5 figures, 26 sources (19 VRF).
- 2026-12-03 07:53 CT · Iowa (US-IA) · jurisdiction · standard · ALBERT · PASS · round 1 score 92 (target 85); 1 round.
- 2026-12-03 07:54 CT · Iowa (US-IA) · jurisdiction · standard · G1-AUTO · PASS · 2 attempts; attempt 1 blockers number_mismatch and legislative_claim_unsourced, attempt 2 none; review 6be7b02d-9327-472f-8591-842160efe217.
- 2026-12-03 07:55 CT · Iowa (US-IA) · jurisdiction · standard · RENDER · PASS · ia.html 162,391 bytes, 5 figures, 6 screenshots; briefings row set to draft.
