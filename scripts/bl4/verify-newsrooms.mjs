#!/usr/bin/env node
// BL4-04 (FDY-572) — verify an issuer newsroom / investor-relations page for queue candidates that have
// no public.company_cik row.
//
//   node scripts/bl4/verify-newsrooms.mjs docs/bl4/queue-candidates.txt > docs/bl4/newsroom-verification.csv
//
// Input rows: company_uid|name|distinct_headlines_2026|[cik|]website. Rows with a CIK are skipped (they
// qualify through company_cik). A newsroom passes only when fetch-doc returns HTTP 200 (plain or
// Firecrawl), the URL is a news / press / media / investor page (not the bare home page), and the page
// names the company (scripts/companies/disclosures.mjs textNamesCompany, the BL3-17 rule).

import { readFileSync } from "node:fs";
import { resolve } from "node:path";
import { fileURLToPath } from "node:url";
import { fetchDoc } from "./fetch-doc.mjs";
import { textNamesCompany, canonicalHomepage, registrableDomain } from "../companies/disclosures.mjs";

// Home pages for candidates whose companies.website_url is empty (each is still fetched and verified).
export const HOME_OVERRIDES = {
  cmp_ccb3669c87b2d028: "https://group.ntt/en/",
  cmp_0ace2bc21dc4f03e: "https://www.crusoe.ai/",
  cmp_cdc648c4bd287416: "https://firmus.co/",
  cmp_65f752269be36535: "https://www.humain.com/",
  cmp_11b76ea17010048d: "https://yandex.cloud/en/",
  cmp_d1659d567cb4b8ac: "https://www.corning.com/",
  cmp_fa7f62de2e37d0a4: "https://qtsdatacenters.com/",
  cmp_0d32fa27ce6f7eff: "https://mistral.ai/",
  cmp_a584a52d0c6c994e: "https://airtrunk.com/",
  cmp_bb85cc081666f9ff: "https://www.atnorth.com/",
  cmp_56a58779aca54025: "https://corp.kt.com/eng/",
  cmp_e1b0dd23c2c4ab7e: "https://www.minimax.io/",
  cmp_1987d6e3a20bfd25: "https://www.commvault.com/",
  cmp_78d5d1c5b5648605: "https://www.airtel.in/",
  cmp_0d6d5e46f2d8d10a: "https://www.veeam.com/",
  cmp_593f726578fd9012: "https://www.dayonedc.com/",
  cmp_e9336a482e196061: "https://www.perplexity.ai/",
  cmp_b8132f05894602bb: "https://www.siemens-energy.com/",
  cmp_b36eb6a54154f730: "https://www.switch.com/",
  cmp_d35dc61e819465af: "https://submer.com/",
  cmp_63e1f0db60ea554f: "https://www.safaricom.co.ke/",
  cmp_6861389c8b6f7b91: "https://www.zurich.com/",
  cmp_985482b6c6250044: "https://reflection.ai/",
};

export const NEWS_PATHS = ["/newsroom", "/news", "/press", "/press-releases", "/media", "/news-releases", "/blog",
  "/company/news", "/about/newsroom", "/en/news", "/en/newsroom", "/investors", "/investor-relations"];
const NEWS_LINK_RE = /(news|press|media|investor|newsroom|blog|announcement)/i;
const NEWS_SEGMENTS = new Set(["news", "newsroom", "newsrooms", "press", "press-releases", "press-release", "pressreleases",
  "press-room", "pressroom", "media", "media-center", "media-centre", "mediacenter", "media-room", "investors", "investor",
  "investor-relations", "investor-centre", "investor-center", "ir", "blog", "blogs", "announcements", "news-events",
  "news-releases", "company-announcements", "sala-comunicacion", "newsandmedia", "news-and-media", "pressrelease"]);
const NEWS_HOST_RE = /^(press|news|newsroom|ir|investors?|media)\./i;

/** True when the URL is a news / press / media / IR page: a path segment from NEWS_SEGMENTS (or one
 *  containing "investor-relations"), or a press./news./ir./investor. host. Never the bare home page. */
