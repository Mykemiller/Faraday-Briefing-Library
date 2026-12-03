// BL4-10 (FDY-581) Lane C — G1 addendum checks for the Theater briefing profile ("topic-theater": a Theme-level
// topic, briefings.briefing_type 'theater', tier deep). Loaded by scripts/bl4/validate-profile.mjs after the frozen
// validate-spec.mjs has run with docs/bl4/profiles/topic-theater.schema.json. Shared rules live in topic-common.mjs.
// Rules, reasons and provenance: docs/bl4/profiles/g1-topic-addendum.md. Module contract: docs/bl4/profiles/README.md.

import { TOPIC_CODES, TOPIC_NOT_APPLICABLE, FORCE_MECHANISM_MIN_WORDS, bodyText, topicChecks } from "./topic-common.mjs";

export const PROFILE = "topic-theater";

export const NOT_APPLICABLE = [...TOPIC_NOT_APPLICABLE];

export const ADDENDUM_CODES = [...TOPIC_CODES, "forces_incomplete", "taxonomy_unresolved"];
/** Base codes this module also emits, for fields or tiers base G1 cannot see. length_range: base G1 defines no
 *  deep-tier word limits (LIMITS.words has only standard and profile), so the deep range is enforced here. */
export const BASE_CODES_EMITTED = ["length_range", "cite_missing", "number_mismatch"];

/** Ticket (FDY-581 Lane C): "use the existing deep-tier floor in the repo; if none exists, 3,000". None exists. */
export const DEEP_WORDS = { min: 3000, max: 6000 };
export const SECTION_ORDER = ["forces", "sectors_threads", "the_numbers", "winners_losers", "regional_angle"];
/** Share of body words (thesis + section paragraphs + change-view texts). The ticket gives no weights for Lane C;
 *  these follow the ticket's emphasis (forces first, winners and losers named) and are flagged in the addendum. */
export const SECTION_WEIGHT = {
  forces: [0.18, 0.34],
  sectors_threads: [0.1, 0.22],
  the_numbers: [0.1, 0.22],
  winners_losers: [0.13, 0.28],
  regional_angle: [0.05, 0.16],
};
export const PERSONAS = ["hyperscale_strategy", "institutional_investors", "energy_and_equipment_suppliers"];
export const REQUIRED_FIGURES = ["theater_map", "signal_velocity"];
export const ONE_OF = { types: ["capital_flows", "peers", "agreements_timeline"], min: 2 };
export const FORCES = { min: 3, max: 5 };
export const MAP_MIN = { sector: 2, thread: 2 };

export function profileChecks(spec, evidence, h) {
  return topicChecks(spec, evidence, h, {
    SECTION_ORDER, SECTION_WEIGHT, HEAVIEST: "forces", PERSONAS, REQUIRED_FIGURES, ONE_OF,
    ROW_DEF: { theater_map: "theater_map_row", capital_flows: "capital_flows_row", market_size: "market_size_row" },
    ROSTER: { winnerLoser: true, section: "winners_losers" },
    unitTexts: (s) => s.forces.map((f, i) => [`forces[${i}]`, `${f.metric} ${f.mechanism}`, f.cites]),
    proseParts: (s) => [
      ...s.forces.map((f, i) => [`forces[${i}]`, `${f.name} ${f.mechanism} ${f.metric} ${f.who_it_hurts} ${f.horizon}`]),
      ...s.figures.filter((f) => f.type === "theater_map").flatMap((f) => f.rows.map((r, j) => [`theater_map.rows[${j}].label`, `${r?.label ?? ""} ${r?.note ?? ""}`])),
    ],
    extra: theaterChecks,
  });
}

