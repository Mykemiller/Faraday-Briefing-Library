import json, re, sys
d = sys.argv[1]
ev = json.load(open(f"{d}/evidence.json"))
V = json.load(open(f"{d}/raw/velocity.json"))["rows"]

def D(value, formula, *inputs):
    return {"value": value, "formula": formula, "inputs": [{"value": v, "source": s} for v, s in inputs]}
def nums(expr, src):
    return [(t, src) for t in sorted(set(re.findall(r"\d+(?:\.\d+)?", expr))) if t not in ("0", "1", "4")]

FIX = "(476 + 607 - 476 * 19460 / 37208)"      # fixed cost of the nonreportable segments, $ millions
CR = "(1 - 19460 / 37208)"                       # QCT contribution ratio after cost of revenues
ue_in = [("476", "S6"), ("607", "S6"), ("19,460", "S6"), ("37,208", "S6")]
w_sum = " + ".join("%g" % r["weighted"] for r in V)
o_sum = " + ".join("%g" % r["operating"] for r in V)
m_sum = " + ".join("%g" % r["market"] for r in V)
x_sum = " + ".join("%g" % r["other"] for r in V)

derived = [
 D("64.7%", "24072 / 37208", ("24,072", "S1"), ("37,208", "S1")),
 D("55.8%", "24072 / 43120", ("24,072", "S1"), ("43,120", "S1")),
 D("$13,136 million", "6004 + 7132", ("6,004", "S1"), ("7,132", "S1")),
 D("24.2%", "(6004 + 7132 - 3957 - 6617) / (3957 + 6617)", ("6,004", "S1"), ("7,132", "S1"), ("3,957", "S1"), ("6,617", "S1")),
 D("147.9%", "(476 - 192) / 192", ("476", "S6"), ("192", "S6")),
 D("$284 million", "476 - 192", ("476", "S6"), ("192", "S6")),
 D("$568 million", "607 - 39", ("607", "S6"), ("39", "S6")),
 D("200%", "(607 - 39) / (476 - 192)", ("607", "S6"), ("39", "S6"), ("476", "S6"), ("192", "S6")),
 D("127.5%", "607 / 476", ("607", "S6"), ("476", "S6")),
 D("$1,083 million", "476 + 607", ("476", "S6"), ("607", "S6")),
 D("$1,159 million", "38367 - 37208", ("38,367", "S1"), ("37,208", "S1")),
 D("$1,569 million", "11670 - 10101", ("11,670", "S1"), ("10,101", "S1")),
 D("135.4%", "(11670 - 10101) / (38367 - 37208)", ("11,670", "S1"), ("10,101", "S1"), ("38,367", "S1"), ("37,208", "S1")),
 D("93.5%", "(2896 - 2142) / (9821 - 9015)", ("2,896", "S1"), ("2,142", "S1"), ("9,821", "S1"), ("9,015", "S1")),
 D("$806 million", "9821 - 9015", ("9,821", "S1"), ("9,015", "S1")),
 D("47.7%", "(37208 - 19460) / 37208", ("37,208", "S6"), ("19,460", "S6")),
 D("49.7%", "(38367 - 19302) / 38367", ("38,367", "S6"), ("19,302", "S6")),
 D("5.78%", "2494 / 43120", ("2,494", "S1"), ("43,120", "S1")),
 D("2.69%", "1192 / 44284", ("1,192", "S1"), ("44,284", "S1")),
 D("22.4%", "2494 / 11145", ("2,494", "S1"), ("11,145", "S1")),
 D("4.5 times", "11145 / 2494", ("11,145", "S1"), ("2,494", "S1")),
 D("2.1 times", "2494 / 1192", ("2,494", "S1"), ("1,192", "S1")),
 D("$4,889 million", "2274 + 2615", ("2,274", "S6"), ("2,615", "S6")),
 D("11.6%", "(607 - 39) / (2274 + 2615)", ("607", "S6"), ("39", "S6"), ("2,274", "S6"), ("2,615", "S6")),
 D("3.0%", "1.8 / 60", ("$1.8 billion", "S6"), ("$60 billion", "S7")),
 D("15%", "3750000 / 25000000", ("3,750,000", "S7"), ("25,000,000", "S7")),
 D("1.37 times", "650 / 476", ("$650 million", "S15"), ("476", "S6")),
 D("10.5 times", "5000 / 476", ("$5B", "S1"), ("476", "S6")),
 D("21.5 times", "107.6 / 5", ("$107.6 billion", "S9"), ("$5B", "S1")),
 D("$1,749 million", f"{FIX} / {CR}", *ue_in),
 D("$1,749 million (est.)", f"{FIX} / {CR}", *ue_in),
 D("$2,600 million", "650 * 4", ("$650 million", "S15")),
 D("$406.1 million", f"650 * 4 * {CR} - {FIX}", ("$650 million", "S15"), *ue_in),
 D("15.6% (est.)", f"(650 * 4 * {CR} - {FIX}) / (650 * 4)", ("$650 million", "S15"), *ue_in),
 D("$1,550.9 million", f"5000 * {CR} - {FIX}", ("$5B", "S1"), *ue_in),
 D("31.0%", f"(5000 * {CR} - {FIX}) / 5000", ("$5B", "S1"), *ue_in),
 D("31.0% (est.)", f"(5000 * {CR} - {FIX}) / 5000", ("$5B", "S1"), *ue_in),
 D("$716.8 million", f"5000 * {CR} - 2 * {FIX}", ("$5B", "S1"), *ue_in),
 D("14.3%", f"(5000 * {CR} - 2 * {FIX}) / 5000", ("$5B", "S1"), *ue_in),
 D("14.3% (est.)", f"(5000 * {CR} - 2 * {FIX}) / 5000", ("$5B", "S1"), *ue_in),
 D("$9.3 billion", "(9.0 + 9.6) / 2", ("$9.0B", "S1"), ("$9.6B", "S1")),
 D("$279 million", "0.03 * 9300", ("3-point", "S15"), ("$9.0B", "S1"), ("$9.6B", "S1")),
 D("407.05", w_sum, *nums(w_sum, "S14")),
 D("59.2%", f"({o_sum}) / ({w_sum})", *nums(o_sum + " " + w_sum, "S14")),
 D("18.9%", f"({m_sum}) / ({w_sum})", *nums(m_sum + " " + w_sum, "S14")),
 D("21.9%", f"({x_sum}) / ({w_sum})", *nums(x_sum + " " + w_sum, "S14")),
 D("7.9 times", "80.85 / 10.25", ("80.85", "S14"), ("10.25", "S14")),
]

