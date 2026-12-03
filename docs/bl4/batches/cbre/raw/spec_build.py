import json, re, sys
d = sys.argv[1]
ev = json.load(open(f"{d}/evidence.json"))
vel = json.load(open(f"{d}/raw/velocity.json"))["rows"]
P = lambda text, *cites: {"text": text, "cites": list(cites)}

thesis = ("CBRE is turning the data center build-out into a services business. Its critical infrastructure revenue rose to $744 million "
  "in the third quarter of 2026 from $414 million a year earlier, and it expects nearly $7.0 billion of infrastructure services revenue in 2027, "
  "Onnec included. Sales of data center land add profit on top, but that profit is lumpy. The question is whether services, not land, carry the earnings.")

punchline = ("CBRE now earns on every phase of a data center campus, from land to maintenance, but part of its 2026 profit growth came from one-off land sales.")

tiles = [
 {"value": "$744 million", "label": "Critical infrastructure revenue in the third quarter of 2026, up from $414 million a year earlier (79.7%, derived)", "cites": ["S5"]},
 {"value": "nearly $7.0 billion", "label": "Infrastructure services revenue CBRE expects in 2027, including Onnec and excluding data center land sales (company estimate)", "cites": ["S6"]},
 {"value": "12.2%", "label": "Building Operations & Experience incremental operating margin on net revenue, third quarter against a year earlier (derived)", "cites": ["S1"]},
 {"value": "$128 million", "label": "Real estate development operating profit in the third quarter, reflecting data center land sales; 12.8% of Core EBITDA (derived)", "cites": ["S1"]},
]

