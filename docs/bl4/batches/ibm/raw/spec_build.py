import json, re, sys
d = sys.argv[1]
ev = json.load(open(f"{d}/evidence.json"))
vel = json.load(open(f"{d}/raw/velocity.json"))["rows"]

P = lambda text, *cites: {"text": text, "cites": list(cites)}

thesis = ("IBM sells the enterprise side of the AI build-out, not its capacity: mainframes, Power servers, storage, "
  "Red Hat software and consulting that companies run beside their AI clusters. In the third quarter of 2026 its "
  "Infrastructure revenue grew 4.2% while Dell's infrastructure group grew 198%, and IBM's chief executive blamed a "
  "second-quarter miss on clients diverting capital spending to AI servers, storage and memory. The model still "
  "converts: net capital spending is 2.4% of revenue and nine-month free cash flow reached $7.8 billion.")

punchline = ("Treat IBM as the cash-rich enterprise layer of AI, not a capacity supplier: its hardware sells against the GPU "
  "wave rather than with it, while software margins and nearly $8 billion of nine-month free cash flow fund the bets.")

tiles = [
  {"value": "$69 billion", "label": "Remaining performance obligations at 30 September 2026, approximately; about 70% expected within two years", "cites": ["S5"]},
  {"value": "4.2%", "label": "Infrastructure revenue growth in the third quarter of 2026 (4.9% at constant currency), after a 7.4% fall in the second", "cites": ["S1", "S2"]},
  {"value": "48.0%", "label": "Infrastructure incremental segment profit margin, third quarter of 2026 against 2025 (derived: $71 million on $148 million)", "cites": ["S1"]},
  {"value": "2.4%", "label": "Net capital expenditure as a share of revenue, first nine months of 2026 (derived: $1,200 million over $50,182 million)", "cites": ["S1"]},
]