function theaterChecks(spec, evidence, h, { add, resolve, numbersIn, figs, sectionText, words, src, norm }) {
  // ----------------------------------------------------------------- length_range (base code, deep tier)
  const n = words(bodyText(spec));
  if (n < DEEP_WORDS.min || n > DEEP_WORDS.max) add("length_range", `body is ${n} words; deep needs ${DEEP_WORDS.min}–${DEEP_WORDS.max}`);

  // --------------------------------------------------------------------------------- forces_incomplete
  const fs = spec.forces;
  if (fs.length < FORCES.min || fs.length > FORCES.max) add("forces_incomplete", `${fs.length} forces; needs ${FORCES.min}–${FORCES.max}`);
  const ranks = fs.map((f) => f.rank).sort((a, b) => a - b);
  if (ranks.some((r, i) => r !== i + 1)) add("forces_incomplete", `force ranks are ${ranks.join(", ")}; needs 1 to ${fs.length}, each once (rank 1 = largest)`);
  const forcesText = norm(sectionText("forces"));
  fs.forEach((f, i) => {
    resolve(`forces[${i}]`, f.cites);
    numbersIn(`forces[${i}].metric`, f.metric, f.cites);
    numbersIn(`forces[${i}].mechanism`, f.mechanism, f.cites);
    if (!f.cites.length) add("forces_incomplete", `forces[${i}] (${f.name}) has no cites`);
    if (!h.extractNumbers(f.metric).length) add("forces_incomplete", `forces[${i}] (${f.name}) metric carries no number`);
    if (words(f.mechanism) < FORCE_MECHANISM_MIN_WORDS) add("forces_incomplete", `forces[${i}] (${f.name}) mechanism is ${words(f.mechanism)} words (min ${FORCE_MECHANISM_MIN_WORDS})`);
    if (!forcesText.includes(norm(f.name))) add("forces_incomplete", `forces[${i}] (${f.name}) is not named in the forces section`);
  });

  // ------------------------------------------------------------------------------- taxonomy_unresolved
  const forceNames = new Set(fs.map((f) => norm(f.name)));
  const stText = norm(sectionText("sectors_threads"));
  for (const [f, i] of figs("theater_map")) {
    const rows = f.rows.filter(Boolean);
    const ids = new Map();
    rows.forEach((r) => { if (ids.has(r.node_id)) add("taxonomy_unresolved", `figures[${i}] repeats node_id ${r.node_id}`); ids.set(r.node_id, r); });
    const roots = rows.filter((r) => r.node_type === "theater");
    if (roots.length !== 1) add("taxonomy_unresolved", `figures[${i}] has ${roots.length} theater nodes; needs exactly 1`);
    const root = roots[0];
    if (root && (root.parent_id !== null || root.label !== spec.subject.name)) add("taxonomy_unresolved", `figures[${i}] theater node must have parent_id null and label "${spec.subject.name}"`);
    const sectors = rows.filter((r) => r.node_type === "sector");
    const threads = rows.filter((r) => r.node_type === "thread");
    if (sectors.length < MAP_MIN.sector) add("taxonomy_unresolved", `figures[${i}] has ${sectors.length} Sectors; needs ${MAP_MIN.sector}`);
    if (threads.length < MAP_MIN.thread) add("taxonomy_unresolved", `figures[${i}] has ${threads.length} Threads; needs ${MAP_MIN.thread}`);
    sectors.forEach((r) => { if (!root || r.parent_id !== root.node_id) add("taxonomy_unresolved", `Sector ${r.label} does not hang from the theater node`); });
    threads.forEach((r) => { if (ids.get(r.parent_id)?.node_type !== "sector") add("taxonomy_unresolved", `Thread ${r.label} does not hang from a Sector`); });
    for (const r of [...sectors, ...threads]) {
      const s = src(r.source_ref);
      if (s && s.kind !== "database") add("taxonomy_unresolved", `${r.node_type} ${r.label} cites ${r.source_ref}, a ${s.kind} source; the taxonomy is a database source`);
      if (!norm(h.evidenceText(r.source_ref)).includes(norm(r.label))) add("taxonomy_unresolved", `${r.node_type} "${r.label}" is not in the taxonomy excerpt of ${r.source_ref}`);
      if (r.force && !forceNames.has(norm(r.force))) add("taxonomy_unresolved", `${r.node_type} ${r.label} carries force "${r.force}", which is not in forces[]`);
    }
    sectors.forEach((r) => { if (!stText.includes(norm(r.label))) add("taxonomy_unresolved", `Sector ${r.label} is not named in the sectors_threads section`); });
  }
}

/** How scripts/bl4/record-g1-profile.mjs finds the existing briefings row (it never creates one). Verified
 *  2026-12-03: the seven Theater rows are briefing_type 'theater', tier 'deep', with the Theme in theme_tags
 *  (briefings has no theme_id column), so the topic pack names the row by briefings.id. */
export const RECORD = {
  briefing_type: "theater",
  match_column: "id",
  key: (spec) => spec.subject.briefing_id,
};