sections = [
 {"heading": "The data center book of business",
  "kicker": "Data center work now runs through all four of CBRE's segments, and the fastest-growing line is the work of keeping the halls running.",
  "paragraphs": [
   P("CBRE describes itself as the world's largest commercial real estate services and investment firm and a premier provider of critical infrastructure services, and the second half of that description is where the growth is. "
     "Critical infrastructure revenue, reported inside the Building Operations & Experience (BOE) segment, was $744 million in the third quarter of 2026 against $414 million a year earlier, an increase of 79.7% (derived). "
     "CBRE put the rise at 80%, driven by continued strong growth in data center services and by Pearce Services, acquired in November 2025. The line grew 71% in the first quarter and 68% in the second, so the pace has held through the year.", "S1", "S2", "S3", "S5"),
   P("The line is still small inside a large company: critical infrastructure was 6.5% of group revenue in the quarter, up from 4.1%, and 10.9% of BOE revenue (derived). "
     "CBRE's wider definition is bigger. It counts infrastructure services across all segments, covering data centers as well as power, telecom and transportation assets, and says that revenue rose 50% to $4.5 billion on a trailing 12-month basis. "
     "Chief executive Bob Sulentic said in April that this work had become a source of significant profits and growth spanning all four business segments.", "S1", "S3", "S5"),
   P("CBRE has also published a forward number. With the Onnec acquisition, it expects its Critical Infrastructure Services business line to generate nearly $4.5 billion of revenue in 2027, and the rest of its services businesses, most notably Project Management and Advisory Services, almost $2.5 billion of infrastructure services revenue, for a total of nearly $7.0 billion. "
     "That is a company estimate, and it excludes revenue from periodic data center land sales in the development business.", "S6"),
   P("The demand behind it is the hyperscale build-out. CBRE's quarterly report says outsized investments in artificial intelligence and data center buildouts have fueled continued strong demand for critical infrastructure services. "
     "From the start of 2026 CBRE moved the data center project work that is integrated with its Data Center Services facilities management business out of Project Management and into BOE, so integrated data center project work now reports alongside the facilities management business that maintains the sites. "
     "In April it agreed with Meta to recruit and train thousands of fiber technicians for Meta's data center construction sites through a program called LevelUp.", "S5", "S7"),
  ]},
 {"heading": "The numbers",
  "kicker": "Group profit is growing about twice as fast as revenue, with help from land sales that do not recur on a schedule.",
  "paragraphs": [
   P("In the third quarter of 2026 CBRE's revenue rose 12.7% to $11,517 million and Core EBITDA rose 28.5% to $1,001 million. GAAP net income was $443 million, up 22.0%, and core earnings per share rose 28% to $2.05. "
     "Free cash flow was $1.8 billion over the 12 months to September, net leverage was 1.36x core EBITDA, liquidity was $5.0 billion, and CBRE had repurchased nearly $1.2 billion of shares in the year to date.", "S1"),
   P("BOE is now the largest segment. Its revenue rose 17.4% to $6,856 million, of which $3,641 million were pass-through costs, and segment operating profit rose 20.8% to $349 million, with facilities management revenue up 13%. "
     "Project Management grew more slowly: revenue rose 2.9% to $2,035 million and segment operating profit 9.5% to $162 million. Program management and cost consulting for infrastructure assets drove growth, a slowdown in corporate capital spending on real estate held it back, and a one-time cost in Asia Pacific lowered profit growth by six percentage points. "
     "Advisory revenue rose 11.0% to $2,441 million, with segment operating profit of $467 million.", "S1"),
   P("Land is the volatile part. Real estate development earned operating profit of $179 million in the fourth quarter of 2025, driven by the monetization of data center sites in the U.S., then $145 million in the first quarter of 2026, when profits from the data center land program arrived earlier than anticipated, $9 million in the second and $128 million in the third, reflecting strong data center land sale activity. "
     "That is $282 million in the first nine months of 2026 (derived). The Real Estate Investments segment's operating profit was $166 million in the third quarter against $73 million a year earlier, and the development portfolio stood at $29.6 billion, or $20.2 billion excluding fee development.", "S1", "S2", "S3", "S4"),
   P("Management has raised its outlook each quarter. In February CBRE guided to 2026 core earnings per share of $7.30 to $7.60; it raised the range to $7.60 to $7.80 in April and to $7.80 to $7.90 in July, which it said reflected 23% growth at the midpoint. "
     "Reported earnings were noisier: second-quarter GAAP net income was reduced by $168 million for an increased fire-safety remediation reserve in the U.K. development business.", "S2", "S3", "S4"),
  ]},
 {"heading": "Unit economics: thin on gross revenue, healthy on the increment",
  "kicker": "Measured on the revenue CBRE keeps rather than the costs it passes through, the services build earns a respectable margin on very little capital.",
  "paragraphs": [
   P("Pass-through costs flatter BOE's revenue and depress its reported margin. They are subcontracted third-party costs that clients reimburse, and they made up 53.1% of BOE revenue in the third quarter (derived). "
     "Stripping them out, BOE's net revenue was $3,215 million against $2,724 million a year earlier (derived), and its operating margin on that base rose to 10.9% from 10.6% (derived). "
     "The increment is what matters: segment operating profit rose $60 million on $491 million of added net revenue, an incremental margin of 12.2% (derived), against 5.9% measured on gross revenue.", "S1"),
   P("For the group the same arithmetic gives an incremental Core EBITDA margin of 27.2% on net revenue and 17.1% on gross revenue (derived). That figure includes the land gains discussed above, so it overstates the services business. "
     "Core EBITDA was 8.7% of revenue in the quarter (derived); without the $128 million of development operating profit, about 12.8% of Core EBITDA (derived), the margin would have been about 7.6% (estimate).", "S1"),
   P("The capital need is small. Capital expenditure was $321 million in the first nine months of 2026, 0.96% of revenue (derived). Adding the $432 million spent acquiring and developing real estate takes it to 2.26% (derived), and CBRE received $436 million from disposing of real estate in the same period. "
     "Real estate under development on the balance sheet rose to $1,048 million from $646 million at the end of 2025, so the land program does tie up more capital as it grows.", "S1"),
   P("Acquisitions are where the capital goes. Total consideration for Pearce was $1,186 million, which includes a deferred payment of $115 million and the fair value of an earnout of up to $115 million tied to performance through calendar 2027. "
     "Onnec costs £460 million initially plus an earnout of up to £300 million, and CBRE expects it to earn more than £50 million of core EBITDA in 2027. That is a pre-tax EBITDA yield of about 10.9% on the initial price and about 6.6% if the full earnout is paid (estimates); it is not an after-tax return on capital.", "S5", "S6"),
  ]},
 {"heading": "Where CBRE plays across the data center lifecycle",
  "kicker": "CBRE sells land, manages construction, services power infrastructure, trains technicians and leases the space; it makes no equipment.",
  "paragraphs": [
   P("CBRE's own description covers the full lifecycle: leasing, capital markets, design, build, management, maintenance and retrofit services for hyperscale, colocation and enterprise clients. "
     "The LevelUp program shows how far into construction labor that reaches: CBRE will establish and run multiple training centers across the U.S. to teach fiber-optic cabling, network gear and rack installation for a client that has 27 data centers under construction or operational in the U.S.", "S7"),
   P("At the start of the chain, Trammell Crow, CBRE's development subsidiary, assembles and sells data center land. Business Record reported that Trammell Crow bought 616 acres in Dallas County, Iowa for just over $30.7 million and that Microsoft paid just over $95.5 million for the same acres, approximately $155,000 an acre and more than three times the original price. "
     "Neither company confirmed Trammell Crow's role. The same report said Trammell Crow had at least 10 data center sites and controlled more than 7,000 acres for data center development as of the second quarter of 2026.", "S13"),
   P("In the middle sits the technical work. Pearce, bought for approximately $1.2 billion, provides advanced technical services for digital and power infrastructure. Onnec, founded in 1986 and based in London, designs, deploys and maintains network, fiber and data center infrastructure with approximately 800 employees serving hyperscalers in the U.K., Continental Europe and Asia Pacific; the deal is expected to close around the end of the year. "
     "Project management runs through Turner & Townsend, in which CBRE holds a 70% controlling interest; its partners can require CBRE to buy more shares at fair value between 2027 and 2030.", "S4", "S5", "S6"),
  ]},
 {"heading": "Against the peer set",
  "kicker": "Brokers are growing on data center leasing; the fastest growth sits with the contractors and engineers who build and wire the halls.",
  "paragraphs": [
   P("The other listed brokers report the same leasing pull. JLL's third-quarter revenue rose 12% to $7.3 billion, with Leasing Advisory up 27% in local currency, led by U.S. growth in industrial, office and data centers, and Real Estate Management Services up 9%. "
     "Cushman & Wakefield's revenue rose 8%, with leasing up 15% on strength that included data centers and services revenue up 5%. CBRE's Advisory segment grew 11.0% and BOE 17.4%, so on reported definitions CBRE's building management business is growing faster than its peers' equivalent lines.", "S1", "S8", "S9"),
   P("The construction and engineering firms are growing faster still. EMCOR's revenue rose 28.8% to $5.54 billion, or 25.5% organically, and its remaining performance obligations rose 47.2% to $18.57 billion, led by the network and communications sector. "
     "Jacobs' fiscal fourth-quarter gross revenue rose 49.4% and adjusted net revenue 15.7%, with backlog up 24.2% to $28.7 billion and data centers among the sectors leading growth. "
     "CBRE's critical infrastructure line is growing faster than either, at 79.7% (derived), but from a base of $744 million a quarter.", "S5", "S10", "S11"),
  ]},
 {"heading": "Market dynamics",
  "kicker": "Coverage peaked with the Onnec deal and third-quarter results, and CBRE's own research makes up a large part of what is written about it.",
  "paragraphs": [
   P("The evidence pack holds 468 distinct headlines from January to November 2026: 64 from CBRE, its subsidiaries, filings or newswires, 348 from named trade or business publishers and 56 from aggregators or stock-commentary sites. "
     "Weighted volume peaked at 74.05 in October, the month of the Onnec agreement and third-quarter results, when operating news carried 66.0% of the weight (derived). Over the eleven months operating news took 58.2% of the weighted total, market commentary 10.3% and other items, which include CBRE's market research reports, 31.5% (derived). "
     "The sources carry no share-price data, so this briefing draws no conclusion about valuation.", "S14"),
   P("CBRE's research arm is also a market voice, and its figures are market research, not CBRE's financial results. DatacenterDynamics reported CBRE's estimate that European data center vacancy would fall to 10.3 percent by year-end from 12.3 percent, with colocation take-up of 1.34GW exceeding 1.26GW of new supply for the first time, driven by AI demand from neoclouds and hyperscalers. "
     "CBRE also forecast that Milan would add 255MW of new capacity and overtake Dublin as Europe's fifth-largest market by 2028.", "S12"),
  ]},
]

