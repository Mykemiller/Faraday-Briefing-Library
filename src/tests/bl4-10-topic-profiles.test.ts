// BL4-10 (FDY-581) Lane C — topic-theater (Theme pilot, deep tier) and topic-sector (Domain pilot, standard tier).
// Fixtures are fictional ("The Example Reckoning", "Example Power Architecture"); rules and deviations are in
// docs/bl4/profiles/g1-topic-addendum.md.
import { describe, expect, it } from "vitest";
import { createHash } from "node:crypto";
import { readFileSync } from "node:fs";
import { resolve } from "node:path";
import { validateSpec } from "../../scripts/bl4/validate-spec.mjs";
import { loadProfile, validateProfile, validateProfileWith } from "../../scripts/bl4/validate-profile.mjs";
import * as theaterModule from "../../scripts/bl4/profiles/topic-theater.mjs";
import * as sectorModule from "../../scripts/bl4/profiles/topic-sector.mjs";
import { G1_PROFILE_REVIEWER, buildProfileRecordSql } from "../../scripts/bl4/record-g1-profile.mjs";
import { renderBriefing } from "../../scripts/bl4/render.mjs";

const FIX = resolve(__dirname, "fixtures/bl4");
const DOCS = resolve(__dirname, "../../docs/bl4");
const load = (f: string) => JSON.parse(readFileSync(resolve(FIX, f), "utf8"));
const theater = load("theater-fixture.spec.json");
const theaterEvidence = load("theater-fixture.evidence.json");
const sector = load("sector-fixture.spec.json");
const sectorEvidence = load("sector-fixture.evidence.json");
const state = load("state-fixture.spec.json");
const stateEvidence = load("state-fixture.evidence.json");
const corning = load("corning.spec.json");
const corningEvidence = load("corning.evidence.json");
const baseSchema = JSON.parse(readFileSync(resolve(DOCS, "brief-spec.schema.json"), "utf8"));
const schemaOf = (p: string) => JSON.parse(readFileSync(resolve(DOCS, `profiles/${p}.schema.json`), "utf8"));

// eslint-disable-next-line @typescript-eslint/no-explicit-any
type Spec = any;
const clone = <T>(x: T): T => JSON.parse(JSON.stringify(x));
const fig = (s: Spec, type: string) => s.figures.find((f: { type: string }) => f.type === type);
const sec = (s: Spec, key: string) => s.sections.find((x: { key: string }) => x.key === key);
const md5 = (s: string) => createHash("md5").update(s).digest("hex");
// The retired public label is never written literally in src/ (bl3-02 retired-vocabulary guard).
const RETIRED = "Key" + " " + "Players";

const theaterLoaded = await loadProfile("topic-theater");
const sectorLoaded = await loadProfile("topic-sector");
const codesWith = (loaded: Spec, evidence: Spec) => (spec: Spec) =>
  [...new Set(validateProfileWith(spec, evidence, loaded).blockers.map((b: { code: string }) => b.code))];
const theaterCodes = codesWith(theaterLoaded, theaterEvidence);
const sectorCodes = codesWith(sectorLoaded, sectorEvidence);

describe("BL4-10 topic fixtures pass G1", () => {
  for (const [name, spec, evidence, profile, mod] of [
    ["theater", theater, theaterEvidence, "topic-theater", theaterModule],
    ["sector", sector, sectorEvidence, "topic-sector", sectorModule],
  ] as const) {
    it(`${name} fixture passes with the ${profile} profile`, async () => {
      const v = await validateProfile(spec, evidence);
      expect(v.blockers).toEqual([]);
      expect(v.result).toBe("PASS");
      expect(v.profile).toBe(profile);
    });
    it(`${name} fixture drops only base codes the profile declares not applicable`, async () => {
      const v = await validateProfile(spec, evidence);
      const allowed = new Set(mod.NOT_APPLICABLE.map((e: { code: string }) => e.code));
      for (const d of v.dropped) expect(allowed.has(d.code)).toBe(true);
      for (const e of mod.NOT_APPLICABLE) expect(String(e.reason ?? "").length, e.code).toBeGreaterThan(20);
    });
  }

  it("the theater fixture is deep tier inside the profile's deep word range", async () => {
    const v = await validateProfile(theater, theaterEvidence);
    expect(theater.tier).toBe("deep");
    expect(v.stats.body_words).toBeGreaterThanOrEqual(theaterModule.DEEP_WORDS.min);
    expect(v.stats.body_words).toBeLessThanOrEqual(theaterModule.DEEP_WORDS.max);
  });
  it("the sector fixture is standard tier inside the base 1,800–3,200 word range", async () => {
    const v = await validateProfile(sector, sectorEvidence);
    expect(sector.tier).toBe("standard");
    expect(v.stats.body_words).toBeGreaterThanOrEqual(1800);
    expect(v.stats.body_words).toBeLessThanOrEqual(3200);
  });
  it("names no internal taxonomy code and no retired label in either fixture's text", () => {
    for (const s of [theater, sector]) {
      const prose = JSON.stringify({ t: s.title, th: s.thesis, sec: s.sections, take: s.take, w: s.watch, c: s.companies });
      expect(prose).not.toMatch(/\b(?:D\d{1,2}(?:\.\d{1,2})?|T-\d{3})\b/);
      expect(prose.toLowerCase()).not.toContain(RETIRED.toLowerCase().slice(0, -1));
    }
  });
});

