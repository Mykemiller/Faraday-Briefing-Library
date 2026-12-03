# BL4-10 lane brief — Theater and Sector briefings (FDY-581, Lane C)

You build **one topic briefing**, end to end: a **Theater** (Theme level, deep tier, profile `topic-theater`)
or a **Sector** (Domain level, standard tier, profile `topic-sector`). Read these first:

- `docs/bl4/BL4-10/agent-brief-cloud.md`. Its overrides apply on top of this brief: workspace, fetching,
  Albert, database writes, Notion log, report.
- `docs/bl4/BL4-10/fable-advice.md` (Theme and Domain parts).
- `docs/bl4/BL4-10/albert-rubric.md`
- `docs/bl4/profiles/g1-topic-addendum.md`. These are the rules G1 enforces, and why.
- `docs/bl4/profiles/pack-topic.md`. It documents every pack field.
- `docs/bl4/profiles/README.md`. This is how the profile tools run.
- `docs/bl4/topics/selection.md`. Why these two subjects were picked.

The worked examples are `src/tests/fixtures/bl4/theater-fixture.{spec,evidence}.json` ("The Example
Reckoning") and `sector-fixture.{spec,evidence}.json` ("Example Power Architecture"). Both are fictional.
Copy their shape, not their words or numbers.

## Public vocabulary

Theater (Theme level), Sector (Domain level), Thread, Signal. Never the retired label for named companies;
say "companies" or "the companies that matter". **No internal codes in any reader-facing text**: not `T-004`,
not `D1`, not `D5.1`. Use the names from the pack's `scope` and `breakdowns`. Codes may appear only in
`subject.key`, `sources`, `derived` and the evidence file (G1 `public_vocabulary`, base `internal_code_in_body`).

## Inputs and outputs

- **Your subject:** a slug with a pack at `docs/bl4/topics/<slug>/pack.json` (built 2026-12-03:
  `capital-concentration` = Theater T-004, `chips-density` = Sector D1). Touch nothing outside
  `docs/bl4/topics/<slug>/`.
- **What the folder holds when you finish:**

  | File | Contents |
  |---|---|
  | `pack.json` | Already there. Do not edit it. |
  | `raw/*.txt` | Fetched primary text. |
  | `raw/velocity.sql` | The velocity query you ran (step 1), verbatim. |
  | `evidence.json` | Verbatim excerpts. |
  | `spec.json` | The briefing spec. |
  | `albert-r<N>.json` | One file per Albert round. |
  | `<slug>.html` | The rendered page. |
  | `screenshots/` | Figure screenshots. |
  | `run.md` | Your run notes. |
  | `load.json` | The load record for the orchestrator. |

- **The cut-off** is today's date (`as_of`). Every fact is dated on or before it. Only `watch` looks forward.

## 1. PACK

Read `pack.json`. Key fields (from `pack-topic.md`, `pack_version` `bl4-topic-1`):

| Field | What it holds | Where it goes |
|---|---|---|
| `subject_type`, `subject_key` | `theater` + `T-004`, or `sector` + `D1`. | `subject.type`, `subject.key` |
| `briefing_id`, `briefing_title`, `briefing_tier`, `briefing_status` | The existing `briefings` row. | `subject.briefing_id`; confirm in step 9 |
| `status`, `counts.usable_sources`, `counts.signals_180d` | Thin rule: `usable_sources < 15`. | PACK gate |
| `scope.themes[]` / `scope.domain` | Theme `{code, name, tagline}` or Domain `{code, name, short_desc}`. | `subject.name` = the theme name (Theater) or domain name (Sector) |
| `scope.subdomains[]` | Threads in scope: `{code, name}`. | Theater map Threads; Sector shift section |
| `breakdowns.by_domain`, `by_subdomain`, `by_conviction` | Signal counts by Sector and Thread. Tags overlap, so they sum to more than `signals_180d`. | `theater_map` counts; "the numbers" |
| `companies[]` | Top 25: `company_uid`, `name`, `signals_180d`, `latest_headline`, `latest_url`, `bl4_pack`. | Candidate names and `company_uid` only |
| `velocity[]` | Per month: `signals`, `distinct_artifacts`. | Not enough for G1 on its own: see below |
| `related_briefings[]` | Other theater/sector/thread rows sharing the scope. | Cross-links in prose (by title, never by code) |
| `items[]` | Up to 150 signal leads: `title`, `url`, `date`, `publisher`, `conviction`, `framing`, `company_uids`. | Leads for step 2 |
| `use` | The VRF rule. | Obey it |

`pack.use` says it plainly: counts, breakdowns and velocity are Faraday database aggregates, **VRF for the
figure only**. `framing` is Faraday's reading of a signal and is **never** a citable fact. Every factual
sentence must cite primary text at an item `url`, fetched in step 2.

If the pack is **thin**, log `PACK · PARKED`, write `run.md`, and stop.

**Velocity.** Base G1 requires each `signal_velocity` row to carry `raw`, `weighted` and `by_theme`
{operating, market, other}, and the pack's `velocity[]` has only `signals` and `distinct_artifacts`. Run this
read-only query with `mcp__Supabase__execute_sql`, save it as `raw/velocity.sql`, and build the figure from
its result. Replace the scope line with the pack's `scope.rule`:

```sql
with s as (
  select distinct on (coalesce(sg.artifact_id::text, sg.id::text))
    date_trunc('month', coalesce(sg.event_date, sg.fired_at::date))::date as m, sg.conviction, coalesce(sg.framing, '') as framing
  from public.signals sg
  where coalesce(sg.review_status, '') <> 'rejected'
    -- Sector D1:   and (sg.domain_tags ? 'D1' or exists (select 1 from jsonb_array_elements_text(sg.subdomain_tags) t where t like 'D1.%'))
    -- Theater T-004: and (sg.theme_tags ? 'T-004' or exists (select 1 from jsonb_array_elements_text(sg.subdomain_tags) t
    --                     join public.faraday_subdomains f on f.subdomain_code = t where f.theme_tags ? 'T-004'))
    and coalesce(sg.event_date, sg.fired_at::date) >= date '2026-07-01'          -- first full month of signals
    and coalesce(sg.event_date, sg.fired_at::date) <  date_trunc('month', date '<as_of>')  -- last COMPLETE month
  order by coalesce(sg.artifact_id::text, sg.id::text), sg.conviction
), w as (
  select m, case conviction when 'High' then 1.0 when 'Medium' then 0.5 else 0.25 end as wt,
    case when framing ~* '\m(shares?|stock|price target|ratings?|downgrade|upgrade|valuation|ipo|offering)\M' then 'market'
         when framing ~* '\m(orders?|contracts?|capacity|launch\w*|ship\w*|deliver\w*|results|revenue|plant|factory|deploy\w*|agreements?|partnerships?)\M' then 'operating'
         else 'other' end as theme
  from s)
select to_char(m, 'YYYY-MM') as mon, count(*) as raw, round(sum(wt), 2) as weighted,
  coalesce(round(sum(wt) filter (where theme = 'operating'), 2), 0) as operating,
  coalesce(round(sum(wt) filter (where theme = 'market'), 2), 0) as market,
  coalesce(round(sum(wt) filter (where theme = 'other'), 2), 0) as other
from w group by m order by m
```

Both scope lines were run read-only on 2026-12-03 (Sector D1: July–November raw 167 / 85 / 264 / 444 / 411;
Theater T-004: 203 / 51 / 308 / 550 / 482). Why the window is clipped: the earliest `signals` row is
2026-06-20, so the pack's January–June months are zero by construction, and the current month is partial.
Leaving either in would fake an "accelerating" trend, and the momentum call is checked against this trend.
**July carries a burst**: the pack counts ~200 July signals but only 1 distinct artifact, and the query
still returns ~200 rows for July, so those signals appear to carry no `artifact_id` and are not de-duplicated. Look at July's rows; if they are one batch import,
start the figure at August (it still has 4 rows) and say so in `method` and run.md. Never adjust counts by
hand. Write the weights into the
figure's `method` in plain words (conviction High 1.0, Medium 0.5, Low 0.25; themed by the signal's framing;
one count per artifact). Add one `database` source, SRC, "Faraday signals, <scope>, queried <date>", whose
evidence excerpt is the result set as text plus the Sector and Thread names and counts from the pack.

