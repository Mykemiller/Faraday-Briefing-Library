// BL3-16 (FDY-566): Profile so-what lead, dated "Signals to watch", on-subject evidence, verbatim hedges.
//
// The BL3-12 Phase A Profiles (FDY-340) failed G2 profile-light 8/8 because the Profile composer emitted no
// lead and no watch block. The packs below are SYNTHETIC (labelled), built to reproduce the reviewer findings:
// an off-subject Signal (Tesla's lead was about DensityAI), a "reportedly" title stated as fact, and a
// forward-dated watch row. Nothing here reads or writes production.
import { describe, expect, it } from "vitest";
import { buildPack, evidenceWindow, subjectNames, subjectMatcher, namesSubject } from "../../scripts/lanes/evidence.mjs";
import { compose, densestSignal, hedgesIn, hedgeSafeSentence, MIN_WATCH_ROWS, validate } from "../../scripts/lanes/compose.mjs";
import { runG1, parseManuscript, checkWatchEmpty } from "../../scripts/review/g1.mjs";
import { renderManuscript } from "../../scripts/templates/manuscript.mjs";
import { anthropicClientOptions } from "../../scripts/lanes/llm.mjs";

const quiet = { log: null };
const NOW = new Date("2026-11-20T12:00:00Z");
const TAX = { themes: [], domains: [], subdomains: [] };
const UID = "co-tesla";
const brief = { id: "synth-1600-tesla", title: "Tesla", tier: "profile", briefing_type: "company", company_id: UID, version: 2 };

const sig = (id: string, date: string, text: string, opts: { title?: string; tags?: string[] } = {}) => {
  const url = `https://wire.example/${id}`;
  return {
    id,
    fired_at: `${date}T12:00:00Z`,
    event_date: date,
    framing: text,
    faradays_take: text,
    domain_tags: [],
    subdomain_tags: [],
    company_tags: opts.tags ?? [UID],
    source_url: url,
    artifact_id: `art-${id}`,
    artifact: { title: opts.title ?? `${id} headline`, source_name: "Example Wire", summary: text, published_at: `${date}T12:00:00Z`, license_status: null, source_url: url },
  };
};

const company = { company_uid: UID, canonical_name: "Tesla", company_type: "Automaker", ticker: "TSLA", website_url: "https://www.tesla.com", updated_at: "2026-10-01T00:00:00Z" };
const aliases = [
  { alias_raw: "Tesla", alias_kind: "canonical_self", approved: true },
  { alias_raw: "TESLA MOTORS INC", alias_kind: "former_name", approved: true },
  { alias_raw: "TSLA", alias_kind: "ticker", approved: true },
];

const SIGNALS = [
  sig("s1", "2026-11-12", "Tesla commissioned a 100 MW Megapack site in Texas. The site feeds the ERCOT grid."),
  // Off-subject: tagged to Tesla in the record but the text never names it (the BL3-12 DensityAI case).
  sig("s2", "2026-11-11", "DensityAI raised $40 million to build modular data halls with 3 GW of planned capacity. The company has 5 sites.", { title: "DensityAI raises $40 million" }),
  // Hedged title, assertive framing: the title's "reportedly" must survive.
  sig("s3", "2026-11-10", "Tesla will build a 1 GW AI training cluster in Nevada.", { title: "Tesla reportedly plans 1 GW AI training cluster in Nevada" }),
  sig("s4", "2026-11-08", "Tesla Motors Inc filings show the Cortex expansion is expected in Q2 2027. Construction begins in January 2027."),
  sig("s5", "2026-11-05", "Tesla said its Shanghai Megafactory will reach 40 GWh after 2032. Output is ramping."),
  sig("s6", "2026-11-02", "Tesla opened a Supercharger hub with 2 MW of capacity. The hub sits in California."),
  sig("s7", "2026-10-28", "Tesla signed a 500 MW power purchase agreement. The deal runs for 15 years."),
];

