import json, re, sys
d = sys.argv[1]
r = lambda f: open(f"{d}/raw/{f}").read().strip()

def windows(text, pairs):
    out = []
    for a, b in pairs:
        i = text.find(a)
        assert i >= 0, a
        j = text.find(b, i)
        assert j >= 0, b
        out.append(text[i:j + len(b)])
    return " [...] ".join(out)

q = r("q3-2026-10q-full.txt")
k = r("fy2025-10k-full.txt")
ev = {}
ev["S1"] = r("q3-2026-release.txt")
ev["S2"] = r("q2-2026-release.txt")
ev["S3"] = r("q1-2026-release.txt")
ev["S4"] = r("q4-2025-release.txt")
ev["S5"] = windows(q, [
 ("RESULTS OF OPERATIONS Summary Net income attributable to NEE increased", "qualify for clean energy tax credits."),
 ("FPL: Results of Operations FPL's net income increased", "solar generation additions and ongoing transmission and distribution additions."),
 ("Certain contracts with customers contain a fixed price which primarily relate to electric capacity sales through 2038", "as the capacity and services are provided."),
 ("Pending Business Combination – On May 15, 2026", "termination fee of approximately $ 2.2 billion."),
 ("As of September 30, 2026, estimated capital expenditures, on an accrual basis", "that is constructing a natural gas pipeline."),
 ("The following table provides a summary of capital investments for the nine months", "nuclear fuel purchases $ 27,554 $ 19,328"),
 ("As of September 30, 2026, NEE 's total net available liquidity", "Net available liquidity $ 7,899 $ 11,355 $ 19,254"),
 ("Operating revenues for the nine months ended September 30, 2026 increased $717 million", "revenues from new investments of approximately $695 million"),
 ("During the nine months ended September 30, 2026 and 2025, NEER capitalized interest", "NEER capitalized interest on construction projects of approximately $ 683 million and $ 477 million, respectively."),
])
ev["S6"] = windows(k, [
 ("FPL is a rate-regulated electric utility engaged primarily", "through more than 6 million customer accounts."),
 ("FPL also seeks to serve large-load customers, such as data centers,", "through December 2029 below)."),
 ("Base Rates Effective January 2026 through December 2029 – In January 2026", "consistent with prior base rate cases."),
 ("• FPL will implement tariffs for large-load customers", "with a load factor of at least 85%."),
 ("As of December 31, 2025 , FPL's resources for serving load consisted of", "FPL had 991 MW of battery storage capacity that delivers energy to the transmission system."),
 ("The NEER segment owns, develops, constructs, manages and operates", "with a total rate base of $3.2 billion as of December 31, 2025 ."),
 ("As of December 31, 2025, approximately 95% of NEER's net generating capacity", "was committed under long-term contracts."),
 ("In 2025, NEER added approximately 1,604 MW", "increased its backlog of contracted development projects."),
])
ev["S7"] = r("merger-ex991.txt")
v = r("vote-8k.txt"); ev["S8"] = v[v.find("Item 5.07"):]
ev["S9"] = r("peer-d-q3-2026.txt")
ev["S10"] = r("peer-so-q3-2026.txt")
ev["S11"] = r("peer-duk-q3-2026.txt")
ev["S12"] = r("peer-aep-q3-2026.txt")
ev["S13"] = r("peer-ceg-q3-2026.txt")
ev["S14"] = r("peer-bep-q3-2026.txt")
rows = json.load(open(f"{d}/raw/velocity.json"))["rows"]
fmt = lambda x: ("%g" % x)
parts = [f"{x['month']}: raw {x['raw']} (tier 1.0: {x['t1']}, tier 0.6: {x['t6']}, tier 0.25: {x['t25']}), weighted {fmt(x['weighted'])}, operating {fmt(x['operating'])}, market {fmt(x['market'])}, other {fmt(x['other'])}" for x in rows]
ev["S15"] = ("Faraday evidence pack 5d56f926-5696-488c-98d2-03d8d4460f7a for NextEra Energy, window 2025-12-06 to 2026-12-06. Distinct headlines: 419 (400 in the current year). "
  "January to November 2026: 394 distinct headlines, of which 28 at tier 1.0, 295 at tier 0.6 and 71 at tier 0.25. "
  "Weights: issuer or partner release, SEC filing, regulatory filing or newswire 1.0, named trade or business publisher 0.6, social, aggregator or stock-commentary site 0.25. "
  "Theme from headline: operating (contracts, capacity, hubs, backlog, merger, rates, results), market (share price, ratings, analysts, dividends, offerings), other. Per month: " + "; ".join(parts) + ".")
art = r("artifacts-src.txt")
blocks = re.split(r"^=== artifact .*$", art, flags=re.M)[1:]
for i, b in enumerate(blocks):
    ev[f"S{16+i}"] = re.sub(r"\s+", " ", b).strip()
ev["S21"] = r("d-10q-excerpts.txt")
ev["_note"] = ("S1-S14 and S21: verbatim text of SEC EDGAR primary documents fetched 2026-12-05 through the database (public.artifact_body_sec_http_get, sec.gov only), "
  "HTML stripped by SQL regex, HTML entities decoded with Python html.unescape and whitespace collapsed (raw/*.txt). "
  "S1-S4: NextEra Energy 8-K exhibit 99 earnings releases (Q3, Q2, Q1 2026 and Q4/FY 2025), full stripped text. S5: verbatim passages of the Q3 2026 quarterly report joined with [...]. "
  "S6: verbatim passages of the FY2025 annual report joined with [...]. S7: 8-K exhibit 99.1 (Dominion combination release). S8: Item 5.07 text of the special-meeting 8-K. "
  "S9-S14: peers' Q3 2026 results releases, full stripped text (S9-S12 identical to the files fetched for the Dominion Energy briefing the same day). "
  "S15: computed in SQL from BL4 evidence pack 5d56f926-5696-488c-98d2-03d8d4460f7a (raw/velocity.sql, raw/velocity.json). "
  "S16-S20: verbatim public.artifacts.raw_content of the cited artifacts (raw/artifacts-src.txt), whitespace collapsed. "
  "S21: verbatim passages of Dominion Energy's Q3 2026 quarterly report (copied from the Dominion Energy batch folder, fetched from SEC EDGAR 2026-12-05).")
json.dump(ev, open(f"{d}/evidence.json", "w"), ensure_ascii=False, indent=1)
for kk, x in ev.items(): print(kk, len(x), x[:90].replace("\n", " "))