describe("BL4-10 topic-theater — deep-tier floor", () => {
  it("fails length_range below 3,000 body words", () => {
    const s = clone(theater);
    sec(s, "the_numbers").paragraphs.splice(6, 2);
    expect(theaterCodes(s)).toContain("length_range");
  });
  it("uses 3,000 as the deep floor (none exists in base G1)", () => {
    expect(theaterModule.DEEP_WORDS.min).toBe(3000);
    expect(theaterModule.BASE_CODES_EMITTED).toContain("length_range");
  });
});

// One mutation per addendum code; each must fail with exactly that code.
const THEATER_MUTATIONS: Record<string, (s: Spec) => void> = {
  section_order(s) {
    const a = s.sections.findIndex((x: { key: string }) => x.key === "winners_losers");
    [s.sections[a], s.sections[a + 1]] = [s.sections[a + 1], s.sections[a]];
  },
  section_weight(s) {
    const moved = sec(s, "sectors_threads").paragraphs.splice(3, 3);
    sec(s, "regional_angle").paragraphs.push(...moved);
  },
  profile_figures_missing(s) {
    s.figures = s.figures.filter((f: { type: string }) => f.type !== "peers");
  },
  profile_persona_missing(s) {
    s.take.personas[0].implication = "Reserve turbines and transformers before site selection, not after it.";
  },
  subject_inconsistent(s) {
    s.title = "Power, not chips, now sets the pace of the build-out";
  },
  company_unsourced(s) {
    fig(s, "peers").rows.push({ company: "Unlisted Grid Co", layer: "passive", currency: "USD", growth: 19, growth_basis: "reported" });
  },
  company_roster(s) {
    for (const c of s.companies) if (c.stance === "loser") c.stance = "watch";
  },
  momentum_call_missing(s) {
    s.momentum_call.call = "decelerating";
  },
  market_size_unsourced(s) {
    const p = sec(s, "sectors_threads").paragraphs[0];
    p.text += " Faraday puts the market size of this attention at 412 signals.";
  },
  capital_flow_unsourced(s) {
    fig(s, "capital_flows").rows[0].source_ref = "S10";
  },
  unit_claim_unsourced(s) {
    s.forces[3].metric = s.forces[3].metric.replace("1.4 GW", "1.4 MW");
  },
  public_vocabulary(s) {
    sec(s, "regional_angle").kicker = `Three regions and their ${RETIRED}`;
  },
  neutrality_lint(s) {
    const p = sec(s, "winners_losers").paragraphs[0];
    p.text = p.text.replace("is the clearest winner", "is the game-changing winner");
  },
  forces_incomplete(s) {
    s.forces[3].rank = 5;
  },
  taxonomy_unresolved(s) {
    const row = fig(s, "theater_map").rows.find((r: { label: string }) => r.label === "Queue Reform");
    row.label = "Queue Reforms";
  },
};

