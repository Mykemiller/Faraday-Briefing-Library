import json, sys
d = sys.argv[1]  # docs/bl4/batches/ericsson
E = "https://www.sec.gov/Archives/edgar/data/717826/"
def P(text, cites): return {"text": text, "cites": cites}
def D(value, formula, inputs): return {"value": value, "formula": formula, "inputs": [{"value": v, "source": s} for v, s in inputs]}

sources = [
 ("S1", "Ericsson third quarter report 2026 (Form 6-K exhibit 99.1)", E + "000162828026065962/a2026q3forfiling.htm", "2026-10-15", "VRF", "Q3 2026 group, segment and market-area results; isolated quarters Q1 2025 to Q3 2026; cash flow, investments, working capital, capital employed; Q4 2026 outlook"),
 ("S2", "Ericsson second quarter report 2026 (Form 6-K exhibit 99.1)", E + "000162828026048088/a26q2report.htm", "2026-07-14", "VRF", "Q2 2026 results, component-cost actions, CEO change"),
 ("S3", "Ericsson first quarter report 2026 (Form 6-K)", E + "000119312526161693/d119138d6k.htm", "2026-04-17", "VRF", "Q1 2026 results, semiconductor input costs, restructuring, named operator agreements"),
 ("S4", "Ericsson fourth quarter and full-year report 2025 (Form 6-K)", E + "000119312526021153/d52056d6k.htm", "2026-01-23", "VRF", "Full-year 2025 results, Q4 2024 comparatives, dividend and buyback proposal"),
 ("S5", "Ericsson announces simplification of Group structure and changes to the Executive Team (Form 6-K exhibit 99.1)", E + "000162828026065959/ericssonannouncessimplific.htm", "2026-10-15", "VRF", "New Asia-Pacific market area and enterprise wireless reorganization"),
 ("S6", "Nokia interim report for Q3 2026 (Form 6-K)", "https://www.sec.gov/Archives/edgar/data/924613/000110465926117972/tm2628115d1_6k.htm", "2026-10-22", "VRF", "Peer: Mobile Infrastructure and Network Infrastructure sales and growth, AI & Cloud sales"),
 ("S7", "Cisco first quarter fiscal 2027 results release (Form 8-K exhibit 99.1)", "https://www.sec.gov/Archives/edgar/data/858877/000085887726000170/exhibit991pressrelease-q1f.htm", "2026-11-12", "VRF", "Peer: networking product revenue and growth"),
 ("S8", "Arista Networks third quarter 2026 results release (Form 8-K exhibit 99.1)", "https://www.sec.gov/Archives/edgar/data/1596532/000159653226000252/ex991q326-earningsrelease.htm", "2026-11-03", "VRF", "Peer: revenue and growth"),
 ("S9", "Ciena fiscal third-quarter 2026 results release (Form 8-K exhibit 99.1)", "https://www.sec.gov/Archives/edgar/data/936395/000162828026060245/ex9912026q3earningspressre.htm", "2026-09-03", "VRF", "Peer: revenue and growth"),
 ("S10", "Faraday evidence pack: Ericsson, distinct headlines per month, tier-weighted", "faraday:evidence-pack/1b822cb2-94cc-4240-a158-fc2abd3bcf94", "2026-12-05", "VRF", "Weighted signal velocity (counts only)"),
 ("S11", "Converge Digest: Dell'Oro says RAN posted its strongest growth in nearly five years in 3Q26", "https://convergedigest.com/delloro-ran-3q-2026-strongest-growth-five-years/", "2026-11-19", "SRC", "RAN market growth, supplier concentration, Ericsson share gain, 2027 outlook"),
 ("S12", "Converge Digest: Dell'Oro says higher server costs slow mobile core growth", "https://convergedigest.com/delloro-mobile-core-server-costs-q3-2026/", "2026-11-22", "SRC", "Mobile core spending, server costs, vendor share"),
 ("S13", "Converge Digest: Ericsson Q3 2026 revenue rises 6% as Networks business delivers", "https://convergedigest.com/ericsson-q3-2026-networks-sales-ai-automation/", "2026-10-15", "SRC", "Secondary read of the third-quarter results"),
 ("S14", "Converge Digest: Verizon and Ericsson report 8.9% throughput gain with AI-native RAN automation", "https://convergedigest.com/verizon-ericsson-ai-native-ran-automation/", "2026-11-04", "SRC", "Verizon nationwide controller rollout and rApp results"),
 ("S15", "Converge Digest: BT and Ericsson boost EE's London 5G speeds by 26%", "https://convergedigest.com/bt-ericsson-ee-london-5g-ai-link-adaptation/", "2026-11-29", "SRC", "AI-native link adaptation enabled on installed hardware"),
 ("S16", "Converge Digest: Ericsson joins SK Telecom-led Hyper-AI RAN project", "https://convergedigest.com/ericsson-sk-telecom-hyper-ai-network-ai-ran/", "2026-08-10", "SRC", "Korean AI-RAN pilot role"),
 ("S17", "Light Reading: Ericsson was wrong about 5G traffic and AI is making things worse", "https://www.lightreading.com/5g/ericsson-was-wrong-about-5g-traffic-and-ai-is-making-things-worse", "2026-12-02", "SRC", "Argument that AI-driven efficiency and slow traffic growth threaten equipment demand"),
]
sources = [dict(zip(["id", "title", "url", "date", "tier", "used_for"], s)) for s in sources]

