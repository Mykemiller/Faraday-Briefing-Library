import json, sys
d = sys.argv[1]
vel = json.load(open(f"{d}/raw/velocity.json"))

derived = []
def D(value, formula, inputs):
    derived.append({"value": value, "formula": formula, "inputs": [{"value": v, "source": s} for v, s in inputs]})

def M(n, src, label=None):
    """$X million restatement of a bare-millions table figure."""
    s = f"{n:,}"
    D(f"${s} million", str(n), [(s, src)])
    return f"${s} million"

S1, S2, S3, S4, S5 = "S1", "S2", "S3", "S4", "S5"

# --- incremental margins (pre-tax), $ millions
D("46.1%", "(7003 - 5392) / (18679 - 15184)", [("7,003", S1), ("5,392", S1), ("18,679", S1), ("15,184", S1)])
D("53.0%", "(22052 - 15997) / (56244 - 44829)", [("22,052", S1), ("15,997", S1), ("56,244", S1), ("44,829", S1)])
D("37.5%", "7003 / 18679", [("7,003", S1), ("18,679", S1)])
D("35.5%", "5392 / 15184", [("5,392", S1), ("15,184", S1)])
D("2.83%", "1592 / 56244", [("1,592", S5), ("56,244", S1)])
D("3.42%", "1533 / 44829", [("1,533", S5), ("44,829", S1)])
D("16.6%", "(22052 - 15997) / (1592 + 34851)", [("22,052", S1), ("15,997", S1), ("1,592", S5), ("34,851", S5)])
D("94.3%", "2057 / 2182", [("2,057", S1), ("2,182", S1)])
D("26.0%", "568 / 2182", [("568", S1), ("2,182", S1)])
D("11.0 times", "17552 / 1592", [("17,552", S5), ("1,592", S5)])
D("$6,055 million", "22052 - 15997", [("22,052", S1), ("15,997", S1)])
D("$36,443 million", "1592 + 34851", [("1,592", S5), ("34,851", S5)])
# financing businesses
D("$12,717 million", "3485 + 9232", [("3,485", S1), ("9,232", S1)])
D("$8,232 million", "3165 + 5067", [("3,165", S1), ("5,067", S1)])
D("54.5%", "((3485 + 9232) - (3165 + 5067)) / (3165 + 5067)", [("3,485", S1), ("9,232", S1), ("3,165", S1), ("5,067", S1)])
D("$4,572 million", "1207 + 3365", [("1,207", S1), ("3,365", S1)])
D("$2,772 million", "1056 + 1716", [("1,056", S1), ("1,716", S1)])
D("64.9%", "((1207 + 3365) - (1056 + 1716)) / (1056 + 1716)", [("1,207", S1), ("3,365", S1), ("1,056", S1), ("1,716", S1)])
D("30.5%", "(3485 + 9232) / 41716", [("3,485", S1), ("9,232", S1), ("41,716", S1)])
D("12.4% higher", "(817 - 727) / 727", [("817", S1), ("727", S3)])
# loans
D("27.4%", "(39087 - 30676) / 30676", [("39,087", S5), ("30,676", S5)])
D("$10.55 billion", "39087 * 0.27 / 1000", [("39,087", S5), ("27 %", S5)])
D("$39.1 billion", "39087 / 1000", [("39,087", S5)])
D("$30.7 billion", "30676 / 1000", [("30,676", S5)])
# capex and cash
for n, src in ((1592, S5), (1533, S5), (17552, S5), (21582, S5), (184916, S5), (34851, S5), (39087, S5), (30676, S5),
               (3224, S1), (3587, S1), (587, S1), (3365, S1), (1207, S1), (904, S1), (18679, S1), (7003, S1),
               (15062, S3), (13454, S3), (20338, S2)):
    M(n, src)
# $ billions restatements of bare-billions table figures
for n, src in ((4097, S1), (491, S1), (390, S1), (34, S1), (2182, S1), (568, S1), (817, S1), (727, S3)):
    D(f"${n:,} billion", str(n), [(f"{n:,}", src)])
# peers
D("11.6%", "(20338 - 18224) / 18224", [("$20,338", "S6"), ("$18,224", "S6")])
D("3.45%", "(30.0 - 29.0) / 29.0", [("$30.0", "S8"), ("$29.0", "S8")])
D("$30.0 billion", "30.0", [("$30.0", "S8")])
D("$29.0 billion", "29.0", [("$29.0", "S8")])
D("23.0%", "(802 - 652) / 652", [("$802", "S10"), ("$652", "S10")])
# absorption (estimates), base = third-quarter 2026 net revenues and pre-tax earnings
D("$17,873 million", "18679 - 3224 * 0.25", [("18,679", S1), ("3,224", S1)])
D("$6,197 million", "7003 - 3224 * 0.25", [("7,003", S1), ("3,224", S1)])
D("34.7%", "(7003 - 3224 * 0.25) / (18679 - 3224 * 0.25)", [("7,003", S1), ("3,224", S1), ("18,679", S1)])
D("$17,764.6 million", "18679 - (1207 + 3365) * 0.2", [("18,679", S1), ("1,207", S1), ("3,365", S1)])
D("$6,088.6 million", "7003 - (1207 + 3365) * 0.2", [("7,003", S1), ("1,207", S1), ("3,365", S1)])
D("34.3%", "(7003 - (1207 + 3365) * 0.2) / (18679 - (1207 + 3365) * 0.2)", [("7,003", S1), ("1,207", S1), ("3,365", S1), ("18,679", S1)])
D("$16,811.1 million", "18679 * 0.9", [("18,679", S1)])
D("$5,647.3 million", "7003 - 18679 * 0.1 + 5122 * 0.1", [("7,003", S1), ("18,679", S1), ("5,122", S1)])
D("33.6%", "(7003 - 18679 * 0.1 + 5122 * 0.1) / (18679 * 0.9)", [("7,003", S1), ("18,679", S1), ("5,122", S1)])

