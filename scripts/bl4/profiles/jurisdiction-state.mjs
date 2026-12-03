// BL4-10 (FDY-581) — G1 addendum checks for the US state briefing profile ("jurisdiction-state").
// Loaded by scripts/bl4/validate-profile.mjs after the frozen validate-spec.mjs has run with
// docs/bl4/profiles/jurisdiction-state.schema.json. Rules, reasons and provenance:
// docs/bl4/profiles/g1-jurisdiction-addendum.md. Module contract: docs/bl4/profiles/README.md.

export const PROFILE = "jurisdiction-state";

/** Base G1 codes that do not apply to a state. Each carries its reason (repeated in the addendum). */
export const NOT_APPLICABLE = [
  { code: "unit_economics_missing", reason: "A state has no P&L, capex or return on capital; the profile pins unit_economics to null." },
  { code: "profit_pool_missing", reason: "Profit pools by supplier layer describe a company's market; a state brief has no profit_pool figure (the schema excludes the type)." },
  { code: "peers_ungrouped", reason: "The layered peers figure is a company figure; the profile schema excludes the type, so the rule can never fire. Listed for completeness." },
  { code: "persona_take_missing", reason: "The company personas (procurement, investors, vendors) are replaced by the state personas; profile_persona_missing checks them." },
  { code: "figures_short", match: "^no signal_velocity figure$", reason: "Signal velocity is optional for a state (ticket). Only that one message is dropped; the 4-figure minimum and the 3-row minimum still apply." },
];

export const ADDENDUM_CODES = [
  // Ticket addendum list (FDY-581 Lane B Step 1)
  "legislative_claim_unsourced", "official_unsourced", "momentum_tier_thin", "primary_source_missing",
  "jpas_unsourced", "watch_triggers_thin", "sub_jurisdiction_detail",
  // Beyond the addendum list (from the ticket's section, figure and cover text, Fable advice, JW invariants)
  "section_order", "section_weight", "profile_figures_missing", "momentum_call_missing", "profile_persona_missing",
  "subject_inconsistent", "jpas_weights_exposed", "neutrality_lint", "delegation_missing",
];

export const SECTION_ORDER = ["energy_posture", "water_posture", "historical_footprint", "legislative_momentum", "tax_incentives"];
/** Share of body words (thesis + section paragraphs + change-view texts). Ticket: energy ~25%, water ~15%,
 *  footprint ~15%, legislative ~30%, tax short. Bands are the ticket figure +/- about a third. */
export const SECTION_WEIGHT = {
  energy_posture: [0.18, 0.32],
  water_posture: [0.1, 0.2],
  historical_footprint: [0.1, 0.2],
  legislative_momentum: [0.24, 0.36],
  tax_incentives: [0.01, 0.1],
};
export const PERSONAS = ["site_selection_developers", "utility_infrastructure_investors", "state_local_policymakers"];
export const PERSONA_MIN_WORDS = 25;
export const REQUIRED_FIGURES = ["energy_posture", "water_stress", "footprint_timeline", "momentum_matrix", "jpas_profile"];
const ROW_DEF = {
  energy_posture: "energy_posture_row",
  water_stress: "water_stress_row",
  footprint_timeline: "footprint_timeline_row",
  momentum_matrix: "momentum_matrix_row",
  jpas_profile: "jpas_profile_row",
};
export const TIERS = ["local", "state", "federal"];
export const MOMENTUM_EVENTS_MIN = 2;
export const CALL_BECAUSE_MIN_WORDS = 12;
export const WATCH_TRIGGERS_MIN = 3;
export const WATCH_TRIGGER_KINDS = ["session", "docket", "hearing", "sunset", "vote", "filing_deadline", "election"];
export const LEGISLATIVE_KINDS = ["statute", "bill", "roll_call", "docket", "regulatory_order", "utility_filing", "official_statement", "local_record"];
export const PRIMARY_ENERGY_WATER_KINDS = ["utility_filing", "rto_report", "agency", "docket", "regulatory_order"];
export const LOCALITIES_MAX = 6;

/** A legislative, tariff, docket or vote claim (ticket: statute, bill, docket, utility filing, roll call,
 *  official statement). Matching text must cite a VRF source of a LEGISLATIVE_KINDS kind. */
