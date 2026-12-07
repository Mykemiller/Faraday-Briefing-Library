import json, re, sys
d = sys.argv[1]
ev = json.load(open(f"{d}/evidence.json"))
vel = json.load(open(f"{d}/raw/velocity.json"))["rows"]
P = lambda text, *cites: {"text": text, "cites": list(cites)}

thesis = ("GE Vernova has become a gatekeeper for data center power. Its gas turbine backlog plus slot reservations reached 122 GW in the third quarter of 2026, "
  "total backlog reached $196.7 billion, and customers paid it $19.5 billion in advance in nine months, 13.6 times its capital spending (derived). "
  "Power earned 53.7% on each added dollar of sales (derived), mostly from price. The open question is how much of that pricing survives once its factories catch up.")

punchline = ("Data center developers are paying GE Vernova in advance to hold turbine slots it has not yet built; that cash funds its factories, "
  "and price, not volume, is driving the margin.")

tiles = [
 {"value": "$196.7 billion", "label": "Remaining performance obligation (backlog) at 30 September 2026, up 45% in a year; equipment $104,054 million, services $92,667 million. Firm, non-cancellable orders only", "cites": ["S2"]},
 {"value": "122 GW", "label": "Gas Power equipment backlog (64 GW) plus slot reservation agreements (58 GW) at the end of the third quarter of 2026; GE Vernova expects at least 130 GW by year-end", "cites": ["S1"]},
 {"value": "53.7%", "label": "Power segment incremental EBITDA margin, third quarter of 2026 against a year earlier (derived: $646 million of added EBITDA on $1,204 million of added revenue), against a 13.4% base", "cites": ["S1"]},
 {"value": "$19.5 billion", "label": "Cash inflow from contract liabilities in the first nine months of 2026, mainly down payments on orders and slot reservation agreements; 13.6 times capital spending of $1,430 million (derived)", "cites": ["S2"]},
]

