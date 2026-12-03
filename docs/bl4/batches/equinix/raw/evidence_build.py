import json, re, sys
d = sys.argv[1]
r = lambda f: open(f"{d}/raw/{f}").read().strip()
ev = {}
ev["S1"] = r("q3-2026-release.txt")
ev["S2"] = r("q2-2026-release.txt")
ev["S3"] = r("q1-2026-release.txt")
ev["S4"] = r("q4-2025-release.txt")
ev["S5"] = r("q3-2026-10q-excerpts.txt")
ev["S6"] = r("peer-amt-q3-2026.txt")
ev["S7"] = r("peer-dlr-q3-2026-release.txt")
ev["S8"] = r("peer-irm-q3-2026.txt")
ev["S9"] = r("peer-apld-fq1-2027.txt")
ev["S10"] = r("peer-crwv-q3-2026.txt")
v = json.load(open(f"{d}/raw/velocity.json"))
rows = v["rows"]
fmt = lambda x: ("%g" % x)
parts = []
for x in rows:
    parts.append(f"{x['month']}: raw {x['raw']} (tier 1.0: {x['t1']}, tier 0.6: {x['t6']}, tier 0.25: {x['t25']}), weighted {fmt(x['weighted'])}, operating {fmt(x['operating'])}, market {fmt(x['market'])}, other {fmt(x['other'])}")
ev["S11"] = ("Faraday evidence pack 171ba5dd-550e-4f15-81b6-a0751baad653 for Equinix, window 2025-12-03 to 2026-12-03. Distinct headlines: 907 (899 in the current year). "
  "January to November 2026: 801 distinct headlines, of which 145 at tier 1.0, 500 at tier 0.6 and 156 at tier 0.25. "
  "Weights: issuer or partner release, SEC filing or newswire 1.0, named trade or business publisher 0.6, social, aggregator or stock-commentary site 0.25. "
  "Theme from headline: operating (contracts, capacity, products, results), market (share price, ratings, analysts), other. Per month: " + "; ".join(parts) + ".")
art = r("artifacts-src.txt")
blocks = re.split(r"^=== artifact .*$", art, flags=re.M)[1:]
for i, b in enumerate(blocks):
    ev[f"S{12+i}"] = re.sub(r"\s+", " ", b).strip()
ev["_note"] = ("S1-S10: verbatim text of SEC EDGAR primary documents (Equinix 8-K exhibit 99.1 earnings releases for Q4 2025 to Q3 2026 and the Q3 2026 10-Q; peers' 8-K exhibits 99) "
  "fetched 2026-12-03 through the Supabase http extension (artifact_body_sec_http_get for sec.gov), HTML stripped by SQL regex, HTML entities decoded with Python html.unescape and whitespace collapsed (raw/*.txt). "
  "S5 is eight verbatim passages of the 10-Q joined with [...]; S6 and S10 are the leading portions of the peer releases and S7 is characters 11,000-41,000 of the Digital Realty release. "
  "S11: computed in SQL from BL4 evidence pack 171ba5dd-550e-4f15-81b6-a0751baad653 (raw/velocity.sql, raw/velocity.json; weights per docs/bl4/batches/agent-brief.md). "
  "S12-S15: verbatim public.artifacts.raw_content of the cited artifacts (raw/artifacts-src.txt).")
json.dump(ev, open(f"{d}/evidence.json", "w"), ensure_ascii=False, indent=1)
for k, x in ev.items(): print(k, len(x), x[:90].replace("\n"," "))
