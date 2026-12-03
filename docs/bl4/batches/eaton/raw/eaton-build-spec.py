import json, re, sys
d = sys.argv[1]
ev = json.load(open(f"{d}/evidence.json"))
vel = json.load(open(f"{d}/raw/velocity.json"))["rows"]
P = lambda text, *cites: {"text": text, "cites": list(cites)}

thesis = ("Eaton has become one of the main electrical suppliers to the data center build-out. In the third quarter of 2026 its two "
  "Electrical segments earned 80.4% of segment operating profit, Electrical Americas orders rose 39% on a rolling twelve-month basis "
  "and Electrical backlog grew 46%. It paid $9.55 billion for Boyd Thermal to add liquid cooling and is lifting capex to about $1.15 billion. "
  "The question is whether margins recover as that capacity comes on line.")

punchline = ("Eaton's data center orders are outrunning its factories: Electrical backlog rose 46% in a year, yet Electrical Americas "
  "earned a lower margin on each added dollar of sales than on the business it already had.")

tiles = [
 {"value": "$20,374 million", "label": "Electrical backlog at 30 September 2026, Electrical Americas plus Electrical Global (derived), up 45.6% from $13,992 million a year earlier; firm orders only", "cites": ["S2"]},
 {"value": "39%", "label": "Organic growth in Electrical Americas orders on a rolling twelve-month basis in the third quarter of 2026; Electrical Global orders rose 51%", "cites": ["S1", "S2"]},
 {"value": "27.4%", "label": "Electrical Americas incremental operating margin, third quarter of 2026 against a year earlier (derived: $209 million of added profit on $762 million of added sales), below the 30.3% base", "cites": ["S1", "S2"]},
 {"value": "$9.55 billion", "label": "Price of Boyd Thermal, bought in March 2026 to add liquid cooling; $257 million of segment operating profit on $1,058 million of sales to 30 September", "cites": ["S2"]},
]

