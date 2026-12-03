import json, re, sys, html
d = sys.argv[1]
def r(f):
    t = open(f"{d}/raw/{f}").read()
    return re.sub(r"\s+", " ", html.unescape(t)).strip()
ev = {}
ev["S1"] = r("s1-q3-2026-release.txt")
ev["S2"] = r("s2-q2-2026-release.txt")
ev["S3"] = r("s3-q1-2026-release.txt")
ev["S4"] = r("s4-q4-2025-release.txt")
ev["S5"] = r("s5-investor-briefing-2026-03-12.txt")
ev["S6"] = r("s6-board-2026-11-04.txt")
ev["S7"] = r("s7-jll-research-na-midyear-2026.txt")
ev["S8"] = r("s8-vipa-acquisition-2026-10-29.txt")
ev["S9"] = r("s9-jll-research-global-outlook-2026.txt")
ev["S10"] = r("peer-cbre-q3-2026.txt")
ev["S11"] = r("peer-cwk-q3-2026.txt")
ev["S12"] = r("peer-nmrk-q3-2026.txt")
v = json.load(open(f"{d}/raw/velocity.json"))
fmt = lambda x: ("%g" % x)
parts = [f"{x['month']}: raw {x['raw']} (tier 1.0: {x['t1']}, tier 0.6: {x['t6']}, tier 0.25: {x['t25']}), weighted {fmt(x['weighted'])}, operating {fmt(x['operating'])}, market {fmt(x['market'])}, other {fmt(x['other'])}" for x in v["rows"]]
ev["S13"] = ("Faraday evidence pack 6d5240cc-f260-46ba-80ee-9e28c474fddb for JLL (Jones Lang LaSalle), window 2025-12-03 to 2026-12-03. Distinct headlines: 523 (520 in the current year); 1,039 raw artifacts (909 web news, 106 academic, 13 regulatory, 7 financial, 2 permit or utility, 1 SEC filing, 1 social), 936 linked, 12 primary documents, 62 own-domain items. "
  "January to November 2026: 505 distinct headlines, of which 128 at tier 1.0, 364 at tier 0.6 and 13 at tier 0.25; weighted total 349.65, operating 265.65, market 7, other 77. "
  "Weights: issuer release or filing (jll.com, sec.gov), partner release or newswire 1.0, named trade or business publisher 0.6, social, aggregator or stock-commentary site 0.25. "
  "Theme from headline: operating (leasing, capital markets, data centers, research, hires, acquisitions, results), market (share price, ratings, analysts, investors), other. "
  "Headlines that cite JLL research without being about JLL are kept, because the research is part of JLL's market presence. Per month: " + "; ".join(parts) + ".")
ev["S14"] = r("src-costar-mapletree.txt")
ev["S15"] = r("src-bisnow-landek.txt")
ev["_note"] = ("S1-S6 and S10-S12: verbatim text of SEC EDGAR primary documents (JLL Form 8-K exhibit 99.1 results releases for the fourth quarter of 2025 and the first, second and third quarters of 2026; JLL Form 8-K exhibit 99.2 Investor Briefing release of 12 March 2026; JLL Form 8-K exhibit 99.1 board release of 4 November 2026; CBRE, Cushman & Wakefield and Newmark Form 8-K exhibit 99.1 third-quarter 2026 results releases), "
  "fetched via the Supabase http extension (artifact_body_sec_http_get for sec.gov, rb_fetch_text otherwise); HTML stripped by SQL regex; whitespace collapsed; HTML entities decoded with Python html.unescape (raw/*.txt). "
  "S10-S12 are the first 30,000 characters of each release (narrative and segment tables; the remainder cut). "
  "S7-S9: JLL's own newsroom and research pages on jll.com, which render in the browser, so rb_fetch_text returned only page titles; the text was fetched through the r.jina.ai reader via public.abf_http_get, verbatim (S8 trimmed after the About JLL paragraph). S7 and S9 are JLL research publications: market statistics, not JLL financial results. "
  "S13: computed in SQL from BL4 evidence pack 6d5240cc-f260-46ba-80ee-9e28c474fddb (raw/velocity.sql, raw/velocity.json; weights per docs/bl4/batches/agent-brief.md). "
  "S14 and S15: the stored copies in public.artifacts.raw_content for the CoStar and Bisnow URLs (pack artifacts; headline and publisher line only), verbatim.")
json.dump(ev, open(f"{d}/evidence.json", "w"), ensure_ascii=False, indent=1)
for k, x in ev.items(): print(k, len(x), x[:80])
