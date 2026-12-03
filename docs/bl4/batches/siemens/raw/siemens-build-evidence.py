import json, pathlib
here = pathlib.Path(__file__).parent
rd = lambda n: " [...] ".join(l.strip() for l in (here/n).read_text().splitlines() if l.strip())
sch = json.load(open(here/'../../schneider-electric/evidence.json'))
v = json.load(open(here/'velocity.json'))
rows = v['rows']
t1=sum(r['t1'] for r in rows); t6=sum(r['t6'] for r in rows); t25=sum(r['t25'] for r in rows); raw=sum(r['raw'] for r in rows)
def f(x):
    s=('%.2f'%x).rstrip('0').rstrip('.')
    return s
per = "; ".join(f"{r['m']}: raw {r['raw']} (tier 1.0: {r['t1']}, tier 0.6: {r['t6']}, tier 0.25: {r['t25']}), weighted {f(r['weighted'])}, operating {f(r['operating'])}, market {f(r['market'])}, other {f(r['other'])}" for r in rows)
s13 = (f"Faraday evidence pack {v['pack_id']} for Siemens, window 2025-12-03 to 2026-12-03. Distinct headlines: 901 (891 in the current year). "
       f"Headlines naming Siemens Energy or Siemens Healthineers, which are separately listed companies, are excluded from the counts below. "
       f"Pack items January to November 2026 after that exclusion: {raw} distinct headlines, of which {t1} at tier 1.0, {t6} at tier 0.6 and {t25} at tier 0.25. "
       "Weights: issuer or partner release or filing 1.0, named trade or business publisher 0.6, aggregator or stock-commentary site 0.25. "
       "Theme from headline: operating (contracts, capacity, products, results), market (share price, ratings, analysts), other. Per month: "
       + per + f". Totals January to November: raw {raw}, weighted {f(sum(r['weighted'] for r in rows))}, operating {f(sum(r['operating'] for r in rows))}, market {f(sum(r['market'] for r in rows))}, other {f(sum(r['other'] for r in rows))}. Companies most often named in the same artifacts: Schneider Electric 224, GE Vernova 164, NVIDIA 136, Siemens Energy 131, Eaton 129, ABB 106.")
ev = {
 "_note": ("S1-S5: verbatim excerpts of Siemens AG's own quarterly earnings releases and the fourth-quarter fiscal 2026 investor presentation (PDF, English). "
           "The PDFs were fetched server-side on 2026-12-03 through the Supabase http extension (public.abf_http_get) via the r.jina.ai reader, which converts the PDF to plain text, because rb_fetch_text returned no usable body for them; "
           "the text was stored in public.artifacts (crawler bl4-issuer-release-ingest_v1.0) and pulled to raw/*.txt, each excerpt md5-verified against the stored text. "
           "Cloud-override wording: fetched via the Supabase http extension (artifact_body_sec_http_get for sec.gov, rb_fetch_text otherwise); HTML stripped by SQL regex; whitespace collapsed. "
           "Passages trimmed and joined with [...]; PDF-to-text artefacts (stray spaces, '>' table markers) kept as extracted. "
           "S6-S12, S15 and S16: copied verbatim from docs/bl4/batches/schneider-electric/evidence.json (same URLs; S6 = its S1, S7 = S5, S8 = S6, S9 = S7, S10 = S8, S11 = S10, S12 = S11, S15 = S14). "
           "S13: computed in SQL from BL4 evidence pack f399ea3c-d7a5-4892-9b03-f2d534f9351b (raw/velocity.sql, raw/velocity.json; weights per docs/bl4/batches/agent-brief.md). "
           "S14: verbatim excerpt of the stored DCNN article (public.artifacts.raw_content)."),
 "S1": rd('s1-q4-fy26-release.txt'),
 "S2": rd('s2-q3-fy26-release.txt'),
 "S3": rd('s3-q2-fy26-release.txt'),
 "S4": rd('s4-q1-fy26-release.txt'),
 "S5": rd('s5-q4-fy26-presentation.txt'),
 "S6": sch['S1'], "S7": sch['S5'], "S8": sch['S6'], "S9": sch['S7'], "S10": sch['S8'], "S11": sch['S10'], "S12": sch['S11'],
 "S13": s13,
 "S14": rd('src-dcnn-blueprint.txt'),
 "S15": sch['S14'],
 "S16": sch['S13'],
}
json.dump(ev, open(here/'../evidence.json','w'), ensure_ascii=False, indent=1)
print(raw,t1,t6,t25); print(s13[:600])