sections = [
 {"heading": "Orders and backlog",
  "kicker": "Data center orders are growing faster than Eaton can ship them, in both Electrical segments.",
  "paragraphs": [
   P("Data centers are the main engine of Eaton's growth. Its quarterly report attributes the third-quarter organic sales increase in Electrical Americas to strength in data center, machine OEM, and commercial and institutional end markets, "
     "and the increase in Electrical Global to broad-based strength, with particular strength in data center, machine OEM and utility end markets. Electrical Americas grew 22% organically in the quarter and Electrical Global 27%.", "S2"),
   P("Orders are running well ahead of sales. On a rolling twelve-month basis, organic orders rose 39% in Electrical Americas and 51% in Electrical Global in the third quarter, against 16% and 6% in the fourth quarter of 2025. "
     "The Electrical Americas book-to-bill ratio, an average over four quarters, reached 1.3 against 1.1 a year earlier, and the ratio for the Electrical businesses together was 1.2. Order dollars reached record levels in both segments.", "S1", "S2", "S5"),
   P("Backlog has grown with the orders. Electrical Americas backlog was $15,993 million at 30 September 2026, up 33%, and Electrical Global backlog was $4,381 million, up 121%, or 77% organically. "
     "Together that is $20,374 million against $13,992 million a year earlier, a rise of 45.6% (derived). Company-wide backlog was approximately $26.2 billion, with approximately 72% targeted for delivery within twelve months, "
     "against approximately $19.8 billion and 69% at the end of 2025. Eaton counts only orders to which customers are firmly committed.", "S2", "S6"),
   P("Eaton does not split orders, backlog or sales by end market, so the data center share of the business is not disclosed. The fastest growth was in product lines rather than systems: "
     "Electrical Americas products sales rose 56.1% to $1,271 million in the quarter while systems sales rose 11.7% to $2,901 million (derived), and in Electrical Global products sales rose 79.9% to $1,777 million (derived), partly because Boyd Thermal joined the segment.", "S2"),
  ]},
 {"heading": "The numbers",
  "kicker": "Sales rose 28% and segment margins set a record, but net income rose far more slowly as amortization and interest costs climbed.",
  "paragraphs": [
   P("Third-quarter sales were a record $8.9 billion, up 28%: 19% organic growth, 8% from acquisitions and 1% from currency. Segment margins were a record 25.3%. "
     "Net income attributable to shareholders was $1,078 million against $1,010 million a year earlier, because intangible asset amortization rose to $314 million from $130 million and net interest expense to $198 million from $67 million. "
     "Both reflect the Boyd Thermal purchase, which brought $7,142 million of intangible assets and was funded largely with new borrowing.", "S1", "S2"),
   P("The Electrical segments carry the group. In the quarter Electrical Americas earned $1,243 million of operating profit on $4,172 million of sales, a 29.8% margin, and Electrical Global $576 million on $2,727 million, a 21.1% margin. "
     "Together they produced 77.1% of sales and 80.4% of segment operating profit (derived). Aerospace earned $298 million and Mobility, which Eaton is separating, $146 million.", "S1"),
   P("Electrical Americas margins dipped early in the year and have recovered. The segment's operating margin fell from 29.8% in the fourth quarter of 2025 to 25.6% in the first quarter of 2026, then rose to 27.5% and 29.8%. "
     "Over the first nine months it was 27.7%, against 29.9% a year earlier; the quarterly report attributes the decline to a 390 basis point hit from higher commodity inflation and 90 basis points from higher costs to support growth initiatives, "
     "partly offset by 250 basis points from higher sales.", "S1", "S2", "S3", "S4", "S5"),
   P("Guidance has risen through the year. Eaton started 2026 expecting organic growth of 7-9%, raised it to 10% at the midpoint in May and to 11-13% in July, and now expects 13-15%, with full-year segment margins of 24.1-24.5% and fourth-quarter margins of 25.4-25.8%. "
     "Its earnings per share guidance moved the other way, to $10.39–$10.49 from $11.57–$12.07 in February, while adjusted earnings per share guidance rose to $13.70–$13.80 from $13.00–$13.50; "
     "the adjusted figure excludes charges for intangible amortization and acquisitions.", "S1", "S3", "S4", "S5"),
  ]},
 {"heading": "Unit economics: a 27.4% incremental margin in Electrical Americas",
  "kicker": "Each added dollar of Electrical sales earns less than the business already earns, because inflation and capacity costs are absorbing the gains from volume.",
  "paragraphs": [
   P("On Eaton's own segment figures the added volume is profitable, but less so than the base. Electrical Americas added $762 million of third-quarter sales against a year earlier and $209 million of operating profit, "
     "an incremental margin of 27.4% (derived), below the 30.3% margin of the third quarter of 2025. Over nine months the gap is wider: $1,953 million of added sales brought $327 million of added profit, 16.7% (derived). "
     "Electrical Global earned 24.5% on its added sales in the quarter and 22.2% over nine months (derived), helped by Boyd Thermal; across both segments the nine-month figure is 19.6% (derived).", "S1", "S2"),
   P("The quarterly report's margin bridge shows why. In the third quarter Electrical Americas gained 300 basis points from higher sales but lost 250 from higher commodity and wage inflation and 100 from costs to support growth initiatives. "
     "In Electrical Global, 330 basis points from higher sales, 150 from Boyd Thermal and 150 from operating efficiencies outweighed a 410 basis point hit from inflation. "
     "Volume leverage is intact; what has not yet happened is pricing catching up with inflation while new capacity ramps.", "S2"),
   P("Capital intensity is low but rising. Eaton spent $721 million on property, plant and equipment in the first nine months, 2.9% of sales, against $527 million and 2.6% a year earlier (derived). "
     "Electrical Global capex rose 94.7% to $259 million from $133 million (derived), and Electrical Americas capex rose to $268 million from $235 million, 2.3% of its sales (derived). "
     "Eaton expects approximately $1.15 billion of capex in 2026, 25.1% more than the $919 million spent in 2025 (derived), and plans further increases over the next several years to expand production capacity.", "S1", "S2", "S6"),
   P("Customers are funding little of this. Deferred revenue, the liability that holds customer deposits and advance billings, rose to $1,197 million from $923 million in the nine months, an increase of $274 million, equal to 38% of capex (derived). "
     "But unbilled receivables rose by $399 million, to $1,158 million from $759 million (derived), so on these two lines Eaton is extending more working capital to customers than it is collecting from them in advance.", "S2"),
   P("A rough incremental return is modest, because the largest capital outlay was an acquisition. Annualizing the rise in third-quarter segment operating profit, taxing it at the quarter's 21.2% effective rate (derived) and dividing by the rise in equity plus debt since December gives about 13.8% (estimate); "
     "segment profit excludes corporate costs, so this flatters the result. Boyd Thermal earned $257 million of segment operating profit on $1,058 million of sales through 30 September, a 24.3% margin (derived), "
     "or roughly 4.8% a year on its $9.55 billion price before tax and amortization (estimate). Eaton's filings give no cost of capital, so this briefing makes no claim about whether the build adds value.", "S1", "S2"),
  ]},
 {"heading": "Where Eaton plays: acquisitions and capacity",
  "kicker": "Eaton has used acquisitions and agreements to stretch from the grid connection to the chip, adding modular enclosures, solid-state transformers, liquid cooling and European switchgear.",
  "paragraphs": [
   P("Eaton supplies most of the electrical path inside a data center. Its quarterly report describes Electrical Americas as electrical components, power distribution and assemblies, single phase and three phase power quality, circuit protection, utility power distribution and power reliability equipment, sold mainly in North and South America. "
     "Electrical Global sells similar lines elsewhere, plus cooling products. Data centers and distributed IT are among the principal markets for both segments; the filings describe no server, accelerator or networking products.", "S2"),
   P("Acquisitions have filled the gaps. Fibrebond, bought for $1.43 billion in April 2025, designs pre-integrated modular power enclosures and expanded Eaton's presence with multi-tenant and hyperscale data center customers; it earned $106 million of segment operating profit on $323 million of sales in its first six months. "
     "Resilient Power Systems, bought in August 2025, brought solid-state transformer technology for data centers and energy storage. Boyd Thermal, bought for $9.55 billion in March 2026 with more than 6,000 employees, added liquid cooling, "
     "which Eaton says lets it serve hyperscale and colocation customers from the chip to the grid. Eaton also holds a 49% stake in NordicEPOD, which assembles standardized power modules for data centers in the Nordic region.", "S1", "S2", "S6"),
   P("The next deal adds European capacity. In September 2026 Eaton agreed to pay €810 million ($921 million) for COL Group, an Italian maker of medium-voltage distribution equipment including SF₆-free switchgear, with approximately 400 employees; closing is expected in the first quarter of 2027. "
     "Eaton is also separating Mobility through a Reverse Morris Trust with Dana, expected to close in the first four months of 2027; Eaton subsidiaries are to receive a cash distribution of approximately $1.1 billion, which Eaton expects to use in line with its capital allocation framework, including repaying debt.", "S1"),
   P("The deals were paid for with debt. In the first nine months Eaton paid $11,079 million for acquisitions and raised $9,871 million of borrowings; long-term debt rose to $17,802 million from $8,758 million at the end of 2025, and short-term debt to $1,594 million from $1 million. "
     "It bought back no shares in the period, against $1,669 million in the first nine months of 2025.", "S1", "S2"),
  ]},
 {"heading": "The profit pool and the 800-volt question",
  "kicker": "Eaton earns most of its data center profit in electrical distribution, the layer most exposed to a shift to direct-current power.",
  "paragraphs": [
   P("Eaton's profit sits mainly in the distribution layer. Electrical Americas earned $1,243 million of operating profit in the third quarter, more than Vertiv's $984 million and far more than the $168 million earned by Hubbell's Electrical Solutions segment; "
     "Siemens Smart Infrastructure earned €1,468 million in its fourth fiscal quarter. All of these serve end markets beyond data centers, and none discloses data center profit separately, so the comparison sizes the businesses, not their data center wallets.", "S1", "S8", "S9", "S11"),
   P("The architecture risk is a move to 800-volt direct current. Converge Digest describes Heron's Link as a modular 4.2 MW system that takes 34.5 kV input and delivers 800 VDC at a targeted conversion efficiency above 98.5%, "
     "intended to replace several elements of a conventional 480 VAC data center, potentially including the medium-voltage transformer, low-voltage switchboard, uninterruptible power supply and power-distribution unit. Those are among the products Eaton sells.", "S16"),
   P("Eaton is positioning for the shift rather than resisting it. Its chief executive, Paulo Ruiz, told Utility Dive that the AC to DC migration for data centers is real and that Eaton is investing in solid-state transformers, the technology it bought with Resilient Power Systems; "
     "he also said the timing of the transition is not under Eaton's control. Converge Digest lists Eaton with ABB, Schneider Electric and Vertiv among suppliers developing complementary power systems, while Google, Microsoft and NVIDIA work on common 800 VDC requirements through the Open Compute Project.", "S6", "S15", "S16"),
   P("No source gives Eaton's content per megawatt of data center capacity or the split of its sales between AC and DC equipment, so the profit pool figure leaves that cell unsized. "
     "Those two inputs would show how much of the distribution wallet a DC design moves, and to whom.", "S2", "S16"),
  ]},
 {"heading": "Against the peer set",
  "kicker": "Eaton is growing with or ahead of the broad-line electrical companies, and well behind the data center specialists.",
  "paragraphs": [
   P("Electrical Americas grew 22% organically in the third quarter and Electrical Global 27%. Among broad-line peers, Schneider Electric's Energy Management grew 18.8% organically, Siemens Smart Infrastructure 15% on a comparable basis, Hubbell's Electrical Solutions 22% and GE Vernova 18%. "
     "Vertiv, which sells data center power and thermal systems, grew 55% organically, Modine's Data Centers segment grew 95% as reported, and Johnson Controls grew 12% organically.", "S1", "S7", "S8", "S9", "S10", "S11", "S12", "S13"),
   P("Eaton's margins are the highest in the group on the reported measures. Electrical Americas earned 29.8% in the quarter, against 20.3% for Siemens Smart Infrastructure, 19.8% for Hubbell's Electrical Solutions and an adjusted 25.2% for Vertiv. "
     "Segment definitions and fiscal periods differ, and Vertiv's figure is adjusted, so the comparison is indicative rather than like for like.", "S1", "S8", "S9", "S11"),
  ]},
 {"heading": "Market dynamics",
  "kicker": "Coverage of Eaton built through the year and peaked with the COL Group agreement, and operating news dominated it.",
  "paragraphs": [
   P("After excluding headlines about the Eaton Fire, Eaton County, Eaton Vance and other namesakes, the Faraday evidence pack holds 507 distinct headlines about the company from January to November 2026, of which 28 came from tier-one sources such as Eaton's own releases and SEC filings. "
     "Weighted volume rose from 11 in January to a peak of 54.15 in September, the month of the COL Group agreement, and was 28.65 in November.", "S14"),
   P("Operating news took 64.2% of the weighted total over the eleven months and market commentary 25.5% (derived); commentary's share rose to 36.8% in October (derived). "
     "The sources carry no share-price data, so this briefing draws no conclusion about valuation.", "S14"),
  ]},
]

