import json, re, sys
d = sys.argv[1]
B = d.rsplit("/", 1)[0]
r = lambda f: re.sub(r"\s+", " ", open(f"{d}/raw/{f}").read()).strip()
ev = {}
ev["S1"] = r("investor-briefing-q2fy26.txt")
ev["S2"] = r("financial-report-q2fy26.txt")
ev["S3"] = r("datasheet-q2fy26.txt")
ev["S4"] = r("call-q2fy26.txt")
ev["S5"] = r("us-ai-dc-slide.txt")
bx = json.load(open(f"{B}/blackstone/evidence.json"))
ev["S6"] = bx["S1"]; ev["S7"] = bx["S9"]; ev["S8"] = bx["S10"]
ev["S9"] = json.load(open(f"{B}/oracle/evidence.json"))["S1"]
ev["S10"] = json.load(open(f"{B}/coreweave/evidence.json"))["S1"]
ev["S11"] = json.load(open(f"{B}/broadcom/evidence.json"))["S1"]
v = json.load(open(f"{d}/raw/velocity.json"))
rows = v["rows"] if isinstance(v, dict) else v
fmt = lambda x: ("%g" % x)
parts = [f"{x['month']}: raw {x['raw']} (tier 1.0: {x['t1']}, tier 0.6: {x['t6']}, tier 0.25: {x['t25']}), weighted {fmt(x['weighted'])}, operating {fmt(x['operating'])}, market {fmt(x['market'])}, other {fmt(x['other'])}" for x in rows]
T = lambda k: sum(x[k] for x in rows)
ev["S12"] = ("Faraday evidence pack cd08eb7b-4089-447b-a294-03fcb2baeb20 for SoftBank Group, window 2025-12-03 to 2026-12-03. Distinct headlines: 548 (535 in the current year); 755 raw artifacts, 703 linked, 12 own-domain items. "
  f"January to November 2026, distinct headlines per month, tier-weighted: {T('raw')} distinct headlines ({T('t1')} at tier 1.0, {T('t6')} at tier 0.6, {T('t25')} at tier 0.25); weighted total {fmt(round(T('weighted'),2))}, operating {fmt(round(T('operating'),2))}, market {fmt(round(T('market'),2))}, other {fmt(round(T('other'),2))}. Monthly: " + "; ".join(parts) + ".")
ev["_note"] = ("S1-S5: verbatim text of SoftBank Group investor-relations PDFs published on group.softbank (S1 the Q2 FY2026 investor briefing presentation, which carries the finance, SoftBank Vision Funds and Arm sections; S2 the consolidated financial report for the six months ended 30 September 2026; S3 the Q2 FY2026 earnings data sheet; S4 the Q2 FY2026 earnings conference call transcript; S5 the U.S. AI data center slide), "
  "fetched via the Supabase http extension (abf_http_get through the r.jina.ai PDF reader for group.softbank PDFs, rb_fetch_text otherwise), stored in public.artifacts, saved to raw/*.txt; whitespace collapsed. Yen amounts are as printed (tables in ¥ billions or millions of yen as labelled in each source). "
  "S6-S11: verbatim SEC EDGAR exhibit 99.1 texts already fetched on 2026-12-03 for other BL4-10 subjects, reused read-only: S6 Blackstone Q3 2026, S7 Equinix Q3 2026 and S8 Digital Realty Q3 2026 (docs/bl4/batches/blackstone evidence S1, S9, S10), S9 Oracle Q1 FY27 (oracle S1), S10 CoreWeave Q3 2026 (coreweave S1), S11 Broadcom Q3 FY26 (broadcom S1); fetched via the Supabase http extension (artifact_body_sec_http_get for sec.gov) or fetch-doc.mjs as stated in those folders. "
  "S12: computed in SQL from BL4 evidence pack cd08eb7b-4089-447b-a294-03fcb2baeb20 (raw/velocity.sql, raw/velocity.json; weights per docs/bl4/batches/agent-brief.md).")
json.dump(ev, open(f"{d}/evidence.json", "w"), ensure_ascii=False, indent=1)
for k, x in ev.items(): print(k, len(x), x[:80])
