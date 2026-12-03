# BL4-10 lane brief — US state briefings (FDY-581, Lane B)

You build **one US state briefing**, end to end, on the `jurisdiction-state` profile. Read these first:

- `docs/bl4/BL4-10/agent-brief-cloud.md`. Its overrides apply on top of this brief: workspace, fetching,
  Albert, database writes, Notion log, report.
- `docs/bl4/BL4-10/fable-advice.md`
- `docs/bl4/BL4-10/albert-rubric.md`
- `docs/bl4/profiles/g1-jurisdiction-addendum.md`. These are the rules G1 enforces, and why.
- `docs/bl4/profiles/README.md`. This is how the profile tools run.
- `docs/bl4/profiles/pack-jurisdiction.md`, **if it exists**. It documents every pack field.

The worked example is `src/tests/fixtures/bl4/state-fixture.{spec,evidence}.json`, the fictional "State of
Example". Copy its shape, not its words or numbers.

## Inputs and outputs

- **Your subject:** a USPS code, `XX`. The subject key is `US-XX`. The output folder is
  `docs/bl4/states/<xx>/` (lower case). Touch nothing outside your own folder.
- **What the folder holds when you finish:**

  | File | Contents |
  |---|---|
  | `pack.json` | Already there. Do not edit it. |
  | `raw/*.txt` | Fetched primary text. |
  | `evidence.json` | Verbatim excerpts. |
  | `spec.json` | The briefing spec. |
  | `albert-r<N>.json` | One file per Albert round. |
  | `<xx>.html` | The rendered page. |
  | `screenshots/` | Figure screenshots. |
  | `run.md` | Your run notes. |
  | `load.json` | The load record for the orchestrator. |

- **The cut-off** is today's date (`as_of`). Every fact is dated on or before it. Only `watch` looks forward.

## 1. PACK

Read `docs/bl4/states/<xx>/pack.json`. Key fields:

| Field | What it holds |
|---|---|
| `subject_key` | `US-XX` |
| `briefing_id` | The existing `briefings` row you will update. Confirm it in step 9. |
| `scores` | JPS, JPAS quality and completeness, and `tiers[]` with `tier_code`, `tier_name`, `reading` (0–100), `imputed`. |
| `generation` | EIA-860: operating MW by energy source, top utilities, planned retirements. |
| `queue` | ISO interconnection queue: active by fuel, by status, top active projects. |
| `water` | SDWIS, WTR-03 stress, and WTR-09/10 gauges. There is no Drought Monitor feed, so say so rather than invent one. |
| `facilities` | Data center counts by status, plus commissioned and first-seen by year. Used for the footprint. |
| `policy` | LegiScan bills by stance, PUC dockets, NCSL rows. |
| `momentum_tiers` | Local, state and federal counts and detail. |
| `velocity` | Monthly distinct headlines, for the optional signal_velocity figure. |
| `items[]` | Candidate primary records: governor, artifact, legiscan_bill, ncsl_bill, ncsl_incentive, puc_docket, moratorium, opposition_signal. Each has a `url` and `date`. |
| `data_sources[]` | The datasets behind the aggregates. |
| `thin_rule` | When the pack counts as thin. |

`pack.use` says it plainly: **aggregates are VRF for the figure only.** Every factual claim in prose must
still be cited to the primary text at an item `url` or a `data_sources` url, fetched in step 2.

If the pack is **thin** (`usable_sources < 15`, or a momentum tier is 0), log `PACK · PARKED`, write
`run.md`, and stop. Do not pad a thin state with weak sources.

Log: `PACK · PASS · <n> items, momentum local/state/federal <a>/<b>/<c>.`

## 2. PRIMARY TEXT

Fetch the records you will cite, following `agent-brief-cloud.md` § Fetching sources. That means
`rb_fetch_text` for everything outside sec.gov, and the stored `public.artifacts.raw_content` copy for
blocked hosts (say so in run.md). Save each record to `raw/<name>.txt`.

You need at least one each of these, and each one must say what you will cite it for:

- **Energy:** the dominant utility's IRP, large-load tariff or filing (`utility_filing`), the RTO's load
  forecast or queue report (`rto_report`), or EIA (`agency`). G1 `primary_source_missing` requires at least
  one VRF utility_filing, rto_report, agency, docket or regulatory_order source cited in the Energy section.
- **Water:** the state water agency, the drought authority, or SDWIS / EPA (`agency`). The same rule applies
  to the Water section.