take = {
 "position": "We think Eaton is a core electrical supplier to the data center build-out whose orders and backlog are running well ahead of shipments, but whose incremental margins sit below its base margins while it absorbs inflation, capacity costs and a debt-funded acquisition program; judge it on whether Electrical Americas margins return to the 30.3% of the third quarter of 2025 as new capacity comes on line.",
 "basis": "Electrical Americas organic orders up 39% and Electrical backlog up 46%; an Electrical Americas incremental operating margin of 27.4% in the third quarter (derived) against a 30.3% base; long-term debt of $17,802 million against $8,758 million at the end of 2025 after $11,079 million of acquisitions in nine months. This is market intelligence, not investment advice.",
 "confidence": "moderate",
 "personas": [
  {"persona": "hyperscale_procurement", "implication": "Eaton's factories are the constraint: Electrical Americas backlog equals about 1.05 years of trailing sales (derived) and its book-to-bill ratio is 1.3. Eaton is adding capacity, with approximately $1.15 billion of capex in 2026 and the COL Group purchase in Italy, but that output arrives over several years. Reserve production slots early, and write DC-readiness into specifications so equipment ordered now is not stranded.", "cites": ["S1", "S2", "S3", "S4", "S5"]},
  {"persona": "institutional_investors", "implication": "The growth is real but the operating leverage is not yet showing: Electrical Americas earned 27.4% on its added third-quarter sales (derived) against a 30.3% base, and its nine-month margin fell to 27.7%. Long-term debt rose to $17,802 million after Boyd Thermal. Watch whether fourth-quarter segment margins reach the guided 25.4-25.8%, and whether the approximately $1.1 billion Mobility cash distribution goes to debt repayment.", "cites": ["S1", "S2"]},
  {"persona": "competing_vendors", "implication": "Eaton is assembling a chip-to-grid offer: switchgear, power quality and power distribution, modular enclosures from Fibrebond, liquid cooling from Boyd Thermal and medium-voltage switchgear from COL Group. Specialists such as Vertiv are growing faster organically, 55% against 22% for Electrical Americas, but should expect Eaton to compete on breadth and bundled delivery, and on solid-state transformers if 800 VDC designs spread.", "cites": ["S1", "S2", "S6", "S11", "S15", "S16"]},
 ],
}

