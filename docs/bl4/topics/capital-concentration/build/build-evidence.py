# Builds evidence.json and raw/*.txt for the Capital Concentration Theater (BL4-10, FDY-581).
# Company excerpts are reused verbatim from tonight's BL4 company runs (each already a verbatim excerpt of the
# primary document, fetched earlier the same night); the S1 database excerpt is this run's own query result.
import json, os
ROOT = '../..'  # docs/bl4 (run from the topic folder)
def ev(path, key): return json.load(open(os.path.join(ROOT, path, 'evidence.json')))[key]
MAP = {  # id: (folder, key, raw name)
 'S2': ('pilot/microsoft','S1','microsoft-q1fy27-release'),
 'S3': ('pilot/microsoft','S5','microsoft-10q-sep2026'),
 'S4': ('pilot/microsoft','S6','microsoft-8k-notes-oct2026'),
 'S5': ('pilot/alphabet','S1','alphabet-q3-2026-release'),
 'S6': ('pilot/alphabet','S5','alphabet-10q-sep2026'),
 'S7': ('pilot/alphabet','S6','alphabet-80bn-equity-raise'),
 'S8': ('pilot/amazon','S1','amazon-q3-2026-release'),
 'S9': ('pilot/meta','S1','meta-q3-2026-release'),
 'S10': ('pilot/meta','S6','meta-8k-forward-sale'),
 'S11': ('pilot/meta','S7','meta-8k-notes-nov2026'),
 'S12': ('batches/oracle','S1','oracle-q1fy27-release'),
 'S13': ('batches/oracle','S6','oracle-investor-day-2026'),
 'S14': ('batches/oracle','S7','oracle-8k-offerings-nov2026'),
 'S15': ('pilot/nvidia','S1','nvidia-q3fy27-release'),
 'S16': ('pilot/nvidia','S2','nvidia-q3fy27-cfo-commentary'),
 'S17': ('batches/coreweave','S1','coreweave-q3-2026-release'),
 'S18': ('batches/coreweave','S5','coreweave-10q-sep2026'),
 'S19': ('batches/coreweave','S6','coreweave-convertible-sep2026'),
 'S20': ('batches/blackstone','S6','bxdc-transaction-summary'),
 'S21': ('batches/blackstone','S1','blackstone-q3-2026-release'),
 'S22': ('batches/blackstone','S8','blue-owl-q3-2026-presentation'),
 'S23': ('batches/applied-digital','S6','applied-digital-150mw-lease'),
 'S24': ('pilot/anthropic','S1','anthropic-prospectus-nov2026'),
 'S25': ('pilot/anthropic','S3','anthropic-amazon-5gw'),
 'S26': ('batches/nebius','S11','nebius-citi-facility'),
 'S27': ('batches/equinix','S5','equinix-10q-sep2026'),
 'S28': ('batches/equinix','S12','wmedia-atnorth-acquisition'),
 'S29': ('batches/blackstone','S18','wmedia-airtrunk-andhra-pradesh'),
 'S30': ('batches/coreweave','S16','converge-coreweave-india'),
}
S1 = ("Faraday signals, Theater The Capital Concentration, queried 2026-12-03 (read-only SQL in raw/velocity.sql). "
 "Monthly signals, one count per artifact, weighted by conviction (High 1.0, Medium 0.5, Low 0.25), themed by framing "
 "(operating / market / other): 2026-07 raw 203, weighted 104.50 (38.00 / 1.00 / 65.50); 2026-08 raw 51, weighted 26.50 "
 "(14.00 / 1.00 / 11.50); 2026-09 raw 308, weighted 163.00 (67.00 / 21.50 / 74.50); 2026-10 raw 550, weighted 297.50 "
 "(129.00 / 24.00 / 144.50); 2026-11 raw 487, weighted 268.50 (122.50 / 13.00 / 133.00). July rows carry no artifact "
 "id (4 of 203) and cannot be de-duplicated. Taxonomy, signals in the last 90 days: The Capital Concentration 1383. "
 "Sectors: Hyperscaler Activity 609; Real Estate & Site Selection 556; M&A & Capital Markets 321; New Entrants 220. "
 "Threads: Big 5 Capex & Campus Announcements (Hyperscaler Activity) 499; Build-vs-Lease & Colocation Strategy "
 "(Hyperscaler Activity) 56; Campus Portfolio Strategy & Build Models (Real Estate & Site Selection) 164; International "
 "Markets (Real Estate & Site Selection) 82; PE & Infrastructure Fund Activity (M&A & Capital Markets) 110; GPU-Backed & "
 "Neocloud Financing (M&A & Capital Markets) 67; Private Credit & DC Debt Financing (M&A & Capital Markets) 45; Neocloud "
 "Infrastructure (New Entrants) 57; AI Labs & Model Developers as Infrastructure Buyers (New Entrants) 16. "
 "Evidence pack (180 days): 1,612 signals, 148 usable sources, 367 companies tagged.")
out = {'S1': S1}
open('raw/faraday-signals-t004.txt','w').write(S1 + '\n')
for sid,(folder,key,name) in MAP.items():
    t = ev(folder, key)
    out[sid] = t
    open(f'raw/{name}.txt','w').write(f'# Reused verbatim from docs/bl4/{folder}/evidence.json {key} (BL4 company run, fetched 2026-12-02/03)\n{t}\n')
out['_note'] = ("S1: this run's read-only query against public.signals (raw/velocity.sql). S2-S30: verbatim excerpts reused from "
 "tonight's BL4 company runs (docs/bl4/pilot/* and docs/bl4/batches/*). The batches excerpts were fetched via the Supabase http "
 "extension (artifact_body_sec_http_get for sec.gov, rb_fetch_text otherwise; HTML stripped by SQL regex; whitespace collapsed); "
 "the pilot excerpts (Microsoft, Alphabet, Amazon, Meta, NVIDIA, Anthropic) were fetched 2026-12-02 with scripts/bl4/fetch-doc.mjs "
 "and HTML-stripped, passages trimmed and joined with [...]. News items (S28-S30) are artifacts.raw_content copies. Each raw/*.txt names its origin.")
json.dump(out, open('evidence.json','w'), indent=1, ensure_ascii=False)
print(len(out), sum(len(v) for v in out.values()))
