# G1 addendum — US state briefing (`jurisdiction-state`) · BL4-10 / FDY-581

A state spec runs the **frozen company G1** (`scripts/bl4/validate-spec.mjs`, rules in `docs/bl4/g1-rules.md`)
against `docs/bl4/profiles/jurisdiction-state.schema.json`, then these addendum checks from
`scripts/bl4/profiles/jurisdiction-state.mjs`. Run both with:

```
node scripts/bl4/validate-profile.mjs <spec.json> <evidence.json>
```

## Read first: what goes beyond the ticket's addendum list

The ticket (FDY-581 Lane B Step 1) lists seven addendum checks. This profile adds **nine more**. Each one
comes from somewhere else in the ticket, from `docs/bl4/BL4-10/fable-advice.md`, or from a Jurisdiction Watch
invariant:

| Code | Why it was added |
|---|---|
| `section_order` | The ticket fixes the section order. |
| `section_weight` | The ticket gives each section a share of the words. |
| `profile_figures_missing` | The ticket names five required figures. Base G1 knows only the company figures. |
| `momentum_call_missing` | The ticket says the Legislative section ends with a momentum call for each tier. |
| `profile_persona_missing` | The state personas replace the company personas, whose base rule is switched off. |
| `subject_inconsistent` | The cover prints the state name and USPS code instead of a logo, so they must agree with `subject`. |
| `jpas_weights_exposed` | JW invariant #2: tier weights never reach a reader. |
| `neutrality_lint` | The ticket says momentum calls are neutral market intelligence, never political opinion. |
| `delegation_missing` | The ticket's OFFICIALS step: governor, both senators, and the House member for a major campus. |

`cite_missing` and `number_mismatch` are base codes, but the profile also emits them for two fields base G1
cannot see: `momentum_call.*.cites` / `because`, and `officials[].cites`.

## Deviation: the section weights

The ticket calls Energy "the heaviest section" at about 25%, yet gives Legislative momentum about 30%. Both
cannot be literally true. The check takes both figures and treats "heaviest" as heaviest **posture** section:

- every section must fall inside a band of roughly the ticket figure plus or minus a third; and
- Energy must be longer than Water and longer than Historical footprint.

## Base G1 rules that do not apply (`NOT_APPLICABLE`)

`validate-profile` drops these base blockers and lists them under `dropped`, so a reviewer can see them.

| Base code | Reason |
|---|---|
| `unit_economics_missing` | A state has no P&L, capex or return on capital. The profile pins `unit_economics` to `null`. |
| `profit_pool_missing` | Profit pools by supplier layer describe a company's market. The schema excludes the figure type. |
| `peers_ungrouped` | The layered peers figure is a company figure. The schema excludes the type, so this can never fire; it is listed for completeness. |
| `persona_take_missing` | The company personas are replaced by the state personas, which `profile_persona_missing` checks. |
| `figures_short` (message `no signal_velocity figure` only) | Signal velocity is optional for a state. The four-figure minimum and three-row minimum still apply. |

## Base G1 rules that change through the schema

- **Word floor 1,800.** The profile pins `tier` to `standard`, so the base `length_range` rule enforces
  1,800–3,200 body words. No new code is needed.
- **Sources** must carry `kind` (statute, bill, roll_call, docket, regulatory_order, utility_filing,
  official_statement, local_record, rto_report, agency, database, company_release, news, analysis, other).
  The addendum rules below depend on it. A wrong kind is a falsified source, not a style slip.
- **Watch items** must carry `kind` (session, docket, hearing, sunset, vote, filing_deadline, election,
  rto_report, other).
- **The Take** ends "This is market intelligence, not investment advice." The renderer adds this line
  (`basisText`), so there is no separate check.
- **No logo.** `logo` and `company_uid` are pinned to `null`. The cover prints `subject.name` and
  `subject.code`.

## The addendum rules

Codes are listed in the order the module runs them. "VRF legislative source" means a source with
`tier: "VRF"` and `kind` in statute, bill, roll_call, docket, regulatory_order, utility_filing,
official_statement or local_record.

### Ticket list

