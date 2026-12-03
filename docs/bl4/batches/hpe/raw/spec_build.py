import json, re, sys
d = sys.argv[1]
ev = json.load(open(f"{d}/evidence.json"))
vel = json.load(open(f"{d}/raw/velocity.json"))["rows"]

P = lambda text, *cites: {"text": text, "cites": list(cites)}

thesis = ("HPE has become a volume supplier of AI servers and of the networks that connect them. In the fourth quarter of "
  "fiscal 2026 its Cloud & AI revenue rose 68.6% to $11.3 billion and the segment's operating margin roughly doubled to "
  "18.4%, helped by memory-driven price increases, while the Juniper-built Networking segment earned 22.1%. The risk sits "
  "in working capital: inventory reached $14,094 million, carried by $17,358 million of supplier payables.")

punchline = ("For buyers and rivals, HPE's AI server boom is a component-price story as much as a volume one: its Cloud & AI "
  "margin hit 18.4%, and management already guides it back toward 14% in fiscal 2027.")

tiles = [
  {"value": "$10.5 billion", "label": "Combined AI Systems and Networks for AI backlog at the end of October 2026, after $5.7 billion of AI orders in the fourth quarter", "cites": ["S12"]},
  {"value": "68.6%", "label": "Cloud & AI revenue growth in the fourth quarter of fiscal 2026, to $11.3 billion; Server revenue up 94.7% to $8.8 billion", "cites": ["S1"]},
  {"value": "31.8%", "label": "Cloud & AI incremental operating margin, fourth quarter against a year earlier (derived: $1,455 million on $4,581 million)", "cites": ["S1"]},
  {"value": "1.23 times", "label": "Accounts payable over inventory at the end of fiscal 2026 (derived: $17,358 million against $14,094 million): suppliers fund the inventory build", "cites": ["S1"]},
]

