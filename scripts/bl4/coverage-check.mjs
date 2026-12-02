#!/usr/bin/env node
// BL4-04 (FDY-572) — re-run the BL3-17 (FDY-567) coverage check on the top 200 companies through
// scripts/bl4/fetch-doc.mjs (plain fetch → Firecrawl fallback). Writes nothing to Supabase.
//
//   node scripts/bl4/coverage-check.mjs            # writes docs/ops/bl3-17/bl4-04-coverage.csv + -summary.json
//
// Inputs (all in docs/ops/bl3-17/):
//   proposed.csv            the BL3-17 top-200 list (company_uid, name, ownership, ...)
//   review.csv              BL3-17 website candidates that did not verify
//   bl4-04-sites-snapshot.txt  companies.website_url | ir_url for those 200, read 2026-12-02 12:35 CT
// Rules are BL3-17's: a website counts only when the page returns 200 and its title / og:site_name /
// application-name / og:title names the company (h1 only = medium); presentations come from the company's
// own IR page and its sub-pages (classifyDocLink), and the first one found must itself return 200.

import { readFileSync, writeFileSync } from "node:fs";
import { resolve } from "node:path";
import { fileURLToPath } from "node:url";
import { fetchDoc } from "./fetch-doc.mjs";
import {
  verifyHomepage, textNamesCompany, extractLinks, classifyDocLink, registrableDomain, IR_LINK_RE, toCsv,
} from "../companies/disclosures.mjs";

const DIR = "docs/ops/bl3-17";
const IR_CDN_RE = /q4cdn|q4inc|cloudfront|amazonaws|azureedge|gcs-web|investis|notified|eqs-|euroland|mziq|globenewswire|businesswire/i;

export function parseCsv(text) {
  const rows = [];
  let row = [], cell = "", q = false;
  for (let i = 0; i < text.length; i++) {
    const c = text[i];
    if (q) {
      if (c === '"' && text[i + 1] === '"') { cell += '"'; i++; } else if (c === '"') q = false; else cell += c;
    } else if (c === '"') q = true;
    else if (c === ",") { row.push(cell); cell = ""; }
    else if (c === "\n") { row.push(cell); rows.push(row); row = []; cell = ""; }
    else if (c !== "\r") cell += c;
  }
  if (cell || row.length) { row.push(cell); rows.push(row); }
  const [head, ...body] = rows;
  return body.filter((r) => r.length > 1).map((r) => Object.fromEntries(head.map((h, i) => [h, r[i] ?? ""])));
}

/** Markdown links from a Firecrawl result, in extractLinks' shape. */
export function markdownLinks(md, base) {
  const out = [];
  for (const m of String(md ?? "").matchAll(/\[([^\]]*)\]\((https?:[^)\s]+|\/[^)\s]*)\)/g)) {
    try { out.push({ url: new URL(m[2], base).toString(), text: m[1].trim() }); } catch { /* bad link */ }
  }
  return out;
}

// classifyDocLink calls decodeURIComponent and throws on a malformed %-escape; treat those links as unclassified.
const safeClassify = (text, url) => { try { return classifyDocLink(text, url); } catch { return null; } };
const linksOf = (r, base) => (r.html ? extractLinks(r.html, r.finalUrl || base) : markdownLinks(r.text, r.finalUrl || base));

export async function checkWebsite(name, urls, fetcher = fetchDoc) {
  const tried = [];
  for (const u of urls) {
    const r = await fetcher(u);
    tried.push(`${u} → ${r.status ?? "err"} ${r.method}`);
    if (r.method === "unavailable") continue;
    const v = r.html ? verifyHomepage({ status: r.status, finalUrl: r.finalUrl, html: r.html }, [name])
      : (r.status === 200 && textNamesCompany(r.title, [name]) ? { ok: true, url: new URL(r.finalUrl).origin, reason: "firecrawl title" } : { ok: false });
    if (v.ok) return { ok: true, url: v.url, method: r.method, tried };
  }
  return { ok: false, tried };
}

export async function findPresentations(home, irUrl, fetcher = fetchDoc) {
  const reg = (() => { try { return registrableDomain(new URL(irUrl || home).hostname); } catch { return null; } })();
  if (!reg) return { ir: "", count: 0, first: "", reason: "no home" };
  const same = (u) => { try { return registrableDomain(new URL(u).hostname) === reg; } catch { return false; } };
  let ir = irUrl ? await fetcher(irUrl) : null;
  if (!ir || ir.status !== 200 || ir.method === "unavailable") {
    if (!home) return { ir: "", count: 0, first: "", reason: ir ? `ir ${ir.reason ?? ir.status}` : "no ir" };
    const h = await fetcher(home);
    if (h.method === "unavailable") return { ir: "", count: 0, first: "", reason: `home ${h.reason}` };
    const cands = linksOf(h, home).filter((l) => same(l.url) && IR_LINK_RE.test(`${l.text} ${l.url}`) && !/careers|jobs|privacy|cookie/i.test(l.url))
      .map((l) => l.url.split("#")[0]);
    ir = null;
    for (const u of [...new Set(cands)].slice(0, 4)) {
      const r = await fetcher(u);
      if (r.status === 200 && r.method !== "unavailable") { ir = r; break; }
    }
    if (!ir) return { ir: "", count: 0, first: "", reason: "no ir page found" };
  }
  const pages = [ir];
  const subs = linksOf(ir, irUrl || home).filter((l) => same(l.url) && /report|presentation|events|financial|results|publication|documents/i.test(`${l.text} ${l.url}`) && !/\.pdf(\?|$)/i.test(l.url))
    .map((l) => l.url.split("#")[0]);
  for (const u of [...new Set(subs)].slice(0, 3)) {
    const r = await fetcher(u);
    if (r.status === 200 && r.method !== "unavailable") pages.push(r);
  }
  const found = [];
  for (const p of pages) {
    for (const l of linksOf(p, p.finalUrl)) {
      if (safeClassify(l.text, l.url) !== "investor_presentation") continue;
      if (!same(l.url) && !IR_CDN_RE.test(l.url)) continue;
      if (!found.includes(l.url)) found.push(l.url);
    }
  }
  let first = "";
  for (const u of found.slice(0, 3)) {
    const r = await fetcher(u);
    if (r.status === 200 && r.method !== "unavailable") { first = u; break; }
  }
  return { ir: ir.finalUrl || irUrl || "", count: first ? found.length : 0, first, reason: found.length && !first ? "links found, none returned 200" : "" };
}