take = {
 "position": "We think CBRE's data center exposure is becoming a recurring services business with land gains on top: critical infrastructure revenue is growing near 80% on little capital, but part of 2026's profit growth came from selling data center land, which does not recur on a schedule. Judge it on critical infrastructure growth once Onnec closes and on how much of 2027's earnings still needs land sales.",
 "basis": "Third-quarter critical infrastructure revenue of $744 million against $414 million; BOE incremental margin of 12.2% on net revenue (derived); development operating profit of $128 million, 12.8% of Core EBITDA (derived); nine-month capital expenditure of 0.96% of revenue (derived); company estimate of nearly $7.0 billion of 2027 infrastructure services revenue. This is market intelligence, not investment advice.",
 "confidence": "moderate",
 "personas": [
  {"persona": "hyperscale_procurement", "implication": "CBRE can now sell you land, project management, power and technical infrastructure services, trained technicians and, once Onnec closes, network cabling from one counterparty. Negotiate fees on net revenue: pass-through costs, which clients reimburse, were 53.1% of BOE revenue in the third quarter (derived). If you buy sites through Trammell Crow, the Woodward, Iowa case, where Microsoft reportedly paid more than three times Trammell Crow's land cost, shows how much value the developer captures.", "cites": ["S1", "S4", "S5", "S6", "S13"]},
  {"persona": "institutional_investors", "implication": "Separate the two earnings streams. Services earn a 12.2% incremental margin on net revenue (derived) and need capital expenditure of under 1% of revenue, while development operating profit swung from $145 million to $9 million to $128 million across the first three quarters of 2026. Without land, third-quarter Core EBITDA would have been about $873 million rather than $1,001 million (estimate).", "cites": ["S1", "S2", "S3"]},
  {"persona": "competing_vendors", "implication": "CBRE is buying the technical trades: Pearce for approximately $1.2 billion and Onnec for £460 million plus up to £300 million. Specialist cabling and power-service firms should expect a buyer with a captive lifecycle channel, competing alongside contractors such as EMCOR, whose remaining performance obligations rose 47.2% to $18.57 billion.", "cites": ["S4", "S6", "S10"]},
 ],
}

inc_g = "((1001 - 779) / (11517 - 10221))"
unit_economics = {
 "metrics": [
  {"key": "incremental_margin", "label": "BOE incremental segment operating margin on net revenue (revenue less pass-through costs), third quarter 2026 against third quarter 2025", "value": "12.2%", "kind": "derived", "formula": "(349 - 289) / ((6,856 - 3,641) - (5,842 - 3,118))", "cites": ["S1"]},
  {"key": "incremental_margin", "label": "BOE incremental segment operating margin on gross revenue, same periods", "value": "5.9%", "kind": "derived", "formula": "(349 - 289) / (6,856 - 5,842)", "cites": ["S1"]},
  {"key": "incremental_margin", "label": "Company incremental Core EBITDA margin on net revenue, same periods; includes land gains", "value": "27.2%", "kind": "derived", "formula": "(1,001 - 779) / ((11,517 - 4,691) - (10,221 - 4,212))", "cites": ["S1"]},
  {"key": "capex_to_sales", "label": "Capital expenditure to revenue, first nine months of 2026", "value": "0.96%", "kind": "derived", "formula": "321 / 33,270", "cites": ["S1"]},
  {"key": "capex_to_sales", "label": "Capital expenditure plus acquisition and development of real estate assets to revenue, first nine months of 2026", "value": "2.26%", "kind": "derived", "formula": "(321 + 432) / 33,270", "cites": ["S1"]},
  {"key": "incremental_roic", "label": "Onnec expected 2027 core EBITDA over the initial purchase price; pre-tax, not a return on invested capital", "value": "~10.9%", "kind": "estimate", "formula": "more than £50 million / £460 million", "cites": ["S6"]},
  {"key": "incremental_roic", "label": "The same with the full earnout paid", "value": "~6.6%", "kind": "estimate", "formula": "£50 million / (£460 million + £300 million)", "cites": ["S6"]},
  {"key": "customer_funding", "label": "Pass-through costs reimbursed by clients as a share of BOE revenue, third quarter 2026", "value": "53.1%", "kind": "derived", "formula": "3,641 / 6,856", "cites": ["S1"]},
  {"key": "other", "label": "Real estate development operating profit as a share of Core EBITDA, third quarter 2026", "value": "12.8%", "kind": "derived", "formula": "128 / 1,001", "cites": ["S1"]},
 ],
 "absorption": [
  {"scenario": "Revenue falls 10% from the third quarter of 2026 and Core EBITDA falls at the 17.1% incremental margin", "sales": "$10,365.3 million", "net_income": "$803.7 million", "margin": "7.8% (est.)", "kind": "estimate"},
  {"scenario": "Development operating profit falls to zero, services unchanged", "sales": "$11,517 million", "net_income": "$873 million", "margin": "7.6% (est.)", "kind": "estimate"},
  {"scenario": "Development operating profit halves, services unchanged", "sales": "$11,517 million", "net_income": "$937 million", "margin": "8.1% (est.)", "kind": "estimate"},
 ],
 "verdict": "On CBRE's own segment figures the data center services build is profitable at the margin but thin on gross revenue: BOE turned 12.2 cents of each added dollar of net revenue into segment operating profit in the third quarter (derived), and 5.9 cents of each added dollar of gross revenue, because 53.1% of segment revenue is client-reimbursed pass-through. It needs little capital, with capital expenditure at 0.96% of revenue over nine months. The lumpier piece is land: development operating profit was 12.8% of third-quarter Core EBITDA, and without it the Core EBITDA margin would have been about 7.6% rather than 8.7% (estimates).",
 "cites": ["S1", "S5", "S6"],
}

