import json, os
R=os.path.dirname(os.path.abspath(__file__))
def rd(n): return open(os.path.join(R,n)).read().strip()
def parts(n): return [p.strip() for p in rd(n).split(' [...] ')]
eqx=json.load(open(os.path.join(R,'../../equinix/evidence.json')))
neb=json.load(open(os.path.join(R,'../../nebius/evidence.json')))
q23=parts('q2-q3-26-release-excerpts.txt')   # q2a, q2b, q3c
nov=parts('nov-2026-8k-excerpts.txt')        # 11-04 8-K, ex99-1, ex99-2, 11-25 8-K
srcp2=parts('src-dcd-df2-p2-and-wmedia-pf2.txt')  # DCD tail, W.Media
art=parts('src-artifacts.txt')               # DF2 headline, Converge, Harwood headline, PF2 headline
v=json.load(open(os.path.join(R,'velocity.json')))
rows=v['rows']
pm='; '.join(f"{r['month']}: raw {r['raw']} (tier 1.0: {r['t1']}, tier 0.6: {r['t6']}, tier 0.25: {r['t25']}), weighted {r['weighted']:g}, operating {r['operating']:g}, market {r['market']:g}, other {r['other']:g}" for r in rows)
pack=("Faraday evidence pack 22a8f5d3-93ff-40e9-9b4d-9691bcc4c5de for Applied Digital, window 2025-12-03 to 2026-12-03. "
 "Distinct headlines: 701 (693 in the current year); raw artifacts 1,106, linked 997, primary documents 12. "
 "January to November 2026: 670 distinct headlines, of which 43 at tier 1.0, 378 at tier 0.6 and 249 at tier 0.25. "
 "Weights: issuer or partner release, SEC filing or newswire 1.0, named trade or business publisher 0.6, social, aggregator or stock-commentary site 0.25. "
 "Theme from headline: operating (contracts, capacity, products, results), market (share price, ratings, analysts), other. Per month: "+pm+".")
ev={
 "_note":"S1-S7: verbatim text of SEC EDGAR primary documents for Applied Digital (8-K exhibit 99.1 results releases for the fiscal quarters ended November 2025, February 2026, May 2026 and August 2026; the 10-Q for the quarter ended 31 August 2026; the 23 November 2026 8-K exhibits 99.1 and 99.2), fetched 2026-12-03 via the Supabase http extension (artifact_body_sec_http_get for sec.gov, rb_fetch_text otherwise); HTML stripped by SQL regex; whitespace collapsed; HTML entities decoded with Python html.unescape (raw/*.txt). Long documents are joined passages separated by [...]. S1's first part is the Equinix batch's verbatim copy of the same exhibit (equinix/raw/peer-apld-fq1-2027.txt), produced by the same pipeline. S8-S12: peer passages reused verbatim from equinix/evidence.json (S1, S7, S10, S6) and nebius/evidence.json (S1). S13: computed in SQL from BL4 evidence pack 22a8f5d3-93ff-40e9-9b4d-9691bcc4c5de (raw/velocity.sql, raw/velocity.json). S14 and S15: rb_fetch_text returned only page titles, so the publisher pages were fetched with extensions.http_get (CURLOPT_TIMEOUT 25) and stripped by the same SQL regex. S16 and S17: verbatim public.artifacts raw_content (S17 is a headline and standfirst only).",
 "S1": rd('fq1-27-release-p1.txt')+' [...] '+rd('fq1-27-release-p2.txt'),
 "S2": rd('10q-fq1-27-excerpts.txt'),
 "S3": rd('fq4-26-release-p1.txt')+' [...] '+rd('fq4-26-release-p2.txt'),
 "S4": rd('fq3-26-release-excerpts.txt')+' [...] '+q23[2],
 "S5": q23[0]+' [...] '+rd('q2-26-release-p2.txt')+' [...] '+q23[1],
 "S6": nov[1],
 "S7": nov[2],
 "S8": eqx['S1'], "S9": eqx['S7'], "S10": eqx['S10'], "S11": neb['S1'], "S12": eqx['S6'],
 "S13": pack,
 "S14": rd('src-dcd-delta-forge-2-p1.txt')+' [...] '+srcp2[0],
 "S15": srcp2[1],
 "S16": art[1],
 "S17": art[2],
}
json.dump(ev,open(os.path.join(R,'../evidence.json'),'w'),indent=1,ensure_ascii=False)
for k,t in ev.items(): print(k,len(t),t[:90].replace('\n',' '))
