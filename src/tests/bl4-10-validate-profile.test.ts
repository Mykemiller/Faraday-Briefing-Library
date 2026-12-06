import { describe, expect, it } from "vitest";
import { createHash } from "node:crypto";
import { readFileSync } from "node:fs";
import { resolve } from "node:path";
import { validateSpec } from "../../scripts/bl4/validate-spec.mjs";
import { loadProfile, validateProfile, validateProfileWith } from "../../scripts/bl4/validate-profile.mjs";
import { ADDENDUM_CODES, NOT_APPLICABLE } from "../../scripts/bl4/profiles/jurisdiction-state.mjs";
import { G1_PROFILE_REVIEWER, buildProfileRecordSql } from "../../scripts/bl4/record-g1-profile.mjs";
import { renderBriefing } from "../../scripts/bl4/render.mjs";

const FIX = resolve(__dirname, "fixtures/bl4");
const load = (f: string) => JSON.parse(readFileSync(resolve(FIX, f), "utf8"));
const state = load("state-fixture.spec.json");
const stateEvidence = load("state-fixture.evidence.json");
const corning = load("corning.spec.json");
const corningEvidence = load("corning.evidence.json");
const baseSchema = JSON.parse(readFileSync(resolve(__dirname, "../../docs/bl4/brief-spec.schema.json"), "utf8"));
const profileSchema = JSON.parse(readFileSync(resolve(__dirname, "../../docs/bl4/profiles/jurisdiction-state.schema.json"), "utf8"));

// eslint-disable-next-line @typescript-eslint/no-explicit-any
type Spec = any;
const clone = <T>(x: T): T => JSON.parse(JSON.stringify(x));
const fig = (s: Spec, type: string) => s.figures.find((f: { type: string }) => f.type === type);
const loaded = await loadProfile("jurisdiction-state");
const codes = (spec: Spec) => [...new Set(validateProfileWith(spec, stateEvidence, loaded).blockers.map((b: { code: string }) => b.code))];

describe("BL4-10 validate-profile — State of Example fixture", () => {
  it("passes G1 with the jurisdiction-state profile", async () => {
    const v = await validateProfile(state, stateEvidence);
    expect(v.blockers).toEqual([]);
    expect(v.result).toBe("PASS");
    expect(v.profile).toBe("jurisdiction-state");
    expect(v.stats.body_words).toBeGreaterThanOrEqual(1800);
  });

  it("reports the base codes it drops, and only those", async () => {
    const v = await validateProfile(state, stateEvidence);
    const allowed = new Set(NOT_APPLICABLE.map((e: { code: string }) => e.code));
    expect(v.dropped.length).toBeGreaterThan(0);
    for (const d of v.dropped) expect(allowed.has(d.code)).toBe(true);
    // figures_short is dropped only for the optional signal_velocity message.
    for (const d of v.dropped.filter((x: { code: string }) => x.code === "figures_short")) expect(d.message).toBe("no signal_velocity figure");
  });

  it("still enforces figures_short when fewer than 4 figures remain", () => {
    const s = clone(state);
    s.figures = s.figures.slice(0, 3);
    expect(codes(s)).toContain("figures_short");
  });

  it("rejects an unknown profile", async () => {
    await expect(validateProfile({ ...clone(state), profile: "no-such-profile" }, stateEvidence)).rejects.toThrow(/unknown profile/);
    await expect(validateProfile({ ...clone(state), profile: "../etc" }, stateEvidence)).rejects.toThrow(/not a profile name/);
  });
});

