import json, re, sys, html
d = sys.argv[1]
def r(f):
    t = open(f"{d}/raw/{f}").read().split("\n", 1)[1]  # drop the provenance header line (not source text)
    return re.sub(r"\s+", " ", html.unescape(t)).strip()
ev = {}
ev["S1"] = r("q3-2026-release.txt")
ev["S2"] = r("q2-2026-release.txt")
ev["S3"] = r("q1-2026-release.txt")
ev["S4"] = r("q4-2025-release.txt")
ev["S5"] = r("10q-q3-2026.txt")
ev["S6"] = r("onnec-release.txt")
ev["S7"] = r("meta-levelup.txt")
ev["S8"] = r("peer-jll-q3.txt")
ev["S9"] = r("peer-cwk-q3.txt")
ev["S10"] = r("peer-emcor-q3.txt")
ev["S11"] = r("peer-jacobs-q4fy26.txt")
ev["S12"] = r("src-dcd-milan.txt")
ev["S13"] = r("src-businessrecord-trammell.txt")
v = json.load(open(f"{d}/raw/velocity.json"))
fmt = lambda x: ("%g" % x)
parts = [f"{x['month']}: raw {x['raw']} (tier 1.0: {x['t1']}, tier 0.6: {x['t6']}, tier 0.25: {x['t25']}), weighted {fmt(x['weighted'])}, operating {fmt(x['operating'])}, market {fmt(x['market'])}, other {fmt(x['other'])}" for x in v["rows"]]
ev["S14"] = ("Faraday evidence pack 9a996dc0-6880-41fc-be41-ba396f2b5621 for CBRE Group, window 2025-12-03 to 2026-12-03. Distinct headlines: 480 (476 in the current year); 1,085 raw artifacts (1,024 web news, 32 academic, 13 regulatory, 6 financial, 6 permit or utility, 3 SEC filings, 1 social), 1,016 linked, 12 primary documents, 50 own-domain items. "
  "January to November 2026: 468 distinct headlines, of which 64 at tier 1.0, 348 at tier 0.6 and 56 at tier 0.25; weighted total 286.8, operating 166.95, market 29.45, other 90.4. "
  "Weights: issuer or partner release (cbre.com, trammellcrow.com, turnerandtownsend.com), SEC filing or newswire 1.0, named trade or business publisher 0.6, social, aggregator or stock-commentary site 0.25. "
  "Theme from headline: operating (data center services, acquisitions, contracts, capacity, results), market (share price, ratings, analysts, notes offerings), other (including CBRE market research and outlook reports). Per month: " + "; ".join(parts) + ".")
ev["_note"] = ("S1-S5: verbatim text of SEC EDGAR primary documents for CBRE Group (CIK 1138118): Form 8-K exhibit 99.1 results releases for the fourth quarter of 2025 and the first, second and third quarters of 2026, and the Form 10-Q for the quarter ended September 30, 2026; "
  "S6: CBRE's Onnec acquisition release (Form 8-K exhibit 99.1, 2026-10-20); S8-S11: JLL, Cushman & Wakefield, EMCOR and Jacobs Form 8-K exhibit 99.1 results releases. All fetched via the Supabase http extension (artifact_body_sec_http_get for sec.gov, rb_fetch_text otherwise); HTML stripped by SQL regex; whitespace collapsed; HTML entities decoded (SQL replace chain, then Python html.unescape) (raw/*.txt). "
  "Documents are trimmed to the relevant passages and tables, with omitted text marked [...]. "
  "S7 (ir.cbre.com press release), S12 (DatacenterDynamics) and S13 (Business Record) could not be read by rb_fetch_text (cbre.com and the publishers return bot challenges or empty bodies), so they were fetched through the r.jina.ai reader via public.abf_http_get; verbatim excerpts, whitespace collapsed. S12 and S13 are secondary publishers (SRC); S12 reports CBRE market research, not CBRE financial results. "
  "S14: computed in SQL from BL4 evidence pack 9a996dc0-6880-41fc-be41-ba396f2b5621 (raw/velocity.sql, raw/velocity.json; weights per docs/bl4/batches/agent-brief.md).")
json.dump(ev, open(f"{d}/evidence.json", "w"), ensure_ascii=False, indent=1)
for k, x in ev.items(): print(k, len(x), x[:70])
