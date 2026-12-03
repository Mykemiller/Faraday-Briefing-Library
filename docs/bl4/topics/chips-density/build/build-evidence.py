# Builds evidence.json and raw/*.txt for the Chips & Density Sector (BL4-10, FDY-581). Run from the topic folder.
# Company excerpts are reused verbatim from tonight's BL4 company runs; S1 is this run's own query result.
import json, os
ROOT = '../..'  # docs/bl4
def ev(path, key): return json.load(open(os.path.join(ROOT, path, 'evidence.json')))[key]
MAP = {
 'S2': ('pilot/nvidia','S1','nvidia-q3fy27-release'),
 'S3': ('pilot/nvidia','S2','nvidia-q3fy27-cfo-commentary'),
 'S4': ('pilot/amd','S1','amd-q3-2026-release'),
 'S5': ('pilot/amd','S2','amd-10q-sep2026'),
 'S6': ('pilot/amd','S6','amd-8k-meta-warrant'),
 'S7': ('pilot/amd','S7','amd-meta-6gw'),
 'S8': ('pilot/amd','S8','amd-openai-6gw'),
 'S9': ('batches/broadcom','S1','broadcom-q3fy26-release'),
 'S10': ('batches/broadcom','S5','broadcom-10q-aug2026'),
 'S11': ('batches/broadcom','S9','broadcom-8k-google-anthropic'),
 'S12': ('batches/broadcom','S10','broadcom-8k-apple'),
 'S13': ('batches/broadcom','S11','broadcom-8k-residual-value'),
 'S14': ('batches/samsung','S6','micron-fq4-2026-release'),
 'S15': ('batches/samsung','S8','tsmc-q3-2026-release'),
 'S16': ('batches/samsung','S5','samsung-q3-2026-release'),
 'S17': ('batches/intel','S1','intel-q3-2026-release'),
 'S18': ('batches/intel','S7','intel-20bn-stock-offering'),
 'S19': ('pilot/amd','S13','marvell-q3fy27-release'),
 'S20': ('batches/samsung','S12','manufacturingmag-hbm4-capacity'),
 'S21': ('batches/samsung','S14','mwl-samsung-tsmc-china-shipments'),
 'S22': ('pilot/anthropic','S3','anthropic-amazon-5gw'),
 'S23': ('pilot/anthropic','S1','anthropic-prospectus-nov2026'),
 'S24': ('batches/coreweave','S5','coreweave-10q-sep2026'),
 'S25': ('batches/coreweave','S6','coreweave-convertible-sep2026'),
}
S1 = ("Faraday signals, Sector Chips & Density, queried 2026-12-03 (read-only SQL in raw/velocity.sql). Monthly signals, one "
 "count per source document, weighted by conviction (High 1.0, Medium 0.5, Low 0.25), themed by framing (operating / market / "
 "other): 2026-07 raw 167, weighted 98.50 (47.00 / 12.50 / 39.00); 2026-08 raw 85, weighted 49.00 (28.00 / 5.00 / 16.00); "
 "2026-09 raw 264, weighted 140.50 (68.00 / 14.50 / 58.00); 2026-10 raw 444, weighted 241.00 (109.50 / 24.50 / 107.00); "
 "2026-11 raw 414, weighted 236.00 (109.00 / 24.50 / 102.50). July carries only 4 distinct source documents and cannot be "
 "de-duplicated. Threads, signals in the last 90 days (all in-scope signals 1161): GPU Architecture & Roadmap 728; Competing "
 "Silicon & Merchant Accelerators 88; Hyperscaler-Class Silicon & Custom Accelerators 45; Memory (HBM & Next-Gen) 36; Rack & "
 "Power Density Progression 35; Inference-Class Silicon & Economics 31; Chip Allocation & Supply Politics 30; Advanced "
 "Packaging & Substrate Capacity 16. Evidence pack (180 days): 1,385 signals, 147 usable sources, 313 companies tagged.")
out = {'S1': S1}
open('raw/faraday-signals-chips-density.txt','w').write(S1 + '\n')
for sid,(folder,key,name) in MAP.items():
    t = ev(folder, key); out[sid] = t
    open(f'raw/{name}.txt','w').write(f'# Reused verbatim from docs/bl4/{folder}/evidence.json {key} (BL4 company run, fetched 2026-12-02/03)\n{t}\n')
out['_note'] = ("S1: this run's read-only query against public.signals (raw/velocity.sql). S2-S25: verbatim excerpts reused from "
 "tonight's BL4 company runs (docs/bl4/pilot/* and docs/bl4/batches/*). The batches excerpts were fetched via the Supabase http "
 "extension (artifact_body_sec_http_get for sec.gov, rb_fetch_text otherwise; HTML stripped by SQL regex; whitespace collapsed); "
 "the pilot excerpts (NVIDIA, AMD, Anthropic) were fetched 2026-12-02 with scripts/bl4/fetch-doc.mjs and HTML-stripped, passages "
 "trimmed and joined with [...]. News items (S20, S21) are artifacts.raw_content copies. Each raw/*.txt names its origin.")
json.dump(out, open('evidence.json','w'), indent=1, ensure_ascii=False)
print(len(out), sum(len(v) for v in out.values()))
