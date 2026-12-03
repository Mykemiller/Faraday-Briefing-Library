import json, re, sys
d = sys.argv[1]
r = lambda f: open(f"{d}/raw/{f}").read().strip()
cw = json.load(open(f"{d}/../coreweave/evidence.json"))
ev = {}
files = ["q3-2026-release.txt","q3-2026-letter.txt","q2-2026-release.txt","q2-2026-letter.txt",
         "q1-2026-release.txt","q1-2026-letter.txt","q4-2025-release.txt","q4-2025-letter.txt",
         "q3-2025-letter.txt","pr-2026-03-16.txt","pr-2026-10-22.txt"]
for i, f in enumerate(files): ev[f"S{i+1}"] = r(f)
ev["S12"] = cw["S1"]; ev["S13"] = cw["S8"]; ev["S14"] = cw["S9"]; ev["S15"] = cw["S10"]; ev["S16"] = cw["S11"]
ev["S17"] = open(f"{d}/../equinix/raw/peer-apld-fq1-2027.txt").read().strip()
v = json.load(open(f"{d}/raw/velocity.json"))
fmt = lambda x: ("%g" % x)
parts = [f"{x['month']}: raw {x['raw']} (tier 1.0: {x['t1']}, tier 0.6: {x['t6']}, tier 0.25: {x['t25']}), weighted {fmt(x['weighted'])}, operating {fmt(x['operating'])}, market {fmt(x['market'])}, other {fmt(x['other'])}" for x in v["rows"]]
ev["S18"] = ("Faraday evidence pack d9c28d9c-c56a-410f-86da-d38e2970b064 for Nebius, window 2025-12-03 to 2026-12-03. Distinct headlines: 925 (919 in the current year). "
  "January to November 2026: 875 distinct headlines, of which 34 at tier 1.0, 574 at tier 0.6 and 267 at tier 0.25. "
  "Weights: issuer or partner release, SEC filing or newswire 1.0, named trade or business publisher 0.6, social, aggregator or stock-commentary site 0.25. "
  "Theme from headline: operating (contracts, capacity, products, results), market (share price, ratings, analysts), other. Per month: " + "; ".join(parts) + ".")
art = r("artifacts-src.txt")
blocks = re.split(r"^=== artifact .*$", art, flags=re.M)[1:]
for i, b in enumerate(blocks): ev[f"S{19+i}"] = re.sub(r"\s+", " ", b).strip()
ev["_note"] = ("S1-S11: verbatim text of SEC EDGAR primary documents for Nebius Group N.V. (Form 6-K exhibits 99.1 earnings releases and 99.2 shareholder letters for Q3 2025 to Q3 2026, and two 6-K exhibit 99.1 press releases) "
  "fetched 2026-12-02/03 via the Supabase http extension (artifact_body_sec_http_get for sec.gov), HTML stripped by SQL regex, HTML entities decoded with Python html.unescape and whitespace collapsed (raw/*.txt). "
  "S12-S16: peer passages reused verbatim from docs/bl4/batches/coreweave/evidence.json (S1, S8, S9, S10, S11 there; same SEC URLs). "
  "S17: Applied Digital release reused verbatim from docs/bl4/batches/equinix/raw/peer-apld-fq1-2027.txt. "
  "S18: computed in SQL from BL4 evidence pack d9c28d9c-c56a-410f-86da-d38e2970b064 (raw/velocity.sql, raw/velocity.json; weights per docs/bl4/batches/agent-brief.md). "
  "S19-S23: verbatim public.artifacts.raw_content of the cited artifacts (raw/artifacts-src.txt; S22 joins two passages with [...]).")
out = {"_note": ev.pop("_note")}; out.update(ev)
json.dump(out, open(f"{d}/evidence.json", "w"), ensure_ascii=False, indent=1)
for k, x in out.items(): print(k, len(x), x[:80])
