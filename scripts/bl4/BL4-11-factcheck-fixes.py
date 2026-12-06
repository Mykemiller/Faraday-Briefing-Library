#!/usr/bin/env python3
"""BL4-11 — apply the hard errors found by the 5 Dec 2026 fact check of the peers figures (and the leftover
Corning-as-peer citations) to the specs and, where an excerpt must carry a figure from the same cited document,
to the evidence. Every edit asserts the text it replaces. Idempotent: a spec already fixed is skipped."""
import json, sys

ROOT = "docs/bl4/"
NOTE = " | Fact check, 2026-12-05: "


def load(d, f="spec.json"):
    return json.load(open(ROOT + d + "/" + f, encoding="utf-8"))


def save(d, o, f="spec.json"):
    """Write in the file's existing JSON style so the diff shows only the edit."""
    path = ROOT + d + "/" + f
    cur = open(path, encoding="utf-8").read()
    prev = json.loads(cur)
    for ind in (2, 1, 4, None):
        for ea in (False, True):
            for nl in ("\n", ""):
                if json.dumps(prev, ensure_ascii=ea, indent=ind) + nl == cur:
                    open(path, "w", encoding="utf-8").write(json.dumps(o, ensure_ascii=ea, indent=ind) + nl)
                    return
    raise SystemExit("unknown JSON style: " + path)


def peers(sp):
    return [f for f in sp["figures"] if f.get("type") == "peers" or (f.get("rows") and "company" in f["rows"][0])][0]


def row(sp, company):
    r = [x for x in peers(sp)["rows"] if x["company"] == company]
    assert len(r) == 1, company
    return r[0]


def log(sp, text):
    if NOTE.strip(" |") in sp["change_log"]:
        sp["change_log"] += "; " + text
    else:
        sp["change_log"] += NOTE + text


def sub(s, old, new):
    assert s.count(old) == 1, (old, s[:120])
    return s.replace(old, new)


def drop_cite(sp, sid):
    def walk(o):
        if isinstance(o, dict):
            for k, v in o.items():
                if k in ("cites", "revenue_cites") and isinstance(v, list) and sid in v:
                    v.remove(sid)
                else:
                    walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)
    walk({k: v for k, v in sp.items() if k != "sources"})
    sp["sources"] = [s for s in sp["sources"] if s["id"] != sid]


done = []

# --- Microsoft row in Amazon, Anthropic, Alphabet: Azure is disclosed in the cited release ---------------
AZURE_TXT = ("PRODUCT AND SERVICE OFFERINGS REVENUE (In millions) (Unaudited) Three Months Ended September 30, "
             "2026 2025 Azure $33,165 $22,384")
for d, sid in (("pilot/amazon", "S7"), ("pilot/anthropic", "S12"), ("pilot/alphabet", "S9")):
    sp, ev = load(d), load(d, "evidence.json")
    r = row(sp, "Microsoft")
    if r["segment"] == "Azure":
        continue
    assert AZURE_TXT in load("pilot/microsoft", "evidence.json")["S1"]  # verbatim from the same document
    assert [s for s in sp["sources"] if s["id"] == sid][0]["url"].endswith("msft-ex99_1.htm")
    if AZURE_TXT not in ev[sid]:
        ev[sid] += " … " + AZURE_TXT
    note = r.pop("note")
    assert note.startswith("Azure revenue is not disclosed"), note
    r.update(segment="Azure", revenue="$33,165 million", revenue_period="Fiscal Q1 2027, quarter to 30 September 2026",
             growth=48, growth_basis="reported")
    r.pop("note", None)
    log(sp, "Microsoft's row now shows Azure revenue of $33,165 million, which the cited release does disclose, "
            "with its 48% growth; the earlier 'Azure revenue is not disclosed' note was wrong")
    save(d, sp); save(d, ev, "evidence.json"); done.append(d)