thesis = ("Qualcomm is trying to turn a handset chip business into an AI data center supplier. In fiscal 2026 its nonreportable segments, led by Data Center, booked $476 million of revenue and lost $607 million before tax, while handset chips still supplied $24,072 million of $37,208 million QCT revenue. "
  "Amazon's warrant ties vesting to up to $60 billion of payments over ten years and management targets $5 billion of Data Center revenue in fiscal 2027: commitments and targets, not reported sales.")
punchline = ("Treat Qualcomm as a credible second source for inference silicon and server CPUs that is still at its first dollar: the $5 billion fiscal 2027 target is a ramp to verify, not revenue to bank.")

tiles = [
 {"value": "$476 million", "label": "Fiscal 2026 revenue of the nonreportable segments (Data Center, government and Modular), up from $192 million, with a pre-tax loss of $607 million", "cites": ["S6"]},
 {"value": "$5 billion", "label": "Fiscal 2027 Data Center revenue target, reiterated in November 2026: a management target, not reported revenue", "cites": ["S1"]},
 {"value": "$60 billion", "label": "Maximum Amazon payments to which the vesting of its Qualcomm warrant is tied, over ten years: a ceiling, not an order", "cites": ["S7"]},
 {"value": "64.7%", "label": "Handsets' share of QCT revenue in fiscal 2026 (derived: $24,072 million of $37,208 million)", "cites": ["S1"]},
]