sections = [
 {"heading": "The demand evidence",
  "kicker": "IBM's contracted book is about a tenth the size of the AI cloud builders' and is spread across software, consulting and mainframe renewals, not capacity contracts; in the second quarter its own clients moved hardware budgets to AI servers.",
  "paragraphs": [
   P("IBM's broadest demand measure is its remaining performance obligation, approximately $69 billion at the end of September 2026. "
     "Approximately 70 percent of it is expected to turn into revenue within two years and approximately 27 percent in the three to five years after. "
     "The figure excludes contracts in which the customer is not committed, such as certain as-a-service, governmental and term software license offerings, so it understates the run-rate business. "
     "Even so, the scale gap with the AI cloud builders is stark: Oracle reported remaining performance obligations of $664 billion and Microsoft a commercial figure of $677 billion, about 9.6 times and 9.8 times IBM's (derived).",
     "S5", "S10", "S11"),
   P("Consulting, the most direct read on enterprise project demand, softened in the third quarter. Signings were $5,030 million against $5,223 million a year earlier, "
     "down 3.7 percent as reported and 2.0 percent at constant currency, although nine-month signings of $15,418 million were up 3.1 percent. "
     "The trailing twelve-month book-to-bill ratio was approximately 1.04 and backlog stood at $30.2 billion. IBM points to client investment in cybersecurity and data transformation, not to AI capacity.",
     "S5"),
   P("Hardware demand is concentrated in two places. In the second quarter Power and Storage grew at a record pace and built an order backlog of nearly $500 million. "
     "The mainframe is in the second year of its cycle: IBM calls the z17 its strongest program on record, and its chief financial officer told analysts that program-to-date performance remains ahead of the prior generation, up over $1 billion. "
     "At the end of 2025 IBM put its generative AI book of business at more than $12.5 billion. None of these is a take-or-pay commitment: they are bookings and backlog measures, and no minimum purchase is published.",
     "S2", "S5", "S13", "S4"),
   P("The clearest demand signal is what IBM's clients did instead. Chief executive Arvind Krishna said that in the last few weeks of June clients shifted their quarterly capital spending toward servers, storage and memory purchases to secure supply-constrained infrastructure ahead of expected price increases, and that IBM did not anticipate the magnitude of the reprioritization. "
     "The money went to AI hardware vendors: Dell booked $60.2 billion of AI orders in its third fiscal quarter and ended it with a $132.3 billion AI backlog, about 1.92 times IBM's entire remaining performance obligation (derived).",
     "S13", "S6", "S5"),
  ]},
 {"heading": "The numbers",
  "kicker": "Third-quarter revenue grew 5% to $17.1 billion; Software supplied nearly all of the profit growth while Infrastructure swung with the mainframe cycle.",
  "paragraphs": [
   P("Third-quarter revenue was $17.1 billion, up 5 percent and up 6 percent at constant currency. Software revenue was $7.8 billion, up 8 percent; Consulting was $5.3 billion and flat; Infrastructure was $3.7 billion, up 4 percent. "
     "Net income rose 26% to $2.2 billion, but most of that came from a lower effective tax rate, 11.9% against 28.2%. Pre-tax income rose only 3% to $2.5 billion, because research and development spending climbed to $2,378 million from $2,082 million.",
     "S1"),
   P("Over seven quarters the pattern is steady growth with a seasonal fourth-quarter peak. Revenue was $16,977 million in the second quarter of 2025, $19,686 million in the fourth quarter, $15,917 million in the first quarter of 2026 and $17,162 million in the second. "
     "Fourth-quarter 2025 net income of $5,600 million was flattered by a tax benefit from the resolution of certain tax audit matters. Full-year 2025 revenue was $67.5 billion, up 8 percent, with free cash flow of $14.7 billion.",
     "S2", "S3", "S4"),
   P("Infrastructure is the volatile line, and the mainframe drives it. Its revenue was $5,132 million in the fourth quarter of 2025, up 21 percent, with IBM Z up 67 percent; $3,326 million in the first quarter of 2026, with IBM Z up 51 percent; "
     "$3,835 million in the second quarter, down 7 percent, with IBM Z down 42 percent; and $3,707 million in the third, up 4 percent, with IBM Z down 20 percent. Its segment profit margin moved from 31.2% to 15.8%, 21.8% and 19.3% across those quarters. "
     "Underneath, Distributed Infrastructure, IBM's Power and Storage business, accelerated from up 3 percent to up 17 percent, 37 percent and 31 percent.",
     "S1", "S2", "S3", "S4"),
   P("Software is the profit engine. Its third-quarter revenue rose to $7,804 million from $7,209 million and its segment profit to $2,734 million from $2,374 million, a margin of 35.0% against 32.9%. Red Hat grew 11 percent and Data 19 percent. "
     "Software produced $360 million of the $383 million rise in total segment profit, or 94.0% (derived); Infrastructure added $71 million, while Consulting and Financing both fell.",
     "S1"),
  ]},
 {"heading": "Unit economics: a 48% incremental margin, almost no plant",
  "kicker": "Each extra dollar of Infrastructure revenue earns about 48 cents of segment profit and IBM spends only 2.4% of revenue on capital; its large outlay is acquisitions, and those return far less so far.",
  "paragraphs": [
   P("The increment is very profitable. Infrastructure segment profit rose $71 million on $148 million of extra third-quarter revenue, an incremental margin of 48.0% (derived), and by $217 million on $282 million over nine months, 77.0% (derived). "
     "Software's third-quarter incremental margin was 60.5% (derived). The leverage cuts both ways: in the second quarter Infrastructure revenue fell $307 million and segment profit $130 million, a decremental margin of 42.3% (derived). "
     "Across the four segments, nine-month segment profit rose $1,049 million on $2,236 million of extra segment revenue, 46.9% (derived).",
     "S1", "S2"),
   P("Capital intensity is low because IBM does not build data centers. Net capital expenditure was $1,200 million in the first nine months of 2026 on revenue of $50,182 million, 2.4% (derived), against 2.23% a year earlier (derived), and 2.4% for full-year 2025 (derived). "
     "Payments for property, plant and equipment were $793 million against depreciation of $1,638 million, 0.48 times (derived), so IBM spends less on plant than it depreciates. "
     "The contrast with a capacity builder is total: Oracle's free cash flow was negative $5 billion in a single quarter as it added 850MW of datacenter capacity.",
     "S1", "S4", "S10"),
   P("The return question sits in acquisitions, not plant. IBM invested $11,364 million in acquisitions in the first nine months, led by Confluent at a total purchase price of $11,602 million, of which $7,247 million was goodwill. "
     "Nine-month segment profit rose $1,049 million against $1,200 million of net capital expenditure plus those acquisitions, a pre-tax incremental return of about 8.3% (estimate; same-period basis, segment profit before tax, with Confluent owned for only part of the period). "
     "On capital expenditure alone the figure is about 87.4% (estimate). Debt, including IBM Financing debt, totaled $63.8 billion, up $2.6 billion year to date. No cost of capital appears in the sources, so this briefing makes no accretion claim.",
     "S1", "S5"),
   P("Customers pre-fund a large part of the book. Deferred income was $15,164 million current and $4,318 million noncurrent at the end of September, $19,482 million in all (derived), about 3.2 times net property, plant and equipment of $6,043 million (derived). "
     "Cash conversion follows: free cash flow was $7,787 million in nine months, 15.5% of revenue (derived), and net cash from operating activities excluding IBM Financing receivables was $8,986 million, about 7.5 times net capital expenditure (derived).",
     "S1"),
  ]},
 {"heading": "Capacity and the value chain",
  "kicker": "IBM plays inside the enterprise data hall, with mainframes, Power servers, storage and the software that spans clouds, but not in the GPU racks, shells or power train where AI capital is going.",
  "paragraphs": [
   P("IBM's data center presence is the client's own hall. The z17 mainframe and LinuxONE carry encrypted, high-throughput workloads, and in July IBM introduced a smaller LinuxONE system that lets clients address data center space and costs constraints. "
     "Storage and Power, inside Distributed Infrastructure, grew 31 percent in the third quarter; IBM says that growth reflects clients modernizing their environments, addressing data growth and supporting AI at scale.",
     "S1", "S5"),
   P("IBM owns little of the physical build. Net property, plant and equipment was $6,043 million at the end of September against goodwill of $74,916 million, about 12.4 times as much goodwill as plant (derived): the balance sheet is acquired software and services, not capacity. "
     "Its capacity-like bet is quantum, not AI racks: IBM will invest more than $10 billion in quantum over the next five years, signed a letter of intent with the U.S. Department of Commerce for Anderon, a quantum wafer foundry, and targets the first large-scale fault-tolerant quantum computer by 2029.",
     "S1", "S2"),
   P("The mainframe is IBM's claim to a role in AI infrastructure. Its chief financial officer says the mainframe runs 70 percent of the industry's transaction volumes by value, and Krishna argues that concern over data leaking into public models is driving a boom in on-premise AI infrastructure from which IBM will benefit in its mainframe with its Spyre cards as time goes on. "
     "That is a sovereignty argument, and it is forward-looking: in the third quarter IBM Z revenue was still down 20 percent.",
     "S13", "S1"),
  ]},
 {"heading": "The wallet: what each layer earns",
  "kicker": "",
  "paragraphs": [
   P("IBM's profit pool is software-heavy. Over the four quarters to September 2026, Software earned $10,738 million of segment profit, 63.4% of the $16,929 million earned by the three main segments (derived); Infrastructure earned $3,675 million, 21.7% (derived). "
     "The AI hardware layer is now far larger in one quarter: Dell's infrastructure group earned operating income of $7.1 billion in its third fiscal quarter, about 1.93 times IBM Infrastructure's four-quarter segment profit (derived), and HPE's Cloud & AI segment had revenue of $9.0 billion at a 17.0% operating profit margin.",
     "S1", "S2", "S3", "S4", "S6", "S7"),
   P("Several cells stay empty. IBM does not disclose revenue for Distributed Infrastructure in dollars, nor Storage or Power separately, so its share of the AI storage wallet cannot be sized, and no source gives revenue per megawatt, per rack or per AI deployment. "
     "What the sources do show is the direction of the AI capital shift: clients moved budget toward servers, storage and memory, and IBM's growing Storage line is the part of its hardware business positioned to catch it.",
     "S5", "S13"),
  ]},
 {"heading": "Against the peer set",
  "kicker": "",
  "paragraphs": [
   P("Grouped by layer, IBM is the slowest grower in both. In hybrid-cloud software and services, IBM Software grew 8.7% and Consulting 1.8% at constant currency, against 30% for Oracle's total revenue and 31% at constant currency for Microsoft Cloud. "
     "In data center infrastructure hardware, IBM Infrastructure grew 4.9% at constant currency against 198% for Dell's infrastructure group, 25.4% for HPE's Cloud & AI segment, 35% for NetApp and 51% for Everpure. "
     "The storage specialists are the closest substitutes for IBM Storage: NetApp's all-flash revenue grew 45% and Everpure secured a design win with a second top-five hyperscaler. Fiscal periods and segment definitions differ, so the comparison is directional, not like for like.",
     "S1", "S6", "S7", "S8", "S9", "S10", "S11"),
  ]},
 {"heading": "Market dynamics",
  "kicker": "Coverage of IBM rose almost sevenfold from January to its October peak, but share-price commentary made up under 5% of the total weight: operating news and broad positioning stories, not market chatter, drove it.",
  "paragraphs": [
   P("Faraday's weighted signal measures tier-weighted coverage of IBM each month. It rose from 13.25 in January to 90.65 in October, about 6.8 times (derived), before easing to 49.25 in November. "
     "The first step-up came in July, at 67.30, the month of the second-quarter shortfall; October carried the third-quarter results. Over January to November, operating news supplied 56.5% of the weight (derived) and market commentary only 4.6% (derived), peaking at 12.7% of July's weight (derived).",
     "S12"),
   P("The mix changed in the autumn. Headlines that the theme rules did not class as operating or market news took 61.9% of September's weight and 58.9% of October's (derived), as IBM's AI and sovereignty positioning drew wider comment. "
     "Most of the coverage is secondary: 566 of the 673 distinct headlines came from named trade or business publishers and 79 from issuer releases, filings or wires. The sources here carry no share-price data, so this briefing does not compare the coverage with the market's valuation.",
     "S12"),
  ]},
]