# --- Corning left as a cited peer source (no Corning row or figure remains) --------------------------------
for d, sid in (("pilot/alphabet", "S14"), ("pilot/nvidia", "S17"), ("pilot/meta", "S17"), ("batches/nokia", "S6")):
    sp = load(d)
    src = [s for s in sp["sources"] if s["id"] == sid]
    if not src:
        continue
    assert "Corning" in src[0]["title"], src
    drop_cite(sp, sid)
    log(sp, "the Corning results source, left over from when Corning was a peer, is no longer cited or listed")
    save(d, sp); done.append(d)

# --- SoftBank: the self row showed six months; use the second quarter in yen --------------------------------
d = "batches/softbank"; sp = load(d)
r = row(sp, "SoftBank Group")
if r["currency"] != "JPY":
    r.update(segment="AI Computing", currency="JPY", revenue="¥198,342 million",
             revenue_period="Fiscal Q2 2026, quarter to 30 September 2026", revenue_cites=["S2", "S3"],
             growth=40.5, growth_basis="reported",
             note="Growth derived from the data sheet's ¥141,157 million a year earlier; dollar net sales for the six months were $2,330 million, up 23.7%")
    a = row(sp, "Arm")
    a["note"] = "Quarter to September 2026; Arm is consolidated in SoftBank's AI Computing segment"
    sp["derived"].append({"value": "40.5%", "formula": "(198342 - 141157) / 141157",
                          "inputs": [{"value": "198,342", "source": "S2"}, {"value": "141,157", "source": "S3"}]})
    p = sp["sections"][6]["paragraphs"][0]
    p["text"] = sub(p["text"], "SoftBank's AI Computing net sales grew 23.7% in dollars and Arm's revenue 27%",
                    "SoftBank's AI Computing net sales grew 40.5% in yen in the second quarter (derived) and Arm's revenue 27%")
    for c in ("S2", "S3"):
        if c not in p["cites"]:
            p["cites"].append(c)
    log(sp, "SoftBank's own row showed six-month dollar net sales; it now shows the second quarter, ¥198,342 million, "
            "up 40.5% (derived), and Arm's row notes that Arm is consolidated in that segment")
    save(d, sp); done.append(d)

# --- OpenAI: self row cited Microsoft's revenue from OpenAI and paired it with run-rate growth -------------
d = "pilot/openai"; sp = load(d)
r = row(sp, "OpenAI")
if "S5" in r["revenue_cites"]:
    r.update(revenue_cites=["S17"], revenue_period="Q3 2026, as press-reported (Bloomberg)",
             note="Press-reported; almost 50% above the $6.7 billion reported for the second quarter. No year-over-year quarterly growth is reported")
    r.pop("growth"); r.pop("growth_basis")
    a = row(sp, "Anthropic")
    if "S24" not in a["revenue_cites"]:
        a["revenue_cites"].append("S24")
    f = peers(sp)
    if not any("S5" in x.get("revenue_cites", []) for x in f["rows"]):
        f["cites"] = [c for c in f["cites"] if c != "S5"]
    ue = sp["unit_economics"]["metrics"]
    m = [x for x in ue if x["key"] == "incremental_margin"][0]
    m["formula"] = sub(m["formula"], "(1.09 x 10 - 1.50 x 6.7) / (10 - 6.7)", "-(1.09 x 10 - 1.50 x 6.7) / (10 - 6.7)")
    m = [x for x in ue if x["key"] == "funding_runway"][0]
    m["label"] = "Equity raised in the March 2026 round; the FT reports OpenAI's model shows it could be depleted in 2028"
    if "S22" not in m["cites"]:
        m["cites"].append("S22")
    log(sp, "OpenAI's own revenue now cites the press report of its revenue (S17) rather than Microsoft's revenue "
            "from OpenAI, and the 77% run-rate growth no longer sits beside quarterly revenue; the funding line notes "
            "the FT report that the March money could be depleted in 2028")
    save(d, sp); done.append(d)

# --- SpaceX: Viasat's segment that sells into satellite connectivity ---------------------------------------
d = "pilot/spacex"; sp = load(d)
r = row(sp, "Viasat")
if r["segment"] == "Whole company":
    r.update(segment="Communication Services", revenue="$815 million",
             revenue_period="Fiscal Q2 2027, quarter to 30 September 2026", growth=-3,
             note="Defense and Advanced Technologies grew 20%")
    log(sp, "Viasat's row now shows its Communication Services segment, $815 million, down 3%, instead of the whole company")
    save(d, sp); done.append(d)