const SECTOR_MUTATIONS: Record<string, (s: Spec) => void> = {
  section_order(s) {
    const a = s.sections.findIndex((x: { key: string }) => x.key === "money");
    [s.sections[a], s.sections[a + 1]] = [s.sections[a + 1], s.sections[a]];
  },
  section_weight(s) {
    const moved = sec(s, "shift").paragraphs.splice(1, 2);
    sec(s, "risks").paragraphs.push(...moved);
  },
  profile_figures_missing(s) {
    const r = fig(s, "market_size").rows[2];
    [r.value_low, r.value_high] = [r.value_high, r.value_low];
  },
  profile_persona_missing(s) {
    s.take.personas[2].implication = "Timing, not direction, is the main risk for these suppliers.";
  },
  subject_inconsistent(s) {
    s.title = "An 800 VDC bus will reshape the data center power chain";
  },
  company_unsourced(s) {
    fig(s, "peers").rows.push({ company: "Unlisted Busway Co", layer: "passive", currency: "USD", growth: 3, growth_basis: "reported" });
  },
  company_roster(s) {
    for (const c of s.companies) c.stance = "watch";
  },
  momentum_call_missing(s) {
    s.momentum_call.call = "accelerating";
  },
  market_size_unsourced(s) {
    delete fig(s, "market_size").rows[2].base_year;
  },
  capital_flow_unsourced(s) {
    fig(s, "capital_flows").rows[3].status = "closed";
  },
  unit_claim_unsourced(s) {
    s.tiles[2].value = "2.1 MW";
  },
  public_vocabulary(s) {
    sec(s, "companies").kicker = `The ${RETIRED} in DC power`;
  },
  neutrality_lint(s) {
    const p = sec(s, "companies").paragraphs[0];
    p.text = p.text.replace("is the clearest winner so far", "is the revolutionary winner so far");
  },
};

for (const [name, mutations, mod, base, codes] of [
  ["topic-theater", THEATER_MUTATIONS, theaterModule, theater, theaterCodes],
  ["topic-sector", SECTOR_MUTATIONS, sectorModule, sector, sectorCodes],
] as const) {
  describe(`BL4-10 ${name} addendum — each rule fails with exactly its code`, () => {
    it("covers every addendum code", () => {
      expect(Object.keys(mutations).sort()).toEqual([...mod.ADDENDUM_CODES].sort());
    });
    for (const [code, mutate] of Object.entries(mutations)) {
      it(code, () => {
        const s = clone(base);
        mutate(s);
        expect(codes(s)).toEqual([code]);
      });
    }
  });
}

describe("BL4-10 topic profile schemas extend the base schema", () => {
  for (const p of ["topic-theater", "topic-sector"]) {
    const schema = schemaOf(p);
    const ov = schema["x-overrides"];
    it(`${p} names its base and lists its overrides`, () => {
      expect(schema["x-extends"]).toMatch(/brief-spec\.schema\.json$/);
      expect(ov.properties.length).toBeGreaterThan(0);
    });
    it(`${p} copies every base property it does not override, unchanged`, () => {
      for (const [k, v] of Object.entries(baseSchema.properties)) {
        if (ov.properties.includes(k)) continue;
        expect(schema.properties[k], k).toEqual(v);
      }
    });
    it(`${p} copies every base $def unchanged`, () => {
      // A def the profile declares in x-overrides.overridden_defs keeps its own shape (topic peers, 5 Dec 2026).
      for (const [k, v] of Object.entries(baseSchema.$defs ?? {})) {
        if ((ov.overridden_defs ?? []).includes(k)) continue;
        expect(schema.$defs[k], k).toEqual(v);
      }
    });
    it(`${p} adds exactly the listed properties and defs`, () => {
      const added = Object.keys(schema.properties).filter((k) => !(k in baseSchema.properties));
      expect(added.sort()).toEqual([...ov.added_properties].sort());
      const addedDefs = Object.keys(schema.$defs).filter((k) => !(k in (baseSchema.$defs ?? {})));
      expect(addedDefs.sort()).toEqual([...ov.added_defs].sort());
    });
    it(`${p} inlines only the topic figure drawers`, () => {
      expect(schema["x-render"].client_files).toEqual(["figures.topic.client.js"]);
    });
  }
  it("the theater schema allows only deep tier; the sector schema only standard", () => {
    expect(schemaOf("topic-theater").properties.tier.enum).toEqual(["deep"]);
    expect(schemaOf("topic-sector").properties.tier.enum).toEqual(["standard"]);
  });
});