# --- financials, $ millions
fin = [("Q1 2025", 15062, 4738, "S3"), ("Q2 2025", 14583, 3723, "S2"), ("Q3 2025", 15184, 4098, "S1"),
       ("Q4 2025", 13454, 4617, "S3"), ("Q1 2026", 17227, 5630, "S3"), ("Q2 2026", 20338, 6628, "S2"),
       ("Q3 2026", 18679, 5294, "S1")]
fin_rows = [{"period": p, "sales": rev, "net_income": ni} for p, rev, ni, _ in fin]

def P(text, cites):
    return {"text": text, "cites": cites}

sections = [
 {"heading": "The order book: the AI financings Goldman arranged", "kicker": "Goldman sells no capacity; its demand evidence is the capital it structures and places, and in 2026 that moved from advising on AI to building the financing vehicles for it.", "paragraphs": [
  P("The clearest disclosure is SpaceX. In October SpaceX secured a binding commitment to enter into an approximately $40 billion master finance lease for NVIDIA Vera Rubin GPUs and related equipment, with financing provided through an entity managed by Apollo Global Management. The financing parties are led by Apollo and Goldman Sachs, which served as sole structuring agent. Funds and accounts managed by BlackRock and Goldman Sachs Asset Management, together with capital accounts advised by KKR, made anchor commitments. The lease is expected to close before the end of 2026, and lease schedules are expected to commence as GPU equipment is delivered in the first half of 2027.", ["S13"]),
  P("In November Apollo and Goldman Sachs priced US$ 44 billion of senior and subordinated notes to finance the GPUs and related equipment, which the companies described as the largest GPU financing to date. Treat both numbers as ceilings on Goldman's role, not as its revenue: the lease remains subject to specified closing conditions, the notes are sold to investors with asset managers as anchors, and no source gives Goldman's structuring or underwriting fee. SpaceX has not disclosed the GPU count, the data center locations or the power the deployment needs.", ["S12", "S13", "S14"]),
  P("Goldman's own research describes the pipeline it is selling into. Its credit team raised its 2027 AI project finance forecast to $545 billion from $300 billion, allocating ~$225 billion for data center physical infrastructure and ~$320 billion for chips, and raised its 2027 hyperscaler capital spending estimate to $1.2–$1.4 trillion. Chief executive David Solomon forecast over $10 trillion in potential US data center investment through 2032, while warning that rising borrowing costs could threaten returns on individual projects. These are forecasts for the market, not commitments on Goldman's book.", ["S15", "S16"]),
  P("Goldman's filings are more guarded than its research. The quarterly report names a focus on investments related to artificial intelligence (AI) as part of the operating environment but carries no data center line. What it does show is lending growth: gross corporate loans reached $39,087 million at 30 September 2026, up 27.4% from $30,676 million at the end of 2025, and technology, media & telecommunications was the largest industry concentration at 27%, up from 26%. Applying that share to gross corporate loans gives roughly $10.55 billion of technology lending (estimate; the concentration may be measured on a different basis).", ["S5"]),
 ]},
 {"heading": "The numbers", "kicker": "Net revenues rose 25% to $56.24 billion in the first nine months of 2026, and Global Banking & Markets, the arm that underwrites and finances the AI build, grew 34%.", "paragraphs": [
  P("Goldman reported net revenues of $18.68 billion and net earnings of $5.29 billion for the third quarter of 2026, with diluted earnings per share of $17.01 against $12.25 a year earlier. Net revenues were 23% higher than the third quarter of 2025 and 8% lower than the second quarter. Annualized return on equity was 18.7% for the quarter and 20.7% for the first nine months, when net revenues were $56.24 billion and net earnings $17.55 billion.", ["S1"]),
  P("Global Banking & Markets produced $13.46 billion, 32% higher. Investment banking fees were $3.22 billion, up 21%, on more completed mergers, initial public and secondary offerings and investment-grade debt; the fee backlog decreased compared with the end of the second quarter. Equities net revenues were $6.44 billion, 72% higher, driven by prime financing and portfolio financing. FICC net revenues of $3.47 billion were essentially unchanged, although FICC financing was higher on mortgages and structured lending.", ["S1"]),
  P("Asset & Wealth Management, which holds Goldman's alternatives and private credit funds, produced $5.05 billion, 14% higher. Management and other fees reached $3,587 million on higher average assets under supervision and incentive fees $587 million on fund distributions. Assets under supervision reached $4,097 billion; alternative investments rose to $491 billion from $390 billion a year earlier, with $34 billion of alternatives inflows in the quarter. The second quarter added $31 billion through the acquisition of Innovator Capital Management, partly offset by $15 billion of outflows from the disposition of Goldman Sachs TFI.", ["S1", "S2", "S5"]),
  P("Seven quarters show a rising line with one hole. Net revenues climbed from $15,062 million in the first quarter of 2025 to $20,338 million in the second quarter of 2026, then eased to $18,679 million. The low point, $13,454 million in the fourth quarter of 2025, reflected a $2.26 billion reduction in net revenues from markdowns on the Apple Card portfolio, more than offset by a $2.48 billion reserve reduction in the provision for credit losses.", ["S1", "S2", "S3", "S4"]),
 ]},
 {"heading": "Unit economics: a balance sheet for hire", "kicker": "Each extra dollar of net revenue earned 53.0 cents of pre-tax earnings over nine months, but the fastest growth came from financing lines that use Goldman's own balance sheet.", "paragraphs": [
  P("We measure the margin as pre-tax earnings over net revenues, because a bank reports no operating margin. On that basis the incremental margin was 46.1% in the third quarter against a year earlier and 53.0% over the first nine months, when the nine-month gain in pre-tax earnings was $6,055 million. The quarter's pre-tax margin rose to 37.5% from 35.5%, and the efficiency ratio improved to 59.4% for the first nine months from 62.1%. Operating expenses still rose 20% in the quarter, led by transaction based expenses.", ["S1"]),
  P("Goldman spends little on physical assets. Purchases of property, leasehold improvements and equipment were $1,592 million in the first nine months, 2.83% of net revenues, against $1,533 million, or 3.42%, a year earlier. Its capital is the balance sheet: total assets of $2,182 billion, of which liabilities fund 94.3% and deposits of $568 billion 26.0%. Operating cash flow is no guide here, because net cash used for operating activities of $21,582 million reflects $184,916 million of growth in trading assets; nine-month net earnings of $17,552 million covered capital spending 11.0 times.", ["S1", "S5"]),
  P("A rough incremental return follows. Setting the $6,055 million gain in pre-tax earnings against capital spending plus net new lending of $34,851 million, or $36,443 million in total, gives about 16.6% before tax (estimate, same-period basis; it treats net loans made as the capital deployed and ignores trading assets). Reported annualized return on equity of 20.7% for the first nine months is the firm-level check. No cost of capital appears in the sources, so neither number proves the AI financings themselves earn their keep.", ["S1", "S5"]),
  P("The mix is shifting toward balance sheet. FICC financing and Equities financing together earned $12,717 million in the first nine months against $8,232 million a year earlier, up 54.5%, and 30.5% of Global Banking & Markets net revenues; in the third quarter they reached $4,572 million against $2,772 million, up 64.9%. Standardized risk-weighted assets rose to $817 billion from $727 billion at the end of 2025, 12.4% higher, while the CET1 ratio fell to 12.4% from 14.3%. Financing revenue scales with the balance sheet in a way advisory fees do not.", ["S1", "S3"]),
 ]},
 {"heading": "Capacity and the value chain: where Goldman plays", "kicker": "Goldman owns no data center capacity; it plays the money layer around the campus: GPU leases, project debt, equity underwriting and the funds that buy the paper.", "paragraphs": [
  P("At the compute layer Goldman's role is the SpaceX template: an Apollo-managed entity is the lessor, Goldman structures the lease and helps place the notes, and Goldman Sachs Asset Management takes an anchor commitment. The financing commitment is distinct from completed GPU deliveries or an executed definitive lease, and the deployment also needs networking, storage, power and cooling for which SpaceX has given no specifications. Goldman can earn at three points without owning the hardware: structuring, distribution and management fees on the anchor money.", ["S12", "S13"]),
  P("At the building and power layers Goldman is an adviser and forecaster rather than a lender of record in the sources. Its investment banking report argues that power, not capital, is the primary constraint on AI progress, with hyperscalers on track to spend $1 trillion on AI by 2027, and projects $5 trillion in digital infrastructure and power funding. Its research counts US data center power capacity up 12 GW (33%) year over year as of end-October 2026 and forecasts a further 52 GW of additions by 2028, with 18 GW in 2026 and 28 GW in 2027. The report's 160% data center power growth figure differs from the research figure of 170%; both run to 2030.", ["S17", "S19", "S18", "S21"]),
 ]},
 {"heading": "The wallet: what each layer earns", "kicker": "", "paragraphs": [
  P("AI money reaches Goldman's income statement through two pools. The fee pool earned $3,224 million of investment banking fees in the third quarter, including $904 million from debt underwriting, plus $3,587 million of management and other fees and $587 million of incentive fees. The financing pool earned $3,365 million in Equities financing and $1,207 million in FICC financing. None of these lines is disclosed by industry, so Goldman's AI share of either pool is not sized; the SpaceX notes are the only AI deal with a public amount.", ["S1", "S12"]),
  P("The architecture shift is equipment-backed GPU financing. It moves chip spending off the balance sheets of AI labs and cloud builders into senior and subordinated notes backed by asset managers such as BlackRock and KKR-advised accounts, the business Goldman's research sizes at ~$320 billion of chips within its $545 billion 2027 forecast. Goldman wins twice if the channel grows, as arranger and as an asset manager that buys the paper, but in our view the structure also concentrates GPU obsolescence and lessee credit risk in a new asset class whose loss history is short.", ["S13", "S15"]),
 ]},
 {"heading": "Against the peer set", "kicker": "", "paragraphs": [
  P("Goldman grew third-quarter net revenues 23%, faster than every bank in the sources: Morgan Stanley 11.6% to $20.3 billion, JPMorgan 8% to $50.9 billion on a managed basis, Citigroup 8% to $23.8 billion and Bank of America 3.45% to $30.0 billion. Apollo, Goldman's partner on the SpaceX financing and the private credit rival it most resembles in that deal, grew fee related earnings 23.0%. The only market share figure in the sources is JPMorgan's: a #1 ranking for global investment banking fees with 9.2% wallet share year to date. Universal banks carry large consumer franchises and Apollo reports fee earnings rather than revenue, so the comparison is not like for like.", ["S1", "S6", "S7", "S8", "S9", "S10"]),
 ]},
 {"heading": "Market dynamics", "kicker": "Coverage of Goldman rose from 10 distinct headlines in January to 70 in November, and operating news outweighed market commentary in every month.", "paragraphs": [
  P("Faraday's weighted signal rose from 6.5 in January to a peak of 47.35 in October and stood at 39.1 in November. The operating strand, financings, data center research and results, reached 37 in October, against 7.55 for market commentary; commentary never exceeded the 11.75 it reached in July. The record says Goldman's story in 2026 is being written by operating news, its deals, research and results, rather than by its share price.", ["S11"]),
  P("The outside read is more cautious than the deal flow. Goldman itself warned that Democratic state-level election wins are likely to trigger short-term moratoria potentially affecting about 45% of planned US data center capacity expansion. Its chief executive warned that rising borrowing costs could threaten returns on individual projects. PIMCO estimates AI capital spending will absorb ~94% of hyperscaler operating cash flow in 2026–2027, which is why the build needs outside financing at all, and why that financing carries real credit risk.", ["S20", "S16", "S22"]),
 ]},
]