# --- IBM: HPE's latest quarter is fiscal Q4 2026 ------------------------------------------------------------
d = "batches/ibm"; sp, ev = load(d), load(d, "evidence.json")
src = [s for s in sp["sources"] if s["id"] == "S7"][0]
if "third quarter" in src["title"]:
    hpe_sp, hpe_ev = load("batches/hpe"), load("batches/hpe", "evidence.json")
    q4 = [s for s in hpe_sp["sources"] if s["id"] == "S1"][0]
    t = hpe_ev["S1"]
    cut = lambda a, n: t[t.index(a): t.index(a) + n]
    p1 = cut("Cloud & AI revenue was $11.3 billion", 0)
    p1 = t[t.index(p1): t.index("18.4% operating profit margin") + len("18.4% operating profit margin")]
    p2 = cut("Cloud & AI 11,257 9,042 6,676", 29)
    p0 = t[t.rindex("For the three months ended", 0, t.index("Net Revenue (5)")): t.index("Net Revenue (5)")]
    src.update(title=q4["title"], url=q4["url"], date=q4["date"], used_for="Cloud & AI segment revenue and margin")
    ev["S7"] = p1 + " … " + p0 + "Net Revenue (5) : " + p2
    r = row(sp, "HPE")
    r.update(revenue="$11.3 billion", revenue_period="Fiscal Q4 2026, quarter to 31 October 2026", growth=68.6,
             note="Fourth fiscal quarter")
    p = sp["sections"][5]["paragraphs"][0]
    p["text"] = sub(p["text"], "25.4% for HPE's Cloud & AI segment", "68.6% for HPE's Cloud & AI segment")
    p = sp["sections"][4]["paragraphs"][0]
    p["text"] = sub(p["text"], "revenue of $9.0 billion at a 17.0% operating profit margin",
                    "revenue of $11.3 billion at an 18.4% operating profit margin")
    log(sp, "HPE's row and the two sentences that use it now show HPE's latest quarter, fiscal Q4 2026 to 31 October "
            "($11.3 billion, up 68.6%, 18.4% margin), and S7 is now that release")
    save(d, sp); save(d, ev, "evidence.json"); done.append(d)

# --- Alibaba: the self row's revenue is in RMB, not the US$ convenience translation ------------------------
d = "batches/alibaba"; sp = load(d)
r = row(sp, "Alibaba")
if r["revenue"].startswith("US$"):
    r["revenue"] = "RMB60,973 million"
    log(sp, "Alibaba's own revenue is shown in its reporting currency, RMB60,973 million, not the US$ translation")
    save(d, sp); done.append(d)

# --- Samsung: the self row uses the DS Division, which sells into memory -----------------------------------
d = "batches/samsung"; sp = load(d)
r = row(sp, "Samsung Electronics")
if r["segment"] == "Whole company":
    r.update(segment="Device Solutions (DS) Division", revenue="KRW 147.1 trillion",
             revenue_period="Q3 2026, quarter to 30 September 2026", revenue_cites=["S5", "S4"],
             note="DS year-ago revenue is not in the cited releases; whole-company revenue of KRW 195.3 trillion grew 126.9%")
    r.pop("growth"); r.pop("growth_basis")
    log(sp, "Samsung's own row now shows its Device Solutions Division, KRW 147.1 trillion, the part that sells into "
            "memory; whole-company growth moves to the row's note")
    save(d, sp); done.append(d)

