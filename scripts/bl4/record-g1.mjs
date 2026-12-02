#!/usr/bin/env node
// BL4-02 (FDY-570) — print the SQL that records a G1 result, for the session to run through the
// Supabase MCP connector (execute_sql). It never connects to a database itself.
//
//   node scripts/bl4/record-g1.mjs <spec.json> <evidence.json>
//
// Runs the validator, then prints ONE statement that:
//   1. finds the company briefing row (briefings.briefing_type = 'company' and company_id = company_uid;
//      company_id holds company_uid — it is a foreign key to companies(company_uid), verified
//      2026-12-02 07:45 CT), preferring a standard-tier row, then the most recently updated;
//   2. inserts one, status 'planned', tier from the spec, title = companies.canonical_name, if none exists;
//   3. inserts one briefing_reviews row: gate 'G1-AUTO', reviewer 'bl4-g1', result 'PASS'|'FAIL',
//      blockers [{code, message}], version = the briefing row's version.
// A profile spec (BL4-08) matches only a tier 'profile' row and creates one if none exists, so a Profile never
// lands on its Standard's row (one sign-off per briefing version). Standard specs keep the matching above
// (proposal P8 in g1-rules.md is still awaiting Myke's ruling).
// The BL Tracking Dashboard counts these rows, so 'G1-AUTO' and 'PASS'/'FAIL' are spelled exactly as the
// briefing_reviews CHECK constraints require.

import { readFileSync } from "node:fs";
import { resolve } from "node:path";
import { fileURLToPath } from "node:url";
import { validateSpec } from "./validate-spec.mjs";

export const G1_GATE = "G1-AUTO";
export const G1_REVIEWER = "bl4-g1";

export function sqlLiteral(v) {
  if (v === null || v === undefined) return "null";
  return `'${String(v).replace(/'/g, "''")}'`;
}

export function buildRecordSql(spec, verdict) {
  if (!/^cmp_[0-9a-f]{16}$/.test(spec?.company_uid ?? "")) throw new Error("spec.company_uid is not a company_uid");
  if (verdict.result !== "PASS" && verdict.result !== "FAIL") throw new Error(`bad result ${verdict.result}`);
  const uid = sqlLiteral(spec.company_uid);
  const profile = spec.tier === "profile";
  const tier = sqlLiteral(profile ? "profile" : "standard");
  const blockers = sqlLiteral(JSON.stringify(verdict.blockers.map(({ code, message }) => ({ code, message }))));
  const notes = sqlLiteral(
    `bl4 G1 · company_uid=${spec.company_uid} · as_of=${spec.as_of} · tier=${spec.tier}` +
      (verdict.stats?.body_words != null ? ` · body_words=${verdict.stats.body_words}` : ""),
  );
  return `with existing as (
  select b.id, b.version
  from public.briefings b
  where b.briefing_type = 'company' and b.company_id = ${uid}${profile ? " and b.tier = 'profile'" : ""}
  order by (b.tier = 'standard') desc, b.updated_at desc, b.id
  limit 1
),
created as (
  insert into public.briefings (title, status, tier, briefing_type, company_id)
  select c.canonical_name, 'planned', ${tier}, 'company', c.company_uid
  from public.companies c
  where c.company_uid = ${uid} and not exists (select 1 from existing)
  returning id, version
),
target as (
  select id, version from existing
  union all
  select id, version from created
)
insert into public.briefing_reviews (briefing_id, version, gate, reviewer, result, blockers, notes)
select t.id, t.version, ${sqlLiteral(G1_GATE)}, ${sqlLiteral(G1_REVIEWER)}, ${sqlLiteral(verdict.result)}, ${blockers}::jsonb, ${notes}
from target t
returning id, briefing_id, version, gate, result;`;
}

function main(argv) {
  const [specPath, evidencePath] = argv;
  if (!specPath || !evidencePath) {
    console.error("usage: node scripts/bl4/record-g1.mjs <spec.json> <evidence.json>");
    return 2;
  }
  const spec = JSON.parse(readFileSync(specPath, "utf8"));
  const evidence = JSON.parse(readFileSync(evidencePath, "utf8"));
  const verdict = validateSpec(spec, evidence);
  console.log(`-- G1 ${verdict.result} for ${spec.company_uid} (${verdict.blockers.length} blockers)`);
  console.log(buildRecordSql(spec, verdict));
  return 0;
}

if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  process.exitCode = main(process.argv.slice(2));
}