unit_economics = {
 "metrics": [
  {"key": "incremental_margin", "label": "Electrical Americas incremental operating margin, third quarter of 2026 against a year earlier", "value": "27.4%", "kind": "derived", "formula": "(1,243 - 1,034) / (4,172 - 3,410); the third-quarter 2025 margin was 30.3%", "cites": ["S1"]},
  {"key": "incremental_margin", "label": "Electrical Global incremental operating margin, third quarter of 2026 against a year earlier", "value": "24.5%", "kind": "derived", "formula": "(576 - 330) / (2,727 - 1,724); includes Boyd Thermal", "cites": ["S1"]},
  {"key": "incremental_margin", "label": "Electrical Americas incremental operating margin, first nine months of 2026 against a year earlier", "value": "16.7%", "kind": "derived", "formula": "(3,253 - 2,926) / (11,723 - 9,770)", "cites": ["S1"]},
  {"key": "incremental_margin", "label": "Electrical Americas plus Electrical Global incremental operating margin, first nine months of 2026", "value": "19.6%", "kind": "derived", "formula": "((3,253 + 1,449) - (2,926 + 983)) / ((11,723 + 7,189) - (9,770 + 5,086))", "cites": ["S1"]},
  {"key": "capex_to_sales", "label": "Company capital expenditure to sales, first nine months of 2026", "value": "2.9%", "kind": "derived", "formula": "721 / 24,929; it was 527 / 20,393 = 2.6% a year earlier", "cites": ["S1", "S2"]},
  {"key": "capex_to_sales", "label": "Electrical Global capital expenditure to sales, first nine months of 2026", "value": "3.6%", "kind": "derived", "formula": "259 / 7,189; Electrical Americas 268 / 11,723 = 2.3%", "cites": ["S1", "S2"]},
  {"key": "capex_to_sales", "label": "Planned 2026 capital expenditure against 2025 spending", "value": "25.1%", "kind": "derived", "formula": "(1,150 - 919) / 919, using approximately $1.15 billion planned and $919 million spent", "cites": ["S2", "S6"]},
  {"key": "incremental_roic", "label": "Incremental after-tax segment return on the rise in equity plus debt, third quarter of 2026 annualized", "value": "~13.8%", "kind": "estimate", "formula": "(2,263 - 1,749) x 4 x (1 - 291 / 1,370) / ((21,023 + 1,594 + 710 + 17,802) - (19,469 + 1 + 1,136 + 8,758)); segment profit excludes corporate costs, so this flatters the return", "cites": ["S1"]},
  {"key": "incremental_roic", "label": "Boyd Thermal segment operating profit against purchase price, annualized, before tax and amortization", "value": "~4.8%", "kind": "estimate", "formula": "257 / 9,549 x 365 / 203 days owned from 12 March to 30 September 2026", "cites": ["S2"]},
  {"key": "customer_funding", "label": "Increase in deferred revenue, which holds customer deposits and advance billings, first nine months of 2026", "value": "$274 million", "kind": "derived", "formula": "1,197 - 923", "cites": ["S2"]},
  {"key": "other", "label": "Deferred revenue increase as a share of capital expenditure, first nine months of 2026", "value": "38%", "kind": "derived", "formula": "274 / 721; unbilled receivables rose 1,158 - 759 = 399 over the same period", "cites": ["S1", "S2"]},
  {"key": "other", "label": "Electrical Americas backlog in years of trailing four-quarter sales, 30 September 2026", "value": "1.05", "kind": "derived", "formula": "15,993 / (3,506 + 3,600 + 3,951 + 4,172)", "cites": ["S1", "S2", "S3", "S4", "S5"]},
 ],
 "absorption": [
  {"scenario": "Electrical Americas sales -10% from the trailing four quarters; margin falls 13.6 basis points per 1% of sales, the leverage the third-quarter bridge implies (300 basis points on 22% growth)", "sales": "$13,706.1 million", "net_income": "$3,682.2 million", "margin": "26.9% (est.)", "kind": "estimate"},
  {"scenario": "Electrical Americas sales -20% from the trailing four quarters, with the same leverage", "sales": "$12,183.2 million", "net_income": "$3,106.9 million", "margin": "25.5% (est.)", "kind": "estimate"},
  {"scenario": "Sales hold at the trailing four quarters but the margin stays at the first-quarter 2026 level", "sales": "$15,229 million", "net_income": "$3,898.6 million", "margin": "25.6% (est.)", "kind": "estimate"},
 ],
 "verdict": "On its own segment data, Eaton's data center business adds profitable volume but not yet operating leverage: Electrical Americas earned 27.4% on its added third-quarter sales against a 30.3% base, and 16.7% over nine months (derived), as inflation and growth costs absorbed most of the gain from volume. Capital intensity is low, at 2.9% of sales, and rising, while customers fund little of it. Acquisitions, not capex, dominate the capital deployed, and Boyd Thermal earned roughly 4.8% a year on its price before tax (estimate). With no cost of capital in the sources, the build cannot yet be called value-accretive; Electrical Americas margins rising back above the 30.3% base while volumes keep growing would prove it.",
 "cites": ["S1", "S2", "S3", "S4", "S5", "S6"],
}

change_view = [
 {"title": "Margins fail to recover", "text": "The bull case assumes pricing catches up with inflation once new capacity runs. If instead Electrical Americas sales fell 10% from the trailing four quarters and its margin fell at the leverage the third-quarter bridge implies, its operating profit would drop to about $3,682.2 million (estimate) from $4,299 million; holding sales flat at the first-quarter 2026 margin of 25.6% would still leave about $3,898.6 million."},
 {"title": "Direct current arrives faster than Eaton's answer", "text": "An 800 VDC design could replace the medium-voltage transformer, low-voltage switchboard, UPS and power-distribution unit in a conventional hall, which is the core of what Eaton sells. Eaton's chief executive says the timing is not under its control. If hyperscalers adopt DC architectures before Eaton's solid-state transformer technology from Resilient Power Systems is commercial at scale, the distribution wallet could move to new suppliers."},
 {"title": "The order surge proves front-loaded", "text": "Backlog counts only firm orders, but Eaton does not disclose how much comes from data centers or on what cancellation terms, and 28% of total backlog is targeted for delivery after twelve months. A pause in data center spending would hit a business that has doubled its long-term debt to buy capacity and cooling, with amortization and interest already holding third-quarter net income to $1,078 million, against $1,010 million a year earlier."},
]

watch = [
 {"when": "Early February 2027, fourth-quarter and full-year 2026 results", "date": "2027-02-03", "estimated": True, "trigger": "Whether fourth-quarter segment margins land in the guided 25.4-25.8% range with organic growth of 13-15%, and what 2027 guidance implies for Electrical Americas margins against the 30.3% of the third quarter of 2025.", "cites": ["S1", "S2"]},
 {"when": "First quarter of 2027, COL Group closing", "date": "2027-03-31", "estimated": True, "trigger": "Completion of the €810 million purchase of COL Group, adding medium-voltage switchgear and manufacturing capacity in Italy for data center and utility customers.", "cites": ["S1"]},
 {"when": "By April 2027, Mobility separation", "date": "2027-04-30", "estimated": True, "trigger": "Closing of the Reverse Morris Trust combining Mobility with Dana, the approximately $1.1 billion cash distribution to Eaton subsidiaries, and how much of it repays debt.", "cites": ["S1"]},
 {"when": "Through 2027, capacity coming on line", "date": "2027-12-31", "estimated": True, "trigger": "Whether capital expenditure above the approximately $1.15 billion planned for 2026 brings Electrical Americas shipments closer to orders, with book-to-bill easing from 1.3, and lifts margins.", "cites": ["S2"]},
]

events = {"2026-03": "Boyd Thermal acquisition", "2026-05": "First-quarter results", "2026-07": "Second-quarter results", "2026-09": "COL Group agreement", "2026-11": "Third-quarter results"}
sv_rows = []
for x in vel:
    r = {"month": x["month"], "raw": x["raw"], "weighted": x["weighted"], "by_theme": {"operating": x["operating"], "market": x["market"], "other": x["other"]}}
    if x["month"] in events: r["event"] = events[x["month"]]
    sv_rows.append(r)