take = {
 "position": "We think IBM is a capital-light beneficiary of enterprise AI rather than a participant in the AI capacity build: value it on software growth and cash conversion, and treat hardware upside from sovereign, on-premise AI as an option not yet visible in Infrastructure revenue.",
 "basis": "Third-quarter 2026 Infrastructure revenue up 4.2% against 198% for Dell's infrastructure group; Software segment margin of 35.0%; nine-month net capital expenditure of $1,200 million and free cash flow of $7,787 million; remaining performance obligations of approximately $69 billion. This is market intelligence, not investment advice.",
 "confidence": "moderate",
 "personas": [
  {"persona": "hyperscale_procurement", "implication": "IBM is not a capacity supplier: it owns no hyperscale halls and spent $1,200 million net on capital in nine months. Use it where workloads must stay on premises, such as mainframe-attached inference with Spyre cards or Storage and Power, whose order backlog reached nearly $500 million, and price its storage against specialists that are winning AI volume.", "cites": ["S1", "S2", "S13"]},
  {"persona": "institutional_investors", "implication": "Read IBM as a software and cash story with a hardware cycle attached. Software earned a 35.0% segment margin and supplied 94.0% of the third-quarter rise in segment profit, and free cash flow was $7,787 million over nine months. The risk is acquired growth, returning about 8.3% pre-tax on capital plus acquisitions (estimate), against debt of $63.8 billion.", "cites": ["S1", "S5"]},
  {"persona": "competing_vendors", "implication": "Server and storage rivals are taking the AI hardware wallet IBM is missing: Dell's infrastructure group grew 198% and NetApp's all-flash revenue 45%, against 4.9% at constant currency for IBM Infrastructure. Expect IBM to compete on sovereignty, security and mainframe-attached AI rather than GPU rack volume, and to pull Red Hat and Confluent software into hardware deals.", "cites": ["S1", "S6", "S8", "S13"]},
 ]}

unit_economics = {
 "metrics": [
  {"key": "incremental_margin", "label": "Infrastructure incremental segment profit margin, Q3 2026 against Q3 2025", "value": "48.0%", "kind": "derived", "formula": "(715 - 644) / (3,707 - 3,559)", "cites": ["S1"]},
  {"key": "incremental_margin", "label": "Infrastructure incremental segment profit margin, first nine months of 2026 against 2025", "value": "77.0%", "kind": "derived", "formula": "(2,074 - 1,857) / (10,868 - 10,586)", "cites": ["S1"]},
  {"key": "incremental_margin", "label": "Software incremental segment profit margin, Q3 2026 against Q3 2025", "value": "60.5%", "kind": "derived", "formula": "(2,734 - 2,374) / (7,804 - 7,209)", "cites": ["S1"]},
  {"key": "incremental_margin", "label": "Infrastructure decremental margin, Q2 2026 against Q2 2025", "value": "42.3%", "kind": "derived", "formula": "(965 - 835) / (4,142 - 3,835)", "cites": ["S2"]},
  {"key": "capex_to_sales", "label": "Net capital expenditure to revenue, first nine months of 2026", "value": "2.4%", "kind": "derived", "formula": "1,200 / 50,182; it was 2.23% in the same period of 2025", "cites": ["S1"]},
  {"key": "capex_to_sales", "label": "Net capital expenditure to revenue, Q3 2026", "value": "2.67%", "kind": "derived", "formula": "457 / 17,103", "cites": ["S1"]},
  {"key": "other", "label": "Payments for property, plant and equipment over depreciation, first nine months of 2026", "value": "0.48 times", "kind": "derived", "formula": "793 / 1,638", "cites": ["S1"]},
  {"key": "incremental_roic", "label": "Incremental pre-tax return on net capital expenditure plus acquisitions, first nine months of 2026", "value": "~8.3%", "kind": "estimate", "formula": "nine-month rise in total segment profit, (7,335 + 1,858 + 2,074 + 334) - (6,517 + 1,807 + 1,857 + 371), over 1,200 + 11,364; same-period basis, before tax, Confluent owned for part of the period", "cites": ["S1"]},
  {"key": "incremental_roic", "label": "The same, on net capital expenditure alone", "value": "~87.4%", "kind": "estimate", "formula": "1,049 / 1,200; shows that organic growth needs little plant", "cites": ["S1"]},
  {"key": "customer_funding", "label": "Deferred income (customer prepayments), current plus noncurrent, 30 September 2026", "value": "$19,482 million", "kind": "derived", "formula": "15,164 + 4,318", "cites": ["S1"]},
  {"key": "customer_funding", "label": "Deferred income over net property, plant and equipment", "value": "3.2 times", "kind": "derived", "formula": "19,482 / 6,043", "cites": ["S1"]},
  {"key": "other", "label": "Free cash flow margin, first nine months of 2026", "value": "15.5%", "kind": "derived", "formula": "7,787 / 50,182", "cites": ["S1"]},
 ],
 "absorption": [
  {"scenario": "Infrastructure revenue -10% against Q3 2026, profit falls at the Q2 2026 decremental margin", "sales": "$3,336.3 million", "net_income": "$558.0 million", "margin": "16.7% (est.)", "kind": "estimate"},
  {"scenario": "Infrastructure revenue -10% against Q3 2026, costs held fixed", "sales": "$3,336.3 million", "net_income": "$344.3 million", "margin": "10.3% (est.)", "kind": "estimate"},
  {"scenario": "Infrastructure revenue +10% against Q3 2026, profit rises at the Q3 incremental margin", "sales": "$4,077.7 million", "net_income": "$892.8 million", "margin": "21.9% (est.)", "kind": "estimate"},
 ],
 "verdict": "On the evidence IBM's organic growth is value-accretive almost by construction: it needs little plant, earns a 48.0% incremental Infrastructure margin and 60.5% in Software, and turns 15.5% of revenue into free cash flow. The open question is acquired growth: nine-month segment profit rose about 8.3% (estimate) on net capital expenditure plus acquisitions. No cost of capital appears in the sources, so this briefing makes no accretion claim. The proof would be Software growth holding near 8% with Confluent integrated, while Infrastructure margins hold through the mainframe trough.",
 "cites": ["S1", "S2", "S5"],
}

