import json, re, sys, html
d = sys.argv[1]
def r(f, drop_header=False):
    t = open(f"{d}/raw/{f}").read()
    if drop_header: t = t.split("\n", 1)[1]
    return re.sub(r"\s+", " ", html.unescape(t)).strip()
ev = {}
ev["S1"] = r("q4-fy26-release.txt")
ev["S2"] = r("q4-fy26-prepared-remarks.txt")
ev["S3"] = r("10k-fy26.txt", True)
ev["S4"] = r("q3-fy26-release.txt")
ev["S5"] = r("q2-fy26-release.txt")
ev["S6"] = r("q3-fy26-prepared-remarks.txt", True)
ev["S7"] = r("peer-sandisk-q1fy27.txt")
ev["S8"] = r("peer-wdc-q1fy27.txt")
ev["S9"] = r("peer-samsung-q3-2026.txt")
ev["S10"] = r("peer-nvidia-q3fy27.txt")
v = json.load(open(f"{d}/raw/velocity.json"))
fmt = lambda x: ("%g" % x)
parts = [f"{x['month']}: raw {x['raw']} (tier 1.0: {x['t1']}, tier 0.6: {x['t6']}, tier 0.25: {x['t25']}), weighted {fmt(x['weighted'])}, operating {fmt(x['operating'])}, market {fmt(x['market'])}, other {fmt(x['other'])}" for x in v["rows"]]
ev["S11"] = ("Faraday evidence pack 87947fe8-9a93-4dd9-bb21-a3877a6dd887 for Micron Technology, window 2025-12-03 to 2026-12-03. Distinct headlines: 542 (538 in the current year); 973 raw artifacts (965 web news, 6 SEC filings, 2 social), 897 linked, 12 primary documents, 0 own-domain items. "
  "January to November 2026: 523 distinct headlines, of which 6 at tier 1.0, 372 at tier 0.6 and 145 at tier 0.25; weighted total 265.45, operating 146.7, market 93.95, other 24.8. "
  "Weights: issuer or partner release, SEC filing or newswire 1.0, named trade or business publisher 0.6, social, aggregator or stock-commentary site 0.25. "
  "Theme from headline: operating (products, capacity, fabs, contracts, results), market (share price, ratings, analysts), other. Per month: " + "; ".join(parts) + ".")
ev["S12"] = r("src-techtimes-hbm4.txt")
ev["_note"] = ("S1, S3-S5, S7, S8 and S10: verbatim text of SEC EDGAR primary documents (Micron Form 8-K exhibit 99.1 results releases for the second, third and fourth quarters of fiscal 2026; Micron's fiscal 2026 Form 10-K; Sandisk, Western Digital and NVIDIA Form 8-K exhibit 99.1 results releases), "
  "fetched via the Supabase http extension (artifact_body_sec_http_get for sec.gov, rb_fetch_text otherwise); HTML stripped by SQL regex; whitespace collapsed; HTML entities decoded with Python html.unescape (raw/*.txt). "
  "Releases are trimmed to the narrative and financial tables (boilerplate cut, marked [...]); the 10-K is trimmed to business, properties, MD&A and liquidity passages joined with [...]. "
  "S2 and S6: Micron's fourth- and third-quarter fiscal 2026 prepared remarks, PDFs on investors.micron.com (s25.q4cdn.com), fetched through the r.jina.ai reader via abf_http_get and stored server-side in public.artifacts (crawler bl4-issuer-release-ingest_v1.0); verbatim excerpts joined with [...]. "
  "S7 and S10 reuse the verbatim text fetched the same way on 2026-12-02/03 for docs/bl4/batches/samsung; S9 (Samsung third-quarter 2026 release, news.samsung.com) reuses the verbatim copy in docs/bl4/topics/chips-density/raw/samsung-q3-2026-release.txt. "
  "S11: computed in SQL from BL4 evidence pack 87947fe8-9a93-4dd9-bb21-a3877a6dd887 (raw/velocity.sql, raw/velocity.json; weights per docs/bl4/batches/agent-brief.md). "
  "S12: the stored copy in public.artifacts.raw_content for the TechTimes URL (pack artifact; headline and publisher summary), verbatim.")
json.dump(ev, open(f"{d}/evidence.json", "w"), ensure_ascii=False, indent=1)
for k, x in ev.items(): print(k, len(x), x[:80])
