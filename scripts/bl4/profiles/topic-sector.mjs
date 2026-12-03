// BL4-10 (FDY-581) Lane C — G1 addendum checks for the Sector briefing profile ("topic-sector": a Domain-level
// topic, briefings.briefing_type 'sector', tier standard). Loaded by scripts/bl4/validate-profile.mjs after the
// frozen validate-spec.mjs has run with docs/bl4/profiles/topic-sector.schema.json. Shared rules live in
// topic-common.mjs. Rules, reasons and provenance: docs/bl4/profiles/g1-topic-addendum.md.

import { TOPIC_CODES, TOPIC_NOT_APPLICABLE, topicChecks } from "./topic-common.mjs";

export const PROFILE = "topic-sector";

export const NOT_APPLICABLE = [...TOPIC_NOT_APPLICABLE];

export const ADDENDUM_CODES = [...TOPIC_CODES];
/** Base codes this module also emits for profile-only fields (companies, momentum_call). The 1,800–3,200 word
 *  range is the base length_range rule for tier standard; no profile check is needed. */
export const BASE_CODES_EMITTED = ["cite_missing", "number_mismatch"];

export const SECTION_ORDER = ["market", "shift", "companies", "money", "risks"];
/** Share of body words. The ticket gives no weights for Lane C; flagged in the addendum. */
export const SECTION_WEIGHT = {
  market: [0.13, 0.27],
  shift: [0.13, 0.27],
  companies: [0.17, 0.33],
  money: [0.12, 0.27],
  risks: [0.05, 0.16],
};
export const PERSONAS = ["datacenter_design_engineering", "component_vendors", "growth_investors"];
export const REQUIRED_FIGURES = ["signal_velocity", "peers"];
export const ONE_OF = { types: ["market_size", "agreements_timeline"], min: 1 };
export const ROSTER = { min: 5, max: 10, minStances: 2, section: "companies" };

export function profileChecks(spec, evidence, h) {
  return topicChecks(spec, evidence, h, {
    SECTION_ORDER, SECTION_WEIGHT, HEAVIEST: "companies", PERSONAS, REQUIRED_FIGURES, ONE_OF,
    ROW_DEF: { capital_flows: "capital_flows_row", market_size: "market_size_row" },
    ROSTER,
  });
}

/** How scripts/bl4/record-g1-profile.mjs finds the existing briefings row (it never creates one). Verified
 *  2026-12-03: the 23 Sector rows are briefing_type 'sector', tier 'standard', status 'planned', one per
 *  sector_id; the topic pack names the row by briefings.id. */
export const RECORD = {
  briefing_type: "sector",
  match_column: "id",
  key: (spec) => spec.subject.briefing_id,
};
