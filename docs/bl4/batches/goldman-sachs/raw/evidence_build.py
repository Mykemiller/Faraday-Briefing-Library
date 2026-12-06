import json, re, sys
d = sys.argv[1]
r = lambda f: open(f"{d}/raw/{f}").read().strip()
ev = {}
ev["S1"] = r("q3-2026-release.txt")
ev["S2"] = r("q2-2026-release.txt")
ev["S3"] = r("q1-2026-release.txt")
ev["S4"] = r("q4-2025-release-lead.txt")
ev["S5"] = r("q3-2026-10q-excerpts.txt")
ev["S6"] = r("peer-ms-q3-2026.txt")
ev["S7"] = r("peer-jpm-q3-2026-a.txt") + " [...] " + r("peer-jpm-q3-2026-b.txt")
ev["S8"] = r("peer-bac-q3-2026-lead.txt") + " [...] " + r("peer-bac-q3-2026.txt")
ev["S9"] = r("peer-c-q3-2026.txt")
ev["S10"] = r("peer-apo-q3-2026-release.txt")
rows = json.load(open(f"{d}/raw/velocity.json"))
fmt = lambda x: ("%g" % float(x))
parts = [f"{x['m']}: raw {x['raw']} (tier 1.0: {x['t1']}, tier 0.6: {x['t6']}, tier 0.25: {x['t25']}), weighted {fmt(x['weighted'])}, operating {fmt(x['operating'])}, market {fmt(x['market'])}, other {fmt(x['other'])}" for x in rows]
tot = sum(x['raw'] for x in rows); t1 = sum(x['t1'] for x in rows); t6 = sum(x['t6'] for x in rows); t25 = sum(x['t25'] for x in rows)
ev["S11"] = ("Faraday evidence pack f69fb214-cdcf-47a9-8899-5ce0d58b3026 for Goldman Sachs, built 2026-12-05. Distinct headlines in the pack: 563 (554 in the current year). "
  f"January to November 2026, de-duplicated by month and headline: {tot} distinct headlines, of which {t1} at tier 1.0, {t6} at tier 0.6 and {t25} at tier 0.25. "
  "Weights: issuer release (goldmansachs.com, gs.com), SEC filing, financial filing or newswire 1.0, named trade or business publisher 0.6, social, aggregator or stock-commentary site 0.25. "
  "Theme from headline: operating (financings, deals, data centers, power, funds, results), market (share price, ratings, analysts, stakes), other. Per month: " + "; ".join(parts) + ".")
art = r("artifacts-src.txt")
blocks = [b for b in re.split(r"(?==== artifact )", art) if b.strip()]
for i, b in enumerate(blocks):
    b = re.sub(r"^=== artifact \S+ \| \S+ \| \d{4}-\d{2}-\d{2}\s*", "", b.strip())
    ev[f"S{12+i}"] = re.sub(r"\s+", " ", b).strip()
ev["_note"] = ("S1-S10: verbatim text of SEC EDGAR primary documents (Goldman Sachs 8-K exhibit 99.1 earnings releases for the fourth quarter of 2025 and the first three quarters of 2026; "
  "the third-quarter 2026 10-Q; peers' third-quarter 2026 8-K exhibit 99.1 releases), fetched 2026-12-05 via public.artifact_body_sec_http_get; scripts removed and HTML tags stripped by SQL regex; "
  "whitespace collapsed; HTML entities decoded with Python html.unescape (raw/*.txt). S4 is the leading portion of the fourth-quarter 2025 release; S5 is five verbatim passages of the 10-Q "
  "(business environment, loan concentrations, statements of changes in equity and cash flows, private credit and investments descriptions) joined with [...]; S6 and S9 are leading portions of the releases; "
  "S7 and S8 join two verbatim passages each with [...]; S10 is copied from the Blackstone batch raw file (same EDGAR document). "
  "S11: computed in SQL from BL4 evidence pack f69fb214-cdcf-47a9-8899-5ce0d58b3026 (raw/velocity.sql, raw/velocity.json; weights per docs/bl4/batches/agent-brief.md). "
  "S12-S22: verbatim public.artifacts.raw_content of the cited artifacts (raw/artifacts-src.txt).")
json.dump(ev, open(f"{d}/evidence.json", "w"), ensure_ascii=False, indent=1)
for k, x in ev.items(): print(k, len(x), x[:80].replace("\n"," "))