change_view = [
 {"title": "Land sales dry up", "text": "Development profit has swung between $9 million and $145 million a quarter in 2026. If data center land sales stopped, third-quarter Core EBITDA would have been about $873 million instead of $1,001 million, a margin of about 7.6% (estimate), and the earnings growth would rest entirely on services."},
 {"title": "Hyperscale spending pauses", "text": "Critical infrastructure grew 79.7% in the third quarter (derived), and CBRE's own report ties that demand to artificial intelligence and data center buildouts. Project Management has already slowed to 2.9% growth as corporate capital spending on real estate eased; a similar pause in hyperscale construction would hit the newest and fastest-growing line first."},
 {"title": "Acquisitions cost more than they earn", "text": "Onnec's expected core EBITDA of more than £50 million is a pre-tax yield of about 10.9% on its initial price, falling to about 6.6% with the full earnout (estimates), and Turner & Townsend's partners can require CBRE to buy more shares at fair value from 2027. If integration slips or those calls come at high prices, the low capital intensity of the services model would look less impressive."},
]

watch = [
 {"when": "Around the end of 2026, Onnec completion", "date": "2026-12-31", "estimated": True, "trigger": "Completion of the Onnec acquisition, which CBRE expects around the end of the year subject to regulatory approvals, folding approximately 800 employees into Critical Infrastructure Services.", "cites": ["S6"]},
 {"when": "January 2027, Turner & Townsend put option window opens", "date": "2027-01-01", "estimated": False, "trigger": "The Turner & Townsend partners may require CBRE to purchase additional shares at fair value from January 1, 2027 to March 31, 2030; any exercise and its price.", "cites": ["S5"]},
 {"when": "Mid-February 2027, fourth-quarter 2026 results", "date": "2027-02-11", "estimated": True, "trigger": "Whether 2026 core earnings per share lands within the $7.80 to $7.90 guided, how much fourth-quarter profit came from data center land, and what CBRE guides for 2027.", "cites": ["S2", "S4"]},
 {"when": "Late April 2027, first-quarter 2027 results", "date": "2027-04-22", "estimated": True, "trigger": "The first quarter with Onnec in Critical Infrastructure Services, and whether the line keeps pace with CBRE's estimate of nearly $4.5 billion of 2027 revenue.", "cites": ["S6"]},
 {"when": "End of 2027, Pearce earnout period", "date": "2027-12-31", "estimated": True, "trigger": "The end of the performance period for the Pearce earnout of up to $115 million, and whether infrastructure services revenue reaches the nearly $7.0 billion CBRE expects for 2027.", "cites": ["S5", "S6"]},
]

sv_rows = []
for x in vel:
    r = {"month": x["month"], "raw": x["raw"], "weighted": x["weighted"], "by_theme": {"operating": x["operating"], "market": x["market"], "other": x["other"]}}
    if x["month"] == "2026-02": r["event"] = "Fourth-quarter 2025 results"
    if x["month"] == "2026-04": r["event"] = "First-quarter results and LevelUp with Meta"
    if x["month"] == "2026-07": r["event"] = "Second-quarter results"
    if x["month"] == "2026-10": r["event"] = "Onnec agreement and third-quarter results"
    sv_rows.append(r)