capex_terms = "846 + 637 + 620 + 849 + 291 + 384 + 378 + 352"
capex_in = [("846", "S1"), ("637", "S1"), ("620", "S1"), ("849", "S1"), ("291", "S1"), ("384", "S1"), ("378", "S1"), ("352", "S1")]
derived = [
 D("SEK 8,219 m.", "15819 - 7600", [("15,819", "S1"), ("7.6", "S1")]),
 D("SEK 1,902 m.", "10121 - (15819 - 7600)", [("10,121", "S1"), ("15,819", "S1"), ("7.6", "S1")]),
 D("SEK 3,272 m.", "38696 - 35424", [("38,696", "S1"), ("35,424", "S1")]),
 D("SEK 1,776 m.", "8951 - 7175", [("8,951", "S1"), ("7,175", "S1")]),
 D("54.3%", "(8951 - 7175) / (38696 - 35424)", [("8,951", "S1"), ("7,175", "S1"), ("38,696", "S1"), ("35,424", "S1")]),
 D("SEK 1,303 m.", "28351 - 27048", [("28,351", "S1"), ("27,048", "S1")]),
 D("SEK 3,239 m.", "59478 - 56239", [("59,478", "S1"), ("56,239", "S1")]),
 D("40.2%", "(28351 - 27048) / (59478 - 56239)", [("28,351", "S1"), ("27,048", "S1"), ("59,478", "S1"), ("56,239", "S1")]),
 D("SEK 4,357 m.", capex_terms, capex_in),
 D("1.9%", "(" + capex_terms + ") / 230785", capex_in + [("230,785", "S1")]),
 D("SEK 48,908 m.", "11841 + 10480 + 13489 + 13098", [("11,841", "S1"), ("10,480", "S1"), ("13,489", "S1"), ("13,098", "S1")]),
 D("21.2%", "(11841 + 10480 + 13489 + 13098) / 230785", [("11,841", "S1"), ("10,480", "S1"), ("13,489", "S1"), ("13,098", "S1"), ("230,785", "S1")]),
 D("SEK 2,482 m.", "(12698 + 5556 + 6878 + 10121) - (10200 + 30171 - 7600)", [("12,698", "S1"), ("5,556", "S1"), ("6,878", "S1"), ("10,121", "S1"), ("10.2", "S4"), ("30,171", "S1"), ("7.6", "S1")]),
 D("SEK 8,583 m.", "165735 - 157152", [("165,735", "S1"), ("157,152", "S1")]),
 D("28.9%", "((12698 + 5556 + 6878 + 10121) - (10200 + 30171 - 7600)) / (165735 - 157152)", [("12,698", "S1"), ("5,556", "S1"), ("6,878", "S1"), ("10,121", "S1"), ("10.2", "S4"), ("30,171", "S1"), ("7.6", "S1"), ("165,735", "S1"), ("157,152", "S1")]),
 D("9.3x", "40548 / (" + capex_terms + ")", [("40,548", "S1")] + capex_in),
 D("SEK 32,311 m.", "6469 + 1932 + 7403 + 16507", [("6,469", "S1"), ("1,932", "S1"), ("7,403", "S1"), ("16,507", "S1")]),
 D("51%", "(35404 - 23451) / 23451", [("35,404", "S1"), ("23,451", "S1")]),
 D("93.1%", "10438 / 11207", [("10,438", "S1"), ("11,207", "S1")]),
 D("SEK 9,526 m.", "10121 - 0.01 * 59478", [("10,121", "S1"), ("59,478", "S1")]),
 D("16.0%", "(10121 - 0.01 * 59478) / 59478", [("10,121", "S1"), ("59,478", "S1")]),
 D("SEK 8,931 m.", "10121 - 0.02 * 59478", [("10,121", "S1"), ("59,478", "S1")]),
 D("15.0%", "(10121 - 0.02 * 59478) / 59478", [("10,121", "S1"), ("59,478", "S1")]),
 D("SEK 53,530 m.", "59478 * 0.9", [("59,478", "S1")]),
 D("SEK 7,284 m.", "10121 - 0.477 * 59478 * 0.1", [("10,121", "S1"), ("47.7", "S1"), ("59,478", "S1")]),
 D("13.6%", "(10121 - 0.477 * 59478 * 0.1) / (59478 * 0.9)", [("10,121", "S1"), ("47.7", "S1"), ("59,478", "S1")]),
 D("SEK 595 m.", "0.01 * 59478", [("59,478", "S1")]),
 D("EUR 2,158 million", "2158", [("2 158", "S6")]),
 D("EUR 2,902 million", "2902", [("2 902", "S6")]),
 D("$11,132 million", "11132", [("11,132", "S7")]),
 D("70.3%", "200.25 / 285.05", [("200.25", "S10"), ("285.05", "S10")]),
 D("3.9%", "11.20 / 285.05", [("11.20", "S10"), ("285.05", "S10")]),
]

tiles = [
 {"value": "SEK 38.7 b.", "label": "Networks sales, third quarter of 2026, up 9% year over year and 9% organically", "cites": ["S1"]},
 {"value": "47.7%", "label": "Adjusted gross margin, third quarter of 2026, against 48.1% a year earlier", "cites": ["S1"]},
 {"value": "51%", "label": "Rise in inventories in nine months, to SEK 35,404 m. at the end of September 2026", "cites": ["S1"]},
 {"value": "1.9%", "label": "Plant and capitalized development spending as a share of net sales, last four quarters", "cites": ["S1"]},
]