- **Legislative:** the bill text or history page (`bill`), the roll call (`roll_call`), the PUC docket or
  order (`docket` / `regulatory_order`), the governor's statement or executive order (`official_statement`),
  and county or city ordinances and agendas (`local_record`). Every legislative, tariff, docket or vote claim
  must cite one of these at **VRF** (`legislative_claim_unsourced`). A news story about a bill is SRC
  context, not the source of the claim.
- **Local:** at least two dated local actions (moratoria, rezonings, setbacks, approvals). Use the pack's
  `moratorium` and `opposition_signal` items to find the primary records.
- **Federal:** at least two dated federal actions bearing on the state, for example FERC orders,
  congressional votes, or statements by the state's delegation.

Build `evidence.json` as `{"S1": "<verbatim excerpt>", …, "_note": "fetched via the Supabase http
extension (artifact_body_sec_http_get for sec.gov, rb_fetch_text otherwise); HTML stripped by SQL regex;
whitespace collapsed"}`. Every number you print must appear in its cited excerpt (G1 `number_mismatch`).

Give every `sources[]` entry a `kind`: statute, bill, roll_call, docket, regulatory_order, utility_filing,
official_statement, local_record, rto_report, agency, database, company_release, news, analysis or other.
**A wrong kind is falsification, not a shortcut**: never relabel a news story as a bill to clear a blocker.

## 3. OFFICIALS

Fetch and log each source in run.md (URL, http status, the lines used):

- **Senators:** `select * from public.rb_fetch_text('https://www.senate.gov/general/contact_information/senators_cfm.xml', 60000, 0)`.
  Take both members whose `<state>` is `XX`. Page with `<skip>` if they are not in the first 60,000
  characters.
- **House:** `select * from public.rb_fetch_text('https://clerk.house.gov/xml/lists/MemberData.xml', 60000, <skip>)`.
  Take the member whose district holds the largest campus you name. Add others only if the brief names them.
- **Governor:** the pack's `items[]` row with `kind: "governor"` (nga.org). Re-fetch
  `https://www.nga.org/governors/<state-slug>/` if it is older than 30 days.

Each fetched page is a source (`kind: "agency"`, VRF), dated the day you fetched it, with the matching lines
in evidence. In `spec.officials[]`, give each official `{name, office, role, as_of, cites}`, with role one of
governor, us_senator, us_representative, state_legislator, state_official, regulator, local_official or
other. Every titled official named anywhere in prose must be in `officials`, with an office and a dated
source (`official_unsourced`). Governor, both senators, and at least one House member are required
(`delegation_missing`).

**Neutrality.** Do not print party labels in prose unless a vote's party split is the fact being reported,
and then cite the roll call. Describe what an official did (sponsored, voted, signed, vetoed, stated), never
whether it was wise.

## 4. JPAS (database, read-only)

Run these two queries with `mcp__Supabase__execute_sql`, then paste each into `spec.derived[]` as the
`formula`, verbatim, with your state's code. The results become the inputs.

Readings for the state:

```sql
select r.tier_code, r.tier_name, r.tier_quality, r.imputed, j.jpas_quality, j.jpas_quality_computed_at::date
from public.jurisdictions j join public.v_jw_brief_tier_readings r on r.jurisdiction_id = j.id
where j.level = 'state' and j.state_abbr = 'XX' order by r.tier_code
```

State medians, over the 52 `level = 'state'` rows (50 states, DC and PR):

```sql
select r.tier_code, percentile_cont(0.5) within group (order by r.tier_quality) from public.jurisdictions j join public.v_jw_brief_tier_readings r on r.jurisdiction_id = j.id where j.level = 'state' group by r.tier_code union all select 'JPAS', percentile_cont(0.5) within group (order by j.jpas_quality) from public.jurisdictions j where j.level = 'state'
```

Then:

- Add one `database` source (SRC) named "Faraday Jurisdiction Watch — JPAS readings, queried <date>". Its
  evidence excerpt is the two result sets as text.
- The `jpas_profile` figure has one row per tier plus a `JPAS` composite row:
  `{tier_code, tier_label, score, measured: !imputed, state_median, computed_at}`. Round scores to 1 decimal
  and quote the same rounding in `derived[].inputs[].value`, so `jpas_unsourced` can match them.