figures = [
 {"type": "agreements_timeline", "title": "Acquisitions, programs and land deals",
  "caption": "Each row starts in the month the deal or change was completed or announced. Values are as disclosed. The Woodward land sale is reported by Business Record; neither CBRE nor Microsoft has confirmed Trammell Crow's role.",
  "cites": ["S5", "S6", "S7", "S13"],
  "rows": [
   {"who": "Turner & Townsend combined with CBRE's project management business", "date": "2025-01", "value": "70% controlling interest", "note": "Partners hold a put option exercisable from 2027 to 2030 at fair value", "start": None, "end": None, "kind": "structure"},
   {"who": "Pearce Services acquired", "date": "2025-11", "value": "$1,186 million total consideration", "note": "Includes a deferred payment of $115 million; earnout of up to $115 million through calendar 2027", "start": None, "end": None, "kind": "acquisition"},
   {"who": "Data center project work moved from Project Management to BOE", "date": "2026-01", "value": "Segment transfer", "note": "Work integrated with the Data Center Services facilities management business", "start": None, "end": None, "kind": "structure"},
   {"who": "LevelUp technician program with Meta", "date": "2026-04", "value": "Thousands of fiber technicians", "note": "Meta has 27 data centers under construction or operational in the U.S.", "start": None, "end": None, "kind": "contract"},
   {"who": "Woodward, Iowa land bought by Microsoft from a Trammell Crow entity", "date": "2026-10", "value": "$95.5 million", "note": "Trammell Crow had paid $30.7 million for the 616 acres", "start": None, "end": None, "kind": "land_sale"},
   {"who": "Onnec acquisition agreed", "date": "2026-10", "value": "£460 million plus up to £300 million earnout", "note": "Completion expected around the end of the year", "start": None, "end": None, "kind": "acquisition"},
  ]},
 {"type": "financials", "title": "CBRE revenue and GAAP net income, by quarter",
  "caption": "$ millions, as reported in each quarter's results release; net income is attributable to CBRE Group. Revenue includes client-reimbursed pass-through costs.",
  "labels": {"series": {"sales": "Revenue", "net_income": "GAAP net income"}, "margin": "net margin"},
  "cites": ["S1", "S2", "S3", "S4"],
  "rows": [
   {"period": "Q4 2024", "sales": 10404, "net_income": 487},
   {"period": "Q1 2025", "sales": 8875, "net_income": 163},
   {"period": "Q2 2025", "sales": 9717, "net_income": 215},
   {"period": "Q3 2025", "sales": 10221, "net_income": 363},
   {"period": "Q4 2025", "sales": 11629, "net_income": 416},
   {"period": "Q1 2026", "sales": 10527, "net_income": 318},
   {"period": "Q2 2026", "sales": 11226, "net_income": 204},
   {"period": "Q3 2026", "sales": 11517, "net_income": 443},
  ]},
 {"type": "unit_economics_bridge", "title": "From margin to capital: the CBRE unit economics bridge",
  "caption": "Left: BOE segment operating margin on net revenue a year ago, on the increment and in the third quarter of 2026. Centre: nine-month capital expenditure and real estate investment against real estate disposals and operating cash flow. Right: third-quarter Core EBITDA under three scenarios (estimates).",
  "method": "Net revenue is segment revenue less client-reimbursed pass-through costs, from the third-quarter release. Capital figures are from the nine-month cash flow statement. Absorption scenarios move Core EBITDA at the third-quarter incremental margin of 17.1% on gross revenue, or remove all or half of the $128 million of development operating profit, assuming it flows wholly into Core EBITDA.",
  "labels": {"funding": "Real estate disposals and operating cash flow", "series": {"sales": "Revenue", "net_income": "Core EBITDA"}, "margin": "Core EBITDA margin"},
  "cites": ["S1"],
  "rows": [
   {"panel": "margin", "label": "Third quarter 2025, base", "value": "10.6%", "kind": "derived"},
   {"panel": "margin", "label": "Year-over-year increment", "value": "12.2%", "kind": "derived"},
   {"panel": "margin", "label": "Third quarter 2026", "value": "10.9%", "kind": "derived"},
   {"panel": "capital", "role": "capex", "label": "Capital expenditure, nine months", "value": "$321 million", "kind": "reported"},
   {"panel": "capital", "role": "capex", "label": "Acquisition and development of real estate assets, nine months", "value": "$432 million", "kind": "reported"},
   {"panel": "capital", "role": "funding", "label": "Proceeds from disposition of real estate assets, nine months", "value": "$436 million", "kind": "reported"},
   {"panel": "capital", "role": "funding", "label": "Net cash provided by operating activities, nine months", "value": "$182 million", "kind": "reported"},
   {"panel": "absorption", "label": "Third quarter 2026, actual", "sales": "$11,517 million", "net_income": "$1,001 million", "margin": "8.7%", "kind": "derived"},
  ]},
 {"type": "where_they_play", "title": "Where CBRE plays in a data center",
  "caption": "CBRE works on the site, the shell and the people and services that run a campus: land and development, construction management, power and technical services, cabling once Onnec closes, and technician training. It makes none of the equipment and owns none of the compute.",
  "cites": ["S1", "S4", "S6", "S7"],
  "rows": [
   {"area": "building_shell", "role": "plays", "label": "Land, development, construction management and leasing", "note": "Development operating profit $128 million in the third quarter, reflecting data center land sales."},
   {"area": "power_train", "role": "plays", "label": "Power and technical infrastructure services", "note": "Pearce, bought for approximately $1.2 billion, serves digital and power infrastructure; critical infrastructure revenue up 80%."},
   {"area": "indoor_trunks", "role": "plays", "label": "Network and fiber infrastructure (Onnec)", "note": "Design, deployment and maintenance of network, fiber and data center infrastructure; completion expected around the end of the year."},
   {"area": "rack_row", "role": "plays", "label": "Technician training for cabling and racks", "note": "LevelUp trains thousands of fiber technicians for Meta's construction sites."},
   {"area": "cooling", "role": "adjacent", "label": "Cooling plant", "note": "Equipment supplied by others; the sources do not break out cooling maintenance."},
   {"area": "compute", "role": "adjacent", "label": "Servers and accelerators", "note": "Owned by CBRE's clients."},
   {"area": "carrier_longhaul", "role": "adjacent", "label": "Long-haul carrier networks", "note": "Not part of CBRE's business."},
  ]},
 {"type": "profit_pool", "title": "Where the profit sits, and what the data center build-out changes",
  "caption": "Third quarter of 2026, $ millions as reported. CBRE rows are segment operating profit or development operating profit; JLL's row is company Adjusted EBITDA and EMCOR's is operating income, so measures differ. In this briefing the passive layer is advisory and transactions, active/system is building, project and construction services, and the third layer is land and development.",
  "method": "Figures from each company's third-quarter 2026 results release and, for the gain on disposition, CBRE's quarterly report.",
  "labels": {"layers": {"passive": "Advisory and transactions", "active_system": "Building, project and construction services", "compute": "Land and development"}, "shift": "Data center build-out"},
  "cites": ["S1", "S5", "S8", "S10"],
  "rows": [
   {"layer": "passive", "item": "CBRE Advisory, segment operating profit", "value": "$467 million", "unit": "USD", "kind": "reported", "cpo_effect": "Revenue up 11.0%, with property sales up 28%"},
   {"layer": "passive", "item": "JLL, company Adjusted EBITDA", "value": "$460.2 million", "unit": "USD", "kind": "reported", "cpo_effect": "Leasing Advisory up 27% in local currency, led by industrial, office and data centers"},
   {"layer": "active_system", "item": "CBRE BOE, segment operating profit", "value": "$349 million", "unit": "USD", "kind": "reported", "cpo_effect": "Critical infrastructure revenue up 80%; 53.1% of segment revenue is client-reimbursed pass-through"},
   {"layer": "active_system", "item": "CBRE Project Management, segment operating profit", "value": "$162 million", "unit": "USD", "kind": "reported", "cpo_effect": "Infrastructure program management grew while corporate real estate spending slowed"},
   {"layer": "active_system", "item": "EMCOR, operating income", "value": "$545.8 million", "unit": "USD", "kind": "reported", "cpo_effect": "Remaining performance obligations up 47.2%, led by network and communications"},
   {"layer": "compute", "item": "CBRE real estate development, operating profit", "value": "$128 million", "unit": "USD", "kind": "reported", "cpo_effect": "Strong data center land sale activity; lumpy from quarter to quarter"},
   {"layer": "compute", "item": "CBRE Real Estate Investments, gain on disposition of real estate", "value": "$172 million", "unit": "USD", "kind": "reported", "cpo_effect": "Up from $33 million a year earlier"},
  ]},
 {"type": "peers", "title": "Peers by layer",
  "caption": "Latest reported quarter, year-over-year revenue growth in US dollars. Passive here means advisory-led real estate services; active/system means building, project and construction services. Segment definitions and fiscal periods differ, so the comparison is not like for like.",
  "method": "Reported growth from each company's results release. CBRE's critical infrastructure growth is derived from the revenue table in its quarterly report; Jacobs' growth is gross revenue for its fiscal fourth quarter.",
  "labels": {"layers": {"passive": "Advisory-led real estate services", "active_system": "Building, project and construction services"}},
  "cites": ["S1", "S5", "S8", "S9", "S10", "S11"],
  "rows": [
   {"company": "CBRE", "segment": "Advisory Services", "layer": "passive", "currency": "USD", "growth": 11.0, "growth_basis": "reported", "revenue": "$2,441 million", "note": "Third quarter"},
   {"company": "JLL", "segment": "Company", "layer": "passive", "currency": "USD", "growth": 12, "growth_basis": "reported", "revenue": "$7.3 billion", "note": "Third quarter; Leasing Advisory up 27% in local currency"},
   {"company": "Cushman & Wakefield", "segment": "Company", "layer": "passive", "currency": "USD", "growth": 8, "growth_basis": "reported", "revenue": "$2,807.8 million", "note": "Third quarter; leasing up 15%"},
   {"company": "CBRE", "segment": "Building Operations & Experience", "layer": "active_system", "currency": "USD", "growth": 17.4, "growth_basis": "reported", "revenue": "$6,856 million", "note": "Third quarter"},
   {"company": "CBRE", "segment": "Critical infrastructure (within BOE)", "layer": "active_system", "currency": "USD", "growth": 79.7, "growth_basis": "reported", "revenue": "$744 million", "note": "Third quarter; growth derived"},
   {"company": "CBRE", "segment": "Project Management", "layer": "active_system", "currency": "USD", "growth": 2.9, "growth_basis": "reported", "revenue": "$2,035 million", "note": "Third quarter"},
   {"company": "EMCOR", "segment": "Company", "layer": "active_system", "currency": "USD", "growth": 28.8, "growth_basis": "reported", "revenue": "$5.54 billion", "note": "Third quarter; organic growth 25.5%"},
   {"company": "Jacobs", "segment": "Company, gross revenue", "layer": "active_system", "currency": "USD", "growth": 49.4, "growth_basis": "reported", "revenue": "$4.7 billion", "note": "Fiscal fourth quarter; adjusted net revenue up 15.7%"},
  ]},
 {"type": "signal_velocity", "title": "Signal velocity, weighted",
  "caption": "Tier-weighted operating signal against tier-weighted market commentary, per month, January to November 2026; raw distinct-headline counts and the unclassed remainder in the data table. December is excluded because the window holds only its first days.",
  "method": "Each distinct headline is weighted by source tier: CBRE or subsidiary release, SEC filing or newswire 1.0, named trade or business publisher 0.6, social, aggregator or stock-commentary site 0.25. Each is classed by theme from its headline: operating (data center services, acquisitions, contracts, capacity, results), market commentary (share price, ratings, analysts, notes offerings) or other, which includes CBRE's market research.",
  "cites": ["S14"],
  "rows": sv_rows},
]

