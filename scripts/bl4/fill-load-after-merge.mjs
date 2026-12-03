#!/usr/bin/env node
// BL4-10 (FDY-581): fill section 2 of docs/bl4/BL4-10/load-after-merge.sql from every state/topic load.json.
// Verifies each file's md5 against load.json before writing a row; rows between the BEGIN/END markers are regenerated.
import { readFileSync, writeFileSync, readdirSync, existsSync } from "node:fs";
import { createHash } from "node:crypto";
import { join } from "node:path";

const ROOT = new URL("../../", import.meta.url).pathname;
const SQL = join(ROOT, "docs/bl4/BL4-10/load-after-merge.sql");
const md5 = (p) => createHash("md5").update(readFileSync(join(ROOT, p))).digest("hex");
const q = (s) => (s == null ? "null" : `'${String(s).replace(/'/g, "''")}'`);

const rows = [];
for (const [dir, type] of [["docs/bl4/states", "jurisdiction"], ["docs/bl4/topics", null]]) {
  if (!existsSync(join(ROOT, dir))) continue;
  for (const d of readdirSync(join(ROOT, dir)).sort()) {
    const lp = join(ROOT, dir, d, "load.json");
    if (!existsSync(lp)) continue;
    const l = JSON.parse(readFileSync(lp, "utf8"));
    if (l.g1_result !== "PASS") continue;
    const st = type ?? l.subject_type ?? (l.tier === "deep" ? "theater" : "sector");
    for (const [k, p] of [["html_md5", l.html_path], ["spec_md5", l.spec_path]]) {
      if (md5(p) !== l[k]) throw new Error(`${d}: ${k} mismatch for ${p}`);
    }
    rows.push(`  (${q(st)}, ${q(l.subject_key)}, ${q(l.briefing_id)}::uuid, ${l.version}, ${q(l.tier)}, ${q(l.as_of)}::date, 'PASS',\n   ${l.briefing_review_id ? q(l.briefing_review_id) + "::uuid" : "null::uuid"}, ${q(l.html_path)}, ${q(l.spec_path)}, ${q(l.html_md5)}, ${q(l.spec_md5)}),`);
  }
}
let sql = readFileSync(SQL, "utf8");
const B = "  -- BEGIN generated rows (scripts/bl4/fill-load-after-merge.mjs)\n", E = "  -- END generated rows\n";
if (!sql.includes(B)) sql = sql.replace("  (null::text, null::text, null::uuid", B + E + "  (null::text, null::text, null::uuid");
sql = sql.replace(new RegExp(B.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + "[\\s\\S]*?" + E), B + rows.join("\n") + (rows.length ? "\n" : "") + E);
writeFileSync(SQL, sql);
console.log(`${rows.length} rows written`);
