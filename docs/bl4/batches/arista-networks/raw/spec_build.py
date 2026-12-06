import json, re, sys
d = sys.argv[1]
ev = json.load(open(f"{d}/evidence.json"))
vel = json.load(open(f"{d}/raw/velocity.json"))["rows"]

P = lambda text, *cites: {"text": text, "cites": list(cites)}

thesis = ("Arista has become the independent Ethernet supplier to the AI build-out. Third-quarter 2026 revenue rose 58.5% to "
  "$3.66 billion at a 44.9% GAAP operating margin, and management guides about $18.5 billion for 2027. The growth is real "
  "but concentrated and lumpy: two end customers took 42% of 2025 revenue, almost half of third-quarter revenue came out "
  "of the opening deferred balance, and $11.4 billion of purchase commitments now nearly match a year of sales.")

punchline = ("Arista earns a 44.9% operating margin selling Ethernet to the largest AI builders, but $11.4 billion of committed "
  "supply means a pause by its two biggest customers would land on inventory before it shows in orders.")

tiles = [
  {"value": "$18.5 billion", "label": "Revenue outlook for 2027 given on the third-quarter call, up 38%–40%, with about $7 billion from AI fabrics", "cites": ["S13"]},
  {"value": "58.5%", "label": "Revenue growth in the third quarter of 2026, to $3.66 billion, the highest year-over-year growth since the IPO", "cites": ["S1"]},
  {"value": "49.2%", "label": "Incremental operating margin, third quarter against a year earlier (derived: $664.2 million of extra operating income on $1,349.3 million of extra revenue)", "cites": ["S1"]},
  {"value": "$11.4 billion", "label": "Non-cancellable purchase commitments at 30 September 2026, 95.9% of revenue over the last four quarters (derived)", "cites": ["S5", "S1", "S2", "S3", "S4"]},
]