figures = [
 {"type": "agreements_timeline", "title": "Goldman's AI financing and asset management moves, 2026",
  "caption": "Each row starts in the month or quarter it was disclosed. The SpaceX amounts are deal sizes, not Goldman revenue; no source publishes Goldman's fee or a minimum purchase. The forecast is Goldman research, a ceiling for the market.",
  "cites": ["S2", "S12", "S13", "S15"],
  "rows": [
   {"who": "Industry Ventures acquisition (Asset & Wealth Management)", "date": "2026-Q1", "value": "$5 billion", "note": "Inflows of long-term assets under supervision in alternative investments", "start": None, "end": None, "kind": "acquisition"},
   {"who": "Innovator Capital Management acquisition", "date": "2026-Q2", "value": "$31 billion", "note": "Inflows in equity assets; partly offset by $15 billion of outflows from the Goldman Sachs TFI disposition", "start": None, "end": None, "kind": "acquisition"},
   {"who": "SpaceX GPU master finance lease, Goldman sole structuring agent", "date": "2026-10", "value": "approximately $40 billion", "note": "Binding commitment, subject to closing conditions; lessor is an Apollo-managed entity", "start": None, "end": None, "kind": "financing"},
   {"who": "Goldman Sachs Asset Management anchor commitment", "date": "2026-10", "value": "Not disclosed", "note": "Alongside BlackRock-managed funds and KKR-advised accounts", "start": None, "end": None, "kind": "investment"},
   {"who": "Goldman credit research: 2027 AI project finance forecast", "date": "2026-11", "value": "$545 billion", "note": "Raised from $300 billion", "start": None, "end": None, "kind": "forecast"},
   {"who": "SpaceX senior and subordinated notes priced with Apollo", "date": "2026-11", "value": "US$ 44 billion", "note": "Described as the largest GPU financing to date", "start": None, "end": None, "kind": "financing"},
  ]},
 {"type": "financials", "title": "Goldman Sachs net revenues and net earnings, by quarter",
  "caption": "$ millions, firm total, as reported in each quarter's results release. The fourth quarter of 2025 includes markdowns on the Apple Card portfolio. The ratio printed is net earnings over net revenues.",
  "labels": {"series": {"sales": "Net revenues", "net_income": "Net earnings"}, "margin": "net earnings margin"},
  "cites": ["S1", "S2", "S3"], "rows": fin_rows},
 {"type": "unit_economics_bridge", "title": "From margin to balance sheet: the unit economics bridge",
  "caption": "Left: pre-tax margin on the base, the increment and the blend, third quarters. Centre: Goldman's own capital spending against nine-month net earnings. Right: pre-tax earnings under three stress cases (estimates).",
  "method": "Margins are pre-tax earnings over net revenues from the third-quarter 2026 release. Capital spending is purchases of property, leasehold improvements and equipment from the 10-Q cash flow statement; net earnings are for the same nine months. Absorption cuts third-quarter investment banking fees by 25% or financing revenues by 20% with costs fixed, or net revenues by 10% with compensation falling in proportion.",
  "labels": {"funding": "Net earnings, nine months 2026", "capital_head": "Capital: capital spending vs earnings", "absorption_head": "Absorption: pre-tax earnings if AI financing slows", "series": {"sales": "Net revenues", "net_income": "Pre-tax earnings"}, "margin": "pre-tax margin"},
  "cites": ["S1", "S5"],
  "rows": [
   {"panel": "margin", "label": "Q3 2025, base", "value": "35.5%", "kind": "derived"},
   {"panel": "margin", "label": "Year-over-year increment", "value": "46.1%", "kind": "derived"},
   {"panel": "margin", "label": "Q3 2026, blended", "value": "37.5%", "kind": "derived"},
   {"panel": "capital", "role": "capex", "label": "Capital spending, nine months 2026", "value": "$1,592 million", "kind": "derived"},
   {"panel": "capital", "role": "funding", "label": "Net earnings, nine months 2026", "value": "$17,552 million", "kind": "derived"},
   {"panel": "absorption", "label": "Q3 2026, actual", "sales": "$18,679 million", "net_income": "$7,003 million", "margin": "37.5%", "kind": "derived"},
  ]},
 {"type": "where_they_play", "title": "Where Goldman plays around an AI data center campus",
  "caption": "Goldman finances and advises; it owns no data center capacity. Gold marks a disclosed role, grey a layer where the sources show research or advice but no Goldman lending.",
  "cites": ["S13", "S15", "S17", "S18"],
  "rows": [
   {"area": "compute", "role": "plays", "label": "GPU and equipment finance", "note": "Sole structuring agent on SpaceX's approximately $40 billion master finance lease for NVIDIA Vera Rubin GPUs."},
   {"area": "building_shell", "role": "adjacent", "label": "Data center project debt", "note": "Research allocates ~$225 billion of 2027 AI project finance to physical infrastructure; Goldman's own exposure is not disclosed."},
   {"area": "power_train", "role": "adjacent", "label": "Power and grid", "note": "Investment banking report: power, not capital, is the primary constraint; US capacity up 12 GW year over year."},
  ]},
 {"type": "profit_pool", "title": "Where Goldman's AI money sits, and what GPU leasing changes",
  "caption": "USD. Quarterly revenue lines, a deal size and a forecast are shown side by side for scale only; they are different kinds of number. Goldman's AI share of its fee and financing pools is not sized: no source discloses these lines by industry.",
  "method": "Revenue lines from the third-quarter 2026 release, restated from $ millions; the SpaceX deal size from a secondary publisher; the forecast is Goldman credit research reported by a secondary publisher.",
  "labels": {"layers": {"passive": "Fee businesses", "active_system": "Financing businesses", "compute": "AI capital demand"}, "shift": "Equipment-backed GPU financing"},
  "cites": ["S1", "S12", "S15"],
  "rows": [
   {"layer": "passive", "item": "Investment banking fees, Q3 2026", "value": "$3,224 million", "unit": "USD", "kind": "reported", "cpo_effect": "GPU lease financings add structuring and underwriting fees without Goldman owning the hardware"},
   {"layer": "passive", "item": "Management and other fees, Q3 2026", "value": "$3,587 million", "unit": "USD", "kind": "reported", "cpo_effect": ""},
   {"layer": "active_system", "item": "Equities financing net revenues, Q3 2026", "value": "$3,365 million", "unit": "USD", "kind": "reported", "cpo_effect": "GPU lease notes move chip spending into credit markets, where Goldman's financing desks and funds hold part of it"},
   {"layer": "active_system", "item": "FICC financing net revenues, Q3 2026", "value": "$1,207 million", "unit": "USD", "kind": "reported", "cpo_effect": ""},
   {"layer": "compute", "item": "SpaceX GPU notes priced by Apollo and Goldman", "value": "$44 billion", "unit": "USD", "kind": "reported", "cpo_effect": ""},
   {"layer": "compute", "item": "Goldman research: 2027 AI project finance", "value": "$545 billion (company est.)", "unit": "USD", "kind": "company_estimate", "cpo_effect": ""},
   {"layer": "compute", "item": "Goldman's fee share of AI financing", "value": "Not sized: no source gives Goldman's fee on the SpaceX notes or the AI share of its financing revenues", "unit": "USD", "kind": "unsized", "cpo_effect": ""},
  ]},
 {"type": "peers", "title": "Peers by layer",
  "caption": "Third quarter of 2026, year-over-year growth in US dollars. Layers: passive here means universal banks with large consumer franchises; active/system means investment banks and private credit financiers. Banks are measured on net revenue; Apollo on fee related earnings. The measures and business mixes differ, so the comparison is not like for like.",
  "method": "Growth as reported where the release states it (Goldman, JPMorgan managed basis, Citigroup); derived from the two quarters' figures otherwise (Morgan Stanley, Bank of America, Apollo).",
  "labels": {"layers": {"passive": "Universal banks", "active_system": "Investment banks and private credit"}},
  "cites": ["S1", "S6", "S7", "S8", "S9", "S10"],
  "rows": [
   {"company": "Goldman Sachs", "segment": "Net revenues", "layer": "active_system", "currency": "USD", "growth": 23, "growth_basis": "reported", "revenue": "$18.68 billion", "note": "25% over nine months"},
   {"company": "Morgan Stanley", "segment": "Net revenues", "layer": "active_system", "currency": "USD", "growth": 11.6, "growth_basis": "reported", "revenue": "$20.3 billion", "note": "Derived from $20,338 and $18,224 (US$ millions)"},
   {"company": "Apollo", "segment": "Fee related earnings", "layer": "active_system", "currency": "USD", "growth": 23.0, "growth_basis": "reported", "revenue": "FRE $802 (US$ millions)", "note": "Co-led the SpaceX GPU financing"},
   {"company": "JPMorgan", "segment": "Net revenue", "layer": "passive", "currency": "USD", "growth": 8, "growth_basis": "reported", "revenue": "$50.9 billion", "note": "Managed basis; 9.2% investment banking fee wallet share year to date"},
   {"company": "Citigroup", "segment": "Revenues", "layer": "passive", "currency": "USD", "growth": 8, "growth_basis": "reported", "revenue": "$23.8 billion"},
   {"company": "Bank of America", "segment": "Total revenue, net of interest expense", "layer": "passive", "currency": "USD", "growth": 3.45, "growth_basis": "reported", "revenue": "$30.0 billion", "note": "Derived from $30.0 and $29.0 (US$ billions)"},
  ]},
 {"type": "signal_velocity", "title": "Signal velocity, weighted",
  "caption": "Tier-weighted operating signal against tier-weighted market commentary, per month, January to November 2026; raw distinct-headline counts in the data table. December is excluded because the window holds only its first days.",
  "method": "Each distinct headline is weighted by source tier: issuer release, SEC filing, financial filing or newswire 1.0, named trade or business publisher 0.6, social, aggregator or stock-commentary site 0.25. Each is classed by theme from its headline: operating (financings, deals, data centers, power, funds, results), market commentary (share price, ratings, analysts, stakes) or other.",
  "cites": ["S11"],
  "rows": [{"month": x["m"], "raw": x["raw"], "weighted": float(x["weighted"]), "by_theme": {"operating": float(x["operating"]), "market": float(x["market"]), "other": float(x["other"])}} for x in vel]},
]

