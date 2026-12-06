import json, re, sys
d = sys.argv[1]
r = lambda f: open(f"{d}/raw/{f}").read().strip()
ev = {}
ev["S1"] = r("q3-2026-10q-excerpts.txt")
ev["S2"] = r("q2-2026-10q-segments.txt")
ev["S3"] = r("q1-2026-10q-segments.txt")
ev["S4"] = r("fy2025-10k-segments.txt")
ev["S5"] = r("peer-bx-q3-2026-release.txt")
ev["S6"] = r("peer-apo-release.txt")
ev["S7"] = r("peer-owl-deck.txt")
ev["S8"] = r("peer-eqix-q3-2026-release.txt")
ev["S9"] = r("peer-dlr-q3-2026-release.txt")
rows = json.load(open(f"{d}/raw/velocity.json"))
fmt = lambda x: ("%g" % float(x))
parts = [f"{x['m']}: raw {x['raw']} (tier 1.0: {x['t1']}, tier 0.6: {x['t6']}, tier 0.25: {x['t25']}), weighted {fmt(x['weighted'])}, operating {fmt(x['operating'])}, market {fmt(x['market'])}, other {fmt(x['other'])}" for x in rows]
tot = sum(x['raw'] for x in rows); t1 = sum(x['t1'] for x in rows); t6 = sum(x['t6'] for x in rows); t25 = sum(x['t25'] for x in rows)
ev["S10"] = ("Faraday evidence pack 0b773201-31c0-4279-be03-dc5a6f945243 for KKR, built 2026-12-05. Distinct headlines in the pack: 534 (519 in the current year). "
  f"January to November 2026, de-duplicated by month and headline: {tot} distinct headlines, of which {t1} at tier 1.0, {t6} at tier 0.6 and {t25} at tier 0.25. "
  "Weights: issuer release (kkr.com), SEC filing or newswire 1.0, named trade or business publisher 0.6, social, aggregator or stock-commentary site 0.25. "
  "Theme from headline: operating (data centers, Helix, platforms, funds, deals, power, capacity, results), market (share price, ratings, analysts, stakes), other. Per month: " + "; ".join(parts) + ".")
arts = {a["artifact_id"]: a for a in json.load(open(f"{d}/raw/artifacts-src.json"))}
order = ["3fe8691d-8a79-47c5-801a-24fc30b98a63", "ad5fb514-b7ec-476b-a8d1-ed9eb2cfc697", "9e43208d-0cb9-4480-afea-20758c931e3a",
         "ba9f130a-aa10-4374-a8c6-5935484f1cbe", "f68979a0-f6c5-4d43-b277-2cdda910ee36", "8da3b4d8-86fb-41d2-a883-35427a2e956e",
         "b968be5d-321c-4bcd-a62a-3397134d83d9", "32fddb17-6150-407d-a31f-40dec5aeb9db", "3f47db4d-9125-4475-ac81-bd1a624daa7f",
         "08738376-9a14-453d-ae90-ac1a2bef9c34", "0eb6eda9-f97c-4646-b1b3-a224ea359d84", "1eb80971-43d6-415f-84af-6499b789dc09",
         "bc8d9c51-c8ba-4dad-bda9-b94a4c4c37c2", "6068e2d1-2b54-44e5-b35b-9582b22c10cd", "0afb6603-7fd1-46ec-af62-d1cdbae458c8"]
for i, aid in enumerate(order):
    ev[f"S{11+i}"] = re.sub(r"\s+", " ", arts[aid]["txt"]).strip()
ev["_note"] = ("S1-S4: verbatim text of KKR & Co. Inc. SEC EDGAR filings (CIK 1404912): S1 is fifteen verbatim passages of the Form 10-Q for the quarter ended 30 September 2026 joined with [...] "
  "(raw/excerpt_10q.py over raw/q3-2026-10q.txt); S2-S4 are the segment results passages of the Q2 2026 and Q1 2026 10-Qs and the 2025 10-K. "
  "KKR's 8-K exhibit 99.1 earnings releases for these quarters are image-only pages with no machine-readable text, so the 10-Q and 10-K filings are the primary results text. "
  "Fetched 2026-12-05 via artifact_body_sec_http_get; inline XBRL header and HTML tags stripped by SQL regex; whitespace collapsed; HTML entities decoded with Python html.unescape. "
  "S5-S9: peers' SEC 8-K exhibits (Blackstone, Apollo, Blue Owl, Equinix, Digital Realty), copied verbatim from the 2026-12-03 Blackstone batch raw files. "
  "S10: computed in SQL from BL4 evidence pack 0b773201-31c0-4279-be03-dc5a6f945243 (raw/velocity.sql, raw/velocity.json). "
  "S11-S25: verbatim public.artifacts.raw_content of the cited artifacts, whitespace collapsed (raw/artifacts-src.json).")
json.dump(ev, open(f"{d}/evidence.json", "w"), ensure_ascii=False, indent=1)
for k, x in ev.items(): print(k, len(x), x[:80].replace("\n", " "))
