import json, re, sys, html
d = sys.argv[1]
def r(f):
    t = open(f"{d}/raw/{f}").read()
    return re.sub(r"\s+", " ", html.unescape(t)).strip()
B = f"{d}/.."
si = json.load(open(f"{B}/siemens/evidence.json"))
se = json.load(open(f"{B}/schneider-electric/evidence.json"))
ea = json.load(open(f"{B}/eaton/evidence.json"))
be = json.load(open(f"{B}/bloom-energy/evidence.json"))
ev = {}
ev["S1"] = r("s1-q3-2026-release.txt")
ev["S2"] = r("s2-q3-2026-10q.txt")
ev["S3"] = r("s3-q2-2026-release.txt")
ev["S4"] = r("s4-q1-2026-release.txt")
ev["S5"] = r("s5-q4-2025-release.txt")
ev["S6"] = r("s6-chevron-q2-2026-release.txt")
ev["S7"] = si["S1"]   # Siemens Q4 FY2026 earnings release
ev["S8"] = se["S1"]   # Schneider Electric Q3 2026 revenues
ev["S9"] = ea["S1"]   # Eaton Q3 2026 results release
ev["S10"] = be["S11"] # Caterpillar Q3 2026 results release
ev["S11"] = be["S12"] # Cummins Q3 2026 results release
ev["S12"] = be["S1"]  # Bloom Energy Q3 2026 results release
v = json.load(open(f"{d}/raw/velocity.json"))
fmt = lambda x: ("%g" % x)
parts = [f"{x['month']}: raw {x['raw']} (tier 1.0: {x['t1']}, tier 0.6: {x['t6']}, tier 0.25: {x['t25']}), weighted {fmt(x['weighted'])}, operating {fmt(x['operating'])}, market {fmt(x['market'])}, other {fmt(x['other'])}" for x in v["rows"]]
T = v["totals"]
ev["S13"] = ("Faraday evidence pack 7a54448a-8b2c-49ce-9976-0712a3af2ea5 for GE Vernova, window 2025-12-06 to 2026-12-06. Distinct headlines: 619 (605 in the current year); 1,073 raw artifacts (1,069 web news, 2 regulatory, 1 SEC filing, 1 social), 795 linked, 12 primary documents, 18 own-domain items. "
  f"January to November 2026: {T['raw']} distinct headlines, of which {T['t1']} at tier 1.0, {T['t6']} at tier 0.6 and {T['t25']} at tier 0.25; weighted total {fmt(T['weighted'])}, operating {fmt(T['operating'])}, market {fmt(T['market'])}, other {fmt(T['other'])}. "
  "Weights: issuer or partner release, SEC or regulatory filing or newswire 1.0, named trade or business publisher 0.6, social, aggregator or stock-commentary site 0.25. "
  "Theme from headline: operating (turbines, grid equipment, orders, backlog, capacity, acquisitions, contracts, results), market (share price, ratings, analysts, buybacks), other. Per month: " + "; ".join(parts) + ".")
ev["S14"] = r("src-cnbc-turbines.txt")
ev["S15"] = r("src-jpt-chevron-engine1.txt")
ev["S16"] = r("src-dcd-mvups.txt")
ev["S17"] = r("src-powereng-gas-nuclear.txt")
ev["S18"] = r("src-gtw-122gw.txt")
ev["S19"] = r("src-siliconreport-115gw.txt")
ev["S20"] = r("src-transformer-backlogs.txt")
ev["S21"] = r("src-chevron-newsroom-kilby.txt")
ev["_note"] = ("S1, S3, S4 and S5: GE Vernova's own results releases (Form 8-K exhibit 99) for the third, second and first quarters of 2026 and the fourth quarter of 2025, verbatim up to the forward-looking statements caution; S2: verbatim excerpts of GE Vernova's Form 10-Q for the quarter ended 30 September 2026 (balance sheet and cash flow statement, note 9 on contract assets, liabilities and RPO, the Trench Group and Prolec GE paragraphs, the RPO summary, the Power and Electrification segment tables and capital resources), joined with [...]. "
  "S6: verbatim excerpts of Chevron's second-quarter 2026 results release (Form 8-K exhibit 99.1). All SEC text fetched on 2026-12-05 through public.artifact_body_sec_http_get; HTML stripped by SQL regex; whitespace collapsed; HTML entities decoded (raw/*.txt). "
  "S7: copied verbatim from docs/bl4/batches/siemens/evidence.json (its S1); S8: from docs/bl4/batches/schneider-electric/evidence.json (its S1); S9: from docs/bl4/batches/eaton/evidence.json (its S1); S10, S11 and S12: from docs/bl4/batches/bloom-energy/evidence.json (its S11, S12 and S1); same URLs. "
  "S13: computed in SQL from BL4 evidence pack 7a54448a-8b2c-49ce-9976-0712a3af2ea5 (raw/velocity.sql, raw/velocity.json; weights per docs/bl4/batches/agent-brief.md). "
  "S14 to S21: the stored copies in public.artifacts.raw_content for the cited URLs (headline and standfirst or stored summary; the live pages were not fetched because this environment has no internet access), verbatim.")
json.dump(ev, open(f"{d}/evidence.json", "w"), ensure_ascii=False, indent=1)
for k, x in ev.items(): print(k, len(x), x[:80])
