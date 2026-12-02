// BL3-17 (FDY-567): company disclosure links — verified website, SEC identity, IR page, latest annual
// report and investor presentations. Links + metadata only; never document bodies.
//
//   node scripts/companies/disclosures.mjs [--limit 200] [--since-cursor] [--offset N] [--apply]
//                                          [--out docs/ops/bl3-17] [--concurrency 4] [--company <uid>]
//
// Order: companies with company_signal_rollup.mentions_30d > 0 by mentions_30d desc, artifact_count
// desc, then everyone else. DRY RUN BY DEFAULT: writes proposed.csv / review.csv / summary.json under
// --out and touches nothing in Supabase. --apply writes companies (empty columns only), company_cik
// (new, unambiguous matches) and company_disclosures (upsert on company_uid,url), advances the cursor
// after every company and writes one automation_health_log row.
//
// Evidence sources, in order (docs/ops/bl3-17/README.md has the rules):
//   website  — SEC submissions "website" (needs SEC_USER_AGENT) → Wikidata P856 (exact-label match) →
//              company_url_probe_log origin. Accepted only after a fetch returns 200 and the page title /
//              og:site_name / application-name / first <h1> names the company.
//   CIK      — company_cik (existing) → ticker exact in sec_cik_ticker → Wikidata P5531 corroborated by
//              sec_cik_ticker → unique normalised-name match with a US (or empty-and-ticker-corroborated)
//              country. Anything else → review.csv.
//   SEC filings / SEC annual reports are NOT copied: sec_filings is refreshed daily by pg_cron and
//              v_company_disclosure_links reads it live. A new company_cik row enrols the issuer there.
//   IR page, non-SEC annual report, presentations — from the verified homepage's own links only.

