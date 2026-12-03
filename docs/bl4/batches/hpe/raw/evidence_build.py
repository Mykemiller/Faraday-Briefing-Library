import json, re, sys
d = sys.argv[1]
r = lambda f: re.sub(r"\s+", " ", open(f"{d}/raw/{f}").read()).strip()
def release(f):
    t = r(f)
    a = t.find("About HPE")
    b = t.find("Condensed Consolidated Statements of Earnings")
    c = t.find("Use of non-GAAP financial measures To supplement")
    if c < 0: c = len(t)
    return t[:a].strip() + " [...] " + t[b:c].strip()
ev = {}
ev["S1"] = release("q4-fy26-release-full.txt")
ev["S2"] = release("q3-fy26-release-full.txt")
ev["S3"] = release("q2-fy26-release-full.txt")
ev["S4"] = release("q1-fy26-release-full.txt")
m = r("tenq-mdna.txt")
def cut(t, start, end):
    i = t.find(start); j = t.find(end, i + 1); return t[i:j].strip()
ev["S5"] = " [...] ".join([
    cut(m, "Supply Chain: We have experienced", "Recurring Revenue and Consumption Models"),
    cut(m, "We have, in the past, entered into contracts", "practices. We remain focused"),
    cut(m, "Networking For the three months ended July 31,", "CRITICAL ACCOUNTING POLICIES"),
    cut(m, "Our working capital metrics and cash conversion impacts", "Investing Activities For the nine months"),
])
inv = r("investorday-full.txt"); ev["S6"] = inv[:inv.find("About HPE")].strip()
ev["S7"] = r("peer-dell-q3-fy27.txt")
ev["S8"] = r("peer-cisco.txt")
ev["S9"] = r("peer-arista.txt")
ev["S10"] = r("peer-smci.txt")
v = json.load(open(f"{d}/raw/velocity.json"))
fmt = lambda x: ("%g" % x)
parts = [f"{x['month']}: raw {x['raw']} (tier 1.0: {x['t1']}, tier 0.6: {x['t6']}, tier 0.25: {x['t25']}), weighted {fmt(x['weighted'])}, operating {fmt(x['operating'])}, market {fmt(x['market'])}, other {fmt(x['other'])}" for x in v["rows"]]
ev["S11"] = ("Faraday evidence pack aeb52329-e957-4cab-b15a-2fd0085d93dd for Hewlett Packard Enterprise, window 2025-12-03 to 2026-12-03. Distinct headlines: 542 (529 in the current year); 675 raw artifacts, 623 linked, 12 primary documents, 1 own-domain item. "
  "January to November 2026: 507 distinct headlines, of which 13 at tier 1.0, 390 at tier 0.6 and 104 at tier 0.25. "
  "Weights: issuer or partner release, SEC filing or newswire 1.0, named trade or business publisher 0.6, social, aggregator or stock-commentary site 0.25. "
  "Theme from headline: operating (contracts, capacity, products, results), market (share price, ratings, analysts), other. Per month: " + "; ".join(parts) + ".")
ev["S12"] = r("src-convergedigest-q4.txt")
ev["S13"] = r("src-convergedigest-investorday.txt")
ev["S14"] = r("src-siliconangle-q4.txt")
ev["_note"] = ("S1-S10: verbatim text of SEC EDGAR primary documents (HPE Form 8-K exhibit 99.1 results releases for the first to fourth quarters of fiscal 2026, the fiscal 2026 third-quarter Form 10-Q, the 30 September 2026 Networking Investor Day exhibit 99.1; peers' 8-K exhibits 99.1), "
  "fetched via the Supabase http extension (artifact_body_sec_http_get for sec.gov, rb_fetch_text otherwise); HTML stripped by SQL regex; whitespace collapsed; HTML entities decoded with Python html.unescape (raw/*.txt). "
  "HPE releases are trimmed to the narrative and the financial tables (the forward-looking and non-GAAP boilerplate is cut, marked [...]); the 10-Q is trimmed to four MD&A passages joined with [...]; S8-S10 are the leading portions of the peer releases. "
  "S7 (Dell third quarter fiscal 2027) reuses the verbatim text fetched the same way on 2026-12-03 for docs/bl4/batches/ibm. "
  "S11: computed in SQL from BL4 evidence pack aeb52329-e957-4cab-b15a-2fd0085d93dd (raw/velocity.sql, raw/velocity.json; weights per docs/bl4/batches/agent-brief.md). "
  "S12-S14: rb_fetch_text returned empty bodies for convergedigest.com and siliconangle.com, so the stored copies in public.artifacts.raw_content (matched on source_url) are used verbatim.")
json.dump(ev, open(f"{d}/evidence.json", "w"), ensure_ascii=False, indent=1)
for k, x in ev.items(): print(k, len(x), x[:90])
