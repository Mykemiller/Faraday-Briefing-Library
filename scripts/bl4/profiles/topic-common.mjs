// BL4-10 (FDY-581) Lane C — shared G1 addendum checks for the two topic profiles: "topic-theater" (Theme level,
// deep tier) and "topic-sector" (Domain level, standard tier). Not a profile itself (there is no
// topic-common.schema.json, so validate-profile refuses it as a profile name). Each profile module passes its
// config to topicChecks(). Rules, reasons and provenance: docs/bl4/profiles/g1-topic-addendum.md.

/** Base G1 codes that do not apply to a topic briefing. Shared by both topic profiles. */
export const TOPIC_NOT_APPLICABLE = [
  { code: "unit_economics_missing", reason: "A topic brief covers many companies, so there is no single P&L, capex or return on capital. The profile pins unit_economics to null." },
  { code: "profit_pool_missing", reason: "The profit pool by optical supplier layer is a company figure. The topic schemas exclude the type, so only its presence rule could fire; market_size and capital_flows replace it." },
  { code: "persona_take_missing", reason: "The company personas (procurement, investors, vendors) are replaced by the topic personas, which profile_persona_missing checks." },
];

/** Codes every topic profile can emit (the profile adds its own). */
export const TOPIC_CODES = [
  "section_order", "section_weight", "profile_figures_missing", "profile_persona_missing", "subject_inconsistent",
  "company_unsourced", "company_roster", "momentum_call_missing", "market_size_unsourced", "capital_flow_unsourced",
  "unit_claim_unsourced", "public_vocabulary", "neutrality_lint",
];

export const PERSONA_MIN_WORDS = 25;
export const CALL_BECAUSE_MIN_WORDS = 12;
export const FORCE_MECHANISM_MIN_WORDS = 8;
/** signal_velocity trend: ratio of the later half's mean weighted count to the earlier half's. */
export const TREND = { accelerating_min: 1.1, decelerating_max: 0.9, steady: [0.8, 1.25] };
export const CAGR_TOLERANCE_PTS = 1.0;

