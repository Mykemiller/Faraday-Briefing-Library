import json,re,sys,html
# MCP execute_sql result file -> text file (column "t"); usage: extract.py <result-file> <out.txt>
raw=open(sys.argv[1]).read()
try:
    outer=json.loads(raw)
    if isinstance(outer,dict): raw=outer.get("result",raw)
    elif isinstance(outer,list): raw=outer[0].get("text",raw)
except Exception: pass
m=re.search(r"<untrusted-data-[^>]+>\s*(\[.*\])\s*</untrusted-data",raw,re.S)
rows=json.loads(m.group(1))
t=re.sub(r"\s+"," ",html.unescape(rows[0]["t"])).strip()
open(sys.argv[2],"w").write(t); print(sys.argv[2],len(t))