sections = [
 {"heading": "The demand evidence",
  "kicker": "HPE's AI order book is real but a fraction of its largest server rival's, and its networking orders are now growing far faster than networking revenue.",
  "paragraphs": [
   P("HPE booked $5.7 billion of AI orders in the fourth quarter of fiscal 2026 and ended October with $10.5 billion of combined AI Systems and Networks for AI backlog, the largest backlog in its history, according to Converge Digest's account of the results. "
     "HPE's own releases are less specific: in September its chief financial officer said the order backlog was at a record level, and in March chief executive Antonio Neri reported orders increasing double digits year over year across all segments. "
     "The gap with the largest server rival is wide: Dell ended its third fiscal quarter with a $132.3 billion AI backlog after booking $60.2 billion of orders, about 12.6 times HPE's AI backlog (derived).",
     "S12", "S2", "S4", "S7"),
   P("Networking is where orders run furthest ahead of revenue. Networking orders rose 56% in the fourth quarter against revenue growth of 12.3%, with routing orders more than doubling; on a normalized basis that includes Juniper Networks in both periods, Networking revenue increased approximately 10% and orders more than 30%. "
     "At its September Networking investor day HPE said third-quarter networking orders were growing 3.5 times faster than revenue, and raised its cumulative Networks for AI order outlook for fiscal 2025 and fiscal 2026 to more than $3 billion.",
     "S1", "S12", "S13"),
   P("The first rack-scale order is in hand. On 30 September 2026 HPE announced a $1.2 billion order from Vultr, which it describes as the world's largest privately-held cloud infrastructure company, for AMD Helios AI Rack by HPE systems, its first order for the system. "
     "Each Helios rack carries six HPE Juniper Networking scale-up switch trays connecting 72 AMD Instinct GPUs, and HPE puts the Helios networking opportunity at more than $1 billion over the next two years, with networking tray orders already exceeding $200 million. "
     "None of these figures is a take-or-pay commitment, and the releases used here disclose no remaining performance obligation, so the backlog cannot be tested against contracted minimums.",
     "S6", "S13"),
   P("Supply, not demand, is the binding constraint. HPE's quarterly report describes constraints on GPUs, accelerated processing units, SSDs and other memory components, caused by a worldwide memory shortage tied to the rapid expansion of AI data centers, and expects them to persist in the medium term. "
     "To convert networking orders HPE doubled its quarter-over-quarter networking supply purchase commitments in the third quarter, then raised them by more than 25% sequentially in the fourth.",
     "S5", "S6", "S12"),
  ]},
 {"heading": "The numbers",
  "kicker": "Fourth-quarter revenue rose 50% to $14.5 billion; Cloud & AI supplied about three-quarters of segment profit as server prices climbed with memory costs.",
  "paragraphs": [
   P("Revenue was $14.5 billion in the fourth quarter of fiscal 2026, which ended on 31 October, up 50 percent, and $46,739 million for the year, up 36.3 percent from $34,296 million. "
     "Net earnings attributable to HPE were $1,817 million in the quarter against $175 million a year earlier, and $4,433 million for the year against $57 million. "
     "GAAP gross margin was 38.0%, up 450 basis points from a year earlier but down 210 basis points sequentially, and GAAP operating margin was 13.4%.",
     "S1"),
   P("Cloud & AI, the segment that since fiscal 2026 combines HPE's server, storage and financial services businesses, drove the acceleration. "
     "Its revenue fell 2.7 percent in the first quarter of fiscal 2026 to $6,334 million, then rose to $7,707 million, $9,042 million and $11,257 million over the next three quarters, while its earnings before taxes climbed from $645 million to $954 million, $1,539 million and $2,075 million. "
     "Its operating profit margin moved from 10.2% to 12.4%, 17.0% and 18.4% across the year. In the fourth quarter Server revenue was $8,790 million, up 94.7 percent, and Storage $1,480 million, up 33.8 percent.",
     "S1", "S2", "S3", "S4"),
   P("HPE's own filing says much of that growth is price. In the third quarter Server net revenue increased 35.3% predominantly due to an increase in the average selling price, which was primarily driven by commodity price increases, especially memory and SSDs. "
     "Cloud & AI gross profit rose to $3,183 million from $1,677 million on a favorable mix of higher-margin revenues. "
     "The same filing warns that contracts negotiated at prices prior to the recent escalation of component costs have resulted in lower margins than expected, and will continue to weigh on margins in the near term.",
     "S5"),
   P("Networking is the second engine, and it was built by acquisition. Fiscal 2026 Networking revenue was $11,345 million against $6,536 million, and its earnings before taxes $2,533 million against $1,594 million; HPE's quarterly report attributes the increase primarily to revenue from Juniper Networks. "
     "Within the segment, Routing grew to $3,236 million from $1,026 million and Data Center Networking to $1,543 million from $722 million. "
     "Organic momentum is slower: fourth-quarter Networking revenue rose 12.3% to $3.1 billion, and its operating margin slipped to 22.1% from 23.4%.",
     "S1", "S5"),
  ]},
 {"heading": "Unit economics: a 31.8% incremental margin, funded by suppliers",
  "kicker": "Each extra dollar of Cloud & AI revenue earned about 32 cents of segment profit in the fourth quarter and HPE spends little on plant; the capital it does tie up is inventory, and its suppliers are carrying it.",
  "paragraphs": [
   P("The increment is profitable. Cloud & AI earnings before taxes rose $1,455 million on $4,581 million of extra fourth-quarter revenue, an incremental margin of 31.8% (derived); the third-quarter figure was 56.6% (derived), and for the full year it was 40.8% (derived) on $7,670 million of extra revenue. "
     "Networking's full-year incremental margin was 19.5% (derived), diluted by acquired costs, and its fourth-quarter figure 11.1% (derived). "
     "Total segment earnings from operations rose to $7,629 million from $3,650 million, lifting the segment operating profit margin to 16.3% from 10.6%.",
     "S1", "S2"),
   P("Capital intensity is low and falling. HPE invested $2,704 million in property, plant and equipment and software assets in fiscal 2026 and received $688 million from selling property, so net capital expenditure was $2,016 million (derived), 4.31% of revenue (derived) against 5.58% in fiscal 2025 (derived); on a gross basis the ratio fell to 5.79% from 6.68% (derived). "
     "Depreciation and amortization of $3,456 million, which includes $1,237 million of intangible amortization, was 1.28 times gross capital spending (derived), and net property, plant and equipment fell to $5,825 million from $6,002 million.",
     "S1"),
   P("Working capital is where the capital goes. Inventory rose to $14,094 million from $6,352 million, and the quarterly report gives the reasons: frequent component part updates, customers transitioning to the next generation of GPUs, buying supply ahead of demand, and longer customer acceptance timelines on AI-related orders. Days of supply in inventory reached 145 at the end of July against 89 at the start of the fiscal year. "
     "Suppliers funded it. Accounts payable rose to $17,358 million from $7,731 million, 1.23 times inventory (derived), and in the cash flow statement the $9,413 million rise in payables covered the $8,308 million inventory outflow 1.13 times (derived). "
     "Customers pre-fund little: deferred revenue was $5,736 million, 0.41 times inventory (derived).",
     "S1", "S5"),
   P("Returns improved on a smaller capital base. On Faraday's estimate, invested capital, total equity plus debt less cash, was $40,513 million at the end of fiscal 2026 against $41,346 million a year earlier, and segment earnings before taxes returned about 18.8% on it, against about 8.8% in fiscal 2025 (estimates; pre-tax, before unallocated corporate costs). "
     "Set against the $12,278 million HPE paid for business acquisitions in fiscal 2025, the year it bought Juniper Networks, plus fiscal 2026 net capital expenditure, the rise in segment earnings is an incremental pre-tax return of about 27.8% (estimate). "
     "No cost of capital appears in the sources, so this briefing makes no accretion claim.",
     "S1"),
  ]},
 {"heading": "Capacity and the value chain",
  "kicker": "HPE plays from the server tray to the data center interconnect, with AI servers, rack-scale Helios systems, storage, switching and routing, but not in the halls, the power plant or the accelerators themselves.",
  "paragraphs": [
   P("HPE's data center footprint is the equipment inside the hall. Server revenue of $8.8 billion and Storage of $1.5 billion in the fourth quarter sit in Cloud & AI; Data Center Networking, at $397 million, and Routing, at $893 million, sit in Networking. "
     "The Juniper portfolio extends HPE's reach across the AI cluster: QFX switching for scale-out fabrics, QFX-based networking for the AMD Helios scale-up fabric, PTX routing for data center interconnect, and MX routing for the AI on-ramp and the data center edge.",
     "S1", "S13"),
   P("Rack-scale systems are the new step. For Helios, HPE combines Juniper-derived networking with its own rack-scale engineering, compute and direct liquid cooling, and supports UALink over Ethernet inside the rack. "
     "That moves HPE from selling servers into selling the integrated rack, a market Dell and Supermicro already serve at scale, and one where Arista has launched open, standards-based rack-scale architectures for scale-up and scale-out AI networks.",
     "S13", "S7", "S9", "S10"),
   P("HPE owns little of the physical capacity. Net property, plant and equipment of $5,825 million compares with $29,212 million of goodwill and intangible assets, about 5.0 times as much (derived). "
     "The accelerators and memory inside an AI rack are bought in, which is why the supply-chain section of the quarterly report names GPUs, SSDs and memory as constraints. "
     "The opportunity Neri describes is on-premises: “After nearly two decades of workloads migrating to the public cloud, AI has created new economic and operational reasons to expand on-premises and private cloud infrastructure.”",
     "S1", "S5", "S12"),
  ]},
 {"heading": "The wallet: what each layer earns",
  "kicker": "",
  "paragraphs": [
   P("In the fourth quarter Cloud & AI earned $2,075 million of HPE's $2,721 million of total segment earnings from operations, 76.3% (derived), and Networking $675 million, 24.8% (derived); Networking's operating margin of 22.1% is still higher than Cloud & AI's 18.4%. "
     "The AI hardware layer is much larger at the leader: Dell's Infrastructure Solutions Group earned operating income of $7.1 billion in its third fiscal quarter, about 3.4 times HPE's Cloud & AI segment earnings (derived), at a 17.0% margin.",
     "S1", "S7"),
   P("Value is shifting inside the rack. HPE's management said favorable pricing helped offset sharp increases in memory and other component costs, but a larger mix of AI systems and moderating price increases are expected to lower the Cloud & AI operating margin to approximately 14% in fiscal 2027, even as segment revenue is projected to grow 30% to 40%. "
     "Networking is guided the other way, to an operating margin in the mid-to-high 20s percent range from fiscal 2027 through fiscal 2029, helped by an expected $800 million of annual run-rate Juniper cost synergies by the end of fiscal 2028.",
     "S12", "S6"),
  ]},
 {"heading": "Against the peer set",
  "kicker": "",
  "paragraphs": [
   P("Grouped by layer, HPE is growing quickly but from behind. In networking, HPE's Networking segment grew 12.3% in its fourth fiscal quarter and Data Center Networking 12.1%, against 58.5% for Arista's total revenue and 43% for Cisco's networking product revenue in their latest quarters. "
     "In AI and enterprise systems, Cloud & AI grew 68.6% and HPE Server 94.7%, against 198% for Dell's Infrastructure Solutions Group, 291% for Dell's AI-optimized servers and 298% for Supermicro's net sales (derived). "
     "Profitability ranks differently: Arista's GAAP operating margin was 44.9% and Dell's infrastructure group earned 17.0%, close to HPE Cloud & AI's 18.4%, while Supermicro's gross margin was 12.7%. Fiscal periods and segment definitions differ, so the comparison is directional.",
     "S1", "S7", "S8", "S9", "S10"),
  ]},
 {"heading": "Market dynamics",
  "kicker": "Coverage of HPE rose about twelvefold from January to its October peak, and operating news, not share-price commentary, supplied most of the weight.",
  "paragraphs": [
   P("Faraday's weighted signal measures tier-weighted coverage of HPE each month. It rose from 5.65 in January to 69.6 in October, about 12.3 times (derived), before easing to 50.45 in November. "
     "The first step-up came in June, at 24.5, the month of the second-quarter results; September, at 49.7, carried the third-quarter results and the Networking investor day. "
     "Over January to November, operating news supplied 56.6% of the weight (derived) and market commentary 18.3% (derived).",
     "S11"),
   P("Most of the coverage is secondary: of the 507 distinct headlines from January to November, 390 came from named trade or business publishers, 104 from aggregator or stock-commentary sites and 13 from issuer releases, filings or wires. "
     "Market commentary peaked as a share of the weight in May, at 58.2% of a thin month (derived), and took 32.7% of August's weight (derived). "
     "After the fourth-quarter results SiliconANGLE reported that HPE's stock slid despite record revenue growth and an upbeat forecast; the sources here carry no share-price data, so this briefing does not compare the coverage with the market's valuation.",
     "S11", "S14"),
  ]},
]