**`legislative_claim_unsourced`**
- *Fails when:* a tile, section paragraph, momentum-call `because`, or watch trigger matches a legislative,
  tariff, docket or vote pattern (bill numbers such as `HB 1150` or `S. 412`, bill, statute, Code of, §,
  docket, Case No, tariff, rate case/schedule/class, roll call, vote, veto, ordinance, rezoning, moratorium,
  special use permit, signed into law, executive order) and none of its cites is a VRF legislative source.
  It also fails when a momentum-matrix row cites anything other than a VRF legislative source.
- *Why:* legislative claims are what a site selector acts on. They must rest on the primary record, not on
  coverage of it.
- *Source:* ticket addendum, "VRF sources for legislative claims (statute, bill, docket, utility filing,
  roll call, official statement)". `local_record` is added because local actions are ordinances and
  agendas, not bills.

**`official_unsourced`**
- *Fails when:* an official has no office, has `as_of` after the brief's `as_of`, has no cites, or cites a
  source dated after `as_of`. It also fails when the prose (thesis, punchline, sections, Take, personas,
  change view, momentum calls, watch, momentum-matrix events and actors) names a titled official
  (Governor, Senator, Rep., Mayor, Commissioner and similar) whose last name is not in `officials`.
- *Why:* office-holders change. A named official must carry an office and a dated source, so a reader can
  tell whether the name is still current.
- *Source:* ticket addendum, "officials carry office and a dated source".

**`momentum_tier_thin`**
- *Fails when:* any of the local, state and federal tiers has fewer than 2 momentum-matrix rows dated
  `YYYY-MM-DD` on or before `as_of`.
- *Why:* a momentum call drawn from one event is an anecdote.
- *Source:* ticket addendum, "≥2 dated events per tier".

**`primary_source_missing`**
- *Fails when:* the Energy section, or the Water section, cites no VRF source whose kind is utility_filing,
  rto_report, agency, docket or regulatory_order.
- *Why:* energy and water posture must come from the utility, RTO or agency that runs the system, not from
  a press summary.
- *Source:* ticket addendum, "energy and water each cite a primary utility/RTO/agency source".

**`jpas_unsourced`**
- *Fails when:* there is a `jpas_profile` figure, but either:
  - no `derived` entry has a SQL `formula` (`select … from`) that reads `v_jw_brief_tier_readings` or
    `jurisdictions`; or
  - a SQL input is not a cite of the figure, or is not a `database` source; or
  - a row's `score` or `state_median` is not among the SQL inputs' values.
- *Why:* JPAS readings move whenever Jurisdiction Watch recomputes. The saved query is how a reader
  reproduces the figure and how a later run detects drift.
- *Source:* ticket addendum, "JPAS figures from the DB with the query saved in `derived`". The canonical
  queries are in `docs/bl4/BL4-10/agent-brief-states.md`.

**`watch_triggers_thin`**
- *Fails when:* fewer than 3 watch items have `date` after `as_of`, `estimated: false`, and a kind of
  session, docket, hearing, sunset, vote, filing_deadline or election.
- *Why:* "what would change our view" is only useful with dated triggers a reader can put in a calendar.
  Estimated dates and RTO reports do not count.
- *Source:* ticket addendum, "≥3 dated watch triggers after the cut-off".

**`sub_jurisdiction_detail`**
- *Fails when* any of these appears:
  - any text contains a pipe table;
  - a section heading or kicker, or a figure title or caption, reads as a county, city or parcel ranking,
    score or table;
  - one text names 6 or more distinct localities;
  - a momentum matrix names more than 6 localities.
- *Why:* the state brief is not a county league table. County scores belong to the Jurisdiction Watch
  county pages. The brief may cite the leading local examples.
- *Source:* ticket addendum, "no sub-jurisdiction tables", and the ticket's "no county or city tables".

### Beyond the ticket list

**`section_order`**
- *Fails when:* the section keys, after merging consecutive repeats, do not run energy_posture >
  water_posture > historical_footprint > legislative_momentum > tax_incentives. It also fails when a
  repeated (continuation) section carries a kicker.
- *Source:* ticket section list.

