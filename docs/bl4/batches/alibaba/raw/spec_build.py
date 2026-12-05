import json, sys
d = sys.argv[1]
v = json.load(open(f"{d}/raw/velocity.json"))

S = lambda *a: list(a)
P = lambda text, *cites: {"text": text, "cites": list(cites)}

events = {
    "2026-02": "Report that the three-year capex plan may rise to 480 billion yuan",
    "2026-05": "March-quarter and fiscal-year results",
    "2026-08": "June-quarter results and the HK$80 billion placing",
    "2026-09": "Apsara Conference: Zhenwu V900 and the capacity target",
    "2026-11": "September-quarter results",
}
vel_rows = []
for x in v["rows"]:
    r = {"month": x["month"], "raw": x["raw"], "weighted": x["weighted"],
         "by_theme": {"operating": x["operating"], "market": x["market"], "other": x["other"]}}
    if x["month"] in events:
        r["event"] = events[x["month"]]
    vel_rows.append(r)

spec = {
 "company_uid": "cmp_ffccc52b393d6a9b",
 "title": "Alibaba Group: China's largest AI cloud, and the capital it consumes",
 "subtitle": "AI Cloud and Compute Services grew 53% in the September quarter at a 14.5% EBITA margin, while capital spending ran ahead of the segment's revenue and free cash flow stayed negative.",
 "punchline": "Alibaba Cloud is adding AI customers faster than it can add capacity, so buyers in China and Asia should lock in capacity and chip roadmaps now, while investors judge the build by return on capital, not growth.",
 "tier": "standard",
 "as_of": "2026-12-04",
 "byline": "Faraday Intelligence",
 "thesis": "Alibaba's cloud has turned AI demand into profit growth: AI Cloud and Compute Services revenue rose 53% in the September quarter and each extra yuan of segment revenue earned 23.0% EBITA. The cost is capital. Over six months group capital spending exceeded the segment's revenue, free cash flow was an outflow, and a HK$80 billion share placing now funds the build. Whether returns keep pace with that spending is the question for the next year.",
 "logo": None,
 "tiles": [
  {"value": "53%", "label": "Year-over-year growth in AI Cloud and Compute Services revenue, quarter to September 2026, up from 45% in the June quarter", "cites": ["S1", "S2"]},
  {"value": "23.0%", "label": "Incremental adjusted EBITA margin of the segment, September quarter of 2026 against a year earlier (derived)", "cites": ["S1"]},
  {"value": "108.0%", "label": "Group capital expenditure as a share of AI Cloud and Compute Services revenue, six months to September 2026 (derived)", "cites": ["S1", "S2"]},
  {"value": "HK$80 billion", "label": "Share placing completed in August 2026; all net proceeds go to computing infrastructure and AI data centers", "cites": ["S5"]},
 ],
 "sections": [
  {"kicker": "Alibaba publishes no backlog. Its order book shows up as accelerating external cloud revenue, AI products that keep doubling, and customers paying ahead for capacity.",
   "heading": "The demand evidence",
   "paragraphs": [
    P("Alibaba Cloud does not disclose contracted backlog, so the demand signal has to be read from revenue mix. In the quarter to September 2026, revenue from AI Cloud and Compute Services, the segment that since the June quarter combines Cloud Intelligence Group with the T-Head chip unit, rose 53% to RMB60,973 million (US$9,094 million). Revenue from external customers grew 64%, and recurring revenue from external customers, which excludes compute equipment sales, grew 67%. Growth was 45% in the June quarter, so the segment accelerated as it grew.", "S1", "S2"),
    P("The driver is AI. AI-related product revenue reached RMB17,918 million in the September quarter, up from RMB12,376 million in June and RMB8,971 million in March, and Alibaba says it has now grown at triple-digit rates for the thirteenth consecutive quarter. AI products were 29.4% of segment revenue in the September quarter against 25.6% in June, on the US dollar figures the company prints. Beyond training and inference workloads at AI labs, management names internet, automotive, embodied AI, financial services and biotechnology customers as expanding fastest.", "S1", "S2", "S3"),
    P("Customers are also paying ahead. Free cash flow for the quarter was an outflow of RMB34,472 million, and Alibaba attributes the change to higher cloud infrastructure spending, partly offset by smaller losses in Taobao Instant Commerce and increased customer prepayments for cloud services. Deferred revenue and customer advances on the balance sheet rose from RMB77,415 million at the end of March to RMB90,805 million at the end of September, and non-current deferred revenue from RMB4,885 million to RMB11,033 million. The balance sheet does not split cloud from commerce, so this is an upper bound on cloud prepayments.", "S1"),
    P("Independent recognition supports the share claim. Omdia ranked Alibaba Cloud first in China's AI cloud market with a 38.1% share, and Gartner's 2026 Magic Quadrant for Strategic Cloud Platform Services named it a Leader, the first and only Asia-Pacific provider to receive that placement. Chief executive Eddie Wu told the Apsara Conference that the industry's mid-to-long-term demand far outpaces the company's supply capabilities, which is the language of a capacity-constrained seller rather than a price-cutting one.", "S1", "S2", "S6"),
   ]},
  {"kicker": "Group revenue rose 10% and adjusted EBITA 260% in the September quarter, but capital spending of RMB50,477 million left free cash flow deeply negative.",
   "heading": "The numbers",
   "paragraphs": [
    P("Group revenue in the September quarter was RMB271,519 million (US$40,498 million), up 10%. Income from operations rose 443% to RMB29,116 million and adjusted EBITA rose 260% to RMB32,636 million, mainly because losses in Taobao Instant Commerce narrowed and the cloud business improved. Net income of RMB64,420 million was inflated by investment gains; non-GAAP net income was RMB19,909 million, up 92%.", "S1"),
    P("Within that, AI Cloud and Compute Services earned adjusted EBITA of RMB8,838 million (US$1,318 million), up 121% from RMB4,000 million a year earlier. The segment margin rose to 14.5% from 10.0% a year earlier and 11.6% in the June quarter. In the June quarter segment revenue was RMB48,437 million, up 45%, and adjusted EBITA RMB5,628 million, up 133%. The AI Labs and Applications segment, which holds the Qwen models and consumer apps, lost RMB10,503 million in adjusted EBITA in the September quarter, against a loss of RMB3,435 million a year earlier, partly on higher inference cost for the Qwen app.", "S1", "S2"),
    P("Capital expenditure in the September quarter was RMB50,477 million (US$7,529 million), up 60%, after RMB67,678 million in the June quarter, up 75%. Alibaba gives the reasons as faster scaling of compute capacity, higher prices for a broad range of chip components, more CPU capacity for expected AI agent adoption, and the timing of procurement. In the six months to September capital expenditure totalled RMB118,155 million against RMB70,177 million a year earlier, after RMB126,063 million in the full fiscal year to March 2026.", "S1", "S2", "S3"),
    P("Cash flow carries the strain. Operating cash flow was RMB38,635 million in the six months, up 26%, while free cash flow was an outflow of RMB79,142 million against an outflow of RMB40,655 million a year earlier. Net property and equipment rose from RMB282,699 million to RMB338,907 million in six months. Cash and other liquid investments were still RMB487,929 million (US$72,776 million) at the end of September, so the build is funded from a large balance sheet, new equity and bank debt rather than from current cash generation.", "S1"),
   ]},
  {"kicker": "The increments pay, but at cloud rather than chip-foundry margins, and capital spending now exceeds the revenue of the segment it serves.",
   "heading": "Unit economics: a 23.0% incremental margin against a capital bill larger than segment revenue",
   "paragraphs": [
    P("On Alibaba's own segment numbers, AI Cloud and Compute Services added RMB21,059 million of quarterly revenue and RMB4,838 million of adjusted EBITA between the September quarters of 2025 and 2026, an incremental margin of 23.0%. The June quarter gives 21.4%, and the two quarters together 22.3%. The incremental margin is well above the blended segment margin of 14.5%, which is why the blended margin keeps rising. Six months of data is a short record, but the increment has stayed above a fifth of new revenue in both quarters since the segment was formed.", "S1", "S2"),
    P("Capital intensity is the other side. Group capital expenditure was 18.6% of group revenue in the September quarter and 21.9% over six months, against 14.2% in the same six months of 2025. Measured against the segment it mostly serves, the picture is starker: six-month capital expenditure was 108.0% of AI Cloud and Compute Services revenue, and the September quarter alone 82.8%. Alibaba lists computer equipment and data center construction for the cloud business first among the uses of its capital expenditure, but the total also covers its mobile platforms, logistics infrastructure and office campuses, so these ratios overstate the cloud-only figure.", "S1", "S2"),
    P("A simple same-period return test: the rise in segment adjusted EBITA between the first halves of fiscal 2026 and fiscal 2027, annualised, divided by six months of capital expenditure, gives an incremental pre-tax return of about 13.6% (estimate). That is positive and rising, but it is a return on the first wave of spending; spending this recent is unlikely to be fully in service yet, so in Faraday's judgement depreciation will rise ahead of the revenue it supports. Chief financial officer Toby Xu frames the test the same way, promising disciplined AI investment focused on return on invested capital while targeting positive free cash flow.", "S1", "S2"),
    P("Customers fund only a slice. The rise in deferred revenue and customer advances, current and non-current, equals 16.5% of six-month capital expenditure, and it includes commerce advances. The larger new funding is external: net bank borrowings rose by RMB13,817 million in six months, and the August placing raised HK$80 billion, with net proceeds of HK$79,785 million earmarked about 60% for global computing infrastructure and about 40% for hyperscale AI data centers and cloud upgrades.", "S1", "S5"),
    P("Set against the plan, reported spending is moving fast. Alibaba committed in early 2025 to invest 380 billion yuan in cloud and AI infrastructure over three years, by February 2028, and in February 2026 Chinese media reported it was considering raising that to 480 billion yuan; the company's March-quarter results only say it recently announced a plan to invest in cloud and AI infrastructure. Reported capital expenditure for fiscal 2026 plus the first half of fiscal 2027 already equals 64.3% of the 380 billion yuan figure. That comparison is Faraday arithmetic; group capital expenditure is a broader measure than the plan.", "S1", "S3", "S7"),
   ]},
  {"kicker": "Alibaba is the rare cloud that designs its own accelerators, networking and storage chips, and it is spreading that stack into new regions.",
   "heading": "Capacity and the value chain",
   "paragraphs": [
    P("T-Head, now inside the cloud segment, designs the Zhenwu accelerators. The Zhenwu M890 supernode instance launched in August as China's first supernode architecture able to run inference for models with more than two trillion parameters. The next-generation Zhenwu V900, unveiled at the Apsara Conference in September, is scheduled for commercial release in the first quarter of 2027, together with a supernode product that combines it with Alibaba's own interconnect, networking and storage chips. Wu claimed the V900 can be linked in clusters of up to 500,000; none of the performance claims has been independently verified.", "S1", "S6"),
    P("The chips matter for margins as much as for supply. Wu told analysts in August that he expects profit and gross margins to rise as proprietary chips replace commercially procured ones in Alibaba's data centers. Rising chip component prices were one of the reasons capital expenditure jumped in the September quarter, so in-house silicon is also a hedge on cost, not only on supply.", "S1", "S6"),
    P("The physical footprint is wide and growing. The fiscal 2026 annual report lists data centers in fourteen locations, from the Chinese mainland and Hong Kong through Indonesia, Malaysia, Thailand, the Philippines, Singapore, the UAE, Germany, the UK, Japan, South Korea and Mexico to the United States. Since then Alibaba Cloud has brought its first South American region online in Brazil, announced first regions in Turkey, Finland and the Netherlands to open within 12 months, and added a sixth data center in Malaysia.", "S4", "S8", "S9", "S10"),
    P("At the Apsara Conference Alibaba also set a target of more than 20 gigawatts of cloud capacity by 2032. That is an announced ambition, not a funded plan: it sits outside the filings, Wu conceded that supply chain constraints will affect how quickly capacity comes online, and it should be read alongside the reported capital expenditure above rather than added to it.", "S6"),
   ]},
  {"kicker": "The hyperscale cloud layer is where the profit sits today; the model layer above it is losing money to buy compute.",
   "heading": "The wallet: what each layer earns",
   "paragraphs": [
    P("Inside Alibaba the profit pool is lopsided. AI Cloud and Compute Services earned RMB8,838 million of adjusted EBITA in the September quarter, while AI Labs and Applications lost RMB10,503 million, so the group's own model and consumer AI businesses consumed more than the cloud earned. Some of that loss is cloud revenue: AI labs are among the training and inference customers, and internal customers made up about RMB14 billion of the RMB61 billion segment total in the company's rounded table.", "S1"),
    P("Among dedicated GPU clouds the profits are thinner. CoreWeave earned $207 million of operating income on $3,661 million of revenue in its third quarter, a 6% operating margin, and Nebius reported adjusted EBITDA of $465.8 million on revenue up 571%. Full-stack clouds with their own software and silicon, Alibaba among them, are converting AI demand into profit at higher margins than rented-accelerator models.", "S1", "S12", "S17"),
   ]},
  {"kicker": "Grouped as GPU clouds (passive) and full-stack hyperscale clouds (active/system), Alibaba's cloud is growing faster than AWS and Azure but slower than Google Cloud and Oracle.",
   "heading": "Against the peer set",
   "paragraphs": [
    P("In the latest reported quarters, Alibaba's 53% segment growth compares with 39% for AWS, 48% for Azure, 103% for Google Cloud and 121% for Oracle's cloud infrastructure. CoreWeave grew 168.2% and Nebius 571% from smaller bases. In dollars Alibaba's segment, at US$9,094 million for the quarter, is far smaller than AWS at $46.0 billion and larger only than Oracle's cloud infrastructure among the hyperscale clouds, and it is the only one in the set selling mainly into China.", "S1", "S12", "S13", "S14", "S15", "S16", "S17"),
   ]},
  {"kicker": "Coverage tripled around the August placing and peaked at the September Apsara Conference, and operating news carried most of the weight.",
   "heading": "Market dynamics",
   "paragraphs": [
    P("Faraday's evidence pack holds 425 distinct headlines on Alibaba from January to November 2026, of which 352 came from named trade or business publishers. Monthly volume was in single or low double digits until July, rose to 67 in August with the June-quarter results and the placing, and peaked at 123 in September around the Apsara Conference, with a weighted score of 65.1. November, with the September-quarter results, held 79.", "S11"),
    P("Operating themes dominated: in September 55.75 of the 65.1 weighted points were operating news, against 8.15 for share price and ratings coverage. The pattern is a company being covered for what it builds rather than for its stock, which fits a year in which capital spending, chips and regions were the story.", "S11"),
   ]},
 ],
 "figures": [
  {"type": "financials", "title": "AI Cloud and Compute Services: revenue and adjusted EBITA",
   "caption": "Quarterly segment revenue and adjusted EBITA, RMB million, on the segment structure Alibaba adopted in the June quarter of 2026 (Cloud Intelligence Group plus T-Head), with prior-year quarters as recast by the company.",
   "labels": {"series": {"sales": "Segment revenue", "net_income": "Segment adjusted EBITA"}, "margin": "adjusted EBITA margin"},
   "cites": ["S1", "S2"],
   "rows": [
    {"period": "Jun Q 2025", "sales": 33418, "net_income": 2419},
    {"period": "Sep Q 2025", "sales": 39914, "net_income": 4000},
    {"period": "Jun Q 2026", "sales": 48437, "net_income": 5628},
    {"period": "Sep Q 2026", "sales": 60973, "net_income": 8838},
   ]},
  {"type": "unit_economics_bridge", "title": "From margin to capital: the Alibaba Cloud unit economics bridge",
   "caption": "Left: segment adjusted EBITA margin a year earlier, on the increment and blended, September quarters. Centre: six-month group capital expenditure against operating cash flow and net new bank borrowing. Right: September-quarter segment EBITA under three scenarios (estimates).",
   "method": "Segment revenue and adjusted EBITA from the September and June quarter results announcements; capital expenditure, operating cash flow and bank borrowings from the September-quarter announcement (RMB million). Net new bank borrowing is current plus non-current bank borrowings at the end of September less the same at the end of March. Scenarios move segment EBITA at the September-quarter incremental margin of 23.0%.",
   "labels": {"funding": "Operating cash flow and net new bank borrowing, six months to September 2026", "series": {"sales": "Segment revenue", "net_income": "Segment adjusted EBITA"}, "margin": "adjusted EBITA margin"},
   "cites": ["S1", "S2"],
   "rows": [
    {"panel": "margin", "label": "Sep Q 2025, base", "value": "10.0%", "kind": "derived"},
    {"panel": "margin", "label": "Year-over-year increment", "value": "23.0%", "kind": "derived"},
    {"panel": "margin", "label": "Sep Q 2026, blended", "value": "14.5%", "kind": "reported"},
    {"panel": "capital", "role": "capex", "label": "Capital expenditure, six months", "value": "RMB118,155 million", "kind": "reported"},
    {"panel": "capital", "role": "funding", "label": "Net cash provided by operating activities, six months", "value": "RMB38,635 million", "kind": "reported"},
    {"panel": "capital", "role": "funding", "label": "Net new bank borrowing, six months", "value": "RMB13,817 million", "kind": "derived"},
    {"panel": "absorption", "label": "Sep Q 2026, actual", "sales": "RMB60,973 million", "net_income": "RMB8,838 million", "margin": "14.5%", "kind": "reported"},
   ]},
  {"type": "where_they_play", "title": "Where Alibaba sits in an AI data center",
   "caption": "Alibaba designs the accelerators and much of the networking and storage silicon through T-Head, builds and operates the data centers, and rents the result as cloud services. Power and cooling plant come from suppliers.",
   "cites": ["S1", "S4", "S5", "S6"],
   "rows": [
    {"area": "compute", "role": "plays", "label": "Zhenwu AI accelerators and supernode systems", "note": "Designed by T-Head; Zhenwu V900 commercial release scheduled for the first quarter of 2027."},
    {"area": "rack_row", "role": "plays", "label": "Supernode racks combining accelerators with in-house interconnect and networking chips", "note": "Zhenwu M890 supernode instance launched in August 2026."},
    {"area": "storage", "role": "plays", "label": "Proprietary storage chips and cloud storage services", "note": "Storage and databases are upgraded with placing proceeds."},
    {"area": "building_shell", "role": "plays", "label": "Data center construction and operation", "note": "Data centers in fourteen locations listed in the fiscal 2026 annual report, with new regions since."},
    {"area": "power_train", "role": "adjacent", "label": "Power and electrical plant", "note": "Supplied by others; supply chain constraints may slow new capacity."},
    {"area": "cooling", "role": "adjacent", "label": "Cooling", "note": "Supplied by others."},
   ]},
  {"type": "profit_pool", "title": "Where the profit sits, and what AI inference demand changes",
   "caption": "Latest reported quarter. In this briefing the passive layer is GPU clouds that rent dedicated accelerator capacity, active/system is full-stack hyperscale clouds, and compute is the AI model labs and applications that buy compute. Currencies differ.",
   "method": "Figures from each company's results release: Alibaba for the quarter ended September 2026 (segment adjusted EBITA), CoreWeave and Nebius for their third quarters of 2026.",
   "labels": {"layers": {"passive": "GPU clouds renting accelerator capacity", "active_system": "Full-stack hyperscale clouds", "compute": "AI model labs and applications"}, "shift": "AI inference and agent demand"},
   "cites": ["S1", "S12", "S17"],
   "rows": [
    {"layer": "passive", "item": "CoreWeave, quarter operating income", "value": "$207 million", "unit": "USD", "kind": "reported", "cpo_effect": "Revenue $3,661 million against $1,365 million a year earlier; operating margin 6%"},
    {"layer": "passive", "item": "Nebius, quarter adjusted EBITDA", "value": "$465.8 million", "unit": "USD", "kind": "reported", "cpo_effect": "Revenue up 571% to $980.8 million"},
    {"layer": "active_system", "item": "Alibaba AI Cloud and Compute Services, quarter adjusted EBITA", "value": "RMB8,838 million", "unit": "CNY", "kind": "reported", "cpo_effect": "Up 121%; incremental margin 23.0% as AI-related product revenue grew"},
    {"layer": "compute", "item": "Alibaba AI Labs and Applications, quarter adjusted EBITA", "value": "RMB(10,503) million", "unit": "CNY", "kind": "reported", "cpo_effect": "Loss widened from RMB(3,435) million, partly on higher Qwen app inference cost"},
   ]},
  {"type": "peers", "title": "Peers by layer",
   "caption": "Latest reported quarter. Layers: passive here means GPU clouds that rent dedicated accelerator capacity; active/system means full-stack hyperscale clouds. Growth is year over year in each company's reporting currency, as reported; segments and fiscal periods differ, so the comparison is not like for like.",
   "method": "Reported growth throughout. CoreWeave growth is Faraday arithmetic on its reported revenue. Oracle's quarter ends in August 2026; the others end in September.",
   "labels": {"layers": {"passive": "GPU clouds", "active_system": "Full-stack hyperscale clouds"}},
   "cites": ["S1", "S12", "S13", "S14", "S15", "S16", "S17"],
   "rows": [
    {"company": "Alibaba", "segment": "AI Cloud and Compute Services", "layer": "active_system", "currency": "CNY", "growth": 53, "growth_basis": "reported", "revenue": "US$9,094 million", "note": "External customers up 64%"},
    {"company": "Amazon", "segment": "AWS", "layer": "active_system", "currency": "USD", "growth": 39, "growth_basis": "reported", "revenue": "$46.0 billion"},
    {"company": "Microsoft", "segment": "Azure", "layer": "active_system", "currency": "USD", "growth": 48, "growth_basis": "reported", "revenue": "$33,165 million"},
    {"company": "Alphabet", "segment": "Google Cloud", "layer": "active_system", "currency": "USD", "growth": 103, "growth_basis": "reported", "revenue": "$30.7 billion"},
    {"company": "Oracle", "segment": "Cloud infrastructure", "layer": "active_system", "currency": "USD", "growth": 121, "growth_basis": "reported", "revenue": "$7.4 billion"},
    {"company": "CoreWeave", "segment": "Whole company", "layer": "passive", "currency": "USD", "growth": 168.2, "growth_basis": "reported", "revenue": "$3,661 million"},
    {"company": "Nebius", "segment": "Whole company", "layer": "passive", "currency": "USD", "growth": 571, "growth_basis": "reported", "revenue": "$980.8 million"},
   ]},
  {"type": "agreements_timeline", "title": "Capacity, chip and capital moves, 2026",
   "caption": "Each row starts in the month Alibaba or the reporting publisher disclosed it. Values are as disclosed; the capacity target and the larger capex plan are ambitions or reports, not reported spending.",
   "cites": ["S1", "S5", "S6", "S7", "S8", "S9", "S10"],
   "rows": [
    {"who": "Three-year cloud and AI infrastructure plan", "date": "2026-02", "value": "Reported consideration of 480 billion yuan", "note": "Media report citing an insider; the plan stated in early 2025 was 380 billion yuan", "start": None, "end": None, "kind": "capital"},
    {"who": "Brazil cloud region", "date": "2026-08", "value": "First South American region online", "note": "Local cloud infrastructure for South American customers", "start": None, "end": None, "kind": "capacity"},
    {"who": "Hong Kong share placing", "date": "2026-08", "value": "HK$80 billion", "note": "Net proceeds about 60% to global computing infrastructure, about 40% to hyperscale AI data centers", "start": None, "end": None, "kind": "capital"},
    {"who": "Zhenwu V900 accelerator and 20 gigawatt capacity target", "date": "2026-09", "value": "Unveiled at the Apsara Conference", "note": "Commercial release scheduled for the first quarter of 2027; capacity target set for 2032", "start": None, "end": None, "kind": "product"},
    {"who": "Turkey, Finland and Netherlands cloud regions", "date": "2026-09", "value": "First regions announced", "note": "To open over the next 12 months", "start": None, "end": None, "kind": "capacity"},
    {"who": "Johor, Malaysia data center", "date": "2026-11", "value": "Sixth Malaysian data center", "note": "Third facility in the Johor region", "start": None, "end": None, "kind": "capacity"},
   ]},
  {"type": "signal_velocity", "title": "Signal velocity: weighted coverage of Alibaba, January to November 2026",
   "caption": "Distinct headlines per month in Faraday's evidence pack, weighted by source tier and split by theme. December is excluded as a partial month.",
   "method": "Weights: issuer or partner release, SEC filing or newswire 1.0; named trade or business publisher 0.6; social, aggregator or stock-commentary site 0.25. Theme from the headline: operating (contracts, capacity, products, results), market (share price, ratings, analysts), other. Headlines are de-duplicated by title within each month.",
   "cites": ["S11", "S1", "S2", "S3", "S5", "S6", "S7"],
   "rows": vel_rows},
 ],
 "take": {
  "position": "We think Alibaba Cloud is the strongest AI cloud franchise in China and is capacity-constrained rather than demand-constrained into 2027: buyers should secure capacity and chip roadmaps early, and the business should be judged on whether its 23.0% incremental margin holds while capital spending runs ahead of segment revenue.",
  "basis": "Segment revenue up 53% with external recurring revenue up 67%; AI-related product revenue roughly doubling in six months; segment EBITA margin up to 14.5%; six-month capital expenditure of RMB118,155 million against negative free cash flow, funded partly by a HK$80 billion placing. This is market intelligence, not investment advice.",
  "confidence": "moderate",
  "personas": [
   {"persona": "hyperscale_procurement", "implication": "Alibaba's chief executive says industry demand far outpaces its supply, and customers are already prepaying for cloud services. Buyers needing AI capacity in China or Southeast Asia should commit early, ask for delivery dates tied to specific regions such as the new Malaysian, Brazilian and European sites, and test whether Zhenwu-based instances, due for commercial release in the first quarter of 2027, can meet their model requirements.", "cites": ["S1", "S6", "S8", "S9", "S10"]},
   {"persona": "institutional_investors", "implication": "Each extra yuan of segment revenue earned 23.0% EBITA in the September quarter, but six-month capital expenditure was 108.0% of segment revenue and free cash flow an outflow of RMB79,142 million. The estimated 13.6% incremental pre-tax return is the number to track; management itself frames the test as return on invested capital and positive free cash flow.", "cites": ["S1", "S2"]},
   {"persona": "competing_vendors", "implication": "Alibaba is pulling accelerators, interconnect and storage chips in-house through T-Head, and Wu expects margins to rise as proprietary chips replace purchased ones. Suppliers of commercial accelerators should expect a shrinking share of Alibaba's spending over time, while power, cooling and construction suppliers face a buyer adding regions in Brazil, Europe and Malaysia.", "cites": ["S1", "S6", "S8", "S9", "S10"]},
  ],
 },
 "unit_economics": {
  "metrics": [
   {"key": "incremental_margin", "label": "Incremental segment adjusted EBITA margin, September quarter of 2026 against the September quarter of 2025", "value": "23.0%", "kind": "derived", "formula": "(8,838 - 4,000) / (60,973 - 39,914), RMB million", "cites": ["S1"]},
   {"key": "incremental_margin", "label": "Incremental segment adjusted EBITA margin, June quarter of 2026 against the June quarter of 2025", "value": "21.4%", "kind": "derived", "formula": "(5,628 - 2,419) / (48,437 - 33,418)", "cites": ["S2"]},
   {"key": "incremental_margin", "label": "Incremental segment adjusted EBITA margin, six months to September 2026 against the same period of 2025", "value": "22.3%", "kind": "derived", "formula": "((5,628 + 8,838) - (2,419 + 4,000)) / ((48,437 + 60,973) - (33,418 + 39,914))", "cites": ["S1", "S2"]},
   {"key": "capex_to_sales", "label": "Group capital expenditure to group revenue, September quarter of 2026", "value": "18.6%", "kind": "derived", "formula": "50,477 / 271,519", "cites": ["S1"]},
   {"key": "capex_to_sales", "label": "Group capital expenditure to group revenue, six months to September 2026 (14.2% a year earlier)", "value": "21.9%", "kind": "derived", "formula": "118,155 / 540,472; 70,177 / (247,652 + 247,795) in 2025", "cites": ["S1", "S2"]},
   {"key": "capex_to_sales", "label": "Group capital expenditure to AI Cloud and Compute Services revenue, six months to September 2026", "value": "108.0%", "kind": "derived", "formula": "118,155 / (48,437 + 60,973)", "cites": ["S1", "S2"]},
   {"key": "incremental_roic", "label": "Incremental pre-tax return: annualised rise in six-month segment adjusted EBITA over six-month group capital expenditure", "value": "13.6%", "kind": "estimate", "formula": "((5,628 + 8,838) - (2,419 + 4,000)) x 2 / 118,155", "cites": ["S1", "S2"]},
   {"key": "customer_funding", "label": "Rise in deferred revenue and customer advances, current and non-current, to six-month capital expenditure (includes commerce advances)", "value": "16.5%", "kind": "derived", "formula": "((90,805 - 77,415) + (11,033 - 4,885)) / 118,155", "cites": ["S1"]},
   {"key": "other", "label": "AI-related product revenue as a share of segment revenue, September quarter of 2026 (25.6% in the June quarter)", "value": "29.4%", "kind": "derived", "formula": "US$2,673 million / US$9,094 million; US$1,824 million / US$7,139 million in June", "cites": ["S1", "S2"]},
   {"key": "other", "label": "Reported capital expenditure, fiscal 2026 plus the first half of fiscal 2027, as a share of the 380 billion yuan three-year plan", "value": "64.3%", "kind": "derived", "formula": "(126,063 + 118,155) / 380,000, RMB million", "cites": ["S1", "S3", "S7"]},
  ],
  "absorption": [
   {"scenario": "September-quarter segment revenue -10%, EBITA falls at the 23.0% incremental margin", "sales": "RMB54,875.7 million", "net_income": "RMB7,437.2 million", "margin": "13.6% (est.)", "kind": "estimate"},
   {"scenario": "September-quarter segment revenue -20%, EBITA falls at the same margin", "sales": "RMB48,778.4 million", "net_income": "RMB6,036.5 million", "margin": "12.4% (est.)", "kind": "estimate"},
   {"scenario": "September-quarter segment revenue +10%, EBITA rises at the same margin", "sales": "RMB67,070.3 million", "net_income": "RMB10,238.8 million", "margin": "15.3% (est.)", "kind": "estimate"},
  ],
  "verdict": "On Alibaba's own segment numbers the AI cloud pays at the margin: a 23.0% incremental adjusted EBITA margin in the September quarter, a blended margin up to 14.5%, and an estimated incremental pre-tax return of about 13.6% on six months of capital spending. The strain is capital intensity: group capital expenditure was 108.0% of segment revenue over six months, customer advances covered at most 16.5% of it, and the rest came from operating cash, bank debt and a HK$80 billion placing. A 10% fall in segment revenue at the same incremental margin would cut the segment margin to about 13.6% (estimate). No cost of capital appears in the sources, so this briefing makes no value-creation claim beyond the reported returns.",
  "cites": ["S1", "S2", "S3", "S5", "S7"],
 },
 "change_view": [
  {"title": "Demand outruns chips, not customers", "text": "The case assumes Alibaba can keep adding capacity. Wu concedes supply chain constraints will slow new capacity, and rising chip component prices already pushed up capital spending in the September quarter. If Zhenwu V900 volumes slip past the first quarter of 2027, growth would be capped by supply even with demand intact, and the incremental margin would carry a rising depreciation bill on spending already made."},
  {"title": "Returns stall below the spending", "text": "If segment growth falls back toward the 45% of the June quarter while capital expenditure stays near RMB50 billion a quarter, the estimated 13.6% incremental return would fall and free cash flow would stay negative. A 20% revenue shortfall at the current incremental margin would leave the segment margin near 12.4% (estimate)."},
  {"title": "The model layer keeps losing money", "text": "AI Labs and Applications lost RMB10,503 million in adjusted EBITA in the September quarter. If those losses keep widening faster than cloud profits grow, the group's AI strategy becomes a transfer from cloud margins to consumer AI, and management's target of positive free cash flow would recede."},
 ],
 "watch": [
  {"when": "Late February 2027, December-quarter results", "date": "2027-02-26", "estimated": True, "trigger": "Whether segment revenue growth holds above the 53% of the September quarter and the segment margin above 14.5%, and whether quarterly capital expenditure stays above RMB50 billion.", "cites": ["S1"]},
  {"when": "First quarter of 2027, Zhenwu V900 and new supernode", "date": "2027-03-31", "estimated": True, "trigger": "Commercial release of the Zhenwu V900 and launch of the next-generation supernode, the test of how fast proprietary chips can replace purchased accelerators.", "cites": ["S1", "S6"]},
  {"when": "May 2027, fiscal 2027 results and annual report", "date": "2027-05-20", "estimated": True, "trigger": "Full-year capital expenditure against RMB126,063 million in fiscal 2026, any update to the three-year investment plan, and the year's free cash flow.", "cites": ["S3", "S4", "S7"]},
  {"when": "By September 2027, European regions", "date": "2027-09-30", "estimated": True, "trigger": "Opening of the first Alibaba Cloud regions in Turkey, Finland and the Netherlands, announced to open within 12 months of the Apsara Conference.", "cites": ["S8"]},
 ],
 "sources": [
  {"id": "S1", "title": "Alibaba Group September quarter 2026 results announcement (Form 6-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1577552/000110465926130115/tm2630263d1_ex99-1.htm", "date": "2026-11-19", "tier": "VRF", "used_for": "Segment revenue and adjusted EBITA, AI-related product revenue, capital expenditure, cash flow, balance sheet"},
  {"id": "S2", "title": "Alibaba Group June quarter 2026 results announcement (Form 6-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1577552/000110465926099220/tm2623667d1_ex99-1.htm", "date": "2026-08-20", "tier": "VRF", "used_for": "June-quarter segment revenue and adjusted EBITA, capital expenditure, AI-related product revenue"},
  {"id": "S3", "title": "Alibaba Group March quarter 2026 and fiscal year results announcement (Form 6-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1577552/000110465926060224/tm2614494d1_ex99-1.htm", "date": "2026-05-13", "tier": "VRF", "used_for": "Fiscal 2026 capital expenditure, March-quarter cloud results, investment plan statement"},
  {"id": "S4", "title": "Alibaba Group annual report for the fiscal year ended March 31, 2026 (Form 20-F)", "url": "https://www.sec.gov/Archives/edgar/data/1577552/000119312526231755/baba-20260331.htm", "date": "2026-05-20", "tier": "VRF", "used_for": "Data center locations and fiscal-year capital expenditure"},
  {"id": "S5", "title": "Alibaba Group completion of HK$80 billion placing of new shares (Form 6-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1577552/000119312526365894/baba-ex99_1.htm", "date": "2026-08-26", "tier": "VRF", "used_for": "Placing size and use of proceeds"},
  {"id": "S6", "title": "DatacenterDynamics: Alibaba unveils Zhenwu V900, says cloud capacity will hit 20GW by 2032", "url": "https://www.datacenterdynamics.com/en/news/alibaba-unveils-zhenwu-v900-says-cloud-capacity-will-hit-20gw-by-2032/", "date": "2026-09-22", "tier": "SRC", "used_for": "Capacity target, chip claims, chief executive's comments on supply and margins"},
  {"id": "S7", "title": "DatacenterDynamics: Alibaba considers increasing AI data center capex spend to $69bn over three years", "url": "https://www.datacenterdynamics.com/en/news/alibaba-considers-increasing-ai-data-center-capex-spend-to-69bn-over-three-years-report/", "date": "2026-02-02", "tier": "SRC", "used_for": "The three-year investment plan and the reported possible increase"},
  {"id": "S8", "title": "W.Media: Alibaba Cloud to open cloud regions in Turkey, Finland and Netherlands", "url": "https://w.media/alibaba-cloud-to-open-cloud-regions-in-turkey-finland-and-netherlands/", "date": "2026-09-30", "tier": "SRC", "used_for": "New European and Middle East regions"},
  {"id": "S9", "title": "W.Media: Alibaba Cloud opens sixth data center in Malaysia", "url": "https://w.media/alibaba-cloud-opens-sixth-data-center-in-malaysia/", "date": "2026-11-20", "tier": "SRC", "used_for": "Malaysian expansion"},
  {"id": "S10", "title": "W.Media: Alibaba Cloud's first South American region goes online in Brazil", "url": "https://w.media/alibaba-clouds-first-south-american-region-goes-online-in-brazil/", "date": "2026-08-28", "tier": "SRC", "used_for": "Brazil region"},
  {"id": "S11", "title": "Faraday evidence pack for Alibaba Group, weighted signal velocity", "url": "faraday:evidence-pack/561872c8-ef7b-4496-a8c7-d2e794f6a97e", "date": "2026-12-04", "tier": "VRF", "used_for": "Monthly weighted coverage by tier and theme"},
  {"id": "S12", "title": "CoreWeave third quarter 2026 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1769628/000176962826000461/coreweave3q26earningspress.htm", "date": "2026-11-10", "tier": "VRF", "used_for": "Peer: revenue, operating income"},
  {"id": "S13", "title": "Microsoft first quarter fiscal 2027 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/789019/000119312526436122/msft-ex99_1.htm", "date": "2026-10-28", "tier": "VRF", "used_for": "Peer: Azure revenue and growth"},
  {"id": "S14", "title": "Amazon third quarter 2026 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1018724/000101872426000038/amzn-20260930xex991.htm", "date": "2026-10-29", "tier": "VRF", "used_for": "Peer: AWS revenue and growth"},
  {"id": "S15", "title": "Alphabet third quarter 2026 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1652044/000165204426000080/googexhibit991q32026.htm", "date": "2026-10-28", "tier": "VRF", "used_for": "Peer: Google Cloud revenue and growth"},
  {"id": "S16", "title": "Oracle first quarter fiscal 2027 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1341439/000119312526387905/orcl-ex99_1.htm", "date": "2026-09-10", "tier": "VRF", "used_for": "Peer: cloud infrastructure revenue and growth"},
  {"id": "S17", "title": "Nebius third quarter 2026 results release (Form 6-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1513845/000110465926126008/tm2629571d1_ex99-1.htm", "date": "2026-11-12", "tier": "VRF", "used_for": "Peer: revenue and adjusted EBITDA"},
 ],
 "derived": [],
 "change_log": "v1, 2026-12-04: spec written from BL4 evidence pack 561872c8-ef7b-4496-a8c7-d2e794f6a97e, SEC EDGAR primary documents and trade press fetched the same day.",
}