sections = [
 {"heading": "The order book: operators modernizing, not data centers buying",
  "kicker": "Ericsson's demand comes from mobile operators upgrading radio and core networks; none of its segment reporting shows a data-center customer line.",
  "paragraphs": [
   P("Third-quarter 2026 sales were SEK 59.5 b., up 6% reported and 7% organically. Networks, the radio business, rose 9% to SEK 38.7 b. The growth came from the timing of project deliveries in Japan and India and from network modernization and expansion in the Middle East: South East Asia, Oceania and India grew 25% organically and North East Asia 22%, while Europe, Middle East and Africa grew 4% and the Americas fell 1%. Inside Networks, product sales rose 17% to SEK 30,956 m. while services fell 13%.", ["S1"]),
   P("The named wins are operator contracts. In the third quarter Ericsson announced a multi-year 5G expansion agreement with stc in Saudi Arabia, began rolling out a next-generation 5G Core with VodafoneThree in the UK, was selected by NTT DOCOMO for its next-generation RAN Compute platform and won the first stage of Queensland's rail communications network. In the first quarter it extended its role as Virgin Media O2's primary RAN partner for five years and signed multi-year agreements with SoftBank and Far EasTone. Ericsson disclosed no contract values, so none of these can be sized, and none is described as a minimum purchase commitment.", ["S1", "S3"]),
   P("North America is the soft spot. Networks sales there fell in the first quarter because operators had accelerated purchases a year earlier, partly on tariff uncertainty, and because spending was reallocated after operator consolidation. The USA accounted for 39% of sales in the first nine months of 2026, against 43% a year earlier. In the third quarter the Americas were down 1% organically, as slight growth in North America was offset by Latin America.", ["S1", "S3"]),
   P("The wider market is stabilizing rather than growing. Dell'Oro estimates that worldwide RAN revenue rose at a mid-single-digit rate in the third quarter of 2026, the strongest growth in nearly five years, and that the top five suppliers took 97% of revenue. It estimates that Ericsson's RAN revenue share rose about one percentage point in the first three quarters against 2025 while Samsung's fell, but it still projects a broadly flat market in 2027, with a low-single-digit decline.", ["S11"]),
  ]},
 {"heading": "The numbers",
  "kicker": "Reported sales have shrunk with currency and a divestment, but underlying growth and margins held; every comparison with the third quarter of 2025 carries a one-off gain.",
  "paragraphs": [
   P("Quarterly sales over the last seven quarters ranged from SEK 49,332 m. in the first quarter of 2026 to SEK 69,285 m. in the seasonally strong fourth quarter of 2025. Full-year 2025 sales were SEK 236.7 b., down 5% reported but up 2% organically, after a currency hit of SEK 13.9 b. In the first nine months of 2026 sales fell 4% to SEK 161.5 b., including a currency hit of SEK 9.6 b., while organic sales rose 4%.", ["S1", "S4"]),
   P("Profit comparisons need care. Third-quarter adjusted EBITA was SEK 10.1 b., a 17.0% margin, against SEK 15.8 b. and 28.1% a year earlier, but the prior-year figure contains a SEK 7.6 b. capital gain on the sale of iconectiv. Excluding it, adjusted EBITA rose from SEK 8,219 m. to SEK 10,121 m. Group adjusted gross margin slipped to 47.7% from 48.1%, while Networks' adjusted gross margin was 50.3% and its adjusted EBITA margin rose to 23.1% from 20.3%, helped by retroactive licensing revenue.", ["S1"]),
   P("Restructuring is heavy. Charges reached SEK 5.3 b. in the first nine months, against SEK 1.2 b. a year earlier, driven in the first quarter by headcount reduction plans in Sweden. Employees fell to 85,417 at the end of September from 89,898 a year earlier. Net income for the nine months was SEK 10.8 b., against SEK 20.1 b.", ["S1", "S3"]),
   P("Cash is the strength. Free cash flow before M&A was SEK 11.2 b. in the first nine months, net cash stood at SEK 60.7 b. at the end of September, and Ericsson had bought back SEK 8.1 b. of shares this year under a programme of up to SEK 15 b., while paying a dividend of SEK 3.00 per share for 2025. Annualized recurring licensing revenue is about SEK 13.5 b.", ["S1", "S3"]),
  ]},
 {"heading": "Unit economics: light on plant, now heavy on inventory",
  "kicker": "Extra Networks sales turned into profit at more than half their value in the third quarter; the strain sits in working capital and component prices, not in plant.",
  "paragraphs": [
   P("Ericsson needs little plant. Investment in property, plant and equipment plus capitalized development came to SEK 4,357 m. over the last four quarters, 1.9% of sales of SEK 230,785 m. The real fixed cost is research: R&D expenses were SEK 48,908 m. over the same quarters, 21.2% of sales. That makes the business one of high operating leverage. When Networks sales rose by SEK 3,272 m. year over year in the third quarter, its adjusted EBITA rose by SEK 1,776 m., an incremental margin of 54.3%.", ["S1"]),
   P("The group picture is less generous. Group adjusted gross income rose by SEK 1,303 m. on SEK 3,239 m. of extra sales, an incremental gross margin of 40.2%, below the 47.7% average, because the sale of iconectiv removed high-margin Enterprise revenue and component costs rose.", ["S1"]),
   P("Working capital is where the AI build shows up. Inventories rose from SEK 23,451 m. at the end of 2025 to SEK 35,404 m. at the end of September 2026, up 51%, and absorbed SEK 10,438 m. of cash in nine months, 93.1% of the SEK 11,207 m. of free cash flow before M&A. Ericsson attributes the third-quarter increase to the timing of project deliveries and higher component prices; in April it said input costs, especially semiconductors, were rising, \"caused in part by AI demand\". Inventory turnover lengthened to 87 days from 79 at the end of 2025.", ["S1", "S3"]),
   P("Customers still fund much of the balance sheet. Contract liabilities, which arise when customers pay ahead of delivery, stood at SEK 40,548 m. at the end of September, 9.3x the last four quarters' plant and development spending, although they fell by SEK 5,399 m. in the third quarter. Over the last four quarters operating cash flow was SEK 32,311 m.", ["S1"]),
   P("Returns are high because so little capital is needed. On our estimate, adjusted EBITA over the last four quarters, set against the prior four quarters excluding the iconectiv gain, rose by SEK 2,482 m., while average capital employed rose by SEK 8,583 m.: a pre-tax incremental return of about 28.9%. Ericsson's own return on capital employed was 16.5% for the period to the third quarter, down from 22.5% a year earlier, when the gain flattered it.", ["S1", "S4"]),
  ]},
 {"heading": "Capacity and the value chain: where Ericsson plays",
  "kicker": "Ericsson sells the mobile network between the handset and the operator's core; the data-center interconnect and AI fabrics lifting its networking peers are not in its segment reporting.",
  "paragraphs": [
   P("Ericsson reports four segments: Networks (radio products and services, SEK 38.7 b. in the third quarter), Cloud Software and Services (SEK 15.8 b.), Enterprise (SEK 4.6 b., a communications platform for CPaaS and network APIs plus enterprise wireless) and Other. From the start of next year it will move its neutral-host and private 5G products into Business Area Networks and combine its two Asian market areas into one Asia-Pacific unit.", ["S1", "S5"]),
   P("Its AI exposure is mostly inside the network. Ericsson builds AI into radios, baseband compute and automation software and sells it as features on hardware operators already own. BT enabled an AI-native link-adaptation scheduler remotely on existing Ericsson RAN Compute across London, with no hardware changes or site visits, and reported a 26% increase in average download throughput and more than 13% better spectral efficiency. Verizon plans a nationwide rollout of the Ericsson Intelligent Controller, and one of Ericsson's rApps delivered gains of up to 8.9% in downlink throughput in its network.", ["S14", "S15"]),
   P("That product cuts both ways. Efficiency sold as software is good for margin, but it also lets operators carry more traffic on the spectrum and sites they already have. Light Reading put the risk plainly: \"If AI's main impact on telecom is to make networks more spectrally efficient while traffic growth is slowing, parts of the industry have a big problem.\" AI is also raising the price of the servers that run mobile cores: Dell'Oro says higher server costs are causing operators to delay projects and keep 4G cores in service longer, even as Huawei, Ericsson and Nokia gained six percentage points of combined share.", ["S12", "S17"]),
  ]},
 {"heading": "The wallet: where Ericsson's revenue sits",
  "kicker": "",
  "paragraphs": [
   P("Ericsson's third-quarter sales show where its money comes from: Networks products SEK 30,956 m., Networks services SEK 7,740 m., Cloud Software and Services SEK 15,829 m., of which services SEK 9,853 m., and Enterprise SEK 4,560 m. Licensing revenue of SEK 3,891 m. sits inside the two network segments. The layer that captures the AI data-center build, interconnect and switching, is empty: Ericsson does not report one, whereas Nokia's Network Infrastructure, which sells optical and IP networks to AI and cloud customers, grew 17% to EUR 2,158 million in the same quarter.", ["S1", "S6"]),
  ]},
 {"heading": "Against the peer set",
  "kicker": "",
  "paragraphs": [
   P("Grouped by layer, the split is stark. Among mobile network vendors, Ericsson's Networks grew 9% in the third quarter and Nokia's Mobile Infrastructure 5%, in a RAN market that Dell'Oro sees as broadly flat and where Ericsson gained about a point of share. In data-center, IP and optical networking, Nokia's Network Infrastructure grew 17%, Ciena 37%, Cisco's networking products 43% and Arista 58.5%. Nokia sells into both layers, and its sales to AI and cloud customers grew 123% at constant currency; Ericsson has no equivalent business line.", ["S1", "S6", "S7", "S8", "S9", "S11"]),
  ]},
 {"heading": "Market dynamics",
  "kicker": "Coverage of Ericsson climbed steeply through the year, almost all of it operating news about AI in the network rather than share-price commentary.",
  "paragraphs": [
   P("Faraday's evidence pack holds 476 distinct headlines on Ericsson from January to November 2026. Weighted by source tier, the monthly signal rose from 5.40 in January to 78.50 in November, with the steepest climb from July. Operating news accounted for 200.25 of the 285.05 weighted total, or 70.3%, and market commentary for only 11.20, or 3.9%. The coverage is about deployments, AI-RAN results and 6G trials, and it says little about how investors read the shift.", ["S10"]),
   P("Two corporate events framed the year. In June Ericsson named Per Narvinger chief executive as Börje Ekholm stepped down, and in October, alongside third-quarter results, it announced a simpler group structure and a leaner executive team. The November peak followed a run of operator AI announcements, from Verizon's nationwide controller rollout to BT's London scheduler.", ["S2", "S5", "S10", "S14", "S15"]),
  ]},
]