describe("BL4-10 state and company outputs are unchanged", () => {
  it("the state fixture renders byte-identical (standard, final)", () => {
    expect(md5(renderBriefing(state, { tier: "standard" }).html)).toBe("b491426716a554daf1703219b36688f3");
    expect(md5(renderBriefing(state, { tier: "standard", draft: false }).html)).toBe("84e26058638724c1d88b7d38665a81f9");
  });
  it("the state fixture verdict is byte-identical", async () => {
    expect(md5(JSON.stringify(await validateProfile(state, stateEvidence)))).toBe("312b0be8d28aea2074949394f20a0dd6");
  });
  it("Corning still passes and renders byte-identical (standard, final, profile tier)", () => {
    expect(validateSpec(corning, corningEvidence).result).toBe("PASS");
    expect(md5(renderBriefing(corning, { tier: "standard" }).html)).toBe("07820887af03d4fa556fb7b1da470498");
    expect(md5(renderBriefing(corning, { tier: "standard", draft: false }).html)).toBe("3f2806131b3d2be04b2cbba43b43fd10");
    expect(md5(renderBriefing(corning, { tier: "profile" }).html)).toBe("73602e1f47fea6498c63484eb3970146");
  });
});

describe("BL4-10 record-g1-profile — topic rows", () => {
  for (const [spec, evidence, loaded, type] of [
    [theater, theaterEvidence, theaterLoaded, "theater"],
    [sector, sectorEvidence, sectorLoaded, "sector"],
  ] as const) {
    const verdict = validateProfileWith(spec, evidence, loaded);
    const sql = buildProfileRecordSql(spec, verdict, loaded.module.RECORD);
    it(`matches the existing ${type} row by briefings.id and never inserts one`, () => {
      expect(sql).toContain(`b.briefing_type = '${type}' and b.id = '${spec.subject.briefing_id}' and b.tier = '${spec.tier}'`);
      expect(sql).not.toMatch(/insert into public\.briefings\b/i);
      expect(sql).toMatch(/insert into public\.briefing_reviews/);
      expect(sql).toContain(`'G1-AUTO', '${G1_PROFILE_REVIEWER}', 'PASS'`);
    });
  }
});

describe("BL4-10 renderer — topic output", () => {
  const strip = (html: string) => html.replace(/<style>[\s\S]*?<\/style>/g, " ").replace(/<script[\s\S]*?<\/script>/g, " ").replace(/<[^>]+>/g, " ");
  const topicClient = readFileSync(resolve(__dirname, "../../scripts/bl4/figures.topic.client.js"), "utf8").slice(0, 200);
  const t = renderBriefing(theater, { tier: "deep" });
  const s = renderBriefing(sector, { tier: "standard" });
  it("prints the subject name on the cover with the topic type label", () => {
    expect(strip(t.html)).toContain("The Example Reckoning");
    expect(strip(t.html)).toContain("Theater Briefing");
    expect(strip(s.html)).toContain("Example Power Architecture");
    expect(strip(s.html)).toContain("Sector Briefing");
    expect(t.html).not.toMatch(/<img[^>]+logo/i);
  });
  it("renders every figure, the momentum call and the company table", () => {
    expect(t.figures).toEqual(theater.figures.map((f: { type: string }) => f.type));
    expect(s.figures).toEqual(sector.figures.map((f: { type: string }) => f.type));
    for (const r of [t, s]) {
      expect(strip(r.html)).toContain("Signal momentum");
      expect(r.html).toContain('data-callout-table="companies"');
    }
    expect(t.html).toContain('data-callout-table="forces"');
    expect(strip(t.html)).toContain("new entrant");
    expect(strip(s.html)).toContain("incumbent at risk");
  });
  it("inlines the topic figure drawers only on topic pages", () => {
    expect(t.html).toContain(topicClient);
    expect(s.html).toContain(topicClient);
    expect(renderBriefing(state, { tier: "standard" }).html).not.toContain(topicClient);
    expect(renderBriefing(corning, { tier: "standard" }).html).not.toContain(topicClient);
  });
  it("shows no internal taxonomy code or retired label in rendered text", () => {
    for (const r of [t, s]) {
      const text = strip(r.html);
      expect(text).not.toMatch(/\bT-\d{3}\b/);
      expect(text).not.toMatch(/\bD\d{1,2}\.\d{1,2}\b/);
      expect(text.toLowerCase()).not.toContain(RETIRED.toLowerCase().slice(0, -1));
    }
  });
});