Log: `PACK · PASS · usable_sources <n>, signals_180d <n>, velocity months <first>–<last>.`

## 2. PRIMARY TEXT

Fetch the records you will cite, following `agent-brief-cloud.md` § Fetching sources. Start from `items[]`,
High conviction and recent first, and `companies[].latest_url`. Save each to `raw/<name>.txt`. You need:

- **Size and money:** a market report, filing or agency series that sizes the market (`analysis`, `agency`,
  `filing`), and the filings or releases behind each capital flow (`filing`, `company_release`). A market
  figure printed as fact needs a **VRF** source; anything modelled is labelled "est." or "forecast"
  (`market_size_unsourced`). A closed or completed flow needs a VRF source (`capital_flow_unsourced`).
- **Companies:** one primary fact per company, dated within 12 months of `as_of`: a filing, release or order.
  A news story is SRC context, not the company's own claim.
- **Technical claims:** quote voltages, capacities and specs from the standard, filing or product release
  (`standard`, `company_release`). Each number + unit you print must appear with that unit in the cited
  excerpt (`unit_claim_unsourced`).
- **Theater only:** for each force, one source that carries its metric (an RTO report, agency series or
  filing); for each region, a regional source.

Build `evidence.json` as `{"S1": "<verbatim excerpt>", …, "_note": "<how fetched>"}`. Every number you print
must appear in its cited excerpt (G1 `number_mismatch`). Figure rows in plain units (US$ millions, US$
billions) need the plain number in the excerpt too: quote the line where the source gives it, or add the
conversion to `derived[]` with its formula.