fin_rows = [
 ("Q1 2025", "SEK 55,025 m.", "SEK 6,933 m."), ("Q2 2025", "SEK 56,132 m.", "SEK 7,419 m."), ("Q3 2025", "SEK 56,239 m.", "SEK 15,819 m."),
 ("Q4 2025", "SEK 69,285 m.", "SEK 12,698 m."), ("Q1 2026", "SEK 49,332 m.", "SEK 5,556 m."), ("Q2 2026", "SEK 52,691 m.", "SEK 6,878 m."),
 ("Q3 2026", "SEK 59,478 m.", "SEK 10,121 m."),
]
vel = json.load(open(f"{d}/raw/velocity.json"))["rows"]
figures = [
 {"type": "agreements_timeline", "title": "Named operator agreements and AI network programmes, 2026",
  "caption": "Each row starts in the period Ericsson or its customer announced it. Ericsson discloses no contract values; no row is a minimum purchase commitment and no end date is shown because none is stated.",
  "cites": ["S1", "S3", "S14", "S15", "S16"],
  "rows": [
   {"who": "Virgin Media O2 (UK)", "date": "2026-Q1", "value": "Primary RAN partner, five-year extension; value not disclosed", "note": "Powers the majority of its nationwide mobile network", "start": None, "end": None, "kind": "contract"},
   {"who": "SoftBank (Japan)", "date": "2026-Q1", "value": "Multi-year next-generation core agreement; value not disclosed", "note": "Cloud Software and Services", "start": None, "end": None, "kind": "contract"},
   {"who": "Far EasTone (Taiwan)", "date": "2026-Q1", "value": "Multi-year RAN and core modernization; value not disclosed", "note": "AI-native, 5G Advanced and 6G-ready networks", "start": None, "end": None, "kind": "contract"},
   {"who": "SK Telecom consortium (Korea)", "date": "2026-08", "value": "Sole global network vendor in a national AI-RAN pilot", "note": "Phase two planned at a manufacturing plant", "start": None, "end": None, "kind": "program"},
   {"who": "stc (Saudi Arabia)", "date": "2026-Q3", "value": "Multi-year 5G expansion agreement; value not disclosed", "note": "Middle East modernization drove regional growth", "start": None, "end": None, "kind": "contract"},
   {"who": "NTT DOCOMO (Japan)", "date": "2026-Q3", "value": "Next-generation RAN Compute platform selected and deploying", "note": "For 5G Advanced and AI-driven network capabilities", "start": None, "end": None, "kind": "contract"},
   {"who": "Verizon (US)", "date": "2026-11", "value": "Nationwide Ericsson Intelligent Controller rollout planned", "note": "Platform for AI-native rApps; gains of up to 8.9% in downlink throughput in field use", "start": None, "end": None, "kind": "program"},
   {"who": "BT / EE (UK)", "date": "2026-11", "value": "AI-native link adaptation across London", "note": "26% higher average download throughput; no hardware change", "start": None, "end": None, "kind": "program"},
  ]},
 {"type": "financials", "title": "Ericsson net sales and adjusted EBITA by quarter",
  "caption": "SEK million, isolated quarters from the third quarter 2026 report. Adjusted EBITA excludes restructuring charges; the third quarter of 2025 includes a SEK 7.6 b. capital gain on the sale of iconectiv, and the fourth quarter is seasonally the largest.",
  "labels": {"series": {"sales": "Net sales", "net_income": "Adjusted EBITA"}, "margin": "adjusted EBITA margin"},
  "cites": ["S1"],
  "rows": [{"period": p, "sales": s, "net_income": n} for p, s, n in fin_rows]},
 {"type": "unit_economics_bridge", "title": "From margin to capital: the unit economics bridge",
  "caption": "Left: Networks adjusted EBITA margin on the base, on the increment and blended, third quarters. Centre: plant and capitalized development spending against operating cash flow, last four quarters. Right: group adjusted EBITA (in the net income column) under three scenarios (estimates).",
  "method": "Segment and group figures from the Q3 2026 report. Capital spending is investment in property, plant and equipment plus capitalized product development, Q4 2025 to Q3 2026; funding is cash flow from operating activities over the same quarters. Absorption cuts the adjusted gross margin by one or two points on Q3 2026 sales, or cuts sales 10% with the lost sales carrying the 47.7% adjusted gross margin, operating costs held in each case.",
  "labels": {"funding": "Operating cash flow", "series": {"sales": "Net sales", "net_income": "Adjusted EBITA"}, "margin": "adjusted EBITA margin", "capital_head": "Capital: plant and development vs operating cash", "absorption_head": "Absorption: adjusted EBITA if margin or sales slip"},
  "cites": ["S1"],
  "rows": [
   {"panel": "margin", "label": "Networks Q3 2025, base", "value": "20.3%", "kind": "reported"},
   {"panel": "margin", "label": "Year-over-year increment", "value": "54.3%", "kind": "derived"},
   {"panel": "margin", "label": "Networks Q3 2026, blended", "value": "23.1%", "kind": "reported"},
   {"panel": "capital", "role": "capex", "label": "Plant and capitalized development, last four quarters", "value": "SEK 4,357 m.", "kind": "derived"},
   {"panel": "capital", "role": "funding", "label": "Operating cash flow, last four quarters", "value": "SEK 32,311 m.", "kind": "derived"},
   {"panel": "absorption", "label": "Q3 2026, actual", "sales": "SEK 59,478 m.", "net_income": "SEK 10,121 m.", "margin": "17.0%", "kind": "reported"},
  ]},
 {"type": "where_they_play", "title": "Where Ericsson plays, and where the AI data-center build happens",
  "caption": "Ericsson's products sit at operator sites and in operators' core networks; inside the data center it is a bystander. Adjacent areas name the peers whose growth is coming from them.",
  "cites": ["S1", "S5", "S6", "S7", "S8", "S9"],
  "rows": [
   {"area": "carrier_longhaul", "role": "plays", "label": "Radio access networks", "note": "Networks: SEK 38.7 b. of third-quarter sales, up 9%; radios, baseband and RAN Compute at operator sites."},
   {"area": "compute", "role": "plays", "label": "Mobile core and automation software", "note": "Cloud Software and Services: SEK 15.8 b. of third-quarter sales, up 3%; runs on operators' servers."},
   {"area": "building_shell", "role": "plays", "label": "Private 5G and indoor coverage", "note": "Neutral Host and Ericsson Private 5G move into Business Area Networks from the start of next year."},
   {"area": "campus_backbone", "role": "adjacent", "label": "Optical data-center interconnect", "note": "Not an Ericsson segment; Ciena revenue rose 37% and Nokia Optical Networks 18% at constant currency."},
   {"area": "meet_me", "role": "adjacent", "label": "IP routing", "note": "Not an Ericsson segment; Nokia IP Networks grew 43% at constant currency."},
   {"area": "rack_row", "role": "adjacent", "label": "AI cluster switching", "note": "Not an Ericsson segment; Arista revenue grew 58.5% and Cisco networking product revenue 43%."},
  ]},
 {"type": "profit_pool", "title": "Where Ericsson's revenue sits, and what AI in the network changes",
  "caption": "Ericsson's own third-quarter 2026 sales by segment and type, SEK million; not a market size. Passive here is radio and transport products, active/system is software and services, and the grey layer is licensing and enterprise.",
  "method": "Segment net sales and the products/services split from note 2 of the Q3 2026 report. Licensing revenue is booked inside Networks and Cloud Software and Services, so that row overlaps the segment rows. The data-center networking row is left unsized because Ericsson reports no such revenue.",
  "labels": {"layers": {"passive": "Radio and transport products", "active_system": "Software and services", "compute": "Licensing and enterprise"}, "shift": "AI in the network"},
  "cites": ["S1", "S6", "S12", "S15"],
  "rows": [
   {"layer": "passive", "item": "Networks products, third-quarter sales", "value": "SEK 30,956 m.", "unit": "SEK", "kind": "reported", "cpo_effect": "AI features run on installed radios and baseband and can be switched on remotely, which raises capacity per site and can defer new radio volume"},
   {"layer": "active_system", "item": "Networks services, third-quarter sales", "value": "SEK 7,740 m.", "unit": "SEK", "kind": "reported", "cpo_effect": ""},
   {"layer": "active_system", "item": "Cloud Software and Services, third-quarter sales", "value": "SEK 15,829 m.", "unit": "SEK", "kind": "reported", "cpo_effect": "Automation platforms and rApps are sold as software, while higher server costs are delaying some mobile core upgrades"},
   {"layer": "compute", "item": "Licensing revenue, third quarter", "value": "SEK 3,891 m.", "unit": "SEK", "kind": "reported", "cpo_effect": ""},
   {"layer": "compute", "item": "Enterprise, third-quarter sales", "value": "SEK 4,560 m.", "unit": "SEK", "kind": "reported", "cpo_effect": ""},
   {"layer": "active_system", "item": "Data-center interconnect and AI fabric switching", "value": "Not reported by Ericsson", "unit": "SEK", "kind": "unsized", "cpo_effect": "The layer where Nokia, Cisco, Arista and Ciena are growing fastest"},
  ]},
 {"type": "peers", "title": "Peers by layer",
  "caption": "Latest reported quarter. Layers: mobile network vendors versus data-center, IP and optical networking. Growth is year over year in each company's reporting currency, as reported; segments and fiscal periods differ, so the comparison is not like for like.",
  "method": "Reported growth throughout. Ericsson's Networks organic growth was also 9%. Nokia appears once per segment. Revenue is shown in its own currency and not converted.",
  "labels": {"layers": {"passive": "Mobile network vendors", "active_system": "Data-center, IP and optical networking"}},
  "cites": ["S1", "S6", "S7", "S8", "S9"],
  "rows": [
   {"company": "Ericsson", "segment": "Networks", "layer": "passive", "currency": "SEK", "growth": 9, "growth_basis": "reported", "revenue": "SEK 38,696 m.", "note": "Third quarter 2026"},
   {"company": "Nokia", "segment": "Mobile Infrastructure", "layer": "passive", "currency": "EUR", "growth": 5, "growth_basis": "reported", "revenue": "EUR 2,902 million", "note": "Third quarter 2026"},
   {"company": "Nokia", "segment": "Network Infrastructure", "layer": "active_system", "currency": "EUR", "growth": 17, "growth_basis": "reported", "revenue": "EUR 2,158 million", "note": "Third quarter 2026"},
   {"company": "Ciena", "segment": "Whole company", "layer": "active_system", "currency": "USD", "growth": 37, "growth_basis": "reported", "revenue": "$1.67 billion", "note": "Fiscal third quarter 2026"},
   {"company": "Cisco", "segment": "Networking product revenue", "layer": "active_system", "currency": "USD", "growth": 43, "growth_basis": "reported", "revenue": "$11,132 million", "note": "First quarter fiscal 2027"},
   {"company": "Arista Networks", "segment": "Whole company", "layer": "active_system", "currency": "USD", "growth": 58.5, "growth_basis": "reported", "revenue": "$3.66 billion", "note": "Third quarter 2026"},
  ]},
 {"type": "signal_velocity", "title": "Signal velocity, weighted",
  "caption": "Tier-weighted operating signal against tier-weighted market commentary, per month, January to November 2026; raw distinct-headline counts in the data table. December is excluded because the window holds only its first days.",
  "method": "Each distinct headline is weighted by source tier: issuer or partner release, SEC filing or newswire 1.0, named trade or business publisher 0.6, social, aggregator or stock-commentary site 0.25. Each is classed by theme from its headline: operating (networks, radio, AI-RAN, contracts, products, results), market commentary (share price, ratings, analysts) or other.",
  "cites": ["S10"],
  "rows": [{"month": x["month"], "raw": x["raw"], "weighted": x["weighted"], "by_theme": {"operating": x["operating"], "market": x["market"], "other": x["other"]}} for x in vel]},
]