sections = [
 {"heading": "The order book: AI fabrics for the cloud titans",
  "kicker": "Demand is broad on paper and concentrated in practice: guidance implies another year of near-40% growth, but two end customers already carry over two-fifths of revenue and only a sliver of the outlook is contracted.",
  "paragraphs": [
   P("Arista reported third-quarter 2026 revenue of $3.66 billion, up 58.5% from a year earlier and up 20.5% from the second quarter, against guidance of $3.3 billion. "
     "The quarterly report says product revenue increased by $1,278.3 million, or 66.9%, reflecting healthy customer demand of its switching and routing platforms, while service revenue rose 17.9%. "
     "Management guided fourth-quarter revenue of $3.9 - $4.0 billion, and on the call raised its 2026 outlook to approximately $13.3 billion, or 48% growth, which implies about $3,897.7 million in the fourth quarter (derived).",
     "S1", "S5", "S13"),
   P("The 2027 outlook is larger again. According to Converge Digest's account of the call, management expects revenue of approximately $18.5 billion, up 38%–40%, including approximately $7 billion of AI fabrics revenue, about double 2026, and approximately $2 billion from cognitive campus networking. "
     "AI fabrics would then be about 37.8% of revenue (derived). Management described the current AI fabric mix as about 70% scale-out and 30% scale-across, the networks that link data centers to one another, and discussed an AI infrastructure footprint of more than 10 GW by the end of 2027. "
     "These are management targets reported by a secondary publisher, not contracted demand.",
     "S13"),
   P("The customers are few and large. Arista's quarterly report says two end customers each accounted for more than 10% of revenue in each of the last three years: one represented 16% of 2025 revenue and the other 26%, together 42% (derived). The filing does not name them. "
     "Management told analysts there is potential for one or two more customers to exceed 10% of revenue. "
     "Counterparty evidence shows where the equipment goes: Meta's Prometheus AI supercluster in Ohio connects its building fabrics over 2 km to more than 100 km through a backend aggregation network built on Arista 7800 chassis with Broadcom Jericho3 silicon, and Meta and Microsoft helped engineer Arista's October rack-scale portfolio.",
     "S5", "S13", "S15", "S6"),
   P("Contracted visibility is real but much smaller than the outlook. Deferred revenue stood at $6,839.5 million at 30 September 2026, against $4,686.2 million a year earlier, and the filing reports a further $1.4 billion of other performance obligations, of which $943.5 million are binding contractual agreements primarily related to future product shipments. "
     "Total remaining performance obligations were $8.6 billion, approximately 91% of it expected within two years. "
     "Only the $943.5 million of binding product agreements reads as a firm shipment commitment; the rest is mainly multi-year support contracts and product revenue deferred under contracts with acceptance clauses. Neither the $18.5 billion outlook nor the AI fabric target carries a minimum purchase.",
     "S5", "S13"),
  ]},
 {"heading": "The numbers",
  "kicker": "Revenue rose in every quarter from late 2024 to the third quarter of 2026 and net income nearly doubled; operating margin widened even as gross margin slipped.",
  "paragraphs": [
   P("Revenue was $1,930.4 million in the fourth quarter of 2024 and reached $2,487.8 million in the fourth quarter of 2025, up 28.9%, for a 2025 total of $9.006 billion, up 28.6%, with GAAP net income of $3.511 billion. "
     "Growth then accelerated: revenue was $2,709.0 million in the first quarter of 2026, up 35.1%, $3,035.7 million in the second, up 37.7%, and $3,657.6 million in the third, up 58.5%. "
     "Net income rose from $801.0 million in the fourth quarter of 2024 to $1,560.4 million in the third quarter of 2026.",
     "S1", "S2", "S3", "S4"),
   P("Margins moved in opposite directions. GAAP gross margin fell to 63.6% in the third quarter from 64.6% a year earlier; the quarterly report attributes the lower product gross margin primarily to higher product costs, partly offset by supply chain productivity, and notes that large customers generally receive lower pricing. "
     "GAAP operating margin rose to 44.9% from 42.4%, and non-GAAP operating margin to 49.1% from 48.6%. "
     "Net income of $1,560.4 million was 42.7% of revenue (derived), helped by $273.1 million of other income that included $134.5 million of gains on strategic investments.",
     "S1", "S5"),
   P("Spending is shifting toward new products. Research and development rose to $486.9 million, up 49.4%, driven mainly by a $137.0 million increase in new product introduction costs, and reached 13.3% of revenue (derived). "
     "Total operating expenses grew 33.5% while revenue grew 58.5%, which is where the operating leverage came from. "
     "Sales are overwhelmingly American: the Americas supplied 81.4% of third-quarter revenue, and the United States alone $2,956.3 million.",
     "S1", "S5"),
   P("Cash generation is strong and largely retained. Operating cash flow was $3,977.4 million in the first nine months of 2026, against $3,110.0 million a year earlier. "
     "Cash, cash equivalents and marketable securities totalled approximately $14.4 billion at the end of September, and Arista repurchased no stock in the nine months, against $983.0 million in the same period of 2025. "
     "First-quarter operating cash flow alone was $1.69 billion.",
     "S1", "S3", "S5"),
  ]},
 {"heading": "Unit economics: a 49.2% incremental margin that customers prepay",
  "kicker": "Each extra dollar of revenue earned about 49 cents of operating profit in the third quarter, Arista spends under 2% of sales on plant, and customer prepayments covered most of the working capital the growth required.",
  "paragraphs": [
   P("The increment is highly profitable. Income from operations rose $664.2 million on $1,349.3 million of extra third-quarter revenue, an incremental operating margin of 49.2% (derived), above the 44.9% blended margin; at the gross profit level the increment earned 61.9% (derived). "
     "The pattern is consistent: the incremental operating margin was 47.2% in the second quarter (derived), 42.5% in the first (derived) and 47.0% across the first nine months (derived).",
     "S1", "S2", "S3"),
   P("Capital intensity is minimal because contract manufacturers build the products. Purchases of property and equipment were $184.9 million in the first nine months of 2026, 1.97% of revenue (derived), against 1.27% a year earlier (derived); in 2025 the ratio was 1.33% (derived) on $119.5 million of spending. "
     "Net property and equipment was $378.8 million at the end of September, and the filing ties the rise to the ongoing construction of a building for office, lab and data center space.",
     "S1", "S4", "S5"),
   P("Working capital is where the growth consumes cash, and customers fund most of it. In the nine months inventory absorbed $962.8 million and receivables $440.9 million; with capital expenditure, the business deployed $1,588.6 million (derived). "
     "Deferred revenue supplied $1,467.1 million, covering 92.4% of that (derived); the filing says the increase came primarily from product deferred revenue on contracts with acceptance terms and from support contracts. "
     "Arista also advanced $152.8 million of deposits to contract manufacturers to secure supply, against $53.0 million at the end of 2025.",
     "S1", "S5"),
   P("On Faraday's estimate, the annualized rise in third-quarter operating income, $2,656.8 million (derived), is about 167% of the $1,588.6 million of capital deployed in the nine months, a pre-tax incremental return (estimate). "
     "Stockholders' equity of $16,446.7 million is mostly cash: cash, cash equivalents and marketable securities were $14,359.0 million (derived). "
     "No cost of capital appears in the sources, so this briefing makes no accretion claim.",
     "S1"),
  ]},
 {"heading": "Capacity and the value chain",
  "kicker": "Arista designs the switches and the software, Broadcom supplies most of the chips and contract manufacturers build the boxes: its capacity is a purchase-order book, not a factory.",
  "paragraphs": [
   P("Arista outsources most manufacturing to contract manufacturers, and much of its purchasing is non-cancellable. At 30 September 2026 it had $11.4 billion of purchase commitments off the balance sheet, $9.3 billion of them due within 12 months and $2.1 billion beyond, up from $9.7 billion a quarter earlier. "
     "That is 3.55 times inventory of $3,209.8 million (derived) and 95.9% of the $11,890.1 million of revenue over the last four quarters (derived). "
     "The filing says the commitments rose to respond to the rapid deployment of AI networks and to navigate tightening supply in the memory and silicon markets.",
     "S1", "S2", "S3", "S4", "S5", "S13"),
   P("The silicon is bought in. The quarterly report says Arista is primarily reliant upon its predominant merchant silicon vendor, Broadcom, for its switching chips, and warns that such vendors may become competitive by selling merchant silicon for white boxes with open-source network operating systems. "
     "Meta's Prometheus shows both sides: its building-level fabrics run 51.2 Tbps Minipack3 switches on Meta's own FBOSS software, while the aggregation layer between buildings uses Arista 7800 chassis.",
     "S5", "S15"),
   P("Arista plays across three AI network layers. In scale-out it ships liquid-cooled 7060EX7 switches of 102.4 Tbps each; in scale-across, the networks between sites, it sells the 7800 AI spine, now about 30% of its AI fabric mix. "
     "In October it moved into scale-up inside the rack with Etherlink SU-144, connecting up to 144 accelerators in a single hop and up to 1,024 XPUs across racks, with designs for a 100 kW to 400 kW direct-liquid-cooling envelope. Management expects scale-up trials in 2027 and potentially material revenue beginning in 2028.",
     "S6", "S13", "S16"),
  ]},
 {"heading": "The wallet: who earns what in the AI network",
  "kicker": "",
  "paragraphs": [
   P("Arista earned income from operations of $1,642.4 million on $3,657.6 million of third-quarter revenue. The layers around it are far larger: Broadcom's AI semiconductor revenue, which includes the switching chips in Arista's and white-box switches as well as custom accelerators, was $16.7 billion in its third fiscal quarter, up 221%; NVIDIA's Data Center revenue was $107.6 billion. "
     "Among branded system vendors, Cisco's Networking product revenue of $11,132 million was 3.04 times Arista's total revenue (derived).",
     "S1", "S7", "S9", "S11"),
   P("Optics are the architecture shift to watch. Arista says current OSFP-based designs provide approximately 1.6 Pb/s of connectivity per rack, while XPO and open co-packaged or near-packaged optics could raise this to approximately 6.5 Pb/s; management told analysts pluggables remain central, with an open co-packaged optics opportunity in 2028–2030. "
     "Arista discloses no networking content per accelerator or per megawatt, so its share of the AI rack wallet cannot be sized from these sources.",
     "S13", "S16"),
  ]},
 {"heading": "Against the peer set",
  "kicker": "",
  "paragraphs": [
   P("Grouped by layer, Arista leads the branded system vendors on growth. Its 58.5% compares with 43% for Cisco's Networking product revenue, $11,132 million in its first fiscal quarter, and 12.3% for HPE's Juniper-based Networking segment, $3.1 billion in its fourth fiscal quarter. "
     "The silicon and white-box layer is growing faster still: Broadcom's AI semiconductor revenue rose 221%, Celestica's Hardware Platform Solutions revenue, approximately $2.3 billion, 70%, and NVIDIA's Compute & Networking segment, $106.0 billion, 108%. Fiscal periods and segment definitions differ, so the comparison is directional.",
     "S1", "S7", "S8", "S9", "S10", "S11"),
   P("Market share is the sharper test. In AI back-end Ethernet switching for the third quarter of 2026, Dell'Oro Group ranks Celestica and NVIDIA tied for first, Arista third after gaining two percentage points of market share despite significant deferred revenue, and Cisco fourth with the largest share gain, according to Converge Digest. "
     "Both vendors ranked ahead of Arista are a white-box builder and the accelerator supplier, and NVIDIA's results release says Meta plans expanded deployment of NVIDIA Spectrum-X networking.",
     "S14", "S17"),
   P("The peers are also raising their sights. Cisco raised its expectation for AI infrastructure revenue from hyperscalers to $9B in fiscal 2027, more than double fiscal 2026, and Celestica gave an initial 2027 outlook of revenue of $40.0 billion, up 90%. "
     "Neither number is a share of the same market as Arista's, but both say the large buyers are spreading their networking spend across several suppliers.",
     "S7", "S10"),
  ]},
 {"heading": "Market dynamics",
  "kicker": "Coverage of Arista rose about twelvefold from January to November, but most of the weight is stock commentary rather than operating news.",
  "paragraphs": [
   P("Faraday's weighted signal measures tier-weighted coverage of Arista each month. It rose from 3.5 in January to 42.9 in November, about 12.3 times (derived). "
     "The step-up came in July, when the weighted total reached 34.15 against 5.7 in June, about 6.0 times (derived), and it stayed between 31.9 and 42.9 for the rest of the period. "
     "Over January to November market commentary supplied 57.8% of the weight (derived) and operating news 35.3% (derived): the coverage is driven more by the stock than by Arista's own announcements.",
     "S12"),
   P("Most coverage is secondary: of 510 distinct headlines from January to November, 255 came from named trade or business publishers, 243 from aggregator or stock-commentary sites and 12 from issuer releases, filings or wires. "
     "The market is treating Arista as a proxy for AI networking spend. The operating record supports the growth narrative, but the sources used here carry no share-price data, so this briefing does not judge valuation.",
     "S12"),
  ]},
]