take = {
 "position": "We think HPE is a credible second source for AI servers and an emerging AI-networking supplier, but its fiscal 2026 margin gains rode component-price inflation: plan on the Cloud & AI margin falling toward the guided 14%, and judge HPE on whether networking orders and the $10.5 billion AI backlog convert while suppliers keep funding its inventory.",
 "basis": "Fourth-quarter fiscal 2026 Cloud & AI revenue up 68.6% at an 18.4% operating margin; Server growth driven predominantly by higher average selling prices tied to memory and SSD costs; fiscal 2027 Cloud & AI margin guided to approximately 14%; inventory of $14,094 million against accounts payable of $17,358 million. This is market intelligence, not investment advice.",
 "confidence": "moderate",
 "personas": [
  {"persona": "hyperscale_procurement", "implication": "HPE is a real alternative for rack-scale AI: Vultr placed a $1.2 billion Helios order and HPE's AI backlog stands at $10.5 billion. But Server revenue is rising mainly on memory-driven price increases, so negotiate component pass-through terms explicitly, and test delivery dates: HPE doubled networking supply commitments because orders outran conversion.", "cites": ["S6", "S12", "S5"]},
  {"persona": "institutional_investors", "implication": "Fiscal 2026 segment earnings rose to $7,629 million and free cash flow to $4,496 million, but the 18.4% Cloud & AI margin is guided back to about 14%. The balance-sheet point to watch is inventory of $14,094 million funded by $17,358 million of payables: if suppliers tighten terms, that funding reverses through operating cash flow.", "cites": ["S1", "S12"]},
  {"persona": "competing_vendors", "implication": "HPE now competes across the whole AI rack, from servers and storage to QFX switching and PTX routing. Arista grew 58.5% against 12.1% for HPE Data Center Networking, but HPE targets growth in that line at a low-to-high 50s percent annual rate through fiscal 2029 and bundles networking into Helios, so expect price pressure wherever switching is sold with the rack.", "cites": ["S1", "S9", "S6", "S13"]},
 ]}