sections = [
 {"heading": "The order book: slots, backlog and data center orders",
  "kicker": "Customers are queuing for gas turbines years ahead and paying to hold their place, while grid equipment orders tied to data centers have more than doubled.",
  "paragraphs": [
   P("GE Vernova's order intake has outrun its revenue all year. Third-quarter orders were $29.3 billion, up 96% organically, against revenue of $12.6 billion. "
     "Power took $21.8 billion of the orders, up 178% organically, on 55 heavy-duty gas turbines, including 21 HA turbines, and 57 aeroderivative turbines. "
     "Backlog, which GE Vernova reports as its remaining performance obligation, reached $196.7 billion at 30 September 2026, against $150 billion at the end of 2025 and $135.3 billion a year earlier. "
     "The chief executive expects it to exceed $200 billion in the fourth quarter.", "S1", "S2", "S5"),
   P("The gas business runs on two kinds of commitment. Firm orders sit in backlog; slot reservation agreements hold a place in the production queue and convert to orders later. "
     "Combined, they grew from 62 GW at the end of the third quarter of 2025 to 83 GW at year-end, 100 GW in March, 116 GW in June and 122 GW in September 2026. "
     "In the third quarter GE Vernova signed 11 GW of new contracts, 8 GW of them reservations, converted 13 GW of reservations into orders and shipped 5 GW; "
     "backlog rose from 53 to 64 GW and reservations fell from 63 to 58 GW. It now expects at least 130 GW by the end of 2026.", "S1", "S3", "S4", "S5"),
   P("New gas commitments slowed in the second half. Signings were 24 GW in the fourth quarter of 2025, 21 GW in the first quarter of 2026 and 20 GW in the second, then 11 GW in the third. "
     "Gas Turbine World read the third quarter the same way: commitments grew more slowly than earlier in the year, while production climbs toward 30 GW a year by 2030. "
     "The slowdown is in signings, not in the stock of work: conversions of reservations into firm orders accelerated, from 6 GW in the first quarter to 10 GW and then 13 GW.", "S1", "S3", "S4", "S5", "S18"),
   P("Data centers are visible in both main segments. In the first quarter Electrification booked $2.4 billion of equipment orders to support data centers, more than in all of 2025, "
     "and by the end of June its data center orders exceeded $5 billion for the year, more than double the 2025 total. GE Vernova does not report data center gas turbine orders. "
     "CNBC reported that roughly 20% of the gas power order book now goes to AI and data center applications, with Amazon, Google, Microsoft and Oracle queuing for turbines; that share is a secondary report, not a company disclosure.", "S3", "S4", "S14"),
   P("The counterparties are increasingly energy companies building power for data centers. Chevron signed a 20-year power purchase agreement with Microsoft in the second quarter to provide 2.67 gigawatts of behind-the-meter power for a data center in West Texas; "
     "trade reports say the plant uses GE Vernova 7HA turbines. Chevron, GE Vernova and Engine No. 1 are also developing power projects around seven 7HA turbines with a potential of up to 4 GW by 2027, a ceiling rather than a commitment. "
     "No source gives the value of any single data center turbine order.", "S6", "S14", "S15", "S21"),
  ]},
 {"heading": "The numbers",
  "kicker": "Revenue is growing in the high teens organically, but adjusted EBITDA has more than doubled, and cash flow has risen far faster than both.",
  "paragraphs": [
   P("Third-quarter revenue was $12,642 million, up 27%, or 18% organically, and adjusted EBITDA was $1,943 million, a 15.4% margin against 8.1% a year earlier. "
     "Net income was $1,289 million. Net income figures earlier in the year are distorted by one-off items: a $3,992 million pre-tax gain on remeasuring Prolec GE in the first quarter of 2026 and a $2.9 billion tax benefit in the fourth quarter of 2025. "
     "Adjusted EBITDA is therefore the cleaner measure of trend, and the financials figure uses it.", "S1", "S5"),
   P("Power is the profit engine. In the third quarter it earned $1,297 million of segment EBITDA on $6,067 million of revenue, a 21.4% margin, up from 13.4%; GE Vernova attributes the gain mainly to favorable pricing and higher volume at Gas Power, partly offset by inflation. "
     "Electrification earned $739 million on $3,862 million, 19.1%, with revenue up 51% including Prolec GE and 16% organically. "
     "Wind earned $72 million, a 2.6% margin, after losses in the first half. Power produced 61.5% of segment EBITDA in the quarter (derived).", "S1"),
   P("Cash is arriving ahead of revenue. Operating cash flow was $16,737 million in the first nine months, against $2,508 million a year earlier, and free cash flow $15,307 million. "
     "The quarterly report attributes most of the increase to contract liabilities: down payments on orders and slot reservation agreements at Power and down payments at Electrification. "
     "Cash, cash equivalents and restricted cash rose to $16,764 million from $8,848 million at the end of 2025, even after $5,296 million of share repurchases and $4,877 million of net cash paid for businesses.", "S1", "S2"),
   P("Guidance has risen at every quarter. GE Vernova began 2026 expecting revenue of $44-$45 billion and free cash flow of $5.0-$5.5 billion; it now expects revenue of $46.5-$47.5 billion, an adjusted EBITDA margin of 13.5%-14.5% and free cash flow of $16-$17 billion. "
     "Power is guided to 19%-21% organic revenue growth with a 19%-21% segment EBITDA margin. The outlook it set in January for 2028 is revenue of $56 billion and an adjusted EBITDA margin of 20%.", "S1", "S5"),
  ]},
 {"heading": "Unit economics: a 53.7% incremental margin in Power",
  "kicker": "Each added dollar of Power revenue is earning about four times the old margin, and customers are paying for the capacity before it is built.",
  "paragraphs": [
   P("On GE Vernova's own segment figures, the added volume is far more profitable than the base. Power added $1,204 million of third-quarter revenue against a year earlier and $646 million of segment EBITDA, "
     "an incremental margin of 53.7% (derived), against a 13.4% margin in the third quarter of 2025. Over nine months the figure is 49.0% (derived). "
     "Electrification earned 47.7% on its added organic revenue in the quarter (derived), and the company as a whole 42.3% on adjusted EBITDA (derived).", "S1"),
   P("Increments of that size come from price rather than volume. GE Vernova shipped 5.3 gas turbine gigawatts in the third quarter against 4.0 a year earlier, while Power revenue rose 25%; "
     "it names favorable pricing first among the drivers of Power's margin. GE Vernova says equipment margin in backlog expanded six points during 2025, and CNBC reported gas turbine prices up about 300% in three years. "
     "The orders GE Vernova booked in 2025 and 2026 at those prices are what it will deliver in 2027 and 2028.", "S1", "S2", "S5", "S14"),
   P("Capital intensity is low. Additions to property, plant and equipment were $1,430 million in the first nine months, 4.3% of revenue, against 2.24% a year earlier (derived), and $1,277 million in 2025, 3.35% (derived). "
     "GE Vernova has committed $6 billion of capex from 2025 through 2028, including $1 billion for Prolec GE, about $1.5 billion a year, or 2.7% of its 2028 revenue outlook (estimate). "
     "It plans to raise annual gas turbine output to 20 GW in the third quarter of 2026, 24 GW in 2028 and 30 GW in 2030.", "S1", "S2", "S3", "S5"),
   P("Customers are funding the build many times over. Contract liabilities produced a $19.5 billion cash inflow in the first nine months, 13.6 times capex (derived). "
     "Power's equipment and other service agreement liabilities rose to $31,173 million from $14,550 million, an increase of $16,623 million (derived). "
     "This is the clearest evidence that buyers will pay to secure turbines years ahead, and it shifts much of the working capital burden of the build from GE Vernova to its customers.", "S2"),
   P("A rough incremental return is high on any reasonable basis. Annualizing the third-quarter rise in operating income, taxing it at the quarter's 27.7% effective rate (derived) and dividing by the nine months' capex plus the $4,877 million of net cash paid for businesses gives about 47.2% (estimate). "
     "On net capital, after customer deposits, the return cannot be calculated because the capital is negative. GE Vernova's filings give no cost of capital, so this briefing makes no formal claim about value creation.", "S1", "S2"),
  ]},
 {"heading": "Where GE Vernova plays: generation, grid and the data hall",
  "kicker": "GE Vernova sells power plants, the grid that carries the power and, increasingly, equipment inside the data center fence, and it is buying more of the grid layer.",
  "paragraphs": [
   P("GE Vernova supplies the power before it reaches the building. Power sells heavy-duty and aeroderivative gas turbines, nuclear and hydro equipment and services; Electrification sells transformers and switchgear through Power Transmission, "
     "substations and high-voltage direct current systems through Grid Systems Integration, and power conversion, storage and grid software. Its filings describe no servers, networking or cooling products.", "S2"),
   P("Behind-the-meter generation brings the turbines onto the data center campus. A Silicon Report summary of MIT Technology Review reporting counts over 100 announced behind-the-meter gas plants with 115+ GW of planned US capacity, "
     "and says GE Vernova and Siemens Energy are supply-constrained with order books for 2026–2028 effectively sold out. GE Vernova Hitachi Nuclear Energy and Blue Energy have agreed to advance a 2.5 GW gas-plus-nuclear plant in Texas, aiming for an investment decision in 2027.", "S17", "S19"),
   P("GE Vernova is moving inside the fence. In August 2026 it announced a medium-voltage uninterruptible power supply that protects data center power before the step-down to low voltage; DCD reports first commercial shipments are expected in mid-2027. "
     "That puts GE Vernova into a product category held by electrical suppliers such as Eaton, Schneider Electric and Vertiv.", "S16"),
   P("Acquisitions are deepening the grid layer. GE Vernova bought the remaining half of Prolec GE, a North American transformer maker with about 10,000 employees, for $5.2 billion in February 2026; Prolec GE added $5.0 billion of backlog. "
     "In October it agreed to buy Trench Group, a maker of bushings, instrument transformers and coils, for approximately 8.0 billion Euros, $9.0 billion, funded equally from cash and debt and expected to close in late 2027.", "S1", "S2"),
  ]},
 {"heading": "The profit pool and on-site power",
  "kicker": "",
  "paragraphs": [
   P("GE Vernova earns more in generation than any of the peers in this briefing earn in their comparable businesses. Power's $1,297 million of third-quarter segment EBITDA compares with $582 million for Cummins Power Systems and $225.4 million of operating income at Bloom Energy. "
     "In grid equipment, Electrification's $739 million compares with €1,468 million at Siemens Smart Infrastructure and $1,243 million at Eaton's Electrical Americas. "
     "None of these businesses serves only data centers, so the figure compares business sizes, not data center wallets.", "S1", "S7", "S9", "S11", "S12"),
   P("On-site power changes who buys the turbine. When a data center generates its own power, the buyer is a developer or an oil major rather than a utility, and the alternatives include engines from Caterpillar and Cummins and fuel cells from Bloom Energy as well as gas turbines. "
     "No source gives GE Vernova's equipment content per megawatt of data center capacity, so that cell is left unsized; it would need data center order value and the megawatts it serves.", "S10", "S11", "S12", "S19"),
  ]},
 {"heading": "Against the peer set",
  "kicker": "GE Vernova's organic growth sits near the middle of both layers; what sets it apart is the size of its backlog relative to sales.",
  "paragraphs": [
   P("In power generation, GE Vernova's Power segment grew 25% organically in the third quarter. Caterpillar's Power & Energy segment grew 18%, Cummins Power Systems 15% and Bloom Energy 138.1%, from a much smaller base. "
     "In grid and electrical equipment, Electrification grew 16% organically against 18.8% for Schneider Electric's Energy Management, 15% on a comparable basis for Siemens Smart Infrastructure and 22% organically for Eaton's Electrical Americas.", "S1", "S7", "S8", "S9", "S10", "S11", "S12"),
   P("The closest competitors in large gas turbines, Siemens Energy and Mitsubishi Heavy Industries, and in high-voltage grid equipment, Hitachi Energy and ABB, are not charted because their comparable figures are not in this briefing's evidence. "
     "Transformer Magazine reports that transformer, switchgear and HVDC demand supports order growth at GE Vernova, Siemens Energy, ABB and Hitachi Energy alike. "
     "GE Vernova's distinction is duration: backlog equals about 4.47 years of trailing four-quarter revenue (derived), and equipment backlog about 4.0 years of trailing equipment revenue (derived).", "S1", "S2", "S3", "S4", "S5", "S20"),
  ]},
 {"heading": "Market dynamics",
  "kicker": "Coverage of GE Vernova rose sharply from April and peaked in August; market commentary's share of it rose with the price debate over data center spending.",
  "paragraphs": [
   P("The Faraday evidence pack holds 596 distinct headlines about GE Vernova from January to November 2026, 41 of them from tier-one sources such as its own releases and SEC filings. "
     "Weighted volume rose from 8.05 in January to a peak of 60.5 in August, the month of the medium-voltage UPS launch, then eased to 39.7 in October, the month of third-quarter results and the Trench Group agreement, and 35 in November.", "S13"),
   P("Operating news took 59.5% of the weighted total over the eleven months and market commentary 31.5% (derived). Commentary's share peaked at 43.1% in August (derived). "
     "This briefing draws no conclusion about valuation; the operating record, rising backlog, margins and cash, has not yet shown any of the weakness the commentary debates.", "S13"),
  ]},
]

