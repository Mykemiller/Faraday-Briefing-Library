# Builds docs/bl4/batches/tesla/evidence.json from verbatim raw texts (BL4-06, 2026-12-05)
import json, os
D = os.path.dirname(os.path.abspath(__file__)); B = os.path.dirname(D); BAT = os.path.dirname(B)
rd = lambda f: open(os.path.join(D, f)).read().strip()
art = json.load(open(os.path.join(D, 'artifacts-src.json')))
eaton = json.load(open(os.path.join(BAT, 'eaton', 'evidence.json')))
bloom = json.load(open(os.path.join(BAT, 'bloom-energy', 'evidence.json')))
vel = json.load(open(os.path.join(D, 'velocity.json')))
e1 = eaton['S1']; i = e1.find('Business Segment Results')
eaton_txt = e1[:e1.find('DUBLIN')].strip() + ' [...] ' + e1[i:i+620].strip()
bloom_txt = bloom['S1'][:bloom['S1'].find('Third Quarter 2026 Highlights')].strip()
tot = lambda k: sum(r[k] for r in vel)
months = '; '.join(f"{r['m']}: raw {r['raw']} (tier 1.0: {r['t1']}, tier 0.6: {r['t6']}, tier 0.25: {r['t25']}), weighted {r['weighted']}, operating {r['operating']}, market {r['market']}, other {r['other']}" for r in vel)
pack = ("Faraday evidence pack f5a47c03-bd1b-4d97-bd6c-aa53f863f7ba for Tesla, window 2025-12-05 to 2026-12-05. Distinct headlines: 806 (802 in the current year); "
        "1,020 raw artifacts (1,019 web news, 1 regulatory), 490 linked, 12 primary documents, 0 own-domain items. "
        f"January to November 2026: {tot('raw')} distinct headlines, of which {tot('t1')} at tier 1.0, {tot('t6')} at tier 0.6 and {tot('t25')} at tier 0.25. "
        "Weights: issuer or partner release, SEC filing or newswire 1.0, named trade or business publisher 0.6, social, aggregator or stock-commentary site 0.25. "
        "Theme from headline: operating (products, capacity, orders, deployments, factories, compute, contracts, results), market (share price, ratings, analysts, stock moves), other. "
        f"Per month: {months}.")
ev = {
 "_note": ("S1, S3, S4: verbatim text of Tesla's quarterly update decks (Form 8-K exhibit 99.1) for the third, second and first quarters of 2026; S3 and S4 are the first 17,000 characters of the stripped text plus the statement of operations table, joined with [...]. "
           "S2: verbatim excerpts of Tesla's Form 10-Q for the quarter ended 30 September 2026 (segment note, energy deferred revenue and performance obligations, related-party Megapack sales, MD&A energy and capex passages, cash flow). "
           "S5: verbatim excerpts of Fluence Energy's fiscal 2026 results release (Form 8-K exhibit 99.1). All fetched 2026-12-05 via public.artifact_body_sec_http_get; HTML stripped by SQL regex; whitespace collapsed; common HTML entities decoded (raw/*.txt). "
           "S6 and S8: copied verbatim from docs/bl4/batches/eaton/evidence.json (its S10 and S11, same URLs). S7: verbatim excerpts of docs/bl4/batches/eaton/evidence.json S1 (headline and business segment results). "
           "S9: verbatim opening of docs/bl4/batches/bloom-energy/evidence.json S1. S10: computed in SQL from BL4 evidence pack f5a47c03-bd1b-4d97-bd6c-aa53f863f7ba (raw/velocity.sql, raw/velocity.json). "
           "S11-S17: the stored copies in public.artifacts.raw_content for each URL (headline and standfirst), verbatim (raw/artifacts-src.json)."),
 "S1": rd('q3-2026-update-ex991.txt'),
 "S2": rd('q3-2026-10q-excerpts.txt'),
 "S3": rd('q2-2026-update-ex991.txt'),
 "S4": rd('q1-2026-update-ex991.txt'),
 "S5": rd('peer-fluence-fy2026-ex991.txt'),
 "S6": eaton['S10'],
 "S7": eaton_txt,
 "S8": eaton['S11'],
 "S9": bloom_txt,
 "S10": pack,
 "S11": art['https://www.datacenterdynamics.com/en/news/spacex-installs-250m-worth-of-tesla-megapack-batteries-at-starbase-data-center-site-in-texas-report/'],
 "S12": art['https://www.datacenterdynamics.com/en/news/tesla-unveils-powercore-solid-state-transformer-platform-aimed-at-data-centers/'],
 "S13": art['https://www.energy-storage.news/tesla-q3-2026-energy-storage-revenues-fall-despite-second-highest-quarterly-deployments/'],
 "S14": art['https://www.ess-news.com/2026/09/22/nvidia-launches-bess-qualification-program-for-ai-data-centers-names-just-tesla-lg-hitachi/'],
 "S15": art['https://www.canarymedia.com/articles/batteries/xai-massive-battery-memphis-data-center'],
 "S16": art['https://www.ess-news.com/2026/09/10/zhero-and-tesla-energy-sign-agreement-for-3-gwh-of-bess-in-italy/'],
 "S17": art['https://www.energy-storage.news/under-the-hood-inside-teslas-megapack-3-as-texas-production-begins/'],
}
json.dump(ev, open(os.path.join(B, 'evidence.json'), 'w'), indent=1, ensure_ascii=False)
print({k: len(v) for k, v in ev.items()})