take = {
 "position": "We think Arista is the default independent Ethernet supplier for large AI fabrics and will keep outgrowing branded rivals through 2027, but the next leg rests on two customers and on converting $11.4 billion of committed supply: buyers should treat Arista as strategic for the spine and keep a second source at the leaf.",
 "basis": "Third-quarter 2026 revenue up 58.5% at a 44.9% GAAP operating margin and a 49.2% incremental margin (derived); 2027 outlook of about $18.5 billion; two end customers at 26% and 16% of 2025 revenue; $11.4 billion of purchase commitments; third place in AI back-end Ethernet switching behind Celestica and NVIDIA. This is market intelligence, not investment advice.",
 "confidence": "moderate",
 "personas": [
  {"persona": "hyperscale_procurement", "implication": "Arista has already pre-booked its supply: $11.4 billion of non-cancellable purchase commitments, $9.3 billion due within 12 months, cover silicon, memory and board capacity for 2027 deployments. Secure delivery slots now, and write acceptance terms carefully, because Arista's product deferrals rest on contracts with acceptance clauses.", "cites": ["S5", "S13"]},
  {"persona": "institutional_investors", "implication": "The 2027 outlook of about $18.5 billion implies 38%–40% growth at an incremental margin near 49.2%, but 46.9% of third-quarter revenue came out of the opening deferred balance and two customers took 42% of 2025 revenue. Track the deferred balance and purchase commitments together each quarter.", "cites": ["S13", "S1", "S5"]},
  {"persona": "competing_vendors", "implication": "Arista gained two percentage points of AI back-end Ethernet share to rank third behind Celestica and NVIDIA, and its open SU-144 rack design, engineered with AMD, Meta and Microsoft, now targets scale-up. White-box builders compete on price; Arista competes on EOS software and spine depth, so contest the leaf tier.", "cites": ["S14", "S6", "S16"]},
 ]}

