import json, re, sys
d = sys.argv[1]
r = lambda f: re.sub(r"\s+", " ", open(f"{d}/raw/{f}").read()).strip()
corn = json.load(open(f"{d}/../../pilot/corning/evidence.json"))
brcm = json.load(open(f"{d}/../broadcom/evidence.json"))
ev = {}
for i, f in enumerate(["q3-2026-report.txt", "q2-2026-report.txt", "q4-2025-report.txt", "recast-2025.txt", "calendar-2027.txt"]):
    ev[f"S{i+1}"] = r(f)
ev["S6"] = corn["S1"]; ev["S7"] = corn["S16"]; ev["S8"] = corn["S17"]; ev["S9"] = corn["S18"]
ev["S10"] = brcm["S14"]; ev["S11"] = brcm["S15"]
v = json.load(open(f"{d}/raw/velocity.json"))
fmt = lambda x: ("%.2f" % x)
parts = [f"{x['month']}: raw {x['raw']} (tier 1.0: {x['t1']}, tier 0.6: {x['t6']}, tier 0.25: {x['t25']}), weighted {fmt(x['weighted'])}, operating {fmt(x['operating'])}, market {fmt(x['market'])}, other {fmt(x['other'])}" for x in v["rows"]]
rows = v["rows"]
ev["S12"] = (f"Faraday evidence pack {v['pack_id']} for Nokia, window 2025-12-03 to 2026-12-03. Distinct headlines: 782 (775 in the current year). "
  f"January to November 2026: {sum(x['raw'] for x in rows)} distinct headlines, of which {sum(x['t1'] for x in rows)} at tier 1.0, {sum(x['t6'] for x in rows)} at tier 0.6 and {sum(x['t25'] for x in rows)} at tier 0.25. "
  "Weights: issuer or partner release, SEC filing or newswire 1.0, named trade or business publisher 0.6, social, aggregator or stock-commentary site 0.25. "
  "Theme from headline: operating (contracts, networks, optical, capacity, products, results), market (share price, ratings, analysts), other. Per month: " + "; ".join(parts) + ".")
art = open(f"{d}/raw/artifacts-src.txt").read()
blocks = re.split(r"^=== artifact .*$", art, flags=re.M)[1:]
for i, b in enumerate(blocks): ev[f"S{13+i}"] = re.sub(r"\s+", " ", b).strip()
note = ("S1-S5: verbatim text of SEC EDGAR Form 6-K documents furnished by Nokia Corporation (CIK 924613): the Q3 2026 interim report (2026-10-22), "
  "the Q2 and half year 2026 report (2026-07-23), the Q4 and full year 2025 report (2026-01-29), the recast segment results release (2026-01-29) and the 2027 financial calendar (2026-12-01). "
  "Fetched 2026-12-03 via the Supabase http extension (artifact_body_sec_http_get for sec.gov, rb_fetch_text otherwise); HTML stripped by SQL regex; whitespace collapsed; "
  "HTML entities decoded (Python html.unescape). The four results documents were ingested server-side into public.artifacts (crawler bl4-issuer-release-ingest_v1.0, auto_id MANUAL-FDY-581) and the excerpts read from those rows (raw/*.txt); passages are joined with [...]. "
  "Nokia prints thousands with a space (2 158 = 2,158); derived entries restate those figures. "
  "S6-S9: peer passages reused verbatim from docs/bl4/pilot/corning/evidence.json (S1, S16, S17, S18 there; same SEC URLs). S10-S11: reused verbatim from docs/bl4/batches/broadcom/evidence.json (S14, S15 there). "
  "S12: computed in SQL from BL4 evidence pack 39966e47-0be9-4e03-a10e-6aa5d508b15f (raw/velocity.sql, raw/velocity.json; weights per docs/bl4/batches/agent-brief.md). "
  "S13-S17: verbatim public.artifacts.raw_content of the cited artifacts (raw/artifacts-src.txt; joins passages with [...]); the publisher pages returned empty bodies via rb_fetch_text.")
out = {"_note": note}; out.update(ev)
json.dump(out, open(f"{d}/evidence.json", "w"), ensure_ascii=False, indent=1)
for k, x in out.items(): print(k, len(x), x[:90])