capex_formula = "(" + capex_terms + ") / 230,785"
unit_economics = {
 "metrics": [
  {"key": "incremental_margin", "label": "Incremental adjusted EBITA margin, Networks, Q3 2026 against Q3 2025", "value": "54.3%", "kind": "derived", "formula": "(8,951 - 7,175) / (38,696 - 35,424)", "cites": ["S1"]},
  {"key": "incremental_margin", "label": "Incremental adjusted gross margin, group, Q3 2026 against Q3 2025", "value": "40.2%", "kind": "derived", "formula": "(28,351 - 27,048) / (59,478 - 56,239)", "cites": ["S1"]},
  {"key": "capex_to_sales", "label": "Plant and capitalized development spending to net sales, last four quarters", "value": "1.9%", "kind": "derived", "formula": capex_formula, "cites": ["S1"]},
  {"key": "incremental_roic", "label": "Pre-tax gain in adjusted EBITA over the gain in average capital employed, last four quarters against the prior four", "value": "~28.9%", "kind": "estimate", "formula": "((12,698 + 5,556 + 6,878 + 10,121) - (10,200 + 30,171 - 7,600)) / (165,735 - 157,152); prior four quarters exclude the iconectiv gain; pre-tax; capital employed is the rolling five-quarter average", "cites": ["S1", "S4"]},
  {"key": "customer_funding", "label": "Contract liabilities at the end of September 2026 over last-four-quarter plant and development spending", "value": "9.3x", "kind": "derived", "formula": "40,548 / 4,357", "cites": ["S1"]},
  {"key": "other", "label": "R&D expenses to net sales, last four quarters", "value": "21.2%", "kind": "derived", "formula": "(11,841 + 10,480 + 13,489 + 13,098) / 230,785", "cites": ["S1"]},
  {"key": "other", "label": "Cash absorbed by inventories in nine months as a share of free cash flow before M&A", "value": "93.1%", "kind": "derived", "formula": "10,438 / 11,207", "cites": ["S1"]},
 ],
 "absorption": [
  {"scenario": "Adjusted gross margin 1 point lower on Q3 2026 sales, operating costs held", "sales": "SEK 59,478 m.", "net_income": "SEK 9,526 m.", "margin": "16.0% (est.)", "kind": "estimate"},
  {"scenario": "Adjusted gross margin 2 points lower on Q3 2026 sales, operating costs held", "sales": "SEK 59,478 m.", "net_income": "SEK 8,931 m.", "margin": "15.0% (est.)", "kind": "estimate"},
  {"scenario": "Sales -10% against Q3 2026, lost sales at the 47.7% adjusted gross margin, costs held", "sales": "SEK 53,530 m.", "net_income": "SEK 7,284 m.", "margin": "13.6% (est.)", "kind": "estimate"},
 ],
 "verdict": "Ericsson turns extra sales into profit efficiently and needs little plant, so the open question has moved from capital to gross margin. It spends 1.9% of sales on plant and capitalized development, earned an incremental adjusted EBITA margin of 54.3% in Networks in the third quarter, and on our estimate made a pre-tax return of about 28.9% on the extra capital employed. The risk is the cost line: each point of adjusted gross margin lost to component prices would cut quarterly adjusted EBITA by about SEK 595 m. on third-quarter sales, and inventories have already absorbed 93.1% of nine-month free cash flow. No cost of capital appears in the sources, so this briefing makes no accretion claim; a stable gross margin through 2027 alongside a falling inventory would prove the case.",
 "cites": ["S1", "S4"],
}