inc_q3 = "(1642.4 - 978.2) / (3657.6 - 2308.3)"
unit_economics = {
 "metrics": [
  {"key": "incremental_margin", "label": "Incremental operating margin, third quarter against the same quarter a year earlier", "value": "49.2%", "kind": "derived", "formula": "(1,642.4 - 978.2) / (3,657.6 - 2,308.3)", "cites": ["S1"]},
  {"key": "incremental_margin", "label": "Incremental operating margin, first nine months against a year earlier", "value": "47.0%", "kind": "derived", "formula": "(4,178.2 - 2,823.2) / (9,402.3 - 6,517.9)", "cites": ["S1"]},
  {"key": "incremental_margin", "label": "Incremental gross margin, third quarter against a year earlier", "value": "61.9%", "kind": "derived", "formula": "(2,325.7 - 1,490.2) / (3,657.6 - 2,308.3)", "cites": ["S1"]},
  {"key": "capex_to_sales", "label": "Purchases of property and equipment to revenue, first nine months (1.27% a year earlier)", "value": "1.97%", "kind": "derived", "formula": "184.9 / 9,402.3; a year earlier 82.5 / 6,517.9", "cites": ["S1"]},
  {"key": "capex_to_sales", "label": "Purchases of property, equipment and intangible assets to revenue, full year 2025", "value": "1.33%", "kind": "derived", "formula": "119.5 / 9,005.7", "cites": ["S4"]},
  {"key": "incremental_roic", "label": "Pre-tax incremental return: annualized rise in third-quarter operating income over nine-month capital deployed in plant, inventory and receivables", "value": "~167%", "kind": "estimate", "formula": "(1,642.4 - 978.2) x 4 / (184.9 + 962.8 + 440.9); pre-tax; assumes the quarterly increase persists for a year", "cites": ["S1"]},
  {"key": "customer_funding", "label": "Increase in deferred revenue, first nine months (cash flow statement)", "value": "$1,467.1 million", "kind": "reported", "formula": "", "cites": ["S1"]},
  {"key": "customer_funding", "label": "Share of nine-month capital deployed covered by the deferred revenue increase", "value": "92.4%", "kind": "derived", "formula": "1,467.1 / (184.9 + 962.8 + 440.9)", "cites": ["S1"]},
  {"key": "other", "label": "Non-cancellable purchase commitments at the end of September, against inventory", "value": "3.55 times", "kind": "derived", "formula": "11,400 / 3,209.8", "cites": ["S1", "S5"]},
  {"key": "other", "label": "Deferred revenue, current and non-current, at the end of September", "value": "$6,839.5 million", "kind": "reported", "formula": "", "cites": ["S5"]},
 ],
 "absorption": [
  {"scenario": "Revenue -10% against the third quarter, profit falls at the 49.2% incremental margin", "sales": "$3,291.8 million", "net_income": "$1,462.4 million", "margin": "44.4% (est.)", "kind": "estimate"},
  {"scenario": "Revenue -20% against the third quarter, profit falls at the same margin", "sales": "$2,926.1 million", "net_income": "$1,282.3 million", "margin": "43.8% (est.)", "kind": "estimate"},
  {"scenario": "Revenue -20%, operating expenses held at the third-quarter level and gross margin unchanged (fixed-cost case)", "sales": "$2,926.1 million", "net_income": "$1,177.7 million", "margin": "40.2% (est.)", "kind": "estimate"},
  {"scenario": "2027 outlook case: a quarter of the $18.5 billion outlook at the guided non-GAAP operating margin of about 49%", "sales": "$4,625 million", "net_income": "$2,266.3 million", "margin": "49% (est.)", "kind": "estimate"},
 ],
 "verdict": "On the evidence Arista's growth is strongly value-creating at the operating level: each extra dollar of third-quarter revenue added about 49 cents of operating income, plant spending was 1.97% of nine-month revenue, and customer prepayments covered 92.4% of the capital the growth absorbed (derived). The risk is not capital intensity but commitment: $11.4 billion of non-cancellable purchases sit behind a customer base in which two buyers took 42% of 2025 revenue. No cost of capital appears in the sources, so this briefing makes no accretion claim. The proof would be revenue meeting the 2027 outlook while purchase commitments and inventory grow no faster than deferred revenue.",
 "cites": ["S1", "S5", "S13"],
}

change_view = [
 {"title": "A cloud titan pauses", "text": "Two end customers supplied 42% of 2025 revenue. If revenue fell 10% from the third-quarter level, with profit falling at the 49.2% incremental margin, quarterly income from operations would drop from $1,642.4 million to about $1,462.4 million (estimate), a 44.4% margin; a 20% fall would leave about $1,282.3 million, 43.8%. The margin holds up; the growth narrative and the valuation built on it would not."},
 {"title": "Committed supply outruns demand", "text": "Arista holds $11.4 billion of non-cancellable purchase commitments, 3.55 times its inventory. If demand slipped 20% while operating expenses stayed at the third-quarter level of $683.3 million and gross margin at 63.6%, income from operations would fall to about $1,177.7 million (estimate), a 40.2% margin, before any inventory write-down or supplier liability charge, which the filing lists among gross margin risks."},
 {"title": "White boxes and NVIDIA take the leaf", "text": "Dell'Oro ranks Celestica and NVIDIA tied ahead of Arista in AI back-end Ethernet switching, and Arista's own filing warns that its merchant silicon vendor could sell chips for white boxes. If the largest buyers move more of the leaf and building tiers to white boxes running their own software, as Meta already does inside its buildings, Arista's growth would narrow to the spine, scale-across and campus."},
]

watch = [
 {"when": "Mid-February 2027, fourth-quarter 2026 results", "date": "2027-02-12", "estimated": True, "trigger": "Whether fourth-quarter revenue lands in the $3.9 - $4.0 billion guided range and the year reaches the approximately $13.3 billion outlook, and whether management reaffirms about $18.5 billion for 2027.", "cites": ["S1", "S13"]},
 {"when": "February 2027, annual report for 2026", "date": "2027-02-17", "estimated": True, "trigger": "The 2026 shares of the two largest end customers, against 26% and 16% in 2025, and whether a third customer crosses 10% of revenue, as management suggested one or two might.", "cites": ["S5", "S13"]},
 {"when": "Early March 2027, Dell'Oro fourth-quarter AI back-end switching report", "date": "2027-03-05", "estimated": True, "trigger": "Whether Arista keeps gaining share on Celestica and NVIDIA in AI back-end Ethernet switching after gaining two percentage points in the third quarter.", "cites": ["S14"]},
 {"when": "Early May 2027, first-quarter 2027 results", "date": "2027-05-05", "estimated": True, "trigger": "Whether purchase commitments of $11.4 billion and inventory of $3,209.8 million grow faster than deferred revenue of $6,839.5 million, the early sign of a demand gap.", "cites": ["S1", "S5"]},
 {"when": "During 2027, scale-up Ethernet trials", "date": "2027-12-31", "estimated": True, "trigger": "Customer trials of the Etherlink SU-144 scale-up architecture, which management expects in 2027, ahead of potentially material revenue beginning in 2028.", "cites": ["S6", "S13"]},
]

sv_rows = []
for x in vel:
    r = {"month": x["month"], "raw": x["raw"], "weighted": x["weighted"], "by_theme": {"operating": x["operating"], "market": x["market"], "other": x["other"]}}
    if x["month"] == "2026-05": r["event"] = "First-quarter results"
    if x["month"] == "2026-08": r["event"] = "Second-quarter results"
    if x["month"] == "2026-10": r["event"] = "Rack-scale architectures launched"
    if x["month"] == "2026-11": r["event"] = "Third-quarter results"
    sv_rows.append(r)