change_view = [
 {"title": "The mainframe trough runs deeper", "text": "IBM Z fell 42 percent in the second quarter and 20 percent in the third, and the fourth quarter laps a 67 percent rise. If Infrastructure revenue fell 10% from the third-quarter level and segment profit fell at the second quarter's 42.3% decremental margin, quarterly segment profit would drop from $715 million to about $558.0 million (estimate), a 16.7% margin."},
 {"title": "AI capex keeps crowding out enterprise hardware", "text": "If clients keep diverting hardware budgets to GPU servers, storage and memory, as they did in late June, Distributed Infrastructure's 31 percent growth would stall. With costs held fixed, a 10% revenue fall would leave Infrastructure segment profit at about $344.3 million, a 10.3% margin (estimate), and the sovereignty case for on-premise AI would remain a talking point."},
 {"title": "Acquired growth fails to earn its keep", "text": "Confluent cost $11,602 million, mostly goodwill, and nine-month segment profit rose only about 8.3% (estimate) on capital spending plus acquisitions. If Software growth slowed from 8 percent while debt of $63.8 billion stayed elevated, the capital-light story would rest on a balance sheet carrying $74,916 million of goodwill."},
]

watch = [
 {"when": "End of fiscal 2026", "date": "2026-12-31", "estimated": False, "trigger": "Whether full-year free cash flow rises by more than $1 billion year over year and constant currency revenue growth lands in the four-to-five percent range IBM guided.", "cites": ["S1"]},
 {"when": "Late January 2027, fourth-quarter 2026 results", "date": "2027-01-27", "estimated": True, "trigger": "Whether Infrastructure revenue holds against the $5,132 million of the fourth quarter of 2025, when IBM Z grew 67 percent, the hardest comparison of the mainframe cycle; and what 2027 guidance implies for Software growth.", "cites": ["S4"]},
 {"when": "Late April 2027, first-quarter 2027 results", "date": "2027-04-21", "estimated": True, "trigger": "Whether Distributed Infrastructure, up 31 percent in the third quarter of 2026, keeps growing double digits and whether Consulting signings recover from the 3.7 percent decline.", "cites": ["S1", "S5"]},
 {"when": "2029, quantum milestone", "date": "2029-12-31", "estimated": True, "trigger": "Delivery of the first large-scale fault-tolerant quantum computer IBM has promised by 2029, the test of its more than $10 billion five-year quantum investment.", "cites": ["S2"]},
]

V = lambda x: x["weighted"]
sv_rows = []
for x in vel:
    r = {"month": x["month"], "raw": x["raw"], "weighted": x["weighted"], "by_theme": {"operating": x["operating"], "market": x["market"], "other": x["other"]}}
    if x["month"] == "2026-07": r["event"] = "Second-quarter results and revenue shortfall"
    if x["month"] == "2026-10": r["event"] = "Third-quarter results"
    sv_rows.append(r)