take = {
 "position": "We think GE Vernova is the main bottleneck supplier of gas generation for data center power, with pricing power that its customers are paying for in advance; judge it on whether Power holds a segment EBITDA margin near 20% once annual output reaches 24 GW in 2028 and slot reservations turn into deliveries at today's prices.",
 "basis": "Gas Power backlog plus slot reservations of 122 GW; a Power incremental EBITDA margin of 53.7% in the third quarter (derived) against a 13.4% base; a $19.5 billion contract liabilities inflow in nine months, 13.6 times capex (derived); backlog of $196.7 billion. This is market intelligence, not investment advice.",
 "confidence": "moderate",
 "personas": [
  {"persona": "hyperscale_procurement", "implication": "Turbine capacity is rationed by queue position. Backlog plus reservations of 122 GW equals about 6.1 years of the 20 GW annual output GE Vernova targets for 2026 (derived), and reservations require down payments. Buyers who need gas generation before 2030 should secure slots now, and should treat Electrification's book-to-bill of about 1.4 as a sign that transformers and switchgear are tight too.", "cites": ["S1", "S2", "S3"]},
  {"persona": "institutional_investors", "implication": "Margin expansion is coming from price on a pre-funded backlog: Power earned 53.7% on added third-quarter revenue (derived) and guidance for free cash flow rose to $16-$17 billion. The risks are a pause in signings, which slowed to 11 GW in the third quarter, and pricing normalizing as output rises toward 30 GW in 2030. Watch slot conversions and Power margins against the 22% outlook for 2028.", "cites": ["S1", "S3", "S5", "S18"]},
  {"persona": "competing_vendors", "implication": "GE Vernova is extending from turbines into the grid and the data hall: Prolec GE for transformers, the $9.0 billion Trench Group deal for high-voltage components and a medium-voltage UPS from mid-2027. Vendors of switchgear and UPS should expect it to bundle power and grid equipment with turbine slots; engine and fuel cell makers gain from its sold-out queue, as Bloom Energy's 138.1% growth suggests.", "cites": ["S1", "S2", "S12", "S16"]},
 ],
}

unit_economics = {
 "metrics": [
  {"key": "incremental_margin", "label": "Power incremental segment EBITDA margin, third quarter of 2026 against a year earlier", "value": "53.7%", "kind": "derived", "formula": "(1,297 - 651) / (6,067 - 4,863); the third-quarter 2025 margin was 13.4%", "cites": ["S1"]},
  {"key": "incremental_margin", "label": "Power incremental segment EBITDA margin, first nine months of 2026", "value": "49.0%", "kind": "derived", "formula": "(3,139 - 1,954) / (16,516 - 14,097)", "cites": ["S1"]},
  {"key": "incremental_margin", "label": "Electrification incremental organic segment EBITDA margin, third quarter of 2026", "value": "47.7%", "kind": "derived", "formula": "(521 - 332) / (2,914 - 2,518), organic figures excluding Prolec GE", "cites": ["S1"]},
  {"key": "incremental_margin", "label": "Company incremental adjusted EBITDA margin, third quarter of 2026", "value": "42.3%", "kind": "derived", "formula": "(1,943 - 811) / (12,642 - 9,969)", "cites": ["S1"]},
  {"key": "capex_to_sales", "label": "Additions to property, plant and equipment to revenue, first nine months of 2026", "value": "4.3%", "kind": "derived", "formula": "1,430 / 33,084; a year earlier 606 / 27,112 = 2.24%", "cites": ["S1", "S2"]},
  {"key": "capex_to_sales", "label": "Additions to property, plant and equipment to revenue, 2025", "value": "3.35%", "kind": "derived", "formula": "1,277 / 38,068", "cites": ["S5"]},
  {"key": "capex_to_sales", "label": "Committed capex, 2025 to 2028, per year against the 2028 revenue outlook", "value": "~2.7%", "kind": "estimate", "formula": "6,000 / 4 / 56,000, assuming the $6 billion commitment is spent evenly", "cites": ["S1", "S5"]},
  {"key": "incremental_roic", "label": "Incremental after-tax operating return on capital deployed in the first nine months of 2026, third quarter annualized", "value": "~47.2%", "kind": "estimate", "formula": "(1,394 - 366) x 4 x (1 - 493 / 1,782) / (1,430 + 4,877); capital is capex plus net cash paid for businesses, before customer deposits", "cites": ["S2"]},
  {"key": "customer_funding", "label": "Cash inflow from contract liabilities and current deferred income, first nine months of 2026", "value": "$19,511 million", "kind": "reported", "formula": "", "cites": ["S2"]},
  {"key": "other", "label": "Contract liabilities inflow as a multiple of capex, first nine months of 2026", "value": "13.6", "kind": "derived", "formula": "19,511 / 1,430", "cites": ["S2"]},
  {"key": "customer_funding", "label": "Rise in Power equipment and other service agreement liabilities, first nine months of 2026", "value": "$16,623 million", "kind": "derived", "formula": "31,173 - 14,550", "cites": ["S2"]},
  {"key": "other", "label": "Gas backlog plus slot reservations in years of the 20 GW annual output targeted for 2026", "value": "6.1", "kind": "derived", "formula": "122 / 20", "cites": ["S1", "S3"]},
 ],
 "absorption": [
  {"scenario": "Revenue -10% from the trailing four quarters; adjusted EBITDA falls by the 42.3% third-quarter incremental margin on the lost revenue", "sales": "$39,636.9 million", "net_income": "$3,381.9 million", "margin": "8.5% (est.)", "kind": "estimate"},
  {"scenario": "Revenue -20% from the trailing four quarters, with the same decremental margin", "sales": "$35,232.8 million", "net_income": "$1,516.8 million", "margin": "4.3% (est.)", "kind": "estimate"},
  {"scenario": "Revenue holds at the trailing four quarters but pricing fades and the adjusted EBITDA margin returns to the 2025 level", "sales": "$44,041 million", "net_income": "$3,699.4 million", "margin": "8.4% (est.)", "kind": "estimate"},
 ],
 "verdict": "On its own figures, GE Vernova's data center build looks value-accretive in cash terms but cannot be proven so against a cost of capital: Power earned 53.7% on its added third-quarter revenue (derived), capex is only 4.3% of revenue, and customers prepaid 13.6 times that capex in nine months (derived). The weakness is that the gain rests on price; if pricing faded and the adjusted EBITDA margin returned to 2025's 8.4%, trailing adjusted EBITDA would fall to about $3,699.4 million (estimate) from $5,247 million. With no cost of capital in the sources, we make no formal accretion claim; Power margins holding near 20% as output rises toward 24 GW in 2028 would prove it.",
 "cites": ["S1", "S2", "S3", "S4", "S5"],
}