**`section_weight`**
- *Fails when:* a section's share of body words (thesis + section paragraphs + change-view texts) falls
  outside its band, or Energy is not longer than both Water and Historical footprint. The bands are:

  | Section | Band |
  |---|---|
  | Energy | 18–32% |
  | Water | 10–20% |
  | Historical footprint | 10–20% |
  | Legislative momentum | 24–36% |
  | Tax | 1–10% |

- *Source:* ticket weights. See the deviation note above.

**`profile_figures_missing`**
- *Fails when* any of these holds:
  - a required figure (energy_posture, water_stress, footprint_timeline, momentum_matrix, jpas_profile)
    is missing;
  - a row fails its `$defs/<type>_row` schema;
  - a row's `source_ref` is not in the figure's cites;
  - the energy figure has fewer than 2 generation-mix rows, has no queue row, or its mix shares sum above
    100.5%;
  - the footprint timeline mixes MW bases (IT load, utility load, nameplate) or its periods are not
    strictly ascending;
  - a JPAS score falls outside 0–100.
- *Source:* ticket figure list. The frozen base schema types figure rows as arbitrary objects, so the profile
  checks row shape here.

**`momentum_call_missing`**
- *Fails when:* a tier's `because` is under 12 words, has no cites, or contradicts the matrix:
  - a `tailwind` or `headwind` call needs at least one event of that effect in the tier;
  - `mixed` needs a mixed event, or both a tailwind and a headwind event.
- *Source:* ticket, "closing with a momentum call per tier".

**`profile_persona_missing`**
- *Fails when:* `take.personas` is not exactly one each of site_selection_developers,
  utility_infrastructure_investors and state_local_policymakers, or an implication is under 25 words.
- *Source:* replaces base `persona_take_missing`, using the same 25-word floor.

**`subject_inconsistent`**
- *Fails when:* `subject.key` is not `US-` + `subject.code`, the title does not contain `subject.name`, or
  an explicit `cover_mark` disagrees with `subject`.
- *Source:* ticket cover rule. `subject.key` is also the `briefings.jurisdiction_id` that
  `record-g1-profile` matches on.

**`jpas_weights_exposed`**
- *Fails when* any of these names a weight-bearing column or concept:
  - a `derived` formula names `jpas_breakdown`, `jpas_quality_breakdown`, `quality_tier_weight`,
    `quality_attribute_weight`, `tier_weight` or `attribute_weight`;
  - a JPAS figure's title, caption, method or tier label mentions weights;
  - any prose names one of those columns.
- *Source:* Jurisdiction Watch invariant #2 and the ticket ("JPAS rows show tier labels and 0–100 scores
  only — never tier weights"). The schema's `jpas_profile_row` has no weight field and rejects extra
  properties.

**`neutrality_lint`**
- *Fails when:* the title, subtitle, any prose, heading, tile, figure title or caption, or official office
  uses party-valence or loaded words. Examples: radical, extremist, common-sense, NIMBY, anti-growth,
  job-killing, far-left/right, left-/right-wing, socialist, woke, MAGA, reckless, disastrous, heroic,
  shameful, corrupt, crony/cronyism, rubber-stamp, power grab, war on.
- *Why:* momentum calls describe what passed, failed or is pending and its effect on development, not who
  is right. A lint cannot prove neutrality, so the Albert round and the human reviewer still read for tone.
- *Source:* ticket ("neutral market intelligence, never political opinion") and `fable-advice.md`.

**`delegation_missing`**
- *Fails when:* `officials` lacks a governor, both US senators, or at least one US House member. Matching
  uses `role`, or falls back to `office` when there is no role.
- *Source:* the ticket's OFFICIALS step (senate.gov senators_cfm.xml, clerk.house.gov MemberData.xml,
  nga.org). The House member is the one whose district holds a major campus named in the brief.

## Fixture and tests

- Fixture: `src/tests/fixtures/bl4/state-fixture.{spec,evidence}.json` — the fictional "State of Example"
  (US-EX), on `.example` domains.
- Tests: `src/tests/bl4-10-validate-profile.test.ts`.
  - The fixture passes.
  - Each code above has one mutation that fails with exactly that code.
  - The profile schema's non-overridden parts equal the base schema.
  - Corning still passes `validate-spec` and renders byte-identical.
