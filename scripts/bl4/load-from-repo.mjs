#!/usr/bin/env node
// BL4-10 (FDY-581): print SQL that loads a passed company briefing into public.bl4_briefs straight from
// the public GitHub repo (the BL4-08 public-repo http_get pattern), so a ~170 KB page never has to pass
// through the MCP connector. The database fetches spec.json + briefing.html at a pinned commit, checks both
// md5s against load.json, inserts once (idempotent on briefing_id + version), and links the G1 review row.
// Usage: node scripts/bl4/load-from-repo.mjs <commit-sha> <load.json> [<load.json> ...]
import { readFileSync } from "node:fs";

const [sha, ...files] = process.argv.slice(2);
if (!/^[0-9a-f]{40}$/.test(sha ?? "") || !files.length) {
  console.error("usage: load-from-repo.mjs <40-char commit sha> <load.json>...");
  process.exit(2);
}
const raw = (p) => `https://raw.githubusercontent.com/Mykemiller/Faraday-Briefing-Library/${sha}/${p}`;
const q = (s) => `'${String(s).replace(/'/g, "''")}'`;
const out = [
  "select extensions.http_set_curlopt('CURLOPT_TIMEOUT','60');",
];
for (const f of files) {
  const L = JSON.parse(readFileSync(f, "utf8"));
  if (!L.company_uid) { console.error(`skip ${f}: no company_uid (profile subjects load after the migration)`); continue; }
  out.push(`with h as (select (extensions.http_get(${q(raw(L.html_path))})).content as html),
     s as (select (extensions.http_get(${q(raw(L.spec_path))})).content as spec),
     ins as (
       insert into public.bl4_briefs (company_uid, briefing_id, version, tier, as_of, spec, html, g1_result)
       select ${q(L.company_uid)}, ${q(L.briefing_id)}::uuid, ${Number(L.version)}, ${q(L.tier)}, ${q(L.as_of)}::date,
              s.spec::jsonb, h.html, 'PASS'
       from h, s
       where md5(h.html) = ${q(L.html_md5)} and md5(s.spec) = ${q(L.spec_md5)}
         and not exists (select 1 from public.bl4_briefs b where b.briefing_id = ${q(L.briefing_id)}::uuid and b.version = ${Number(L.version)})
       returning id)
update public.briefing_reviews r set bl4_brief_id = ins.id from ins
 where r.id = ${q(L.briefing_review_id)}::uuid
returning ${q(L.company_uid)} as company_uid, ins.id as bl4_brief_id;`);
}
out.push("select extensions.http_reset_curlopt();");
process.stdout.write(out.join("\n\n") + "\n");