change_view = [
 {"title": "Reservations stall before they convert", "text": "Slot reservation agreements fell from 63 to 58 GW in the third quarter as conversions outran new signings, which slowed to 11 GW. If data center developers stopped signing and revenue fell 10% from the trailing four quarters at the third-quarter incremental margin, adjusted EBITDA would drop to about $3,381.9 million (estimate) from $5,247 million; a 20% fall would leave about $1,516.8 million."},
 {"title": "Factories catch up and pricing fades", "text": "GE Vernova attributes most of Power's margin gain to price. As annual output rises to 24 GW in 2028 and toward 30 GW in 2030, and as competitors add capacity, new orders may price lower than the backlog. Holding revenue flat but returning to 2025's adjusted EBITDA margin of 8.4% would cut trailing adjusted EBITDA to about $3,699.4 million (estimate)."},
 {"title": "Data centers choose other power", "text": "On-site power can come from engines and fuel cells as well as turbines: Bloom Energy grew 138.1% and Cummins Power Systems 15% in the same quarter. If developers favour faster-to-install alternatives while turbine slots stay sold out, or if Electrification orders, down 9% organically in the third quarter on a tough comparison, keep falling, the data center premium in GE Vernova's growth would narrow."},
]

watch = [
 {"when": "Late January 2027, fourth-quarter and full-year 2026 results", "date": "2027-01-27", "estimated": True, "trigger": "Whether gas backlog plus slot reservations reaches the targeted 130 GW and backlog exceeds $200 billion, and whether free cash flow lands in the guided $16-$17 billion range.", "cites": ["S1"]},
 {"when": "By the end of 2026, Chevron's investment decision on Project Kilby", "date": "2026-12-31", "estimated": True, "trigger": "Chevron's final investment decision on the 2.67 GW plant serving Microsoft's West Texas data center, which trade reports say uses GE Vernova 7HA turbines, with first power targeted for 2028.", "cites": ["S6", "S21"]},
 {"when": "Mid-2027, first medium-voltage UPS shipments", "date": "2027-06-30", "estimated": True, "trigger": "First commercial shipments of GE Vernova's medium-voltage UPS, its first product inside the data center electrical room.", "cites": ["S16"]},
 {"when": "Late 2027, Trench Group closing", "date": "2027-12-31", "estimated": True, "trigger": "Completion of the $9.0 billion purchase of Trench Group, subject to regulatory approvals, adding high-voltage bushings, instrument transformers and coils to Electrification.", "cites": ["S1", "S2"]},
 {"when": "Through 2028, capacity ramp", "date": "2028-12-31", "estimated": True, "trigger": "Annual gas turbine output reaching 24 GW in 2028 on the way to 30 GW in 2030, and whether Power's segment EBITDA margin reaches the 22% set in the 2028 outlook.", "cites": ["S3", "S5"]},
]

events = {"2026-01": "Fourth-quarter 2025 results", "2026-02": "Prolec GE purchase closes", "2026-04": "First-quarter results", "2026-06": "Chevron and Microsoft power agreement", "2026-07": "Second-quarter results", "2026-08": "Medium-voltage UPS launch", "2026-10": "Third-quarter results and Trench Group agreement"}
sv_rows = []
for x in vel:
    r = {"month": x["month"], "raw": x["raw"], "weighted": x["weighted"], "by_theme": {"operating": x["operating"], "market": x["market"], "other": x["other"]}}
    if x["month"] in events: r["event"] = events[x["month"]]
    sv_rows.append(r)