import { mkdirSync, writeFileSync, readFileSync, existsSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

export const CRAWLER_ID = 'company-disclosures_v0.1';
// Measured 2026-12-01: a URL inside the UA trips several CDN bot rules (equinix.com 403s with it, 200 without).
export const UA = 'FaradayIntelligence/1.0 (research)';
const HERE = dirname(fileURLToPath(import.meta.url));
const REPO = join(HERE, '..', '..');

// ───────────────────────────── pure helpers (unit-tested) ─────────────────────────────

const SUFFIXES = [
  'incorporated', 'inc', 'corporation', 'corp', 'company', 'co', 'limited', 'ltd', 'plc', 'llc', 'lp', 'llp',
  'sa', 'ag', 'nv', 'bv', 'se', 'spa', 'asa', 'ab', 'oyj', 'kk', 'gmbh', 'holdings', 'holding', 'group',
  'the', 'class a', 'class b', 'ord', 'adr', 'ads', 'de', 'tbk', 'bhd', 'berhad', 'pte',
];
const SUFFIX_RE = new RegExp(`\\b(${SUFFIXES.map((s) => s.replace(' ', '\\s+')).join('|')})\\b`, 'g');

/** Lower-case, strip accents/punctuation and legal suffixes. "TeraWulf Inc." → "terawulf". */
export function normalizeName(name) {
  if (!name) return '';
  let s = String(name).normalize('NFKD').replace(/[̀-ͯ]/g, '').toLowerCase();
  s = s.replace(/&/g, ' and ').replace(/[^a-z0-9]+/g, ' ');
  s = s.replace(SUFFIX_RE, ' ').replace(/\s+/g, ' ').trim();
  return s;
}

/** True when `text` names the company: every token of the normalised name appears, in order, as words. */
export function textNamesCompany(text, names) {
  const normText = normalizeName(text);
  const hay = ` ${normText} `;
  const toks = normText.split(' ').filter(Boolean);
  for (const n of names) {
    const norm = normalizeName(n);
    if (!norm) continue;
    if (hay.includes(` ${norm} `)) return true;
    // "SK hynix" vs "SKhynix", "Tera Wulf" vs "TeraWulf": a run of whole tokens on one side equals the
    // other side with spaces removed. Never a bare substring ("Intel" must not match "Intelligent").
    const compact = norm.replace(/\s+/g, '');
    if (compact.length < 4) continue;
    for (let i = 0; i < toks.length; i++) {
      let acc = '';
      for (let j = i; j < toks.length && acc.length < compact.length; j++) {
        acc += toks[j];
        if (acc === compact) return true;
      }
    }
  }
  return false;
}

/** Pick one value from candidates; >1 distinct value ⇒ ambiguous. */
export function pickUnique(values) {
  const distinct = [...new Set(values.filter(Boolean))];
  if (distinct.length === 0) return { status: 'none' };
  if (distinct.length === 1) return { status: 'match', value: distinct[0] };
  return { status: 'ambiguous', values: distinct };
}

/** https://host/ — scheme + host only, no path, query or fragment. Null for non-http(s). */
export function canonicalHomepage(url) {
  try {
    const raw = String(url).trim();
    if (!/^https?:\/\//i.test(raw) && (/^[a-z][a-z0-9+.-]*:/i.test(raw) || raw.includes('@'))) return null;
    const u = new URL(/^https?:\/\//i.test(raw) ? raw : `https://${raw}`);
    if (!/^https?:$/.test(u.protocol) || !u.hostname.includes('.')) return null;
    return `https://${u.hostname.toLowerCase()}`;
  } catch {
    return null;
  }
}

const SECOND_LEVEL = new Set(['co', 'com', 'net', 'org', 'ne', 'or', 'ac', 'gov', 'edu']);
/** example.co.uk → example.co.uk ; www.ir.example.com → example.com */
export function registrableDomain(host) {
  const parts = String(host).toLowerCase().replace(/^www\./, '').split('.');
  if (parts.length <= 2) return parts.join('.');
  const n = parts.length;
  if (parts[n - 1].length === 2 && SECOND_LEVEL.has(parts[n - 2])) return parts.slice(n - 3).join('.');
  return parts.slice(n - 2).join('.');
}

export function extractTitleSignals(html) {
  const pick = (re) => (html.match(re)?.[1] ?? '').replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim();
  const meta = (name) =>
    pick(new RegExp(`<meta[^>]+(?:property|name)=["']${name}["'][^>]*content=["']([^"']*)["']`, 'i')) ||
    pick(new RegExp(`<meta[^>]+content=["']([^"']*)["'][^>]*(?:property|name)=["']${name}["']`, 'i'));
  return {
    title: decodeEntities(pick(/<title[^>]*>([\s\S]*?)<\/title>/i)),
    siteName: decodeEntities(meta('og:site_name')),
    appName: decodeEntities(meta('application-name')),
    ogTitle: decodeEntities(meta('og:title')),
    h1: decodeEntities(pick(/<h1[^>]*>([\s\S]*?)<\/h1>/i)),
  };
}

function decodeEntities(s) {
  return s.replace(/&amp;/g, '&').replace(/&#39;|&apos;/g, "'").replace(/&quot;/g, '"').replace(/&nbsp;/g, ' ')
    .replace(/&#(\d+);/g, (_, d) => String.fromCharCode(Number(d)));
}

/**
 * The website rule (decision 5). `res` = { status, finalUrl, html }. Returns
 * { ok, confidence, url, reason }. high: title / og:site_name / application-name / og:title names the
 * company; medium: only the first <h1>. Anything else is not ok.
 */
export function verifyHomepage(res, names) {
  if (!res || res.status !== 200) return { ok: false, reason: `http ${res?.status ?? 'error'}` };
  const url = canonicalHomepage(res.finalUrl);
  if (!url) return { ok: false, reason: 'bad final url' };
  const t = extractTitleSignals(res.html ?? '');
  if ([t.title, t.siteName, t.appName, t.ogTitle].some((x) => x && textNamesCompany(x, names)))
    return { ok: true, confidence: 'high', url, reason: 'title' };
  if (t.h1 && textNamesCompany(t.h1, names)) return { ok: true, confidence: 'medium', url, reason: 'h1' };
  return { ok: false, reason: `page does not name company (title="${t.title.slice(0, 80)}")` };
}

/**
 * Decision 10: never overwrite a non-empty value. Returns { set, disagreements } where `set` holds
 * only columns that are empty today and `disagreements` lists columns whose existing value differs.
 */
export function planCompanyUpdate(existing, verified) {
  const set = {};
  const disagreements = [];
  for (const [col, val] of Object.entries(verified)) {
    if (val == null || val === '') continue;
    const cur = existing?.[col];
    if (cur == null || String(cur).trim() === '') set[col] = val;
    else if (!sameValue(col, cur, val)) disagreements.push({ column: col, existing: cur, verified: val });
  }
  return { set, disagreements };
}

function sameValue(col, a, b) {
  if (col === 'website_url' || col === 'ir_url') {
    const ha = canonicalHomepage(String(a));
    const hb = canonicalHomepage(String(b));
    return Boolean(ha && hb && registrableDomain(new URL(ha).hostname) === registrableDomain(new URL(hb).hostname));
  }
  return String(a).trim().toUpperCase() === String(b).trim().toUpperCase();
}

const MONTHS = ['jan', 'feb', 'mar', 'apr', 'may', 'jun', 'jul', 'aug', 'sep', 'oct', 'nov', 'dec'];
/** Best date in a link's text + href: { date: 'YYYY-MM-DD'|null, year, precision }. */
export function extractDocDate(text) {
  const s = String(text).toLowerCase();
  let m = s.match(/(20\d{2})[-_/.](0[1-9]|1[0-2])[-_/.](0[1-9]|[12]\d|3[01])/);
  if (m) return { date: `${m[1]}-${m[2]}-${m[3]}`, year: +m[1], precision: 'day' };
  m = s.match(/\b(\d{1,2})\s+(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.?\s+(20\d{2})/);
  if (m) return { date: `${m[3]}-${pad(MONTHS.indexOf(m[2]) + 1)}-${pad(+m[1])}`, year: +m[3], precision: 'day' };
  m = s.match(/\b(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.?\s+(\d{1,2}),?\s+(20\d{2})/);
  if (m) return { date: `${m[3]}-${pad(MONTHS.indexOf(m[1]) + 1)}-${pad(+m[2])}`, year: +m[3], precision: 'day' };
  m = s.match(/\b(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*[\s_-]*(20\d{2})/);
  if (m) return { date: `${m[2]}-${pad(MONTHS.indexOf(m[1]) + 1)}-01`, year: +m[2], precision: 'month' };
  m = s.match(/\bq([1-4])[\s_-]*(?:fy)?[\s_-]*(20\d{2})|\b(20\d{2})[\s_-]*q([1-4])\b/);
  if (m) {
    const q = +(m[1] ?? m[4]);
    const y = +(m[2] ?? m[3]);
    return { date: `${y}-${pad(q * 3)}-01`, year: y, precision: 'quarter' };
  }
  m = s.match(/(?:^|[^0-9])(20[0-3]\d)(?:[^0-9]|$)/);
  if (m) return { date: null, year: +m[1], precision: 'year' };
  return { date: null, year: null, precision: null };
}
const pad = (n) => String(n).padStart(2, '0');

export const ANNUAL_RE = /annual[\s_-]*(?:and[\s_-]*sustainability[\s_-]*)?report|integrated[\s_-]*report|universal[\s_-]*registration[\s_-]*document|annual[\s_-]*financial[\s_-]*report|\b20-?f\b|\b10-?k\b/i;
export const PRESENTATION_RE = /presentation|investor[\s_-]*day|capital[\s_-]*markets?[\s_-]*day|earnings[\s_-]*(?:slides|deck)|investor[\s_-]*deck|results[\s_-]*slides/i;
export const IR_LINK_RE = /investor|\bir\b|shareholder|aktion|actionnaire|inversionist|投資家|투자/i;

/** Classify one anchor. Returns 'annual_report' | 'investor_presentation' | null. */
export function classifyDocLink(text, href) {
  const s = `${text} ${decodeURIComponent(String(href)).replace(/[/_.-]/g, ' ')}`;
  if (/sustainab|esg|proxy|governance|code of conduct|quarterly/i.test(s) && !/annual[\s_-]*report/i.test(s) && !PRESENTATION_RE.test(s)) return null;
  if (ANNUAL_RE.test(s)) return 'annual_report';
  if (PRESENTATION_RE.test(s)) return 'investor_presentation';
  return null;
}

export function extractLinks(html, baseUrl) {
  const out = [];
  const re = /<a\b[^>]*href=["']([^"'#]+)["'][^>]*>([\s\S]*?)<\/a>/gi;
  let m;
  while ((m = re.exec(html ?? ''))) {
    try {
      const url = new URL(decodeEntities(m[1]), baseUrl).toString();
      if (!/^https?:/.test(url)) continue;
      const text = decodeEntities(m[2].replace(/<[^>]+>/g, ' ')).replace(/\s+/g, ' ').trim();
      const aria = (m[0].match(/(?:aria-label|title)=["']([^"']+)["']/i)?.[1] ?? '').trim();
      out.push({ url, text: text || aria });
    } catch { /* bad href */ }
  }
  return out;
}

/** "AVGO — NASDAQ" / "SU (Euronext)" / "NYSE: ETR" → "AVGO" / "SU" / "ETR". */
export function cleanTicker(t) {
  if (!t) return null;
  const s = String(t).trim().replace(/^[A-Za-z ]+:\s*/, '');
  const m = s.match(/^[A-Za-z0-9][A-Za-z0-9.\-]*/);
  return m ? m[0].toUpperCase() : null;
}

// CIK, stock exchange, ticker, industry, HQ location, employees, founded by, revenue, legal form, parent org.
export const ORG_PROPS = ['P5531', 'P414', 'P249', 'P452', 'P159', 'P1128', 'P112', 'P2139', 'P1454', 'P749'];

/** Wikidata: candidate entities whose label/alias normalises to the company name. */
export function wikidataCandidates(entities, names) {
  const want = new Set(names.map(normalizeName).filter(Boolean));
  const out = [];
  for (const e of Object.values(entities ?? {})) {
    const labels = [e.labels?.en?.value, ...(e.aliases?.en ?? []).map((a) => a.value)].filter(Boolean);
    if (!labels.some((l) => want.has(normalizeName(l)))) continue;
    const claims = e.claims ?? {};
    // Organisation evidence: a same-named software project or place must not win (dry run 2 matched
    // "Snowflake" to snowflake.torproject.org). Require at least one company-shaped property.
    if (!ORG_PROPS.some((pid) => (claims[pid] ?? []).length)) continue;
    const best = (pid) => {
      const st = (claims[pid] ?? []).filter((c) => c.rank !== 'deprecated');
      const pref = st.find((c) => c.rank === 'preferred') ?? st[0];
      return pref;
    };
    const website = (claims.P856 ?? []).filter((c) => c.rank !== 'deprecated')
      .map((c) => c.mainsnak?.datavalue?.value).filter(Boolean);
    const exch = best('P414');
    out.push({
      qid: e.id,
      label: e.labels?.en?.value,
      websites: website,
      cik: best('P5531')?.mainsnak?.datavalue?.value ?? null,
      exchangeQid: exch?.mainsnak?.datavalue?.value?.id ?? null,
      ticker: cleanTicker(exch?.qualifiers?.P249?.[0]?.datavalue?.value ?? best('P249')?.mainsnak?.datavalue?.value ?? null),
      country: best('P17')?.mainsnak?.datavalue?.value?.id ?? null,
    });
  }
  return out;
}

/**
 * CIK resolution (decision 4). Inputs: company, existing CIK (or null), wikidata pick, SEC ticker index
 * Map<TICKER, [{cik,title_norm}]>, SEC name index Map<title_norm, [cik]>, SEC cik index Map<cik,{title_norm,tickers}>.
 * Returns { status: 'existing'|'match'|'ambiguous'|'none', cik, method, confidence, reason }.
 */
export function resolveCik({ company, existingCik, wd, byTicker, byName, byCik }) {
  if (existingCik) return { status: 'existing', cik: existingCik };
  const norm = normalizeName(company.canonical_name);
  const country = (company.hq_country || company.domicile_country || '').toUpperCase();
  const tickers = [company.ticker, wd?.ticker].filter(Boolean).map((t) => String(t).toUpperCase().replace(/^[A-Z]+:/, ''));
  for (const t of new Set(tickers)) {
    const hits = byTicker.get(t) ?? [];
    const ciks = [...new Set(hits.map((h) => h.cik))];
    if (ciks.length === 1) {
      const nameOk = hits.some((h) => h.title_norm && (h.title_norm === norm || textNamesCompany(h.title_norm, [company.canonical_name])));
      if (nameOk) return { status: 'match', cik: ciks[0], method: 'sec_cik_ticker_exact', confidence: 'high', reason: `ticker ${t}` };
      if (wd?.cik && Number(wd.cik) === ciks[0])
        return { status: 'match', cik: ciks[0], method: 'sec_cik_ticker_exact', confidence: 'high', reason: `ticker ${t} + wikidata P5531` };
      return { status: 'ambiguous', reason: `ticker ${t} → CIK ${ciks[0]} but SEC title "${hits[0].title_norm}" does not name company` };
    }
    if (ciks.length > 1) return { status: 'ambiguous', reason: `ticker ${t} → ${ciks.length} CIKs` };
  }
  if (wd?.cik) {
    const cik = Number(wd.cik);
    const rec = byCik.get(cik);
    if (rec && (rec.title_norm === norm || textNamesCompany(rec.title_norm, [company.canonical_name])))
      return { status: 'match', cik, method: 'name_exact_suffix_stripped', confidence: 'high', reason: `wikidata P5531 ${cik} + SEC title` };
    if (rec) return { status: 'ambiguous', reason: `wikidata CIK ${cik} SEC title "${rec.title_norm}" does not name company` };
  }
  const nameHits = norm ? byName.get(norm) ?? [] : [];
  if (nameHits.length === 1) {
    if (country === 'US') return { status: 'match', cik: nameHits[0], method: 'name_exact_suffix_stripped', confidence: 'medium', reason: 'unique SEC name, US' };
    return { status: 'ambiguous', reason: `unique SEC name match CIK ${nameHits[0]} but country "${country || 'unknown'}" not confirmed` };
  }
  if (nameHits.length > 1) return { status: 'ambiguous', reason: `${nameHits.length} SEC names match "${norm}"` };
  return { status: 'none' };
}

export function parseArgs(argv) {
  const a = { limit: 200, apply: false, sinceCursor: false, offset: 0, out: join(REPO, 'docs/ops/bl3-17'), concurrency: 4, company: null };
  for (let i = 0; i < argv.length; i++) {
    const k = argv[i];
    if (k === '--apply') a.apply = true;
    else if (k === '--dry-run') a.apply = false;
    else if (k === '--since-cursor') a.sinceCursor = true;
    else if (k === '--limit') a.limit = Number(argv[++i]);
    else if (k === '--offset') a.offset = Number(argv[++i]);
    else if (k === '--out') a.out = argv[++i];
    else if (k === '--concurrency') a.concurrency = Number(argv[++i]);
    else if (k === '--company') a.company = argv[++i];
    else throw new Error(`unknown flag ${k}`);
  }
  if (!(a.limit > 0)) throw new Error('--limit must be > 0');
  return a;
}

/** Cursor = index into the ordered work list + last company_uid (for drift detection). */
export function readCursor(path) {
  if (!existsSync(path)) return { index: 0, last_uid: null };
  try { return JSON.parse(readFileSync(path, 'utf8')); } catch { return { index: 0, last_uid: null }; }
}
export function writeCursor(path, cur) {
  mkdirSync(dirname(path), { recursive: true });
  writeFileSync(path, JSON.stringify(cur, null, 2) + '\n');
}
/** Resume position: if the uid at cursor.index-1 moved (list re-ordered), resume after its new position. */
export function resumeIndex(order, cur) {
  if (!cur?.last_uid) return cur?.index ?? 0;
  const at = order.indexOf(cur.last_uid);
  return at >= 0 ? at + 1 : cur.index ?? 0;
}

export function orderWork(companies, rollup) {
  const r = new Map(rollup.map((x) => [x.company_uid, x]));
  return [...companies].sort((a, b) => {
    const ra = r.get(a.company_uid) ?? {};
    const rb = r.get(b.company_uid) ?? {};
    const ma = ra.mentions_30d ?? 0;
    const mb = rb.mentions_30d ?? 0;
    if ((ma > 0) !== (mb > 0)) return ma > 0 ? -1 : 1;
    if (mb !== ma) return mb - ma;
    if ((rb.artifact_count ?? 0) !== (ra.artifact_count ?? 0)) return (rb.artifact_count ?? 0) - (ra.artifact_count ?? 0);
    return a.company_uid < b.company_uid ? -1 : 1;
  });
}

/** Idempotent in-memory upsert keyed on (company_uid,url) — mirrors the table's unique constraint. */
export function upsertRows(store, rows) {
  for (const r of rows) store.set(`${r.company_uid}\u0000${r.url}`, { ...(store.get(`${r.company_uid}\u0000${r.url}`) ?? {}), ...r });
  return store;
}

export function toCsv(rows, cols) {
  const esc = (v) => {
    const s = v == null ? '' : typeof v === 'object' ? JSON.stringify(v) : String(v);
    return /[",\n]/.test(s) ? `"${s.replace(/"/g, '""')}"` : s;
  };
  return [cols.join(','), ...rows.map((r) => cols.map((c) => esc(r[c])).join(','))].join('\n') + '\n';
}

// ───────────────────────────── network ─────────────────────────────

function limiter(rps) {
  let next = 0;
  return async () => {
    const now = Date.now();
    const wait = Math.max(0, next - now);
    next = Math.max(now, next) + 1000 / rps;
    if (wait) await new Promise((r) => setTimeout(r, wait));
  };
}

async function fetchWithRetry(url, { gate, headers = {}, timeoutMs = 15000, method = 'GET', tries = 3 } = {}) {
  for (let i = 0; i < tries; i++) {
    if (gate) await gate();
    try {
      const res = await fetch(url, { method, headers: { 'user-agent': UA, accept: 'text/html,application/json;q=0.9,*/*;q=0.8', ...headers }, redirect: 'follow', signal: AbortSignal.timeout(timeoutMs) });
      if ((res.status === 429 || res.status >= 500) && i < tries - 1) {
        const ra = Number(res.headers.get('retry-after'));
        await new Promise((r) => setTimeout(r, (ra > 0 ? ra : 2 ** i) * 1000));
        continue;
      }
      return res;
    } catch (e) {
      if (i === tries - 1) return { status: 0, error: String(e?.message ?? e), url, headers: new Map() };
      await new Promise((r) => setTimeout(r, 1000 * 2 ** i));
    }
  }
}

async function fetchHtml(url, opts = {}) {
  const res = await fetchWithRetry(url, { ...opts, tries: 2 });
  if (!res || !res.status) return { status: 0, finalUrl: url, html: '', error: res?.error };
  const ct = res.headers.get?.('content-type') ?? '';
  let html = '';
  if (/html|xml|text/i.test(ct) || !ct) {
    const buf = await res.arrayBuffer().catch(() => new ArrayBuffer(0));
    html = new TextDecoder('utf-8').decode(buf.slice(0, 1_500_000));
  } else {
    await res.body?.cancel?.().catch(() => {});
  }
  return { status: res.status, finalUrl: res.url || url, html, contentType: ct };
}

async function linkStatus(url, gate) {
  let res = await fetchWithRetry(url, { gate, method: 'HEAD', tries: 2, timeoutMs: 12000 });
  if (!res?.status || res.status === 405 || res.status === 403 || res.status === 404) {
    res = await fetchWithRetry(url, { gate, method: 'GET', tries: 1, timeoutMs: 15000, headers: { range: 'bytes=0-1023' } });
    await res?.body?.cancel?.().catch(() => {});
  } else {
    await res?.body?.cancel?.().catch(() => {});
  }
  const s = res?.status ?? 0;
  return s === 206 ? 200 : s;
}

const wdGate = limiter(4);
const secGate = limiter(8);
const webGate = limiter(10);

async function wikidataLookup(names) {
  const ids = new Set();
  for (const n of names.slice(0, 2)) {
    const u = `https://www.wikidata.org/w/api.php?action=wbsearchentities&format=json&language=en&type=item&limit=7&search=${encodeURIComponent(n)}`;
    const res = await fetchWithRetry(u, { gate: wdGate });
    if (res?.status !== 200) continue;
    const j = await res.json().catch(() => null);
    for (const s of j?.search ?? []) ids.add(s.id);
  }
  if (!ids.size) return {};
  const u = `https://www.wikidata.org/w/api.php?action=wbgetentities&format=json&props=labels|aliases|claims&languages=en&ids=${[...ids].join('|')}`;
  const res = await fetchWithRetry(u, { gate: wdGate });
  if (res?.status !== 200) return {};
  return (await res.json().catch(() => null))?.entities ?? {};
}

const labelCache = new Map();
async function wikidataLabel(qid) {
  if (!qid) return null;
  if (labelCache.has(qid)) return labelCache.get(qid);
  const res = await fetchWithRetry(`https://www.wikidata.org/w/api.php?action=wbgetentities&format=json&props=labels&languages=en&ids=${qid}`, { gate: wdGate });
  const j = res?.status === 200 ? await res.json().catch(() => null) : null;
  const label = j?.entities?.[qid]?.labels?.en?.value ?? null;
  labelCache.set(qid, label);
  return label;
}

async function secSubmissions(cik, secUa) {
  const u = `https://data.sec.gov/submissions/CIK${String(cik).padStart(10, '0')}.json`;
  const res = await fetchWithRetry(u, { gate: secGate, headers: { 'user-agent': secUa, accept: 'application/json' } });
  if (res?.status !== 200) return null;
  return res.json().catch(() => null);
}

async function findIrPage(home, homeRes) {
  const host = new URL(home).hostname;
  const reg = registrableDomain(host);
  const sameSite = (u) => { try { return registrableDomain(new URL(u).hostname) === reg; } catch { return false; } };
  const links = extractLinks(homeRes.html, homeRes.finalUrl).filter((l) => sameSite(l.url) && IR_LINK_RE.test(`${l.text} ${l.url}`) && !/careers|jobs|privacy|cookie/i.test(l.url));
  const byPath = links.map((l) => l.url.split('#')[0]).sort((a, b) => new URL(a).pathname.length - new URL(b).pathname.length);
  const cands = [...new Set([...byPath, `https://investors.${reg}`, `https://ir.${reg}`, `https://investor.${reg}`, `${home}/investors`, `${home}/investor-relations`])];
  for (const u of cands.slice(0, 7)) {
    const r = await fetchHtml(u, { gate: webGate });
    if (r.status === 200 && /investor|shareholder|annual report|financial results/i.test(r.html.slice(0, 400000)))
      return { url: r.finalUrl.split('#')[0], res: r };
  }
  return null;
}

async function harvestIrDocs(ir) {
  const reg = registrableDomain(new URL(ir.url).hostname);
  const sameSite = (u) => { try { return registrableDomain(new URL(u).hostname) === reg; } catch { return false; } };
  const pages = [ir.res];
  const sub = extractLinks(ir.res.html, ir.res.finalUrl)
    .filter((l) => sameSite(l.url) && /report|presentation|events|financial|results|annual|publication|filings|documents/i.test(`${l.text} ${l.url}`) && !/\.pdf(\?|$)/i.test(l.url))
    .map((l) => l.url.split('#')[0]);
  for (const u of [...new Set(sub)].slice(0, 4)) {
    const r = await fetchHtml(u, { gate: webGate });
    if (r.status === 200) pages.push(r);
  }
  const found = new Map();
  for (const p of pages) {
    for (const l of extractLinks(p.html, p.finalUrl)) {
      const type = classifyDocLink(l.text, l.url);
      if (!type) continue;
      if (!sameSite(l.url) && !/q4cdn|q4inc|cloudfront|amazonaws|azureedge|gcs-web|investis|notified|eqs-|euroland|mziq|globenewswire|businesswire/i.test(l.url)) continue;
      const d = extractDocDate(`${l.text} ${l.url}`);
      const key = l.url;
      if (!found.has(key)) found.set(key, { type, url: l.url, title: (l.text || l.url.split('/').pop()).slice(0, 240), ...d });
    }
  }
  return [...found.values()];
}

// ───────────────────────────── per company ─────────────────────────────

export async function processCompany(c, ctx) {
  const names = [c.canonical_name, ...(ctx.aliases.get(c.company_uid) ?? [])].filter(Boolean);
  const out = { company_uid: c.company_uid, name: c.canonical_name, ownership: c.ownership_public_private, mentions_30d: ctx.rollup.get(c.company_uid)?.mentions_30d ?? 0 };
  const review = [];
  const verified = {};
  const evidence = [];

  // Wikidata
  let wd = null;
  try {
    const ents = await wikidataLookup(names);
    const cands = wikidataCandidates(ents, names);
    const withSite = cands.filter((x) => x.websites.length || x.cik);
    if (withSite.length === 1) wd = withSite[0];
    else if (withSite.length > 1) {
      const dom = (w) => { const h = canonicalHomepage(w); return h ? registrableDomain(new URL(h).hostname) : null; };
      const sites = pickUnique(withSite.flatMap((x) => x.websites.map(dom)));
      if (sites.status === 'match') wd = withSite[0];
      else {
        // Disambiguate by evidence, never by rank: keep the entities whose own website verifies (200 + page
        // names the company). Exactly one verifying registrable domain ⇒ that entity; otherwise review.
        const verifiedBy = [];
        for (const x of withSite.slice(0, 5)) {
          for (const w of x.websites.slice(0, 2)) {
            const home = canonicalHomepage(w);
            if (!home) continue;
            const v = verifyHomepage(await fetchHtml(home, { gate: webGate }), names);
            if (v.ok && v.confidence === 'high') { verifiedBy.push({ x, d: dom(v.url) }); break; }
          }
        }
        const doms = pickUnique(verifiedBy.map((v) => v.d));
        if (doms.status === 'match') { wd = verifiedBy[0].x; evidence.push(`wikidata disambiguated by verified site ${doms.value}`); }
      }
      if (!wd) review.push({ field: 'wikidata', reason: `${withSite.length} Wikidata entities named "${c.canonical_name}" (${withSite.map((x) => x.qid).join(' ')})`, candidates: withSite.map((x) => `${x.qid}:${x.websites[0] ?? ''}`).join(' | ') });
    }
  } catch (e) { evidence.push(`wikidata error ${e?.message ?? e}`); }
  if (wd) evidence.push(`wikidata ${wd.qid}`);

  // CIK
  const existingCik = ctx.cik.get(c.company_uid) ?? null;
  const cikRes = resolveCik({ company: c, existingCik, wd, byTicker: ctx.byTicker, byName: ctx.byName, byCik: ctx.byCik });
  out.cik_status = cikRes.status;
  out.sec_cik = cikRes.cik ? String(cikRes.cik).padStart(10, '0') : '';
  if (cikRes.status === 'match') out.new_cik = { company_uid: c.company_uid, cik: cikRes.cik, matched_name: ctx.byCik.get(Number(cikRes.cik))?.title ?? null, confidence: cikRes.confidence, method: cikRes.method, evidence: { source: CRAWLER_ID, reason: cikRes.reason, wikidata: wd?.qid ?? null } };
  if (cikRes.status === 'ambiguous') review.push({ field: 'sec_cik', reason: cikRes.reason });

  // SEC submissions (website/exchange) — only with a declared User-Agent (decision 3).
  let subm = null;
  const cikForSec = cikRes.cik ?? null;
  if (cikForSec && ctx.secUa) subm = await secSubmissions(cikForSec, ctx.secUa);
  else if (cikForSec && !ctx.secUa) ctx.stats.sec_blocked++;

  // Website
  const siteCands = [];
  if (c.website_url) siteCands.push({ url: c.website_url, src: 'existing' });
  if (subm?.website) siteCands.push({ url: subm.website, src: 'sec_submissions' });
  for (const w of wd?.websites ?? []) siteCands.push({ url: w, src: 'wikidata' });
  const probe = ctx.probe.get(c.company_uid);
  if (probe) siteCands.push({ url: probe, src: 'url_probe_log' });
  let site = null;
  const tried = new Set();
  for (const sc of siteCands) {
    const home = canonicalHomepage(sc.url);
    if (!home || tried.has(home)) continue;
    tried.add(home);
    const res = await fetchHtml(home, { gate: webGate });
    const v = verifyHomepage(res, names);
    if (v.ok) { site = { ...v, src: sc.src, res }; break; }
    evidence.push(`${sc.src} ${home}: ${v.reason}`);
  }
  if (site) {
    if (site.confidence === 'high' || site.src === 'existing') verified.website_url = site.url;
    else review.push({ field: 'website_url', reason: `only <h1> names company (${site.src})`, candidates: site.url });
  } else if (siteCands.length) review.push({ field: 'website_url', reason: 'no candidate verified', candidates: evidence.filter((e) => /https?:/.test(e)).join(' | ') });
  out.website_src = site?.src ?? '';
  out.website_verify = site?.reason ?? '';

  // Ticker / exchange (Public only; never invent)
  const isPublic = c.ownership_public_private === 'Public';
  if (isPublic) {
    const secTicker = subm?.tickers?.[0] ?? null;
    const tick = secTicker ?? wd?.ticker ?? null;
    if (tick) verified.ticker = String(tick).toUpperCase();
    const exch = subm?.exchanges?.[0] ?? (wd?.exchangeQid ? await wikidataLabel(wd.exchangeQid) : null);
    if (exch) verified.exchange = exch;
  }

  // IR page + documents (from the verified homepage only)
  const docs = [];
  if (site && (isPublic || out.new_cik || existingCik)) {
    const ir = await findIrPage(site.url, site.res);
    if (ir) {
      verified.ir_url = ir.url;
      const found = await harvestIrDocs(ir);
      const hasSecAnnual = Boolean(existingCik || out.new_cik) && ctx.secAnnual.has(c.company_uid);
      const annual = found.filter((d) => d.type === 'annual_report' && d.year).sort((a, b) => (b.year - a.year) || ((b.date ?? '') > (a.date ?? '') ? 1 : -1));
      const pres = found.filter((d) => d.type === 'investor_presentation' && (d.date || d.year)).sort((a, b) => ((b.date ?? `${b.year}-00`) > (a.date ?? `${a.year}-00`) ? 1 : -1));
      const picks = [];
      if (!hasSecAnnual && annual[0]) picks.push(annual[0]);
      picks.push(...pres.slice(0, 4));
      for (const d of picks) {
        const st = await linkStatus(d.url, webGate);
        if (st !== 200) { evidence.push(`doc ${st} ${d.url}`); continue; }
        docs.push({
          company_uid: c.company_uid, doc_type: d.type, form_type: null, title: d.title, url: d.url,
          filed_at: d.date, period_end: null, fiscal_year: d.year, publisher: c.canonical_name, source: 'company_ir',
          http_status: st, verified_at: new Date().toISOString(), confidence: d.precision === 'day' ? 'high' : 'medium',
        });
      }
    }
  }

  const plan = planCompanyUpdate(c, verified);
  for (const d of plan.disagreements) review.push({ field: d.column, reason: 'verified value differs from existing (not overwritten)', candidates: `${d.existing} ≠ ${d.verified}` });
  return { out, set: plan.set, verified, docs, review, evidence };
}

// ───────────────────────────── IO ─────────────────────────────

async function pageAll(sb, table, cols, filter) {
  const rows = [];
  for (let from = 0; ; from += 1000) {
    let q = sb.from(table).select(cols).range(from, from + 999);
    if (filter) q = filter(q);
    const { data, error } = await q;
    if (error) throw new Error(`${table}: ${error.message}`);
    rows.push(...data);
    if (data.length < 1000) break;
  }
  return rows;
}

const COMPANY_COLS = 'company_uid,canonical_name,name_normalized,ownership_public_private,ticker,website_url,hq_country,domicile_country,review_state';

async function loadContext(sb) {
  const [companies, rollup, cik, tick, probe, aliases] = await Promise.all([
    // ir_url / exchange arrive with migration 20261201203401; a dry run before it is applied still works.
    pageAll(sb, 'companies', `${COMPANY_COLS},ir_url,exchange`).catch((e) =>
      /ir_url|exchange/.test(String(e?.message)) ? pageAll(sb, 'companies', COMPANY_COLS) : Promise.reject(e)),
    pageAll(sb, 'company_signal_rollup', 'company_uid,mentions_30d,artifact_count'),
    pageAll(sb, 'company_cik', 'company_uid,cik,confidence'),
    pageAll(sb, 'sec_cik_ticker', 'cik,ticker,sec_title,title_norm'),
    pageAll(sb, 'company_url_probe_log', 'company_uid,outcome,origin_url,origin_status', (q) => q.eq('outcome', 'found')),
    pageAll(sb, 'company_aliases', 'company_uid,alias_raw', (q) => q.eq('approved', true)).catch(() => []),
  ]);
  const byTicker = new Map();
  const byName = new Map();
  const byCik = new Map();
  for (const t of tick) {
    const tn = normalizeName(t.sec_title);
    const T = String(t.ticker ?? '').toUpperCase();
    if (T) byTicker.set(T, [...(byTicker.get(T) ?? []), { cik: Number(t.cik), title_norm: tn }]);
    if (tn) byName.set(tn, [...new Set([...(byName.get(tn) ?? []), Number(t.cik)])]);
    byCik.set(Number(t.cik), { title_norm: tn, title: t.sec_title });
  }
  const cikMap = new Map();
  for (const k of cik) if (!cikMap.has(k.company_uid) || k.confidence === 'high') cikMap.set(k.company_uid, Number(k.cik));
  const aliasMap = new Map();
  for (const a of aliases) aliasMap.set(a.company_uid, [...(aliasMap.get(a.company_uid) ?? []), a.alias_raw].slice(0, 4));
  return {
    companies,
    rollupRows: rollup,
    rollup: new Map(rollup.map((r) => [r.company_uid, r])),
    cik: cikMap,
    byTicker, byName, byCik,
    probe: new Map(probe.filter((p) => p.origin_url && (p.origin_status ?? 200) === 200).map((p) => [p.company_uid, p.origin_url])),
    aliases: aliasMap,
  };
}

async function loadSecAnnual(sb, uids) {
  const set = new Set();
  for (let i = 0; i < uids.length; i += 150) {
    const { data, error } = await sb.from('sec_filings').select('company_uid').in('company_uid', uids.slice(i, i + 150)).in('form_type', ['10-K', '20-F', '40-F']).limit(5000);
    if (error) throw new Error(`sec_filings: ${error.message}`);
    for (const r of data) set.add(r.company_uid);
  }
  return set;
}

async function applyResult(sb, r) {
  // Always stamp identifiers_verified_at; `set` only ever holds columns that were empty (decision 10).
  const patch = { ...r.set, identifiers_verified_at: new Date().toISOString() };
  const { error: ue } = await sb.from('companies').update(patch).eq('company_uid', r.out.company_uid);
  if (ue) throw new Error(`companies update: ${ue.message}`);
  if (r.out.new_cik) {
    const { error } = await sb.from('company_cik').upsert({ ...r.out.new_cik, resolved_at: new Date().toISOString() }, { onConflict: 'company_uid,cik', ignoreDuplicates: true });
    if (error) throw new Error(`company_cik insert: ${error.message}`);
  }
  if (r.docs.length) {
    const { error } = await sb.from('company_disclosures').upsert(r.docs, { onConflict: 'company_uid,url' });
    if (error) throw new Error(`company_disclosures upsert: ${error.message}`);
  }
}

export async function main(argv = process.argv.slice(2)) {
  const args = parseArgs(argv);
  const { createClient } = await import('@supabase/supabase-js');
  const { assertServiceRole } = await import('../lanes/run.mjs');
  const url = process.env.SUPABASE_URL ?? process.env.NEXT_PUBLIC_SUPABASE_URL;
  if (!url) throw new Error('SUPABASE_URL is not set');
  assertServiceRole(process.env.SUPABASE_SERVICE_ROLE_KEY);
  const sb = createClient(url, process.env.SUPABASE_SERVICE_ROLE_KEY, { auth: { persistSession: false } });
  const secUa = process.env.SEC_USER_AGENT?.trim() || null;
  const runStarted = new Date().toISOString();

  const base = await loadContext(sb);
  const ordered = orderWork(base.companies, base.rollupRows);
  const order = ordered.map((c) => c.company_uid);
  const cursorPath = join(args.out, 'cursor.json');
  let start = args.offset;
  if (args.sinceCursor) start = resumeIndex(order, readCursor(cursorPath));
  const batch = args.company ? ordered.filter((c) => c.company_uid === args.company) : ordered.slice(start, start + args.limit);
  const secAnnual = await loadSecAnnual(sb, batch.map((c) => c.company_uid));
  const stats = { sec_blocked: 0, processed: 0, errors: 0 };
  const ctx = { ...base, secAnnual, secUa, stats };
  if (!secUa) console.log('SEC: SEC_USER_AGENT unset → SEC submissions calls BLOCKED (decision 3); CIK/filings come from sec_cik_ticker + sec_filings already in Supabase.');
  console.log(`${args.apply ? 'APPLY' : 'DRY RUN'}: ${batch.length} companies from index ${start} of ${ordered.length}`);

  const results = new Array(batch.length);
  let idx = 0;
  let done = 0;
  const worker = async () => {
    while (idx < batch.length) {
      const i = idx++;
      const c = batch[i];
      try {
        results[i] = await processCompany(c, ctx);
        if (args.apply) await applyResult(sb, results[i]);
      } catch (e) {
        stats.errors++;
        results[i] = { out: { company_uid: c.company_uid, name: c.canonical_name, error: String(e?.message ?? e) }, set: {}, docs: [], review: [{ field: 'error', reason: String(e?.message ?? e) }], evidence: [] };
      }
      done++;
      stats.processed++;
      if (args.apply && !args.company) writeCursor(cursorPath, { index: start + done, last_uid: c.company_uid, at: new Date().toISOString() });
      if (done % 20 === 0) console.log(`  ${done}/${batch.length}`);
    }
  };
  await Promise.all(Array.from({ length: Math.max(1, args.concurrency) }, worker));

  // Outputs
  mkdirSync(args.out, { recursive: true });
  const proposed = results.map((r) => ({
    company_uid: r.out.company_uid, name: r.out.name, ownership: r.out.ownership, mentions_30d: r.out.mentions_30d,
    website_url: r.set.website_url ?? '', website_src: r.out.website_src, website_verify: r.out.website_verify,
    ticker: r.set.ticker ?? '', exchange: r.set.exchange ?? '', ir_url: r.set.ir_url ?? '',
    sec_cik: r.out.sec_cik ?? '', cik_status: r.out.cik_status ?? '', new_cik_method: r.out.new_cik?.method ?? '',
    annual_report: r.docs.find((d) => d.doc_type === 'annual_report')?.url ?? '',
    presentations: r.docs.filter((d) => d.doc_type === 'investor_presentation').map((d) => `${d.filed_at ?? d.fiscal_year} ${d.url}`).join(' | '),
    error: r.out.error ?? '',
  }));
  const review = results.flatMap((r) => r.review.map((x) => ({ company_uid: r.out.company_uid, name: r.out.name, ownership: r.out.ownership, mentions_30d: r.out.mentions_30d, ...x })));
  const tag = args.apply ? 'applied' : 'proposed';
  writeFileSync(join(args.out, `${tag}.csv`), toCsv(proposed, Object.keys(proposed[0] ?? { company_uid: 1 })));
  writeFileSync(join(args.out, 'review.csv'), toCsv(review, ['company_uid', 'name', 'ownership', 'mentions_30d', 'field', 'reason', 'candidates']));
  const disclosures = results.flatMap((r) => r.docs);
  writeFileSync(join(args.out, `${tag}-disclosures.csv`), toCsv(disclosures, ['company_uid', 'doc_type', 'title', 'url', 'filed_at', 'fiscal_year', 'confidence', 'http_status']));
  const summary = {
    run_at: new Date().toISOString(), mode: tag, start, count: batch.length, sec_user_agent: Boolean(secUa), ...stats,
    website_verified: results.filter((r) => r.verified?.website_url).length,
    website_new: proposed.filter((p) => p.website_url).length,
    new_cik: results.filter((r) => r.out.new_cik).length,
    ir_url_new: proposed.filter((p) => p.ir_url).length,
    annual_report_rows: disclosures.filter((d) => d.doc_type === 'annual_report').length,
    presentation_rows: disclosures.filter((d) => d.doc_type === 'investor_presentation').length,
    companies_with_presentation: new Set(disclosures.filter((d) => d.doc_type === 'investor_presentation').map((d) => d.company_uid)).size,
    review_rows: review.length,
  };
  writeFileSync(join(args.out, `${tag}-summary.json`), JSON.stringify(summary, null, 2) + '\n');
  if (args.apply) {
    await sb.from('automation_health_log').insert({
      auto_id: 'AUTO-PROVISIONAL', crawler_id: CRAWLER_ID, run_started_at: runStarted, run_completed_at: new Date().toISOString(),
      artifacts_found: batch.length, artifacts_new: summary.website_new + summary.annual_report_rows + summary.presentation_rows,
      artifacts_duped: 0, errors: results.filter((r) => r.out.error).map((r) => ({ company_uid: r.out.company_uid, error: r.out.error })),
      success: stats.errors === 0, notes: `BL3-17 FDY-567 ${JSON.stringify(summary)}`,
    }).then(({ error }) => error && console.log(`health row not written: ${error.message}`));
  }
  console.log(JSON.stringify(summary, null, 2));
  return summary;
}

if (import.meta.url === pathToFileURL(process.argv[1] ?? '').href) {
  main().catch((e) => { console.error(e?.message ?? e); process.exit(1); });
}