figures = [
 {"type": "agreements_timeline", "title": "Acquisitions, investment commitments and financing, 2026",
  "caption": "Each row starts in the quarter or month IBM disclosed it. Values are as disclosed; none is a customer purchase commitment.",
  "cites": ["S1", "S2", "S5"],
  "rows": [
   {"who": "Confluent acquisition", "date": "2026-Q1", "value": "$11,602 million total purchase price", "note": "Goodwill of $7,247 million; completed in the first quarter", "start": None, "end": None, "kind": "capex"},
   {"who": "Anderon quantum wafer foundry, letter of intent with the U.S. Department of Commerce", "date": "2026-05", "value": "Part of more than $10 billion in quantum over five years", "note": "Letter of intent; no binding amount disclosed", "start": None, "end": None, "kind": "capex"},
   {"who": "Power and Storage order backlog", "date": "2026-Q2", "value": "Nearly $500 million", "note": "Built up as Power and Storage grew at a record pace", "start": None, "end": None, "kind": "contract"},
   {"who": "Other acquisitions", "date": "2026-Q3", "value": "$998 million total purchase price", "note": "Allocated as of 30 September 2026", "start": None, "end": None, "kind": "capex"},
   {"who": "New debt, first nine months", "date": "2026-Q3", "value": "$9,415 million", "note": "Total debt $63.8 billion, up $2.6 billion year to date", "start": None, "end": None, "kind": "contract"},
  ]},
 {"type": "financials", "title": "IBM revenue and net income, by quarter",
  "caption": "$ millions, GAAP, as reported in each quarter's results release. Fourth-quarter 2025 net income includes a benefit from the resolution of certain tax audit matters.",
  "labels": {"series": {"sales": "Revenue", "net_income": "Net income"}, "margin": "net income margin"},
  "cites": ["S1", "S2", "S3", "S4"],
  "rows": [
   {"period": "Q1 2025", "sales": 14541.0, "net_income": 1055.0},
   {"period": "Q2 2025", "sales": 16977.0, "net_income": 2194.0},
   {"period": "Q3 2025", "sales": 16331.0, "net_income": 1744.0},
   {"period": "Q4 2025", "sales": 19686.0, "net_income": 5600.0},
   {"period": "Q1 2026", "sales": 15917.0, "net_income": 1216.0},
   {"period": "Q2 2026", "sales": 17162.0, "net_income": 2165.0},
   {"period": "Q3 2026", "sales": 17103.0, "net_income": 2190.0},
  ]},
 {"type": "unit_economics_bridge", "title": "From margin to capital: the Infrastructure unit economics bridge",
  "caption": "Left: Infrastructure segment profit margin on the base, on the increment and blended, third quarters. Centre: nine-month net capital expenditure against operating cash flow excluding IBM Financing receivables. Right: Infrastructure segment profit (in the net income column) under three scenarios (estimates).",
  "method": "Segment revenue and segment profit from the third-quarter 2026 release; net capital expenditure and operating cash flow excluding IBM Financing receivables from its free cash flow reconciliation. Absorption moves segment profit at the second-quarter 2026 decremental margin of 42.3%, by the full revenue change with costs held fixed, or at the third-quarter incremental margin of 48.0%.",
  "labels": {"funding": "Operating cash flow excl. financing receivables", "series": {"sales": "Infrastructure revenue", "net_income": "Segment profit"}, "margin": "segment profit margin"},
  "cites": ["S1", "S2"],
  "rows": [
   {"panel": "margin", "label": "Q3 2025, base", "value": "18.1%", "kind": "reported"},
   {"panel": "margin", "label": "Year-over-year increment", "value": "48.0%", "kind": "derived"},
   {"panel": "margin", "label": "Q3 2026, blended", "value": "19.3%", "kind": "reported"},
   {"panel": "capital", "role": "capex", "label": "Net capital expenditure, nine months 2026", "value": "$1,200 million", "kind": "reported"},
   {"panel": "capital", "role": "funding", "label": "Operating cash flow excl. financing receivables, nine months 2026", "value": "$8,986 million", "kind": "reported"},
   {"panel": "absorption", "label": "Q3 2026, actual", "sales": "$3,707 million", "net_income": "$715 million", "margin": "19.3%", "kind": "reported"},
  ]},
 {"type": "where_they_play", "title": "Where IBM plays on a data center campus",
  "caption": "IBM sells systems and software into the enterprise hall; it owns no hyperscale shells or power plant. Software (Red Hat, watsonx, Confluent) and Consulting run across every layer and are not drawn.",
  "cites": ["S1", "S2", "S5", "S13"],
  "rows": [
   {"area": "compute", "role": "plays", "label": "IBM Z and LinuxONE", "note": "z17 cycle; a smaller LinuxONE system for data center space and costs constraints; Spyre cards for on-mainframe AI."},
   {"area": "rack_row", "role": "plays", "label": "Power servers", "note": "Double-digit growth over the first nine months of 2026."},
   {"area": "storage", "role": "plays", "label": "IBM Storage", "note": "Distributed Infrastructure up 31 percent in the third quarter; Power and Storage backlog nearly $500 million in the second."},
   {"area": "building_shell", "role": "adjacent", "label": "Data halls and shells", "note": "Not an IBM business: net property, plant and equipment of $6,043 million."},
   {"area": "power_train", "role": "adjacent", "label": "Power and cooling plant", "note": "Supplied by others; IBM's LinuxONE pitch is fewer racks and less space."},
   {"area": "carrier_longhaul", "role": "adjacent", "label": "Network carriers", "note": "Customers and partners, not an IBM layer."},
  ]},
 {"type": "profit_pool", "title": "Where the profit sits, and what the AI capex shift changes",
  "caption": "Latest reported quarter, USD. IBM rows are segment profit; Dell is segment operating income; Oracle and Microsoft rows are cloud infrastructure revenue, because they do not report its profit. In this briefing the passive layer is hybrid-cloud software and services, active/system is data center infrastructure hardware and compute is AI cloud capacity. IBM's revenue per unit of AI capacity is not sized: no source gives it.",
  "method": "Segment figures from each company's release; Dell's quarter is its third fiscal quarter to 30 October 2026 and Oracle's its first fiscal quarter.",
  "labels": {"layers": {"passive": "Hybrid-cloud software and services", "active_system": "Data center infrastructure hardware", "compute": "AI cloud capacity"}, "shift": "AI capex shift to GPU servers"},
  "cites": ["S1", "S6", "S10", "S11", "S13"],
  "rows": [
   {"layer": "passive", "item": "IBM Software, quarter segment profit", "value": "$2,734 million", "unit": "USD", "kind": "reported", "cpo_effect": "Red Hat and Confluent sell into AI deployments whoever owns the hardware; Software segment profit rose 15.2% year over year"},
   {"layer": "passive", "item": "IBM Consulting, quarter segment profit", "value": "$653 million", "unit": "USD", "kind": "reported", "cpo_effect": ""},
   {"layer": "active_system", "item": "IBM Infrastructure, quarter segment profit", "value": "$715 million", "unit": "USD", "kind": "reported", "cpo_effect": "Clients moved capital spending toward servers, storage and memory in late June; IBM Z fell 42 percent in the second quarter"},
   {"layer": "active_system", "item": "Dell Infrastructure Solutions Group, quarter operating income", "value": "$7.1 billion", "unit": "USD", "kind": "reported", "cpo_effect": "AI-optimized servers revenue of $22.0 billion, up 291%"},
   {"layer": "compute", "item": "Oracle cloud infrastructure, quarter revenue", "value": "$7.4 billion", "unit": "USD", "kind": "reported", "cpo_effect": ""},
   {"layer": "compute", "item": "Microsoft Azure, quarter revenue", "value": "$33,165 million", "unit": "USD", "kind": "reported", "cpo_effect": ""},
   {"layer": "compute", "item": "IBM revenue per unit of AI capacity", "value": "Not sized: IBM does not disclose Storage, Power or AI hardware revenue in dollars", "unit": "USD", "kind": "unsized", "cpo_effect": ""},
  ]},
 {"type": "peers", "title": "Peers by layer",
  "caption": "Latest reported quarter, year-over-year growth in reporting currency. Layers: passive here means hybrid-cloud software and services; active/system means data center infrastructure hardware. Segments and fiscal periods differ, so the comparison is not like for like.",
  "method": "Constant currency growth where given, shown as organic; IBM's three segments use their constant currency rates. HPE is its Cloud & AI segment and Dell its Infrastructure Solutions Group.",
  "labels": {"layers": {"passive": "Hybrid-cloud software and services", "active_system": "Data center infrastructure hardware"}},
  "cites": ["S1", "S6", "S7", "S8", "S9", "S10", "S11"],
  "rows": [
   {"company": "IBM", "segment": "Software", "layer": "passive", "currency": "USD", "growth": 8.7, "growth_basis": "organic", "revenue": "$7,804 million", "note": "Constant currency; 8.2% reported"},
   {"company": "IBM", "segment": "Consulting", "layer": "passive", "currency": "USD", "growth": 1.8, "growth_basis": "organic", "revenue": "$5,335 million", "note": "Constant currency; 0.2% reported"},
   {"company": "Oracle", "segment": "Company", "layer": "passive", "currency": "USD", "growth": 30, "growth_basis": "reported", "revenue": "$19.3 billion", "note": "First fiscal quarter; also 30% at constant currency"},
   {"company": "Microsoft", "segment": "Microsoft Cloud", "layer": "passive", "currency": "USD", "growth": 31, "growth_basis": "organic", "revenue": "$63.9 billion", "note": "Constant currency; 30% reported"},
   {"company": "IBM", "segment": "Infrastructure", "layer": "active_system", "currency": "USD", "growth": 4.9, "growth_basis": "organic", "revenue": "$3,707 million", "note": "Constant currency; 4.2% reported"},
   {"company": "Dell", "segment": "Infrastructure Solutions Group", "layer": "active_system", "currency": "USD", "growth": 198, "growth_basis": "reported", "revenue": "$42.0 billion", "note": "Third fiscal quarter"},
   {"company": "HPE", "segment": "Cloud & AI", "layer": "active_system", "currency": "USD", "growth": 25.4, "growth_basis": "reported", "revenue": "$9.0 billion", "note": "Third fiscal quarter"},
   {"company": "NetApp", "segment": "Company", "layer": "active_system", "currency": "USD", "growth": 35, "growth_basis": "reported", "revenue": "$2,300 million", "note": "Second fiscal quarter"},
   {"company": "Everpure", "segment": "Company", "layer": "active_system", "currency": "USD", "growth": 51, "growth_basis": "reported", "revenue": "$1.5 billion", "note": "Third fiscal quarter; formerly Pure Storage"},
  ]},
 {"type": "signal_velocity", "title": "Signal velocity, weighted",
  "caption": "Tier-weighted operating signal against tier-weighted market commentary, per month, January to November 2026; raw distinct-headline counts and the unclassed remainder in the data table. December is excluded because the window holds only its first days.",
  "method": "Each distinct headline is weighted by source tier: issuer or partner release, SEC filing or newswire 1.0, named trade or business publisher 0.6, social, aggregator or stock-commentary site 0.25. Each is classed by theme from its headline: operating (contracts, capacity, products, results), market commentary (share price, ratings, analysts) or other.",
  "cites": ["S12"],
  "rows": sv_rows},
]