figures = [
 {"type": "agreements_timeline", "title": "Data center power agreements, acquisitions and launches",
  "caption": "Each row starts in the month the agreement, purchase or launch was announced or completed. Values are as disclosed; capacity potentials are ceilings, not take-or-pay commitments. Rows from trade reports are marked in the note.",
  "cites": ["S1", "S2", "S3", "S4", "S6", "S15", "S16", "S17", "S21"],
  "rows": [
   {"who": "Chevron and Engine No. 1 power projects for data centers", "date": "2026-02", "value": "Seven 7HA turbines; up to 4 GW potential", "note": "Deliveries beginning late 2026 (trade report)", "start": None, "end": None, "kind": "supply"},
   {"who": "Prolec GE, remaining 50% stake (transformers)", "date": "2026-02", "value": "$5.3 billion cash", "note": "Completed; reported in Electrification", "start": None, "end": None, "kind": "acquisition"},
   {"who": "Chevron power purchase agreement with Microsoft, West Texas data center", "date": "2026-06", "value": "2.67 gigawatts, 20 years", "note": "Trade reports say the plant uses GE Vernova 7HA turbines", "start": "2028", "end": None, "kind": "supply"},
   {"who": "Robotech Automation (robotics and automation)", "date": "2026-07", "value": "Price not disclosed", "note": "Closed in July", "start": None, "end": None, "kind": "acquisition"},
   {"who": "Blue Energy gas-plus-nuclear plant, Texas", "date": "2026-08", "value": "2.5 GW", "note": "GE Vernova Hitachi Nuclear Energy; investment decision aimed for 2027 (trade report)", "start": None, "end": None, "kind": "supply"},
   {"who": "Medium-voltage UPS for data centers (launch)", "date": "2026-08", "value": "First shipments expected mid-2027", "note": "Trade report", "start": None, "end": None, "kind": "product"},
   {"who": "Trench Group (high-voltage grid components)", "date": "2026-10", "value": "$9.0 billion", "note": "Agreement signed; close expected in late 2027", "start": None, "end": None, "kind": "acquisition"},
  ]},
 {"type": "financials", "title": "Revenue and adjusted EBITDA, by quarter",
  "caption": "$ millions as printed in GE Vernova's results releases. Adjusted EBITDA is a non-GAAP measure; it is used because net income includes a $3,992 million Prolec GE remeasurement gain in the first quarter of 2026 and a $2.9 billion tax benefit in the fourth quarter of 2025. The 2025 quarters are the comparatives printed in the 2026 releases, except the fourth quarter.",
  "labels": {"series": {"sales": "Total revenues", "net_income": "Adjusted EBITDA"}, "margin": "adjusted EBITDA margin"},
  "cites": ["S1", "S3", "S4", "S5"],
  "rows": [
   {"period": "Q1 2025", "sales": 8032, "net_income": 457},
   {"period": "Q2 2025", "sales": 9111, "net_income": 770},
   {"period": "Q3 2025", "sales": 9969, "net_income": 811},
   {"period": "Q4 2025", "sales": 10956, "net_income": 1158},
   {"period": "Q1 2026", "sales": 9339, "net_income": 896},
   {"period": "Q2 2026", "sales": 11104, "net_income": 1250},
   {"period": "Q3 2026", "sales": 12642, "net_income": 1943},
  ]},
 {"type": "unit_economics_bridge", "title": "From margin to capital: the unit economics bridge",
  "caption": "Left: Power segment EBITDA margin in the third quarter of 2025, on the year-over-year increment and in the third quarter of 2026. Centre: capital spending in the first nine months of 2026 against operating cash flow and the inflow from contract liabilities. Right: trailing four-quarter revenue and adjusted EBITDA and three scenarios (estimates).",
  "method": "Segment revenue and EBITDA and company adjusted EBITDA from GE Vernova's results releases; capital spending, operating cash flow and contract liabilities from the third-quarter 2026 quarterly report. Scenarios remove revenue at the third-quarter company incremental adjusted EBITDA margin of 42.3%, or hold revenue and apply the 2025 adjusted EBITDA margin of 8.4%.",
  "labels": {"funding": "Operating cash flow and customer down payments", "series": {"sales": "Revenue", "net_income": "Adjusted EBITDA"}, "margin": "adjusted EBITDA margin"},
  "cites": ["S1", "S2", "S3", "S4", "S5"],
  "rows": [
   {"panel": "margin", "label": "Power, third quarter of 2025, base", "value": "13.4%", "kind": "reported"},
   {"panel": "margin", "label": "Power, year-over-year increment", "value": "53.7%", "kind": "derived"},
   {"panel": "margin", "label": "Power, third quarter of 2026, blended", "value": "21.4%", "kind": "reported"},
   {"panel": "capital", "role": "capex", "label": "Additions to property, plant and equipment, first nine months of 2026", "value": "$1,430 million", "kind": "reported"},
   {"panel": "capital", "role": "funding", "label": "Cash from operating activities, first nine months of 2026", "value": "$16,737 million", "kind": "reported"},
   {"panel": "capital", "role": "funding", "label": "Of which: inflow from contract liabilities and current deferred income", "value": "$19,511 million", "kind": "reported"},
   {"panel": "absorption", "label": "Trailing four quarters, actual", "sales": "$44,041 million", "net_income": "$5,247 million", "margin": "11.9%", "kind": "derived"},
  ]},
 {"type": "where_they_play", "title": "Where GE Vernova plays in data center power",
  "caption": "GE Vernova supplies generation and the grid connection, and from mid-2027 a medium-voltage UPS inside the electrical room. Its filings describe no servers, networking, storage or cooling products.",
  "cites": ["S1", "S2", "S16", "S19"],
  "rows": [
   {"area": "carrier_longhaul", "role": "plays", "label": "Transmission: HVDC systems, substations, grid automation", "note": "Grid Systems Integration and Grid Automation & Software, within Electrification."},
   {"area": "campus_backbone", "role": "plays", "label": "Gas turbines for grid and behind-the-meter power", "note": "122 GW of gas backlog plus slot reservations at the end of the third quarter of 2026."},
   {"area": "power_train", "role": "plays", "label": "Transformers, switchgear and a medium-voltage UPS", "note": "Power Transmission, including Prolec GE; the UPS ships from mid-2027."},
   {"area": "compute", "role": "adjacent", "label": "Servers and accelerators", "note": "Supplied by others."},
   {"area": "cooling", "role": "adjacent", "label": "Cooling", "note": "Supplied by others."},
   {"area": "storage", "role": "adjacent", "label": "Storage and networking", "note": "Supplied by others."},
  ]},
 {"type": "profit_pool", "title": "Where the profit sits, and what on-site power changes",
  "caption": "Latest reported quarter, segment EBITDA, segment profit or operating income as each company reports it. Here the passive layer is grid and electrical equipment and the active/system layer is power generation. Every business serves markets beyond data centers, so these are business sizes, not data center wallets. Siemens's row is in euros. Right: gas gigawatts under contract.",
  "method": "Third-quarter 2026 figures from the results releases of GE Vernova, Eaton, Cummins and Bloom Energy and Siemens's fourth fiscal quarter of 2026. Gigawatts from GE Vernova's third-quarter release. On-site power effects from the Silicon Report summary of MIT Technology Review reporting and the Chevron and Microsoft agreement.",
  "labels": {"layers": {"passive": "Grid and electrical equipment", "active_system": "Power generation", "compute": "Compute"}, "shift": "On-site power", "per_unit_head": "Gas gigawatts under contract"},
  "cites": ["S1", "S6", "S7", "S9", "S11", "S12", "S19"],
  "rows": [
   {"layer": "active_system", "item": "GE Vernova Power, quarter segment EBITDA", "value": "$1,297 million", "unit": "USD", "kind": "reported", "cpo_effect": "On-site generation makes data center developers and energy companies direct turbine buyers, alongside utilities"},
   {"layer": "active_system", "item": "Cummins Power Systems, quarter segment EBITDA", "value": "$582 million", "unit": "USD", "kind": "reported", "cpo_effect": "Engines compete with turbines for behind-the-meter power"},
   {"layer": "active_system", "item": "Bloom Energy, quarter operating income", "value": "$225.4 million", "unit": "USD", "kind": "reported", "cpo_effect": "Fuel cells compete for the same on-site demand"},
   {"layer": "passive", "item": "GE Vernova Electrification, quarter segment EBITDA", "value": "$739 million", "unit": "USD", "kind": "reported", "cpo_effect": "On-site plants still need transformers, switchgear and substations"},
   {"layer": "passive", "item": "Eaton Electrical Americas, quarter operating profit", "value": "$1,243 million", "unit": "USD", "kind": "reported", "cpo_effect": ""},
   {"layer": "passive", "item": "Siemens Smart Infrastructure, quarter profit", "value": "€1,468 million", "unit": "EUR", "kind": "reported", "cpo_effect": ""},
   {"layer": "active_system", "item": "Gas Power equipment backlog", "value": "64 GW", "unit": "GW", "kind": "reported", "cpo_effect": ""},
   {"layer": "active_system", "item": "Gas slot reservation agreements", "value": "58 GW", "unit": "GW", "kind": "reported", "cpo_effect": ""},
   {"layer": "active_system", "item": "GE Vernova equipment content per megawatt of data center capacity", "value": "Not disclosed: needs data center order value and megawatts served", "unit": "USD per MW", "kind": "unsized", "cpo_effect": "Would show how much of an on-site plant's cost GE Vernova captures"},
  ]},
 {"type": "peers", "title": "Peers by layer",
  "caption": "Latest reported quarter, year-over-year revenue growth in reporting currency, organic where the company gives it. Passive here means grid and electrical equipment; active/system means power generation. For reference, GE Vernova's Power segment grew 25% organically and Electrification 16% in the third quarter of 2026. Fiscal periods and segment definitions differ, so the comparison is not like for like.",
  "method": "Growth and revenue from each company's results release. Siemens's growth is its comparable figure, excluding currency and portfolio effects. Caterpillar, Cummins and Bloom Energy give reported growth. Siemens Energy, Mitsubishi Heavy Industries, Hitachi Energy and ABB are not charted because their comparable figures are not in the evidence.",
  "labels": {"layers": {"passive": "Grid and electrical equipment", "active_system": "Power generation"}},
  "cites": ["S1", "S7", "S8", "S9", "S10", "S11", "S12"],
  "rows": [
   {"company": "Schneider Electric", "segment": "Energy Management", "layer": "passive", "currency": "EUR", "growth": 18.8, "growth_basis": "organic", "revenue": "€9,615 million", "note": "Third quarter 2026 revenues; 19.6% reported"},
   {"company": "Siemens", "segment": "Smart Infrastructure", "layer": "passive", "currency": "EUR", "growth": 15, "growth_basis": "organic", "revenue": "€7,239 million", "note": "Fourth fiscal quarter 2026; 16% reported"},
   {"company": "Eaton", "segment": "Electrical Americas", "layer": "passive", "currency": "USD", "growth": 22, "growth_basis": "organic", "revenue": "$4.2 billion", "note": "Third quarter 2026"},
   {"company": "Caterpillar", "segment": "Power & Energy", "layer": "active_system", "currency": "USD", "growth": 18, "growth_basis": "reported", "revenue": "$8,784 million", "note": "Third quarter 2026"},
   {"company": "Cummins", "segment": "Power Systems", "layer": "active_system", "currency": "USD", "growth": 15, "growth_basis": "reported", "revenue": "$2.3 billion", "note": "Third quarter 2026"},
   {"company": "Bloom Energy", "segment": "Company", "layer": "active_system", "currency": "USD", "growth": 138.1, "growth_basis": "reported", "revenue": "$1,235.8 million", "note": "Third quarter 2026"},
  ]},
 {"type": "signal_velocity", "title": "Signal velocity, weighted",
  "caption": "Tier-weighted operating signal against tier-weighted market commentary, per month, January to November 2026; raw distinct-headline counts and the unclassed remainder in the data table. December is excluded because the window holds only its first days.",
  "method": "Each distinct headline is weighted by source tier: issuer or partner release, SEC or regulatory filing or newswire 1.0, named trade or business publisher 0.6, social, aggregator or stock-commentary site 0.25. Each is classed by theme from its headline: operating (turbines, grid equipment, orders, backlog, capacity, acquisitions, contracts, results), market commentary (share price, ratings, analysts, buybacks) or other.",
  "cites": ["S13"],
  "rows": sv_rows},
]