change_view = [
 {"title": "Component inflation outruns pricing", "text": "Management calls component costs a headwind to gross margin next year and plans pricing and efficiency actions to offset them. On our estimate each point of adjusted gross margin lost on third-quarter sales costs about SEK 595 m. of quarterly adjusted EBITA, taking the margin from 17.0% to 16.0%; two points take it to 15.0%."},
 {"title": "AI efficiency defers radio spending", "text": "If operators use AI features to squeeze more capacity from installed radios while traffic growth slows, Dell'Oro's flat-to-down RAN outlook for 2027 becomes the ceiling rather than the floor. On our estimate a 10% fall in quarterly sales, with the lost sales carrying the 47.7% adjusted gross margin, would cut the adjusted EBITA margin to about 13.6%."},
 {"title": "The inventory does not turn", "text": "Inventories rose 51% in nine months to SEK 35,404 m. If project deliveries slip or component prices fall back, Ericsson would carry stock bought near peak prices, and free cash flow before M&A, SEK 11.2 b. in nine months, would weaken just as the share buyback draws on cash."},
]

take = {
 "position": "We think Ericsson is a well-financed, high-return supplier of mobile networks whose AI exposure is real but indirect: AI makes its software more valuable to operators and its components more expensive, and so far the second effect is the larger one in its accounts.",
 "basis": "Networks organic growth of 9% in the third quarter on operator modernization; group adjusted gross margin of 47.7% against 48.1%; inventories up 51% in nine months, with component costs flagged as a gross-margin headwind for next year; no data-center revenue line; net cash of SEK 60.7 b. This is market intelligence, not investment advice.",
 "confidence": "moderate",
 "personas": [
  {"persona": "hyperscale_procurement", "implication": "Ericsson is not a data-center networking supplier in its own reporting, so cloud buyers will meet it mainly through their mobile operators and through private 5G for large sites. Buyers of private or campus 5G should expect some of Ericsson's component inflation to reach their quotes, since it has said it will pursue internal measures and pricing actions to help offset that inflation.", "cites": ["S2", "S5"]},
  {"persona": "institutional_investors", "implication": "The test for next year is gross margin, not demand. Ericsson guided the fourth-quarter Networks adjusted gross margin to 49% to 51%, against 50.3% in the third quarter; holding that range while component costs rise, and turning the 51% inventory build back into cash, would show the pricing power that its high returns depend on.", "cites": ["S1"]},
  {"persona": "competing_vendors", "implication": "Ericsson gained about one point of RAN share this year and is pressing AI-RAN with Verizon, BT and SK Telecom as reference customers. Rivals selling new AI-RAN hardware or data-center networking should expect Ericsson to compete with software switched on in radios already installed, rather than with new hardware.", "cites": ["S11", "S14", "S15", "S16"]},
 ],
}

