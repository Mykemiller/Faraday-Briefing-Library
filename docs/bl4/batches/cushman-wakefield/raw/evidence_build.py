import json, re, sys, html
d = sys.argv[1]
def r(f):
    t = open(f"{d}/raw/{f}").read().split("\n", 1)[1]  # drop the one-line provenance header (not source text)
    return re.sub(r"\s+", " ", html.unescape(t)).strip()
files = {
 "S1": "s1-q3-2026-release.txt", "S2": "s2-q2-2026-release.txt", "S3": "s3-q1-2026-release.txt", "S4": "s4-q4-2025-release.txt",
 "S5": "s5-10q-q3-2026.txt", "S6": "s6-notes-redemption-2026-10-21.txt", "S7": "s7-term-loan-2026-06-15.txt",
 "S8": "src-cw-ir-cost-guide.txt", "S9": "src-cw-apac-investment-landscape.txt", "S10": "src-cw-global-market-comparison.txt",
 "S11": "src-cw-us-cost-guide.txt", "S12": "src-cw-emea-update.txt", "S13": "src-cw-apac-update.txt",
 "S14": "src-inbusinessphx-scottsdale.txt", "S15": "src-datacenternews-vietnam.txt", "S16": "src-wmedia-vietnam.txt",
 "S17": "src-dck-ikeda.txt", "S18": "src-cnbc-jobs.txt",
 "S19": "peer-cbre-q3-2026.txt", "S20": "peer-jll-q3-2026.txt", "S21": "peer-newmark-q3-2026.txt",
 "S22": "peer-colliers-q3-2026.txt", "S23": "peer-abm-q3fy26.txt",
}
ev = {k: r(f) for k, f in files.items()}
v = json.load(open(f"{d}/raw/velocity.json"))
fmt = lambda x: ("%g" % x)
parts = [f"{x['month']}: raw {x['raw']} (tier 1.0: {x['t1']}, tier 0.6: {x['t6']}, tier 0.25: {x['t25']}), weighted {fmt(x['weighted'])}, operating {fmt(x['operating'])}, market {fmt(x['market'])}, other {fmt(x['other'])}" for x in v["rows"]]
t = v["totals"]
ev["S24"] = ("Faraday evidence pack 100acb17-d965-42ea-8f2b-0fd4e15dc1a6 for Cushman & Wakefield, window 2025-12-06 to 2026-12-06. Distinct headlines: 390 (389 in the current year); 723 raw artifacts (686 web news, 28 social, 4 regulatory, 3 academic, 1 financial, 1 permit or utility), 667 linked, 12 primary documents. "
  f"January to November 2026: {t['raw']} distinct headlines, of which {t['t1']} at tier 1.0, {t['t6']} at tier 0.6 and {t['t25']} at tier 0.25; weighted total {fmt(t['weighted'])}, operating {fmt(t['operating'])}, market {fmt(t['market'])}, other {fmt(t['other'])}. "
  "Weights: issuer release, research page or filing (cushmanwakefield.com, sec.gov) or newswire 1.0, named trade or business publisher 0.6, social, aggregator or stock-commentary site 0.25. "
  "Theme from headline: Cushman & Wakefield research pages (insights, MarketBeat reports, cost guides, market updates) are other; market (share price, ratings, analysts, investors, notes); operating (data centers, leasing, sales, financings, hires, results); other. Per month: " + "; ".join(parts) + ".")
ev["_note"] = ("S1-S7 and S19-S23: verbatim text of SEC EDGAR primary documents fetched through public.artifact_body_sec_http_get (Cushman & Wakefield Form 8-K exhibit 99.1 results releases for the fourth quarter of 2025 and the first three quarters of 2026; verbatim excerpts of its Form 10-Q for the quarter ended 30 September 2026, with [...] marking omitted text; its 8-K exhibit 99.1 releases of 15 June and 21 October 2026; CBRE, JLL and Newmark 8-K exhibit 99.1, Colliers 6-K exhibit 99.1 and ABM 8-K exhibit 99.1 results releases). HTML stripped by SQL regex, entities decoded with Python html.unescape, whitespace collapsed (raw/*.txt). "
  "S19-S21 were fetched from EDGAR by the BL4-10 JLL run and are copied from docs/bl4/batches/jll/raw (first 30,000 characters; JLL first 20,000); S22 and S23 are the opening part of each release. "
  "S8-S18: the stored copies in public.artifacts.raw_content for the cited URLs (BL4 evidence pack items), verbatim. S8-S13 are Cushman & Wakefield research publications: market statistics, not Cushman & Wakefield financial results. "
  "S24: computed in SQL from BL4 evidence pack 100acb17-d965-42ea-8f2b-0fd4e15dc1a6 (raw/velocity.sql, raw/velocity.json; weights per docs/bl4/batches/agent-brief.md).")
json.dump(ev, open(f"{d}/evidence.json", "w"), ensure_ascii=False, indent=1)
for k, x in ev.items(): print(k, len(x), x[:90])