/** Market-size prose: needs a VRF cite or an explicit estimate label. */
export const MARKET_RE = /\b(?:market size|total addressable|TAM|SAM|CAGR|compound annual|market (?:is |was |will be )?(?:worth|valued)|(?:billion|bn)[- ]dollar market|market of \$)\b/i;
export const EST_RE = /\best\.|\bestimat\w*|\bforecast\w*|\bprojected\b/i;
/** Technical and capacity figures glued to or spaced from their unit; the base extractor skips "800V" and "3GW". */
export const UNIT_RE = /(?<![A-Za-z0-9_.,])(\d{1,3}(?:,\d{3})+|\d+)(?:\.(\d+))?\s?(kV|VDC|VAC|V|kW|MW|GW|TW|kWh|MWh|GWh|TWh|Gbps|Tbps)(?![A-Za-z0-9_])/g;
/** Retired shelf label (BL3-02) and taxonomy codes (Theme tags, Domain and sub-domain codes). */
export const RETIRED_RE = /key[ _-]?players?/i;
export const TAXONOMY_CODE_RE = /\b(?:D\d{1,2}(?:\.\d{1,2})?|T-\d{3}|TH-\d+)\b/;
/** Neutrality lint for topics: promotional and advice language, plus the party-valence words of the state lint. */
export const TOPIC_BANNED_RE =
  /\b(?:game[- ]chang(?:er|ers|ing)|revolutionary|unstoppable|guaranteed|no[- ]brainer|can'?t[- ]miss|sure[- ]thing|skyrocket(?:s|ing|ed)?|to the moon|must[- ]own|strong buy|buy rating|sell rating|price target|outperform rating|once[- ]in[- ]a[- ]generation|explosive growth|massive opportunity|extremists?|common[- ]sense|NIMBYs?|anti-growth|job[- ]killing|far[- ](?:left|right)|left-wing|right-wing|woke|MAGA|reckless|disastrous|heroic|shameful|corrupt|cron(?:y|yism))\b/i;

const norm = (s) => String(s ?? "").trim().toLowerCase().replace(/\s+/g, " ");
const unitKey = (int, dec, unit) => `${String(Number(`${int.replace(/,/g, "")}${dec ? `.${dec}` : ""}`))}${unit}`;
export function unitTokens(text) {
  return [...String(text ?? "").matchAll(UNIT_RE)].map((m) => ({ raw: m[0].trim(), key: unitKey(m[1], m[2], m[3]) }));
}

/** The base G1 body (validate-spec bodyText is not exported): thesis, section paragraphs, Take position and basis,
 *  persona implications, unit economics verdict, change-view texts. */
export function bodyText(spec) {
  const parts = [spec.thesis];
  for (const s of spec.sections ?? []) for (const p of s.paragraphs ?? []) parts.push(p.text);
  parts.push(spec.take?.position, spec.take?.basis);
  for (const p of spec.take?.personas ?? []) parts.push(p.implication);
  parts.push(spec.unit_economics?.verdict);
  for (const c of spec.change_view ?? []) parts.push(c.text);
  return parts.filter(Boolean).join(" ");
}

/**
 * cfg = {
 *   SECTION_ORDER, SECTION_WEIGHT {key: [lo, hi]}, HEAVIEST (key that must be the longest section),
 *   PERSONAS, REQUIRED_FIGURES, ONE_OF {types, min}, ROW_DEF {type: def},
 *   ROSTER {min, max, minStances, winnerLoser, section}, unitTexts(spec), proseParts(spec) -> [[where, text(, cites)]],
 *   extra(spec, evidence, h, ctx): profile-only rules; ctx.add(code, detail) appends a blocker
 * }
 */
export function topicChecks(spec, evidence, h, cfg) {
  const out = [];
  const add = (code, detail) => out.push({ code, detail });
  const src = (id) => h.sources.get(id);
  const isVrf = (id) => src(id)?.tier === "VRF";
  const figs = (type) => spec.figures.map((f, i) => [f, i]).filter(([f]) => f.type === type);
  const derivedKeys = new Set(spec.derived.flatMap((d) => [...h.numberKeys(d.value)]));
  const sectionText = (k) => spec.sections.filter((s) => s.key === k).flatMap((s) => s.paragraphs.map((p) => p.text)).join(" ");
  const words = (t) => h.wordCount(t);

  // Numbers and cites in profile-only fields (base G1 cannot see them).
  const resolve = (where, cites) => { for (const c of cites ?? []) if (!h.sources.has(c)) add("cite_missing", `${where} cites ${c}, which is not in sources`); };
  const numbersIn = (where, text, cites) => {
    if (!cites?.length) return;
    const allowed = new Set(cites.flatMap((id) => [...h.numberKeys(h.evidenceText(id))]));
    for (const n of h.extractNumbers(text)) if (!allowed.has(n.key) && !derivedKeys.has(n.key)) add("number_mismatch", `${where}: ${n.raw} is not in ${cites.join(",")} or derived`);
  };
  const rowNumberIn = (row, fields) => {
    const allowed = h.numberKeys(h.evidenceText(row?.source_ref));
    return fields.filter((k) => typeof row?.[k] === "number").filter((k) => {
      const key = [...h.numberKeys(String(row[k]))][0];
      return key !== undefined && !allowed.has(key) && !derivedKeys.has(key);
    });
  };

  // ------------------------------------------------------------------------------- subject_inconsistent
  const subj = spec.subject;
  if (!String(spec.title).includes(subj.name)) add("subject_inconsistent", `title does not name the ${subj.type} (${subj.name})`);
  if (spec.cover_mark && spec.cover_mark.primary !== subj.name) add("subject_inconsistent", `cover_mark.primary "${spec.cover_mark.primary}" is not subject.name`);

  // ------------------------------------------------------------------------------------- section_order
  const keys = spec.sections.map((s) => s.key);
  const collapsed = keys.filter((k, i) => i === 0 || k !== keys[i - 1]);
  if (collapsed.join(",") !== cfg.SECTION_ORDER.join(",")) add("section_order", `sections run ${collapsed.join(" > ")}; needs ${cfg.SECTION_ORDER.join(" > ")}`);
  spec.sections.forEach((s, i) => {
    if (i > 0 && s.key === spec.sections[i - 1].key && String(s.kicker ?? "") !== "") add("section_order", `sections[${i}] repeats ${s.key} but has a kicker; a continuation has an empty kicker`);
  });

  // ------------------------------------------------------------------------------------ section_weight
  const secWords = {};
  for (const s of spec.sections) secWords[s.key] = (secWords[s.key] ?? 0) + s.paragraphs.reduce((a, p) => a + words(p.text), 0);
  const denom = words(spec.thesis) + Object.values(secWords).reduce((a, b) => a + b, 0) + spec.change_view.reduce((a, c) => a + words(c.text), 0);
  if (denom > 0) {
    for (const [k, [lo, hi]] of Object.entries(cfg.SECTION_WEIGHT)) {
      const share = (secWords[k] ?? 0) / denom;
      if (share < lo || share > hi) add("section_weight", `${k} is ${(share * 100).toFixed(1)}% of body words; needs ${Math.round(lo * 100)}–${Math.round(hi * 100)}%`);
    }
    if (cfg.HEAVIEST) {
      const top = secWords[cfg.HEAVIEST] ?? 0;
      const rival = Object.entries(secWords).find(([k, n]) => k !== cfg.HEAVIEST && n >= top);
      if (rival) add("section_weight", `${cfg.HEAVIEST} must be the longest section; ${rival[0]} is as long or longer`);
    }
  }

  // --------------------------------------------------------------------------- profile_figures_missing
  for (const t of cfg.REQUIRED_FIGURES) if (!figs(t).length) add("profile_figures_missing", `no ${t} figure`);
  if (cfg.ONE_OF) {
    const have = cfg.ONE_OF.types.filter((t) => figs(t).length);
    if (have.length < cfg.ONE_OF.min) add("profile_figures_missing", `has ${have.length} of ${cfg.ONE_OF.types.join("/")} (${have.join(", ") || "none"}); needs ${cfg.ONE_OF.min}`);
  }
  for (const [type, def] of Object.entries(cfg.ROW_DEF)) {
    for (const [f, i] of figs(type)) {
      f.rows.forEach((r, j) => {
        const e = h.rowErrors(def, r);
        if (e.length) add("profile_figures_missing", `figures[${i}].rows[${j}]: ${e.slice(0, 3).join("; ")}`);
        if (r && typeof r.source_ref === "string" && !f.cites.includes(r.source_ref)) add("profile_figures_missing", `figures[${i}].rows[${j}] source_ref ${r.source_ref} is not in the figure's cites`);
        if (type === "market_size" && typeof r?.value_usd_bn === "number") {
          if (typeof r.value_low === "number" && r.value_low > r.value_usd_bn) add("profile_figures_missing", `figures[${i}].rows[${j}] value_low is above value_usd_bn`);
          if (typeof r.value_high === "number" && r.value_high < r.value_usd_bn) add("profile_figures_missing", `figures[${i}].rows[${j}] value_high is below value_usd_bn`);
        }
      });
    }
  }

  // --------------------------------------------------------------------------- profile_persona_missing
  const ps = spec.take.personas;
  const pnames = new Set(ps.map((p) => p.persona));
  if (ps.length !== 3 || pnames.size !== 3 || !cfg.PERSONAS.every((n) => pnames.has(n))) {
    add("profile_persona_missing", `take.personas has ${ps.length} entries (${[...pnames].join(", ") || "none"}); needs one each of ${cfg.PERSONAS.join(", ")}`);
  }
  ps.forEach((p, i) => {
    const n = words(p.implication);
    if (n < PERSONA_MIN_WORDS) add("profile_persona_missing", `take.personas[${i}] implication is ${n} words (min ${PERSONA_MIN_WORDS})`);
  });

  // ------------------------------------------------------------------------------- company_unsourced
  const roster = spec.companies;
  const names = new Map(roster.map((c) => [norm(c.name), c]));
  roster.forEach((c, i) => {
    if (!c.cites.length) add("company_unsourced", `companies[${i}] (${c.name}) has no cites; every named company carries a source citation`);
    resolve(`companies[${i}]`, c.cites);
    numbersIn(`companies[${i}].mechanism`, c.mechanism, c.cites);
  });
  const figureNames = [
    ...figs("peers").flatMap(([f, i]) => f.rows.map((r, j) => [`figures[${i}].rows[${j}].company`, r?.company])),
    ...figs("agreements_timeline").flatMap(([f, i]) => f.rows.map((r, j) => [`figures[${i}].rows[${j}].who`, r?.who])),
    ...figs("theater_map").flatMap(([f, i]) => f.rows.flatMap((r, j) => (r?.companies ?? []).map((n) => [`figures[${i}].rows[${j}].companies`, n]))),
  ];
  for (const [where, n] of figureNames) if (n && !names.has(norm(n))) add("company_unsourced", `${where} names "${n}", which is not in companies[] (role, stance, cited mechanism)`);

  // ---------------------------------------------------------------------------------- company_roster
  const R = cfg.ROSTER;
  if (names.size !== roster.length) add("company_roster", "companies[] names a company twice");
  if (R.min != null && roster.length < R.min) add("company_roster", `${roster.length} companies; needs ${R.min}–${R.max}`);
  if (R.max != null && roster.length > R.max) add("company_roster", `${roster.length} companies; needs ${R.min}–${R.max}`);
  const stances = new Set(roster.map((c) => c.stance));
  if (R.minStances && stances.size < R.minStances) add("company_roster", `companies[] uses ${stances.size} stance(s); needs ${R.minStances}`);
  if (R.winnerLoser) {
    if (!stances.has("winner")) add("company_roster", "companies[] has no winner");
    if (!stances.has("loser")) add("company_roster", "companies[] has no loser");
  }
  if (R.section) {
    const txt = norm(sectionText(R.section));
    roster.forEach((c, i) => { if (!txt.includes(norm(c.name))) add("company_roster", `companies[${i}] (${c.name}) is not named in the ${R.section} section`); });
  }

  // ---------------------------------------------------------------------------- momentum_call_missing
  const mc = spec.momentum_call;
  resolve("momentum_call", mc.cites);
  numbersIn("momentum_call.because", mc.because, mc.cites);
  const bw = words(mc.because);
  if (bw < CALL_BECAUSE_MIN_WORDS) add("momentum_call_missing", `momentum_call.because is ${bw} words (min ${CALL_BECAUSE_MIN_WORDS})`);
  if (!mc.cites.length) add("momentum_call_missing", "momentum_call has no cites");
  const vel = figs("signal_velocity")[0]?.[0];
  if (vel && vel.rows.length >= 2) {
    const w = vel.rows.map((r) => (typeof r?.weighted === "number" ? r.weighted : 0));
    const half = Math.floor(w.length / 2);
    const mean = (a) => a.reduce((x, y) => x + y, 0) / (a.length || 1);
    const early = mean(w.slice(0, half)), late = mean(w.slice(w.length - half));
    const ratio = early > 0 ? late / early : late > 0 ? Infinity : 1;
    const ok = mc.call === "accelerating" ? ratio >= TREND.accelerating_min
      : mc.call === "decelerating" ? ratio <= TREND.decelerating_max
      : ratio >= TREND.steady[0] && ratio <= TREND.steady[1];
    if (!ok) add("momentum_call_missing", `momentum_call is ${mc.call} but signal velocity's later half runs at ${Number.isFinite(ratio) ? ratio.toFixed(2) : "∞"}× the earlier half (accelerating ≥ ${TREND.accelerating_min}, decelerating ≤ ${TREND.decelerating_max}, steady ${TREND.steady[0]}–${TREND.steady[1]})`);
  } else {
    add("momentum_call_missing", "no signal_velocity figure with at least 2 rows to support the momentum call");
  }

  // ---------------------------------------------------------------------------- market_size_unsourced
  for (const [f, i] of figs("market_size")) {
    f.rows.forEach((r, j) => {
      if (!r) return;
      if (r.kind === "actual" && !isVrf(r.source_ref)) add("market_size_unsourced", `figures[${i}].rows[${j}] is an actual market size but ${r.source_ref} is not VRF; label it estimate or forecast`);
      const bad = rowNumberIn(r, ["value_usd_bn", "value_low", "value_high", "cagr_pct"]);
      if (bad.length) add("market_size_unsourced", `figures[${i}].rows[${j}] ${bad.join(", ")} not in its own source ${r.source_ref} or derived`);
      if (typeof r.cagr_pct === "number") {
        if (typeof r.base_year !== "number") add("market_size_unsourced", `figures[${i}].rows[${j}] has a CAGR but no base_year`);
        else {
          const b = f.rows.find((x) => x && x.segment === r.segment && x.year === r.base_year);
          if (!b) add("market_size_unsourced", `figures[${i}].rows[${j}] CAGR has no ${r.base_year} row for ${r.segment}`);
          else if (r.year > r.base_year && b.value_usd_bn > 0) {
            const implied = (Math.pow(r.value_usd_bn / b.value_usd_bn, 1 / (r.year - r.base_year)) - 1) * 100;
            if (Math.abs(implied - r.cagr_pct) > CAGR_TOLERANCE_PTS) add("market_size_unsourced", `figures[${i}].rows[${j}] CAGR ${r.cagr_pct}% does not reconcile: ${b.value_usd_bn} → ${r.value_usd_bn} over ${r.year - r.base_year} years is ${implied.toFixed(1)}%`);
          }
        }
      }
    });
  }
  const marketTexts = [
    ...spec.tiles.map((t, i) => [`tiles[${i}]`, `${t.value} ${t.label}`, t.cites]),
    ...spec.sections.flatMap((s, i) => s.paragraphs.map((p, j) => [`sections[${i}].paragraphs[${j}]`, p.text, p.cites])),
  ];
  for (const [where, text, cites] of marketTexts) {
    const m = String(text ?? "").match(MARKET_RE);
    if (m && h.extractNumbers(text).length && !cites.some(isVrf) && !EST_RE.test(text)) {
      add("market_size_unsourced", `${where} sizes a market ("${m[0]}") without a VRF source or an est./estimate/forecast label`);
    }
  }

  // ---------------------------------------------------------------------------- capital_flow_unsourced
  for (const [f, i] of figs("capital_flows")) {
    f.rows.forEach((r, j) => {
      if (!r) return;
      const bad = rowNumberIn(r, ["amount_usd_m", "deal_count"]);
      if (bad.length) add("capital_flow_unsourced", `figures[${i}].rows[${j}] ${bad.join(", ")} not in its own source ${r.source_ref} or derived`);
      if ((r.status === "closed" || r.status === "completed") && !isVrf(r.source_ref)) add("capital_flow_unsourced", `figures[${i}].rows[${j}] is ${r.status} but ${r.source_ref} is not VRF; announced money is status announced`);
    });
  }

  // ------------------------------------------------------------------------------ unit_claim_unsourced
  const evidenceUnits = (cites) => new Set((cites ?? []).flatMap((id) => unitTokens(h.evidenceText(id)).map((t) => t.key)));
  const unitTexts = [
    ...marketTexts,
    ...roster.map((c, i) => [`companies[${i}].mechanism`, c.mechanism, c.cites]),
    ["momentum_call.because", mc.because, mc.cites],
    ...(cfg.unitTexts ? cfg.unitTexts(spec) : []),
  ];
  for (const [where, text, cites] of unitTexts) {
    if (!cites?.length) continue;
    const have = evidenceUnits(cites);
    for (const t of unitTokens(text)) if (!have.has(t.key)) add("unit_claim_unsourced", `${where}: "${t.raw}" is not in ${cites.join(",")} with that unit`);
  }

  // ---------------------------------------------------------------------------------- public_vocabulary
  const prose = [
    ["title", spec.title], ["subtitle", spec.subtitle], ["punchline", spec.punchline], ["thesis", spec.thesis],
    ...spec.sections.flatMap((s, i) => [[`sections[${i}].heading`, s.heading], [`sections[${i}].kicker`, s.kicker], ...s.paragraphs.map((p, j) => [`sections[${i}].paragraphs[${j}]`, p.text])]),
    ...spec.tiles.map((t, i) => [`tiles[${i}]`, `${t.value} ${t.label}`]),
    ...spec.figures.flatMap((f, i) => [[`figures[${i}].title`, f.title], [`figures[${i}].caption`, f.caption], [`figures[${i}].method`, f.method ?? ""]]),
    ["take", `${spec.take.position} ${spec.take.basis}`],
    ...spec.take.personas.map((p, i) => [`take.personas[${i}]`, p.implication]),
    ...spec.change_view.map((c, i) => [`change_view[${i}]`, `${c.title} ${c.text}`]),
    ...spec.watch.map((w, i) => [`watch[${i}]`, `${w.when} ${w.trigger}`]),
    ...roster.map((c, i) => [`companies[${i}]`, `${c.role} ${c.mechanism}`]),
    ["momentum_call.because", mc.because],
    ...(cfg.proseParts ? cfg.proseParts(spec) : []),
  ];
  const { sources: _s, subject: _subj, companies: _c, ...rest } = spec;
  const scanRetired = (v, path) => {
    if (typeof v === "string") { if (RETIRED_RE.test(v)) add("public_vocabulary", `${path} uses the retired shelf label; the public types are Theater, Sector, Thread and Signal`); }
    else if (Array.isArray(v)) v.forEach((x, i) => scanRetired(x, `${path}[${i}]`));
    else if (v && typeof v === "object") Object.entries(v).forEach(([k, x]) => scanRetired(x, `${path}.${k}`));
  };
  scanRetired({ ...rest, companies: roster.map(({ name, role, stance, mechanism }) => ({ name, role, stance, mechanism })) }, "$");
  for (const [where, text] of prose) {
    const m = String(text ?? "").match(TAXONOMY_CODE_RE);
    if (m) add("public_vocabulary", `${where} prints the taxonomy code "${m[0]}"; use the public name`);
  }

  // ------------------------------------------------------------------------------------ neutrality_lint
  for (const [where, text] of prose) {
    const m = String(text ?? "").match(TOPIC_BANNED_RE);
    if (m) add("neutrality_lint", `${where} uses "${m[0]}"; describe exposure and evidence, never promote or advise`);
  }

  if (cfg.extra) cfg.extra(spec, evidence, h, { add, resolve, numbersIn, figs, sectionText, words, isVrf, src, norm });
  return out;
}