figures = [
 {"type": "financials", "title": "Revenue and net income, by quarter",
  "caption": "$ millions, as reported in each quarter's results release (GAAP). The fourth quarter of 2024 and the first three quarters of 2025 are the prior-year columns of the later releases.",
  "labels": {"series": {"sales": "Total revenue", "net_income": "Net income"}, "margin": "net income margin"},
  "cites": ["S1", "S2", "S3", "S4"],
  "rows": [
   {"period": "Q4 2024", "sales": 1930.4, "net_income": 801.0},
   {"period": "Q1 2025", "sales": 2004.8, "net_income": 813.8},
   {"period": "Q2 2025", "sales": 2204.8, "net_income": 888.8},
   {"period": "Q3 2025", "sales": 2308.3, "net_income": 853.0},
   {"period": "Q4 2025", "sales": 2487.8, "net_income": 955.8},
   {"period": "Q1 2026", "sales": 2709.0, "net_income": 1022.9},
   {"period": "Q2 2026", "sales": 3035.7, "net_income": 1212.9},
   {"period": "Q3 2026", "sales": 3657.6, "net_income": 1560.4},
  ]},
 {"type": "unit_economics_bridge", "title": "From margin to capital: Arista's unit economics bridge",
  "caption": "Left: GAAP operating margin on the base, on the increment and blended, third quarters. Centre: capital deployed in the first nine months of 2026 (plant, inventory and receivables) against the deferred revenue increase. Right: income from operations under four scenarios (estimates).",
  "method": "Revenue and income from operations from the third-quarter 2026 release; capital deployed is purchases of property and equipment plus the increases in inventories and accounts receivable in the nine-month cash flow statement. Scenarios move operating income at the third-quarter incremental margin of 49.2%, hold operating expenses and gross margin at third-quarter levels, or apply the 2027 outlook and margin reported by Converge Digest.",
  "labels": {"funding": "Customer prepayments (deferred revenue increase)", "series": {"sales": "Total revenue", "net_income": "Income from operations"}, "margin": "operating margin"},
  "cites": ["S1"],
  "rows": [
   {"panel": "margin", "label": "Q3 2025, base", "value": "42.4%", "kind": "reported"},
   {"panel": "margin", "label": "Year-over-year increment", "value": "49.2%", "kind": "derived"},
   {"panel": "margin", "label": "Q3 2026, blended", "value": "44.9%", "kind": "reported"},
   {"panel": "capital", "role": "capex", "label": "Capital deployed, first nine months of 2026", "value": "$1,588.6 million", "kind": "derived"},
   {"panel": "capital", "role": "funding", "label": "Increase in deferred revenue, first nine months of 2026", "value": "$1,467.1 million", "kind": "reported"},
   {"panel": "absorption", "label": "Q3 2026, actual", "sales": "$3,657.6 million", "net_income": "$1,642.4 million", "margin": "44.9%", "kind": "reported"},
  ]},
 {"type": "where_they_play", "title": "Where Arista plays in an AI data center",
  "caption": "Arista sells switches, routers, software and optics standards into the network layers of the hall and between sites; contract manufacturers build its hardware, Broadcom supplies most of its switching silicon, and it owns no halls, power plant or accelerators.",
  "cites": ["S1", "S3", "S6", "S13", "S15", "S16"],
  "rows": [
   {"area": "rack_row", "role": "plays", "label": "Etherlink SU-144 scale-up rack fabric", "note": "Up to 144 accelerators in a single hop; trials expected in 2027."},
   {"area": "main_distribution", "role": "plays", "label": "Scale-out leaf and spine switching", "note": "Liquid-cooled 7060EX7 switches at 102.4 Tbps each; about 70% of the AI fabric mix."},
   {"area": "campus_backbone", "role": "plays", "label": "Scale-across: 7800 AI spine between buildings and sites", "note": "About 30% of the AI fabric mix; used in Meta's Prometheus aggregation network over 2 km to more than 100 km."},
   {"area": "indoor_trunks", "role": "plays", "label": "XPO liquid-cooled pluggable optics", "note": "Designed to reduce networking racks by up to 75%."},
   {"area": "compute", "role": "adjacent", "label": "Accelerators and servers", "note": "Supplied by others; Arista networks them."},
   {"area": "cooling", "role": "adjacent", "label": "Facility liquid cooling", "note": "Arista designs for a 100 kW to 400 kW direct-liquid-cooling envelope but does not supply the plant."},
   {"area": "power_train", "role": "adjacent", "label": "Power and electrical plant", "note": "Supplied by others."},
   {"area": "building_shell", "role": "adjacent", "label": "Data halls and shells", "note": "Not an Arista business: net property and equipment of $378.8 million."},
  ]},
 {"type": "profit_pool", "title": "Where the money sits in the AI network, and what scale-up and co-packaged optics change",
  "caption": "Latest reported quarter, USD; rows are revenue unless marked operating income, so the bars compare scale, not profit. In this briefing the passive layer is silicon and white-box hardware, active/system is branded network systems and compute is the accelerators the network connects. Right: rack optical capacity per Arista (company estimates).",
  "method": "Arista's quarter ended 30 September 2026; Cisco's first fiscal quarter ended 24 October 2026; Broadcom's third fiscal quarter ended 2 August 2026; NVIDIA's third fiscal quarter ended 25 October 2026; Celestica's quarter ended 30 September 2026.",
  "labels": {"layers": {"passive": "Silicon and white boxes", "active_system": "Branded network systems", "compute": "Accelerators"}, "shift": "Scale-up and co-packaged optics", "per_unit_head": "Rack optical capacity, Pb/s (company estimates)"},
  "cites": ["S1", "S5", "S7", "S9", "S10", "S11", "S13", "S14", "S16"],
  "rows": [
   {"layer": "passive", "item": "Broadcom AI semiconductor revenue, quarter", "value": "$16.7 billion", "unit": "USD", "kind": "reported", "cpo_effect": "Supplies Arista's switching chips and could sell merchant silicon for white boxes"},
   {"layer": "passive", "item": "Celestica Hardware Platform Solutions revenue, quarter", "value": "$2.3 billion", "unit": "USD", "kind": "reported", "cpo_effect": "Tied for first in AI back-end Ethernet switch sales in the third quarter"},
   {"layer": "active_system", "item": "Arista income from operations, quarter", "value": "$1,642.4 million", "unit": "USD", "kind": "reported", "cpo_effect": "Etherlink SU-144 takes Arista inside the rack; trials in 2027, potentially material revenue from 2028"},
   {"layer": "active_system", "item": "Cisco Networking product revenue, quarter", "value": "$11,132 million", "unit": "USD", "kind": "reported", "cpo_effect": ""},
   {"layer": "compute", "item": "NVIDIA Data Center revenue, quarter", "value": "$107.6 billion", "unit": "USD", "kind": "reported", "cpo_effect": "NVIDIA also tied for first in AI back-end Ethernet switching"},
   {"layer": "active_system", "item": "Rack optical capacity, OSFP-based designs today", "value": "about 1.6 (company est.)", "unit": "Pb/s", "kind": "company_estimate", "cpo_effect": ""},
   {"layer": "active_system", "item": "Rack optical capacity, XPO and open co-packaged or near-packaged optics", "value": "about 6.5 (company est.)", "unit": "Pb/s", "kind": "company_estimate", "cpo_effect": "Pluggables remain central; open co-packaged optics opportunity in 2028–2030"},
   {"layer": "active_system", "item": "Arista networking content per accelerator or per megawatt", "value": "Arista discloses no networking content per accelerator or per megawatt", "unit": "USD", "kind": "unsized", "cpo_effect": ""},
  ]},
 {"type": "peers", "title": "Peers by layer",
  "caption": "Latest reported quarter, year-over-year growth in reporting currency (all USD). Layers: passive here means silicon and white-box hardware; active/system means branded network systems. Fiscal periods and segment definitions differ, so the comparison is not like for like.",
  "method": "Reported growth from each company's release. Cisco is its Networking product line; HPE is its Networking segment, built largely on Juniper; Broadcom is AI semiconductor revenue; Celestica is Hardware Platform Solutions; NVIDIA is its Compute & Networking segment, which does not report networking separately.",
  "labels": {"layers": {"passive": "Silicon and white boxes", "active_system": "Branded network systems"}},
  "cites": ["S1", "S7", "S8", "S9", "S10", "S11"],
  "rows": [
   {"company": "Arista", "segment": "Company", "layer": "active_system", "currency": "USD", "growth": 58.5, "growth_basis": "reported", "revenue": "$3.66 billion", "note": "Third quarter of 2026; GAAP operating margin 44.9%"},
   {"company": "Cisco", "segment": "Networking product revenue", "layer": "active_system", "currency": "USD", "growth": 43, "growth_basis": "reported", "revenue": "$11,132 million", "note": "First fiscal quarter; total revenue $18.5 billion, up 24%"},
   {"company": "HPE", "segment": "Networking", "layer": "active_system", "currency": "USD", "growth": 12.3, "growth_basis": "reported", "revenue": "$3.1 billion", "note": "Fourth fiscal quarter; operating profit margin 22.1%"},
   {"company": "Broadcom", "segment": "AI semiconductor revenue", "layer": "passive", "currency": "USD", "growth": 221, "growth_basis": "reported", "revenue": "$16.7 billion", "note": "Third fiscal quarter; Arista's predominant switching-silicon supplier"},
   {"company": "Celestica", "segment": "Hardware Platform Solutions", "layer": "passive", "currency": "USD", "growth": 70, "growth_basis": "reported", "revenue": "$2.3 billion", "note": "Third quarter of 2026; revenue given as approximate; CCS segment $4.87 billion, up 102%"},
   {"company": "NVIDIA", "segment": "Compute & Networking", "layer": "passive", "currency": "USD", "growth": 108, "growth_basis": "reported", "revenue": "$106.0 billion", "note": "Third fiscal quarter; segment includes accelerators"},
  ]},
 {"type": "signal_velocity", "title": "Signal velocity, weighted",
  "caption": "Tier-weighted operating signal against tier-weighted market commentary, per month, January to November 2026; raw distinct-headline counts and the unclassed remainder in the data table. December is excluded because the window holds only its first days.",
  "method": "Each distinct headline is weighted by source tier: issuer or partner release, SEC filing or newswire 1.0, named trade or business publisher 0.6, social, aggregator or stock-commentary site 0.25. Each is classed by theme from its headline: operating (contracts, capacity, products, results), market commentary (share price, ratings, analysts) or other.",
  "cites": ["S12"],
  "rows": sv_rows},
]