watch = [
 {"when": "End of 2026, Verizon controller rollout", "date": "2026-12-31", "estimated": False, "trigger": "Verizon's planned nationwide rollout of the Ericsson Intelligent Controller by the end of 2026, the largest public test of Ericsson's AI-RAN software at scale.", "cites": ["S14"]},
 {"when": "Start of 2027, new group structure", "date": "2027-01-01", "estimated": False, "trigger": "Market Area Asia-Pacific begins operating and Neutral Host and Ericsson Private 5G move into Business Area Networks; watch for any change in segment reporting.", "cites": ["S5"]},
 {"when": "22 January 2027, fourth-quarter and full-year 2026 report", "date": "2027-01-22", "estimated": False, "trigger": "Whether the Networks adjusted gross margin lands inside the guided 49% to 51% range, and what management says about component costs, restructuring and capital returns for 2027.", "cites": ["S1"]},
 {"when": "February 2027 (est.), Dell'Oro fourth-quarter RAN report", "date": "2027-02-20", "estimated": True, "trigger": "Whether the third quarter's mid-single-digit RAN growth carried into the fourth quarter and whether Ericsson's share gain held.", "cites": ["S11"]},
 {"when": "Mid-April 2027 (est.), first-quarter 2027 report", "date": "2027-04-16", "estimated": True, "trigger": "The first full quarter of component-cost pressure: adjusted gross margin against 48.1% in the first quarter of 2026, and inventories against SEK 35,404 m.", "cites": ["S1", "S3"]},
]