sources = [
 {"id": "S1", "title": "GE Vernova third quarter 2026 results release (Form 8-K exhibit 99)", "url": "https://www.sec.gov/Archives/edgar/data/1996810/000199681026000162/gevpressrelease3q26.htm", "date": "2026-10-28", "tier": "VRF", "used_for": "Third-quarter and nine-month results, orders, backlog, gas gigawatts, segment results, guidance, capex commitment, Trench Group"},
 {"id": "S2", "title": "GE Vernova quarterly report for the period ended 30 September 2026 (Form 10-Q)", "url": "https://www.sec.gov/Archives/edgar/data/1996810/000199681026000163/gev-20260930.htm", "date": "2026-10-28", "tier": "VRF", "used_for": "Backlog by segment, contract liabilities, cash flows, capex, gas turbine units and gigawatts, Prolec GE and Trench Group, segment descriptions"},
 {"id": "S3", "title": "GE Vernova second quarter 2026 results release (Form 8-K exhibit 99)", "url": "https://www.sec.gov/Archives/edgar/data/1996810/000199681026000147/gevpressrelease2q26.htm", "date": "2026-07-22", "tier": "VRF", "used_for": "Second-quarter results, data center orders, gas gigawatts, production capacity plan, guidance"},
 {"id": "S4", "title": "GE Vernova first quarter 2026 results release (Form 8-K exhibit 99)", "url": "https://www.sec.gov/Archives/edgar/data/1996810/000199681026000063/gevpressrelease1q26.htm", "date": "2026-04-22", "tier": "VRF", "used_for": "First-quarter results, data center equipment orders, gas gigawatts, Prolec GE completion"},
 {"id": "S5", "title": "GE Vernova fourth quarter and full year 2025 results release (Form 8-K exhibit 99)", "url": "https://www.sec.gov/Archives/edgar/data/1996810/000199681026000012/gevpressrelease4q25.htm", "date": "2026-01-28", "tier": "VRF", "used_for": "Fourth-quarter and full-year 2025 results, gas gigawatts, 2025 capex, initial 2026 guidance and 2028 outlook"},
 {"id": "S6", "title": "Chevron second quarter 2026 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/93410/000009341026000162/a06302026ex9918-k.htm", "date": "2026-07-31", "tier": "VRF", "used_for": "Counterparty: 20-year power purchase agreement with Microsoft for 2.67 gigawatts"},
 {"id": "S7", "title": "Siemens earnings release, fourth quarter fiscal 2026", "url": "https://assets.new.siemens.com/siemens/assets/api/uuid:16651110-e5c9-4b73-91bd-e6fa7217c75f/2026-q4-earnings-release-en.pdf", "date": "2026-11-12", "tier": "VRF", "used_for": "Peer: Smart Infrastructure revenue, comparable growth and profit"},
 {"id": "S8", "title": "Schneider Electric third quarter 2026 revenues release", "url": "https://www.se.com/ww/en/assets/pdf/release-Q3-revenues-2026", "date": "2026-10-16", "tier": "VRF", "used_for": "Peer: Energy Management revenues and organic growth"},
 {"id": "S9", "title": "Eaton third quarter 2026 results release (Form 8-K exhibit 99)", "url": "https://www.sec.gov/Archives/edgar/data/1551182/000155118226000037/etn09302026exhibit99.htm", "date": "2026-11-03", "tier": "VRF", "used_for": "Peer: Electrical Americas sales, organic growth and operating profit"},
 {"id": "S10", "title": "Caterpillar third quarter 2026 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/18230/000001823026000052/ex991toformcat3q2026earnin.htm", "date": "2026-10-29", "tier": "VRF", "used_for": "Peer: Power & Energy sales and growth"},
 {"id": "S11", "title": "Cummins third quarter 2026 results release (Form 8-K exhibit 99)", "url": "https://www.sec.gov/Archives/edgar/data/26172/000002617226000035/cmi2026q38-kex99.htm", "date": "2026-11-04", "tier": "VRF", "used_for": "Peer: Power Systems sales, growth and segment EBITDA"},
 {"id": "S12", "title": "Bloom Energy third quarter 2026 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1664703/000162828026066890/ex991_q326financialresults.htm", "date": "2026-10-22", "tier": "VRF", "used_for": "Peer: revenue, growth and operating income"},
 {"id": "S13", "title": "Faraday evidence pack: GE Vernova, distinct headlines per month, tier-weighted", "url": "faraday:evidence-pack/7a54448a-8b2c-49ce-9976-0712a3af2ea5", "date": "2026-12-05", "tier": "VRF", "used_for": "Weighted signal velocity and headline counts (counts only)"},
 {"id": "S14", "title": "CNBC: How GE Vernova builds the massive gas turbines powering the AI data center boom", "url": "https://www.cnbc.com/2026/06/27/ge-vernova-gas-turbines-ai-data-centers.html", "date": "2026-06-27", "tier": "SRC", "used_for": "Data center share of the gas order book, hyperscaler customers, turbine price increase"},
 {"id": "S15", "title": "JPT: Chevron partners with GE Vernova and Engine No. 1 to power up AI data centers in US", "url": "https://jpt.spe.org/chevron-partners-with-ge-vernova-and-engine-no-1-to-power-up-ai-data-centers-in-us", "date": "2026-02-06", "tier": "SRC", "used_for": "Seven 7HA turbines and the 4 GW potential of the Chevron and Engine No. 1 projects"},
 {"id": "S16", "title": "DCD: GE Vernova announces medium-voltage UPS for data center sector", "url": "https://www.datacenterdynamics.com/en/news/ge-vernova-announces-medium-voltage-ups-for-data-center-sector/", "date": "2026-08-26", "tier": "SRC", "used_for": "Medium-voltage UPS launch and first shipment timing"},
 {"id": "S17", "title": "Power Engineering: First gas-plus-nuclear plant for data centers is closer to becoming a reality", "url": "https://www.power-eng.com/nuclear/first-gas-plus-nuclear-plant-for-data-centers-advanced-manufacturing-is-closer-to-becoming-a-reality/", "date": "2026-08-14", "tier": "SRC", "used_for": "Blue Energy and GE Vernova Hitachi Nuclear Energy gas-plus-nuclear plant"},
 {"id": "S18", "title": "Gas Turbine World: GE Vernova gas contracts reach 122 GW as turbine prices climb", "url": "https://gasturbineworld.com/ge-vernova-gas-contracts-reach-122-gw-as-turbine-prices-climb/", "date": "2026-11-18", "tier": "SRC", "used_for": "Slower third-quarter gas commitments; production path to 30 GW a year"},
 {"id": "S19", "title": "Silicon Report: Data centers plan 115 GW of on-site gas power, MIT Tech Review reports", "url": "https://www.siliconreport.com/data-centers-plan-115-gw-of-on-site-gas-power-mit-tech-review-reports", "date": "2026-11-25", "tier": "SRC", "used_for": "Behind-the-meter gas plants for data centers and supplier constraints"},
 {"id": "S20", "title": "Transformer Magazine: Grid equipment backlogs grow across manufacturers", "url": "https://transformer-magazine.com/news/grid-equipment-backlogs-grow-across-manufacturers/", "date": "2026-11-11", "tier": "SRC", "used_for": "Grid equipment demand at GE Vernova, Siemens Energy, ABB and Hitachi Energy"},
 {"id": "S21", "title": "Chevron newsroom: Chevron signs 20-year power agreement with Microsoft for West Texas data center (stored summary)", "url": "https://www.chevron.com/newsroom/2026/q2/chevron-signs-20-year-power-agreement-with-microsoft-for-west-texas-data-center", "date": "2026-06-22", "tier": "SRC", "used_for": "GE Vernova 7HA turbines at Project Kilby, investment decision and first power timing (stored summary, not the release text)"},
]