sources = [
 {"id": "S1", "title": "Arista Networks third quarter 2026 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1596532/000159653226000252/ex991q326-earningsrelease.htm", "date": "2026-11-03", "tier": "VRF", "used_for": "Third-quarter and nine-month 2026 results, margins, balance sheet, cash flows and fourth-quarter guidance"},
 {"id": "S2", "title": "Arista Networks second quarter 2026 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1596532/000159653226000174/ex991q226-earningsrelease.htm", "date": "2026-08-04", "tier": "VRF", "used_for": "Second-quarter 2026 and 2025 results"},
 {"id": "S3", "title": "Arista Networks first quarter 2026 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1596532/000159653226000074/ex991q126-earningsrelease.htm", "date": "2026-05-05", "tier": "VRF", "used_for": "First-quarter 2026 and 2025 results, operating cash flow, XPO optics"},
 {"id": "S4", "title": "Arista Networks fourth quarter and full year 2025 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1596532/000159653226000010/ex991q425-earningsrelease.htm", "date": "2026-02-12", "tier": "VRF", "used_for": "Fourth-quarter and full-year 2025 and 2024 results and cash flows"},
 {"id": "S5", "title": "Arista Networks quarterly report for the period ended 30 September 2026 (Form 10-Q)", "url": "https://www.sec.gov/Archives/edgar/data/1596532/000159653226000254/anet-20260930.htm", "date": "2026-11-04", "tier": "VRF", "used_for": "Deferred revenue and performance obligations, purchase commitments, customer concentration, geography, gross margin and R&D drivers, liquidity, merchant silicon reliance"},
 {"id": "S6", "title": "Arista press release: Arista Announces Rack-Scale Architectures for Scale-Up and Scale-Out AI Fabrics", "url": "https://www.arista.com/en/company/news/press-release/24818-pr-20261007", "date": "2026-10-07", "tier": "VRF", "used_for": "Etherlink SU-144 and the engineering partners"},
 {"id": "S7", "title": "Cisco first quarter fiscal 2027 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/858877/000085887726000170/exhibit991pressrelease-q1f.htm", "date": "2026-11-12", "tier": "VRF", "used_for": "Networking product revenue and growth, AI infrastructure outlook"},
 {"id": "S8", "title": "HPE fiscal 2026 fourth quarter results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1645590/000164559026000097/ex-991x11232026x8k.htm", "date": "2026-11-23", "tier": "VRF", "used_for": "Networking segment revenue, growth and margin"},
 {"id": "S9", "title": "Broadcom third quarter fiscal 2026 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1730168/000173016826000076/avgo-08022026x8kxex99.htm", "date": "2026-09-02", "tier": "VRF", "used_for": "AI semiconductor revenue and growth"},
 {"id": "S10", "title": "Celestica third quarter 2026 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1030894/000103089426000049/cls-20260930prcondensedfs.htm", "date": "2026-10-26", "tier": "VRF", "used_for": "Hardware Platform Solutions and CCS revenue, 2027 outlook"},
 {"id": "S11", "title": "NVIDIA CFO commentary on third quarter fiscal 2027 results (Form 8-K exhibit 99.2)", "url": "https://www.sec.gov/Archives/edgar/data/1045810/000104581026000088/q3fy27cfocommentary.htm", "date": "2026-11-17", "tier": "VRF", "used_for": "Compute & Networking segment and Data Center revenue"},
 {"id": "S12", "title": "Faraday evidence pack for Arista Networks, weighted signal computation", "url": "faraday:evidence-pack/d0497c36-3f26-46ec-b9a4-3e67d7eb6387", "date": "2026-12-05", "tier": "VRF", "used_for": "Weighted signal velocity and headline counts"},
 {"id": "S13", "title": "Converge Digest: Arista Targets $18.5B in 2027 as AI Networking Expands", "url": "https://convergedigest.com/arista-q3-2026-ai-networking-2027-outlook/", "date": "2026-11-04", "tier": "SRC", "used_for": "2026 and 2027 outlook, AI fabric and campus targets, fabric mix, customer concentration comment, prior-quarter purchase commitments, optics and scale-up timing"},
 {"id": "S14", "title": "Converge Digest: Dell'Oro: Back-End Ethernet Switch Sales More Than Double", "url": "https://convergedigest.com/delloro-ai-back-end-ethernet-switch-sales-3q26-1-6t/", "date": "2026-11-30", "tier": "SRC", "used_for": "AI back-end Ethernet switch vendor ranking and share gain"},
 {"id": "S15", "title": "Converge Digest: Meta Details Prometheus Architecture Aims for 1 Million GPUs", "url": "https://convergedigest.com/meta-prometheus-million-gpu-800g-ethernet-supercluster/", "date": "2026-10-20", "tier": "SRC", "used_for": "Arista 7800 in Meta's backend aggregation network; Meta's own building fabrics"},
 {"id": "S16", "title": "Converge Digest: Arista Extends Ethernet With 144-XPU Scale-Up Architecture", "url": "https://convergedigest.com/arista-etherlink-su-144-ethernet-ai-scale-up/", "date": "2026-10-08", "tier": "SRC", "used_for": "SU-144 design, 7060EX7 switches, cooling envelope and rack optical capacity"},
 {"id": "S17", "title": "NVIDIA third quarter fiscal 2027 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1045810/000104581026000088/q3fy27pr.htm", "date": "2026-11-17", "tier": "VRF", "used_for": "Meta's planned expanded deployment of NVIDIA Spectrum-X networking"},
]