unit_economics = {
 "metrics": [
  {"key": "incremental_margin", "label": "Cloud & AI incremental operating margin, Q4 fiscal 2026 against Q4 fiscal 2025", "value": "31.8%", "kind": "derived", "formula": "(2,075 - 620) / (11,257 - 6,676)", "cites": ["S1"]},
  {"key": "incremental_margin", "label": "Cloud & AI incremental operating margin, Q3 fiscal 2026 against Q3 fiscal 2025", "value": "56.6%", "kind": "derived", "formula": "(1,539 - 504) / (9,042 - 7,212)", "cites": ["S2"]},
  {"key": "incremental_margin", "label": "Cloud & AI incremental operating margin, fiscal 2026 against fiscal 2025", "value": "40.8%", "kind": "derived", "formula": "(5,213 - 2,085) / (34,340 - 26,670)", "cites": ["S1"]},
  {"key": "incremental_margin", "label": "Networking incremental operating margin, fiscal 2026 against fiscal 2025 (includes acquired Juniper costs)", "value": "19.5%", "kind": "derived", "formula": "(2,533 - 1,594) / (11,345 - 6,536)", "cites": ["S1"]},
  {"key": "capex_to_sales", "label": "Net capital expenditure to revenue, fiscal 2026", "value": "4.31%", "kind": "derived", "formula": "(2,704 - 688) / 46,739; it was (2,292 - 380) / 34,296 = 5.58% in fiscal 2025", "cites": ["S1"]},
  {"key": "capex_to_sales", "label": "Gross capital expenditure to revenue, fiscal 2026", "value": "5.79%", "kind": "derived", "formula": "2,704 / 46,739; 6.68% in fiscal 2025", "cites": ["S1"]},
  {"key": "incremental_roic", "label": "Incremental pre-tax return: rise in segment earnings over fiscal 2025 acquisition payments plus fiscal 2026 net capital expenditure", "value": "~27.8%", "kind": "estimate", "formula": "(7,629 - 3,650) / (12,278 + 2,704 - 688); pre-tax, segment level; Juniper was owned for only part of fiscal 2025", "cites": ["S1"]},
  {"key": "other", "label": "Pre-tax segment return on invested capital (equity plus debt less cash), fiscal 2026", "value": "~18.8%", "kind": "estimate", "formula": "7,629 / (27,621 + 15,000 + 3,645 - 5,753); the same basis gives about 8.8% for fiscal 2025", "cites": ["S1"]},
  {"key": "customer_funding", "label": "Deferred revenue (customer prepayments) at the end of fiscal 2026", "value": "$5,736 million", "kind": "reported", "formula": "", "cites": ["S1"]},
  {"key": "other", "label": "Supplier funding: accounts payable over inventory at the end of fiscal 2026", "value": "1.23 times", "kind": "derived", "formula": "17,358 / 14,094", "cites": ["S1"]},
  {"key": "other", "label": "Days of supply in inventory at the end of July 2026 (89 at the end of October 2025)", "value": "145", "kind": "reported", "formula": "", "cites": ["S5"]},
 ],
 "absorption": [
  {"scenario": "Cloud & AI revenue -10% against Q4 fiscal 2026, profit falls at the 31.8% incremental margin", "sales": "$10,131.3 million", "net_income": "$1,717.5 million", "margin": "17.0% (est.)", "kind": "estimate"},
  {"scenario": "Cloud & AI revenue -20% against Q4 fiscal 2026, profit falls at the same margin", "sales": "$9,005.6 million", "net_income": "$1,359.9 million", "margin": "15.1% (est.)", "kind": "estimate"},
  {"scenario": "Fiscal 2027 guidance case: Cloud & AI revenue +30% on fiscal 2026 at the guided margin of about 14%", "sales": "$44,642 million", "net_income": "$6,249.9 million", "margin": "14% (est.)", "kind": "estimate"},
 ],
 "verdict": "On the evidence HPE's AI growth earns its keep at the segment level: Cloud & AI added 40.8 cents of pre-tax segment profit per extra dollar of fiscal 2026 revenue (derived), net capital expenditure fell to 4.31% of revenue, and suppliers, not shareholders, funded the inventory build. The open question is durability: much of the margin came from component pricing that management expects to moderate, taking the Cloud & AI margin to approximately 14% in fiscal 2027. No cost of capital appears in the sources, so this briefing makes no accretion claim. The proof would be Networking margins rising toward the guided mid-to-high 20s percent range while inventory falls without the payables that fund it unwinding.",
 "cites": ["S1", "S2", "S5", "S12"],
}

change_view = [
 {"title": "Component prices turn", "text": "Server revenue grew predominantly on higher average selling prices tied to memory and SSD costs. If prices moderate faster than costs and Cloud & AI revenue fell 10% from the fourth-quarter level, with profit falling at the 31.8% incremental margin, quarterly segment earnings would drop from $2,075 million to about $1,717.5 million (estimate), a 17.0% margin; a 20% fall would leave about $1,359.9 million, a 15.1% margin."},
 {"title": "Suppliers stop funding the inventory", "text": "Inventory of $14,094 million is carried by $17,358 million of accounts payable. If suppliers shorten terms, or AI customers stretch acceptance timelines further, the $9,413 million rise in payables that funded fiscal 2026 would reverse through operating cash flow and put the guidance of at least $5.5 billion of fiscal 2027 free cash flow at risk."},
 {"title": "Networking orders fail to convert", "text": "The networking case rests on orders up 56% in the fourth quarter and a Data Center Networking growth target at a low-to-high 50s percent annual rate through fiscal 2029, against 12.1% revenue growth in that quarter. If supply stays short, or Arista and Cisco keep the AI fabric business, Networking would remain a campus-led Juniper franchise rather than an AI growth engine."},
]

watch = [
 {"when": "Early March 2027, first-quarter fiscal 2027 results", "date": "2027-03-08", "estimated": True, "trigger": "Whether revenue lands in the $14.0 billion to $14.6 billion range HPE guided, and whether the Cloud & AI operating margin begins the guided decline from 18.4%.", "cites": ["S1", "S12"]},
 {"when": "Early June 2027, second-quarter fiscal 2027 results", "date": "2027-06-01", "estimated": True, "trigger": "Whether inventory falls from $14,094 million without the payables that fund it unwinding, and whether Networking orders, up 56% in the fourth quarter of fiscal 2026, convert into the high-teens to low-20s percent revenue growth guided for fiscal 2027.", "cites": ["S1", "S12"]},
 {"when": "Fiscal 2027, Helios deliveries", "date": "2027-10-31", "estimated": True, "trigger": "Revenue recognition on the $1.2 billion Vultr order for AMD Helios racks, HPE's first for the system, and further Helios networking tray orders beyond the $200 million already booked.", "cites": ["S6", "S13"]},
 {"when": "End of fiscal 2028, Juniper synergies", "date": "2028-10-31", "estimated": False, "trigger": "Delivery of $800 million in annual run-rate Juniper cost synergies, up from an earlier target of at least $600 million, the support for the guided mid-to-high 20s percent Networking margin.", "cites": ["S6"]},
]