sources = [
 {"id": "S1", "title": "IBM third-quarter 2026 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/51143/000005114326000093/ibm-20261021xex991.htm", "date": "2026-10-21", "tier": "VRF", "used_for": "Third-quarter 2026 results, segment data, balance sheet, cash flows, free cash flow and guidance"},
 {"id": "S2", "title": "IBM second-quarter 2026 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/51143/000005114326000077/ibm-20260722xex991.htm", "date": "2026-07-22", "tier": "VRF", "used_for": "Second-quarter 2026 results, Power and Storage backlog, quantum investment and Anderon"},
 {"id": "S3", "title": "IBM first-quarter 2026 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/51143/000005114326000036/ibm-20260422xex991.htm", "date": "2026-04-22", "tier": "VRF", "used_for": "First-quarter 2026 and 2025 results and segment data"},
 {"id": "S4", "title": "IBM fourth-quarter 2025 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/51143/000005114326000004/ibm-20260128xex991.htm", "date": "2026-01-28", "tier": "VRF", "used_for": "Fourth-quarter and full-year 2025 results, generative AI book of business"},
 {"id": "S5", "title": "IBM quarterly report for the period ended 30 September 2026 (Form 10-Q)", "url": "https://www.sec.gov/Archives/edgar/data/51143/000005114326000095/ibm-20260930.htm", "date": "2026-10-22", "tier": "VRF", "used_for": "Remaining performance obligations, Confluent purchase price, Consulting signings and backlog, Infrastructure detail"},
 {"id": "S6", "title": "Dell Technologies third quarter fiscal 2027 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1571996/000157199626000050/exhibit991earnings8kq3fy27.htm", "date": "2026-11-24", "tier": "VRF", "used_for": "Infrastructure Solutions Group results and AI backlog"},
 {"id": "S7", "title": "HPE fiscal 2026 third quarter results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1645590/000164559026000078/ex-991x922026x8k.htm", "date": "2026-09-02", "tier": "VRF", "used_for": "Cloud & AI segment revenue and margin"},
 {"id": "S8", "title": "NetApp second quarter fiscal 2027 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1002047/000119312526483686/ntap-ex99_1.htm", "date": "2026-12-01", "tier": "VRF", "used_for": "Revenue growth and all-flash revenue"},
 {"id": "S9", "title": "Everpure third quarter fiscal 2027 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1474432/000147443226000110/everpure-ex991q3fy2027xpre.htm", "date": "2026-11-18", "tier": "VRF", "used_for": "Revenue growth and hyperscaler design win"},
 {"id": "S10", "title": "Oracle first quarter fiscal 2027 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1341439/000119312526387905/orcl-ex99_1.htm", "date": "2026-09-10", "tier": "VRF", "used_for": "Revenue growth, cloud infrastructure revenue, remaining performance obligations, free cash flow and capacity added"},
 {"id": "S11", "title": "Microsoft fiscal 2027 first quarter results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/789019/000119312526436122/msft-ex99_1.htm", "date": "2026-10-28", "tier": "VRF", "used_for": "Microsoft Cloud growth, commercial remaining performance obligation and Azure revenue"},
 {"id": "S12", "title": "Faraday evidence pack for IBM, weighted signal computation", "url": "faraday:evidence-pack/3aeda45f-8602-4876-b9bc-3dfa479520ac", "date": "2026-12-03", "tier": "VRF", "used_for": "Weighted signal velocity and headline counts"},
 {"id": "S13", "title": "DatacenterDynamics: IBM infrastructure revenue bounces back after Q2 drop", "url": "https://www.datacenterdynamics.com/en/news/ibm-infrastructure-revenue-bounces-back-after-q2-drop/", "date": "2026-10-22", "tier": "SRC", "used_for": "Executive comments on the z17 program, the second-quarter capex shift, the mainframe and sovereign AI"},
]