figures = [
 {"type": "financials", "title": "Electrical Americas sales and operating profit, by quarter",
  "caption": "$ millions, segment operating profit before corporate items, as printed in Eaton's results releases. The 2025 quarters are the comparative figures printed in the 2026 releases, except the fourth quarter, which is from the fourth-quarter 2025 release.",
  "labels": {"series": {"sales": "Electrical Americas sales", "net_income": "Electrical Americas operating profit"}, "margin": "operating margin"},
  "cites": ["S1", "S3", "S4", "S5"],
  "rows": [
   {"period": "Q1 2025", "sales": 3010, "net_income": 904},
   {"period": "Q2 2025", "sales": 3350, "net_income": 987},
   {"period": "Q3 2025", "sales": 3410, "net_income": 1034},
   {"period": "Q4 2025", "sales": 3506, "net_income": 1046},
   {"period": "Q1 2026", "sales": 3600, "net_income": 922},
   {"period": "Q2 2026", "sales": 3951, "net_income": 1088},
   {"period": "Q3 2026", "sales": 4172, "net_income": 1243},
  ]},
 {"type": "unit_economics_bridge", "title": "From margin to capital: the Electrical Americas unit economics bridge",
  "caption": "Left: Electrical Americas operating margin in the third quarter of 2025, on the year-over-year increment and in the third quarter of 2026. Centre: company capital expenditure in the first nine months of 2026 against operating cash flow and the rise in deferred revenue. Right: trailing four-quarter Electrical Americas operating profit and three scenarios (estimates).",
  "method": "Segment sales and operating profit from Eaton's quarterly results releases; capital expenditure, operating cash flow and deferred revenue from the third-quarter 2026 quarterly report. Scenarios apply the margin leverage implied by the third-quarter bridge (300 basis points from 22% higher sales, about 13.6 basis points per 1% of sales) to the trailing four quarters, or hold the first-quarter 2026 margin of 25.6%.",
  "labels": {"funding": "Operating cash flow and deferred revenue growth", "series": {"sales": "Electrical Americas sales", "net_income": "Electrical Americas operating profit"}, "margin": "operating margin"},
  "cites": ["S1", "S2", "S3", "S4", "S5"],
  "rows": [
   {"panel": "margin", "label": "Third quarter of 2025, base", "value": "30.3%", "kind": "reported"},
   {"panel": "margin", "label": "Year-over-year increment", "value": "27.4%", "kind": "derived"},
   {"panel": "margin", "label": "Third quarter of 2026, blended", "value": "29.8%", "kind": "reported"},
   {"panel": "capital", "role": "capex", "label": "Capital expenditure, first nine months of 2026", "value": "$721 million", "kind": "reported"},
   {"panel": "capital", "role": "funding", "label": "Net cash provided by operating activities, first nine months of 2026", "value": "$2,943 million", "kind": "reported"},
   {"panel": "capital", "role": "funding", "label": "Increase in deferred revenue, first nine months of 2026", "value": "$274 million", "kind": "derived"},
   {"panel": "absorption", "label": "Trailing four quarters, actual", "sales": "$15,229 million", "net_income": "$4,299 million", "margin": "28.2%", "kind": "derived"},
  ]},
 {"type": "where_they_play", "title": "Where Eaton plays in a data center",
  "caption": "Eaton sells the electrical path from the utility connection to the rack, and since March 2026 liquid cooling through Boyd Thermal. Its filings describe no server, accelerator or networking products.",
  "cites": ["S1", "S2", "S6"],
  "rows": [
   {"area": "power_train", "role": "plays", "label": "Power distribution, switchgear, circuit protection and power quality", "note": "Electrical Americas third-quarter sales of $4.2 billion; Electrical Global $2.7 billion."},
   {"area": "cooling", "role": "plays", "label": "Liquid cooling (Boyd Thermal)", "note": "$257 million of segment operating profit on $1,058 million of sales since the March 2026 acquisition."},
   {"area": "building_shell", "role": "plays", "label": "Pre-integrated modular power enclosures and power modules", "note": "Fibrebond, bought for $1.43 billion in April 2025; a 49% stake in NordicEPOD."},
   {"area": "compute", "role": "adjacent", "label": "Servers and accelerators", "note": "Supplied by others."},
   {"area": "main_distribution", "role": "adjacent", "label": "Networking", "note": "Supplied by others."},
   {"area": "storage", "role": "adjacent", "label": "Storage", "note": "Supplied by others."},
  ]},
 {"type": "agreements_timeline", "title": "Acquisitions, stakes and separations",
  "caption": "Each row starts in the month Eaton completed or signed the deal. Values are as disclosed, net of cash acquired where stated. COL Group and the Mobility separation had not closed at the cut-off.",
  "cites": ["S1", "S2", "S6"],
  "rows": [
   {"who": "NordicEPOD, standardized data center power modules (Nordic region)", "date": "2024-05", "value": "49% stake", "note": "Designs and assembles power modules for data centers", "start": None, "end": None, "kind": "investment"},
   {"who": "Fibrebond, modular power enclosures", "date": "2025-04", "value": "$1.43 billion", "note": "Reported in Electrical Americas", "start": None, "end": None, "kind": "acquisition"},
   {"who": "Resilient Power Systems, solid-state transformer technology", "date": "2025-08", "value": "Price not disclosed in the filings cited", "note": "Accelerates solid-state transformers for data centers and energy storage", "start": None, "end": None, "kind": "acquisition"},
   {"who": "Boyd Thermal, liquid cooling and thermal systems", "date": "2026-03", "value": "$9.55 billion", "note": "Reported in Electrical Global; more than 6,000 employees", "start": None, "end": None, "kind": "acquisition"},
   {"who": "Mobility separation via Reverse Morris Trust with Dana", "date": "2026-06", "value": "Approximately $1.1 billion cash distribution", "note": "Eaton shareholders to own 50.1% of the combined company; close expected in the first four months of 2027", "start": None, "end": None, "kind": "divestiture"},
   {"who": "COL Group, medium-voltage switchgear (Italy)", "date": "2026-09", "value": "€810 million ($921 million)", "note": "Agreement signed; close expected in the first quarter of 2027", "start": None, "end": None, "kind": "acquisition"},
  ]},
 {"type": "profit_pool", "title": "Where the profit sits, and what 800 VDC power changes",
  "caption": "Latest reported quarter, operating profit. Here the passive layer is electrical distribution and the active/system layer is critical power and thermal systems. Every company serves end markets beyond data centers, so these are business sizes, not data center wallets. Siemens's row is in euros; Boyd Thermal's covers 12 March to 30 September 2026.",
  "method": "Segment or company operating profit from each results release: Eaton's third quarter of 2026, Hubbell's third quarter, Siemens's fourth fiscal quarter of 2026 and Vertiv's third quarter. 800 VDC effects from Converge Digest's account of Heron's design and from Utility Dive's interview with Eaton's chief executive.",
  "labels": {"layers": {"passive": "Electrical distribution", "active_system": "Critical power and thermal systems", "compute": "Compute"}, "shift": "800 VDC power"},
  "cites": ["S1", "S2", "S8", "S9", "S11", "S15", "S16"],
  "rows": [
   {"layer": "passive", "item": "Eaton Electrical Americas, quarter operating profit", "value": "$1,243 million", "unit": "USD", "kind": "reported", "cpo_effect": "An 800 VDC design may replace the medium-voltage transformer and low-voltage switchboard of a 480 VAC hall; Eaton is investing in solid-state transformers"},
   {"layer": "passive", "item": "Hubbell Electrical Solutions, quarter operating income", "value": "$168 million", "unit": "USD", "kind": "reported", "cpo_effect": ""},
   {"layer": "passive", "item": "Siemens Smart Infrastructure, quarter profit", "value": "€1,468 million", "unit": "EUR", "kind": "reported", "cpo_effect": ""},
   {"layer": "active_system", "item": "Vertiv, quarter operating profit", "value": "$984 million", "unit": "USD", "kind": "reported", "cpo_effect": "The uninterruptible power supply and power-distribution unit are also among the elements an 800 VDC design may replace"},
   {"layer": "active_system", "item": "Eaton Electrical Global, quarter operating profit", "value": "$576 million", "unit": "USD", "kind": "reported", "cpo_effect": ""},
   {"layer": "active_system", "item": "Boyd Thermal, segment operating profit since acquisition", "value": "$257 million", "unit": "USD", "kind": "reported", "cpo_effect": ""},
   {"layer": "passive", "item": "Eaton content per megawatt of data center capacity", "value": "Not disclosed: needs data center sales and megawatts served", "unit": "USD per MW", "kind": "unsized", "cpo_effect": "Would show how much of the distribution wallet a DC design moves"},
  ]},
 {"type": "peers", "title": "Peers by layer",
  "caption": "Latest reported quarter, year-over-year revenue growth in reporting currency, organic where the company gives it. Passive here means broad-line electrical distribution and grid equipment; active/system means data center power and thermal systems. Fiscal periods and segment definitions differ, so the comparison is not like for like.",
  "method": "Growth and revenue from each company's results release. Siemens's growth is its comparable figure, excluding currency and portfolio effects. Modine gives reported growth only.",
  "labels": {"layers": {"passive": "Electrical distribution and grid equipment", "active_system": "Data center power and thermal systems"}},
  "cites": ["S1", "S7", "S8", "S9", "S10", "S11", "S12", "S13"],
  "rows": [
   {"company": "Eaton", "segment": "Electrical Americas", "layer": "passive", "currency": "USD", "growth": 22, "growth_basis": "organic", "revenue": "$4.2 billion", "note": "Third quarter 2026; 22% reported"},
   {"company": "Eaton", "segment": "Electrical Global", "layer": "passive", "currency": "USD", "growth": 27, "growth_basis": "organic", "revenue": "$2.7 billion", "note": "Third quarter 2026; 58% reported, Boyd Thermal added 31%"},
   {"company": "Schneider Electric", "segment": "Energy Management", "layer": "passive", "currency": "EUR", "growth": 18.8, "growth_basis": "organic", "revenue": "€9,615 million", "note": "Third quarter 2026 revenues; 19.6% reported"},
   {"company": "Siemens", "segment": "Smart Infrastructure", "layer": "passive", "currency": "EUR", "growth": 15, "growth_basis": "organic", "revenue": "€7,239 million", "note": "Fourth fiscal quarter 2026; 16% reported"},
   {"company": "Hubbell", "segment": "Electrical Solutions", "layer": "passive", "currency": "USD", "growth": 22, "growth_basis": "organic", "revenue": "$845 million", "note": "Third quarter 2026; 51% reported"},
   {"company": "GE Vernova", "segment": "Company", "layer": "passive", "currency": "USD", "growth": 18, "growth_basis": "organic", "revenue": "$12.6B", "note": "Third quarter 2026; 27% reported"},
   {"company": "Vertiv", "segment": "Company", "layer": "active_system", "currency": "USD", "growth": 55, "growth_basis": "organic", "revenue": "$4,313 million", "note": "Third quarter 2026; 61% reported"},
   {"company": "Modine", "segment": "Data Centers", "layer": "active_system", "currency": "USD", "growth": 95, "growth_basis": "reported", "revenue": "$439.7 million", "note": "Second fiscal quarter 2027"},
   {"company": "Johnson Controls", "segment": "Company", "layer": "active_system", "currency": "USD", "growth": 12, "growth_basis": "organic", "revenue": "$7.1 billion", "note": "Fourth fiscal quarter 2026; 10% reported"},
  ]},
 {"type": "signal_velocity", "title": "Signal velocity, weighted",
  "caption": "Tier-weighted operating signal against tier-weighted market commentary, per month, January to November 2026, after removing headlines about namesakes (Eaton County, the Eaton Fire, Eaton Vance and similar); raw distinct-headline counts and the unclassed remainder in the data table. December is excluded because the window holds only its first days.",
  "method": "Each distinct headline is weighted by source tier: issuer or partner release, SEC filing or newswire 1.0, named trade or business publisher 0.6, social, aggregator or stock-commentary site 0.25. Each is classed by theme from its headline: operating (products, capacity, orders, backlog, acquisitions, contracts, results), market commentary (share price, ratings, analysts) or other.",
  "cites": ["S14"],
  "rows": sv_rows},
]