const raw = (signals = SIGNALS) => ({ captured_at: NOW.toISOString(), taxonomy: TAX, subject: { kind: "company", code: UID }, signals, artifacts: [], companies: [company], company, company_aliases: aliases });
const packOf = (signals = SIGNALS) => buildPack(raw(signals), brief, evidenceWindow(brief, NOW), quiet);

describe("subject filter (decision 3: case-insensitive name/alias in headline + summary)", () => {
  it("names: canonical, approved non-ticker aliases, descriptor-stripped; tickers excluded", () => {
    const n = subjectNames(raw());
    expect(n).toContain("Tesla");
    expect(n).toContain("TESLA MOTORS INC");
    expect(n).not.toContain("TSLA");
    expect(subjectNames({ company: { canonical_name: "Marvell Technology" } })).toEqual(["Marvell Technology", "Marvell"]);
    expect(subjectNames({ company: { canonical_name: "Samsung Electronics" } })).toEqual(["Samsung Electronics", "Samsung"]);
    expect(subjectNames({ company: { canonical_name: "Morgan Stanley" } })).toEqual(["Morgan Stanley"]);
    expect(subjectNames({ institution: { canonical_name: "Electric Reliability Council of Texas", aliases: ["ERCOT"] } })).toContain("ERCOT");
  });
  it("matcher is case-insensitive and whole-word", () => {
    const re = subjectMatcher(["Nokia", "IREN"]);
    expect(namesSubject({ headline: "NOKIA wins 5G deal", text: [] }, re)).toBe(true);
    expect(namesSubject({ headline: "x", text: ["Iren expands Childress."] }, re)).toBe(true);
    expect(namesSubject({ headline: "Sirens in Irene", text: ["Firenze"] }, re)).toBe(false);
  });
  it("buildPack drops the off-subject item before composition and counts it", () => {
    const pk = packOf();
    expect(pk.items.map((i: any) => i.id)).not.toContain("s2");
    expect(pk.items).toHaveLength(6);
    expect(pk.hygiene.off_subject).toBe(1);
    const d = compose(brief, pk, { now: NOW });
    expect(d.manuscript_md).not.toMatch(/DensityAI/);
    expect(d.manuscript_md).toMatch(/\*\*Subject filter\.\*\* 1 in-window records/);
  });
  it("non-Profile packs are not subject-filtered", () => {
    const thread = { id: "synth-thread", title: "T", tier: "standard", briefing_type: "thread", thread_id: "D5.1", version: 1 };
    const pk = buildPack({ captured_at: NOW.toISOString(), taxonomy: TAX, signals: SIGNALS, artifacts: [], companies: [] }, thread, evidenceWindow(thread, NOW), quiet);
    expect(pk.hygiene.off_subject).toBe(0);
    expect(pk.items.map((i: any) => i.id)).toContain("s2");
  });
});

