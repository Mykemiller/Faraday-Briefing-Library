import { describe, expect, it } from "vitest";
import { mkdtempSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import {
  canonicalHomepage,
  cleanTicker,
  classifyDocLink,
  extractDocDate,
  normalizeName,
  orderWork,
  parseArgs,
  pickUnique,
  planCompanyUpdate,
  readCursor,
  registrableDomain,
  resolveCik,
  resumeIndex,
  textNamesCompany,
  upsertRows,
  verifyHomepage,
  wikidataCandidates,
  writeCursor,
} from "../../scripts/companies/disclosures.mjs";

describe("BL3-17 name normalisation", () => {
  it("strips legal suffixes, punctuation and case", () => {
    expect(normalizeName("TeraWulf Inc.")).toBe("terawulf");
    expect(normalizeName("Hewlett Packard Enterprise Co")).toBe("hewlett packard enterprise");
    expect(normalizeName("Équinix, Holdings PLC")).toBe("equinix");
    expect(normalizeName("AT&T Inc")).toBe("at and t");
  });
  it("names the company only on whole-token or compact matches", () => {
    expect(textNamesCompany("Equinix | The World's Digital Infrastructure Company", ["Equinix Inc"])).toBe(true);
    expect(textNamesCompany("SKhynix Newsroom", ["SK hynix"])).toBe(true);
    expect(textNamesCompany("Intelligent automation for all", ["Intel"])).toBe(false);
  });
});

describe("BL3-17 ambiguity never guessed", () => {
  it("pickUnique reports ambiguity", () => {
    expect(pickUnique(["a.com", "a.com"])).toEqual({ status: "match", value: "a.com" });
    expect(pickUnique(["a.com", "b.com"]).status).toBe("ambiguous");
    expect(pickUnique([null]).status).toBe("none");
  });

  const tick = new Map([["ABC", [{ cik: 1, title_norm: "abc widgets" }]], ["DUP", [{ cik: 2, title_norm: "dup" }, { cik: 3, title_norm: "dup two" }]]]);
  const byName = new Map([["acme", [10]], ["twin", [11, 12]]]);
  const byCik = new Map([[1, { title_norm: "abc widgets" }], [10, { title_norm: "acme" }], [44, { title_norm: "someone else" }]]);
  const base = { byTicker: tick, byName, byCik, wd: null, existingCik: null };

  it("ticker exact + SEC title naming the company matches", () => {
    const r = resolveCik({ ...base, company: { canonical_name: "ABC Widgets Inc", ticker: "abc" } });
    expect(r).toMatchObject({ status: "match", cik: 1, method: "sec_cik_ticker_exact", confidence: "high" });
  });
  it("ticker hitting several CIKs goes to review", () => {
    expect(resolveCik({ ...base, company: { canonical_name: "Dup", ticker: "DUP" } }).status).toBe("ambiguous");
  });
  it("name-only match needs a confirmed US country", () => {
    expect(resolveCik({ ...base, company: { canonical_name: "Acme Corp", hq_country: "US" } }).status).toBe("match");
    expect(resolveCik({ ...base, company: { canonical_name: "Acme Corp", hq_country: null } }).status).toBe("ambiguous");
    expect(resolveCik({ ...base, company: { canonical_name: "Twin", hq_country: "US" } }).status).toBe("ambiguous");
  });
  it("Wikidata CIK whose SEC title names someone else goes to review", () => {
    const r = resolveCik({ ...base, wd: { cik: "44" }, company: { canonical_name: "Acme Robotics" } });
    expect(r.status).toBe("ambiguous");
  });
  it("ticker hit whose SEC title is an expansion (IBM) matches when Wikidata P5531 agrees", () => {
    const t2 = new Map([["IBM", [{ cik: 51143, title_norm: "international business machines" }]]]);
    const r = resolveCik({ ...base, byTicker: t2, wd: { cik: "0000051143" }, company: { canonical_name: "IBM", ticker: "IBM" } });
    expect(r).toMatchObject({ status: "match", cik: 51143 });
    expect(resolveCik({ ...base, byTicker: t2, company: { canonical_name: "IBM", ticker: "IBM" } }).status).toBe("ambiguous");
  });
  it("cleans Wikidata ticker strings", () => {
    expect(cleanTicker("AVGO — NASDAQ")).toBe("AVGO");
    expect(cleanTicker("SU (Euronext)")).toBe("SU");
    expect(cleanTicker("NYSE: ETR")).toBe("ETR");
    expect(cleanTicker("9984")).toBe("9984");
  });
  it("existing company_cik is kept as-is", () => {
    expect(resolveCik({ ...base, existingCik: 99, company: { canonical_name: "x" } })).toEqual({ status: "existing", cik: 99 });
  });
  it("Wikidata candidates require an exact label/alias match and organisation evidence", () => {
    const ents = {
      Q1: { id: "Q1", labels: { en: { value: "Crusoe" } }, claims: { P452: [{ rank: "normal" }], P856: [{ rank: "normal", mainsnak: { datavalue: { value: "https://crusoe.ai" } } }] } },
      Q3: { id: "Q3", labels: { en: { value: "Crusoe" } }, claims: { P856: [{ rank: "normal", mainsnak: { datavalue: { value: "https://crusoe.example.org" } } }] } },
      Q2: { id: "Q2", labels: { en: { value: "Crusoe Energy Island" } }, claims: {} },
    };
    const c = wikidataCandidates(ents, ["Crusoe"]);
    expect(c.map((x) => x.qid)).toEqual(["Q1"]);
    expect(c[0].websites).toEqual(["https://crusoe.ai"]);
  });
});

describe("BL3-17 website verification rule", () => {
  const page = (title: string, h1 = "") => `<html><head><title>${title}</title></head><body><h1>${h1}</h1></body></html>`;
  it("accepts 200 + title naming the company, canonicalised to scheme+host", () => {
    const v = verifyHomepage({ status: 200, finalUrl: "https://www.terawulf.com/?utm=x", html: page("TeraWulf | Zero-carbon compute") }, ["TeraWulf Inc"]);
    expect(v).toMatchObject({ ok: true, confidence: "high", url: "https://www.terawulf.com" });
  });
  it("h1-only is medium (review), non-200 or unnamed page is rejected", () => {
    expect(verifyHomepage({ status: 200, finalUrl: "https://x.com", html: page("Home", "Acme") }, ["Acme"]).confidence).toBe("medium");
    expect(verifyHomepage({ status: 403, finalUrl: "https://x.com", html: "" }, ["Acme"]).ok).toBe(false);
    expect(verifyHomepage({ status: 200, finalUrl: "https://x.com", html: page("Domain for sale") }, ["Acme"]).ok).toBe(false);
  });
  it("og:site_name counts as the page naming the company", () => {
    const html = `<title>Home</title><meta property="og:site_name" content="Lumentum">`;
    expect(verifyHomepage({ status: 200, finalUrl: "https://lumentum.com/en", html }, ["Lumentum"]).ok).toBe(true);
  });
  it("helpers", () => {
    expect(canonicalHomepage("example.com/path?q=1")).toBe("https://example.com");
    expect(canonicalHomepage("mailto:x@y.z")).toBeNull();
    expect(registrableDomain("ir.example.co.uk")).toBe("example.co.uk");
    expect(registrableDomain("www.investors.example.com")).toBe("example.com");
  });
});

describe("BL3-17 never overwrites existing values", () => {
  it("only empty columns are set; differing values become disagreements", () => {
    const r = planCompanyUpdate(
      { website_url: "https://old.com", ticker: "", ir_url: null, exchange: "NYSE" },
      { website_url: "https://new.com", ticker: "ABC", ir_url: "https://ir.new.com", exchange: "nyse" },
    );
    expect(r.set).toEqual({ ticker: "ABC", ir_url: "https://ir.new.com" });
    expect(r.disagreements).toEqual([{ column: "website_url", existing: "https://old.com", verified: "https://new.com" }]);
  });
  it("same registrable domain is not a disagreement", () => {
    expect(planCompanyUpdate({ website_url: "http://www.acme.com/about" }, { website_url: "https://acme.com" }).disagreements).toEqual([]);
  });
});

describe("BL3-17 documents", () => {
  it("classifies annual reports and presentations, skips ESG/proxy", () => {
    expect(classifyDocLink("2024 Annual Report (PDF)", "/files/ar2024.pdf")).toBe("annual_report");
    expect(classifyDocLink("Q3 2025 Earnings Presentation", "/q3.pdf")).toBe("investor_presentation");
    expect(classifyDocLink("Capital Markets Day", "/cmd")).toBe("investor_presentation");
    expect(classifyDocLink("Sustainability Report 2024", "/esg.pdf")).toBeNull();
  });
  it("extracts dates at the best available precision", () => {
    expect(extractDocDate("Q3 2025 results 2025-10-28.pdf")).toMatchObject({ date: "2025-10-28", precision: "day" });
    expect(extractDocDate("Investor Day November 12, 2025")).toMatchObject({ date: "2025-11-12", precision: "day" });
    expect(extractDocDate("Q2 2025 earnings slides")).toMatchObject({ date: "2025-06-01", precision: "quarter" });
    expect(extractDocDate("Annual Report 2024")).toMatchObject({ date: null, year: 2024, precision: "year" });
  });
});

describe("BL3-17 idempotency, ordering, cursor resume", () => {
  it("upsert on (company_uid,url) is idempotent", () => {
    const store = new Map();
    const row = { company_uid: "c1", url: "https://a/x.pdf", title: "A" };
    upsertRows(store, [row]);
    upsertRows(store, [row, { ...row, title: "A2" }]);
    expect(store.size).toBe(1);
    expect([...store.values()][0].title).toBe("A2");
  });
  it("orders mentioned-in-30-days first, then by mentions, then artifacts", () => {
    const cos = ["a", "b", "c", "d"].map((company_uid) => ({ company_uid }));
    const roll = [
      { company_uid: "a", mentions_30d: 0, artifact_count: 999 },
      { company_uid: "b", mentions_30d: 5, artifact_count: 1 },
      { company_uid: "c", mentions_30d: 9, artifact_count: 1 },
      { company_uid: "d", mentions_30d: 5, artifact_count: 7 },
    ];
    expect(orderWork(cos, roll).map((c: { company_uid: string }) => c.company_uid)).toEqual(["c", "d", "b", "a"]);
  });
  it("cursor round-trips and resumes after the last processed uid even if the list re-orders", () => {
    const dir = mkdtempSync(join(tmpdir(), "bl317-"));
    const p = join(dir, "cursor.json");
    expect(readCursor(p)).toEqual({ index: 0, last_uid: null });
    writeCursor(p, { index: 2, last_uid: "b" });
    expect(resumeIndex(["a", "b", "c"], readCursor(p))).toBe(2);
    expect(resumeIndex(["x", "a", "y", "b", "c"], readCursor(p))).toBe(4);
  });
  it("dry run is the default", () => {
    expect(parseArgs([]).apply).toBe(false);
    expect(parseArgs(["--apply", "--limit", "5"])).toMatchObject({ apply: true, limit: 5 });
    expect(() => parseArgs(["--bogus"])).toThrow();
  });
});