unit_economics = {
 "metrics": [
  {"key": "incremental_margin", "label": "Incremental pre-tax margin, Q3 2026 against Q3 2025", "value": "46.1%", "kind": "derived", "formula": "(7,003 - 5,392) / (18,679 - 15,184); $ millions, pre-tax earnings over net revenues", "cites": ["S1"]},
  {"key": "incremental_margin", "label": "Incremental pre-tax margin, first nine months of 2026 against 2025", "value": "53.0%", "kind": "derived", "formula": "(22,052 - 15,997) / (56,244 - 44,829)", "cites": ["S1"]},
  {"key": "other", "label": "Pre-tax margin, Q3 2026 (Q3 2025: 35.5%)", "value": "37.5%", "kind": "derived", "formula": "7,003 / 18,679", "cites": ["S1"]},
  {"key": "capex_to_sales", "label": "Capital spending to net revenues, first nine months of 2026 (2025: 3.42%)", "value": "2.83%", "kind": "derived", "formula": "1,592 / 56,244; purchases of property, leasehold improvements and equipment over net revenues", "cites": ["S1", "S5"]},
  {"key": "incremental_roic", "label": "Incremental pre-tax return on capital spending plus net new lending, first nine months of 2026", "value": "16.6%", "kind": "estimate", "formula": "(22,052 - 15,997) / (1,592 + 34,851); nine-month gain in pre-tax earnings over capex plus net loans made (excluding loans held for sale), same-period basis, before tax; trading assets ignored", "cites": ["S1", "S5"]},
  {"key": "customer_funding", "label": "Share of total assets funded by liabilities rather than shareholders' equity, 30 September 2026", "value": "94.3%", "kind": "derived", "formula": "2,057 / 2,182; total liabilities over total assets, $ billions", "cites": ["S1"]},
  {"key": "customer_funding", "label": "Share of total assets funded by deposits, 30 September 2026", "value": "26.0%", "kind": "derived", "formula": "568 / 2,182", "cites": ["S1"]},
  {"key": "other", "label": "Growth in FICC plus Equities financing net revenues, first nine months of 2026", "value": "54.5%", "kind": "derived", "formula": "((3,485 + 9,232) - (3,165 + 5,067)) / (3,165 + 5,067)", "cites": ["S1"]},
  {"key": "other", "label": "Nine-month net earnings over capital spending", "value": "11.0 times", "kind": "derived", "formula": "17,552 / 1,592", "cites": ["S5"]},
 ],
 "absorption": [
  {"scenario": "Investment banking fees -25% against Q3 2026, costs held fixed", "sales": "$17,873 million", "net_income": "$6,197 million", "margin": "34.7% (est.)", "kind": "estimate"},
  {"scenario": "FICC and Equities financing revenues -20%, costs held fixed", "sales": "$17,764.6 million", "net_income": "$6,088.6 million", "margin": "34.3% (est.)", "kind": "estimate"},
  {"scenario": "Net revenues -10%, compensation falls by the same 10%", "sales": "$16,811.1 million", "net_income": "$5,647.3 million", "margin": "33.6% (est.)", "kind": "estimate"},
 ],
 "verdict": "The AI build looks value-accretive for Goldman's shareholders so far because it arrives as fee and financing revenue on a largely fixed cost base: extra net revenue earned 53.0 cents of pre-tax earnings over nine months and annualized return on equity reached 20.7%. No cost of capital appears in the sources, so this briefing makes no accretion claim for the AI financings themselves. The proof would be financing revenues holding up while the CET1 ratio stops falling from 12.4%.",
 "cites": ["S1", "S5"],
}

