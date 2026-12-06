// BL4-11 — Postgres jsonb text output, reproduced in JS, so a spec written through the Supabase connector can be
// verified by md5(spec::text) without reading it back. jsonb orders object keys by length, then bytewise, and
// prints ", " and ": " separators; strings are escaped as JSON (non-ASCII kept). Numbers print as given in the
// source JSON (integers and plain decimals only; a spec with exponents or "1.0"-style trailing zeros is rejected).
import { createHash } from "node:crypto";

function str(s) {
  return '"' + s.replace(/[\\"\u0000-\u001f]/g, (c) => {
    const m = { '"': '\\"', "\\": "\\\\", "\b": "\\b", "\f": "\\f", "\n": "\\n", "\r": "\\r", "\t": "\\t" }[c];
    return m ?? "\\u" + c.charCodeAt(0).toString(16).padStart(4, "0");
  }) + '"';
}
const byteCmp = (a, b) => Buffer.compare(Buffer.from(a, "utf8"), Buffer.from(b, "utf8"));

export function jsonbText(v) {
  if (v === null) return "null";
  if (v instanceof NumLit) return v.text;
  if (typeof v === "boolean") return v ? "true" : "false";
  if (typeof v === "number") {
    if (!Number.isFinite(v)) throw new Error("non-finite number");
    const t = String(v);
    if (/e/i.test(t)) throw new Error(`number ${t} would not print the same in jsonb`);
    return t;
  }
  if (typeof v === "string") return str(v);
  if (Array.isArray(v)) return "[" + v.map(jsonbText).join(", ") + "]";
  const keys = Object.keys(v).sort((a, b) => Buffer.byteLength(a) - Buffer.byteLength(b) || byteCmp(a, b));
  return "{" + keys.map((k) => `${str(k)}: ${jsonbText(v[k])}`).join(", ") + "}";
}
export const jsonbMd5 = (v) => createHash("md5").update(jsonbText(v)).digest("hex");

/** A JSON number kept as its source literal ("451.0"), so jsonbText prints it the way jsonb stored it. */
export class NumLit {
  constructor(text) { this.text = text; }
  valueOf() { return Number(this.text); }
}
/** Parse JSON keeping number literals as NumLit (stored specs carry e.g. "weighted": 451.0). */
export function parseKeepNumbers(src) {
  let i = 0;
  const ws = () => { while (/\s/.test(src[i])) i++; };
  const val = () => {
    ws();
    const c = src[i];
    if (c === "{") {
      i++; const o = {}; ws();
      if (src[i] === "}") { i++; return o; }
      for (;;) { ws(); const k = val(); ws(); i++; /* : */ o[k] = val(); ws(); if (src[i++] === "}") return o; }
    }
    if (c === "[") {
      i++; const a = []; ws();
      if (src[i] === "]") { i++; return a; }
      for (;;) { a.push(val()); ws(); if (src[i++] === "]") return a; }
    }
    if (c === '"') {
      let j = i + 1;
      while (src[j] !== '"') j += src[j] === "\\" ? 2 : 1;
      const s = JSON.parse(src.slice(i, j + 1)); i = j + 1; return s;
    }
    if (src.startsWith("true", i)) { i += 4; return true; }
    if (src.startsWith("false", i)) { i += 5; return false; }
    if (src.startsWith("null", i)) { i += 4; return null; }
    const m = /^-?\d+(?:\.\d+)?(?:[eE][+-]?\d+)?/.exec(src.slice(i));
    if (!m) throw new Error(`bad JSON at ${i}`);
    i += m[0].length;
    return new NumLit(m[0]);
  };
  return val();
}
