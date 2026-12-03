import json, re, sys
d = sys.argv[1]
r = lambda f: re.sub(r"\s+", " ", open(f"{d}/raw/{f}").read()).strip()
ev = {}
ev["S1"] = r("q3-2026-release.txt")
ev["S2"] = r("q2-2026-release.txt")
ev["S3"] = r("q1-2026-release.txt")
ev["S4"] = r("q4-2025-release.txt")
ev["S5"] = r("q3-2026-10q-excerpts.txt")
ev["S6"] = r("peer-dell-q3-fy27.txt")
ev["S7"] = r("peer-hpe-q3-fy26.txt")
ev["S8"] = r("peer-netapp-q2-fy27.txt")
ev["S9"] = r("peer-everpure-q3-fy27.txt")
ev["S10"] = r("peer-oracle-q1-fy27.txt")
ev["S11"] = r("peer-msft-q1-fy27.txt")
v = json.load(open(f"{d}/raw/velocity.json"))
fmt = lambda x: ("%g" % x)
parts = [f"{x['month']}: raw {x['raw']} (tier 1.0: {x['t1']}, tier 0.6: {x['t6']}, tier 0.25: {x['t25']}), weighted {fmt(x['weighted'])}, operating {fmt(x['operating'])}, market {fmt(x['market'])}, other {fmt(x['other'])}" for x in v["rows"]]
ev["S12"] = ("Faraday evidence pack 3aeda45f-8602-4876-b9bc-3dfa479520ac for IBM, window 2025-12-03 to 2026-12-03. Distinct headlines: 724 (682 in the current year); 916 raw artifacts, 664 linked, 12 primary documents, 0 own-domain items. "
  "January to November 2026: 673 distinct headlines, of which 79 at tier 1.0, 566 at tier 0.6 and 28 at tier 0.25. "
  "Weights: issuer or partner release, SEC filing or newswire 1.0, named trade or business publisher 0.6, social, aggregator or stock-commentary site 0.25. "
  "Theme from headline: operating (contracts, capacity, products, results), market (share price, ratings, analysts), other. Per month: " + "; ".join(parts) + ".")
ev["S13"] = r("dcd-2026-10-22.txt")
ev["_note"] = ("S1-S11: verbatim text of SEC EDGAR primary documents (IBM 8-K exhibit 99.1 earnings releases for Q4 2025 to Q3 2026 and the Q3 2026 10-Q; peers' 8-K exhibits 99.1), "
  "fetched via the Supabase http extension (artifact_body_sec_http_get for sec.gov, rb_fetch_text otherwise); HTML stripped by SQL regex; whitespace collapsed; HTML entities decoded with Python html.unescape (raw/*.txt). "
  "IBM releases and the 10-Q are trimmed to the relevant passages joined with [...]; S6-S9 are the leading portions of the peer releases. "
  "S10 (Oracle Q1 FY27) and S11 (Microsoft FY27 Q1) reuse the verbatim excerpts fetched the same way on 2026-12-02 for docs/bl4/batches/oracle. "
  "S12: computed in SQL from BL4 evidence pack 3aeda45f-8602-4876-b9bc-3dfa479520ac (raw/velocity.sql, raw/velocity.json; weights per docs/bl4/batches/agent-brief.md). "
  "S13: DatacenterDynamics article fetched with extensions.http_get from Postgres because rb_fetch_text returned an empty body; HTML stripped by SQL regex, entities decoded, trimmed to the article text.")
json.dump(ev, open(f"{d}/evidence.json", "w"), ensure_ascii=False, indent=1)
for k, x in ev.items(): print(k, len(x), x[:100])