take = {
 "position": "We think Goldman's AI business is an arranger's toll with a growing balance-sheet tail: it structures and places deals such as SpaceX's $44 billion GPU notes for fees, but its fastest-growing lines are financing businesses whose revenues rose 54.5% over nine months, so the risk is credit and market repricing, not idle buildings.",
 "basis": "Third-quarter 2026 net revenues of $18.68 billion, up 23%; nine-month incremental pre-tax margin of 53.0%; FICC and Equities financing revenues of $12,717 million over nine months, up 54.5%; Goldman's role as sole structuring agent on SpaceX's approximately $40 billion GPU lease; capital spending at 2.83% of net revenues; the CET1 ratio down to 12.4% from 14.3%. This is market intelligence, not investment advice.",
 "confidence": "moderate",
 "personas": [
  {"persona": "hyperscale_procurement", "implication": "Goldman is building a channel to move GPU spending off the buyer's balance sheet: for SpaceX it acted as sole structuring agent on an approximately $40 billion master finance lease, with BlackRock, Goldman Sachs Asset Management and KKR-advised accounts as anchors, and priced $44 billion of notes with Apollo. Expect lease schedules tied to equipment delivery, as in the first half of 2027.", "cites": ["S13", "S12"]},
  {"persona": "institutional_investors", "implication": "AI exposure reaches Goldman shareholders through fees and financing, not property: Global Banking & Markets net revenues rose 34% over nine months and financing revenues 54.5%, while standardized risk-weighted assets grew to $817 billion and the CET1 ratio fell to 12.4% from 14.3% at the end of 2025. Watch whether capital keeps pace with the financing book.", "cites": ["S1", "S3"]},
  {"persona": "competing_vendors", "implication": "For rival banks and private credit managers the SpaceX deal sets the template: Apollo's managed entity as lessor, Goldman as structuring agent, asset managers as anchors. JPMorgan holds the #1 investment banking fee ranking with 9.2% wallet share year to date, but Goldman grew third-quarter net revenues 23% against 8% at JPMorgan and Citigroup and 11.6% at Morgan Stanley.", "cites": ["S12", "S13", "S7", "S1", "S9", "S6"]},
 ],
}

