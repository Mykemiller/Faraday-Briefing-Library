import json, re, sys
d = sys.argv[1]
r = lambda f: re.sub(r"\s+", " ", open(f"{d}/raw/{f}").read()).strip()
J = " [...] "
h1 = r("h1-fy27-results.txt"); q1 = r("q1-fy27-trading-update.txt"); fy = r("fy26-prelim-results.txt"); q3 = r("q3-fy26-trading-update.txt")
ev = {}
ev["S1"] = h1[:63000] + J + h1[162500:164700] + J + h1[172000:173400]
ev["S2"] = q1[:16500]
ev["S3"] = fy[:32600] + J + fy[43000:44200] + J + fy[49500:50300] + J + fy[59500:62000] + J + fy[66300:67000]
ev["S4"] = q3[:6500]
for i, k in enumerate(["skaylink", "ziggo", "greece", "oxg", "v3brief", "exco"]):
    ev[f"S{5+i}"] = r(f"rel-{k}.txt")
for i, k in enumerate(["att", "vz", "tmus"]):
    ev[f"S{11+i}"] = r(f"peer-{k}-q3-2026.txt")
v = json.load(open(f"{d}/raw/velocity.json")); rows = v["rows"]
fmt = lambda x: "%.2f" % x
parts = [f"{x['month']}: raw {x['raw']} (tier 1.0: {x['t1']}, tier 0.6: {x['t6']}, tier 0.25: {x['t25']}), weighted {fmt(x['weighted'])}, operating {fmt(x['operating'])}, market {fmt(x['market'])}, other {fmt(x['other'])}" for x in rows]
ev["S14"] = (f"Faraday evidence pack {v['pack_id']} for Vodafone, window 2025-12-06 to 2026-12-06. Distinct headlines: 678 (671 in the current year). "
  f"January to November 2026: {sum(x['raw'] for x in rows)} distinct headlines, of which {sum(x['t1'] for x in rows)} at tier 1.0, {sum(x['t6'] for x in rows)} at tier 0.6 and {sum(x['t25'] for x in rows)} at tier 0.25. "
  "Weights: issuer or partner release, SEC filing or newswire 1.0, named trade or business publisher 0.6, social, aggregator or stock-commentary site 0.25. "
  "Theme from headline: operating (networks, data centres, contracts, spectrum, satellite, products, results), market (share price, ratings, analysts, stakes), other. Per month: " + "; ".join(parts) + ".")
art = open(f"{d}/raw/artifacts-src.txt").read()
blocks = {}
for b in re.split(r"^=== artifact ", art, flags=re.M)[1:]:
    head, _, body = b.partition("\n"); blocks[head.split(" ")[0][:8]] = re.sub(r"\s+", " ", body).strip()
order = ["c82e3062", "e2d02806", "67e5c9eb", "f094be8f", "ab7b78a0", "98aefbac", "3ee536f2", "25731130"]
for i, k in enumerate(order): ev[f"S{15+i}"] = blocks[k]
note = ("S1-S10: verbatim text of SEC EDGAR Form 6-K documents furnished by Vodafone Group Plc (CIK 839923): H1 FY27 results (2026-11-10), Q1 FY27 trading update (2026-07-27), "
  "FY26 preliminary results (2026-05-12), Q3 FY26 trading update (2026-02-05), Skaylink completion (2025-12-17), VodafoneZiggo sale (2026-02-18), Greece fibre JV heads of terms (2026-06-10), "
  "OXG new shareholder completion (2026-10-30), VodafoneThree investor briefing (2026-10-08) and Executive Committee changes (2026-12-03). "
  "S11-S13: verbatim opening text of the third-quarter 2026 results releases of AT&T (8-K exhibit 99.1), Verizon (8-K exhibit 99) and T-Mobile US (8-K exhibit 99.1). "
  "All SEC documents fetched 2026-12-05 via public.artifact_body_sec_http_get; HTML stripped by SQL regex; HTML entities decoded (Python html.unescape); whitespace collapsed. "
  "Long documents are excerpted as contiguous verbatim slices joined with [...] (raw/*.txt hold the full stripped text). "
  "S14: computed in SQL from BL4 evidence pack dfa9ae75-7f53-4349-8178-9fc830711d87 (raw/velocity.sql, raw/velocity.json; weights per docs/bl4/batches/agent-brief.md). "
  "S15-S22: verbatim public.artifacts.raw_content of the cited artifacts (raw/artifacts-src.txt).")
out = {"_note": note}; out.update(ev)
json.dump(out, open(f"{d}/evidence.json", "w"), ensure_ascii=False, indent=1)
for k, x in out.items(): print(k, len(x), x[:80])