def D(value, formula, *inputs):
    return {"value": value, "formula": formula, "inputs": [{"value": v, "source": s} for v, s in inputs]}

m_sum = "0 + 0.25 + 0 + 1.45 + 1.6 + 1.35 + 8.55 + 3.25 + 0.25 + 0.85 + 2.05"
w_sum = "13.25 + 9.45 + 24.05 + 21.3 + 22.25 + 19.9 + 67.3 + 52.95 + 55.25 + 90.65 + 49.25"
o_sum = "7 + 8.6 + 20.65 + 17.4 + 15.6 + 15.3 + 46.5 + 30.05 + 20.8 + 36.4 + 22.2"
def nums(expr, src):
    return [(t, src) for t in sorted(set(re.findall(r"\d+(?:\.\d+)?", expr))) if t != "0"]

SP26 = "(7335 + 1858 + 2074 + 334)"; SP25 = "(6517 + 1807 + 1857 + 371)"
SR26 = "(22617 + 15934 + 10868 + 598)"; SR25 = "(20932 + 15706 + 10586 + 557)"
sp_inputs = [(x, "S1") for x in ["7,335", "1,858", "2,074", "334", "6,517", "1,807", "1,857", "371"]]
sr_inputs = [(x, "S1") for x in ["22,617", "15,934", "10,868", "598", "20,932", "15,706", "10,586", "557"]]
derived = [
 D("48.0%", "(715 - 644) / (3707 - 3559)", ("715", "S1"), ("644", "S1"), ("3,707", "S1"), ("3,559", "S1")),
 D("$71 million", "715 - 644", ("715", "S1"), ("644", "S1")),
 D("$148 million", "3707 - 3559", ("3,707", "S1"), ("3,559", "S1")),
 D("77.0%", "(2074 - 1857) / (10868 - 10586)", ("2,074", "S1"), ("1,857", "S1"), ("10,868", "S1"), ("10,586", "S1")),
 D("$217 million", "2074 - 1857", ("2,074", "S1"), ("1,857", "S1")),
 D("$282 million", "10868 - 10586", ("10,868", "S1"), ("10,586", "S1")),
 D("60.5%", "(2734 - 2374) / (7804 - 7209)", ("2,734", "S1"), ("2,374", "S1"), ("7,804", "S1"), ("7,209", "S1")),
 D("42.3%", "(965 - 835) / (4142 - 3835)", ("965", "S2"), ("835", "S2"), ("4,142", "S2"), ("3,835", "S2")),
 D("$307 million", "4142 - 3835", ("4,142", "S2"), ("3,835", "S2")),
 D("$130 million", "965 - 835", ("965", "S2"), ("835", "S2")),
 D("$1,049 million", f"{SP26} - {SP25}", *sp_inputs),
 D("$2,236 million", f"{SR26} - {SR25}", *sr_inputs),
 D("46.9%", f"({SP26} - {SP25}) / ({SR26} - {SR25})", *(sp_inputs + sr_inputs)),
 D("2.4%", "1200 / 50182", ("1,200", "S1"), ("50,182", "S1")),
 D("2.23%", "1067 / 47849", ("1,067", "S1"), ("47,849", "S1")),
 D("2.4%", "1617 / 67535", ("1,617", "S4"), ("67,535", "S4")),
 D("2.67%", "457 / 17103", ("457", "S1"), ("17,103", "S1")),
 D("0.48 times", "793 / 1638", ("793", "S1"), ("1,638", "S1")),
 D("~8.3%", f"({SP26} - {SP25}) / (1200 + 11364)", *(sp_inputs + [("1,200", "S1"), ("11,364", "S1")])),
 D("~87.4%", f"({SP26} - {SP25}) / 1200", *(sp_inputs + [("1,200", "S1")])),
 D("$19,482 million", "15164 + 4318", ("15,164", "S1"), ("4,318", "S1")),
 D("3.2 times", "(15164 + 4318) / 6043", ("15,164", "S1"), ("4,318", "S1"), ("6,043", "S1")),
 D("15.5%", "7787 / 50182", ("7,787", "S1"), ("50,182", "S1")),
 D("7.5 times", "8986 / 1200", ("8,986", "S1"), ("1,200", "S1")),
 D("12.4 times", "74916 / 6043", ("74,916", "S1"), ("6,043", "S1")),
 D("9.6 times", "664 / 69", ("$664 billion", "S10"), ("$ 69 billion", "S5")),
 D("9.8 times", "677 / 69", ("$677 billion", "S11"), ("$ 69 billion", "S5")),
 D("1.92 times", "132.3 / 69", ("$132.3 billion", "S6"), ("$ 69 billion", "S5")),
 D("$360 million", "2734 - 2374", ("2,734", "S1"), ("2,374", "S1")),
 D("$383 million", "(2734 + 653 + 715 + 108) - (2374 + 686 + 644 + 123)", *[(x, "S1") for x in ["2,734", "653", "715", "108", "2,374", "686", "644", "123"]]),
 D("94.0%", "(2734 - 2374) / ((2734 + 653 + 715 + 108) - (2374 + 686 + 644 + 123))", *[(x, "S1") for x in ["2,734", "653", "715", "108", "2,374", "686", "644", "123"]]),
 D("15.2%", "(2734 - 2374) / 2374", ("2,734", "S1"), ("2,374", "S1")),
 D("$10,738 million", "3403 + 2099 + 2502 + 2734", ("3,403", "S4"), ("2,099", "S3"), ("2,502", "S2"), ("2,734", "S1")),
 D("$3,675 million", "1601 + 524 + 835 + 715", ("1,601", "S4"), ("524", "S3"), ("835", "S2"), ("715", "S1")),
 D("$16,929 million", "(3403 + 2099 + 2502 + 2734) + (1601 + 524 + 835 + 715) + (658 + 558 + 647 + 653)", ("3,403", "S4"), ("2,099", "S3"), ("2,502", "S2"), ("2,734", "S1"), ("1,601", "S4"), ("524", "S3"), ("835", "S2"), ("715", "S1"), ("658", "S4"), ("558", "S3"), ("647", "S2"), ("653", "S1")),
 D("63.4%", "(3403 + 2099 + 2502 + 2734) / 16929", ("3,403", "S4"), ("2,099", "S3"), ("2,502", "S2"), ("2,734", "S1")),
 D("21.7%", "(1601 + 524 + 835 + 715) / 16929", ("1,601", "S4"), ("524", "S3"), ("835", "S2"), ("715", "S1")),
 D("1.93 times", "7.1 / ((1601 + 524 + 835 + 715) / 1000)", ("$7.1 billion", "S6"), ("1,601", "S4"), ("524", "S3"), ("835", "S2"), ("715", "S1")),
 D("6.8 times", "90.65 / 13.25", ("90.65", "S12"), ("13.25", "S12")),
 D("4.6%", f"({m_sum}) / ({w_sum})", *(nums(m_sum, "S12") + nums(w_sum, "S12"))),
 D("56.5%", f"({o_sum}) / ({w_sum})", *(nums(o_sum, "S12") + nums(w_sum, "S12"))),
 D("12.7%", "8.55 / 67.3", ("8.55", "S12"), ("67.3", "S12")),
 D("61.9%", "34.2 / 55.25", ("34.2", "S12"), ("55.25", "S12")),
 D("58.9%", "53.4 / 90.65", ("53.4", "S12"), ("90.65", "S12")),
 D("$3,707 million", "3707", ("3,707", "S1")),
 D("$3,336.3 million", "3707 * 0.9", ("3,707", "S1")),
 D("$558.0 million", "715 - 3707 * 0.1 * (965 - 835) / (4142 - 3835)", ("715", "S1"), ("3,707", "S1"), ("965", "S2"), ("835", "S2"), ("4,142", "S2"), ("3,835", "S2")),
 D("16.7% (est.)", "(715 - 3707 * 0.1 * (965 - 835) / (4142 - 3835)) / (3707 * 0.9)", ("715", "S1"), ("3,707", "S1"), ("965", "S2"), ("835", "S2"), ("4,142", "S2"), ("3,835", "S2")),
 D("$344.3 million", "715 - 3707 * 0.1", ("715", "S1"), ("3,707", "S1")),
 D("10.3% (est.)", "(715 - 3707 * 0.1) / (3707 * 0.9)", ("715", "S1"), ("3,707", "S1")),
 D("$4,077.7 million", "3707 * 1.1", ("3,707", "S1")),
 D("$892.8 million", "715 + 3707 * 0.1 * (715 - 644) / (3707 - 3559)", ("715", "S1"), ("3,707", "S1"), ("644", "S1"), ("3,559", "S1")),
 D("21.9% (est.)", "(715 + 3707 * 0.1 * (715 - 644) / (3707 - 3559)) / (3707 * 1.1)", ("715", "S1"), ("3,707", "S1"), ("644", "S1"), ("3,559", "S1")),
]