change_view = [
 {"title": "AI credit reprices", "text": "If investors demand wider spreads on GPU and data center debt, the financing businesses that drove growth slow first. Our estimate: FICC and Equities financing revenues 20% below the third-quarter level, with costs held, would cut quarterly pre-tax earnings from $7,003 million to about $6,088.6 million and the pre-tax margin from 37.5% to 34.3%."},
 {"title": "The underwriting window shuts", "text": "Investment banking fees of $3,224 million in the third quarter depend on open equity and debt markets, and the fee backlog already decreased against the second quarter. A 25% fall in those fees with costs held would leave pre-tax earnings near $6,197 million and the margin at 34.7% (estimate)."},
 {"title": "Moratoria and power stall the build", "text": "Goldman itself warns that state moratoria could touch about 45% of planned US capacity expansion, and its report names power as the binding constraint. If the build slips, AI financing volumes fall across the board; net revenues 10% lower with compensation flexing in proportion would cut pre-tax earnings to about $5,647.3 million, a 33.6% margin (estimate)."},
]

watch = [
 {"when": "By the end of 2026, SpaceX GPU lease closing", "date": "2026-12-31", "estimated": True, "trigger": "Whether the approximately $40 billion master finance lease closes on schedule and the $44 billion of notes settle without repricing.", "cites": ["S13", "S12"]},
 {"when": "Mid-January 2027, Goldman fourth-quarter 2026 results", "date": "2027-01-14", "estimated": True, "trigger": "Whether FICC and Equities financing keep growing and whether the investment banking fee backlog, which decreased in the third quarter, recovers.", "cites": ["S1"]},
 {"when": "Late February 2027, Goldman annual report for 2026", "date": "2027-02-25", "estimated": True, "trigger": "Whether technology, media & telecommunications stays above its 27% share of corporate loans and whether any data center or AI exposure is disclosed separately.", "cites": ["S5"]},
 {"when": "First half of 2027, first SpaceX lease schedules", "date": "2027-06-30", "estimated": True, "trigger": "Lease schedules are expected to commence as GPU equipment is delivered; the first test of the structure Goldman arranged.", "cites": ["S13"]},
]