def D(value, formula, *inputs):
    return {"value": value, "formula": formula, "inputs": [{"value": v, "source": s} for v, s in inputs]}
def I(src, *xs):
    return [(x, src) for x in xs]
def nums(expr, src):
    return [(t, src) for t in sorted(set(re.findall(r"\d+(?:\.\d+)?", expr))) if t != "0"]

q3 = I("S1", "1,642.4", "978.2", "3,657.6", "2,308.3")
cap = "(184.9 + 962.8 + 440.9)"; capi = I("S1", "184.9", "962.8", "440.9")
o_sum = " + ".join("%g" % x["operating"] for x in vel)
m_sum = " + ".join("%g" % x["market"] for x in vel)
w_sum = " + ".join("%g" % x["weighted"] for x in vel)
derived = [
 D("49.2%", inc_q3, *q3),
 D("$664.2 million", "1642.4 - 978.2", *I("S1", "1,642.4", "978.2")),
 D("$1,349.3 million", "3657.6 - 2308.3", *I("S1", "3,657.6", "2,308.3")),
 D("61.9%", "(2325.7 - 1490.2) / (3657.6 - 2308.3)", *I("S1", "2,325.7", "1,490.2", "3,657.6", "2,308.3")),
 D("47.0%", "(4178.2 - 2823.2) / (9402.3 - 6517.9)", *I("S1", "4,178.2", "2,823.2", "9,402.3", "6,517.9")),
 D("47.2%", "(1378.0 - 986.2) / (3035.7 - 2204.8)", *I("S2", "1,378.0", "986.2", "3,035.7", "2,204.8")),
 D("42.5%", "(1157.8 - 858.8) / (2709.0 - 2004.8)", *I("S3", "1,157.8", "858.8", "2,709.0", "2,004.8")),
 D("1.97%", "184.9 / 9402.3", *I("S1", "184.9", "9,402.3")),
 D("1.27%", "82.5 / 6517.9", *I("S1", "82.5", "6,517.9")),
 D("1.33%", "119.5 / 9005.7", *I("S4", "119.5", "9,005.7")),
 D("$1,588.6 million", "184.9 + 962.8 + 440.9", *capi),
 D("92.4%", f"1467.1 / {cap}", *(I("S1", "1,467.1") + capi)),
 D("$2,656.8 million", "(1642.4 - 978.2) * 4", *I("S1", "1,642.4", "978.2")),
 D("~167%", f"(1642.4 - 978.2) * 4 / {cap}", *(I("S1", "1,642.4", "978.2") + capi)),
 D("$14,359.0 million", "2288.1 + 12070.9", *I("S1", "2,288.1", "12,070.9")),
 D("42.7%", "1560.4 / 3657.6", *I("S1", "1,560.4", "3,657.6")),
 D("13.3%", "486.9 / 3657.6", *I("S1", "486.9", "3,657.6")),
 D("$3,897.7 million", "13300 - 9402.3", ("$13.3B", "S13"), ("9,402.3", "S1")),
 D("37.8%", "7 / 18.5", ("$7 billion", "S13"), ("$18.5 billion", "S13")),
 D("42%", "26 + 16", ("26%", "S5"), ("16%", "S5")),
 D("46.9%", "1715.0 / 3657.6", ("1,715.0", "S5"), ("3,657.6", "S1")),
 D("3.55 times", "11400 / 3209.8", ("$11.4 billion", "S5"), ("3,209.8", "S1")),
 D("$11,890.1 million", "2487.8 + 2709.0 + 3035.7 + 3657.6", ("2,487.8", "S4"), ("2,709.0", "S3"), ("3,035.7", "S2"), ("3,657.6", "S1")),
 D("95.9%", "11400 / (2487.8 + 2709.0 + 3035.7 + 3657.6)", ("$11.4 billion", "S5"), ("2,487.8", "S4"), ("2,709.0", "S3"), ("3,035.7", "S2"), ("3,657.6", "S1")),
 D("3.04 times", "11132 / 3657.6", ("11,132", "S7"), ("3,657.6", "S1")),
 D("12.3 times", "42.9 / 3.5", ("42.9", "S12"), ("3.5", "S12")),
 D("6.0 times", "34.15 / 5.7", ("34.15", "S12"), ("5.7", "S12")),
 D("57.8%", f"({m_sum}) / ({w_sum})", *(nums(m_sum, "S12") + nums(w_sum, "S12"))),
 D("35.3%", f"({o_sum}) / ({w_sum})", *(nums(o_sum, "S12") + nums(w_sum, "S12"))),
 D("$3,291.8 million", "3657.6 * 0.9", ("3,657.6", "S1")),
 D("$1,462.4 million", f"1642.4 - 3657.6 * 0.1 * {inc_q3}", *q3),
 D("44.4% (est.)", f"(1642.4 - 3657.6 * 0.1 * {inc_q3}) / (3657.6 * 0.9)", *q3),
 D("$2,926.1 million", "3657.6 * 0.8", ("3,657.6", "S1")),
 D("$1,282.3 million", f"1642.4 - 3657.6 * 0.2 * {inc_q3}", *q3),
 D("43.8% (est.)", f"(1642.4 - 3657.6 * 0.2 * {inc_q3}) / (3657.6 * 0.8)", *q3),
 D("$1,177.7 million", "3657.6 * 0.8 * 0.636 - 683.3", ("3,657.6", "S1"), ("63.6%", "S1"), ("683.3", "S1")),
 D("40.2% (est.)", "(3657.6 * 0.8 * 0.636 - 683.3) / (3657.6 * 0.8)", ("3,657.6", "S1"), ("63.6%", "S1"), ("683.3", "S1")),
 D("$4,625 million", "18500 / 4", ("$18.5 billion", "S13")),
 D("33.5%", "683.3 / 512.0 - 1", *I("S1", "683.3", "512.0")),
 D("$107.6 billion", "107.6", ("$107.6", "S11")),
 D("$106.0 billion", "106.0", ("$106.0", "S11")),
 D("$2,266.3 million", "18500 / 4 * 0.49", ("$18.5 billion", "S13"), ("~49%", "S13")),
]

