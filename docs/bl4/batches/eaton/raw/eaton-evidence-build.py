import json, re, sys, html
d = sys.argv[1]
def r(f):
    t = open(f"{d}/raw/{f}").read()
    return re.sub(r"\s+", " ", html.unescape(t)).strip()
se = json.load(open(f"{d}/../schneider-electric/evidence.json"))
si = json.load(open(f"{d}/../siemens/evidence.json"))
ev = {}
ev["S1"] = r("s1-q3-2026-release.txt")
ev["S2"] = r("s2-q3-2026-10q.txt")
ev["S3"] = r("s3-q2-2026-release.txt")
ev["S4"] = r("s4-q1-2026-release.txt")
ev["S5"] = r("s5-q4-2025-release.txt")
ev["S6"] = r("s6-10k-2025.txt")
ev["S7"] = se["S1"]   # Schneider Electric Q3 2026 revenues
ev["S8"] = si["S1"]   # Siemens Q4 FY2026 earnings release
ev["S9"] = se["S8"]   # Hubbell Q3 2026
ev["S10"] = se["S7"]  # GE Vernova Q3 2026
ev["S11"] = se["S5"]  # Vertiv Q3 2026
ev["S12"] = se["S10"] # Modine Q2 FY2027
ev["S13"] = se["S11"] # Johnson Controls Q4 FY2026
v = json.load(open(f"{d}/raw/velocity.json"))
fmt = lambda x: ("%g" % x)
parts = [f"{x['month']}: raw {x['raw']} (tier 1.0: {x['t1']}, tier 0.6: {x['t6']}, tier 0.25: {x['t25']}), weighted {fmt(x['weighted'])}, operating {fmt(x['operating'])}, market {fmt(x['market'])}, other {fmt(x['other'])}" for x in v["rows"]]
ev["S14"] = ("Faraday evidence pack 9f03dab5-c56a-4d7e-a983-55a171fb1fa7 for Eaton, window 2025-12-03 to 2026-12-03. Distinct headlines: 559 (559 in the current year); 1,097 raw artifacts (1,014 web news, 53 social, 21 academic, 6 financial, 3 SEC filings), 946 linked, 12 primary documents, 12 own-domain items. "
  "January to November 2026, after excluding headlines about places, people and firms that share the Eaton name (Eaton County, the Eaton Fire, Eaton Vance and similar): 507 distinct headlines, of which 28 at tier 1.0, 328 at tier 0.6 and 151 at tier 0.25; weighted total 262.55, operating 168.5, market 67, other 27.05. "
  "Weights: issuer or partner release, SEC filing or newswire 1.0, named trade or business publisher 0.6, social, aggregator or stock-commentary site 0.25. "
  "Theme from headline: operating (products, capacity, orders, backlog, acquisitions, contracts, results), market (share price, ratings, analysts), other. Per month: " + "; ".join(parts) + ".")
ev["S15"] = r("src-utilitydive-ac-dc.txt")
ev["S16"] = se["S13"] # Converge Digest: Vantage reserves >1 GW of Heron 800 VDC power
ev["_note"] = ("S1, S3, S4 and S5: verbatim excerpts of Eaton's own results releases (Form 8-K exhibit 99) for the third, second and first quarters of 2026 and the fourth quarter of 2025; S2 and S6: verbatim excerpts of Eaton's Form 10-Q for the quarter ended 30 September 2026 and Form 10-K for 2025. "
  "All fetched on 2026-12-03 via the Supabase http extension (artifact_body_sec_http_get for sec.gov, rb_fetch_text otherwise); HTML stripped by SQL regex; whitespace collapsed; HTML entities decoded (raw/*.txt). Passages trimmed to narrative, segment tables, balance sheet, cash flow, capex, backlog and acquisition notes, joined with [...]. "
  "S7 and S9-S13 and S16: copied verbatim from docs/bl4/batches/schneider-electric/evidence.json (same URLs; S7 = its S1, S9 = S8, S10 = S7, S11 = S5, S12 = S10, S13 = S11, S16 = S13). S8: copied verbatim from docs/bl4/batches/siemens/evidence.json (its S1). "
  "S14: computed in SQL from BL4 evidence pack 9f03dab5-c56a-4d7e-a983-55a171fb1fa7 (raw/velocity.sql, raw/velocity.json; weights per docs/bl4/batches/agent-brief.md). "
  "S15: the stored copy in public.artifacts.raw_content for the Utility Dive URL (headline and standfirst only; the live page is bot-challenged), verbatim.")
json.dump(ev, open(f"{d}/evidence.json", "w"), ensure_ascii=False, indent=1)
for k, x in ev.items(): print(k, len(x), x[:70])
