import json, re, sys
d = sys.argv[1]
r = lambda f: re.sub(r"\s+", " ", open(f"{d}/raw/{f}").read()).strip()
B = json.load(open(f"{d}/../broadcom/evidence.json"))
I = json.load(open(f"{d}/../intel/evidence.json"))
ev = {}
ev["S1"] = r("q4-fy26-release.txt")
ev["S2"] = r("q3-fy26-release.txt")
ev["S3"] = r("q2-fy26-release.txt")
ev["S4"] = r("q1-fy26-release.txt")
ev["S5"] = r("q4-fy25-release.txt")
ev["S6"] = r("fy26-10k-excerpts.txt")
ev["S7"] = r("8k-2026-09-08-amazon-warrant.txt")
ev["S8"] = r("qcom-2026-06-24-dragonfly-release.txt")
ev["S9"] = B["S12"]
ev["S10"] = B["S13"]
ev["S11"] = B["S14"]
ev["S12"] = I["S13"]
i1 = I["S1"]
a = i1.index("Business Unit Summary"); b = i1.index("Total net revenue $16.5 up 21%") + len("Total net revenue $16.5 up 21%")
c = i1.index("Supplemental Operating Segment Results"); e = i1.index("Operating income (loss) $ 2", c) + len("Operating income (loss) $ 2,285 $ 3,039")
ev["S13"] = i1[:i1.index("SANTA CLARA")].strip() + " [...] " + i1[a:b] + " [...] " + i1[c:e]
v = json.load(open(f"{d}/raw/velocity.json"))
fmt = lambda x: ("%g" % x)
parts = [f"{x['month']}: raw {x['raw']} (tier 1.0: {x['t1']}, tier 0.6: {x['t6']}, tier 0.25: {x['t25']}), weighted {fmt(x['weighted'])}, operating {fmt(x['operating'])}, market {fmt(x['market'])}, other {fmt(x['other'])}" for x in v["rows"]]
tr = sum(x['raw'] for x in v['rows']); t1 = sum(x['t1'] for x in v['rows']); t6 = sum(x['t6'] for x in v['rows']); t25 = sum(x['t25'] for x in v['rows'])
ev["S14"] = ("Faraday evidence pack e7e827d8-c1ec-468f-b054-20a1aad955e2 for Qualcomm, window 2025-12-03 to 2026-12-03. Distinct headlines: 762 (742 in the current year); 1033 raw artifacts, 777 linked, 12 primary documents, 4 own-domain items. "
  f"January to November 2026: {tr} distinct headlines, of which {t1} at tier 1.0, {t6} at tier 0.6 and {t25} at tier 0.25. "
  "Weights: issuer or partner release, SEC filing or newswire 1.0, named trade or business publisher 0.6, social, aggregator or stock-commentary site 0.25. "
  "Theme from headline: operating (contracts, capacity, products, results), market (share price, ratings, analysts), other. Per month: " + "; ".join(parts) + ".")
ev["S15"] = r("convergedigest-2026-11-05.txt")
ev["S16"] = r("8k-2026-06-24-modular.txt")
ev["_note"] = ("S1-S7: verbatim text of SEC EDGAR documents for Qualcomm (8-K exhibit 99.1 earnings releases for fiscal Q4 2025 to fiscal Q4 2026; excerpts of the fiscal 2026 10-K joined with [...]; the 8-K report of 2026-09-08 on the Amazon warrant). S16: the 8-K report of 2026-06-24 on the Modular agreement, fetched the same way. "
  "Fetched via the Supabase http extension (artifact_body_sec_http_get for sec.gov, rb_fetch_text otherwise); HTML stripped by SQL regex; whitespace collapsed; HTML entities decoded with Python html.unescape (raw/*.txt). "
  "S2-S5 are the leading portions of each release. S8 (qualcomm.com release) and S15 (Converge Digest article) were fetched through the r.jina.ai reader via public.abf_http_get because rb_fetch_text returned an empty body; trimmed to the article text. "
  "S9-S11 (NVIDIA, AMD, Marvell) reuse verbatim the evidence fetched on 2026-12-02 for docs/bl4/batches/broadcom (S12-S14); S12 (Broadcom) and S13 (Intel) reuse verbatim excerpts of docs/bl4/batches/intel (S13 and S1, trimmed to the business-unit tables). "
  "S14: computed in SQL from BL4 evidence pack e7e827d8-c1ec-468f-b054-20a1aad955e2 (raw/velocity.sql, raw/velocity.json; weights per docs/bl4/batches/agent-brief.md).")
json.dump(ev, open(f"{d}/evidence.json", "w"), ensure_ascii=False, indent=1)
for k, x in ev.items(): print(k, len(x), x[:90])