P = lambda text, *c: {"text": text, "cites": list(c)}
sections = [
 {"heading": "The order book: commitments, not yet revenue",
  "kicker": "Qualcomm's data center demand rests on two named customers, Amazon and Meta, a warrant that ties equity to purchases and two acquisitions; little of it had reached reported revenue when fiscal 2026 ended.",
  "paragraphs": [
   P("The largest commitment is Amazon's. On September 3, 2026 Qualcomm issued an Amazon affiliate a warrant over up to 25,000,000 shares at an exercise price of $161.26, expiring in September 2036. The shares vest in tranches tied to commercial arrangements, binding purchase orders and actual purchases of Qualcomm server chip products, technology, systems and manufacturing services, up to a maximum amount of $60 billion in payments; 3,750,000 shares, or 15%, vested on issuance against initial purchase commitments. The $60 billion is a ceiling for vesting, not an order. Qualcomm records the warrant as a reduction of revenue as the related sales are recognized and puts its grant-date fair value at $1.8 billion, about 3.0% of the maximum payments (derived).", "S7", "S6", "S15"),
   P("The second named customer is Meta. At its Investor Day on June 24, 2026 Qualcomm announced a multi-year, multi-generation agreement to supply Meta with data center CPUs: the Dragonfly C1000, with more than 250 cores and frequencies above 5 GHz, is planned to power Meta's next-generation server fleet, but its commercial availability is expected only in 2028. By November Qualcomm listed multi-generation design wins with two connectivity customers and three custom silicon or AI accelerator customers, with Amazon in both groups and Meta as its CPU customer. It said it was already in production with Amazon, that AWS accelerators began shipping in October and that optical connectivity was ramping in November. It is also in discussions with new large customers about gigawatt-scale opportunities, which are talks, not commitments.", "S8", "S15"),
   P("Qualcomm bought capability rather than customers. Alphawave IP Group closed on December 18, 2025 for an accounting purchase price of $2.3 billion, mostly $1.8 billion of stock plus $301 million of cash, and its goodwill sits in the Data Center segment. Modular, an AI software platform, closed on July 28, 2026 for 18 million shares, against up to 19.2 million in the June agreement, adding net assets of $2,615 million. Over 35 companies backed the Dragonfly roadmap at its launch, among them HUMAIN, Core42, Supermicro, Foxconn and Micron Technology, but a statement of support is not a purchase.", "S6", "S16", "S8"),
   P("What has reached the income statement is small. Data Center sat in the nonreportable segments in fiscal 2026, alongside the government business and Modular; together they reported $476 million of revenue, up from $192 million, and Qualcomm attributes $235 million of higher equipment and services revenue to Data Center, primarily from Alphawave. From the first quarter of fiscal 2027 Data Center moves into QCT, where Qualcomm expects more than $650 million of it in that quarter, 1.37 times the whole nonreportable line for fiscal 2026 (derived), rising each quarter to a $7 billion annualized run-rate at the year's exit, and $15 billion+ by fiscal 2029. Those are targets; the first reported number arrives with the next quarterly results.", "S6", "S15"),
  ]},
 {"heading": "The numbers",
  "kicker": "Revenue fell 3% in fiscal 2026 as handsets shrank; automotive and IoT grew, and a tax release, not operations, lifted net income.",
  "paragraphs": [
   P("Fiscal 2026 revenue was $43,120 million, down 3% from $44,284 million. QCT, the chip segment, earned $37,208 million, down from $38,367 million, and its earnings before taxes fell 13% to $10,101 million, a 27% margin against 30%. QTL, the licensing segment, was flat at $5,556 million with EBT of $4,022 million, a 72% margin. Handset chips, still the core, fell 13% to $24,072 million, 64.7% of QCT revenue and 55.8% of total revenue (derived). Automotive rose 52% to $6,004 million and IoT 8% to $7,132 million, so non-handset QCT revenue grew 24.2% to $13,136 million (derived).", "S1"),
   P("The fourth quarter showed the trend sharpening. Revenue was $10,322 million, down 8%; QCT fell 8% to $9,015 million, with handsets down 26% to $5,137 million and automotive up 89% to $1,990 million, Qualcomm's first $2 billion automotive quarter. QCT EBT fell 26% to $2,142 million, a 24% margin against 29%, and QTL EBT was $918 million, a 70% margin. Group earnings before taxes were $1,173 million against $2,971 million a year earlier.", "S1"),
   P("Net income misleads in both years. Fiscal 2026 GAAP net income of $13,628 million exceeded earnings before taxes of $9,414 million because of a $5.7 billion income tax benefit from releasing a valuation allowance, booked in the second quarter; fiscal 2025's $5,541 million carried the matching $5.7 billion charge, which turned its fourth quarter into a net loss of $3,117 million. Earnings before taxes is the cleaner series, and it fell 26% in fiscal 2026 from $12,663 million, so the financials figure plots it instead of net income.", "S1", "S3", "S5"),
   P("Costs rose while revenue fell. Research and development reached $10,207 million, 24% of revenue against 20%, including investment in the Data Center business, and gross margin slipped to 53% from 55% on a lower QCT gross margin. Qualcomm points to a broad rise in wafer, assembly, test, packaging and memory costs and is raising prices, with the full benefit expected in QCT gross margins in the second half of fiscal 2027. For the first quarter of fiscal 2027 it guides revenue of $10.4 billion to $11.2 billion and QCT revenue of $9.0 billion to $9.6 billion, including Data Center.", "S1", "S6"),
  ]},
 {"heading": "Unit economics: each new data center dollar has cost two",
  "kicker": "On Qualcomm's own segment figures the data center build loses money at the margin, while the handset decline costs QCT more profit than revenue.",
  "paragraphs": [
   P("Data Center is the Qualcomm business with a negative incremental margin. Nonreportable revenue rose by $284 million in fiscal 2026 while the pre-tax loss widened by $568 million, from $39 million to $607 million: an incremental loss equal to 200% of the added revenue (derived). That is the cost of building a business ahead of its revenue, and Qualcomm says as much: its $701 million rise in research and development spending included investment in Data Center.", "S6"),
   P("The core is losing operating leverage in reverse. QCT revenue fell $1,159 million in fiscal 2026 and its EBT fell $1,569 million, a decremental margin of 135.4% (derived), because cost of revenues rose to $19,460 million while revenue fell; on those figures QCT's gross margin slipped to 47.7% from 49.7% (derived). In the fourth quarter the decremental margin was 93.5% (derived) on an $806 million revenue decline.", "S1", "S6"),
   P("Qualcomm is fabless, but it is spending more on plant. Capital expenditures rose 2.1 times (derived) to $2,494 million from $1,192 million, 5.78% of revenue against 2.69% (derived), and net property, plant and equipment rose to $6,104 million from $4,690 million. Acquisitions took another $1,577 million of cash, with most of the Alphawave and Modular prices paid in shares. Operating cash flow of $11,145 million covered capital spending 4.5 times (derived) and still funded $11,671 million of buybacks and dividends.", "S1", "S6"),
   P("On a same-period, pre-tax basis, the $568 million deterioration in the nonreportable segments set against the $4,889 million of net assets acquired with Alphawave and Modular is an incremental return of about minus 11.6% (estimate). Modular was owned for only two months of the year, so the figure proves little yet, but it is the honest starting point. The Amazon warrant is a second cost of the order book: its $1.8 billion of value comes off revenue as Amazon's purchases are recognized, about 3.0% of the maximum $60 billion (derived).", "S6", "S7"),
   P("The scenarios in the unit economics table treat the fiscal 2026 nonreportable cost base of $1,083 million as fixed and apply QCT's fiscal 2026 ratio of cost of revenues to sales to new revenue, an assumption that flatters custom silicon, which dilutes gross margin. On that basis the business breaks even near $1,749 million of annual revenue (estimate), earns about 31.0% before tax at the $5 billion target and about 14.3% if fixed costs double on the way (estimates). The first-quarter guidance points lower for now: bringing Data Center into QCT takes 3 points off the 20% to 22% QCT EBT margin guided for that quarter, roughly $279 million on the $9.3 billion midpoint of QCT revenue guidance (estimate).", "S6", "S1", "S15"),
  ]},
 {"heading": "Capacity and the value chain",
  "kicker": "Qualcomm sells into the rack: CPUs, inference accelerators, custom silicon and the optics between them. It owns no halls and buys its wafers, packaging and memory.",
  "paragraphs": [
   P("Dragonfly is Qualcomm's data center brand. The AI200 and AI250 accelerators, introduced in October 2025, are joined by the AI300 on an annual cadence. AI250 uses Qualcomm's High Bandwidth Compute, a 3D-stacked near-memory design that the company says reaches 133 TB/s per card, an 18x increase in effective memory bandwidth over AI200, and 6x the bandwidth per watt of high bandwidth memory. Commercial sampling of AI250 with HBC Gen 1 is expected in mid-2027 and of AI300 in 2028, for which Qualcomm expects 4x-8x better performance per watt than GPU-based architectures on memory bandwidth per watt per card. These are design claims, not measured results.", "S8"),
   P("The C1000 CPU, built on custom Oryon cores, targets agentic, general-purpose and AI head-node work, with PCIe Gen 7 and CXL links and support for air and liquid cooling in OCP racks. In connectivity Qualcomm supplies die-to-die, copper and optical links at 800G and 1.6T, from inside the hall to campus-reach deployments of up to 20 km, and it is shipping optical connectivity to Amazon. That puts it in the interconnect layer as well as the accelerator socket.", "S8", "S15", "S6"),
   P("Qualcomm owns no fabs and no data center capacity. Its long-lived tangible assets outside the U.S., mostly in Taiwan and the rest of Asia-Pacific, were $3.8 billion and those in the U.S. $3.0 billion, up from $2.0 billion. Supply is the binding constraint: the annual report warns of rising costs and capacity limits across wafer fabrication, assembly, test, advanced packaging and memory, and says Qualcomm may be unable to satisfy customer demand in full. Inventories rose to $8,640 million from $6,526 million.", "S6", "S1"),
   P("Revenue is concentrated by geography as well as by product. Measured by the customer's headquarters, China including Hong Kong supplied $18,079 million or 42% of fiscal 2026 revenue, the United States 25% and South Korea 22%. Data center sales to American hyperscalers would diversify that mix, which is part of the strategic case for the business beyond its margin.", "S6"),
  ]},
 {"heading": "The wallet: what each layer earns",
  "kicker": "",
  "paragraphs": [
   P("Almost all of Qualcomm's profit sits in what this briefing calls the passive layer, handset and edge chips plus licensing. QTL alone earned $4,022 million before tax in fiscal 2026 on a 72% margin, while the nonreportable segments lost $607 million. The compute layer is where the money is: NVIDIA reported $107.6 billion of Data Center revenue in a single quarter, about 21.5 times Qualcomm's fiscal 2027 annual target (derived). Qualcomm's bet is that inference shifts value toward performance per watt and memory bandwidth, where its low-power heritage counts, and that custom silicon brings volume even at lower gross margins.", "S1", "S6", "S9", "S15"),
   P("No source gives Qualcomm's profit per accelerator, per CPU or per rack, so the profit pool figure leaves those unsized. The company's own yardstick is a long-term QCT EBT margin target of 30%, unchanged after Data Center joined the segment; reaching it with a growing custom silicon mix depends on the pricing actions now under way and on Data Center reaching scale.", "S15", "S1"),
  ]},
 {"heading": "Against the peer set",
  "kicker": "",
  "paragraphs": [
   P("In the peer table the passive layer is handset and PC client silicon and licensing, and the active/system layer is data center silicon. Qualcomm's passive businesses shrank: QCT revenue fell 8% and QTL 7% in the fourth quarter, close to Intel's client group, down 5%. In data center silicon everyone grew fast from much larger bases: NVIDIA's Data Center revenue rose 110% to $107.6 billion, AMD's 97% to $8.5 billion, Broadcom's AI semiconductor revenue 221% to $16.7 billion, Marvell's data center revenue 75% to $2,650.4 million and Intel's Data Center and AI group 78% to $7,318 million. Qualcomm's nonreportable segments grew 147.9% (derived), but to $476 million for a whole year.", "S1", "S6", "S9", "S10", "S11", "S12", "S13"),
   P("Periods differ, and Qualcomm's line includes non-data-center units, so the comparison shows orders of magnitude rather than share. Qualcomm's arguments are differentiation, not scale: a custom-core server CPU with a hyperscale customer, an inference accelerator built around near-memory compute rather than high bandwidth memory, and connectivity bundled with custom silicon. Broadcom, a custom accelerator and networking supplier to hyperscalers, is the closest model, and its quarterly AI revenue alone is more than three times Qualcomm's annual target.", "S12", "S8", "S15", "S1"),
  ]},
 {"heading": "Market dynamics",
  "kicker": "Coverage jumped with each data center announcement, the June Investor Day, the September Amazon warrant and the November results, while share-price commentary carried under a fifth of the weight.",
  "paragraphs": [
   P("Faraday's evidence pack holds 729 distinct Qualcomm headlines from January to November 2026, only 30 of them at the top tier of issuer and partner releases, filings and newswires. Weighted by source tier, coverage ran between 9.25 and 11.45 a month from January to May, jumped to 71.15 in June, when Qualcomm unveiled Dragonfly and the Meta agreement, peaked at 80.85 in September with the Amazon warrant, 7.9 times January's level (derived), and stood at 72.8 in November after the results.", "S14"),
   P("Operating news, products, deals and results, carried 59.2% of the weighted total and market commentary 18.9% (derived). The remaining 21.9% (derived) is broad coverage that names Qualcomm without a clear operating or market theme, and it rose to 26.3 in October. Momentum reads neutral: attention follows Qualcomm's own announcements rather than leading them, and the market is waiting for reported Data Center revenue.", "S14"),
  ]},
]

