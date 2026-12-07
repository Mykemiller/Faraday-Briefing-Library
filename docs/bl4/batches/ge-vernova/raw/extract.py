import json,sys,re,html
# usage: extract.py <mcp-result-file> <outdir> prefix
f,out,prefix=sys.argv[1],sys.argv[2],sys.argv[3] if len(sys.argv)>3 else ''
s=open(f).read()
# file may be JSON {"result": "...<untrusted>[...]</untrusted>..."} or raw
try:
    o=json.loads(s); s=o['result'] if isinstance(o,dict) else s
except Exception: pass
i=s.find('['); j=s.rfind(']')
# find the JSON array between untrusted tags
m=re.search(r'<untrusted-data-[^>]+>\s*(\[.*\])\s*</untrusted-data', s, re.S)
arr=json.loads(m.group(1))
def clean(t):
    t=html.unescape(t)
    t=t.replace(' ',' ')
    return re.sub(r'\s+',' ',t).strip()
for row in arr:
    t=clean(row['t'])
    p=f"{out}/{prefix}{row['id']}.txt"
    open(p,'w').write(t)
    print(row['id'],row.get('st'),len(t),p)