sources = [
 {"id": "S1", "title": "Goldman Sachs third quarter 2026 earnings results (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/886982/000088698226000529/a3q26gsearningsresults.htm", "date": "2026-10-13", "tier": "VRF", "used_for": "Third-quarter and nine-month results, segment net revenues, statements of earnings, balance sheet, capital ratios, assets under supervision"},
 {"id": "S2", "title": "Goldman Sachs second quarter 2026 earnings results (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/886982/000088698226000294/a2q26gsearningsresults.htm", "date": "2026-07-14", "tier": "VRF", "used_for": "Second-quarter 2026 and 2025 results, Innovator and TFI asset flows"},
 {"id": "S3", "title": "Goldman Sachs first quarter 2026 earnings results (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/886982/000088698226000096/a1q26gsearningsresults.htm", "date": "2026-04-13", "tier": "VRF", "used_for": "First-quarter 2026 and 2025 and fourth-quarter 2025 results, year-end 2025 capital ratios"},
 {"id": "S4", "title": "Goldman Sachs full year and fourth quarter 2025 earnings results (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/886982/000088698226000008/a4q25gsearningsresults.htm", "date": "2026-01-15", "tier": "VRF", "used_for": "Apple Card markdowns and reserve reduction in the fourth quarter of 2025"},
 {"id": "S5", "title": "Goldman Sachs quarterly report for the period ended 30 September 2026 (Form 10-Q)", "url": "https://www.sec.gov/Archives/edgar/data/886982/000088698226000532/gs-20260930.htm", "date": "2026-11-02", "tier": "VRF", "used_for": "Business environment, corporate loan concentrations, cash flow statement, private credit and investment descriptions"},
 {"id": "S6", "title": "Morgan Stanley third quarter 2026 earnings results (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/895421/000089542126000288/a3q26msearningsrelease.htm", "date": "2026-10-14", "tier": "VRF", "used_for": "Peer net revenues"},
 {"id": "S7", "title": "JPMorgan Chase third quarter 2026 earnings release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/19617/000162828026065582/a3q26erfexhibit991narrative.htm", "date": "2026-10-13", "tier": "VRF", "used_for": "Peer net revenue, investment banking fee wallet share"},
 {"id": "S8", "title": "Bank of America third quarter 2026 earnings press release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/70858/000007085826000481/bac09302026ex991.htm", "date": "2026-10-14", "tier": "VRF", "used_for": "Peer total revenue"},
 {"id": "S9", "title": "Citigroup third quarter 2026 results (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/831001/000110465926115323/c-ex99d1.htm", "date": "2026-10-13", "tier": "VRF", "used_for": "Peer revenues"},
 {"id": "S10", "title": "Apollo third quarter 2026 earnings release (Form 8-K exhibit 99.2)", "url": "https://www.sec.gov/Archives/edgar/data/1858681/000185868126000063/agmearningsrelease3q2026.htm", "date": "2026-11-03", "tier": "VRF", "used_for": "Peer fee related earnings"},
 {"id": "S11", "title": "Faraday evidence pack: Goldman Sachs, distinct headlines per month, tier-weighted", "url": "faraday:evidence-pack/f69fb214-cdcf-47a9-8899-5ce0d58b3026", "date": "2026-12-05", "tier": "VRF", "used_for": "Weighted signal velocity"},
 {"id": "S12", "title": "W.Media: Apollo and Goldman Sachs announce pricing of US$ 44 billion SpaceX GPU financing", "url": "https://w.media/apollo-and-goldman-sachs-announce-pricing-of-us-44-billion-spacex-gpu-financing/", "date": "2026-11-23", "tier": "SRC", "used_for": "SpaceX notes priced"},
 {"id": "S13", "title": "Converge Digest: SpaceX secures $40 billion financing for NVIDIA Vera Rubin", "url": "https://convergedigest.com/spacex-40-billion-gpu-financing-nvidia-vera-rubin/", "date": "2026-10-26", "tier": "SRC", "used_for": "SpaceX lease terms, Goldman as structuring agent, anchor commitments"},
 {"id": "S14", "title": "DCD: Apollo and Goldman Sachs lead $44bn SpaceX GPU financing deal", "url": "https://www.datacenterdynamics.com/en/news/apollo-and-goldman-sachs-lead-44bn-spacex-gpu-financing-deal/", "date": "2026-11-23", "tier": "SRC", "used_for": "Use of proceeds (cross-check)"},
 {"id": "S15", "title": "Dataconomy: Goldman Sachs raises 2027 AI project finance forecast to $545 billion", "url": "https://dataconomy.com/2026/11/18/goldman-sachs-raises-2027-ai-project-finance-forecast-to", "date": "2026-11-18", "tier": "SRC", "used_for": "Goldman credit research forecast and hyperscaler capex estimate"},
 {"id": "S16", "title": "Coinpaper: Goldman Sachs CEO sees $10 trillion AI data center boom despite growing debt and financing risks", "url": "https://coinpaper.com/38577/goldman-sachs-ceo-sees-10-trillion-ai-data-center-boom-despite-growing-debt-and-financing-risks", "date": "2026-11-09", "tier": "SRC", "used_for": "Chief executive's forecast and warning"},
 {"id": "S17", "title": "Sulat: Goldman Sachs's Powering the AI Era report", "url": "https://news.sulat.com/2026/12/02/goldman-powering-ai-era-report/", "date": "2026-12-02", "tier": "SRC", "used_for": "Investment banking report on power as the constraint"},
 {"id": "S18", "title": "Crypto Briefing: Goldman Sachs reports 12 GW jump in US data center power capacity", "url": "https://cryptobriefing.com/goldman-sachs-us-data-center-power-capacity", "date": "2026-11-29", "tier": "SRC", "used_for": "US data center power capacity research"},
 {"id": "S19", "title": "FourWeekMBA: Goldman says AI needs $5T and 160% more data-centre power", "url": "https://fourweekmba.com/ai-goldman-ai-needs-5t-and-160-more-data-centre-power/", "date": "2026-12-01", "tier": "SRC", "used_for": "Investment banking report funding and power projections"},
 {"id": "S20", "title": "Bloomberg: AI data center boom set for upheaval after US election rout", "url": "https://www.bloomberg.com/news/articles/2026-11-04/ai-data-center-boom-is-set-for-upheaval-after-us-election-rout", "date": "2026-11-04", "tier": "SRC", "used_for": "Goldman warning on state moratoria"},
 {"id": "S21", "title": "BigGo Finance: Goldman Sachs says AI infrastructure needs $5 trillion by 2030", "url": "https://finance.biggo.com/news/5ad7a65d-ca0a-467d-b980-6224b0c64adc", "date": "2026-10-21", "tier": "SRC", "used_for": "Goldman research on power demand growth"},
 {"id": "S22", "title": "ValueAdd VC: AI capex 2026, hyperscalers guide to about $730B after Q3 earnings", "url": "https://valueaddvc.com/blog/big-tech-ai-capex-in-2025-microsoft-google-meta-amazon-and-the-spending-race", "date": "2026-11-15", "tier": "SRC", "used_for": "PIMCO estimate of AI capex share of hyperscaler operating cash flow"},
]