rows_fin = [
 ("Q1 FY25", 11669.0, 3635.0), ("Q2 FY25", 10979.0, 3105.0), ("Q3 FY25", 10365.0, 2952.0), ("Q4 FY25", 11270.0, 2971.0),
 ("Q1 FY26", 12252.0, 3547.0), ("Q2 FY26", 10599.0, 2232.0), ("Q3 FY26", 9947.0, 2462.0), ("Q4 FY26", 10322.0, 1173.0)]
figures = [
 {"type": "agreements_timeline", "title": "Data center agreements and acquisitions, December 2025 to October 2026",
  "caption": "Each row starts in the month it was announced or closed. Values are as disclosed; the Amazon figure is the ceiling on payments to which warrant vesting is tied, not an order. Meta's agreement carries no disclosed value.",
  "cites": ["S6", "S7", "S8", "S15", "S16"],
  "rows": [
   {"who": "Alphawave IP Group acquisition closed", "date": "2025-12", "value": "$2.3 billion accounting purchase price", "note": "Mostly stock; goodwill of $2,136 million allocated to Data Center", "start": None, "end": None, "kind": "capex"},
   {"who": "Meta data center CPU agreement", "date": "2026-06", "value": "Multi-year, multi-generation; value not disclosed", "note": "Dragonfly C1000 for Meta's next-generation server fleet; commercial availability expected in 2028", "start": "2026-06", "end": None, "kind": "contract"},
   {"who": "Modular acquisition closed", "date": "2026-07", "value": "18 million shares", "note": "Up to 19.2 million shares agreed in June; net assets acquired $2,615 million", "start": None, "end": None, "kind": "capex"},
   {"who": "Amazon warrant and server chip collaboration", "date": "2026-09", "value": "Up to $60 billion of payments (ceiling)", "note": "25,000,000 shares at $161.26; 3,750,000 vested on issuance", "start": "2026-09-03", "end": "2036-09-03", "kind": "contract"},
   {"who": "AWS custom accelerators begin shipping", "date": "2026-10", "value": "In production; value not disclosed", "note": "Optical connectivity for Amazon ramping in November", "start": "2026-10", "end": None, "kind": "contract"},
  ]},
 {"type": "financials", "title": "Qualcomm revenue and earnings before taxes, by quarter",
  "caption": "$ millions, GAAP, as reported in each quarter's results release; fiscal years end in late September. Earnings before taxes replaces net income because $5.7 billion of tax items distort net income in the fourth quarter of fiscal 2025 and the second of fiscal 2026.",
  "labels": {"series": {"sales": "Revenue", "net_income": "Earnings before taxes"}, "margin": "EBT margin"},
  "cites": ["S1", "S2", "S3", "S4", "S5"],
  "rows": [{"period": p, "sales": s, "net_income": n} for p, s, n in rows_fin]},
 {"type": "unit_economics_bridge", "title": "From margin to capital: the Qualcomm unit economics bridge",
  "caption": "Left: QCT EBT margin in fiscal 2025, the decremental margin on the fiscal 2026 revenue decline, and the fiscal 2026 margin. Centre: fiscal 2026 capital expenditures against operating cash flow. Right: the nonreportable segments' fiscal 2026 actual, then Data Center scenarios (estimates).",
  "method": "Segment revenue and EBT from the fiscal 2026 results release and annual report; capital expenditures and operating cash flow from the cash flow statement. Scenarios hold the fiscal 2026 nonreportable cost base ($1,083 million) as fixed cost and apply QCT's fiscal 2026 cost of revenues to sales ratio to new Data Center revenue.",
  "labels": {"funding": "Operating cash flow", "series": {"sales": "Revenue", "net_income": "Earnings before taxes"}, "margin": "EBT margin"},
  "cites": ["S1", "S6", "S15"],
  "rows": [
   {"panel": "margin", "label": "QCT fiscal 2025", "value": "30%", "kind": "reported"},
   {"panel": "margin", "label": "QCT decremental, fiscal 2026", "value": "135.4%", "kind": "derived"},
   {"panel": "margin", "label": "QCT fiscal 2026", "value": "27%", "kind": "reported"},
   {"panel": "capital", "role": "capex", "label": "Capital expenditures, fiscal 2026", "value": "$2,494 million", "kind": "reported"},
   {"panel": "capital", "role": "funding", "label": "Net cash from operating activities, fiscal 2026", "value": "$11,145 million", "kind": "reported"},
   {"panel": "absorption", "label": "Nonreportable segments, fiscal 2026 actual", "sales": "$476 million", "net_income": "-$607 million", "margin": "-127.5%", "kind": "reported"},
  ]},
 {"type": "where_they_play", "title": "Where Qualcomm plays on a data center campus",
  "caption": "Qualcomm sells silicon, systems and software into the rack and the network; it owns no halls, power plant or fabs. Modular's software runs across the compute layers and is not drawn.",
  "cites": ["S6", "S8", "S15"],
  "rows": [
   {"area": "compute", "role": "plays", "label": "Dragonfly AI200, AI250 and AI300 accelerators; custom silicon", "note": "AWS accelerators shipping since October; AI250 with HBC Gen 1 sampling expected mid-2027, AI300 in 2028"},
   {"area": "rack_row", "role": "plays", "label": "Dragonfly C1000 server CPU", "note": "250+ cores; Meta multi-generation agreement; commercial availability expected in 2028"},
   {"area": "indoor_trunks", "role": "plays", "label": "Optical connectivity inside the hall", "note": "Shipping to Amazon; 800G and 1.6T optical, AOC and AEC links"},
   {"area": "campus_backbone", "role": "plays", "label": "Campus-reach optics", "note": "Deployments up to 20 km"},
   {"area": "cooling", "role": "adjacent", "label": "Air and liquid cooled racks", "note": "AI300 racks are air- and direct-liquid-cooled; C1000 supports both in OCP racks"},
   {"area": "building_shell", "role": "adjacent", "label": "No owned capacity", "note": "Fabless; wafers, packaging and memory are bought from suppliers"},
  ]},
 {"type": "profit_pool", "title": "Where the profit sits, and what the inference shift changes",
  "caption": "Fiscal 2026 unless stated, USD. In this briefing the passive layer is handset and edge chips plus licensing, active/system is data center CPUs and connectivity, and compute is AI accelerators and custom silicon. Company targets are labelled as such.",
  "method": "Segment figures from Qualcomm's fiscal 2026 release and annual report; NVIDIA's Data Center revenue is its quarter to October 25, 2026; targets from Qualcomm's November 2026 results call as reported by Converge Digest.",
  "labels": {"layers": {"passive": "Handset and edge chips plus licensing", "active_system": "Data center CPUs and connectivity", "compute": "AI accelerators and custom silicon"}, "shift": "AI inference shift"},
  "cites": ["S1", "S6", "S9", "S15"],
  "rows": [
   {"layer": "passive", "item": "QCT Handsets revenue", "value": "$24,072 million", "unit": "USD", "kind": "reported", "cpo_effect": "Fell 13% in fiscal 2026; data center inference does not lift handset demand"},
   {"layer": "passive", "item": "QTL licensing EBT", "value": "$4,022 million", "unit": "USD", "kind": "reported", "cpo_effect": "72% margin; licensing is untouched by the data center shift"},
   {"layer": "passive", "item": "QCT Automotive plus IoT revenue", "value": "$13,136 million", "unit": "USD", "kind": "derived", "cpo_effect": ""},
   {"layer": "active_system", "item": "Nonreportable segments revenue (Data Center, government, Modular)", "value": "$476 million", "unit": "USD", "kind": "reported", "cpo_effect": "Pre-tax loss of $607 million: Qualcomm is investing ahead of the revenue"},
   {"layer": "compute", "item": "Data Center revenue target, fiscal 2027", "value": "$5 billion (company target, est.)", "unit": "USD", "kind": "company_estimate", "cpo_effect": "Includes custom silicon, which dilutes gross margin"},
   {"layer": "compute", "item": "Data Center revenue target, fiscal 2029", "value": "$15 billion+ (company target, est.)", "unit": "USD", "kind": "company_estimate", "cpo_effect": ""},
   {"layer": "compute", "item": "NVIDIA Data Center revenue, one quarter", "value": "$107.6 billion", "unit": "USD", "kind": "reported", "cpo_effect": "The incumbent's quarterly sales are about 21.5 times Qualcomm's annual target"},
   {"layer": "compute", "item": "Qualcomm profit per accelerator or rack", "value": "No source gives it", "unit": "USD", "kind": "unsized", "cpo_effect": ""},
  ]},
 {"type": "peers", "title": "Peers by layer",
  "caption": "Latest reported quarter, year-over-year revenue growth in USD, except Qualcomm's nonreportable segments, which are its fiscal year. Layers: passive here means handset and PC client silicon and licensing; active/system means data center silicon. Fiscal periods and segment definitions differ, so the comparison is not like for like.",
  "method": "Reported growth from each company's results release; Qualcomm's nonreportable growth is derived from its annual report. NVIDIA's quarter ended October 25, 2026, Marvell's October 31, 2026, AMD's and Intel's in September 2026 and Broadcom's August 2, 2026.",
  "labels": {"layers": {"passive": "Handset, client and licensing", "active_system": "Data center silicon"}},
  "cites": ["S1", "S6", "S9", "S10", "S11", "S12", "S13"],
  "rows": [
   {"company": "Qualcomm", "segment": "QCT", "layer": "passive", "currency": "USD", "growth": -8.0, "growth_basis": "reported", "revenue": "$9,015 million", "note": "Fourth fiscal quarter; handsets down 26%"},
   {"company": "Qualcomm", "segment": "QTL", "layer": "passive", "currency": "USD", "growth": -7.0, "growth_basis": "reported", "revenue": "$1,304 million", "note": "Fourth fiscal quarter"},
   {"company": "Intel", "segment": "Client Computing and Physical AI", "layer": "passive", "currency": "USD", "growth": -5.0, "growth_basis": "reported", "revenue": "$8,097 million", "note": "Third quarter 2026"},
   {"company": "Qualcomm", "segment": "Nonreportable segments", "layer": "active_system", "currency": "USD", "growth": 147.9, "growth_basis": "reported", "revenue": "$476 million", "note": "Fiscal year; includes government and Modular; derived"},
   {"company": "NVIDIA", "segment": "Data Center", "layer": "active_system", "currency": "USD", "growth": 110.0, "growth_basis": "reported", "revenue": "$107.6 billion", "note": "Third fiscal quarter"},
   {"company": "AMD", "segment": "Data Center", "layer": "active_system", "currency": "USD", "growth": 97.0, "growth_basis": "reported", "revenue": "$8.5 billion", "note": "Third quarter 2026"},
   {"company": "Broadcom", "segment": "AI semiconductors", "layer": "active_system", "currency": "USD", "growth": 221.0, "growth_basis": "reported", "revenue": "$16.7 billion", "note": "Third fiscal quarter"},
   {"company": "Marvell", "segment": "Data center", "layer": "active_system", "currency": "USD", "growth": 75.0, "growth_basis": "reported", "revenue": "$2,650.4 million", "note": "Third fiscal quarter"},
   {"company": "Intel", "segment": "Data Center and AI", "layer": "active_system", "currency": "USD", "growth": 78.0, "growth_basis": "reported", "revenue": "$7,318 million", "note": "Third quarter 2026"},
  ]},
 {"type": "signal_velocity", "title": "Signal velocity, weighted",
  "caption": "Tier-weighted operating signal against tier-weighted market commentary, per month, January to November 2026; raw distinct-headline counts and the unclassed remainder in the data table. December is excluded because the window holds only its first days.",
  "method": "Each distinct headline is weighted by source tier: issuer or partner release, SEC filing or newswire 1.0, named trade or business publisher 0.6, social, aggregator or stock-commentary site 0.25. Each is classed by theme from its headline: operating (contracts, capacity, products, results), market commentary (share price, ratings, analysts) or other.",
  "cites": ["S14"],
  "rows": []},
]
ev_names = {"2026-06": "Investor Day: Dragonfly roadmap and Meta CPU agreement", "2026-09": "Amazon warrant", "2026-11": "Fourth-quarter results"}
for r in V:
    row = {"month": r["month"], "raw": r["raw"], "weighted": r["weighted"], "by_theme": {"operating": r["operating"], "market": r["market"], "other": r["other"]}}
    if r["month"] in ev_names: row["event"] = ev_names[r["month"]]
    figures[-1]["rows"].append(row)

