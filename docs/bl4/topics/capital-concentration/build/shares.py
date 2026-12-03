import json,sys
s=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'spec.json'))
w=lambda t: len(t.split())
sec={}
for x in s['sections']: sec[x['key']]=sec.get(x['key'],0)+sum(w(p['text']) for p in x['paragraphs'])
den=w(s['thesis'])+sum(sec.values())+sum(w(c['text']) for c in s['change_view'])
for k,v in sec.items(): print(k,v,round(100*v/den,1))
print('denom',den)