export const CLAIM_RE =
  /\b(?:[HS]\.?\s?[BRJ]\.?|A\.?\s?B\.?|HJR|SJR)\s?\d{1,5}\b|\b(?:House|Senate|Assembly)\s+(?:Bill|Joint Resolution)\b|\bbills?\b|\bstatutes?\b|\bCode\s+of\b|§\s?\d|\bdockets?\b|\bCase\s+No\b|\btariffs?\b|\brate\s+(?:case|schedule|class)s?\b|\broll[- ]call\b|\bvot(?:e|es|ed|ing)\b|\bveto(?:ed|es)?\b|\bordinances?\b|\brezon(?:e|ed|ing|ings)\b|\bmoratori(?:um|ums|a)\b|\bspecial[- ]use permits?\b|\bsigned into law\b|\bexecutive order\b/i;

/** A titled official in prose ("Governor Jane Example", "Sen. Example"); the name must be in spec.officials. */
export const TITLE_RE =
  /\b(?:Lieutenant Governor|Lt\. Gov\.|Governor|Gov\.|U\.S\. Senator|Senator|Sen\.|U\.S\. Representative|Representative|Rep\.|Congressman|Congresswoman|Congressmember|Delegate|Del\.|Assemblymember|Assemblyman|Assemblywoman|Speaker|Mayor|Attorney General|Commissioner)\s+((?:[A-Z][\p{L}'’.-]*\s?){1,4})/gu;

/** Neutrality lint (Fable advice): party-valence and loaded words never describe officials, voters or groups. */
export const BANNED_RE =
  /\b(?:radical|extremists?|common[- ]sense|NIMBYs?|anti-growth|job[- ]killing|far[- ](?:left|right)|left-wing|right-wing|socialists?|woke|MAGA|reckless|disastrous|heroic|shameful|corrupt|cron(?:y|yism)|rubber[- ]stamp|power grab|war on)\b/i;

const WEIGHT_COLUMNS_RE = /jpas_breakdown|jpas_quality_breakdown|quality_tier_weight|quality_attribute_weight|\btier_weight\b|\battribute_weight\b/i;
const SQL_RE = /\bselect\b[\s\S]+\bfrom\b/i;
const JPAS_SOURCE_RE = /v_jw_brief_tier_readings|\bjurisdictions\b/i;
const LOCALITY_RE = /\b((?:[A-Z][\p{L}'’.-]+\s){1,3})(?:County|Parish|Borough|Township)\b|\b(?:City|Town|Village) of ((?:[A-Z][\p{L}'’.-]+\s?){1,3})/gu;
const SUB_TABLE_RE = /\b(?:count(?:y|ies)|cit(?:y|ies)|parcels?|municipal\w*|townships?)\b[^.]{0,40}\b(?:rank\w*|scores?|league|table)\b/i;
const PIPE_TABLE_RE = /\|[^|\n]*\|[^|\n]*\|/;

const words = (h, t) => h.wordCount(t);

export function profileChecks(spec, evidence, h) {
  const out = [];
  const add = (code, detail) => out.push({ code, detail });
  const asOf = spec.as_of;
  const src = (id) => h.sources.get(id);
  const isVrfOf = (id, kinds) => { const s = src(id); return !!s && s.tier === "VRF" && kinds.includes(s.kind); };
  const figs = (type) => spec.figures.map((f, i) => [f, i]).filter(([f]) => f.type === type);
  const momentumRows = figs("momentum_matrix").flatMap(([f, i]) => f.rows.map((r, j) => [r, i, j]));

  // ------------------------------------------------------------------- subject_inconsistent (addition)
  const subj = spec.subject;
  if (subj.key !== `US-${subj.code}`) add("subject_inconsistent", `subject.key ${subj.key} is not "US-" + subject.code ${subj.code}`);
  if (!String(spec.title).includes(subj.name)) add("subject_inconsistent", `title does not name the state (${subj.name})`);
  if (spec.cover_mark && spec.cover_mark.primary !== subj.name) add("subject_inconsistent", `cover_mark.primary "${spec.cover_mark.primary}" is not subject.name`);
  if (spec.cover_mark && spec.cover_mark.secondary !== subj.code) add("subject_inconsistent", `cover_mark.secondary "${spec.cover_mark.secondary}" is not subject.code`);

  // ------------------------------------------------------------------------ section_order (addition)
  const keys = spec.sections.map((s) => s.key);
  const collapsed = keys.filter((k, i) => i === 0 || k !== keys[i - 1]);
  if (collapsed.join(",") !== SECTION_ORDER.join(",")) {
    add("section_order", `sections run ${collapsed.join(" > ")}; needs ${SECTION_ORDER.join(" > ")}`);
  }
  spec.sections.forEach((s, i) => {
    if (i > 0 && s.key === spec.sections[i - 1].key && String(s.kicker ?? "") !== "") {
      add("section_order", `sections[${i}] repeats ${s.key} but has a kicker; a continuation has an empty kicker`);
    }
  });

  // ----------------------------------------------------------------------- section_weight (addition)
  const secWords = {};
  for (const s of spec.sections) secWords[s.key] = (secWords[s.key] ?? 0) + s.paragraphs.reduce((a, p) => a + words(h, p.text), 0);
  const denom = words(h, spec.thesis) + Object.values(secWords).reduce((a, b) => a + b, 0) + spec.change_view.reduce((a, c) => a + words(h, c.text), 0);
  if (denom > 0) {
    for (const [k, [lo, hi]] of Object.entries(SECTION_WEIGHT)) {
      const share = (secWords[k] ?? 0) / denom;
      if (share < lo || share > hi) add("section_weight", `${k} is ${(share * 100).toFixed(1)}% of body words; needs ${lo * 100}–${hi * 100}%`);
    }
    const e = secWords.energy_posture ?? 0;
    if (e <= (secWords.water_posture ?? 0) || e <= (secWords.historical_footprint ?? 0)) {
      add("section_weight", "energy_posture must be longer than water_posture and historical_footprint (the heaviest posture section)");
    }
  }

  // ---------------------------------------------------------------- profile_figures_missing (addition)
  for (const t of REQUIRED_FIGURES) if (!figs(t).length) add("profile_figures_missing", `no ${t} figure`);
  for (const [type, def] of Object.entries(ROW_DEF)) {
    for (const [f, i] of figs(type)) {
      f.rows.forEach((r, j) => {
        const e = h.rowErrors(def, r);
        if (e.length) add("profile_figures_missing", `figures[${i}].rows[${j}]: ${e.slice(0, 3).join("; ")}`);
        if (r && typeof r.source_ref === "string" && !f.cites.includes(r.source_ref)) {
          add("profile_figures_missing", `figures[${i}].rows[${j}] source_ref ${r.source_ref} is not in the figure's cites`);
        }
      });
      if (type === "energy_posture") {
        const mix = f.rows.filter((r) => r?.group === "generation_mix");
        if (mix.length < 2) add("profile_figures_missing", `figures[${i}] has ${mix.length} generation_mix rows; needs 2`);
        if (!f.rows.some((r) => r?.group === "queue")) add("profile_figures_missing", `figures[${i}] has no queue row`);
        const sum = mix.reduce((a, r) => a + (typeof r.value === "number" ? r.value : 0), 0);
        if (sum > 100.5) add("profile_figures_missing", `figures[${i}] generation_mix shares sum to ${sum}%`);
      }
      if (type === "footprint_timeline") {
        const bases = new Set(f.rows.map((r) => r?.basis));
        if (bases.size > 1) add("profile_figures_missing", `figures[${i}] mixes MW bases (${[...bases].join(", ")})`);
        const periods = f.rows.map((r) => r?.period);
        if (periods.some((p, k) => k > 0 && !(p > periods[k - 1]))) add("profile_figures_missing", `figures[${i}] periods are not strictly ascending`);
      }
      if (type === "jpas_profile") {
        f.rows.forEach((r, j) => {
          if (typeof r?.score === "number" && (r.score < 0 || r.score > 100)) add("profile_figures_missing", `figures[${i}].rows[${j}] score ${r.score} is outside 0–100`);
        });
      }
    }
  }

  // ------------------------------------------------------------------------- momentum_tier_thin
  for (const t of TIERS) {
    const n = momentumRows.filter(([r]) => r?.tier === t && /^\d{4}-\d{2}-\d{2}$/.test(r.date ?? "") && r.date <= asOf).length;
    if (n < MOMENTUM_EVENTS_MIN) add("momentum_tier_thin", `${t} tier has ${n} dated events on or before ${asOf}; needs ${MOMENTUM_EVENTS_MIN}`);
  }

  // ------------------------------------------------------------------ momentum_call_missing (addition)
  for (const t of TIERS) {
    const c = spec.momentum_call[t];
    const n = words(h, c.because);
    if (n < CALL_BECAUSE_MIN_WORDS) add("momentum_call_missing", `momentum_call.${t}.because is ${n} words (min ${CALL_BECAUSE_MIN_WORDS})`);
    if (!c.cites.length) add("momentum_call_missing", `momentum_call.${t} has no cites`);
    const eff = new Set(momentumRows.filter(([r]) => r?.tier === t).map(([r]) => r.effect));
    const ok = c.call === "mixed" ? eff.has("mixed") || (eff.has("tailwind") && eff.has("headwind")) : eff.has(c.call);
    if (!ok) add("momentum_call_missing", `momentum_call.${t} is ${c.call} but no ${t} event in the momentum matrix supports it (effects: ${[...eff].join(", ") || "none"})`);
  }

  // ------------------------------------------- cite_missing / number_mismatch extended to profile-only fields
  const resolve = (where, cites) => { for (const c of cites) if (!h.sources.has(c)) add("cite_missing", `${where} cites ${c}, which is not in sources`); };
  TIERS.forEach((t) => resolve(`momentum_call.${t}`, spec.momentum_call[t].cites));
  spec.officials.forEach((o, i) => resolve(`officials[${i}]`, o.cites));
  for (const t of TIERS) {
    const c = spec.momentum_call[t];
    if (!c.cites.length) continue;
    const allowed = new Set(c.cites.flatMap((id) => [...h.numberKeys(h.evidenceText(id))]));
    const derived = new Set(spec.derived.flatMap((d) => [...h.numberKeys(d.value)]));
    for (const n of h.extractNumbers(c.because)) {
      if (!allowed.has(n.key) && !derived.has(n.key)) add("number_mismatch", `momentum_call.${t}.because: ${n.raw} is not in ${c.cites.join(",")} or derived`);
    }
  }

  // -------------------------------------------------------------------- legislative_claim_unsourced
  const claimTexts = [
    ...spec.tiles.map((t, i) => [`tiles[${i}]`, `${t.value} ${t.label}`, t.cites]),
    ...spec.sections.flatMap((s, i) => s.paragraphs.map((p, j) => [`sections[${i}].paragraphs[${j}]`, p.text, p.cites])),
    ...TIERS.map((t) => [`momentum_call.${t}`, spec.momentum_call[t].because, spec.momentum_call[t].cites]),
    ...spec.watch.map((w, i) => [`watch[${i}]`, w.trigger, w.cites]),
  ];
  for (const [where, text, cites] of claimTexts) {
    const m = String(text ?? "").match(CLAIM_RE);
    if (m && !cites.some((c) => isVrfOf(c, LEGISLATIVE_KINDS))) {
      add("legislative_claim_unsourced", `${where} makes a legislative, tariff, docket or vote claim ("${m[0]}") without a VRF ${LEGISLATIVE_KINDS.join("/")} source`);
    }
  }
  for (const [r, i, j] of momentumRows) {
    if (r?.source_ref && !isVrfOf(r.source_ref, LEGISLATIVE_KINDS)) {
      add("legislative_claim_unsourced", `figures[${i}].rows[${j}] (${r.tier}, ${r.date}) cites ${r.source_ref}, which is not a VRF ${LEGISLATIVE_KINDS.join("/")} source`);
    }
  }

  // ------------------------------------------------------------------------- official_unsourced
  spec.officials.forEach((o, i) => {
    if (!String(o.office).trim()) add("official_unsourced", `officials[${i}] (${o.name}) has no office`);
    if (o.as_of > asOf) add("official_unsourced", `officials[${i}] (${o.name}) as_of ${o.as_of} is after ${asOf}`);
    if (!o.cites.length) add("official_unsourced", `officials[${i}] (${o.name}) has no dated source`);
    for (const c of o.cites) { const s = src(c); if (s && s.date > asOf) add("official_unsourced", `officials[${i}] source ${c} is dated after ${asOf}`); }
  });
  const lastNames = spec.officials.map((o) => lastToken(o.name)).filter(Boolean);
  const proseParts = [
    ["thesis", spec.thesis],
    ["punchline", spec.punchline],
    ...spec.sections.flatMap((s, i) => s.paragraphs.map((p, j) => [`sections[${i}].paragraphs[${j}]`, p.text])),
    ["take", `${spec.take.position} ${spec.take.basis}`],
    ...spec.take.personas.map((p, i) => [`take.personas[${i}]`, p.implication]),
    ...spec.change_view.map((c, i) => [`change_view[${i}]`, c.text]),
    ...TIERS.map((t) => [`momentum_call.${t}`, spec.momentum_call[t].because]),
    ...spec.watch.map((w, i) => [`watch[${i}]`, w.trigger]),
    ...momentumRows.map(([r, i, j]) => [`figures[${i}].rows[${j}]`, `${r?.event ?? ""} ${r?.actor ?? ""}`]),
  ];
  for (const [where, text] of proseParts) {
    for (const m of String(text ?? "").matchAll(TITLE_RE)) {
      const toks = m[1].trim().split(/\s+/).map(cleanToken).filter(Boolean);
      if (!toks.some((t) => lastNames.includes(t))) add("official_unsourced", `${where} names "${m[0].trim()}", who is not in officials (office + dated source)`);
    }
  }

  // ------------------------------------------------------------------------ delegation_missing (addition)
  const role = (o, r, re) => o.role === r || (!o.role && re.test(o.office));
  const govs = spec.officials.filter((o) => role(o, "governor", /^(?!.*Lieutenant)(?!.*Lt\.).*\bGovernor\b/i)).length;
  const sens = spec.officials.filter((o) => role(o, "us_senator", /\b(?:U\.?S\.?|United States) Senator\b/i)).length;
  const reps = spec.officials.filter((o) => role(o, "us_representative", /\b(?:U\.?S\.?|United States) Representative\b|\bMember of Congress\b/i)).length;
  if (govs < 1) add("delegation_missing", "officials has no governor");
  if (sens < 2) add("delegation_missing", `officials has ${sens} US senators; needs both`);
  if (reps < 1) add("delegation_missing", "officials has no US House member (the member whose district holds a major campus)");

  // ---------------------------------------------------------------------------- primary_source_missing
  for (const k of ["energy_posture", "water_posture"]) {
    const cites = new Set(spec.sections.filter((s) => s.key === k).flatMap((s) => s.paragraphs.flatMap((p) => p.cites)));
    if (![...cites].some((c) => isVrfOf(c, PRIMARY_ENERGY_WATER_KINDS))) {
      add("primary_source_missing", `${k} cites no VRF ${PRIMARY_ENERGY_WATER_KINDS.join("/")} source`);
    }
  }

  // ------------------------------------------------------------------------------------ jpas_unsourced
  const sqlDerived = spec.derived.filter((d) => SQL_RE.test(d.formula) && JPAS_SOURCE_RE.test(d.formula));
  for (const [f, i] of figs("jpas_profile")) {
    if (!sqlDerived.length) { add("jpas_unsourced", `figures[${i}]: no derived entry carries the SQL query (select … from v_jw_brief_tier_readings / jurisdictions)`); continue; }
    const have = new Set();
    for (const d of sqlDerived) {
      for (const inp of d.inputs) {
        const s = src(inp.source);
        if (!f.cites.includes(inp.source)) add("jpas_unsourced", `derived SQL input ${inp.source} is not a cite of figures[${i}]`);
        if (s && s.kind !== "database") add("jpas_unsourced", `derived SQL input ${inp.source} is a ${s.kind} source, not database`);
        for (const k of h.numberKeys(inp.value)) have.add(k);
      }
    }
    f.rows.forEach((r, j) => {
      for (const field of ["score", "state_median"]) {
        if (typeof r?.[field] !== "number") continue;
        const k = [...h.numberKeys(String(r[field]))][0];
        if (!have.has(k)) add("jpas_unsourced", `figures[${i}].rows[${j}] ${field} ${r[field]} is not among the SQL query's derived inputs`);
      }
    });
  }

  // ------------------------------------------------------------------------ jpas_weights_exposed (addition)
  for (const [i, d] of spec.derived.entries()) if (WEIGHT_COLUMNS_RE.test(d.formula)) add("jpas_weights_exposed", `derived[${i}] reads a weight-bearing column (${d.formula.match(WEIGHT_COLUMNS_RE)[0]})`);
  for (const [f, i] of figs("jpas_profile")) {
    const txt = [f.title, f.caption, f.method ?? "", ...f.rows.map((r) => r?.tier_label ?? "")].join(" ");
    if (/\bweight(?:s|ed|ing)?\b/i.test(txt) || WEIGHT_COLUMNS_RE.test(txt)) add("jpas_weights_exposed", `figures[${i}] mentions tier weights; JPAS rows show tier labels and 0–100 scores only`);
  }
  for (const [where, text] of proseParts) if (WEIGHT_COLUMNS_RE.test(String(text ?? ""))) add("jpas_weights_exposed", `${where} names a weight-bearing column`);

  // ------------------------------------------------------------------------------ watch_triggers_thin
  const triggers = spec.watch.filter((w) => w.date && w.date > asOf && w.estimated === false && WATCH_TRIGGER_KINDS.includes(w.kind)).length;
  if (triggers < WATCH_TRIGGERS_MIN) {
    add("watch_triggers_thin", `${triggers} firm-dated ${WATCH_TRIGGER_KINDS.join("/")} triggers after ${asOf}; needs ${WATCH_TRIGGERS_MIN}`);
  }

  // --------------------------------------------------------------------------- sub_jurisdiction_detail
  const allText = [
    ...proseParts,
    ...spec.sections.flatMap((s, i) => [[`sections[${i}].heading`, s.heading], [`sections[${i}].kicker`, s.kicker]]),
    ...spec.tiles.map((t, i) => [`tiles[${i}]`, `${t.value} ${t.label}`]),
    ...spec.figures.flatMap((f, i) => [[`figures[${i}].title`, f.title], [`figures[${i}].caption`, f.caption]]),
  ];
  for (const [where, text] of allText) {
    const t = String(text ?? "");
    if (PIPE_TABLE_RE.test(t)) add("sub_jurisdiction_detail", `${where} contains a table`);
    if (/^(?:sections\[\d+\]\.(?:heading|kicker)|figures\[\d+\]\.(?:title|caption))$/.test(where) && SUB_TABLE_RE.test(t)) {
      add("sub_jurisdiction_detail", `${where} reads as a county/city ranking or table ("${t.match(SUB_TABLE_RE)[0]}")`);
    }
    const locs = new Set([...t.matchAll(LOCALITY_RE)].map((m) => (m[1] ?? m[2]).trim()));
    if (locs.size >= LOCALITIES_MAX) add("sub_jurisdiction_detail", `${where} names ${locs.size} localities; cite the leading examples only (max ${LOCALITIES_MAX - 1})`);
  }
  for (const [f, i] of figs("momentum_matrix")) {
    const locs = new Set(f.rows.map((r) => r?.locality).filter(Boolean));
    if (locs.size > LOCALITIES_MAX) add("sub_jurisdiction_detail", `figures[${i}] names ${locs.size} localities; max ${LOCALITIES_MAX}`);
  }

  // ------------------------------------------------------------------------ profile_persona_missing
  const ps = spec.take.personas;
  const names = new Set(ps.map((p) => p.persona));
  if (ps.length !== 3 || names.size !== 3 || !PERSONAS.every((n) => names.has(n))) {
    add("profile_persona_missing", `take.personas has ${ps.length} entries (${[...names].join(", ") || "none"}); needs one each of ${PERSONAS.join(", ")}`);
  }
  ps.forEach((p, i) => {
    const n = words(h, p.implication);
    if (n < PERSONA_MIN_WORDS) add("profile_persona_missing", `take.personas[${i}] implication is ${n} words (min ${PERSONA_MIN_WORDS})`);
  });

  // ---------------------------------------------------------------------------- neutrality_lint (addition)
  const lintParts = [
    ["title", spec.title], ["subtitle", spec.subtitle],
    ...allText,
    ...spec.officials.map((o, i) => [`officials[${i}].office`, o.office]),
  ];
  for (const [where, text] of lintParts) {
    const m = String(text ?? "").match(BANNED_RE);
    if (m) add("neutrality_lint", `${where} uses "${m[0]}"; describe positions and votes neutrally`);
  }

  return out;
}

function cleanToken(t) {
  return String(t).replace(/['’]s$/, "").replace(/[.,;:!?)]+$/, "");
}
function lastToken(name) {
  const toks = String(name ?? "").trim().split(/\s+/).map(cleanToken).filter((t) => t && !/^(?:Jr|Sr|II|III|IV)\.?$/.test(t));
  return toks[toks.length - 1] ?? null;
}

/** How scripts/bl4/record-g1-profile.mjs finds this profile's existing briefings row (it never creates one).
 *  Verified 2026-12-03: every US state has exactly one row, briefing_type 'jurisdiction', tier 'standard',
 *  status 'planned', jurisdiction_id 'US-' + USPS code (e.g. 'US-VA'). */
export const RECORD = {
  briefing_type: "jurisdiction",
  match_column: "jurisdiction_id",
  key: (spec) => spec.subject.key,
};