async function pool(items, n, fn) {
  const out = new Array(items.length);
  let i = 0;
  await Promise.all(Array.from({ length: n }, async () => { while (i < items.length) { const k = i++; out[k] = await fn(items[k], k); } }));
  return out;
}

async function main() {
  const top = parseCsv(readFileSync(`${DIR}/proposed.csv`, "utf8"));
  const review = parseCsv(readFileSync(`${DIR}/review.csv`, "utf8"));
  const snap = new Map(readFileSync(`${DIR}/bl4-04-sites-snapshot.txt`, "utf8").trim().split("\n").map((l) => {
    const [u, w, i] = l.split("|"); return [u, { website: w || "", ir: i || "" }];
  }));
  const cands = new Map();
  for (const r of review) {
    const urls = [...String(r.candidates).matchAll(/https?:\/\/[^\s|,:]+(?::\d+)?[^\s|,]*/g)].map((m) => m[0].replace(/[).;]+$/, ""));
    cands.set(r.company_uid, [...new Set([...(cands.get(r.company_uid) ?? []), ...urls])]);
  }
  const rows = await pool(top, 6, async (c) => {
    const s = snap.get(c.company_uid) ?? { website: "", ir: "" };
    let website = s.website, websiteSrc = s.website ? "companies.website_url" : "", websiteMethod = "", websiteNote = "";
    if (!website) {
      const urls = cands.get(c.company_uid) ?? [];
      if (urls.length) {
        const w = await checkWebsite(c.name, urls);
        if (w.ok) { website = w.url; websiteSrc = "fetch-doc"; websiteMethod = w.method; }
        websiteNote = w.tried.join(" ; ").slice(0, 400);
      } else websiteNote = "no candidate URL";
    }
    let pres = { ir: s.ir, count: 0, first: "", reason: "" };
    if (c.ownership === "Public") pres = await findPresentations(website, s.ir || c.ir_url);
    return {
      company_uid: c.company_uid, name: c.name, ownership: c.ownership, mentions_30d: c.mentions_30d,
      website_url: website, website_src: websiteSrc, website_method: websiteMethod, website_note: websiteNote,
      ir_url: pres.ir, presentations_found: pres.count, first_presentation: pres.first, presentation_note: pres.reason,
      bl3_17_presentations: c.presentations ? "yes" : "",
    };
  });
  writeFileSync(`${DIR}/bl4-04-coverage.csv`, toCsv(rows, Object.keys(rows[0])));
  const pub = rows.filter((r) => r.ownership === "Public");
  const presNow = pub.filter((r) => r.first_presentation || r.bl3_17_presentations).length;
  const s = {
    measured_at: process.env.BL4_MEASURED_AT ?? new Date().toISOString(),
    firecrawl_key_present: Boolean(process.env.FIRECRAWL_API_KEY),
    companies: rows.length,
    website_filled: rows.filter((r) => r.website_url).length,
    website_new_via_fetch_doc: rows.filter((r) => r.website_src === "fetch-doc").length,
    website_new_via_firecrawl: rows.filter((r) => r.website_method === "firecrawl").length,
    website_unavailable_bot_wall: rows.filter((r) => !r.website_url && /unavailable/.test(r.website_note)).length,
    public: pub.length,
    public_with_ir_page: pub.filter((r) => r.ir_url).length,
    public_with_presentation: presNow,
    public_with_presentation_this_run: pub.filter((r) => r.first_presentation).length,
  };
  s.website_pct = +(100 * s.website_filled / s.companies).toFixed(1);
  s.presentation_pct = +(100 * s.public_with_presentation / s.public).toFixed(1);
  s.targets = { issue_fdy572: { website_pct: 90, presentation_pct: 70 }, amended_fdy567_2026_12_01: { website_pct: 65, presentation_pct: 20 } };
  writeFileSync(`${DIR}/bl4-04-coverage-summary.json`, JSON.stringify(s, null, 2) + "\n");
  console.log(JSON.stringify(s, null, 2));
}

if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) main();
