#!/usr/bin/env python3
"""BL4-04 (FDY-572): rank queue candidates into docs/bl4/company-queue.csv and print the insert SQL.

Inputs: docs/bl4/queue-candidates.txt (uid|name|distinct_headlines_2026|[cik|]website, from the ranking SQL in
docs/bl4/BL4-04-queue.md) and docs/bl4/newsroom-verification.csv (scripts/bl4/verify-newsrooms.mjs).
"""
import csv, sys
JUNIPER, HPE, CORNING = 'cmp_755b84fb13245868', 'cmp_852f8601626f44eb', 'cmp_d1659d567cb4b8ac'
HPE_MERGED_N = 511  # distinct 2026 headlines over the HPE + Juniper clusters, measured 2026-12-02 12:20 CT

rows = []
for line in open('docs/bl4/queue-candidates.txt').read().strip().split('\n'):
    p = line.split('|'); cik = p[3] if len(p) > 3 and p[3].isdigit() else ''
    rows.append(dict(uid=p[0], name=p[1], n=int(p[2]), cik=cik))
ver = {r['company_uid']: r for r in csv.DictReader(open('docs/bl4/newsroom-verification.csv'))}
out = []
for r in rows:
    if r['uid'] == JUNIPER: continue
    if r['uid'] == HPE: r['n'] = HPE_MERGED_N
    if r['cik']:
        r['basis'], r['evidence'] = 'company_cik', 'CIK ' + r['cik']
    else:
        v = ver.get(r['uid'])
        if not (v and v['verified'] == 'true'): continue
        r['basis'], r['evidence'] = 'newsroom', v['newsroom_url']
    out.append(r)
out.sort(key=lambda r: (-r['n'], r['uid']))
natural = {r['uid']: i + 1 for i, r in enumerate(out)}
cor = next(r for r in out if r['uid'] == CORNING)
out = [r for r in out if r['uid'] != CORNING]; out.insert(9, cor); out = out[:120]
with open('docs/bl4/company-queue.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['rank', 'status', 'company_uid', 'name', 'distinct_headlines_2026', 'natural_rank', 'qualifies_by', 'evidence'])
    for i, r in enumerate(out, 1):
        w.writerow([i, 'queued' if i <= 100 else 'reserve', r['uid'], r['name'], r['n'], natural[r['uid']], r['basis'], r['evidence']])
q = lambda s: "'" + str(s).replace("'", "''") + "'"
vals = []
for i, r in enumerate(out, 1):
    note = f"BL4-04 2026-12-02: qualifies by {r['basis']}" + (f" ({r['evidence']})" if r['basis'] == 'company_cik' else '') + f"; natural rank {natural[r['uid']]}"
    if r['uid'] == CORNING: note += '; moved to rank 10 per FDY-572'
    nr = q(r['evidence']) if r['basis'] == 'newsroom' else 'null'
    vals.append(f"({i},{q(r['uid'])},{q(r['name'])},{r['n']},{'true' if r['cik'] else 'false'},{nr},{q('queued' if i <= 100 else 'reserve')},0,null,{q(note)})")
sys.stdout.write("insert into public.bl4_company_queue (rank, company_uid, name, distinct_headlines_2026, has_cik, newsroom_url, status, attempts, last_run, note) values\n"
                 + ",\n".join(vals) + "\non conflict (company_uid) do nothing\nreturning rank;\n")
sys.stderr.write(f"corning natural {natural[CORNING]}; qualified {len(natural)}; rank100 {out[99]['name']} {out[99]['n']}; rank120 {out[119]['name']} {out[119]['n']}\n")