sv_rows = []
for x in vel:
    r = {"month": x["month"], "raw": x["raw"], "weighted": x["weighted"], "by_theme": {"operating": x["operating"], "market": x["market"], "other": x["other"]}}
    if x["month"] == "2026-06": r["event"] = "Second-quarter results"
    if x["month"] == "2026-09": r["event"] = "Third-quarter results and Networking investor day"
    if x["month"] == "2026-11": r["event"] = "Fourth-quarter results"
    sv_rows.append(r)

figures = [
 {"type": "agreements_timeline", "title": "Orders, commitments and capital moves, fiscal 2026",
  "caption": "Each row starts in the month or quarter HPE disclosed it. Values are as disclosed; the Vultr order is the only customer order named, and none is a take-or-pay commitment.",
  "cites": ["S1", "S3", "S6", "S12"],
  "rows": [
   {"who": "H3C stake sale completed", "date": "2026-05", "value": "Approximately $1.357 billion cash proceeds", "note": "Remaining 19% stake; about $3.5 billion pretax consideration in total", "start": None, "end": None, "kind": "divestiture"},
   {"who": "Networking supply purchase commitments", "date": "2026-Q3", "value": "Doubled quarter over quarter", "note": "Raised by more than 25% sequentially in the fourth quarter", "start": None, "end": None, "kind": "supply"},
   {"who": "Vultr order for AMD Helios AI Rack by HPE systems", "date": "2026-09", "value": "$1.2 billion", "note": "HPE's first order for the system", "start": None, "end": None, "kind": "contract"},
   {"who": "Juniper Networks cost synergy target raised", "date": "2026-09", "value": "$800 million annual run-rate savings by the end of fiscal 2028", "note": "Up from at least $600 million", "start": None, "end": None, "kind": "synergy"},
   {"who": "Additional share repurchase authorization", "date": "2026-11", "value": "$5 billion", "note": "Total authorization approximately $7.3 billion; at least 75% of fiscal 2027 free cash flow to be returned", "start": None, "end": None, "kind": "capital_return"},
  ]},
 {"type": "financials", "title": "Cloud & AI revenue and earnings before taxes, by quarter",
  "caption": "$ millions, as reported in each quarter's results release (segment information, recast for the fiscal 2026 segment change). Fiscal years end on 31 October.",
  "labels": {"series": {"sales": "Cloud & AI revenue", "net_income": "Cloud & AI earnings before taxes"}, "margin": "segment operating margin"},
  "cites": ["S1", "S2", "S3", "S4"],
  "rows": [
   {"period": "Q1 FY25", "sales": 6511, "net_income": 547},
   {"period": "Q2 FY25", "sales": 6271, "net_income": 414},
   {"period": "Q3 FY25", "sales": 7212, "net_income": 504},
   {"period": "Q4 FY25", "sales": 6676, "net_income": 620},
   {"period": "Q1 FY26", "sales": 6334, "net_income": 645},
   {"period": "Q2 FY26", "sales": 7707, "net_income": 954},
   {"period": "Q3 FY26", "sales": 9042, "net_income": 1539},
   {"period": "Q4 FY26", "sales": 11257, "net_income": 2075},
  ]},
 {"type": "unit_economics_bridge", "title": "From margin to capital: the Cloud & AI unit economics bridge",
  "caption": "Left: Cloud & AI operating margin on the base, on the increment and blended, fourth quarters. Centre: fiscal 2026 net capital expenditure against operating cash flow. Right: Cloud & AI earnings before taxes under three scenarios (estimates).",
  "method": "Segment revenue and earnings before taxes from the fourth-quarter fiscal 2026 release; net capital expenditure is investment in property, plant and equipment and software assets less proceeds from property sales. Absorption scenarios move segment earnings at the fourth-quarter incremental margin of 31.8%, or apply the fiscal 2027 margin of about 14% reported by Converge Digest.",
  "labels": {"funding": "Operating cash flow, fiscal 2026", "series": {"sales": "Cloud & AI revenue", "net_income": "Cloud & AI earnings before taxes"}, "margin": "segment operating margin"},
  "cites": ["S1"],
  "rows": [
   {"panel": "margin", "label": "Q4 fiscal 2025, base", "value": "9.3%", "kind": "reported"},
   {"panel": "margin", "label": "Year-over-year increment", "value": "31.8%", "kind": "derived"},
   {"panel": "margin", "label": "Q4 fiscal 2026, blended", "value": "18.4%", "kind": "reported"},
   {"panel": "capital", "role": "capex", "label": "Net capital expenditure, fiscal 2026", "value": "$2,016 million", "kind": "derived"},
   {"panel": "capital", "role": "funding", "label": "Net cash provided by operating activities, fiscal 2026", "value": "$6,566 million", "kind": "reported"},
   {"panel": "absorption", "label": "Q4 fiscal 2026, actual", "sales": "$11,257 million", "net_income": "$2,075 million", "margin": "18.4%", "kind": "reported"},
  ]},
 {"type": "where_they_play", "title": "Where HPE plays on a data center campus",
  "caption": "HPE sells servers, rack-scale systems, storage and Juniper networking into the hall; it owns no shells or power plant and buys in its GPUs and memory. Financial Services and GreenLake run across the layers and are not drawn.",
  "cites": ["S1", "S6", "S13"],
  "rows": [
   {"area": "compute", "role": "plays", "label": "AI and enterprise servers", "note": "Server revenue $8.8 billion in the fourth quarter of fiscal 2026, up 94.7%."},
   {"area": "rack_row", "role": "plays", "label": "AMD Helios AI Rack by HPE", "note": "Rack-scale system with HPE scale-up switch trays linking 72 AMD Instinct GPUs; first order $1.2 billion from Vultr."},
   {"area": "storage", "role": "plays", "label": "HPE Storage", "note": "$1.5 billion in the fourth quarter, up 33.8%."},
   {"area": "main_distribution", "role": "plays", "label": "Data Center Networking (QFX switching)", "note": "$397 million in the fourth quarter, up 12.1%."},
   {"area": "campus_backbone", "role": "plays", "label": "Routing (PTX and MX)", "note": "$893 million in the fourth quarter, up 10.1%; data center interconnect and AI on-ramp."},
   {"area": "cooling", "role": "plays", "label": "Direct liquid cooling in rack-scale systems", "note": "Part of HPE's rack-scale engineering for Helios."},
   {"area": "power_train", "role": "adjacent", "label": "Power and electrical plant", "note": "Supplied by others."},
   {"area": "building_shell", "role": "adjacent", "label": "Data halls and shells", "note": "Not an HPE business: net property, plant and equipment of $5,825 million."},
  ]},
 {"type": "profit_pool", "title": "Where the profit sits, and what the shift to rack-scale AI systems changes",
  "caption": "Latest reported quarter, USD. HPE rows are segment earnings before taxes; Dell is segment operating income; Supermicro is net income. In this briefing the passive layer is networking, active/system is AI and enterprise systems, and compute is the accelerators and memory HPE buys in, which no source here sizes.",
  "method": "Segment figures from each company's release; HPE's quarter ended 31 October 2026, Dell's third fiscal quarter ended 30 October 2026 and Supermicro's first fiscal quarter ended 30 September 2026.",
  "labels": {"layers": {"passive": "Networking", "active_system": "AI and enterprise systems", "compute": "Accelerators and memory"}, "shift": "rack-scale AI systems"},
  "cites": ["S1", "S5", "S6", "S7", "S10", "S12"],
  "rows": [
   {"layer": "passive", "item": "HPE Networking, quarter earnings before taxes", "value": "$675 million", "unit": "USD", "kind": "reported", "cpo_effect": "Networking orders rose 56% against 12.3% revenue growth; Helios bundles HPE switch trays into each AI rack"},
   {"layer": "active_system", "item": "HPE Cloud & AI, quarter earnings before taxes", "value": "$2,075 million", "unit": "USD", "kind": "reported", "cpo_effect": "Margin of 18.4% lifted by memory-driven price increases; guided to approximately 14% in fiscal 2027 as AI systems mix rises"},
   {"layer": "active_system", "item": "Dell Infrastructure Solutions Group, quarter operating income", "value": "$7.1 billion", "unit": "USD", "kind": "reported", "cpo_effect": "AI-Optimized Servers revenue of $22.0 billion, up 291%"},
   {"layer": "active_system", "item": "Supermicro, quarter net income", "value": "$1,594 million", "unit": "USD", "kind": "reported", "cpo_effect": ""},
   {"layer": "compute", "item": "GPUs, accelerators and memory inside HPE systems", "value": "Not sized: HPE buys them in; its quarterly report names GPU, SSD and memory supply constraints", "unit": "USD", "kind": "unsized", "cpo_effect": ""},
  ]},
 {"type": "peers", "title": "Peers by layer",
  "caption": "Latest reported quarter, year-over-year growth in reporting currency. Layers: passive here means networking; active/system means AI and enterprise systems. Fiscal periods and segment definitions differ, so the comparison is not like for like.",
  "method": "Reported growth from each company's release. HPE rows are its Networking and Cloud & AI segments and two product lines; Dell is its Infrastructure Solutions Group and AI-Optimized Servers line; Supermicro's growth is derived from net sales of $19.9 billion against $5.0 billion a year earlier.",
  "labels": {"layers": {"passive": "Networking", "active_system": "AI and enterprise systems"}},
  "cites": ["S1", "S7", "S8", "S9", "S10", "S12"],
  "rows": [
   {"company": "HPE", "segment": "Networking", "layer": "passive", "currency": "USD", "growth": 12.3, "growth_basis": "reported", "revenue": "$3.1 billion", "note": "Fourth fiscal quarter; approximately 10% on a normalized basis including Juniper in both periods"},
   {"company": "HPE", "segment": "Data Center Networking", "layer": "passive", "currency": "USD", "growth": 12.1, "growth_basis": "reported", "revenue": "$397 million", "note": "Fourth fiscal quarter"},
   {"company": "Arista", "segment": "Company", "layer": "passive", "currency": "USD", "growth": 58.5, "growth_basis": "reported", "revenue": "$3.66 billion", "note": "Third quarter of 2026; GAAP operating margin 44.9%"},
   {"company": "Cisco", "segment": "Company", "layer": "passive", "currency": "USD", "growth": 24, "growth_basis": "reported", "revenue": "$18.5 billion", "note": "First fiscal quarter; Networking product revenue up 43%"},
   {"company": "HPE", "segment": "Cloud & AI", "layer": "active_system", "currency": "USD", "growth": 68.6, "growth_basis": "reported", "revenue": "$11.3 billion", "note": "Fourth fiscal quarter"},
   {"company": "HPE", "segment": "Server", "layer": "active_system", "currency": "USD", "growth": 94.7, "growth_basis": "reported", "revenue": "$8.8 billion", "note": "Fourth fiscal quarter"},
   {"company": "Dell", "segment": "Infrastructure Solutions Group", "layer": "active_system", "currency": "USD", "growth": 198, "growth_basis": "reported", "revenue": "$42.0 billion", "note": "Third fiscal quarter; AI-Optimized Servers up 291%"},
   {"company": "Supermicro", "segment": "Company", "layer": "active_system", "currency": "USD", "growth": 298, "growth_basis": "reported", "revenue": "$19.9 billion", "note": "First fiscal quarter; growth derived; gross margin 12.7%"},
  ]},
 {"type": "signal_velocity", "title": "Signal velocity, weighted",
  "caption": "Tier-weighted operating signal against tier-weighted market commentary, per month, January to November 2026; raw distinct-headline counts and the unclassed remainder in the data table. December is excluded because the window holds only its first days.",
  "method": "Each distinct headline is weighted by source tier: issuer or partner release, SEC filing or newswire 1.0, named trade or business publisher 0.6, social, aggregator or stock-commentary site 0.25. Each is classed by theme from its headline: operating (contracts, capacity, products, results), market commentary (share price, ratings, analysts) or other.",
  "cites": ["S11"],
  "rows": sv_rows},
]