sources = [
 {"id": "S1", "title": "CBRE Group third quarter 2026 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1138118/000113811826000028/cbre-20261022x8kexx991.htm", "date": "2026-10-22", "tier": "VRF", "used_for": "Third-quarter results, segment results, pass-through costs, development profit, leverage, cash flows and capital expenditure"},
 {"id": "S2", "title": "CBRE Group second quarter 2026 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1138118/000113811826000021/cbre-20260723x8kexx991.htm", "date": "2026-07-29", "tier": "VRF", "used_for": "Second-quarter results, critical infrastructure growth, development profit and raised outlook"},
 {"id": "S3", "title": "CBRE Group first quarter 2026 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1138118/000113811826000013/cbre-20260423x8kexx991.htm", "date": "2026-04-23", "tier": "VRF", "used_for": "First-quarter results, data center land program profit, infrastructure commentary and raised outlook"},
 {"id": "S4", "title": "CBRE Group fourth quarter and full year 2025 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1138118/000113811826000002/cbre-20260212x8kexx991.htm", "date": "2026-02-12", "tier": "VRF", "used_for": "Fourth-quarter 2025 results, data center site monetization, Pearce acquisition and initial 2026 outlook"},
 {"id": "S5", "title": "CBRE Group quarterly report for the quarter ended 30 September 2026 (Form 10-Q)", "url": "https://www.sec.gov/Archives/edgar/data/1138118/000113811826000031/cbre-20260930.htm", "date": "2026-10-22", "tier": "VRF", "used_for": "Critical infrastructure revenue, segment transfer, Pearce consideration, Turner & Townsend put option, Onnec terms, business environment and Real Estate Investments detail"},
 {"id": "S6", "title": "CBRE Onnec acquisition release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1138118/000119312526426827/cbre-ex99_1.htm", "date": "2026-10-20", "tier": "VRF", "used_for": "Onnec price, earnout, expected revenue and core EBITDA, 2027 infrastructure services revenue estimate and completion timing"},
 {"id": "S7", "title": "Meta and CBRE announce LevelUp technician training program (CBRE investor relations)", "url": "https://ir.cbre.com/press-releases/detail/264/meta-and-cbre-announce-levelup-a-multiyear-program-to", "date": "2026-04-20", "tier": "VRF", "used_for": "LevelUp program, Meta data center count and CBRE's data center lifecycle services"},
 {"id": "S8", "title": "JLL third quarter 2026 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1037976/000103797626000187/exhibit991thirdquarter2026.htm", "date": "2026-10-28", "tier": "VRF", "used_for": "Peer revenue growth, Leasing Advisory growth and Adjusted EBITDA"},
 {"id": "S9", "title": "Cushman & Wakefield third quarter 2026 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1628369/000162836926000133/cwk-ex991q32026.htm", "date": "2026-11-04", "tier": "VRF", "used_for": "Peer revenue, leasing and services growth"},
 {"id": "S10", "title": "EMCOR Group third quarter 2026 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/105634/000010563426000132/eme-ex991_2026930xq3.htm", "date": "2026-10-29", "tier": "VRF", "used_for": "Peer revenue growth, operating income and remaining performance obligations"},
 {"id": "S11", "title": "Jacobs fiscal fourth quarter and fiscal year 2026 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/52988/000162828026075492/jfy2026q4earningsrelease.htm", "date": "2026-11-23", "tier": "VRF", "used_for": "Peer gross and adjusted net revenue growth and backlog"},
 {"id": "S12", "title": "DatacenterDynamics: CBRE says Milan set to overtake Dublin as fifth-largest data center market in Europe by 2028", "url": "https://www.datacenterdynamics.com/en/news/cbre-milan-set-to-overtake-dublin-as-fifth-largest-data-center-market-in-europe-by-2028/", "date": "2026-11-17", "tier": "SRC", "used_for": "CBRE market research on European vacancy, colocation supply and take-up, and Milan capacity"},
 {"id": "S13", "title": "Business Record: Microsoft pays $95.5 million for Dallas County farmland", "url": "https://www.businessrecord.com/microsoft-pays-95-5-million-for-dallas-county-farmland/", "date": "2026-10-27", "tier": "SRC", "used_for": "Woodward, Iowa land transaction and Trammell Crow data center land holdings"},
 {"id": "S14", "title": "Faraday evidence pack for CBRE Group, weighted signal computation", "url": "faraday:evidence-pack/9a996dc0-6880-41fc-be41-ba396f2b5621", "date": "2026-12-03", "tier": "VRF", "used_for": "Weighted signal velocity and headline counts"},
]