def D(value, formula, *inputs):
    return {"value": value, "formula": formula, "inputs": [{"value": v, "source": s} for v, s in inputs]}
def I(src, *xs):
    return [(x, src) for x in xs]

TTM_S = "(10956 + 9339 + 11104 + 12642)"
TTM_E = "(1158 + 896 + 1250 + 1943)"
ttm_in = I("S5", "10,956", "1,158") + I("S4", "9,339", "896") + I("S3", "11,104", "1,250") + I("S1", "12,642", "1,943")
LEV = "((1943 - 811) / (12642 - 9969))"
lev_in = I("S1", "1,943", "811", "12,642", "9,969")
ROIC = "(1394 - 366) * 4 * (1 - 493 / 1782) / (1430 + 4877)"

derived = [
 D("53.7%", "(1297 - 651) / (6067 - 4863)", *I("S1", "1,297", "651", "6,067", "4,863")),
 D("$646 million", "1297 - 651", *I("S1", "1,297", "651")),
 D("$1,204 million", "6067 - 4863", *I("S1", "6,067", "4,863")),
 D("49.0%", "(3139 - 1954) / (16516 - 14097)", *I("S1", "3,139", "1,954", "16,516", "14,097")),
 D("47.7%", "(521 - 332) / (2914 - 2518)", *I("S1", "521", "332", "2,914", "2,518")),
 D("42.3%", LEV, *lev_in),
 D("61.5%", "1297 / (1297 + 739 + 72)", *I("S1", "1,297", "739", "72")),
 D("4.3%", "1430 / 33084", ("1,430", "S2"), ("33,084", "S1")),
 D("2.24%", "606 / 27112", ("606", "S2"), ("27,112", "S1")),
 D("3.35%", "1277 / 38068", *I("S5", "1,277", "38,068")),
 D("2.7%", "6000 / 4 / 56000", ("$6 billion", "S1"), ("$56 billion", "S5")),
 D("$1.5 billion", "6 / 4", ("$6 billion", "S1")),
 D("47.2%", ROIC, *I("S2", "1,394", "366", "493", "1,782", "1,430", "4,877")),
 D("27.7%", "493 / 1782", *I("S2", "493", "1,782")),
 D("13.6", "19511 / 1430", *I("S2", "19,511", "1,430")),
 D("$16,623 million", "31173 - 14550", *I("S2", "31,173", "14,550")),
 D("6.1", "122 / 20", ("122 GW", "S1"), ("20 GW", "S3")),
 D("4.47", "196721 / " + TTM_S, ("196,721", "S2"), *I("S5", "10,956"), *I("S4", "9,339"), *I("S3", "11,104"), *I("S1", "12,642")),
 D("4.0", "104054 / (5963 + 5254 + 6459 + 8340)", ("104,054", "S2"), ("5,963", "S5"), ("5,254", "S4"), ("6,459", "S3"), ("8,340", "S1")),
 D("$44,041 million", TTM_S, *ttm_in),
 D("$5,247 million", TTM_E, *ttm_in),
 D("11.9%", f"{TTM_E} / {TTM_S}", *ttm_in),
 D("$39,636.9 million", f"{TTM_S} * 0.9", *ttm_in),
 D("$3,381.9 million", f"{TTM_E} - {LEV} * {TTM_S} * 0.1", *ttm_in, *lev_in),
 D("8.5%", f"({TTM_E} - {LEV} * {TTM_S} * 0.1) / ({TTM_S} * 0.9)", *ttm_in, *lev_in),
 D("$35,232.8 million", f"{TTM_S} * 0.8", *ttm_in),
 D("$1,516.8 million", f"{TTM_E} - {LEV} * {TTM_S} * 0.2", *ttm_in, *lev_in),
 D("4.3%", f"({TTM_E} - {LEV} * {TTM_S} * 0.2) / ({TTM_S} * 0.8)", *ttm_in, *lev_in),
 D("$3,699.4 million", f"{TTM_S} * 0.084", *ttm_in, ("8.4%", "S5")),
 D("45%", "(196721 - 135269) / 135269", *I("S2", "196,721", "135,269")),
 D("59.5%", "192.6 / 323.6", *I("S13", "192.6", "323.6")),
 D("31.5%", "101.8 / 323.6", *I("S13", "101.8", "323.6")),
 D("43.1%", "26.1 / 60.5", *I("S13", "26.1", "60.5")),
 D("€1,468 million", "1468", ("1,468", "S7")),
 D("€9,615 million", "9615", ("9,615", "S8")),
 D("€7,239 million", "7239", ("7,239", "S7")),
 D("$8,784 million", "8784", ("8,784", "S10")),
]

