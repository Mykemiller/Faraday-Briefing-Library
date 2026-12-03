#!/usr/bin/env node
// BL4-10 (FDY-581) — G1 for a profile brief spec (US state, Theme, Domain).
//
//   node scripts/bl4/validate-profile.mjs <spec.json> <evidence.json>
//
// Generic dispatcher. It reads spec.profile, loads
//   docs/bl4/profiles/<profile>.schema.json      (extends docs/bl4/brief-spec.schema.json)
//   scripts/bl4/profiles/<profile>.mjs           (export profileChecks, NOT_APPLICABLE)
// then runs the FROZEN company validator (scripts/bl4/validate-spec.mjs) with the profile schema, drops only
// the base blockers the profile declares not applicable, and appends the profile's addendum blockers.
// Same output and exit codes as validate-spec: prints {result, blockers, stats, profile, dropped} and exits 0
// on PASS, 1 on FAIL, 2 on bad input (unreadable files, no spec.profile, unknown profile).
// Module contract: docs/bl4/profiles/README.md. Rules: docs/bl4/profiles/g1-*-addendum.md.

import { existsSync, readFileSync } from "node:fs";
import { dirname, resolve } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";
import { CODES, LIMITS, extractNumbers, schemaErrors, validateSpec, wordCount } from "./validate-spec.mjs";

const HERE = dirname(fileURLToPath(import.meta.url));
export const PROFILE_SCHEMA_DIR = resolve(HERE, "../../docs/bl4/profiles");
export const PROFILE_MODULE_DIR = resolve(HERE, "profiles");
const NAME_RE = /^[a-z][a-z0-9-]*$/;

export function profileSchemaPath(profile) {
  return resolve(PROFILE_SCHEMA_DIR, `${profile}.schema.json`);
}
export function profileModulePath(profile) {
  return resolve(PROFILE_MODULE_DIR, `${profile}.mjs`);
}

/** Load one profile's schema and check module. Throws on an unknown or malformed profile. */
export async function loadProfile(profile) {
  if (typeof profile !== "string" || !NAME_RE.test(profile)) throw new Error(`not a profile name: ${JSON.stringify(profile)}`);
  const sp = profileSchemaPath(profile), mp = profileModulePath(profile);
  if (!existsSync(sp)) throw new Error(`unknown profile ${profile}: no ${sp}`);
  if (!existsSync(mp)) throw new Error(`unknown profile ${profile}: no ${mp}`);
  const schema = JSON.parse(readFileSync(sp, "utf8"));
  const module = await import(pathToFileURL(mp).href);
  if (typeof module.profileChecks !== "function") throw new Error(`${mp} does not export profileChecks`);
  return { profile, schema, module };
}

/** NOT_APPLICABLE entries are a base code, or {code, reason, match} where match (a regex source) limits the
 *  drop to blockers whose message matches it. */
export function notApplicable(module) {
  return (module.NOT_APPLICABLE ?? []).map((e) => (typeof e === "string" ? { code: e, reason: "", match: null } : { match: null, reason: "", ...e }));
}

function isDropped(blocker, na) {
  return na.some((e) => e.code === blocker.code && (!e.match || new RegExp(e.match).test(blocker.message)));
}

/** Helpers handed to profileChecks(spec, evidence, helpers). */
export function makeHelpers(spec, evidence, schema) {
  const sources = new Map((spec?.sources ?? []).map((s) => [s.id, s]));
  const evidenceText = (id) => (typeof evidence?.[id] === "string" ? evidence[id] : "");
  return {
    schema,
    schemaErrors,
    rowErrors: (def, row) => (schema.$defs?.[def] ? schemaErrors(schema.$defs[def], row, schema) : [`no $defs/${def}`]),
    extractNumbers,
    numberKeys: (text) => new Set(extractNumbers(text).map((n) => n.key)),
    wordCount,
    sources,
    evidenceText,
    LIMITS,
    BASE_CODES: CODES,
  };
}

/** Synchronous core, for callers that already loaded the profile. */
export function validateProfileWith(spec, evidence, { profile, schema, module }) {
  const base = validateSpec(spec, evidence, { schema });
  const na = notApplicable(module);
  const dropped = base.blockers.filter((b) => isDropped(b, na));
  const blockers = base.blockers.filter((b) => !isDropped(b, na));
  // schema_invalid ends the base check; the addendum assumes the shape too.
  if (!blockers.some((b) => b.code === "schema_invalid")) {
    const extra = module.profileChecks(spec, evidence, makeHelpers(spec, evidence, schema)) ?? [];
    for (const x of extra) blockers.push({ code: x.code, message: x.detail ?? x.message ?? "" });
  }
  return {
    result: blockers.length ? "FAIL" : "PASS",
    blockers,
    stats: base.stats,
    profile,
    dropped: dropped.map(({ code, message }) => ({ code, message })),
  };
}

/** Validate a profile spec against its evidence. Resolves {result, blockers, stats, profile, dropped}. */
export async function validateProfile(spec, evidence) {
  const loaded = await loadProfile(spec?.profile);
  return validateProfileWith(spec, evidence, loaded);
}

async function main(argv) {
  const [specPath, evidencePath] = argv;
  if (!specPath || !evidencePath) {
    console.error("usage: node scripts/bl4/validate-profile.mjs <spec.json> <evidence.json>");
    return 2;
  }
  let spec, evidence;
  try {
    spec = JSON.parse(readFileSync(specPath, "utf8"));
    evidence = JSON.parse(readFileSync(evidencePath, "utf8"));
  } catch (e) {
    console.error(`cannot read input: ${e.message}`);
    return 2;
  }
  if (!spec || typeof spec.profile !== "string") {
    console.error("spec has no profile; company specs use scripts/bl4/validate-spec.mjs");
    return 2;
  }
  let loaded;
  try {
    loaded = await loadProfile(spec.profile);
  } catch (e) {
    console.error(e.message);
    return 2;
  }
  const verdict = validateProfileWith(spec, evidence, loaded);
  console.log(JSON.stringify(verdict, null, 2));
  return verdict.result === "PASS" ? 0 : 1;
}

if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  main(process.argv.slice(2)).then((code) => { process.exitCode = code; });
}