sources = [
 {"id": "S1", "title": "HPE fiscal 2026 fourth quarter results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1645590/000164559026000097/ex-991x11232026x8k.htm", "date": "2026-11-23", "tier": "VRF", "used_for": "Fourth-quarter and full-year fiscal 2026 results, segment data, balance sheet, cash flows, free cash flow, guidance and buyback"},
 {"id": "S2", "title": "HPE fiscal 2026 third quarter results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1645590/000164559026000078/ex-991x922026x8k.htm", "date": "2026-09-02", "tier": "VRF", "used_for": "Third-quarter fiscal 2026 and 2025 results, segment data and record backlog comment"},
 {"id": "S3", "title": "HPE fiscal 2026 second quarter results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1645590/000164559026000052/ex-991x612026x8k.htm", "date": "2026-06-01", "tier": "VRF", "used_for": "Second-quarter fiscal 2026 and 2025 results, segment data and the H3C stake sale"},
 {"id": "S4", "title": "HPE fiscal 2026 first quarter results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1645590/000164559026000028/ex-991x392026x8k.htm", "date": "2026-03-09", "tier": "VRF", "used_for": "First-quarter fiscal 2026 and 2025 results, segment data and orders comment"},
 {"id": "S5", "title": "HPE quarterly report for the period ended 31 July 2026 (Form 10-Q)", "url": "https://www.sec.gov/Archives/edgar/data/1645590/000164559026000080/hpe-20260731.htm", "date": "2026-09-03", "tier": "VRF", "used_for": "Supply constraints, inventory drivers, legacy-priced contracts, Server price drivers, segment detail and working capital metrics"},
 {"id": "S6", "title": "HPE Networking Investor Day release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1645590/000164559026000084/hpenetworkinginvestorday20.htm", "date": "2026-09-30", "tier": "VRF", "used_for": "Networking growth and margin targets, Juniper synergies, supply commitments and the Vultr Helios order"},
 {"id": "S7", "title": "Dell Technologies third quarter fiscal 2027 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1571996/000157199626000050/exhibit991earnings8kq3fy27.htm", "date": "2026-11-24", "tier": "VRF", "used_for": "Infrastructure Solutions Group results, AI orders and AI backlog"},
 {"id": "S8", "title": "Cisco first quarter fiscal 2027 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/858877/000085887726000170/exhibit991pressrelease-q1f.htm", "date": "2026-11-12", "tier": "VRF", "used_for": "Revenue growth and Networking product growth"},
 {"id": "S9", "title": "Arista Networks third quarter 2026 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1596532/000159653226000252/ex991q326-earningsrelease.htm", "date": "2026-11-03", "tier": "VRF", "used_for": "Revenue growth, operating margin and rack-scale architectures"},
 {"id": "S10", "title": "Supermicro first quarter fiscal 2027 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1375365/000137536526000026/exhibit991_20260930.htm", "date": "2026-11-03", "tier": "VRF", "used_for": "Net sales, gross margin and net income"},
 {"id": "S11", "title": "Faraday evidence pack for Hewlett Packard Enterprise, weighted signal computation", "url": "faraday:evidence-pack/aeb52329-e957-4cab-b15a-2fd0085d93dd", "date": "2026-12-03", "tier": "VRF", "used_for": "Weighted signal velocity and headline counts"},
 {"id": "S12", "title": "Converge Digest: HPE Q4 revenue climbs 50% as AI backlog reaches $10.5 billion", "url": "https://convergedigest.com/hpe-q4-fy2026-ai-networking-results/", "date": "2026-11-24", "tier": "SRC", "used_for": "AI orders and backlog, networking orders, fiscal 2027 Cloud & AI margin and growth outlook, Neri's on-premises comment"},
 {"id": "S13", "title": "Converge Digest: HPE targets 50%+ Data Center Networking growth as AI orders top $3 billion", "url": "https://convergedigest.com/hpe-networking-investor-day-ai-growth-scale-up/", "date": "2026-10-01", "tier": "SRC", "used_for": "Networks for AI orders, Helios architecture and networking opportunity, AI networking portfolio"},
 {"id": "S14", "title": "SiliconANGLE: HPE's stock slides despite record revenue growth and upbeat forecast", "url": "https://siliconangle.com/2026/11/23/hpes-stock-slides-despite-record-revenue-growth-and-upbeat-forecast/", "date": "2026-11-23", "tier": "SRC", "used_for": "Market reaction to the fourth-quarter results"},
]