// One mutation per addendum code; each must fail with exactly that code.
const MUTATIONS: Record<string, (s: Spec) => void> = {
  legislative_claim_unsourced: (s) => {
    // Water paragraph 0 cites only S6 (an agency). A bill claim needs a VRF legislative source.
    s.sections[1].paragraphs[0].text += " A pending bill would change how that is reported.";
  },
  official_unsourced: (s) => {
    s.officials[2].cites = [];
  },
  momentum_tier_thin: (s) => {
    const m = fig(s, "momentum_matrix");
    m.rows = m.rows.filter((r: { tier: string; source_ref: string }) => r.tier !== "federal" || r.source_ref === "S12");
  },
  primary_source_missing: (s) => {
    s.sources.find((x: { id: string }) => x.id === "S6").kind = "analysis";
  },
  jpas_unsourced: (s) => {
    for (const d of s.derived) d.formula = "Tier readings as reported by Jurisdiction Watch.";
  },
  watch_triggers_thin: (s) => {
    s.watch[0].estimated = true;
    s.watch[1].estimated = true;
  },
  sub_jurisdiction_detail: (s) => {
    fig(s, "footprint_timeline").caption += " Counties ranked by score.";
  },
  section_order: (s) => {
    [s.sections[1], s.sections[2]] = [s.sections[2], s.sections[1]];
  },
  section_weight: (s) => {
    const p = s.sections[4].paragraphs[0];
    s.sections[4].paragraphs.push(clone(p), clone(p));
  },
  profile_figures_missing: (s) => {
    const e = fig(s, "energy_posture");
    e.rows = e.rows.filter((r: { group: string }) => r.group !== "queue");
  },
  momentum_call_missing: (s) => {
    s.momentum_call.local.because = "Local restrictions dominated the year.";
  },
  profile_persona_missing: (s) => {
    s.take.personas[2].persona = "site_selection_developers";
  },
  subject_inconsistent: (s) => {
    s.subject.key = "US-XX";
  },
  jpas_weights_exposed: (s) => {
    fig(s, "jpas_profile").caption += " Tier weights are not shown.";
  },
  neutrality_lint: (s) => {
    s.sections[4].paragraphs[0].text += " Critics call it a power grab.";
  },
  delegation_missing: (s) => {
    s.officials[3].role = "state_legislator";
  },
};

describe("BL4-10 jurisdiction-state addendum — each rule fails with exactly its code", () => {
  it("covers every addendum code", () => {
    expect(Object.keys(MUTATIONS).sort()).toEqual([...ADDENDUM_CODES].sort());
  });
  for (const [code, mutate] of Object.entries(MUTATIONS)) {
    it(code, () => {
      const s = clone(state);
      mutate(s);
      expect(codes(s)).toEqual([code]);
    });
  }
});

describe("BL4-10 profile schema extends the base schema", () => {
  const ov = profileSchema["x-overrides"];
  it("names its base and lists its overrides", () => {
    expect(profileSchema["x-extends"]).toMatch(/brief-spec\.schema\.json$/);
    expect(ov.properties.length).toBeGreaterThan(0);
  });
  it("copies every base property it does not override, unchanged", () => {
    for (const [k, v] of Object.entries(baseSchema.properties)) {
      if (ov.properties.includes(k)) continue;
      expect(profileSchema.properties[k], k).toEqual(v);
    }
  });
  it("copies every base $def unchanged", () => {
    // A def the profile declares in x-overrides.overridden_defs keeps its own shape (topic peers, 5 Dec 2026).
    for (const [k, v] of Object.entries(baseSchema.$defs ?? {})) {
      if ((ov.overridden_defs ?? []).includes(k)) continue;
      expect(profileSchema.$defs[k], k).toEqual(v);
    }
  });
  it("adds exactly the listed properties and defs", () => {
    const added = Object.keys(profileSchema.properties).filter((k) => !(k in baseSchema.properties));
    expect(added.sort()).toEqual([...ov.added_properties].sort());
    const addedDefs = Object.keys(profileSchema.$defs).filter((k) => !(k in (baseSchema.$defs ?? {})));
    expect(addedDefs.sort()).toEqual([...ov.added_defs].sort());
  });
  it("never carries tier weights in the JPAS row", () => {
    const row = profileSchema.$defs.jpas_profile_row;
    expect(row.additionalProperties).toBe(false);
    for (const k of Object.keys(row.properties)) expect(k).not.toMatch(/weight/i);
  });
});