spec = {
 "company_uid": "cmp_f079794faabdcde0",
 "title": "Arista Networks: the Ethernet toll on AI, paid in advance",
 "subtitle": "Third-quarter revenue rose 58.5% at a 44.9% operating margin; customers prepay, suppliers are pre-booked, and two buyers carry most of the risk.",
 "punchline": punchline, "tier": "standard", "as_of": "2026-12-05", "byline": "Faraday Intelligence",
 "thesis": thesis, "logo": None, "tiles": tiles, "sections": sections, "figures": figures, "take": take,
 "unit_economics": unit_economics, "change_view": change_view, "watch": watch, "sources": sources,
 "derived": derived,
 "change_log": "v1, 2026-12-05: spec written from BL4 evidence pack d0497c36-3f26-46ec-b9a4-3e67d7eb6387 and SEC EDGAR primary documents fetched the same day.",
}

# Identity entries: release tables print bare millions, so every "$N million" written in the text is restated once
# against the first source that prints N bare (mirrors the validator's NUM_RE: no letters glued after the number).
NUM = re.compile(r"\$\s?(\d{1,3}(?:,\d{3})+|\d+)(\.\d+)?\s?million")
def keys(t):
    out = set()
    for m in re.finditer(r"(?<![A-Za-z0-9_.,])(\d{1,3}(?:,\d{3})+|\d+)(\.\d+)?(?![\d.,]?\d)(?![A-Za-z_])(?!\s?(?:[Mm]illion|[Bb]illion|[Tt]rillion|[Tt]housand|bn|mn|tn|[BMKTkx]\b|%))", t):
        out.add(float(m.group(1).replace(",", "") + (m.group(2) or "")))
    return out
src_keys = {k: keys(v) for k, v in ev.items() if not k.startswith("_")}
have = {x["value"] for x in derived}
texts = json.dumps({k: v for k, v in spec.items() if k not in ("derived", "sources")}, ensure_ascii=False)
order = ["S1", "S5", "S2", "S3", "S4", "S7", "S8", "S9", "S10", "S11", "S13", "S14", "S15", "S16", "S17", "S6", "S12"]
for m in NUM.finditer(texts):
    val = f"${m.group(1)}{m.group(2) or ''} million"
    if val in have: continue
    n = float(m.group(1).replace(",", "") + (m.group(2) or ""))
    for sid in order:
        if n in src_keys[sid]:
            derived.append(D(val, m.group(1).replace(",", "") + (m.group(2) or ""), (m.group(1) + (m.group(2) or ""), sid)))
            have.add(val)
            break
    else:
        print("NO IDENTITY SOURCE for", val)
json.dump(spec, open(f"{d}/spec.json", "w"), ensure_ascii=False, indent=1)
print("derived", len(derived))