take = {
 "position": "We think Qualcomm is a credible but unproven entrant to AI inference: treat its data center business as an option funded by handsets and licensing, worth engaging as a second source for server CPUs and inference silicon, but do not underwrite the fiscal 2027 target as delivered revenue until quarterly Data Center sales are reported.",
 "basis": "Fiscal 2026 nonreportable revenue of $476 million with a pre-tax loss of $607 million; handsets at 64.7% of QCT revenue; Amazon warrant vesting tied to up to $60 billion of payments, 15% vested; a Meta CPU agreement for a product due in 2028; a $5 billion fiscal 2027 Data Center target. This is market intelligence, not investment advice.",
 "confidence": "moderate",
 "personas": [
  {"persona": "hyperscale_procurement", "implication": "Qualcomm is courting buyers who want an inference and CPU second source to the GPU incumbents: Amazon already takes its custom accelerators and optics, and Meta has signed for the C1000 CPU. Expect pricing tied to volume, as the warrant structure shows, but sample AI250 in mid-2027 before committing racks, because High Bandwidth Compute is unproven at scale.", "cites": ["S7", "S8", "S15"]},
  {"persona": "institutional_investors", "implication": "The data center story is priced on targets: more than $650 million of Data Center revenue expected in the first quarter of fiscal 2027 and $5 billion for the year, against $476 million of nonreportable revenue in fiscal 2026 that lost $607 million before tax. Handset revenue fell 13%, and Data Center takes 3 points off the quarter's QCT margin guidance.", "cites": ["S1", "S6", "S15"]},
  {"persona": "competing_vendors", "implication": "NVIDIA, AMD and Broadcom are growing data center sales at 97% to 221% from bases many times Qualcomm's; its wedge is performance per watt, near-memory bandwidth and connectivity bundled with custom silicon. Merchant CPU and optics vendors should expect Qualcomm to bundle Alphawave connectivity and Modular software into hyperscaler deals and to price for share.", "cites": ["S6", "S8", "S9", "S10", "S12"]},
 ]}