describe("so-what lead (decision 1: deterministic, densest dated on-subject Signal)", () => {
  it("densestSignal prefers figures, ties go newest, undated never leads", () => {
    const a = { id: "a", date: "2026-11-10", figures: ["5 MW"], text: ["x."] };
    const b = { id: "b", date: "2026-11-01", figures: ["5 MW", "$1 billion"], text: ["x."] };
    const c = { id: "c", date: null, figures: ["1", "2", "3"], text: ["x."] };
    expect(densestSignal([a, b, c]).id).toBe("b");
    expect(densestSignal([a, { ...a, id: "a2" }]).id).toBe("a");
  });
  it("the manuscript opens with a one-line, cited, dated lead about the subject", () => {
    const pk = packOf();
    const d = compose(brief, pk, { now: NOW });
    const heads = d.manuscript_md.match(/^## .*$/gm);
    expect(heads?.[0]).toBe("## So what");
    const sec = parseManuscript(d.manuscript_md).sections.find((s: any) => s.heading === "So what") as any;
    const lines = sec.body.split("\n").filter((l: string) => l.trim());
    expect(lines).toHaveLength(2);
    expect(lines[0]).toMatch(/^\*\w{3} \d{1,2}, \d{4} · Example Wire\*$/);
    expect(lines[1]).toMatch(/\bTesla\b/i);
    expect(lines[1]).toMatch(/\[S\d+\]$/);
    expect(d.hypothesis).toBe(lines[1]);
    expect(validate(d).ok).toBe(true);
  });
  it("a lead the composer prints renders above the identity card", () => {
    const d = compose(brief, packOf(), { now: NOW });
    const html = renderManuscript(d.manuscript_md, "profile");
    expect(html.indexOf('class="lede"')).toBeGreaterThan(0);
    expect(html.indexOf('class="lede"')).toBeLessThan(html.indexOf('class="profile-grid"'));
  });
});

describe("Signals to watch (decision 2: ≥ 2 dated rows, else omitted + watch_empty)", () => {
  it("prints a dated block reusing watchList() when ≥ 2 forward-dated rows name the subject", () => {
    const d = compose(brief, packOf(), { now: NOW });
    expect(d.meta.watch).toMatchObject({ rows: expect.any(Number), empty: false, not_applicable: false });
    expect(d.meta.watch.rows).toBeGreaterThanOrEqual(MIN_WATCH_ROWS);
    const sec = parseManuscript(d.manuscript_md).sections.find((s: any) => s.heading === "Signals to watch") as any;
    expect(sec).toBeTruthy();
    const rows = sec.body.split("\n").filter((l: string) => /^\| (?!When|---)/.test(l));
    expect(rows.length).toBeGreaterThanOrEqual(2);
    for (const r of rows) expect(r).toMatch(/\[S\d+\] \|$/);
    expect(sec.body).toMatch(/Q2 2027|January 2027|after 2032|2032/);
    const html = renderManuscript(d.manuscript_md, "profile");
    expect(html).toMatch(/<h2>Signals to watch<\/h2>/);
  });
  it("with fewer than 2 dated rows the block is omitted and G1 raises watch_empty (warning, not blocker)", () => {
    const noForward = SIGNALS.filter((s) => !["s4", "s5"].includes(s.id));
    const pk = packOf(noForward);
    const d = compose(brief, pk, { now: NOW });
    expect(d.meta.watch.empty).toBe(true);
    expect(d.manuscript_md).not.toMatch(/## Signals to watch/);
    expect(d.manuscript_md).toContain("**No dated triggers.**"); // G2 empty-watch marker, in the method note only
    const r = runG1({ draft: { ...d, briefing_type: "company" }, briefing: brief, pages: 2, resolve: () => ({ resolved: true, text: "" }) });
    expect(r.warnings.map((w: any) => w.code)).toContain("watch_empty");
    expect(r.blockers.map((b: any) => b.code)).not.toContain("watch_empty");
  });
  it("checkWatchEmpty: a Profile with the block raises nothing; a Standard without it raises nothing", () => {
    const out: any[] = [];
    const push = (code: string) => out.push(code);
    checkWatchEmpty(parseManuscript("## Signals to watch\n\n| When | Signal | Source |\n|---|---|---|\n| Q2 2027 | x | [S1] |\n"), push, "profile");
    checkWatchEmpty(parseManuscript("## Findings\n\nx [S1]\n"), push, "standard");
    expect(out).toEqual([]);
  });
});

describe("hedges preserved verbatim (extends BL3-07)", () => {
  it("hedgesIn finds reportedly / plans / after 2032 and ignores the month May", () => {
    expect(hedgesIn("Tesla reportedly plans a 1 GW site")).toEqual(["reportedly", "plans"]);
    expect(hedgesIn("output after 2032")).toEqual(["after 2032"]);
    expect(hedgesIn("Signed in May 2026")).toEqual([]);
    expect(hedgesIn("The site may open")).toEqual(["may"]);
  });
  it("hedgeSafeSentence prints the title when the sentence drops its hedge", () => {
    const it = { headline: "Tesla reportedly plans 1 GW AI training cluster in Nevada" };
    expect(hedgeSafeSentence(it, "Tesla will build a 1 GW AI training cluster in Nevada.")).toBe("Tesla reportedly plans 1 GW AI training cluster in Nevada.");
    expect(hedgeSafeSentence(it, "Tesla reportedly plans a 1 GW cluster.")).toBe("Tesla reportedly plans a 1 GW cluster.");
    expect(hedgeSafeSentence({ headline: "Tesla opens hub" }, "Tesla opened a hub.")).toBe("Tesla opened a hub.");
  });
  it("no Profile prose states the reported cluster as fact; 'after 2032' survives verbatim", () => {
    const d = compose(brief, packOf(), { now: NOW });
    const body = d.manuscript_md.split("## Sources & method")[0];
    expect(body).toMatch(/Tesla reportedly plans 1 GW AI training cluster in Nevada/);
    // The assertive framing may appear only inside the entry that sits under its hedged headline.
    const prose = parseManuscript(d.manuscript_md).sections.filter((s: any) => ["So what", "What the record shows"].includes(s.heading)).map((s: any) => s.body).join("\n");
    expect(prose).not.toMatch(/Tesla will build a 1 GW/);
    expect(body).toMatch(/40 GWh after 2032/);
  });
});

describe("Profile rule still holds: no Take, no CTA, no rating", () => {
  it("G1 profile rules pass and no Take/rating appears", () => {
    const pk = packOf();
    const d = compose(brief, pk, { now: NOW });
    expect(d.byline).toBeNull();
    const body = d.manuscript_md.split("## Sources & method")[0];
    expect(body).not.toMatch(/Faraday's Take|Our view|Faraday's reading|\brating\b|subscribe|contact us/i);
    const r = runG1({ draft: { ...d, briefing_type: "company" }, briefing: brief, pages: 2, resolve: () => ({ resolved: true, text: "" }) });
    expect(r.blockers.map((b: any) => b.code)).not.toContain("profile_has_take");
    expect(r.blockers.map((b: any) => b.code)).not.toContain("profile_has_cta");
  });
});

describe("ANTHROPIC_WORKSPACE_ID header", () => {
  it("adds anthropic-workspace-id only when set", () => {
    expect(anthropicClientOptions({ apiKey: "k", workspaceId: "" })).toEqual({ apiKey: "k" });
    expect(anthropicClientOptions({ apiKey: "k", workspaceId: " ws_1 " })).toEqual({ apiKey: "k", defaultHeaders: { "anthropic-workspace-id": "ws_1" } });
    expect(anthropicClientOptions({ workspaceId: "ws_2" })).toEqual({ defaultHeaders: { "anthropic-workspace-id": "ws_2" } });
  });
});

// Follow-up (claude/fdy-566-fit-measured): measured on the 8 BL3-12 drafts, PR #54 put 4 of 8 at 3 pp and
// led Tesla with DensityAI, SK hynix with Samsung. These pin the fixes.
import { subjectLead } from "../../scripts/lanes/compose.mjs";
import { nextBudget } from "../../scripts/lanes/generate.mjs";

describe("subject-first lead + Profile fit (BL3-16 follow-up)", () => {
  const re = /(?<![A-Za-z0-9])(?:Tesla)(?![A-Za-z0-9])/i;
  const it1 = { date: "2026-11-30", text: ["DensityAI, a chip startup founded by former Tesla Dojo executives, reached a $10 billion valuation."], figures: ["$10 billion"] };
  const it2 = { date: "2026-11-17", text: ["Tesla unveiled Powercore at RE+ 2026, a medium-voltage platform delivering 800 VDC."], figures: [] };
  it("prefers a sentence whose subject is the entity over a denser one that mentions it in passing", () => {
    expect(subjectLead([it1, it2], re)?.item).toBe(it2);
  });
  it("returns null when no sentence names the entity", () => {
    expect(subjectLead([{ date: "2026-11-01", text: ["Nothing relevant here at all."] }], re)).toBeNull();
  });
  it("fit order: lead → sentences → watch (2) → entries (skipping no-op caps) → What the record shows → watch block", () => {
    let b: any = { perSection: 6, sentences: 2, lead: 2, watch: 4 };
    const seen: any[] = [];
    for (let i = 0; i < 10 && b; i += 1) {
      b = nextBudget(b, 3, "profile", { meta: { signal_count: 6 } });
      if (b) seen.push({ ...b });
    }
    expect(seen.map((x) => [x.lead, x.sentences, x.watch, x.perSection])).toEqual([
      [1, 2, 4, 6], [1, 1, 4, 6], [1, 1, 2, 6], [1, 1, 2, 4], [0, 1, 2, 4], [0, 1, 0, 4],
    ]);
  });
});

// G2 empty-watch rule: a Profile whose RECORD names fewer than two forward-dated events is not gated on
// what_to_watch_useful. A block cut only for page fit keeps the gate.
import { panelVerdict, watchNotApplicable, buildPrompts, WATCH_NA_NOTE } from "../../scripts/review/panel.mjs";
import { NO_DATED_TRIGGERS } from "../../scripts/lanes/compose.mjs";

describe("BL3-16 G2 empty-watch rule", () => {
  const ms = (body: string) => `# Tesla\n\n## So what\n\nx [S1]\n\n${body}\n\n## Sources & method\n\n_Only facts._\n\n${NO_DATED_TRIGGERS} The record names no forward-dated event for Tesla; Signals to watch is omitted, not padded.`;
  const na = { tier: "profile", manuscript_md: ms("## Dated Signals\n\ny [S1]") };
  const cut = { tier: "profile", manuscript_md: "# Tesla\n\n## Dated Signals\n\ny [S1]\n\n## Sources & method\n\n_Only facts._" };
  const kept = { tier: "profile", manuscript_md: ms("## Signals to watch\n\n| a | b |") };
  const review = { thesis_clear: 4, evidence_sufficient: 3, what_to_watch_useful: 1, could_a_buyer_act: true, required_edits: [], note: "" };

  it("detects n/a only with the marker AND no watch block, Profiles only", () => {
    expect(watchNotApplicable(na)).toBe(true);
    expect(watchNotApplicable(cut)).toBe(false); // page-fit cut: no marker
    expect(watchNotApplicable(kept)).toBe(false); // block present
    expect(watchNotApplicable({ ...na, tier: "standard" })).toBe(false);
  });

  it("a low watch score never blocks when n/a; other scores and factual edits still do", () => {
    const v = panelVerdict(review, { watchNa: true });
    expect(v.verdict).toBe("PASS");
    expect(v.not_applicable).toEqual(["what_to_watch_useful"]);
    expect(v.scores.what_to_watch_useful).toBe(1);
    expect(v.min_score).toBe(3);
    expect(panelVerdict(review).verdict).toBe("FAIL");
    expect(panelVerdict({ ...review, evidence_sufficient: 2 }, { watchNa: true }).verdict).toBe("FAIL");
    expect(panelVerdict({ ...review, required_edits: [{ kind: "factual", location: "x", edit: "y", reason: "z" }] }, { watchNa: true }).verdict).toBe("FAIL");
  });

  it("tells the panelist the dimension is not gated, only for n/a drafts", () => {
    const p = (d: object) => buildPrompts({ briefing_id: "b", version: 3, briefing_type: "company", source_refs: [], ...d }, { resolve: () => null, castDir: "/nonexistent" } as any).prompts.find((x: { role: string }) => x.role === "panelist");
    expect(p(na)!.user).toContain(WATCH_NA_NOTE);
    expect(p(cut)!.user).not.toContain(WATCH_NA_NOTE);
  });

  it("the composer prints the marker when the record has no forward rows", () => {
    const d = compose(brief, packOf([sig("s1", "2026-10-01", "Tesla shipped Powercore units to a utility.")]), { now: NOW });
    expect(d.manuscript_md).toContain(NO_DATED_TRIGGERS);
    expect(d.meta.watch.not_applicable).toBe(true);
    expect(watchNotApplicable({ tier: "profile", manuscript_md: d.manuscript_md })).toBe(true);
  });
});