def D(value, formula, *inputs):
    return {"value": value, "formula": formula, "inputs": [{"value": v, "source": s} for v, s in inputs]}
def I(src, *xs):
    return [(x, src) for x in xs]

boe_inc = "((349 - 289) / ((6856 - 3641) - (5842 - 3118)))"
boe = I("S1", "349", "289", "6,856", "3,641", "5,842", "3,118")
derived = [
 D("79.7%", "(744 - 414) / 414", *I("S5", "744", "414")),
 D("10.9%", "744 / 6856", ("744", "S5"), ("6,856", "S1")),
 D("12.2%", boe_inc, *boe),
 D("5.9%", "(349 - 289) / (6856 - 5842)", *I("S1", "349", "289", "6,856", "5,842")),
 D("$3,215 million", "6856 - 3641", *I("S1", "6,856", "3,641")),
 D("$2,724 million", "5842 - 3118", *I("S1", "5,842", "3,118")),
 D("$491 million", "(6856 - 3641) - (5842 - 3118)", *I("S1", "6,856", "3,641", "5,842", "3,118")),
 D("$60 million", "349 - 289", *I("S1", "349", "289")),
 D("10.6%", "289 / (5842 - 3118)", *I("S1", "289", "5,842", "3,118")),
 D("53.1%", "3641 / 6856", *I("S1", "3,641", "6,856")),
 D("27.2%", "(1001 - 779) / ((11517 - 4691) - (10221 - 4212))", *I("S1", "1,001", "779", "11,517", "4,691", "10,221", "4,212")),
 D("17.1%", inc_g, *I("S1", "1,001", "779", "11,517", "10,221")),
 D("8.7%", "1001 / 11517", *I("S1", "1,001", "11,517")),
 D("12.8%", "128 / 1001", ("$128 million", "S1"), ("1,001", "S1")),
 D("~7.6%", "(1001 - 128) / 11517", ("1,001", "S1"), ("$128 million", "S1"), ("11,517", "S1")),
 D("$282 million", "145 + 9 + 128", ("$145 million", "S3"), ("$9 million", "S2"), ("$128 million", "S1")),
 D("0.96%", "321 / 33270", *I("S1", "321", "33,270")),
 D("2.26%", "(321 + 432) / 33270", *I("S1", "321", "432", "33,270")),
 D("~10.9%", "50 / 460", *I("S6", "£50 million", "£460 million")),
 D("~6.6%", "50 / (460 + 300)", *I("S6", "£50 million", "£460 million", "£300 million")),
 D("$10,365.3 million", "11517 * 0.9", ("11,517", "S1")),
 D("$803.7 million", f"1001 - 11517 * 0.1 * {inc_g}", *I("S1", "1,001", "779", "11,517", "10,221")),
 D("7.8% (est.)", f"(1001 - 11517 * 0.1 * {inc_g}) / (11517 * 0.9)", *I("S1", "1,001", "779", "11,517", "10,221")),
 D("$873 million", "1001 - 128", ("1,001", "S1"), ("$128 million", "S1")),
 D("7.6% (est.)", "(1001 - 128) / 11517", ("1,001", "S1"), ("$128 million", "S1"), ("11,517", "S1")),
 D("$937 million", "1001 - 128 / 2", ("1,001", "S1"), ("$128 million", "S1")),
 D("8.1% (est.)", "(1001 - 128 / 2) / 11517", ("1,001", "S1"), ("$128 million", "S1"), ("11,517", "S1")),
 D("66.0%", "48.85 / 74.05", *I("S14", "48.85", "74.05")),
 D("58.2%", "166.95 / 286.8", *I("S14", "166.95", "286.8")),
 D("10.3%", "29.45 / 286.8", *I("S14", "29.45", "286.8")),
 D("31.5%", "90.4 / 286.8", *I("S14", "90.4", "286.8")),
]

