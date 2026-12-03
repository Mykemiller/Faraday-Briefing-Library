import json, re, sys, html
d = sys.argv[1]
r = lambda f: re.sub(r"\s+", " ", html.unescape(open(f"{d}/raw/{f}").read())).strip()
ev = {}
ev["S1"] = r("q3-26-release.txt")
ev["S2"] = r("q2-26-release.txt")
ev["S3"] = r("q1-26-release.txt")
ev["S4"] = r("q4-25-release.txt")
ev["S5"] = r("fs-q3-26.txt")
ev["S6"] = r("mgmt-report-3q26.txt")
ev["S7"] = r("transcript-3q26.txt")
ev["S8"] = r("board-6k-20261110.txt")
ev["S9"] = r("revenue-oct-2026.txt")
ev["S10"] = r("20f-2025.txt")
v = json.load(open(f"{d}/raw/velocity.json"))
fmt = lambda x: ("%g" % x)
parts = [f"{x['month']}: raw {x['raw']} (tier 1.0: {x['t1']}, tier 0.6: {x['t6']}, tier 0.25: {x['t25']}), weighted {fmt(x['weighted'])}, operating {fmt(x['operating'])}, market {fmt(x['market'])}, other {fmt(x['other'])}" for x in v["rows"]]
ev["S11"] = ("Faraday evidence pack 7652958e-4854-4664-999e-2aaab9a6d563 for Taiwan Semiconductor Manufacturing (TSMC), window 2025-12-03 to 2026-12-03. Distinct headlines: 686 (676 in the current year); 1,456 raw artifacts, 1,237 linked, 1 own-domain item. "
  "January to November 2026: 658 distinct headlines, of which 16 at tier 1.0, 582 at tier 0.6 and 60 at tier 0.25. "
  "Weights: issuer or partner release, SEC filing or newswire 1.0, named trade or business publisher 0.6, social, aggregator or stock-commentary site 0.25. "
  "Theme from headline: operating (contracts, capacity, products, results), market (share price, ratings, analysts), other. Per month: " + "; ".join(parts) + ".")
ev["S12"] = r("src-convergedigest-q3.txt")
ev["S13"] = r("src-convergedigest-gf-cowos.txt")
ev["S14"] = r("peer-intel-q3-2026.txt")
ev["S15"] = r("peer-globalfoundries-q3-2026.txt")
ev["S16"] = r("peer-nvidia-q3-fy27.txt")
ev["S17"] = r("peer-umc-q3-2026.txt")
ev["_note"] = ("S1-S5, S8-S10, S14-S17: verbatim text of SEC EDGAR documents (TSMC Form 6-K exhibit 99.1 results releases for the fourth quarter of 2025 and the first three quarters of 2026; the Form 6-K third-quarter 2026 consolidated financial statements; the 10 November 2026 Form 6-K board resolutions and October 2026 revenue report; the 2025 Form 20-F; peers' Form 8-K or 6-K results exhibits), "
  "fetched via the Supabase http extension (artifact_body_sec_http_get for sec.gov, rb_fetch_text otherwise); HTML stripped by SQL regex; whitespace collapsed; HTML entities decoded with Python html.unescape (raw/*.txt keeps the entities as fetched). "
  "Non-adjacent passages of one document are joined with [...]; long documents are trimmed to the passages used. "
  "S6 (3Q26 Management Report) and S7 (3Q26 earnings call transcript, LSEG StreetEvents, posted by TSMC) are PDFs on investor.tsmc.com: rb_fetch_text returned no usable text, so they were fetched through public.abf_http_get via the r.jina.ai reader (the Schneider route in agent-brief-cloud.md); S6 is also stored as artifact 4bc34f8a-7367-4114-a39f-78079e0ea3fb. "
  "S14 (Intel) and S15 (GlobalFoundries) reuse the verbatim text fetched for docs/bl4/batches/intel (its S1 and S10); S16 (NVIDIA) reuses docs/bl4/pilot/nvidia S1. "
  "S11: computed in SQL from BL4 evidence pack 7652958e-4854-4664-999e-2aaab9a6d563 (raw/velocity.sql, raw/velocity.json; weights per docs/bl4/batches/agent-brief.md). "
  "S12-S13: rb_fetch_text returned empty bodies for convergedigest.com, so the stored copies in public.artifacts.raw_content (matched on source_url) are used verbatim.")
json.dump(ev, open(f"{d}/evidence.json", "w"), ensure_ascii=False, indent=1)
for k, x in ev.items(): print(k, len(x), x[:80])
