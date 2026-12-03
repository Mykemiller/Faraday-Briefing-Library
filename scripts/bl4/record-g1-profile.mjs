#!/usr/bin/env node
// BL4-10 (FDY-581) — print the SQL that records a profile spec's G1 result (US state, Theme, Domain), for the
// session to run through the Supabase MCP connector (execute_sql). It never connects to a database itself.
//
//   node scripts/bl4/record-g1-profile.mjs <spec.json> <evidence.json>
//
// Runs scripts/bl4/validate-profile.mjs (NOT validate-spec), then prints ONE statement that inserts one
// briefing_reviews row (gate 'G1-AUTO', reviewer 'bl4-g1-profile', result 'PASS'|'FAIL', blockers, notes with the
// profile and subject key) against the EXISTING briefings row the profile module's RECORD names:
//   briefing_type = RECORD.briefing_type and <RECORD.match_column> = RECORD.key(spec) and tier = spec.tier.
// It never creates a briefings row: if none matches, the statement inserts nothing and returns 0 rows, and the
// session must stop and report it (a duplicate row would double-count on the BL Tracking Dashboard).
// Same SQL shape as scripts/bl4/record-g1.mjs (companies), which stays unchanged.

import { readFileSync } from "node:fs";
import { resolve } from "node:path";
import { fileURLToPath } from "node:url";
import { sqlLiteral } from "./record-g1.mjs";
import { loadProfile, validateProfileWith } from "./validate-profile.mjs";

export const G1_GATE = "G1-AUTO";
export const G1_PROFILE_REVIEWER = "bl4-g1-profile";
/** briefings columns a profile may match on (an allow-list, so a module cannot inject SQL). "id" is for topic
 *  profiles (Theater, Sector): their pack names the existing row by briefings.id, because briefings has no
 *  theme_id column and a Theme lives only in theme_tags. */
export const MATCH_COLUMNS = ["jurisdiction_id", "sector_id", "thread_id", "institution_id", "company_id", "id"];

export function buildProfileRecordSql(spec, verdict, record) {
  if (!record || typeof record.key !== "function") throw new Error("profile module exports no RECORD");
  if (!/^[a-z_]+$/.test(record.briefing_type ?? "")) throw new Error(`bad RECORD.briefing_type ${record.briefing_type}`);
  if (!MATCH_COLUMNS.includes(record.match_column)) throw new Error(`RECORD.match_column ${record.match_column} is not allowed`);
  if (verdict.result !== "PASS" && verdict.result !== "FAIL") throw new Error(`bad result ${verdict.result}`);
  const key = record.key(spec);
  if (typeof key !== "string" || !key.trim()) throw new Error("RECORD.key(spec) returned no subject key");
  const blockers = sqlLiteral(JSON.stringify(verdict.blockers.map(({ code, message }) => ({ code, message }))));
  const notes = sqlLiteral(
    `bl4 G1 profile · profile=${spec.profile} · subject=${key} · as_of=${spec.as_of} · tier=${spec.tier}` +
      (verdict.stats?.body_words != null ? ` · body_words=${verdict.stats.body_words}` : ""),
  );
  return `with target as (
  select b.id, b.version
  from public.briefings b
  where b.briefing_type = ${sqlLiteral(record.briefing_type)} and b.${record.match_column} = ${sqlLiteral(key)} and b.tier = ${sqlLiteral(spec.tier)}
  order by b.updated_at desc, b.id
  limit 1
)
insert into public.briefing_reviews (briefing_id, version, gate, reviewer, result, blockers, notes)
select t.id, t.version, ${sqlLiteral(G1_GATE)}, ${sqlLiteral(G1_PROFILE_REVIEWER)}, ${sqlLiteral(verdict.result)}, ${blockers}::jsonb, ${notes}
from target t
returning id, briefing_id, version, gate, result;`;
}

async function main(argv) {
  const [specPath, evidencePath] = argv;
  if (!specPath || !evidencePath) {
    console.error("usage: node scripts/bl4/record-g1-profile.mjs <spec.json> <evidence.json>");
    return 2;
  }
  const spec = JSON.parse(readFileSync(specPath, "utf8"));
  const evidence = JSON.parse(readFileSync(evidencePath, "utf8"));
  let loaded;
  try {
    loaded = await loadProfile(spec.profile);
  } catch (e) {
    console.error(e.message);
    return 2;
  }
  const verdict = validateProfileWith(spec, evidence, loaded);
  const key = loaded.module.RECORD?.key?.(spec);
  console.log(`-- G1 ${verdict.result} for ${spec.profile} ${key} (${verdict.blockers.length} blockers)`);
  console.log("-- Returns 0 rows if no briefings row matches; this script never creates one.");
  console.log(buildProfileRecordSql(spec, verdict, loaded.module.RECORD));
  return 0;
}

if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  main(process.argv.slice(2)).then((code) => { process.exitCode = code; });
}