sources = [
 {"id": "S1", "title": "Eaton third quarter 2026 results release (Form 8-K exhibit 99)", "url": "https://www.sec.gov/Archives/edgar/data/1551182/000155118226000037/etn09302026exhibit99.htm", "date": "2026-11-03", "tier": "VRF", "used_for": "Third-quarter and nine-month results, segment results, orders and backlog growth, guidance, balance sheet, acquisitions, COL Group and the Mobility separation"},
 {"id": "S2", "title": "Eaton quarterly report for the period ended 30 September 2026 (Form 10-Q)", "url": "https://www.sec.gov/Archives/edgar/data/1551182/000155118226000040/etn-20260930.htm", "date": "2026-11-03", "tier": "VRF", "used_for": "Segment backlog, orders and book-to-bill, margin bridges, products and systems sales, deferred revenue, capex by segment, cash flows, Boyd Thermal and segment descriptions"},
 {"id": "S3", "title": "Eaton second quarter 2026 results release (Form 8-K exhibit 99)", "url": "https://www.sec.gov/Archives/edgar/data/1551182/000155118226000027/etn06302026exhibit99.htm", "date": "2026-07-31", "tier": "VRF", "used_for": "Second-quarter segment results, margins and guidance"},
 {"id": "S4", "title": "Eaton first quarter 2026 results release (Form 8-K exhibit 99)", "url": "https://www.sec.gov/Archives/edgar/data/1551182/000155118226000010/etn03312026exhibit99.htm", "date": "2026-05-05", "tier": "VRF", "used_for": "First-quarter segment results, margins and guidance"},
 {"id": "S5", "title": "Eaton fourth quarter 2025 results release (Form 8-K exhibit 99)", "url": "https://www.sec.gov/Archives/edgar/data/1551182/000155118226000002/etn12312025exhibit99.htm", "date": "2026-02-03", "tier": "VRF", "used_for": "Fourth-quarter and full-year 2025 results, segment results, orders and initial 2026 guidance"},
 {"id": "S6", "title": "Eaton annual report for 2025 (Form 10-K)", "url": "https://www.sec.gov/Archives/edgar/data/1551182/000155118226000007/etn-20251231.htm", "date": "2026-02-26", "tier": "VRF", "used_for": "Acquisition rationale (Resilient, Fibrebond, Boyd Thermal), NordicEPOD stake, year-end backlog and 2025 capex"},
 {"id": "S7", "title": "Schneider Electric third quarter 2026 revenues release", "url": "https://www.se.com/ww/en/assets/pdf/release-Q3-revenues-2026", "date": "2026-10-16", "tier": "VRF", "used_for": "Peer: Energy Management revenues and organic growth"},
 {"id": "S8", "title": "Siemens earnings release, fourth quarter fiscal 2026", "url": "https://assets.new.siemens.com/siemens/assets/api/uuid:16651110-e5c9-4b73-91bd-e6fa7217c75f/2026-q4-earnings-release-en.pdf", "date": "2026-11-12", "tier": "VRF", "used_for": "Peer: Smart Infrastructure revenue, growth, profit and margin"},
 {"id": "S9", "title": "Hubbell third quarter 2026 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/48898/000162828026067421/exhibit991_10272026.htm", "date": "2026-10-27", "tier": "VRF", "used_for": "Peer: Electrical Solutions sales, organic growth, operating income and margin"},
 {"id": "S10", "title": "GE Vernova third quarter 2026 results release (Form 8-K exhibit 99)", "url": "https://www.sec.gov/Archives/edgar/data/1996810/000199681026000162/gevpressrelease3q26.htm", "date": "2026-10-28", "tier": "VRF", "used_for": "Peer: revenue and organic growth"},
 {"id": "S11", "title": "Vertiv third quarter 2026 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1674101/000162828026067707/q32026exhibit991vrt10282026.htm", "date": "2026-10-28", "tier": "VRF", "used_for": "Peer: sales, organic growth, operating profit and adjusted operating margin"},
 {"id": "S12", "title": "Modine second quarter fiscal 2027 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/67347/000110465926122032/mod-ex99d1.htm", "date": "2026-11-03", "tier": "VRF", "used_for": "Peer: Data Centers segment sales and growth"},
 {"id": "S13", "title": "Johnson Controls fourth quarter fiscal 2026 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/833444/000083344426000101/q4exh991xq4fy26earningsrel.htm", "date": "2026-10-27", "tier": "VRF", "used_for": "Peer: sales and organic growth"},
 {"id": "S14", "title": "Faraday evidence pack for Eaton, weighted signal computation", "url": "faraday:evidence-pack/9f03dab5-c56a-4d7e-a983-55a171fb1fa7", "date": "2026-12-03", "tier": "VRF", "used_for": "Weighted signal velocity and headline counts"},
 {"id": "S15", "title": "Utility Dive: Eaton CEO says AC to DC migration for data centers 'is real'", "url": "https://www.utilitydive.com/news/eaton-ceo-ac-to-dc-migration-is-real-because-of-large-power-savings/873887/", "date": "2026-11-05", "tier": "SRC", "used_for": "Eaton's position on the AC to DC shift and solid-state transformers"},
 {"id": "S16", "title": "Converge Digest: Vantage reserves Heron 800 VDC power", "url": "https://convergedigest.com/vantage-heron-1gw-800-vdc-power-capacity/", "date": "2026-10-21", "tier": "SRC", "used_for": "800 VDC architecture, the equipment it may replace and the suppliers developing it"},
]