def D(value, formula, *inputs):
    return {"value": value, "formula": formula, "inputs": [{"value": v, "source": s} for v, s in inputs]}
def I(src, *xs):
    return [(x, src) for x in xs]

IC26 = "(27621 + 15000 + 3645 - 5753)"; IC25 = "(24754 + 17756 + 4609 - 5773)"
ic26 = I("S1", "27,621", "15,000", "3,645", "5,753"); ic25 = I("S1", "24,754", "17,756", "4,609", "5,773")
o_sum = "4.8 + 3.4 + 6.05 + 1.45 + 3.05 + 17.4 + 11.8 + 6.15 + 33.15 + 44.8 + 22.35"
m_sum = "0.25 + 0 + 0.75 + 0 + 4.25 + 6.85 + 7.8 + 6.9 + 9.3 + 6.2 + 7.65"
w_sum = "5.65 + 4.4 + 6.8 + 5.5 + 7.3 + 24.5 + 28 + 21.1 + 49.7 + 69.6 + 50.45"
def nums(expr, src):
    return [(t, src) for t in sorted(set(re.findall(r"\d+(?:\.\d+)?", expr))) if t != "0"]
q4cai = I("S1", "2,075", "620", "11,257", "6,676")
inc_q4 = "(2075 - 620) / (11257 - 6676)"
derived = [
 D("31.8%", inc_q4, *q4cai),
 D("$1,455 million", "2075 - 620", *I("S1", "2,075", "620")),
 D("$4,581 million", "11257 - 6676", *I("S1", "11,257", "6,676")),
 D("56.6%", "(1539 - 504) / (9042 - 7212)", *I("S2", "1,539", "504", "9,042", "7,212")),
 D("40.8%", "(5213 - 2085) / (34340 - 26670)", *I("S1", "5,213", "2,085", "34,340", "26,670")),
 D("$7,670 million", "34340 - 26670", *I("S1", "34,340", "26,670")),
 D("19.5%", "(2533 - 1594) / (11345 - 6536)", *I("S1", "2,533", "1,594", "11,345", "6,536")),
 D("11.1%", "(675 - 638) / (3056 - 2722)", *I("S1", "675", "638", "3,056", "2,722")),
 D("$2,016 million", "2704 - 688", *I("S1", "2,704", "688")),
 D("4.31%", "(2704 - 688) / 46739", *I("S1", "2,704", "688", "46,739")),
 D("5.58%", "(2292 - 380) / 34296", *I("S1", "2,292", "380", "34,296")),
 D("5.79%", "2704 / 46739", *I("S1", "2,704", "46,739")),
 D("6.68%", "2292 / 34296", *I("S1", "2,292", "34,296")),
 D("1.28 times", "3456 / 2704", *I("S1", "3,456", "2,704")),
 D("1.23 times", "17358 / 14094", *I("S1", "17,358", "14,094")),
 D("1.13 times", "9413 / 8308", *I("S1", "9,413", "8,308")),
 D("0.41 times", "5736 / 14094", *I("S1", "5,736", "14,094")),
 D("$40,513 million", IC26, *ic26),
 D("$41,346 million", IC25, *ic25),
 D("~18.8%", f"7629 / {IC26}", *(I("S1", "7,629") + ic26)),
 D("~8.8%", f"3650 / {IC25}", *(I("S1", "3,650") + ic25)),
 D("~27.8%", "(7629 - 3650) / (12278 + 2704 - 688)", *I("S1", "7,629", "3,650", "12,278", "2,704", "688")),
 D("12.6 times", "132.3 / 10.5", ("$132.3 billion", "S7"), ("$10.5 billion", "S12")),
 D("76.3%", "2075 / 2721", *I("S1", "2,075", "2,721")),
 D("24.8%", "675 / 2721", *I("S1", "675", "2,721")),
 D("3.4 times", "7.1 / (2075 / 1000)", ("$7.1 billion", "S7"), ("2,075", "S1")),
 D("5.0 times", "29212 / 5825", *I("S1", "29,212", "5,825")),
 D("298%", "(19.9 - 5.0) / 5.0", ("$19.9 billion", "S10"), ("$5.0 billion", "S10")),
 D("12.3 times", "69.6 / 5.65", ("69.6", "S11"), ("5.65", "S11")),
 D("56.6%", f"({o_sum}) / ({w_sum})", *(nums(o_sum, "S11") + nums(w_sum, "S11"))),
 D("18.3%", f"({m_sum}) / ({w_sum})", *(nums(m_sum, "S11") + nums(w_sum, "S11"))),
 D("58.2%", "4.25 / 7.3", ("4.25", "S11"), ("7.3", "S11")),
 D("32.7%", "6.9 / 21.1", ("6.9", "S11"), ("21.1", "S11")),
 D("$10,131.3 million", "11257 * 0.9", ("11,257", "S1")),
 D("$1,717.5 million", f"2075 - 11257 * 0.1 * {inc_q4}", *q4cai),
 D("17.0% (est.)", f"(2075 - 11257 * 0.1 * {inc_q4}) / (11257 * 0.9)", *q4cai),
 D("$9,005.6 million", "11257 * 0.8", ("11,257", "S1")),
 D("$1,359.9 million", f"2075 - 11257 * 0.2 * {inc_q4}", *q4cai),
 D("15.1% (est.)", f"(2075 - 11257 * 0.2 * {inc_q4}) / (11257 * 0.8)", *q4cai),
 D("$44,642 million", "34340 * 1.3", ("34,340", "S1")),
 D("$6,249.9 million", "34340 * 1.3 * 0.14", ("34,340", "S1"), ("14%", "S12")),
]