export function isNewsUrl(url) {
  try {
    const u = new URL(url);
    const segs = u.pathname.toLowerCase().split("/").filter(Boolean);
    if (segs.some((s) => /newsletter|subscribe|signup/.test(s))) return false;
    if (NEWS_HOST_RE.test(u.hostname)) return true;
    return segs.some((s) => NEWS_SEGMENTS.has(s) || s.includes("investor-relations"));
  } catch {
    return false;
  }
}

export function parseCandidates(text) {
  return text.trim().split("\n").map((line) => {
    const p = line.split("|");
    const hasCik = /^\d+$/.test(p[3] ?? "");
    return { uid: p[0], name: p[1], n: Number(p[2]), cik: hasCik ? p[3] : "", website: (hasCik ? p[4] : p[3]) || "" };
  });
}

export function newsLinks(html, homeUrl) {
  const out = [];
  const home = new URL(homeUrl);
  const dom = registrableDomain(home.hostname);
  for (const m of String(html ?? "").matchAll(/<a\b[^>]*href=["']([^"'#]+)["'][^>]*>([\s\S]*?)<\/a>/gi)) {
    try {
      const u = new URL(m[1], homeUrl);
      if (!/^https?:$/.test(u.protocol) || registrableDomain(u.hostname) !== dom) continue;
      if (u.pathname === "/" || u.pathname === home.pathname) continue;
      const label = m[2].replace(/<[^>]+>/g, " ");
      if (NEWS_LINK_RE.test(u.pathname) || /^(news|newsroom|press|media|investors?)\b/i.test(label.trim())) out.push(u.href.split("?")[0]);
    } catch { /* bad href */ }
  }
  return [...new Set(out)].slice(0, 6);
}

export async function verifyOne(c, { fetcher = fetchDoc } = {}) {
  const homeRaw = HOME_OVERRIDES[c.uid] || c.website;
  const home = homeRaw ? (canonicalHomepage(homeRaw) ? new URL(homeRaw.startsWith("http") ? homeRaw : `https://${homeRaw}`).href : null) : null;
  if (!home) return { ...c, home: "", newsroom: "", status: "", method: "", verified: false, reason: "no home page known" };
  const h = await fetcher(home);
  const tried = [];
  const candidates = [...newsLinks(h.html, h.finalUrl || home)];
  const origin = new URL(h.finalUrl || home).origin;
  for (const p of NEWS_PATHS) candidates.push(origin + p);
  for (const url of [...new Set(candidates)].slice(0, 12)) {
    const r = await fetcher(url);
    tried.push(`${url} ${r.status ?? "err"} ${r.method}`);
    if (r.status === 200 && r.method !== "unavailable" && isNewsUrl(r.finalUrl || url) && textNamesCompany(`${r.title} ${r.text.slice(0, 20000)}`, [c.name])) {
      return { ...c, home, newsroom: r.finalUrl || url, status: r.status, method: r.method, verified: true, reason: "200 + names company" };
    }
  }
  return { ...c, home, newsroom: "", status: h.status ?? "", method: h.method, verified: false,
    reason: h.method === "unavailable" ? `home ${h.reason}` : `no news/IR page verified (${tried.length} tried)` };
}

async function main(argv) {
  const file = argv[0];
  if (!file) { console.error("usage: node scripts/bl4/verify-newsrooms.mjs <candidates.txt>"); return 2; }
  const rows = parseCandidates(readFileSync(file, "utf8")).filter((c) => !c.cik);
  const out = new Array(rows.length);
  let i = 0;
  await Promise.all(Array.from({ length: 6 }, async () => {
    while (i < rows.length) { const k = i++; out[k] = await verifyOne(rows[k]); }
  }));
  const esc = (v) => (/[",\n]/.test(String(v)) ? `"${String(v).replace(/"/g, '""')}"` : String(v));
  console.log(["company_uid", "name", "distinct_headlines_2026", "home", "newsroom_url", "http_status", "method", "verified", "reason"].join(","));
  for (const r of out) console.log([r.uid, r.name, r.n, r.home, r.newsroom, r.status, r.method, r.verified, r.reason].map(esc).join(","));
  return 0;
}

if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  main(process.argv.slice(2)).then((c) => (process.exitCode = c));
}