def D(value, formula, *inputs):
    return {"value": value, "formula": formula, "inputs": [{"value": v, "source": s} for v, s in inputs]}
def I(src, *xs):
    return [(x, src) for x in xs]

TTM_S = "(3506 + 3600 + 3951 + 4172)"
TTM_P = "(1046 + 922 + 1088 + 1243)"
ttm_in = I("S5", "3,506", "1,046") + I("S4", "3,600", "922") + I("S3", "3,951", "1,088") + I("S1", "4,172", "1,243")
LEV = "0.03 / 0.22"
lev_in = I("S2", "300", "22%")
ROIC = "(2263 - 1749) * 4 * (1 - 291 / 1370) / ((21023 + 1594 + 710 + 17802) - (19469 + 1 + 1136 + 8758))"

derived = [
 D("$20,374 million", "15993 + 4381", *I("S2", "15,993", "4,381")),
 D("$13,992 million", "12009 + 1983", *I("S2", "12,009", "1,983")),
 D("45.6%", "((15993 + 4381) - (12009 + 1983)) / (12009 + 1983)", *I("S2", "15,993", "4,381", "12,009", "1,983")),
 D("27.4%", "(1243 - 1034) / (4172 - 3410)", *I("S1", "1,243", "1,034", "4,172", "3,410")),
 D("$209 million", "1243 - 1034", *I("S1", "1,243", "1,034")),
 D("$762 million", "4172 - 3410", *I("S1", "4,172", "3,410")),
 D("24.5%", "(576 - 330) / (2727 - 1724)", *I("S1", "576", "330", "2,727", "1,724")),
 D("16.7%", "(3253 - 2926) / (11723 - 9770)", *I("S1", "3,253", "2,926", "11,723", "9,770")),
 D("$1,953 million", "11723 - 9770", *I("S1", "11,723", "9,770")),
 D("$327 million", "3253 - 2926", *I("S1", "3,253", "2,926")),
 D("22.2%", "(1449 - 983) / (7189 - 5086)", *I("S1", "1,449", "983", "7,189", "5,086")),
 D("19.6%", "((3253 + 1449) - (2926 + 983)) / ((11723 + 7189) - (9770 + 5086))", *I("S1", "3,253", "1,449", "2,926", "983", "11,723", "7,189", "9,770", "5,086")),
 D("77.1%", "(4172 + 2727) / 8947", *I("S1", "4,172", "2,727", "8,947")),
 D("80.4%", "(1243 + 576) / 2263", *I("S1", "1,243", "576", "2,263")),
 D("56.1%", "(1271 - 814) / 814", *I("S2", "1,271", "814")),
 D("11.7%", "(2901 - 2596) / 2596", *I("S2", "2,901", "2,596")),
 D("79.9%", "(1777 - 988) / 988", *I("S2", "1,777", "988")),
 D("2.9%", "721 / 24929", ("721", "S2"), ("24,929", "S1")),
 D("2.6%", "527 / 20393", ("527", "S2"), ("20,393", "S1")),
 D("94.7%", "(259 - 133) / 133", *I("S2", "259", "133")),
 D("2.3%", "268 / 11723", ("268", "S2"), ("11,723", "S1")),
 D("3.6%", "259 / 7189", ("259", "S2"), ("7,189", "S1")),
 D("25.1%", "(1150 - 919) / 919", ("$1.15 billion", "S2"), ("$919 million", "S6")),
 D("$274 million", "1197 - 923", *I("S2", "1,197", "923")),
 D("38%", "274 / 721", *I("S2", "1,197", "923", "721")),
 D("$399 million", "1158 - 759", *I("S2", "$1,158 million", "$759 million")),
 D("21.2%", "291 / 1370", *I("S1", "291", "1,370")),
 D("13.8%", ROIC, *I("S1", "2,263", "1,749", "291", "1,370", "21,023", "1,594", "710", "17,802", "19,469", "1,136", "8,758")),
 D("24.3%", "257 / 1058", ("$257 million", "S2"), ("$1,058 million", "S2")),
 D("4.8%", "257 / 9549 * 365 / 203", ("$257 million", "S2"), ("9,549", "S2")),
 D("1.05", "15993 / " + TTM_S, ("15,993", "S2"), *I("S5", "3,506"), *I("S4", "3,600"), *I("S3", "3,951"), *I("S1", "4,172")),
 D("$15,229 million", TTM_S, *ttm_in),
 D("$4,299 million", TTM_P, *ttm_in),
 D("28.2%", f"{TTM_P} / {TTM_S}", *ttm_in),
 D("$13,706.1 million", f"{TTM_S} * 0.9", *ttm_in),
 D("$3,682.2 million", f"{TTM_S} * 0.9 * ({TTM_P} / {TTM_S} - {LEV} * 0.1)", *ttm_in, *lev_in),
 D("26.9%", f"{TTM_P} / {TTM_S} - {LEV} * 0.1", *ttm_in, *lev_in),
 D("13.6", "0.03 / 0.22 * 100", *lev_in),
 D("$12,183.2 million", f"{TTM_S} * 0.8", *ttm_in),
 D("$3,106.9 million", f"{TTM_S} * 0.8 * ({TTM_P} / {TTM_S} - {LEV} * 0.2)", *ttm_in, *lev_in),
 D("25.5%", f"{TTM_P} / {TTM_S} - {LEV} * 0.2", *ttm_in, *lev_in),
 D("$3,898.6 million", f"{TTM_S} * 0.256", *ttm_in, ("25.6%", "S4")),
 D("64.2%", "168.5 / 262.55", *I("S14", "168.5", "262.55")),
 D("36.8%", "11.3 / 30.7", *I("S14", "11.3", "30.7")),
 D("€1,468 million", "1468", ("1,468", "S8")),
 D("€9,615 million", "9615", ("9,615", "S7")),
 D("€7,239 million", "7239", ("7,239", "S8")),
]