spec = {
 "company_uid": "cmp_852f8601626f44eb",
 "title": "Hewlett Packard Enterprise: AI racks at component-cycle margins",
 "subtitle": "Server sales nearly doubled and Juniper made Networking a second profit engine; part of the margin came from component prices that HPE expects to fade in fiscal 2027.",
 "punchline": punchline, "tier": "standard", "as_of": "2026-12-03", "byline": "Faraday Intelligence",
 "thesis": thesis, "logo": None, "tiles": tiles, "sections": sections, "figures": figures, "take": take,
 "unit_economics": unit_economics, "change_view": change_view, "watch": watch, "sources": sources,
 "derived": derived,
 "change_log": "v1, 2026-12-03: spec written from BL4 evidence pack aeb52329-e957-4cab-b15a-2fd0085d93dd and SEC EDGAR primary documents fetched the same day.",
}

# Identity entries: the release tables print bare millions, so every "$N million" written in the text is restated once
# against the first source that prints N bare (a source that prints only the scaled form cannot carry the identity).
NUM = re.compile(r"\$\s?(\d{1,3}(?:,\d{3})+|\d+)(\.\d+)?\s?million")
def keys(t):
    out = set()
    for m in re.finditer(r"(?<![A-Za-z0-9_.,])(\d{1,3}(?:,\d{3})+|\d+)(\.\d+)?(?![\d.,]?\d)(?![A-Za-z_])(?!\s?(?:[Mm]illion|[Bb]illion|[Tt]rillion|[Tt]housand|bn|mn|tn|[BMKTkx]\b|%))", t):
        out.add(float(m.group(1).replace(",", "") + (m.group(2) or "")))
    return out
src_keys = {k: keys(v) for k, v in ev.items() if not k.startswith("_")}
have = {x["value"] for x in derived}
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
json.dump(spec, open(f"{d}/spec.json", "w"), ensure_ascii=False, indent=1)
print("derived", len(derived))