spec = {
 "company_uid": "cmp_2139839d8a759c4d",
 "title": "GE Vernova: the turbine queue behind the AI data center",
 "subtitle": "Gas turbines, grid equipment and a pre-paid order book: how data center demand is reshaping GE Vernova's economics, and what could unwind it.",
 "punchline": punchline, "tier": "standard", "as_of": "2026-12-05", "byline": "Faraday Intelligence",
 "thesis": thesis, "logo": None, "tiles": tiles, "sections": sections, "figures": figures, "take": take,
 "unit_economics": unit_economics, "change_view": change_view, "watch": watch, "sources": sources,
 "derived": derived,
 "change_log": "v1, 2026-12-05: spec written from BL4 evidence pack 7a54448a-8b2c-49ce-9976-0712a3af2ea5 and SEC EDGAR primary documents fetched the same day; peer releases reused verbatim from the Siemens, Schneider Electric, Eaton and Bloom Energy briefing evidence.",
}

def keys(t):
    out = set()
    for m in re.finditer(r"(?<![A-Za-z0-9_.,])(\d{1,3}(?:,\d{3})+|\d+)(\.\d+)?(?![\d.,]?\d)(?![A-Za-z_])(?!\s?(?:[Mm]illion|[Bb]illion|[Tt]rillion|[Tt]housand|bn|mn|tn|[BMKTkx]\b|%))", t):
        out.add(float(m.group(1).replace(",", "") + (m.group(2) or "")))
    return out
NUM = re.compile(r"\$\s?(\d{1,3}(?:,\d{3})+|\d+)(\.\d+)?\s?million")
src_keys = {k: keys(v) for k, v in ev.items() if not k.startswith("_")}
have = {x["value"].replace(" (est.)", "") for x in derived}
texts = json.dumps({k: v for k, v in spec.items() if k not in ("derived", "sources")}, ensure_ascii=False)
for m in NUM.finditer(texts):
    val = f"${m.group(1)}{m.group(2) or ''} million"
    if val in have: continue
    n = float(m.group(1).replace(",", "") + (m.group(2) or ""))
    for sid in [f"S{i}" for i in range(1, 22)]:
        if n in src_keys[sid]:
            derived.append(D(val, m.group(1).replace(",", "") + (m.group(2) or ""), (m.group(1) + (m.group(2) or ""), sid)))
            have.add(val)
            break
    else:
        print("NO IDENTITY SOURCE (fine if the source prints it scaled):", val)
json.dump(spec, open(f"{d}/spec.json", "w"), ensure_ascii=False, indent=1)
print("derived", len(derived))