spec = {
 "company_uid": "cmp_8e6e0bfaf3487255",
 "title": "Eaton: the power train behind the AI data center",
 "subtitle": "Power distribution, power quality and now liquid cooling for data centers drive record orders; the test is whether margins catch up with a capacity build and a debt-funded acquisition spree.",
 "punchline": punchline, "tier": "standard", "as_of": "2026-12-03", "byline": "Faraday Intelligence",
 "thesis": thesis, "logo": None, "tiles": tiles, "sections": sections, "figures": figures, "take": take,
 "unit_economics": unit_economics, "change_view": change_view, "watch": watch, "sources": sources,
 "derived": derived,
 "change_log": "v1, 2026-12-03: spec written from BL4 evidence pack 9f03dab5-c56a-4d7e-a983-55a171fb1fa7 and SEC EDGAR primary documents fetched the same day; peer releases reused verbatim from the Schneider Electric and Siemens briefing evidence.",
}

NUM = re.compile(r"\$\s?(\d{1,3}(?:,\d{3})+|\d+)(\.\d+)?\s?million")
def keys(t):
    out = set()
    for m in re.finditer(r"(?<![A-Za-z0-9_.,])(\d{1,3}(?:,\d{3})+|\d+)(\.\d+)?(?![\d.,]?\d)(?![A-Za-z_])(?!\s?(?:[Mm]illion|[Bb]illion|[Tt]rillion|[Tt]housand|bn|mn|tn|[BMKTkx]\b|%))", t):
        out.add(float(m.group(1).replace(",", "") + (m.group(2) or "")))
    return out
src_keys = {k: keys(v) for k, v in ev.items() if not k.startswith("_")}
have = {x["value"].replace(" (est.)", "") for x in derived}
texts = json.dumps({k: v for k, v in spec.items() if k not in ("derived", "sources")}, ensure_ascii=False)
for m in NUM.finditer(texts):
    val = f"${m.group(1)}{m.group(2) or ''} million"
    if val in have: continue
    n = float(m.group(1).replace(",", "") + (m.group(2) or ""))
    for sid in [f"S{i}" for i in range(1, 17)]:
        if n in src_keys[sid]:
            derived.append(D(val, m.group(1).replace(",", "") + (m.group(2) or ""), (m.group(1) + (m.group(2) or ""), sid)))
            have.add(val)
            break
    else:
        print("NO IDENTITY SOURCE (fine if the source prints it scaled):", val)
json.dump(spec, open(f"{d}/spec.json", "w"), ensure_ascii=False, indent=1)
print("derived", len(derived))
