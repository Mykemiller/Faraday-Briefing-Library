import json, re, sys
d = sys.argv[1]
r = lambda f: open(f"{d}/raw/{f}").read().strip()
ev = {}
ev["S1"] = r("q3-2026-release.txt")
ev["S2"] = r("q2-2026-release.txt")
ev["S3"] = r("q1-2026-release.txt")
ev["S4"] = r("q3-2026-10q-excerpts.txt")
ev["S5"] = r("bxdc-ex991.txt")
ev["S6"] = r("bxdc-ex992.txt")
ev["S7"] = r("apo-release.txt")
ev["S8"] = r("owl-deck.txt")
ev["S9"] = r("peer-eqix-q3-2026-release.txt")
ev["S10"] = r("peer-dlr-q3-2026-release.txt")
ev["S11"] = r("peer-irm-q3-2026.txt")
rows = json.load(open(f"{d}/raw/velocity.json"))
fmt = lambda x: ("%g" % float(x))
parts = []
for x in rows:
    parts.append(f"{x['m']}: raw {x['raw']} (tier 1.0: {x['t1']}, tier 0.6: {x['t6']}, tier 0.25: {x['t25']}), weighted {fmt(x['weighted'])}, operating {fmt(x['operating'])}, market {fmt(x['market'])}, other {fmt(x['other'])}")
tot = sum(x['raw'] for x in rows); t1 = sum(x['t1'] for x in rows); t6 = sum(x['t6'] for x in rows); t25 = sum(x['t25'] for x in rows)
ev["S12"] = ("Faraday evidence pack defa8fc8-299b-4bb1-9de5-4ed76b0c53e8 for Blackstone, built 2026-12-03. Distinct headlines in the pack: 866 (858 in the current year). "
  f"January to November 2026, de-duplicated by month and headline: {tot} distinct headlines, of which {t1} at tier 1.0, {t6} at tier 0.6 and {t25} at tier 0.25. "
  "Weights: issuer release (blackstone.com, bxdc.com), SEC filing or newswire 1.0, named trade or business publisher 0.6, social, aggregator or stock-commentary site 0.25. "
  "Theme from headline: operating (data centers, campuses, funds, deals, capacity, results), market (share price, ratings, analysts, stakes), other. Per month: " + "; ".join(parts) + ".")
art = r("artifacts-src.txt")
blocks = re.split(r"^=== artifact .*$", art, flags=re.M)[1:]
for i, b in enumerate(blocks):
    ev[f"S{13+i}"] = re.sub(r"\s+", " ", b).strip()
ev["_note"] = ("S1-S11: verbatim text of SEC EDGAR primary documents (Blackstone 8-K exhibit 99.1 earnings releases for Q1 to Q3 2026 and the Q3 2026 10-Q; "
  "Blackstone Digital Infrastructure Trust 8-K exhibits 99.1 and 99.2 of 16 November 2026; peers' 8-K exhibits 99), fetched 2026-12-03 via the Supabase http extension "
  "(artifact_body_sec_http_get for sec.gov, rb_fetch_text otherwise); HTML stripped by SQL regex; whitespace collapsed; HTML entities decoded with Python html.unescape (raw/*.txt). "
  "S4 is three verbatim passages of the 10-Q (cash flow statement, note 1 organization, Real Estate strategy description) joined with [...]. "
  "S7 and S8 are the leading portions of the Apollo release and the Blue Owl results document; S9-S11 are copied from the same-day Equinix batch raw files. "
  "S12: computed in SQL from BL4 evidence pack defa8fc8-299b-4bb1-9de5-4ed76b0c53e8 (raw/velocity.sql, raw/velocity.json; weights per docs/bl4/batches/agent-brief.md). "
  "S13-S23: verbatim public.artifacts.raw_content of the cited artifacts (raw/artifacts-src.txt).")
json.dump(ev, open(f"{d}/evidence.json", "w"), ensure_ascii=False, indent=1)
for k, x in ev.items(): print(k, len(x), x[:90].replace("\n"," "))
