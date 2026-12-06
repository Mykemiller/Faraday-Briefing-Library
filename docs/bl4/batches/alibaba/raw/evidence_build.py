import json, re, sys, html
d = sys.argv[1]
r = lambda f: re.sub(r"\s+", " ", html.unescape(open(f"{d}/raw/{f}").read())).strip()
ev = {}
ev["S1"] = r("q3-2026-release.txt")
ev["S2"] = r("q2-2026-release.txt")
ev["S3"] = r("q4fy26-release.txt")
ev["S4"] = r("20f-fy2026-excerpts.txt")
ev["S5"] = r("placement-completion-6k.txt")
ev["S6"] = r("src-dcd-20gw.txt")
ev["S7"] = r("src-dcd-69bn.txt")
ev["S8"] = r("src-wmedia-regions.txt")
ev["S9"] = r("src-wmedia-malaysia.txt")
ev["S10"] = r("src-wmedia-brazil.txt")
v = json.load(open(f"{d}/raw/velocity.json"))
fmt = lambda x: ("%g" % x)
parts = [f"{x['month']}: raw {x['raw']} (tier 1.0: {x['t1']}, tier 0.6: {x['t6']}, tier 0.25: {x['t25']}), weighted {fmt(x['weighted'])}, operating {fmt(x['operating'])}, market {fmt(x['market'])}, other {fmt(x['other'])}" for x in v["rows"]]
ev["S11"] = ("Faraday evidence pack 561872c8-ef7b-4496-a8c7-d2e794f6a97e for Alibaba Group, window 2025-12-04 to 2026-12-04. Distinct headlines: 432 (431 in the current year); 653 raw artifacts, 638 linked, 1 own-domain item. "
  "January to November 2026: 425 distinct headlines, of which 7 at tier 1.0, 352 at tier 0.6 and 66 at tier 0.25; weighted total 234.7. "
  "Weights: issuer or partner release, SEC filing or newswire 1.0, named trade or business publisher 0.6, social, aggregator or stock-commentary site 0.25. "
  "Theme from headline: operating (contracts, capacity, products, results), market (share price, ratings, analysts), other. Per month: " + "; ".join(parts) + ".")
cw = json.load(open(f"{d}/../coreweave/evidence.json"))
nb = json.load(open(f"{d}/../nebius/evidence.json"))
ev["S12"] = cw["S1"]; ev["S13"] = cw["S8"]; ev["S14"] = cw["S9"]; ev["S15"] = cw["S10"]; ev["S16"] = cw["S11"]
ev["S17"] = nb["S1"]
ev["_note"] = ("S1-S5: verbatim text of SEC EDGAR documents for Alibaba Group Holding Limited (CIK 1577552): Form 6-K exhibit 99.1 results announcements for the September, June and March quarters of 2026, the fiscal 2026 Form 20-F and the 26 August 2026 Form 6-K placing completion release, "
  "fetched via the Supabase http extension (artifact_body_sec_http_get for sec.gov, rb_fetch_text otherwise); HTML stripped by SQL regex; whitespace collapsed; HTML entities decoded with Python html.unescape (raw/*.txt keeps the entities as fetched). "
  "The three results exhibits were ingested into public.artifacts the same day (artifacts e81aa2d1-3dc5-4be2-af3f-4723ce608b71, 9f4d278e-e94c-4e17-8ba4-7537c5f48763, 1de57624-c1a7-4fb3-8353-5840c89755b2) and the excerpts are copied from that stored text. "
  "Non-adjacent passages of one document are joined with [...]; long documents are trimmed to the passages used. "
  "S6-S7 (DatacenterDynamics): rb_fetch_text returned empty bodies, so the pages were fetched through public.abf_http_get via the r.jina.ai reader (the PDF route in agent-brief-cloud.md); article text only. "
  "S8-S10 (W.Media): stored copies in public.artifacts.raw_content (matched on source_url), verbatim. "
  "S11: computed in SQL from BL4 evidence pack 561872c8-ef7b-4496-a8c7-d2e794f6a97e (raw/velocity.sql, raw/velocity.json; weights per docs/bl4/batches/agent-brief.md). "
  "S12-S16: peer passages reused verbatim from docs/bl4/batches/coreweave/evidence.json (S1, S8, S9, S10, S11 there; same SEC URLs). S17: Nebius release reused verbatim from docs/bl4/batches/nebius/evidence.json S1.")
json.dump(ev, open(f"{d}/evidence.json", "w"), ensure_ascii=False, indent=1)
for k, x in ev.items(): print(k, len(x), x[:80])
