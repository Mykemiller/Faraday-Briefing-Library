# Fable advice for the new profiles (BL4-10, 2026-12-03 ~05:25 UTC)

Advisor: a Fable-model sub-agent, asked how state / Theme / Domain briefings reach Albert >= 85 and which G1
addendum rules are worth adding. Recorded verbatim-in-substance; values in the row examples are illustrative
placeholders, not facts. Profile builders adopt what fits the ticket's locked scope; anything adopted beyond the
ticket's addendum list is flagged as such in the addendum file.

## (a) What gets each type to 85+

A partner scores on three things: an answer-first claim he could repeat to a client, numbers that are comparable
(peer set, unit, as-of date), and a decision ("so what do I do Monday?"). Make every section header a claim.

**US state**
- Thesis: call + two drivers + the binding constraint (power, water, permitting or politics), e.g. "Gaining
  through 2028, power-limited after."
- Energy posture around three metrics: (1) demand-supply gap — announced DC load (MW, utility-side) vs
  utility-forecast large-load growth vs firm generation additions with in-service dates; (2) time-to-power —
  months from application to energisation for a 100 MW+ load per major utility, with queue depth (MW, count);
  (3) cost-to-serve — industrial rate (c/kWh), large-load tariff terms (minimum take %, contract years,
  collateral, exit fees), capacity price trend. End with "who bears the cost" (rate-case allocation).
- Water: share of capacity in high-stress basins, cooling mix where known, reclaimed water, permit denials;
  say whether water is a gating or a reputational constraint.
- Footprint: operating / under construction / announced split with conversion rate, top 3–5 campuses,
  cancellations with stated cause (the credibility test).
- Momentum: per tier 2–4 dated instruments (bill number, status, date), then the call with a one-line
  "because". Federal tier must be state-specific (FERC co-location dockets, federal land, DOE sites).
- Tax: exemption type, sunset date, thresholds, clawbacks, forgone revenue if published.
- Peer scorecard (mandatory): 3–4 named peer states on time-to-power, power cost, incentive sunset,
  moratorium activity.
- What would change: 3–5 dated, observable triggers with direction and threshold.

**Theme (deep)** — falsifiable, time-bound thesis; each force with mechanism, one hard number, who it hurts,
horizon, ranked by magnitude; a supply–demand bridge (GW demanded vs deliverable by year) with stated range;
winners/losers with exposure mechanism (revenue share, backlog, contract type) incl. one non-consensus name;
three regions each tied to a force; base / constrained scenarios with leading indicators.

**Domain (standard)** — TAM with base year, CAGR, segment definition, method (and a second source or why
not); S-curve position and adoption trigger with dated reference designs/standards; companies grouped
incumbents-at-risk / enablers / new entrants with role, readiness, named partners; value-pool shift per MW;
risks each with a signal.

## (b) Personas
- State: `site_selection_developers`, `utility_infrastructure_investors`, `state_local_policymakers`
  (alternate: `hyperscale_procurement`).
- Theme: `hyperscale_strategy`, `institutional_investors`, `energy_and_equipment_suppliers`.
- Domain: `datacenter_design_engineering`, `component_vendors`, `growth_investors`.

## (c) Mechanically checkable addendum ideas
All types: MW/GW figures carry a `basis` (`it_load | utility_load | nameplate_generation`) and sums must not
mix bases; figure rows carry `as_of`; change-view triggers carry metric/threshold/direction/by_date.
State: status totals reconcile and each campus sits in one status; officials carry office + as_of; bills carry
id, chamber, status (fixed vocabulary; "passed" ≠ "enacted") and status date; each tier call ∈
{tailwind, mixed, headwind} with ≥2 cited instruments; neutrality lint (no party-valence adjectives; banned
list e.g. "radical", "common-sense", "NIMBY", "anti-growth"); RTO/ISO named (both where split); JPAS values
equal the database value with computed_at, tier labels only, never weights; capacity prices carry delivery
year and zone.
Theme: every winner/loser resolvable with a cited mechanism, ≥1 loser; Sectors/Threads exist in the taxonomy;
bridge arithmetic reconciles. Domain: 5–10 companies each with a cited fact ≤12 months old; TAM base year,
end year and CAGR arithmetically consistent; voltage/spec claims quoted from source.
Pitfalls: press-release MW counted as power-secured; gross vs net additions; nameplate vs accredited capacity;
queue MW treated as buildable; incentive value without a source; roadmap dates presented as shipped; CAGR from
mismatched segment definitions.

## (d) Suggested row shapes (illustrative values)
```json
{"energy_posture": {"metric":"time_to_power_months","label":"Time to power, 100MW+","entity":"<utility>","value":48,"value_high":84,"unit":"months","basis":"utility_load","peer_median":36,"direction":"lower_better","as_of":"2026-09-30","source_ref":"S4"},
 "water_stress": {"basin":"<basin>","stress_band":"medium_high","stress_score":2.6,"dc_capacity_mw":3100,"share_of_state_capacity_pct":62,"cooling_note":"mostly air/hybrid","as_of":"2025-12-31","source_ref":"S9"},
 "footprint_timeline": {"period":"2024","operating_mw":3900,"under_construction_mw":1200,"announced_mw":5400,"cancelled_mw":300,"basis":"it_load","event":"Campus X approved","source_ref":"S11"},
 "momentum_matrix": {"tier":"state","instrument":"HB 1234","topic":"large_load_cost_allocation","status":"passed_one_chamber","status_date":"2026-10-14","effect":"headwind","tier_call":"mixed","source_ref":"S15"},
 "jpas_profile": {"tier_code":"PWR","tier_label":"Power","score":61.4,"peer_median":66.0,"national_percentile":38,"measured":true,"computed_at":"2026-11-28"},
 "theater_map": {"node_id":"sec_grid","node_type":"sector","label":"Grid Interconnection","parent_id":"theater_power","force":"queue_backlog","signal_count_90d":142,"exposure":"high","companies":["<company>"]},
 "capital_flows": {"from":"hyperscalers","to":"gas_turbines","amount_usd_m":4200,"period":"2026H1","flow_type":"capex_commitment","deal_count":7,"status":"announced","source_ref":"S21"},
 "market_size": {"segment":"800V DC power distribution","year":2030,"value_usd_bn":9.5,"value_low":7.0,"value_high":12.0,"kind":"forecast","method":"bottom_up","cagr_pct":38,"base_year":2025,"source_ref":"S6"}}
```
`measured: false` on a JPAS row renders as "imputed". Numerics are numbers, dates ISO, `kind` is
`actual | estimate | forecast` wherever a series crosses today.
