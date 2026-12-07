import json, re, sys
d = sys.argv[1]  # docs/bl4/batches/ericsson
R = lambda f: re.sub(r"\s+", " ", open(f"{d}/raw/{f}").read()).strip()
nok = json.load(open(f"{d}/../nokia/evidence.json"))
ari = json.load(open(f"{d}/../arista-networks/evidence.json"))
q3 = R("q3-2026-report.txt")
i_other = q3.find("Ericsson | Third quarter report 2026 . October 15, 2026 . Other Information 10")
i_fs = q3.find("Financial statements 17 Financial statements")
assert i_other > 0 and i_fs > 0
q2 = R("q2-2026-report.txt"); q1 = R("q1-2026-report.txt"); q4 = R("q4-2025-report.txt")
ev = {}
ev["S1"] = q3[:i_other] + " [...] " + q3[i_fs:]
ev["S2"] = q2[:q2.find("Parent Company Income after")]
_i = q2.find("Per Narvinger appointed new President and CEO")
assert _i > 0
_j = q2.find("Information on the share buyback", _i)
ev["S2"] += " [...] " + q2[_i:_j].strip()
ev["S3"] = q1[:q1.find("Parent Company Income after")]
ev["S4"] = q4
ev["S5"] = R("pr-2026-10-15-structure.txt")
ev["S6"] = nok["S1"] + " [...] " + R("peer-nokia-mi-q3-2026.txt")
ev["S7"] = ari["S7"]
ev["S8"] = ari["S1"]
ev["S9"] = nok["S9"]
v = json.load(open(f"{d}/raw/velocity.json")); rows = v["rows"]
fmt = lambda x: "%.2f" % x
parts = [f"{x['month']}: raw {x['raw']} (tier 1.0: {x['t1']}, tier 0.6: {x['t6']}, tier 0.25: {x['t25']}), weighted {fmt(x['weighted'])}, operating {fmt(x['operating'])}, market {fmt(x['market'])}, other {fmt(x['other'])}" for x in rows]
ev["S10"] = (f"Faraday evidence pack {v['pack_id']} for Ericsson, window 2025-12-05 to 2026-12-05. Distinct headlines: 510 (505 in the current year). "
  f"January to November 2026: {sum(x['raw'] for x in rows)} distinct headlines, of which {sum(x['t1'] for x in rows)} at tier 1.0, {sum(x['t6'] for x in rows)} at tier 0.6 and {sum(x['t25'] for x in rows)} at tier 0.25. "
  f"Weighted total {fmt(sum(x['weighted'] for x in rows))}: operating {fmt(sum(x['operating'] for x in rows))}, market {fmt(sum(x['market'] for x in rows))}, other {fmt(sum(x['other'] for x in rows))}. "
  "Weights: issuer or partner release, SEC filing or newswire 1.0, named trade or business publisher 0.6, social, aggregator or stock-commentary site 0.25. "
  "Theme from headline: operating (contracts, networks, radio, AI-RAN, capacity, products, results), market (share price, ratings, analysts), other. Per month: " + "; ".join(parts) + ".")
art = open(f"{d}/raw/artifacts-src.txt").read()
blocks = re.split(r"^=== artifact .*$", art, flags=re.M)[1:]
assert len(blocks) == 7, len(blocks)
for i, b in enumerate(blocks): ev[f"S{11+i}"] = re.sub(r"\s+", " ", b).strip()
note = ("S1-S5: verbatim text of SEC EDGAR documents furnished by Telefonaktiebolaget LM Ericsson (CIK 717826) on Form 6-K: the third quarter report 2026 (exhibit 99.1, 2026-10-15), "
  "the second quarter report 2026 (exhibit 99.1, 2026-07-14), the first quarter report 2026 (2026-04-17), the fourth quarter and full-year report 2025 (2026-01-23) and the press release on the simplification of the Group structure (exhibit 99.1, 2026-10-15). "
  "Fetched 2026-12-05 via public.artifact_body_sec_http_get; HTML stripped by SQL regex; whitespace collapsed; HTML entities decoded (Python html.unescape) (raw/*.txt). "
  "S1 omits the legal-proceedings, risk-factor, editor's-note and forward-looking-statement pages (marked [...]); S2 and S3 run from the start to the Parent Company section (S2 adds the Q2 report's list of quarterly press releases on the CEO change, marked [...]); the Q4 2025 text is the first part of the document. "
  "Ericsson prints SEK billions with a trailing 'b.' and tables in SEK million. "
  "S6: Nokia Q3 2026 interim report (SEC Form 6-K): the excerpt reused verbatim from docs/bl4/batches/nokia/evidence.json S1, plus the Mobile Infrastructure segment table read verbatim from the stored copy of the same SEC document (public.artifacts 4703ed7d). "
  "S7-S8: reused verbatim from docs/bl4/batches/arista-networks/evidence.json (S7 Cisco, S1 Arista). S9: Ciena, reused verbatim from docs/bl4/batches/nokia/evidence.json S9. "
  "S10: computed in SQL from BL4 evidence pack 1b822cb2-94cc-4240-a158-fc2abd3bcf94 (raw/velocity.sql, raw/velocity.json; weights per docs/bl4/batches/agent-brief.md). "
  "S11-S17: verbatim public.artifacts.raw_content of the cited publisher articles (raw/artifacts-src.txt); non-SEC hosts cannot be fetched from this environment.")
out = {"_note": note}; out.update(ev)
json.dump(out, open(f"{d}/evidence.json", "w"), ensure_ascii=False, indent=1)
for k, x in out.items(): print(k, len(x), x[:80])