Give every `sources[]` entry a `kind`: filing, company_release, standard, statute, regulatory_order, docket,
agency, rto_report, analysis, database, academic, news or other. **A wrong kind is falsification, not a
shortcut.**

## 3. SPEC — `spec.json`

Top level:

```json
{
  "profile": "topic-theater",
  "subject": {"type": "theater", "key": "T-004", "name": "<scope.themes[0].name>", "briefing_id": "<pack.briefing_id>"},
  "tier": "deep",
  "byline": "Faraday Intelligence topics desk",
  "unit_economics": null
}
```

For a Sector: `"profile": "topic-sector"`, `"subject": {"type": "sector", "key": "D1", "name":
"<scope.domain.name>", …}`, `"tier": "standard"`. Leave out `company_uid` and `logo`, or set them to `null`.
The title must contain `subject.name`; the cover prints the name, there is no logo.

**Thesis:** 30–90 words, falsifiable and time-bound (fable-advice).

**Theater sections, in order** (deep tier, body 3,000–6,000 words):

| Order | Key | Band | Content |
|---|---|---|---|
| 1 | `forces` | 18–34%, the longest | The 3–5 forces, ranked by magnitude: mechanism, one hard number, who it hurts, horizon. |
| 2 | `sectors_threads` | 10–22% | The Sectors and Threads that carry the Theater and how they connect. Name every Sector on the map. |
| 3 | `the_numbers` | 10–22% | Demand vs deliverable, capital, the arithmetic. |
| 4 | `winners_losers` | 13–28% | Named companies with their exposure mechanism, at least one loser and one non-consensus name. Name every company in `companies[]` here. |
| 5 | `regional_angle` | 5–16% | Three regions, each tied to a force. |

Plus `forces[]` (3–5): `{rank, name, mechanism (≥8 words), metric (with a number), who_it_hurts, horizon,
cites}`, ranks 1…n, each force named in the forces section.

**Sector sections, in order** (standard tier, body 1,800–3,200 words):

| Order | Key | Band | Content |
|---|---|---|---|
| 1 | `market` | 13–27% | Market size with base year, segment definition, CAGR, method, range. |
| 2 | `shift` | 13–27% | The technology or regulatory shift, with dated standards and reference designs. |
| 3 | `companies` | 17–33%, the longest | 5–10 companies grouped as winners / enablers / incumbents at risk / new entrants. Name every one here. |
| 4 | `money` | 12–27% | Where the money is going. |
| 5 | `risks` | 5–16% | Each risk with the signal that would show it. |

**`companies[]`** (both): `{name, company_uid, role, stance, mechanism, cites}`. `company_uid` from
`pack.companies[]` when the company is there (`cmp_` + 16 hex), else `null`. `stance`: winner, loser,
enabler, incumbent_at_risk, new_entrant or watch. Theater: at least one winner and one loser. Sector: 5–10
companies, at least 2 stances. Every company named in a figure must be in `companies[]`.

**Figures:**

| Profile | Figures |
|---|---|
| Theater | `theater_map` (lead; root node label = `subject.name`, ≥2 Sectors under it, ≥2 Threads under Sectors, labels exactly as in your `database` excerpt), `signal_velocity` (step 1), and at least two of `capital_flows`, `peers`, `agreements_timeline`. |
| Sector | `signal_velocity`, `peers`, at least one of `market_size`, `agreements_timeline`; 4 figures in all (base `figures_short`). `capital_flows` optional. |

Row shapes are in the profile schema `$defs/*_row` (`peers` needs both `passive` and `active_system` layers;
relabel them with `labels.layers`). Every row's `source_ref` must be in the figure's `cites`.

**`momentum_call`**: `{call: accelerating|steady|decelerating, because (≥12 words), cites}`. It must agree with
the velocity trend (later half ÷ earlier half of `weighted`: ≥1.1 accelerating, ≤0.9 decelerating, 0.8–1.25
steady). Describe attention, not merit.

**Take**: position and basis. Personas, one each, at least 25 words — Theater: `hyperscale_strategy`,
`institutional_investors`, `energy_and_equipment_suppliers`; Sector: `datacenter_design_engineering`,
`component_vendors`, `growth_investors`.

