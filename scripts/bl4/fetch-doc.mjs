#!/usr/bin/env node
// BL4-04 (FDY-572) — fetch one document for the briefing engine.
//
//   node scripts/bl4/fetch-doc.mjs <url>          # prints {url, status, method, ...} as JSON (text truncated)
//
// Plain fetch first, with an honest User-Agent (no browser impersonation — the BL3-17 rule). If the
// response is blocked (401/403/406/429/451/503 or a bot-challenge page), empty, or JavaScript-only,
// fall back to Firecrawl scrape → markdown. FIRECRAWL_API_KEY is read from the environment and is never
// printed, logged or returned. Without a key the result is method 'unavailable' with the reason, so a
// caller can mark the document unavailable and re-run once the key exists.
//
// Returns {url, finalUrl, status, method: 'plain'|'firecrawl'|'unavailable', text, html, title, reason}.
// `html` is the raw body for a plain fetch and null otherwise; `text` is visible text (plain) or markdown.

import { resolve } from "node:path";
import { fileURLToPath } from "node:url";

export const UA = "FaradayIntelligence/1.0 (research)";
export const FIRECRAWL_URL = process.env.FIRECRAWL_API_URL || "https://api.firecrawl.dev/v2/scrape";
export const MIN_TEXT_CHARS = 200;

const BLOCK_STATUS = new Set([401, 403, 406, 429, 451, 503]);
const CHALLENGE_RE =
  /(just a moment\.\.\.|attention required! \| cloudflare|cf-chl-|checking your browser|captcha|access denied|request unsuccessful\. incapsula|perimeterx|px-captcha|akamai.{0,40}reference)/i;
const JS_ONLY_RE = /(enable javascript|requires javascript|javascript is (?:disabled|required)|<noscript>[^<]{0,200}javascript)/i;

export function htmlToText(html) {
  return String(html ?? "")
    .replace(/<script[\s\S]*?<\/script>/gi, " ")
    .replace(/<style[\s\S]*?<\/style>/gi, " ")
    .replace(/<noscript[\s\S]*?<\/noscript>/gi, " ")
    .replace(/<[^>]+>/g, " ")
    .replace(/&nbsp;/g, " ")
    .replace(/&amp;/g, "&")
    .replace(/&#39;|&apos;/g, "'")
    .replace(/&quot;/g, '"')
    .replace(/\s+/g, " ")
    .trim();
}

export function htmlTitle(html) {
  const m = String(html ?? "").match(/<title[^>]*>([\s\S]*?)<\/title>/i);
  return m ? htmlToText(m[1]) : "";
}

/** Why a plain response needs the fallback, or null when it is usable. */
export function plainVerdict({ status, html, contentType }) {
  if (status == null) return "network_error";
  if (BLOCK_STATUS.has(status)) return `blocked_http_${status}`;
  if (status >= 400) return `http_${status}`;
  const body = String(html ?? "");
  if (contentType && !/html|xml|text|json/i.test(contentType)) return null; // PDFs etc. are usable as-is
  if (CHALLENGE_RE.test(body.slice(0, 20000))) return "bot_challenge";
  const text = htmlToText(body);
  if (text.length < MIN_TEXT_CHARS) return JS_ONLY_RE.test(body) || /<script/i.test(body) ? "javascript_only" : "empty";
  return null;
}

async function plainFetch(url, { fetchImpl, timeoutMs }) {
  const ctl = new AbortController();
  const t = setTimeout(() => ctl.abort(), timeoutMs);
  try {
    const res = await fetchImpl(url, {
      redirect: "follow",
      signal: ctl.signal,
      headers: { "user-agent": UA, accept: "text/html,application/xhtml+xml,application/pdf;q=0.9,*/*;q=0.8" },
    });
    const contentType = res.headers?.get?.("content-type") ?? "";
    const html = /pdf|octet-stream/i.test(contentType) ? "" : await res.text();
    return { status: res.status, finalUrl: res.url || url, html, contentType };
  } catch (e) {
    return { status: null, finalUrl: url, html: "", contentType: "", error: e?.name === "AbortError" ? "timeout" : String(e?.message ?? e) };
  } finally {
    clearTimeout(t);
  }
}

async function firecrawlScrape(url, { fetchImpl, timeoutMs, key }) {
  const ctl = new AbortController();
  const t = setTimeout(() => ctl.abort(), timeoutMs * 3);
  try {
    const res = await fetchImpl(FIRECRAWL_URL, {
      method: "POST",
      signal: ctl.signal,
      headers: { authorization: `Bearer ${key}`, "content-type": "application/json" },
      body: JSON.stringify({ url, formats: ["markdown"], onlyMainContent: false }),
    });
    let body = null;
    try { body = await res.json(); } catch { body = null; }
    if (!res.ok || !body?.success) {
      const msg = String(body?.error ?? body?.message ?? `firecrawl http ${res.status}`).slice(0, 200);
      return { ok: false, reason: res.status === 402 ? "firecrawl_credits_exhausted" : `firecrawl_error: ${msg}` };
    }
    const data = body.data ?? {};
    const meta = data.metadata ?? {};
    return {
      ok: true,
      status: Number(meta.statusCode ?? meta.status_code ?? 200),
      finalUrl: meta.sourceURL ?? meta.url ?? url,
      text: String(data.markdown ?? ""),
      title: String(meta.title ?? meta.ogTitle ?? ""),
    };
  } catch (e) {
    return { ok: false, reason: e?.name === "AbortError" ? "firecrawl_timeout" : "firecrawl_network_error" };
  } finally {
    clearTimeout(t);
  }
}

export async function fetchDoc(url, opts = {}) {
  const fetchImpl = opts.fetchImpl ?? globalThis.fetch;
  const timeoutMs = opts.timeoutMs ?? 20000;
  const key = opts.firecrawlKey !== undefined ? opts.firecrawlKey : process.env.FIRECRAWL_API_KEY;

  const p = await plainFetch(url, { fetchImpl, timeoutMs });
  const why = p.error ? `network_error: ${p.error}` : plainVerdict(p);
  if (!why) {
    const isDoc = /pdf|octet-stream/i.test(p.contentType);
    return { url, finalUrl: p.finalUrl, status: p.status, method: "plain", text: isDoc ? "" : htmlToText(p.html),
      html: isDoc ? null : p.html, title: isDoc ? "" : htmlTitle(p.html), reason: null };
  }
  if (!key) {
    return { url, finalUrl: p.finalUrl, status: p.status, method: "unavailable", text: "", html: null, title: "",
      reason: `${why}; no FIRECRAWL_API_KEY` };
  }
  const f = await firecrawlScrape(url, { fetchImpl, timeoutMs, key });
  if (!f.ok) {
    return { url, finalUrl: p.finalUrl, status: p.status, method: "unavailable", text: "", html: null, title: "", reason: `${why}; ${f.reason}` };
  }
  return { url, finalUrl: f.finalUrl, status: f.status, method: "firecrawl", text: f.text, html: null, title: f.title, reason: why };
}

async function main(argv) {
  const url = argv[0];
  if (!url) {
    console.error("usage: node scripts/bl4/fetch-doc.mjs <url>");
    return 2;
  }
  const r = await fetchDoc(url);
  console.log(JSON.stringify({ ...r, html: r.html ? `[${r.html.length} chars]` : null, text: r.text.slice(0, 1200) }, null, 2));
  return r.method === "unavailable" ? 1 : 0;
}

if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  main(process.argv.slice(2)).then((c) => (process.exitCode = c));
}