- **Never select `jpas_breakdown` or `jpas_quality_breakdown`, and never print, chart or describe tier
  weights** (JW invariant #2; `jpas_weights_exposed`). Labels and 0–100 scores only.

## 5. SPEC — `spec.json`

Top level:

```json
{
  "profile": "jurisdiction-state",
  "subject": {"type": "jurisdiction", "key": "US-XX", "name": "<State>", "code": "XX"},
  "tier": "standard",
  "byline": "Faraday Intelligence jurisdiction desk",
  "unit_economics": null
}
```

Leave out `company_uid` and `logo`, or set them to `null`.

- **Title** contains the state name. The cover prints the name and code; there is no logo.
- **Thesis**: 30–90 words. One claim about where the state stands for data center development and why,
  stated so it could be wrong.
- **Sections**, in this order, each with a `key`:

  | Order | Key | Target share | Content |
  |---|---|---|---|
  | 1 | `energy_posture` | ~25%, the heaviest posture section | Generation mix, queue, large-load tariffs, utility and RTO plans. |
  | 2 | `water_posture` | ~15% | Basin stress, drought, where the capacity sits. |
  | 3 | `historical_footprint` | ~15% | Operating, under construction, announced and cancelled MW, and how the state got here. |
  | 4 | `legislative_momentum` | ~30% | Local, then state, then federal. Each tier with dated actions. Close the section with the momentum call per tier. |
  | 5 | `tax_incentives` | short, 1–10% | The statute, its thresholds, sunset or changes. |

  G1 enforces the bands and requires Energy to be longer than both Water and Footprint. Body words must
  total 1,800–3,200.
- **No county or city tables.** Name the leading local examples only, at most 5 localities in any one
  passage (`sub_jurisdiction_detail`).
- **Figures** (all five are required; signal_velocity is optional):

  | Figure | Contents |
  |---|---|
  | `jpas_profile` | The lead figure, from step 4. |
  | `energy_posture` | At least 2 generation-mix share rows, queue rows, and metrics with a peer median where one is sourced. |
  | `water_stress` | One row per basin or aquifer: band, score, drought, MW and share. |
  | `footprint_timeline` | Yearly operating, under-construction and announced MW (plus cancelled where known), all on ONE MW basis. |
  | `momentum_matrix` | At least 2 dated events per tier on or before `as_of`, each with `effect` tailwind/mixed/headwind and a VRF legislative `source_ref`. |
  | `signal_velocity` | Optional. From `pack.velocity`. |

  Row shapes are in the profile schema `$defs/*_row`. Every row's `source_ref` must be in the figure's
  `cites`.
- **`momentum_call`**: `{local, state, federal}`, each `{call: tailwind|mixed|headwind, because (≥12
  words), cites}`. The call must follow from that tier's matrix events. Describe outcomes for development;
  do not grade the politics.
- **Take**: a position and basis that end on the not-advice line, which the renderer adds. Personas, one
  each, at least 25 words: `site_selection_developers`, `utility_infrastructure_investors`,
  `state_local_policymakers`.
- **`change_view`**: what would change our view.
- **`watch`**: at least 3 items dated after `as_of` with `estimated: false` and kind session, docket,
  hearing, sunset, vote, filing_deadline or election, for example the next session start, a PUC hearing, an
  incentive sunset, or a scheduled vote. Each must be cited to the calendar or docket that sets the date.
- **No loaded words** (`neutrality_lint`): no party-valence labels, no "NIMBY", "radical", "common-sense",
  "power grab" and the like.

Log: `SPEC · PASS · <body words> words, <n> sources (<v> VRF).`

## 6. G1 — `validate-profile`

```
node scripts/bl4/validate-profile.mjs docs/bl4/states/<xx>/spec.json docs/bl4/states/<xx>/evidence.json
```

On FAIL, fix the cause honestly: fetch the missing primary record, correct the number, or cut the
unsupported claim. You get **at most 2 fix passes**. If it still fails, log `G1-AUTO · FAIL`, record the
verdict (step 8), write run.md, and stop. `dropped` lists the waived base codes; that is expected (see the
addendum).

## 7. Albert

Follow `agent-brief-cloud.md` § Albert peer review: up to 3 rounds with
`node scripts/bl4/albert-text.mjs <spec.json>`, which also prints `officials` and `momentum_call`. Save
`albert-r<N>.json`. After every change, re-run step 6. Target ≥ 85.

## 8. RECORD G1

```
node scripts/bl4/record-g1-profile.mjs docs/bl4/states/<xx>/spec.json docs/bl4/states/<xx>/evidence.json
```

Run the printed SQL **once**, on the final attempt, via `mcp__Supabase__execute_sql`. It inserts one
`briefing_reviews` row (gate `G1-AUTO`, reviewer `bl4-g1-profile`) against the existing state row. If it
returns **0 rows**, the briefings row did not match: stop and report it, and do not create a row. Read the
row back:

```sql
select id, briefing_id, version, gate, reviewer, result, created_at from public.briefing_reviews where id = '<id>'
```

Log: `G1-AUTO · PASS|FAIL · <attempts> attempt(s); blockers <codes or none>.`

## 9. RENDER

```
node scripts/bl4/render.mjs --spec docs/bl4/states/<xx>/spec.json --out docs/bl4/states/<xx>/<xx>.html
node scripts/bl4/screenshot.mjs docs/bl4/states/<xx>/<xx>.html docs/bl4/states/<xx>/screenshots
```

Look at every figure screenshot with the Read tool. Fix truncated labels or empty figures by changing the
data, not the drawer. Report drawer bugs in run.md. Check that the cover shows the state name and code, and
that the momentum-call block follows section 05.

Log: `RENDER · PASS · <bytes> bytes, figures <list>.`

## 10. Update the briefings row (draft, never published)

Confirm the row first:

```sql
select id, title, briefing_type, jurisdiction_id, tier, status, version from public.briefings where id = '<pack.briefing_id>'
```

Expect `briefing_type 'jurisdiction'`, `tier 'standard'` and status `planned` or `draft`. Then:

```sql
update public.briefings
set briefing_type = 'jurisdiction', jurisdiction_id = 'US-XX', status = 'draft'
where id = '<pack.briefing_id>' and status in ('planned', 'draft')
returning id, briefing_type, jurisdiction_id, tier, status, version;
```

**Never set `status = 'published'`** — publishing is Myke's step (BL2-07). If the row is `qa`, `published` or
`retired`, do not touch it; report it.

## 11. load.json

Write `docs/bl4/states/<xx>/load.json` exactly as `agent-brief-cloud.md` § Database writes specifies, with
`"subject_key": "US-XX"` and `"company_uid": null`:

```json
{"subject_key": "US-XX", "company_uid": null, "briefing_id": "<uuid>", "version": 1, "tier": "standard",
 "as_of": "YYYY-MM-DD", "g1_result": "PASS", "briefing_review_id": "<uuid>",
 "html_path": "docs/bl4/states/<xx>/<xx>.html", "spec_path": "docs/bl4/states/<xx>/spec.json",
 "html_md5": "<md5sum>", "spec_md5": "<md5sum>", "albert_final_score": 0, "albert_rounds": 0}
```

Do not insert `bl4_briefs`; the orchestrator loads it.

## 12. Notion log

Use the format and page from `agent-brief-cloud.md` § Notion status log, with subject `<State> (US-XX)`,
type `jurisdiction`, tier `standard`, and gates in order `PACK`, `SPEC`, `G1-AUTO`, `RENDER`. There is no
`LOGO` gate for states. For example:

`2026-12-03 14:05 CT · Virginia (US-VA) · jurisdiction · standard · G1-AUTO · PASS · 2 attempts; first failed primary_source_missing (water cited only news).`

## 13. Report back

Follow `agent-brief-cloud.md` § Report back (≤ 250 words). Add the momentum call per tier, and which officials
sources you fetched (with http status).

## Overnight lessons (from VA 96, TX 96, GA 89 — 2026-12-03)
Each of these cost a first G1 attempt; get them right the first time.
- `source_unusable`: never cite a site home page or any `/search/` URL (PUC/PSC docket search pages count).
  Fetch the filed document itself (docket item PDF via `r.jina.ai` / `abf_http_get`) and cite that.
- `number_mismatch`: every dollar figure, MW figure and rounded percentage in prose needs an excerpt that
  prints it or a derived entry within 1%. Road names and dates read as numbers too ("Interstate 95",
  "November 24") — put them in an excerpt or reword.
- `future_dated`: no prose date after `as_of`; scheduled events are written as "scheduled for …" only when
  an excerpt says so.
- `scaffolding_in_body`: no template placeholders or editor notes left in body text.
- `rb_fetch_text` often returns only a title on state government sites: fall back to `extensions.http_get`
  (curlopt timeout), the legislature's public API, or the `r.jina.ai` reader. Say which in `_note`.
- Renderer known issues (do not try to fix; mention in run.md): the energy figure labels capacity shares as
  "share of in-state output"; the water figure's share column renders empty; footprint shows 0 where the
  source has no yearly values.
- Send Albert the exact `albert-text.mjs` output. Prefix every scratch file with your state code.
- Do not call Notion: write gate lines to run.md under "## Notion lines" and repeat them in your report.