spec = {
 "company_uid": "cmp_dfa5d29213d57663",
 "title": "CBRE Group: from leasing the data center to running it",
 "subtitle": "Critical infrastructure services are CBRE's fastest-growing line and data center land sales its most volatile profit; the Onnec deal extends the services push into Europe and Asia Pacific.",
 "punchline": punchline, "tier": "standard", "as_of": "2026-12-03", "byline": "Faraday Intelligence",
 "thesis": thesis, "logo": None, "tiles": tiles, "sections": sections, "figures": figures, "take": take,
 "unit_economics": unit_economics, "change_view": change_view, "watch": watch, "sources": sources,
 "derived": derived,
 "change_log": "v1, 2026-12-03: spec written from BL4 evidence pack 9a996dc0-6880-41fc-be41-ba396f2b5621, SEC EDGAR primary documents and CBRE's investor-relations release fetched the same day.",
}

# Identity entries: "$N million" in prose where a source prints the bare table figure (dollars in millions).
NUM = re.compile(r"\$\s?(\d{1,3}(?:,\d{3})+|\d+)(\.\d+)?\s?million")
def keys(t):
    out = set()
    for m in re.finditer(r"(?<![A-Za-z0-9_.,])(\d{1,3}(?:,\d{3})+|\d+)(\.\d+)?(?![\d.,]?\d)(?![A-Za-z_])(?!\s?(?:[Mm]illion|[Bb]illion|[Tt]rillion|[Tt]housand|bn|mn|tn|[BMKTkx]\b|%))", t):
        out.add(float(m.group(1).replace(",", "") + (m.group(2) or "")))
    return out
def scaled(t):
    return {float(m.group(1).replace(",", "") + (m.group(2) or "")) for m in NUM.finditer(t)}
src_keys = {k: keys(v) for k, v in ev.items() if not k.startswith("_")}
src_scaled = {k: scaled(v) for k, v in ev.items() if not k.startswith("_")}
have = {x["value"].replace(" (est.)", "") for x in derived}
texts = json.dumps({k: v for k, v in spec.items() if k not in ("derived", "sources")}, ensure_ascii=False)
for m in NUM.finditer(texts):
    val = f"${m.group(1)}{m.group(2) or ''} million"
    if val in have: continue
    n = float(m.group(1).replace(",", "") + (m.group(2) or ""))
    for sid in [f"S{i}" for i in range(1, 15)]:
        if n in src_keys[sid]:
            derived.append(D(val, m.group(1).replace(",", "") + (m.group(2) or ""), (m.group(1) + (m.group(2) or ""), sid)))
            have.add(val)
            break
    else:
        if not any(n in s for s in src_scaled.values()):
            print("NO SOURCE AT ALL", val)
json.dump(spec, open(f"{d}/spec.json", "w"), ensure_ascii=False, indent=1)
print("derived", len(derived))
