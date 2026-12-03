import json, re, sys
d = sys.argv[1]
ws = lambda s: re.sub(r"\s+", " ", s).strip()
def body(f):
    t = open(f"{d}/raw/{f}").read()
    paras = t.split("\n\n")
    return ws(" ".join(paras[1:]))  # drop the "Source:" provenance paragraph
def lines_body(f):
    t = open(f"{d}/raw/{f}").read().split("\n")
    keep = [l.strip() for l in t[1:] if l.strip() and not l.startswith("Sheet ") and l.strip() != "[...]"]
    return ws(" [...] ".join(keep))
eqx = json.load(open(f"{d}/../equinix/evidence.json"))
ev = {}
ev["S1"] = body("s1-fy2026-h1-release.txt")
ev["S2"] = body("s2-fy2026-h1-presentation.txt")
ev["S3"] = lines_body("s3-fy2026-h1-supplementary.txt")
ev["S4"] = body("s4-fy2025-results.txt")
ev["S5"] = body("s5-fy2026-q1-release.txt")
ev["S6"] = body("s6-nttdata-bloom.txt")
ev["S7"] = eqx["S1"]; ev["S8"] = eqx["S6"]; ev["S9"] = eqx["S7"]; ev["S10"] = eqx["S8"]; ev["S11"] = eqx["S9"]; ev["S12"] = eqx["S10"]
v = json.load(open(f"{d}/raw/velocity.json"))
rows = v["rows"]; fmt = lambda x: "%.2f" % x
parts = [f"{x['month']}: raw {x['raw']} (tier 1.0: {x['t1']}, tier 0.6: {x['t6']}, tier 0.25: {x['t25']}), weighted {fmt(x['weighted'])}, operating {fmt(x['operating'])}, market {fmt(x['market'])}, other {fmt(x['other'])}" for x in rows]
ev["S13"] = (f"Faraday evidence pack {v['pack_id']} for NTT, window 2025-12-03 to 2026-12-03. Distinct headlines: 1,005 (993 in the current year). "
  f"January to November 2026: {sum(x['raw'] for x in rows)} distinct headlines, of which {sum(x['t1'] for x in rows)} at tier 1.0, {sum(x['t6'] for x in rows)} at tier 0.6 and {sum(x['t25'] for x in rows)} at tier 0.25. "
  "Weights: issuer or partner release, filing or newswire 1.0, named trade or business publisher 0.6, social, aggregator or stock-commentary site 0.25. "
  "Theme from headline: operating (data centers, contracts, capacity, power, products, results), market (share price, ratings, analysts, REIT units), other. Per month: " + "; ".join(parts) + ".")
ev["S14"] = body("src-wmedia-bgrimm.txt")
ev["S15"] = body("src-wmedia-anthropic.txt")
note = ("S1-S5: verbatim text of NTT, Inc. investor-relations documents (group.ntt/en/ir; NTT is not an SEC registrant, so no EDGAR filings exist): "
  "the financial results release for the six months ended September 30, 2026 (2026-11-04), the matching results presentation (2026-11-04), the supplementary data workbook (2026-11-04), "
  "the results release for the fiscal year ended March 31, 2026 (2026-05-08) and the results release for the three months ended June 30, 2026 (2026-08-06). S6: NTT DATA news release (2026-11-05). "
  "Fetched 2026-12-03 via the Supabase http extension (public.abf_http_get through the r.jina.ai reader, which converts PDF and XLSX to text; rb_fetch_text returned empty bodies for group.ntt); "
  "whitespace collapsed. S1-S5 were ingested server-side into public.artifacts (crawler bl4-issuer-release-ingest_v1.0, auto_id MANUAL-FDY-581) and the excerpts read from those rows (raw/*.txt); passages are joined with [...]. "
  "Every excerpt was verified to occur verbatim (whitespace-collapsed) in the stored artifact or fetched text by an SQL position() check. "
  "NTT prints results in millions of yen (S1, S4, S5) or billions of yen (S2, S3); S3 is workbook text in which the reader keeps ** cell markup and Japanese labels, one line per workbook row, rows joined with [...], and its column order is FY2025 Q1, Q2, Q3, Q4, full year, then FY2026 Q1, Q2 (balance-sheet rows: June 30, September 30, December 31 2025, March 31, June 30 and September 30 2026); derived entries restate those figures with units. "
  "S7-S12: peer passages reused verbatim from docs/bl4/batches/equinix/evidence.json (S1, S6, S7, S8, S9, S10 there; same SEC URLs). "
  "S13: computed in SQL from BL4 evidence pack c612ed36-d8c9-41fb-9a73-5884dcfef41a (raw/velocity.sql, raw/velocity.json; weights per docs/bl4/batches/agent-brief.md). "
  "S14-S15: verbatim public.artifacts.raw_content of the cited W.Media artifacts (raw/src-*.txt).")
out = {"_note": note}; out.update(ev)
json.dump(out, open(f"{d}/evidence.json", "w"), ensure_ascii=False, indent=1)
for k, x in out.items(): print(k, len(x), x[:80])
