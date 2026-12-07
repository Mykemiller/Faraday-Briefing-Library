import json, re, sys
d = sys.argv[1]
r = lambda f: open(f"{d}/raw/{f}").read().strip()
ev = {}
ev["S1"] = r("q3-2026-release.txt")
ev["S2"] = r("q2-2026-release.txt")
ev["S3"] = r("q1-2026-release.txt")
ev["S4"] = r("q4-2025-release.txt")
ev["S5"] = r("q3-2026-10q-excerpts.txt")
ev["S6"] = r("fy2025-10k-excerpts.txt")
ev["S7"] = r("merger-ex991.txt")
ev["S8"] = r("sep14-ex991.txt")
v = r("vote-8k.txt"); ev["S9"] = v[v.find("Item 5.07"):]
h = r("hsr-8k.txt"); ev["S10"] = h[h.find("Item 8.01"):]
ev["S11"] = r("peer-nee-q3-2026.txt")
ev["S12"] = r("peer-so-q3-2026.txt")
ev["S13"] = r("peer-duk-q3-2026.txt")
ev["S14"] = r("peer-aep-q3-2026.txt")
ev["S15"] = r("peer-etr-q3-2026.txt")
ev["S16"] = r("peer-exc-q3-2026.txt")
rows = json.load(open(f"{d}/raw/velocity.json"))["rows"]
fmt = lambda x: ("%g" % x)
parts = [f"{x['month']}: raw {x['raw']} (tier 1.0: {x['t1']}, tier 0.6: {x['t6']}, tier 0.25: {x['t25']}), weighted {fmt(x['weighted'])}, operating {fmt(x['operating'])}, market {fmt(x['market'])}, other {fmt(x['other'])}" for x in rows]
ev["S17"] = ("Faraday evidence pack 955835cc-3c06-43ca-8fdf-034a19015dd9 for Dominion Energy, window 2025-12-06 to 2026-12-06. Distinct headlines: 415 (413 in the current year). "
  "January to November 2026: 401 distinct headlines, of which 23 at tier 1.0, 310 at tier 0.6 and 68 at tier 0.25. "
  "Weights: issuer or partner release, SEC filing, regulatory filing or newswire 1.0, named trade or business publisher 0.6, social, aggregator or stock-commentary site 0.25. "
  "Theme from headline: operating (load, capacity, contracts, rates, regulation, merger, results), market (share price, ratings, analysts, dividends, offerings), other. Per month: " + "; ".join(parts) + ".")
art = r("artifacts-src.txt")
blocks = re.split(r"^=== artifact .*$", art, flags=re.M)[1:]
for i, b in enumerate(blocks):
    ev[f"S{18+i}"] = re.sub(r"\s+", " ", b).strip()
ev["_note"] = ("S1-S16: verbatim text of SEC EDGAR primary documents fetched 2026-12-05 through the database (public.artifact_body_sec_http_get, sec.gov only), "
  "HTML stripped by SQL regex, HTML entities decoded with Python html.unescape and whitespace collapsed (raw/*.txt). "
  "S1-S4: Dominion Energy 8-K exhibit 99 earnings releases (Q3, Q2, Q1 2026 and Q4/FY 2025). S5: verbatim passages of the Q3 2026 10-Q joined with [...]. "
  "S6: verbatim passages of the FY2025 10-K joined with [...]. S7, S8: 8-K exhibits 99.1 (NextEra combination, Virginia benefits package). "
  "S9, S10: Item 5.07 and Item 8.01 text of 8-Ks (shareholder vote, HSR expiry). S11-S16: peers' Q3 2026 8-K exhibit 99 releases, full stripped text. "
  "S17: computed in SQL from BL4 evidence pack 955835cc-3c06-43ca-8fdf-034a19015dd9 (raw/velocity.sql, raw/velocity.json). "
  "S18-S21: verbatim public.artifacts.raw_content of the cited artifacts (raw/artifacts-src.txt), whitespace collapsed.")
json.dump(ev, open(f"{d}/evidence.json", "w"), ensure_ascii=False, indent=1)
for k, x in ev.items(): print(k, len(x), x[:90].replace("\n"," "))