spec = {
 "company_uid": "cmp_e757fd4fedc4fe82",
 "title": "IBM: the capital-light side of the AI build-out",
 "subtitle": "Software margins and the mainframe cycle carry the profit while AI server spending passes the Infrastructure segment by; sovereign, on-premise AI is the opening IBM is positioning for.",
 "punchline": punchline, "tier": "standard", "as_of": "2026-12-03", "byline": "Faraday Intelligence",
 "thesis": thesis, "logo": None, "tiles": tiles, "sections": sections, "figures": figures, "take": take,
 "unit_economics": unit_economics, "change_view": change_view, "watch": watch, "sources": sources,
 "derived": derived,
 "change_log": "v1, 2026-12-03: spec written from BL4 evidence pack 3aeda45f-8602-4876-b9bc-3dfa479520ac and SEC EDGAR primary documents fetched the same day.",
}

# Identity entries: the release tables print bare millions, so every "$N million" written in the text is
# restated once against the source that prints N (first match in the source order below).
NUM = re.compile(r"\$\s?(\d{1,3}(?:,\d{3})+|\d+)(\.\d+)?\s?million")
def keys(t):
    out = set()
    for m in re.finditer(r"(?<![A-Za-z0-9_.,])(\d{1,3}(?:,\d{3})+|\d+)(\.\d+)?", t):
        out.add(float(m.group(1).replace(",", "") + (m.group(2) or "")))
    return out
src_keys = {k: keys(v) for k, v in ev.items() if not k.startswith("_")}
have = {x["value"] for x in derived}
texts = json.dumps({k: v for k, v in spec.items() if k not in ("derived", "sources")}, ensure_ascii=False)
for m in NUM.finditer(texts):
    val = f"${m.group(1)}{m.group(2) or ''} million"
    if val in have: continue
    if any(re.search(r'\$\s?' + re.escape(m.group(1) + (m.group(2) or '')) + r'\s?million', v) for k, v in ev.items() if not k.startswith('_')): continue
    n = float(m.group(1).replace(",", "") + (m.group(2) or ""))
    for sid in [f"S{i}" for i in range(1, 14)]:
        if n in src_keys[sid]:
            derived.append(D(val, m.group(1).replace(",", "") + (m.group(2) or ""), (m.group(1) + (m.group(2) or ""), sid)))
            have.add(val)
            break
json.dump(spec, open(f"{d}/spec.json", "w"), ensure_ascii=False, indent=1)
print("derived", len(derived))
