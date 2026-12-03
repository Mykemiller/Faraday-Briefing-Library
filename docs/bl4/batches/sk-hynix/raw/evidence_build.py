import json, re, sys, html
d = sys.argv[1]
def r(f, drop_header=True):
    t = open(f"{d}/raw/{f}").read()
    if drop_header: t = t.split("\n", 2)[2]  # line 1 = title, line 2 = url
    return re.sub(r"\s+", " ", html.unescape(t)).strip()
ev = {}
ev["S1"] = r("q3-2026-release.txt")
ev["S2"] = r("6k-quarterly-report-q3-2026.txt")
ev["S3"] = r("424b4-prospectus.txt")
ev["S4"] = r("q2-2026-release.txt")
ev["S5"] = r("q1-2026-release.txt")
ev["S6"] = r("6k-kioxia-spc2-2026-11-20.txt")
ev["S7"] = r("6k-ohio-clarification-2026-12-01.txt")
ev["S8"] = r("peer-micron-q4fy26-release.txt", False)
ev["S9"] = r("peer-samsung-q3-2026.txt", False)
ev["S10"] = r("peer-sandisk-q1fy27.txt", False)
ev["S11"] = r("peer-wdc-q1fy27.txt", False)
ev["S12"] = r("peer-nvidia-q3fy27.txt", False)
v = json.load(open(f"{d}/raw/velocity.json"))
fmt = lambda x: ("%g" % x)
parts = [f"{x['month']}: raw {x['raw']} (tier 1.0: {x['t1']}, tier 0.6: {x['t6']}, tier 0.25: {x['t25']}), weighted {fmt(x['weighted'])}, operating {fmt(x['operating'])}, market {fmt(x['market'])}, other {fmt(x['other'])}" for x in v["rows"]]
ev["S13"] = ("Faraday evidence pack a7853096-e692-487e-ac34-05dc021eab1f for SK hynix, window 2025-12-03 to 2026-12-03. Distinct headlines: 625 (619 in the current year); 1,093 raw artifacts (1,090 web news, 1 financial, 1 regulatory, 1 SEC filing), 855 linked, 49 own-domain items, 0 primary documents. "
  "January to November 2026: 616 distinct headlines, of which 64 at tier 1.0, 526 at tier 0.6 and 26 at tier 0.25; weighted total 386.1, operating 245.15, market 76.5, other 64.45. "
  "Weights: issuer or partner release, SEC filing or newswire 1.0, named trade or business publisher 0.6, social, aggregator or stock-commentary site 0.25. "
  "Theme from headline: operating (products, capacity, fabs, contracts, results), market (share price, ratings, analysts), other. Per month: " + "; ".join(parts) + ".")
ev["S14"] = r("src-techtimes-hbm4.txt", False)
ev["_note"] = ("S1, S4 and S5: SK hynix's English results releases for the third, second and first quarters of 2026 on its investor newsroom (news.skhynix.com/en/), fetched through the r.jina.ai reader via abf_http_get "
  "and stored server-side in public.artifacts (crawler bl4-issuer-release-ingest_v1.0, auto_id MANUAL-FDY-581); verbatim excerpts joined with [...], markdown emphasis removed. "
  "S2, S3, S6 and S7: verbatim text of SEC EDGAR primary documents (SK hynix Form 6-K quarterly business report furnished 2026-11-16, Form 424B4 prospectus filed 2026-07-10, Form 6-K of 2026-11-20 on the Kioxia SPC2 share acquisition, Form 6-K of 2026-12-01 responding to media reports on an Ohio fab), "
  "fetched via the Supabase http extension (artifact_body_sec_http_get); HTML stripped by SQL regex; whitespace collapsed; HTML entities decoded with Python html.unescape (raw/*.txt); excerpts joined with [...]. "
  "Every excerpt was checked against the stored or fetched text by md5 in SQL before use (105 of 105 chunks verbatim). "
  "S8 to S12 reuse the verbatim peer copies in docs/bl4/batches/micron/raw (Micron fourth-quarter fiscal 2026 8-K exhibit 99.1; Samsung third-quarter 2026 release; Sandisk, Western Digital and NVIDIA 8-K exhibit 99.1 releases). "
  "S13: computed in SQL from BL4 evidence pack a7853096-e692-487e-ac34-05dc021eab1f (raw/velocity.sql, raw/velocity.json; weights per docs/bl4/batches/agent-brief.md). "
  "S14: the stored copy in public.artifacts.raw_content for the TechTimes URL (headline and publisher summary), verbatim, reused from docs/bl4/batches/micron/raw.")
json.dump(ev, open(f"{d}/evidence.json", "w"), ensure_ascii=False, indent=1)
for k, x in ev.items(): print(k, len(x), x[:90])