unit_economics = {
 "metrics": [
  {"key": "incremental_margin", "label": "Nonreportable segments (Data Center, government, Modular) incremental pre-tax margin, fiscal 2026 against 2025", "value": "-200%", "kind": "derived", "formula": "(607 - 39) / (476 - 192), a widening loss on rising revenue", "cites": ["S6"]},
  {"key": "incremental_margin", "label": "QCT decremental EBT margin, fiscal 2026 against 2025", "value": "135.4%", "kind": "derived", "formula": "(11,670 - 10,101) / (38,367 - 37,208)", "cites": ["S1"]},
  {"key": "incremental_margin", "label": "QCT decremental EBT margin, fourth quarter of fiscal 2026 against 2025", "value": "93.5%", "kind": "derived", "formula": "(2,896 - 2,142) / (9,821 - 9,015)", "cites": ["S1"]},
  {"key": "capex_to_sales", "label": "Capital expenditures to revenue, fiscal 2026", "value": "5.78%", "kind": "derived", "formula": "2,494 / 43,120; 2.69% in fiscal 2025", "cites": ["S1"]},
  {"key": "other", "label": "Capital expenditures to operating cash flow, fiscal 2026", "value": "22.4%", "kind": "derived", "formula": "2,494 / 11,145", "cites": ["S1"]},
  {"key": "incremental_roic", "label": "Incremental pre-tax return on net assets acquired with Alphawave and Modular, fiscal 2026", "value": "~-11.6%", "kind": "estimate", "formula": "change in nonreportable EBT, -(607 - 39), over net assets acquired, 2,274 + 2,615; same fiscal year, before tax, Modular owned for two months", "cites": ["S6"]},
  {"key": "customer_funding", "label": "Amazon warrant grant-date fair value, recorded as a reduction of revenue as purchases are recognized", "value": "$1.8 billion", "kind": "reported", "formula": "", "cites": ["S6"]},
  {"key": "customer_funding", "label": "Warrant value as a share of the maximum payments tied to vesting", "value": "3.0%", "kind": "derived", "formula": "1.8 / 60", "cites": ["S6", "S7"]},
  {"key": "other", "label": "Break-even annual Data Center revenue on this briefing's cost model", "value": "$1,749 million (est.)", "kind": "estimate", "formula": "fixed cost (476 + 607 - 476 x 19,460 / 37,208) over contribution ratio (1 - 19,460 / 37,208)", "cites": ["S6"]},
  {"key": "other", "label": "QCT gross margin after cost of revenues, fiscal 2026", "value": "47.7%", "kind": "derived", "formula": "(37,208 - 19,460) / 37,208; 49.7% in fiscal 2025", "cites": ["S6"]},
 ],
 "absorption": [
  {"scenario": "Data Center at the first-quarter fiscal 2027 expectation, held flat for four quarters", "sales": "$2,600 million", "net_income": "$406.1 million", "margin": "15.6% (est.)", "kind": "estimate"},
  {"scenario": "Data Center reaches the fiscal 2027 target", "sales": "$5 billion", "net_income": "$1,550.9 million", "margin": "31.0% (est.)", "kind": "estimate"},
  {"scenario": "Target reached, but fixed costs double on the way", "sales": "$5 billion", "net_income": "$716.8 million", "margin": "14.3% (est.)", "kind": "estimate"},
 ],
 "verdict": "On Qualcomm's own figures the data center business destroys value today: the nonreportable segments lost $607 million on $476 million of revenue, their loss widened by 200% of the added revenue, and $4,889 million of acquired net assets have yet to earn a return. The case rests on the ramp, and on this briefing's cost model the business breaks even near $1,749 million a year (estimate). No cost of capital appears in the sources, so this briefing makes no accretion claim. The proof would be reported Data Center revenue running above $650 million a quarter while QCT holds its margin guidance.",
 "cites": ["S1", "S6", "S15"]}