spec = {
 "company_uid": "cmp_430a4200e0c68f33",
 "title": "Ericsson: AI makes its radios smarter and its chips dearer",
 "subtitle": "Networks grew 9% organically in the third quarter of 2026 on operator modernization, while AI-driven semiconductor prices pushed inventories to SEK 35,404 m. and cloud next year's gross margin.",
 "punchline": "Ericsson sells AI as software that lets operators carry more traffic on radios they already own. Until that efficiency turns into new hardware orders, the AI build shows up chiefly as higher chip costs in its inventory.",
 "tier": "standard",
 "as_of": "2026-12-05",
 "byline": "Faraday Intelligence",
 "thesis": "Faraday's view: Ericsson is a cash-rich radio vendor for which AI has so far been a cost before it is a customer. Networks grew 9% organically in the third quarter of 2026 on modernization projects in Asia and the Middle East, not on data-center demand. Meanwhile semiconductor prices, pushed up partly by AI, lifted inventories by 51% in nine months, and management calls component costs a gross-margin headwind for next year. Its AI products make existing spectrum work harder, which can defer new radio spending.",
 "logo": None,
 "tiles": tiles,
 "sections": sections,
 "figures": figures,
 "take": take,
 "unit_economics": unit_economics,
 "change_view": change_view,
 "watch": watch,
 "sources": sources,
 "derived": derived,
 "change_log": "v1, 2026-12-05: spec written from BL4 evidence pack 1b822cb2-94cc-4240-a158-fc2abd3bcf94 and SEC EDGAR Form 6-K documents fetched 2026-12-05.",
}
json.dump(spec, open(f"{d}/spec.json", "w"), ensure_ascii=False, indent=1)
print("written", len(sources), "sources", len(figures), "figures", len(derived), "derived")