spec = {
 "company_uid": "cmp_a2e4726b7457ff85",
 "title": "Goldman Sachs: arranging the AI build's money, and lending against it",
 "subtitle": "Goldman structured SpaceX's GPU lease and forecasts $545 billion of AI project finance for 2027, while its fastest-growing revenue lines are financing businesses that use its own balance sheet.",
 "punchline": "Goldman's AI exposure is a toll on other people's capital plus a growing balance-sheet bet: financing revenue is rising fastest, so a repricing of AI credit would reach its earnings before any data center sits empty.",
 "tier": "standard",
 "as_of": "2026-12-05",
 "byline": "Faraday Intelligence",
 "thesis": "Goldman Sachs earns from the AI build as an arranger and financier rather than an owner: it was sole structuring agent on SpaceX's roughly $40 billion GPU lease and priced $44 billion of notes with Apollo, while its own capital spending ran under 3% of net revenues. Nine-month net revenues rose 25%, led by financing businesses that consume balance sheet. The open question is whether AI credit is priced for its risk.",
 "logo": None,
 "tiles": [
  {"value": "$44 billion", "label": "Senior and subordinated notes Apollo and Goldman priced to finance GPUs for SpaceX, described as the largest GPU financing to date", "cites": ["S12"]},
  {"value": "53.0%", "label": "Incremental pre-tax margin, first nine months of 2026 against 2025 (derived; 46.1% in the third quarter)", "cites": ["S1"]},
  {"value": "96%", "label": "Growth in Equities financing net revenues, third quarter of 2026 against a year earlier, driven by prime and portfolio financing", "cites": ["S1"]},
  {"value": "2.83%", "label": "Goldman's own capital spending as a share of net revenues, first nine months of 2026 (derived)", "cites": ["S1", "S5"]},
 ],
 "sections": sections,
 "figures": figures,
 "take": take,
 "unit_economics": unit_economics,
 "change_view": change_view,
 "watch": watch,
 "sources": sources,
 "derived": derived,
 "change_log": "v1, 2026-12-05: spec written from BL4 evidence pack f69fb214-cdcf-47a9-8899-5ce0d58b3026 and SEC EDGAR primary documents fetched the same day.",
}
json.dump(spec, open(f"{d}/spec.json", "w"), ensure_ascii=False, indent=1)
print("derived", len(derived))