change_view = [
 {"title": "Amazon buys toward the ceiling", "text": "If Amazon's purchases climb toward the $60 billion tied to its warrant, Data Center revenue could pass the $5 billion target in fiscal 2027. On this briefing's cost model the business breaks even near $1,749 million of annual revenue (estimate), so a target-level year would earn about 31.0% before tax (estimate), and the bear case on the data center bet would weaken."},
 {"title": "Custom silicon margins disappoint", "text": "Custom silicon dilutes gross margin, and Qualcomm is spending ahead of revenue. If reaching $5 billion takes double the fixed cost base, pre-tax margin falls to about 14.3% (estimate), and the 30% long-term QCT EBT margin target moves further from the 20% to 22% guided for the first quarter of fiscal 2027."},
 {"title": "Handsets fall faster than data center grows", "text": "Handset revenue fell 26% in the fourth quarter of fiscal 2026. If it fell another 13% in fiscal 2027, about $3.1 billion of revenue would go (estimate: 13% of $24,072 million), more than half the Data Center target, and the non-handset inflection would not lift total revenue."},
]

watch = [
 {"when": "Early February 2027, first-quarter fiscal 2027 results", "date": "2027-02-03", "estimated": True, "trigger": "Whether Data Center revenue, now reported inside QCT, exceeds the $650 million Qualcomm expects and QCT EBT margin lands within the 20% to 22% guided range.", "cites": ["S15"]},
 {"when": "Mid-2027, AI250 and HBC Gen 1 sampling", "date": "2027-06-30", "estimated": True, "trigger": "Commercial sampling of AI250 with High Bandwidth Compute Gen 1, the first test of the 18x memory-bandwidth claim over AI200.", "cites": ["S8"]},
 {"when": "Early November 2027, fiscal 2027 results", "date": "2027-11-03", "estimated": True, "trigger": "Whether full-year Data Center revenue reaches the $5 billion target and exits at the $7 billion annualized run-rate, and how many Amazon warrant shares have vested.", "cites": ["S1", "S15"]},
 {"when": "2028, C1000 availability and AI300 sampling", "date": "2028-06-30", "estimated": True, "trigger": "Commercial availability of the Dragonfly C1000 CPU for Meta's server fleet and commercial sampling of the AI300 accelerator.", "cites": ["S8"]},
]

