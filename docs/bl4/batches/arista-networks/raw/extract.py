import json,re,sys
# MCP execute_sql result file -> one text file per row (column "name" -> file, column "t" -> text)
raw=open(sys.argv[1]).read()
try:
    outer=json.loads(raw)
    if isinstance(outer,dict): raw=outer.get("result",raw)
    elif isinstance(outer,list): raw=outer[0].get("text",raw)
except Exception: pass
m=re.search(r"<untrusted-data-[^>]+>\s*(\[.*\])\s*</untrusted-data",raw,re.S)
rows=json.loads(m.group(1))
for r in rows:
    t=r["t"].strip()
    open(sys.argv[2]+"/"+r["name"]+".txt","w").write(t)
    print(r["name"],len(t))
