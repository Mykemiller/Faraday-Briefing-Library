# Local pre-check (port of the number rules in G1 docs) — not the validator. Usage: numcheck.py spec.json evidence.json
import json, re, sys
MONTHS="January|February|March|April|May|June|July|August|September|October|November|December"
ISO_MONTH=re.compile(r'\b\d{4}-\d{2}(?:-\d{2})?\b'); LONG=re.compile(rf'\b({MONTHS})\s+(\d{{1,2}}),\s+(\d{{4}})\b'); DM=re.compile(rf'\b\d{{1,2}}\s+({MONTHS})\s+\d{{4}}\b')
SC={'trillion':1e12,'Trillion':1e12,'tn':1e12,'T':1e12,'billion':1e9,'Billion':1e9,'bn':1e9,'B':1e9,'million':1e6,'Million':1e6,'mn':1e6,'M':1e6,'thousand':1e3,'Thousand':1e3,'k':1e3,'K':1e3}
NUM=re.compile(r'(?<![A-Za-z0-9_.,])([$€£]\s?)?(\d{1,3}(?:,\d{3})+|\d+)(\.\d+)?\s?(%|percent|[Tt]rillion|[Bb]illion|[Mm]illion|[Tt]housand|bn|mn|tn|B|M|K|T|k|x|×)?(?![A-Za-z0-9_])')
def canon(v):
    s=float('%.6g'%v); return str(int(s)) if s==int(s) else repr(s)
def nums(t):
    s=DM.sub(' ',LONG.sub(' ',ISO_MONTH.sub(' ',str(t or ''))))
    out=[]
    for m in NUM.finditer(s):
        cur,i,d,suf=m.groups(); base=float(i.replace(',','')+(d or ''))
        if not cur and not d and not suf and 1900<=base<=2100: continue
        out.append((m.group(0).strip(),base,canon(base*SC.get(suf,1) if suf else base)))
    return out
spec=json.load(open(sys.argv[1])); ev=json.load(open(sys.argv[2]))
keys=lambda sid: {k for _,_,k in nums(ev.get(sid,''))}
def flat(v):
    if v is None: return []
    if isinstance(v,(str,int,float)): return [str(v) if not isinstance(v,float) or v!=int(v) else str(int(v))]
    if isinstance(v,list): return [x for y in v for x in flat(y)]
    if isinstance(v,dict): return [x for y in v.values() for x in flat(y)]
    return []
dk=set(); bad=0
for i,d in enumerate(spec['derived']):
    ok=True
    for inp in d['inputs']:
        have=keys(inp['source'])
        for raw,_,k in nums(inp['value']):
            if k not in have: print('DERIVED INPUT', i, raw, inp['source']); ok=False
    vals=nums(d['value'])
    if re.fullmatch(r'[\d.\s+\-*/()]+',d['formula']):
        got=eval(d['formula'])
        if len(vals)==1:
            b=vals[0][1]
            if not (abs(got-b)<=0.01*abs(b) or abs(got*100-b)<=0.01*abs(b)): print('DERIVED FORMULA',i,d['formula'],got,d['value']); ok=False
    else: print('formula not arithmetic', i, d['formula'])
    if ok: dk|={k for _,_,k in vals}
    else: bad+=1
allk=set().union(*[keys(s['id']) for s in spec['sources']])
def chk(where,text,cites):
    global bad
    allowed=set().union(*[keys(c) for c in cites]) if cites else allk
    for raw,_,k in nums(text):
        if k not in allowed and k not in dk: print('MISMATCH',where,raw,cites); bad+=1
for i,t in enumerate(spec['tiles']): chk(f'tile{i}',t['value']+' '+t['label'],t['cites'])
for i,s in enumerate(spec['sections']):
    for j,p in enumerate(s['paragraphs']): chk(f'sec{i}.p{j}',p['text'],p['cites'])
for i,f in enumerate(spec['figures']):
    for j,r in enumerate(f['rows']): chk(f'fig{i}.{f["type"]}.r{j}',' '.join(flat(r)),f['cites'])
for i,p in enumerate(spec['take']['personas']): chk(f'persona{i}',p['implication'],p['cites'] or None)
ue=spec['unit_economics']
for i,m in enumerate(ue['metrics']): chk(f'ue.m{i}',m['label']+' '+m['value'],m['cites'] or ue['cites'] or None)
for i,a in enumerate(ue['absorption']): chk(f'ue.a{i}',' '.join([a['sales'],a['net_income'],a['margin']]),ue['cites'] or None)
chk('ue.verdict',ue['verdict'],ue['cites'] or None)
chk('take', spec['take']['position']+' '+spec['take']['basis'], None)
for i,w in enumerate(spec['watch']): chk(f'watch{i}',w['trigger']+' '+w.get('when',''),w['cites'] or None)
# body words
body=[spec['thesis']]+[p['text'] for s in spec['sections'] for p in s['paragraphs']]+[spec['take']['position'],spec['take']['basis']]+[p['implication'] for p in spec['take']['personas']]+[ue['verdict']]+[c['text'] for c in spec['change_view']]
print('body words',len(' '.join(body).split()),'thesis',len(spec['thesis'].split()),'punch',len(spec['punchline'].split()),'problems',bad)
