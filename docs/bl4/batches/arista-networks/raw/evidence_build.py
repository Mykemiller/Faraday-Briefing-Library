import json, re, sys
d = sys.argv[1]
r = lambda f: re.sub(r"\s+", " ", open(f"{d}/raw/{f}").read()).strip()
def cut(t, start, end):
    i = t.find(start); assert i >= 0, start
    j = t.find(end, i + 1); assert j > i, end
    return t[i:j].strip()
def release(f, tables_start):
    t = r(f)
    a = t.find("Prepared Materials and Conference Call"); assert a > 0
    b = t.find(tables_start); assert b > 0
    c = t.find("Forward-Looking Statements This press release", b)
    if c < 0: c = len(t)
    return t[:a].strip() + " [...] " + t[b:c].strip()
ev = {}
ev["S1"] = release("q3-2026-release.txt", "ARISTA NETWORKS, INC. Condensed Consolidated Income Statements")
ev["S2"] = release("q2-2026-release.txt", "ARISTA NETWORKS, INC. Condensed Consolidated Income Statements")
ev["S3"] = release("q1-2026-release.txt", "ARISTA NETWORKS, INC. Condensed Consolidated Income Statements")
t4 = r("q4-2025-release.txt")
ev["S4"] = t4[:t4.find("Prepared Materials")].strip() if t4.find("Prepared Materials") > 0 else None
if ev["S4"] is None:
    ev["S4"] = t4[:t4.find("Forward-Looking Statements This press release")].strip()
ev["S4"] += " [...] " + t4[t4.find("ARISTA NETWORKS, INC. Condensed Consolidated Statements of Income"):].strip()
q = r("q3-2026-10q.txt")
ev["S5"] = " [...] ".join([
    cut(q, "Deferred Revenue and Other Performance Obligations", "Other Income (Expense), net Other income"),
    cut(q, "Purchase Commitments We outsource", "Guarantees"),
    cut(q, "The following table represents revenue based on", "Long-lived assets, net"),
    cut(q, "Historically, a limited number of customers", "We have experienced unpredictability"),
    cut(q, "We remain in a period of new product", "14 Table of Contents"),
    cut(q, "Revenue by Geography", "Operating Expenses (in millions"),
    cut(q, "Research and development expenses increased by", "Sales and marketing Sales and marketing"),
    cut(q, "Liquidity and Capital Resources", "Cash Flows (in millions)"),
    cut(q, "Cash Flows from Operating Activities", "18 Table of Contents"),
    cut(q, "In particular, we are primarily reliant", "Our reliance on component suppliers"),
    cut(q, "Moreover, these vendors may not collaborate", "Any of these factors"),
])
ev["S6"] = r("src-01a8b425.txt")
ev["S7"] = cut(r("peer-cisco-q1fy27.txt"), "CISCO REPORTS FIRST QUARTER EARNINGS", "Gross Margin -- On a GAAP basis") + " [...] " + cut(r("peer-cisco-q1fy27.txt"), "REVENUE FOR GROUPS OF SIMILAR PRODUCTS AND SERVICES", "CONDENSED CONSOLIDATED BALANCE SHEETS")
h = r("peer-hpe-q4fy26.txt")
ev["S8"] = cut(h, "HPE reports fourth quarter", "About HPE") if h.find("HPE reports fourth quarter") >= 0 else h[:h.find("About HPE")].strip()
ev["S9"] = cut(r("peer-broadcom-q3fy26.txt"), "Broadcom Inc. Announces Third Quarter", "The Company’s cash and cash equivalents")
c = r("peer-celestica-q3-2026.txt")
ev["S10"] = cut(c, "CELESTICA ANNOUNCES THIRD QUARTER 2026", "1 Celestica has two operating") + " [...] " + cut(c, "CCS segment revenue: $4.87 billion", "ATS segment revenue:")
nv = r("peer-nvidia-q3fy27-cfo.txt"); nvp = r("peer-nvidia-q3fy27-pr.txt")
ev["S11"] = cut(nv, "CFO Commentary on Third Quarter Fiscal 2027 Results", "We specialize in markets")
ev["S17"] = cut(nvp, "Expanded collaboration with Meta on AI agent Muse", "BlueField®-4 to scale training, inference and agents") + " BlueField®-4 to scale training, inference and agents"
v = json.load(open(f"{d}/raw/velocity.json"))
fmt = lambda x: ("%g" % x)
parts = [f"{x['month']}: raw {x['raw']} (tier 1.0: {x['t1']}, tier 0.6: {x['t6']}, tier 0.25: {x['t25']}), weighted {fmt(x['weighted'])}, operating {fmt(x['operating'])}, market {fmt(x['market'])}, other {fmt(x['other'])}" for x in v["rows"]]
ev["S12"] = ("Faraday evidence pack d0497c36-3f26-46ec-b9a4-3e67d7eb6387 for Arista Networks, window 2025-12-05 to 2026-12-05. Distinct headlines: 526 (522 in the current year); 779 raw artifacts, 633 linked, 12 primary documents, 2 own-domain items. "
  "January to November 2026: 510 distinct headlines, of which 12 at tier 1.0, 255 at tier 0.6 and 243 at tier 0.25. "
  "Weights: issuer or partner release, SEC filing or newswire 1.0, named trade or business publisher 0.6, social, aggregator or stock-commentary site 0.25. "
  "Theme from headline: operating (contracts, capacity, products, results), market (share price, ratings, analysts), other. Per month: " + "; ".join(parts) + ".")
ev["S13"] = r("src-147a185b.txt")
ev["S14"] = r("src-f8558407.txt")
ev["S15"] = r("src-c60937e7.txt")
ev["S16"] = r("src-1f9b8476.txt")
ev["_note"] = ("S1-S5, S7-S11 and S17: verbatim text of SEC EDGAR primary documents (Arista Networks Form 8-K exhibit 99.1 results releases for the fourth quarter of 2025 and the first, second and third quarters of 2026; passages of the Form 10-Q for the quarter ended 30 September 2026; peers' Form 8-K results exhibits, including NVIDIA's CFO commentary (S11) and results release (S17)), "
  "fetched through public.artifact_body_sec_http_get on 2026-12-05; HTML stripped by SQL regex; whitespace collapsed; common HTML entities decoded in SQL (raw/*.txt). "
  "Releases are trimmed to the narrative and the financial tables (conference-call details and forward-looking and non-GAAP boilerplate cut, marked [...]); the 10-Q is trimmed to eleven passages joined with [...]; peer texts are the leading narrative and the relevant table. "
  "S6 (Arista press release of 7 October 2026) and S13-S16 (Converge Digest articles) are the stored copies in public.artifacts.raw_content, used verbatim because non-SEC hosts cannot be fetched from this environment. "
  "S12: computed in SQL from BL4 evidence pack d0497c36-3f26-46ec-b9a4-3e67d7eb6387 (raw/velocity.sql, raw/velocity.json; weights per docs/bl4/batches/agent-brief.md).")
json.dump(ev, open(f"{d}/evidence.json", "w"), ensure_ascii=False, indent=1)
for k, x in ev.items(): print(k, len(x), x[:110])
