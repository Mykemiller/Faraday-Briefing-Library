# BL4-10 Lane B — overnight state sub-agent brief (FDY-581, 2026-12-03)

You build ONE US state briefing end to end, to G1. Your prompt names the state, its USPS code, subject_key
`US-XX` and folder `docs/bl4/states/<xx>/` (the pack is already there).

## Read, in this order, then follow exactly
1. `docs/bl4/BL4-10/agent-brief-states.md` — the lane brief, INCLUDING its "Overnight lessons" section.
2. `docs/bl4/BL4-10/agent-brief-cloud.md` — cloud overrides. You do NOT insert bl4_briefs (write load.json) and
   you do NOT call Notion (write gate lines to run.md under "## Notion lines" and repeat them in your report).
3. Everything those point to (fable-advice.md, albert-rubric.md, profiles/g1-jurisdiction-addendum.md,
   profiles/README.md, profiles/pack-jurisdiction.md, `src/tests/fixtures/bl4/state-fixture.{spec,evidence}.json`).
4. Worked examples that passed tonight (spec.json, evidence.json, run.md): `docs/bl4/states/az/` (G1 attempt 1),
   `docs/bl4/states/nc/` (Albert 99), `docs/bl4/states/oh/` (Albert 98), `docs/bl4/states/in/`, `docs/bl4/states/pa/`.

## Rules that override anything else
- Touch nothing outside your folder. Do not edit `scripts/bl4/validate-spec.mjs` or `docs/bl4/g1-rules.md`
  (frozen), and do not edit the profile validator to clear your own blockers — record any rule problem with
  evidence in run.md.
- Publish nothing (the briefings row stays planned/draft). No DELETE/DROP/TRUNCATE, no DDL (not even temp
  tables), no migrations.
- No internal codes in briefing text. The Take ends "This is market intelligence, not investment advice."
  Momentum calls are neutral market intelligence: describe what officials did, never whether it was wise; no
  party labels unless a cited roll call's party split is the fact.
- Never expose JPAS tier weights (never select jpas_breakdown / jpas_quality_breakdown).

## Lessons from 12 states tonight (each cost someone a G1 attempt)
- **Pre-check every number** (incl. thesis/punchline/change_view/captions and figure rows) with the validator's
  `extractNumbers` before running G1.
- Derived values must be within 1% of their formula (write 0.79, not 0.8, for 0.791). A derived input must be
  printed in the cited excerpt exactly; sums not printed in a source must be written as their parts.
- Footprint figure: years with 0 MW need an excerpt or query result that states the zero (e.g. "0 undated
  facilities", "no cancelled-status facilities"); otherwise the zeros fail number_mismatch.
- Dates in prose need the year; no prose date after `as_of` (future_dated) — e.g. a moratorium "ending in 2027"
  must be phrased from the source as a scheduled term, or omitted.
- Roll calls as "(yeas 92, nays 3)". Bill numbers need an excerpt printing the bill header. Numbers inside CSV
  text are unreadable — render excerpts as label/value pairs. "EIA-860" reads as 860; "5 of 58" needs "5" printed.
- Avoid the lower-case word "draft" anywhere in the spec. URLs ending in `?p=NNN` read as home pages.
- A legislative or watch claim resting only on the SRC moratorium inventory or news must be worded as what that
  source supports, or dropped from the matrix/watch list.
- Fetching: `rb_fetch_text` often returns empty bodies — use `abf_http_get` (and `https://r.jina.ai/<url>` for
  PDFs and JS-rendered pages). Postgres regex `(?is)<script.*?</script>`. Commission orders behind a CAPTCHA:
  cite the commission's release or a utility's SEC filing, and say so.
- If the pack's interconnection-queue figure is 0 or thin because the state sits outside the queues we hold,
  say so as a coverage gap — never invent a queue.
- Send Albert the exact `albert-text.mjs` output (not a condensed version). Prefix every scratch file with your
  state code.
- Renderer quirks (do not fix; note in run.md): energy figure says "share of in-state output" over capacity
  shares; water share column empty; footprint zeros where the source has no yearly values.

## Limits and report
- If the state is thin per the pack's thin rule, park it (PACK · PARKED), write run.md, set nothing else, report.
- G1: up to three attempts. Albert up to 3 rounds, target ≥ 85; fix only honestly.
- Do not commit or push. Work independently; never stop to ask. Report back (≤ 250 words) with G1 attempts and
  blockers, Albert scores, momentum calls, DB rows, load.json path and the Notion lines.