def D(value, formula, *inputs):
    spec["derived"].append({"value": value, "formula": formula, "inputs": [{"value": a, "source": b} for a, b in inputs]})

D("23.0%", "(8838 - 4000) / (60973 - 39914)", ("8,838", "S1"), ("4,000", "S1"), ("60,973", "S1"), ("39,914", "S1"))
D("21.4%", "(5628 - 2419) / (48437 - 33418)", ("5,628", "S2"), ("2,419", "S2"), ("48,437", "S2"), ("33,418", "S2"))
D("22.3%", "((5628 + 8838) - (2419 + 4000)) / ((48437 + 60973) - (33418 + 39914))", ("5,628", "S2"), ("8,838", "S1"), ("2,419", "S2"), ("4,000", "S1"), ("48,437", "S2"), ("60,973", "S1"), ("33,418", "S2"), ("39,914", "S1"))
D("10.0%", "4000 / 39914", ("4,000", "S1"), ("39,914", "S1"))
D("11.6%", "5628 / 48437", ("5,628", "S2"), ("48,437", "S2"))
D("18.6%", "50477 / 271519", ("RMB50,477 million", "S1"), ("271,519", "S1"))
D("21.9%", "118155 / 540472", ("RMB118,155 million", "S1"), ("RMB540,472 million", "S1"))
D("14.2%", "70177 / (247652 + 247795)", ("RMB70,177 million", "S1"), ("247,652", "S2"), ("247,795", "S1"))
D("82.8%", "50477 / 60973", ("RMB50,477 million", "S1"), ("60,973", "S1"))
D("108.0%", "118155 / (48437 + 60973)", ("RMB118,155 million", "S1"), ("48,437", "S2"), ("60,973", "S1"))
D("13.6%", "((5628 + 8838) - (2419 + 4000)) * 2 / 118155", ("5,628", "S2"), ("8,838", "S1"), ("2,419", "S2"), ("4,000", "S1"), ("RMB118,155 million", "S1"))
D("16.5%", "((90805 - 77415) + (11033 - 4885)) / 118155", ("90,805", "S1"), ("77,415", "S1"), ("11,033", "S1"), ("4,885", "S1"), ("RMB118,155 million", "S1"))
D("29.4%", "2673 / 9094", ("US$2,673 million", "S1"), ("US$9,094 million", "S1"))
D("25.6%", "1824 / 7139", ("US$1,824 million", "S2"), ("US$7,139 million", "S2"))
D("64.3%", "(126063 + 118155) / 380000", ("RMB126,063 million", "S3"), ("RMB118,155 million", "S1"), ("380 billion", "S7"))
D("168.2%", "(3661 - 1365) / 1365", ("3,661", "S12"), ("1,365", "S12"))
D("12.4%", "(8838 - 0.2 * 60973 * (8838 - 4000) / (60973 - 39914)) / (0.8 * 60973)", ("8,838", "S1"), ("4,000", "S1"), ("60,973", "S1"), ("39,914", "S1"))
D("15.3%", "(8838 + 0.1 * 60973 * (8838 - 4000) / (60973 - 39914)) / (1.1 * 60973)", ("8,838", "S1"), ("4,000", "S1"), ("60,973", "S1"), ("39,914", "S1"))
D("$980.8 million", "980.8", ("980.8", "S17"))
D("$465.8 million", "465.8", ("465.8", "S17"))
D("$207 million", "207", ("207", "S12"))
D("$3,661 million", "3661", ("3,661", "S12"))
D("$1,365 million", "1365", ("1,365", "S12"))
D("$33,165 million", "33165", ("$33,165", "S13"))
D("HK$79,785 million", "47871 + 31914", ("HK$47,871 million", "S5"), ("HK$31,914 million", "S5"))

json.dump(spec, open(f"{d}/spec.json", "w"), ensure_ascii=False, indent=1)
print("ok")
