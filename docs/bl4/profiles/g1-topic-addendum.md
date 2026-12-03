# G1 addendum — Theater and Sector briefings (`topic-theater`, `topic-sector`) · BL4-10 / FDY-581 Lane C

A topic spec runs the **frozen company G1** (`scripts/bl4/validate-spec.mjs`, rules in `docs/bl4/g1-rules.md`)
against its profile schema, then the addendum checks below. Run both with:

```
node scripts/bl4/validate-profile.mjs <spec.json> <evidence.json>
```

| Profile | Level | Tier | Schema | Checks |
|---|---|---|---|---|
| `topic-theater` | Theme (Theater) | deep | `topic-theater.schema.json` | `scripts/bl4/profiles/topic-theater.mjs` |
| `topic-sector` | Domain (Sector) | standard | `topic-sector.schema.json` | `scripts/bl4/profiles/topic-sector.mjs` |

Shared rules live in `scripts/bl4/profiles/topic-common.mjs`. Fixtures (fictional):
`src/tests/fixtures/bl4/theater-fixture.*` ("The Example Reckoning") and `sector-fixture.*` ("Example Power
Architecture"). Tests: `src/tests/bl4-10-topic-profiles.test.ts`.

## Read first: deviations from the ticket

1. **No deep-tier floor exists in base G1.** `LIMITS.words` defines only `standard` (1,800–3,200) and `profile`
   (450–800); with tier `deep` the base `length_range` rule is skipped. The ticket says "use the existing
   deep-tier floor; if none exists, 3,000". So `topic-theater` emits the base code `length_range` itself for
   **3,000–6,000** body words (the 6,000 ceiling is ours). The Sector briefing uses the base standard range.
2. **File names.** The ticket names `theater.schema.json` / `sector.schema.json` and one addendum per profile.
   The orchestrator asked for `topic-theater` / `topic-sector` and **one** shared addendum (this file).
3. **Section weights are ours.** The ticket fixes the section order but gives no shares for Lane C. The bands
   below follow its emphasis (forces first and longest for a Theater; companies longest for a Sector).
4. **"timeline" = `agreements_timeline`.** The ticket's Theater figure list says "timeline"; the only timeline
   figure in the BL4 renderer is `agreements_timeline`.
5. **Company citation is stricter than the ticket.** The ticket says a named company must exist in the
   company universe *or* carry a citation. Here every company in `companies[]` must carry a citation, and
   `company_uid` is recorded when known (the orchestrator's "named companies each cited").
6. **Matching the briefings row by `briefings.id`.** `briefings` has no `theme_id` column (a Theme lives only
   in `theme_tags`), so both topic `RECORD`s match on `id = subject.briefing_id`, and `"id"` was added to
   `MATCH_COLUMNS` in `record-g1-profile.mjs`. The state SQL is unchanged.
7. **Renderer changes (additive).** `x-render.client_files` names the figure drawers a profile inlines, so a
   new `figures.topic.client.js` does not change state pages (the state schema now lists
   `["figures.state.client.js"]`; its output is byte-identical, md5-pinned in the tests). Two new callout kinds:
   `call` (one `{call, because, cites}`) and `table` (an array rendered as a table).
8. **Topic packs.** `docs/bl4/profiles/pack-topic.md` and the two packs landed while this was built; the lane
   brief (`docs/bl4/BL4-10/agent-brief-topics.md`) uses their field names. The pack's `velocity[]` carries only
   `signals` and `distinct_artifacts`, so the brief adds a read-only query for the weighted `signal_velocity`
   rows base G1 requires.
9. **Subject key.** `subject.key` takes one theme (`T-004`) or one domain (`D1`). A pack `subject_key` joined
   with `+` (several themes) is not supported; none of the seven Theater rows has more than one theme today.
10. **Codes beyond the ticket's list** — the ticket names the rules in prose; these are the extra codes:

| Code | Why it was added |
|---|---|
| `section_order`, `section_weight` | The ticket fixes the section order and the emphasis. |
| `profile_figures_missing` | Base G1 knows only the company figures. |
| `profile_persona_missing` | The topic personas (`fable-advice.md`) replace the company ones. |
| `subject_inconsistent` | The cover prints the subject name instead of a logo. |
| `company_roster` | "Who wins and who loses" (Theater) and "5–10 companies that matter" (Sector). |
| `momentum_call_missing` | The orchestrator's "momentum call present and neutral". |
| `capital_flow_unsourced` | "Capital flows sourced". |
| `unit_claim_unsourced` | Technical claims (800 VDC, GW) must match their source with the unit. |
| `public_vocabulary` | Public vocabulary only (Theater, Sector, Thread, Signal); no internal codes. |
| `neutrality_lint` | Neutral market intelligence, no hype or political valence. |
| `forces_incomplete`, `taxonomy_unresolved` | Theater only: "forces at work (3–5)" and "Sectors and Threads and how they connect". |

## Base G1 rules that do not apply (`NOT_APPLICABLE`)

| Code | Reason |
|---|---|
| `unit_economics_missing` | A topic covers many companies: no single P&L. `unit_economics` is pinned to null. |
| `profit_pool_missing` | A company figure; the topic schemas exclude the type. `market_size` and `capital_flows` replace it. |
| `persona_take_missing` | The company personas are replaced; `profile_persona_missing` checks the topic ones. |

With tier `deep`, base G1 skips its standard-only rules on its own, so the Theater fixture drops nothing.
`peers_ungrouped` and the `signal_velocity` part of `figures_short` stay on for both profiles.

## Addendum checks

| Code | Fails when | Profiles |
|---|---|---|
| `section_order` | Section keys (consecutive repeats collapsed) are not in the profile order, or a continuation section has a kicker. | both |
| `section_weight` | A section's share of body words (thesis + section paragraphs + change-view) is outside its band, or the heaviest section is not strictly the longest. | both |
| `profile_figures_missing` | A required figure is missing; fewer than the minimum of the "one of" figures; a row fails its `$defs/*_row`; a row's `source_ref` is not in the figure's `cites`; a market-size range does not contain its value. | both |
| `profile_persona_missing` | Not exactly the three topic personas, or an implication under 25 words. | both |
| `subject_inconsistent` | The title does not contain `subject.name`, or `cover_mark.primary` differs from it. | both |
| `company_unsourced` | A company has no cites, or a company named in `peers`, `agreements_timeline.who` or `theater_map.companies` is not in `companies[]`. | both |
| `company_roster` | Duplicate companies; count or stance spread out of range; Theater without a winner and a loser; a company not named in its section. | both |
| `momentum_call_missing` | `because` under 12 words or no cites; no `signal_velocity` with 2+ rows; or the call disagrees with the weighted trend (later half ÷ earlier half: accelerating ≥ 1.1, decelerating ≤ 0.9, steady 0.8–1.25). | both |
| `market_size_unsourced` | An `actual` row without a VRF source; a row value not in its own source; a CAGR without a base-year row or off by more than 1 point; prose or a tile that sizes a market (market size, TAM, SAM, CAGR…) with a number and neither a VRF cite nor "est."/"estimate"/"forecast". | both |
| `capital_flow_unsourced` | A flow's amount or deal count is not in its own source, or a `closed`/`completed` flow has no VRF source. | both |
| `unit_claim_unsourced` | A number with a technical unit (V, VDC, kW, MW, GW, MWh, Gbps…) in tiles, paragraphs, company mechanisms, the momentum call or force metrics is not in the cited evidence with that unit. | both |
| `public_vocabulary` | The retired label for named companies appears, or an internal taxonomy code (`D3.2`, `T-004`) appears in prose. | both |
| `neutrality_lint` | Hype, advice or political-valence words in prose ("game-changing", "strong buy", "NIMBY"…). | both |
| `forces_incomplete` | Not 3–5 forces; ranks not exactly 1…n; a force without cites, a numeric metric or an 8-word mechanism; a force not named in the forces section. | theater |
| `taxonomy_unresolved` | `theater_map` without exactly one Theater node (label = subject name, no parent), 2+ Sectors under it and 2+ Threads under Sectors; a label not in its `database` source excerpt; a node force not in `forces[]`; a Sector not named in the Sectors-and-Threads section. | theater |
| `length_range` (base code) | Theater body outside 3,000–6,000 words. | theater |

The profile also emits base `cite_missing` and `number_mismatch` for profile-only fields (companies, momentum
call, forces).

### Section order and bands

| Theater (deep) | Band | Sector (standard) | Band |
|---|---|---|---|
| 01 Thesis | lead | 01 Thesis | lead |
| `forces` — forces at work (heaviest) | 18–34% | `market` — market and size | 13–27% |
| `sectors_threads` | 10–22% | `shift` — technology or regulatory shift | 13–27% |
| `the_numbers` | 10–22% | `companies` — companies that matter (heaviest) | 17–33% |
| `winners_losers` | 13–28% | `money` — where the money is going | 12–27% |
| `regional_angle` | 5–16% | `risks` | 5–16% |
| What would change this view | change_view | What would change this view | change_view |

### Figures

| Profile | Required | At least | Optional |
|---|---|---|---|
| Theater | `theater_map` (lead), `signal_velocity` | 2 of `capital_flows`, `peers`, `agreements_timeline` | `market_size` |
| Sector | `signal_velocity`, `peers` | 1 of `market_size`, `agreements_timeline` | `capital_flows` |

Standard tier also keeps base `figures_short` (4 figures). New row shapes: `$defs/theater_map_row`,
`capital_flows_row`, `market_size_row`. Drawn by `scripts/bl4/figures.topic.client.js`; estimates are grey and
labelled "est.", announced money is hatched apart from closed money.

### Personas

Theater: `hyperscale_strategy`, `institutional_investors`, `energy_and_equipment_suppliers`.
Sector: `datacenter_design_engineering`, `component_vendors`, `growth_investors`.