E = "https://www.sec.gov/Archives/edgar/data/804328/"
sources = [
 {"id": "S1", "title": "Qualcomm fourth quarter and fiscal 2026 results release (Form 8-K exhibit 99.1)", "url": E + "000080432826000127/qcom092726erex991.htm", "date": "2026-11-04", "tier": "VRF", "used_for": "Fiscal 2026 and fourth-quarter results, segment data, QCT revenue streams, guidance, balance sheet and cash flows"},
 {"id": "S2", "title": "Qualcomm third quarter fiscal 2026 results release (Form 8-K exhibit 99.1)", "url": E + "000080432826000085/qcom062826erex991.htm", "date": "2026-07-29", "tier": "VRF", "used_for": "Third-quarter revenue and earnings before taxes"},
 {"id": "S3", "title": "Qualcomm second quarter fiscal 2026 results release (Form 8-K exhibit 99.1)", "url": E + "000080432826000060/qcom032926erex991.htm", "date": "2026-04-29", "tier": "VRF", "used_for": "Second-quarter revenue, earnings before taxes and the valuation allowance release"},
 {"id": "S4", "title": "Qualcomm first quarter fiscal 2026 results release (Form 8-K exhibit 99.1)", "url": E + "000080432826000016/qcom122825erex991.htm", "date": "2026-02-04", "tier": "VRF", "used_for": "First-quarter revenue and earnings before taxes"},
 {"id": "S5", "title": "Qualcomm fourth quarter and fiscal 2025 results release (Form 8-K exhibit 99.1)", "url": E + "000080432825000084/qcom092825erex991.htm", "date": "2025-11-05", "tier": "VRF", "used_for": "Fourth-quarter fiscal 2025 results and the valuation allowance charge"},
 {"id": "S6", "title": "Qualcomm annual report for fiscal 2026 (Form 10-K)", "url": E + "000080432826000128/qcom-20260927.htm", "date": "2026-11-04", "tier": "VRF", "used_for": "Segment reconciliation, nonreportable segments, Data Center outlook, acquisitions, Amazon warrant accounting, revenue by country, costs"},
 {"id": "S7", "title": "Qualcomm current report on the Amazon warrant (Form 8-K)", "url": E + "000110465926105718/tm2623289d1_8k.htm", "date": "2026-09-08", "tier": "VRF", "used_for": "Warrant terms, vesting and the $60 billion payment ceiling"},
 {"id": "S8", "title": "Qualcomm unveils comprehensive data center roadmap (Qualcomm news release)", "url": "https://www.qualcomm.com/news/releases/2026/06/qualcomm-unveils-comprehensive-data-center-roadmap-for-the-agent", "date": "2026-06-24", "tier": "VRF", "used_for": "Dragonfly products, sampling dates, design claims, Meta agreement and ecosystem supporters"},
 {"id": "S9", "title": "NVIDIA third quarter fiscal 2027 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1045810/000104581026000088/q3fy27pr.htm", "date": "2026-11-17", "tier": "VRF", "used_for": "Peer: Data Center revenue and growth"},
 {"id": "S10", "title": "AMD third quarter 2026 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/2488/000000248826000188/q32026991.htm", "date": "2026-11-03", "tier": "VRF", "used_for": "Peer: Data Center segment revenue and growth"},
 {"id": "S11", "title": "Marvell third quarter fiscal 2027 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1835632/000110465926133339/tm2630963d1_ex99-1.htm", "date": "2026-12-01", "tier": "VRF", "used_for": "Peer: data center revenue and growth"},
 {"id": "S12", "title": "Broadcom third quarter fiscal 2026 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1730168/000173016826000076/avgo-08022026x8kxex99.htm", "date": "2026-09-02", "tier": "VRF", "used_for": "Peer: AI semiconductor revenue and growth"},
 {"id": "S13", "title": "Intel third-quarter 2026 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/50863/000005086326000188/q326earningsrelease.htm", "date": "2026-10-29", "tier": "VRF", "used_for": "Peer: client and data center group revenue and growth"},
 {"id": "S14", "title": "Faraday evidence pack for Qualcomm, weighted signal computation", "url": "faraday:evidence-pack/e7e827d8-c1ec-468f-b054-20a1aad955e2", "date": "2026-12-03", "tier": "VRF", "used_for": "Weighted signal velocity and headline counts"},
 {"id": "S15", "title": "Converge Digest: Qualcomm FQ4 FY26, data center $650M in fiscal 2027's first quarter", "url": "https://convergedigest.com/qualcomm-fq4-fy26-data-center-650m-fiscal-2027/", "date": "2026-11-05", "tier": "SRC", "used_for": "Data Center guidance and targets, design wins, Amazon production status, QCT margin guidance, call commentary"},
 {"id": "S16", "title": "Qualcomm current report on the Modular agreement (Form 8-K)", "url": E + "000110465926077071/tm2618522d1_8k.htm", "date": "2026-06-24", "tier": "VRF", "used_for": "Modular acquisition consideration"},
]

spec = {
 "company_uid": "cmp_322699d7a0d31ab3",
 "title": "Qualcomm: a handset chipmaker buying its way into AI inference",
 "subtitle": "Data Center revenue is still a rounding error beside handsets; the Amazon and Meta agreements make fiscal 2027 the test of whether announced deals become reported sales.",
 "punchline": punchline, "tier": "standard", "as_of": "2026-12-03", "byline": "Faraday Intelligence",
 "thesis": thesis, "logo": None, "tiles": tiles, "sections": sections, "figures": figures, "take": take,
 "unit_economics": unit_economics, "change_view": change_view, "watch": watch, "sources": sources,
 "derived": derived,
 "change_log": "v1, 2026-12-03: spec written from BL4 evidence pack e7e827d8-c1ec-468f-b054-20a1aad955e2 and SEC EDGAR primary documents fetched the same day.",
}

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
    for sid in ["S1", "S6", "S7", "S2", "S3", "S4", "S5", "S8", "S9", "S10", "S11", "S12", "S13", "S15", "S16"]:
        if n in src_keys[sid]:
            derived.append(D(val, m.group(1).replace(",", "") + (m.group(2) or ""), (m.group(1) + (m.group(2) or ""), sid)))
            have.add(val)
            break
json.dump(spec, open(f"{d}/spec.json", "w"), ensure_ascii=False, indent=1)
print("derived", len(derived))