**`change_view`**: exactly three, observable. **`watch`**: at least 3 items dated after `as_of`,
`estimated: false`, each cited to the calendar, filing or standard that sets the date.

**Neutrality** (`neutrality_lint`): no hype ("game-changing", "explosive growth"), no advice ("strong buy",
"price target"), no political valence.

Log: `SPEC · PASS · <body words> words, <n> sources (<v> VRF).`

## 4. G1 — `validate-profile`

```
node scripts/bl4/validate-profile.mjs docs/bl4/topics/<slug>/spec.json docs/bl4/topics/<slug>/evidence.json
```

On FAIL, fix the cause honestly: fetch the missing record, correct the number, label the estimate, or cut the
claim. **At most 2 fix passes.** If it still fails, log `G1-AUTO · FAIL`, record the verdict (step 6), write
run.md, and stop. `dropped` lists waived base codes (unit_economics, profit_pool and company personas on a
Sector; nothing on a deep Theater).

## 5. Albert

Follow `agent-brief-cloud.md` § Albert peer review: up to 3 rounds with
`node scripts/bl4/albert-text.mjs <spec.json>`. Save `albert-r<N>.json`. After every change, re-run step 4.
Target ≥ 85.

## 6. RECORD G1

```
node scripts/bl4/record-g1-profile.mjs docs/bl4/topics/<slug>/spec.json docs/bl4/topics/<slug>/evidence.json
```

It matches the existing row by `briefings.id = subject.briefing_id` (plus `briefing_type` and `tier`). Run the
printed SQL **once**, on the final attempt, via `mcp__Supabase__execute_sql`. If it returns **0 rows**, stop
and report it; never create a row. Read the row back:

```sql
select id, briefing_id, version, gate, reviewer, result, created_at from public.briefing_reviews where id = '<id>'
```

Log: `G1-AUTO · PASS|FAIL · <attempts> attempt(s); blockers <codes or none>.`

## 7. RENDER

```
node scripts/bl4/render.mjs --spec docs/bl4/topics/<slug>/spec.json --out docs/bl4/topics/<slug>/<slug>.html
node scripts/bl4/screenshot.mjs docs/bl4/topics/<slug>/<slug>.html docs/bl4/topics/<slug>/screenshots
```

Look at every figure screenshot with the Read tool. Fix truncated labels or empty figures by changing the
data, not the drawer (`scripts/bl4/figures.topic.client.js` draws `theater_map`, `capital_flows`,
`market_size`). Check the cover shows the subject name, the companies table follows its section, and the
"Signal momentum" call follows the last section.

Log: `RENDER · PASS · <bytes> bytes, figures <list>.`

## 8. Update the briefings row (draft, never published)

```sql
select id, title, briefing_type, sector_id, theme_tags, tier, status, version from public.briefings where id = '<pack.briefing_id>'
```

Expect `briefing_type` `theater` (tier `deep`) or `sector` (tier `standard`), status `planned` or `draft`. Then:

```sql
update public.briefings set status = 'draft'
where id = '<pack.briefing_id>' and status in ('planned', 'draft')
returning id, briefing_type, sector_id, theme_tags, tier, status, version;
```

**Never set `status = 'published'`** — publishing is Myke's step (BL2-07). If the row is `qa`, `published` or
`retired`, do not touch it; report it.

## 9. load.json

Write `docs/bl4/topics/<slug>/load.json` as `agent-brief-cloud.md` § Database writes specifies, with
`company_uid` **null**:

```json
{"subject_key": "T-004", "company_uid": null, "briefing_id": "<uuid>", "version": 1, "tier": "deep",
 "as_of": "YYYY-MM-DD", "g1_result": "PASS", "briefing_review_id": "<uuid>",
 "html_path": "docs/bl4/topics/<slug>/<slug>.html", "spec_path": "docs/bl4/topics/<slug>/spec.json",
 "html_md5": "<md5sum>", "spec_md5": "<md5sum>", "albert_final_score": 0, "albert_rounds": 0}
```

Do not insert `bl4_briefs`; the orchestrator loads it.

## 10. Notion log

Use the format and page from `agent-brief-cloud.md` § Notion status log, with subject `<name> (<key>)`, type
`theater` or `sector`, tier `deep` or `standard`, and gates in order `PACK`, `SPEC`, `G1-AUTO`, `RENDER`. There
is no `LOGO` gate for topics. For example:

`2026-12-04 10:20 CT · The Capital Concentration (T-004) · theater · deep · G1-AUTO · PASS · 2 attempts; first failed market_size_unsourced (CAGR without base-year row).`

## 11. Report back

Follow `agent-brief-cloud.md` § Report back (≤ 250 words). Add the momentum call with its trend ratio, the
forces (Theater) or company roster by stance (Sector), and any velocity-query adjustment you made.