# --- Applied Digital: revenue of the segment that sells into the layer, HPC Hosting ------------------------
for d, sid in (("batches/ntt", "S11"), ("batches/nebius", "S17"), ("batches/equinix", "S9"),
               ("batches/applied-digital", "S1")):
    sp = load(d)
    r = row(sp, "Applied Digital")
    if r["segment"].startswith("HPC Hosting"):
        continue
    assert r["revenue"] == "$341.9 million" and r["growth"] == 322, r
    r.update(segment="HPC Hosting", revenue="$262.6 million")
    r.pop("growth"); r.pop("growth_basis")
    r["note"] = ("Includes $183.5 million of tenant fit-out services and $65.8 million of base rent; rental operations "
                 "began in fiscal 2026, so no year-over-year figure is given; whole-company revenue of $341.9 million grew 322%")
    log(sp, "Applied Digital's row now shows its HPC Hosting segment, $262.6 million, which is the business that "
            "sells into the layer; whole-company revenue and growth move to the note")
    save(d, sp); done.append(d)

# --- citation gaps -----------------------------------------------------------------------------------------
d = "batches/micron"; sp = load(d); r = row(sp, "Micron")
if "S1" not in r["revenue_cites"]:
    r["revenue_cites"].insert(0, "S1")
    log(sp, "Micron's own row also cites S1, which holds the year-ago figure behind its growth")
    save(d, sp); done.append(d)
d = "batches/nebius"; sp = load(d); r = row(sp, "Nebius")
if "S2" not in r["revenue_cites"]:
    r["revenue_cites"].append("S2")
    log(sp, "Nebius's own row also cites S2, which gives the non-recurring revenue in its note")
    save(d, sp); done.append(d)

print("changed:", sorted(set(done)))

# --- Alibaba: once "RMB60,973"-style numbers are read, the balance-sheet slice needs its own unit heading
# (the excerpt began mid-table, after an "(in billions)" table), and three estimates need derived entries.
BS_HEAD = ("CONSOLIDATED BALANCE SHEETS As of March 31, As of September 30, 2026 2026 RMB RMB US$ (in millions) Assets "
           "Current assets: Cash and cash equivalents 131,530 192,143 28,659 Short-term investments 155,310 168,017 25,060 "
           "Restricted cash and escrow receivables 42,038 40,635 6,061 Equity securities and other investments 30,054 67,081 "
           "10,005 Prepayments, receivables and other assets 251,837 350,307 52,250 Total current assets 610,769 818,183 "
           "122,035 Equity securities and other investments 449,942 403,249 60,146 Prepayments, receivables and other "
           "assets 94,996 125,900 18,778 In")  # verbatim, artifacts e81aa2d1-3dc5-4be2-af3f-4723ce608b71 (S1's URL)
d = "batches/alibaba"
raw = ROOT + d + "/raw/q3-2026-release.txt"
t = open(raw, encoding="utf-8").read()
if BS_HEAD not in t:
    open(raw, "w", encoding="utf-8").write(sub(t, "[...] vestment in equity method investees", "[...] " + BS_HEAD + "vestment in equity method investees"))
ev = load(d, "evidence.json")
if BS_HEAD not in ev["S1"]:
    ev["S1"] = sub(ev["S1"], "[...] vestment in equity method investees", "[...] " + BS_HEAD + "vestment in equity method investees")
    save(d, ev, "evidence.json"); done.append(d + " (evidence)")
sp = load(d)
if not any(x["formula"].startswith("(23250 + 66241)") for x in sp["derived"]):
    S = lambda v: {"value": v, "source": "S1"}
    sp["derived"] += [
        {"value": "RMB13,817 million", "formula": "(23250 + 66241) - (28224 + 47450)",
         "inputs": [S("23,250"), S("66,241"), S("28,224"), S("47,450")]},
        {"value": "RMB54,875.7 million", "formula": "60973 * 0.9", "inputs": [S("60,973")]},
        {"value": "RMB7,437.2 million", "formula": "8838 - 60973 * 0.1 * (8838 - 4000) / (60973 - 39914)",
         "inputs": [S("8,838"), S("60,973"), S("4,000"), S("39,914")]},
    ]
    log(sp, "net bank borrowings (current plus non-current) and the downside-scenario revenue and EBITA are now listed "
            "as derived figures with their formulas, and S1's balance-sheet passage includes its '(in millions)' heading")
    save(d, sp); done.append(d)
print("changed (Alibaba pass):", done)