describe("BL4-10 company specs are unchanged", () => {
  it("Corning still passes validate-spec", () => {
    const v = validateSpec(corning, corningEvidence);
    expect(v.blockers).toEqual([]);
    expect(v.result).toBe("PASS");
  });
  // md5s re-pinned 5 Dec 2026 (BL4-11 G1 rulings: new peers contract and figure client); before that, captured
  // before render.mjs became profile-aware. The company path must stay byte-identical between intended changes.
  const md5 = (s: string) => createHash("md5").update(s).digest("hex");
  it("Corning renders byte-identical (standard, final, profile tier)", () => {
    expect(md5(renderBriefing(corning, { tier: "standard" }).html)).toBe("52cd54bd79f1b80f491d916d24d09042");
    expect(md5(renderBriefing(corning, { tier: "standard", draft: false }).html)).toBe("5e9ad17fe813c84d1e4f0f7a17f2ab34");
    expect(md5(renderBriefing(corning, { tier: "profile" }).html)).toBe("90c0a8f9bbf417ad76a1070ddceff8e4");
  });
});

describe("BL4-10 record-g1-profile", () => {
  const verdict = validateProfileWith(state, stateEvidence, loaded);
  const sql = buildProfileRecordSql(state, verdict, loaded.module.RECORD);
  it("matches the existing briefings row and never inserts one", () => {
    expect(sql).toContain("b.briefing_type = 'jurisdiction' and b.jurisdiction_id = 'US-EX' and b.tier = 'standard'");
    expect(sql).not.toMatch(/insert into public\.briefings\b/i);
    expect(sql).toMatch(/insert into public\.briefing_reviews/);
    expect(sql).toContain(`'G1-AUTO', '${G1_PROFILE_REVIEWER}', 'PASS'`);
  });
  it("refuses a match column outside the allow-list", () => {
    expect(() => buildProfileRecordSql(state, verdict, { ...loaded.module.RECORD, match_column: "id; drop" })).toThrow(/not allowed/);
  });
});

describe("BL4-10 renderer — profile output", () => {
  const { html, figures } = renderBriefing(state, { tier: "standard" });
  const text = html.replace(/<style>[\s\S]*?<\/style>/g, " ").replace(/<script[\s\S]*?<\/script>/g, " ").replace(/<[^>]+>/g, " ");
  it("prints the state name and USPS code on the cover instead of a logo", () => {
    expect(html).toContain('id="cover-mark"');
    expect(html).not.toMatch(/<img[^>]+logo/i);
    expect(text).toContain("State of Example");
    expect(text).toMatch(/\bEX\b/);
    expect(text).toContain("State Briefing");
  });
  it("numbers the sections 02 to 06 after the thesis", () => {
    expect(text).toContain("01 · Thesis");
    for (const n of ["02", "03", "04", "05", "06"]) expect(text).toContain(n);
  });
  it("renders all five state figures, the momentum call and the officials registry", () => {
    for (const t of ["jpas_profile", "energy_posture", "water_stress", "footprint_timeline", "momentum_matrix"]) expect(figures).toContain(t);
    expect(text).toContain("Momentum call");
    expect(text).toContain("Marisol Quint");
    expect(html).toContain("profile-jurisdiction-state");
  });
  it("ends the Take with the not-advice line and shows no weights", () => {
    expect(text).toContain("This is market intelligence, not investment advice.");
    expect(text).not.toMatch(/\bweights?\b/i);
  });
  it("inlines the state figure drawers only for profiles", () => {
    expect(html).toContain("momentum");
    const company = renderBriefing(corning, { tier: "standard" }).html;
    expect(company).not.toContain(readFileSync(resolve(__dirname, "../../scripts/bl4/figures.state.client.js"), "utf8").slice(0, 200));
  });
});
