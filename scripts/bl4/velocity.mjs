#!/usr/bin/env node
// BL4-11 (Myke's G1 rulings, 5 Dec 2026, P10) — weighted signal velocity for a company brief spec.
//
//   node scripts/bl4/velocity.mjs <items.json> [--from YYYY-MM] [--to YYYY-MM]
//
// items.json is an array of classified pack items:
//   [{ "date": "2026-11-03", "url": "https://...", "tier": "issuer"|"partner"|"trade"|"aggregator",
//      "theme": "operating"|"market"|"other" }, ...]
// (tier and theme are the generating agent's reading of the headline and publisher, docs/bl4/batches/agent-brief.md).
// Prints {method, rows, dropped} where rows match $defs/signal_velocity_row.
//
// Weights: 1.0 issuer or partner release or filing, 0.6 named trade or business publisher, 0.25 aggregator or
// stock-commentary site. P10: each issuer or partner DOMAIN counts once per day (Amazon's own blog went from 8
// items in June to 381 in November at weight 1.0); trade and aggregator items are not capped. Within one
// domain-day the kept item is the first operating item, else the first market item, else the first item.

import { readFileSync } from "node:fs";
import { resolve } from "node:path";
import { fileURLToPath } from "node:url";

export const VELOCITY_WEIGHTS = Object.freeze({ issuer: 1.0, partner: 1.0, trade: 0.6, aggregator: 0.25 });
export const VELOCITY_METHOD =
  "Distinct headlines per month from the evidence pack, weighted by source tier: 1.0 issuer or partner release or filing, " +
  "0.6 named trade or business publisher, 0.25 aggregator or stock-commentary site. Each issuer or partner domain counts " +
  "once per day. Theme from the headline: operating = contracts, capacity, results; market = share price, ratings, offerings; " +
  "other = everything else.";

const THEMES = ["operating", "market", "other"];
const r2 = (x) => Math.round(x * 100) / 100;

export function domainOf(url) {
  try {
    return new URL(String(url)).hostname.toLowerCase().replace(/^www\./, "");
  } catch {
    return "";
  }
}

/** Weighted monthly velocity rows. months (optional) = list of "YYYY-MM" to emit (zero-filled); otherwise every
 *  month that has an item, in order. */
export function weightedVelocity(items, { months = null } = {}) {
  const kept = [];
  const byDomainDay = new Map();
  let dropped = 0;
  for (const it of items ?? []) {
    const tier = it?.tier;
    if (!(tier in VELOCITY_WEIGHTS)) throw new Error(`item tier ${JSON.stringify(tier)} is not one of ${Object.keys(VELOCITY_WEIGHTS).join(", ")}`);
    const theme = THEMES.includes(it.theme) ? it.theme : "other";
    const day = String(it.date ?? "").slice(0, 10);
    const item = { ...it, theme, day, month: day.slice(0, 7) };
    if (tier === "issuer" || tier === "partner") {
      const key = `${domainOf(it.url)}|${day}`;
      const prev = byDomainDay.get(key);
      if (prev) {
        dropped++;
        if (THEMES.indexOf(theme) < THEMES.indexOf(prev.theme)) prev.theme = theme; // keep the strongest theme
        continue;
      }
      byDomainDay.set(key, item);
    }
    kept.push(item);
  }
  const list = months ?? [...new Set(kept.map((k) => k.month))].sort();
  const rows = list.map((month) => {
    const inMonth = kept.filter((k) => k.month === month);
    const by_theme = { operating: 0, market: 0, other: 0 };
    let weighted = 0;
    for (const k of inMonth) {
      const w = VELOCITY_WEIGHTS[k.tier];
      weighted += w;
      by_theme[k.theme] += w;
    }
    return { month, raw: inMonth.length, weighted: r2(weighted), by_theme: { operating: r2(by_theme.operating), market: r2(by_theme.market), other: r2(by_theme.other) } };
  });
  return { method: VELOCITY_METHOD, rows, dropped };
}

function monthRange(from, to) {
  const out = [];
  let [y, m] = from.split("-").map(Number);
  const [ty, tm] = to.split("-").map(Number);
  while (y < ty || (y === ty && m <= tm)) {
    out.push(`${y}-${String(m).padStart(2, "0")}`);
    m++;
    if (m > 12) { m = 1; y++; }
  }
  return out;
}

function main(argv) {
  const file = argv.find((a) => !a.startsWith("--"));
  if (!file) {
    console.error("usage: node scripts/bl4/velocity.mjs <items.json> [--from YYYY-MM] [--to YYYY-MM]");
    return 2;
  }
  const opt = (k) => { const i = argv.indexOf(k); return i >= 0 ? argv[i + 1] : null; };
  const items = JSON.parse(readFileSync(file, "utf8"));
  const from = opt("--from"), to = opt("--to");
  const months = from && to ? monthRange(from, to) : null;
  console.log(JSON.stringify(weightedVelocity(items, { months }), null, 2));
  return 0;
}

if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  process.exitCode = main(process.argv.slice(2));
}
