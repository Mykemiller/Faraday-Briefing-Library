import json, sys
d = sys.argv[1]
E = "https://www.sec.gov/Archives/edgar/data/924613/"
def P(text, cites): return {"text": text, "cites": cites}
def D(value, formula, inputs): return {"value": value, "formula": formula, "inputs": [{"value": v, "source": s} for v, s in inputs]}
def ident(value, raw, src): return D(value, raw.replace(",", "").replace(" ", ""), [(raw, src)])

sources = [
 ("S1","Nokia interim report for Q3 2026 (Form 6-K)",E+"000110465926117972/tm2628115d1_6k.htm","2026-10-22","VRF","Q3 2026 segment and group results, customer mix, orders, outlook, cash flow, balance sheet"),
 ("S2","Nokia report for Q2 and half year 2026 (Form 6-K)",E+"000110465926086081/tm2621179d1_6k.htm","2026-07-23","VRF","Q2 2026 segment results, AI & Cloud orders, manufacturing capacity, NXP Chandler agreement"),
 ("S3","Nokia financial report for Q4 2025 and full year 2025 (Form 6-K)",E+"000110465926007608/tm264427d1_6k.htm","2026-01-29","VRF","Initial 2026 assumptions, long-term targets"),
 ("S4","Nokia recast comparative segment results for 2025 and 2024 (Form 6-K)",E+"000110465926007630/tm264427d3_6k.htm","2026-01-29","VRF","Network Infrastructure 2025 quarters in the new structure"),
 ("S5","Nokia financial calendar for 2027 (Form 6-K)",E+"000110465926132970/tm2630981d1_6k.htm","2026-12-01","VRF","2027 report dates"),
 ("S6","Corning third-quarter 2026 results release (Form 8-K exhibit 99)","https://www.sec.gov/Archives/edgar/data/24741/000002474126000273/glw-20261027xex99xq32026.htm","2026-10-27","VRF","Peer: Optical Communications sales and growth"),
 ("S7","Coherent first-quarter fiscal 2027 results release (Form 8-K exhibit 99.1)","https://www.sec.gov/Archives/edgar/data/820318/000119312526447200/d176836dex991.htm","2026-11-04","VRF","Peer: Datacenter and Communications segment"),
 ("S8","Lumentum first-quarter fiscal 2027 results release (Form 8-K exhibit 99.1)","https://www.sec.gov/Archives/edgar/data/1633978/000162828026068655/lite_ex991xq1fy27.htm","2026-11-02","VRF","Peer: net revenue and growth"),
 ("S9","Ciena fiscal third-quarter 2026 results release (Form 8-K exhibit 99.1)","https://www.sec.gov/Archives/edgar/data/936395/000162828026060245/ex9912026q3earningspressre.htm","2026-09-03","VRF","Peer: revenue and growth"),
 ("S10","Marvell third quarter fiscal 2027 results release (Form 8-K exhibit 99.1)","https://www.sec.gov/Archives/edgar/data/1835632/000110465926133339/tm2630963d1_ex99-1.htm","2026-12-01","VRF","Peer: data center revenue and growth"),
 ("S11","Arista Networks third quarter 2026 results release (Form 8-K exhibit 99.1)","https://www.sec.gov/Archives/edgar/data/1596532/000159653226000252/ex991q326-earningsrelease.htm","2026-11-03","VRF","Peer: revenue and growth"),
 ("S12","Faraday evidence pack: Nokia, distinct headlines per month, tier-weighted","faraday:evidence-pack/39966e47-0be9-4e03-a10e-6aa5d508b15f","2026-12-03","VRF","Weighted signal velocity (counts only)"),
 ("S13","Converge Digest: Dell'Oro says cloud optical transport spending jumped 75% in 3Q26","https://convergedigest.com/delloro-cloud-optical-transport-spending-jumps-75-3q26/","2026-11-22","SRC","Optical transport market growth, supply constraint, open line system share"),
 ("S14","Converge Digest: Yole sees $30 billion market for AI optical dies by 2031","https://convergedigest.com/yole-sees-30-billion-market-for-ai-optical-dies-by-2031-led-by-scale-up-links/","2026-11-30","SRC","Indium phosphide die forecast and wafer supply"),
 ("S15","Converge Digest: Nokia, Nscale and partners plan Nordic-Baltic AI gigafactory","https://convergedigest.com/nokia-nscale-ai-gigafactory-northern-eurohpc-bid/","2026-11-16","SRC","AI Gigafactory Northern consortium and EuroHPC deadlines"),
 ("S16","TelecomTalk: Nokia named network supplier for Neysa's 8,192-GPU Mumbai cluster","https://telecomtalk.info/nokia-named-network-supplier-neysas-mumbai-cluster/1014586/","2026-12-01","SRC","Neysa selection and cluster size"),
 ("S17","Intelligent Data Centres: Nokia selected by Neysa to scale AI infrastructure in India","https://www.intelligentdatacentres.com/2026/12/02/nokia-selected-by-neysa-to-scale-ai-infrastructure-in-india/","2026-12-02","SRC","Neysa networking fabric for an AMD Instinct MI350X cluster"),
]
sources = [dict(zip(["id","title","url","date","tier","used_for"], s)) for s in sources]

derived = [
 D("EUR 1,772 million","933 + 839",[("933","S1"),("839","S1")]),
 D("30.3%","(933 + 839) / (782 + 578) - 1",[("933","S1"),("839","S1"),("782","S1"),("578","S1")]),
 D("EUR 99 million","889 - 790",[("889","S1"),("790","S1")]),
 D("EUR 26 million","(889 - 216) - (790 - 143)",[("889","S1"),("216","S1"),("790","S1"),("143","S1")]),
 D("EUR 1,829 million","3866 - 2037",[("3 866","S2"),("2 037","S2")]),
 D("EUR 121 million","287 - 166",[("287","S2"),("166","S2")]),
 D("EUR 1,639 million","3464 - 1825",[("3 464","S2"),("1 825","S2")]),
 D("EUR 112 million","229 - 117",[("229","S2"),("117","S2")]),
 D("EUR 2.54 billion","(7646 * 1.12 - 6024) / 1000",[("7,646","S4"),("12","S1"),("6 024","S1")]),
 D("EUR 2.69 billion","(7646 * 1.14 - 6024) / 1000",[("7,646","S4"),("14%","S1"),("6 024","S1")]),
 D("EUR 1.1 billion","1100 / 1000",[("1 100 million","S1")]),
 D("EUR 1.0 billion","1000 / 1000",[("1 000","S3")]),
 D("EUR 73 million","216 - 143",[("216","S1"),("143","S1")]),
 D("EUR 308 million","2158 - 1850",[("2 158","S1"),("1 850","S1")]),
 D("23.7%","(216 - 143) / (2158 - 1850)",[("216","S1"),("143","S1"),("2 158","S1"),("1 850","S1")]),
 D("18.5%","(503 - 372) / (6024 - 5314)",[("503","S1"),("372","S1"),("6 024","S1"),("5 314","S1")]),
 D("32.1%","(889 - 790) / (2158 - 1850)",[("889","S1"),("790","S1"),("2 158","S1"),("1 850","S1")]),
 D("3.3%","476 / 14402",[("476","S1"),("14 402","S1")]),
 D("3.76%","194 / 5154",[("194","S1"),("5 154","S1")]),
 D("EUR 120 million","1682 - 1562",[("1 682","S1"),("1 562","S1")]),
 D("18.3%","(1682 - 1562) / 654",[("1 682","S1"),("1 562","S1"),("654","S1")]),
 D("53.4%","254 / 476",[("254","S1"),("476","S1")]),
 D("13.1%","(1340 - 1024) * (1 - 0.26) / (476 + 1315)",[("1 340","S1"),("1 024","S1"),("~26%","S1"),("476","S1"),("1 315","S1")]),
 D("12.2%","631 / 5154",[("631","S1"),("5 154","S1")]),
 D("5.9%","279 / 4700",[("279","S1"),("4 700","S1")]),
 D("EUR 352 million","631 - 279",[("631","S1"),("279","S1")]),
 D("79.1%","(1951.7 - 1090.0) / 1090.0",[("1,951.7","S7"),("1,090.0","S7")]),
 D("78.3%","65.20 / 83.25",[("65.20","S12"),("83.25","S12")]),
 D("6.3%","(0.25 + 0.25 + 3.45 + 3.05 + 1.45 + 1.45 + 5.55 + 4.35 + 5.10 + 3.85 + 0.85) / (26.45 + 17.25 + 28.85 + 13.65 + 24.25 + 26.60 + 51.15 + 30.80 + 68.20 + 100.00 + 83.25)",
   [("0.25","S12"),("3.45","S12"),("3.05","S12"),("1.45","S12"),("5.55","S12"),("4.35","S12"),("5.10","S12"),("3.85","S12"),("0.85","S12"),
    ("26.45","S12"),("17.25","S12"),("28.85","S12"),("13.65","S12"),("24.25","S12"),("26.60","S12"),("51.15","S12"),("30.80","S12"),("68.20","S12"),("100.00","S12"),("83.25","S12")]),
 D("EUR 1,942.2 million","2158 * 0.9",[("2 158","S1")]),
 D("EUR 164.9 million","216 - 2158 * 0.1 * (216 - 143) / (2158 - 1850)",[("216","S1"),("2 158","S1"),("143","S1"),("1 850","S1")]),
 D("8.5%","(216 - 2158 * 0.1 * (216 - 143) / (2158 - 1850)) / (2158 * 0.9)",[("216","S1"),("2 158","S1"),("143","S1"),("1 850","S1")]),
 D("EUR 1,726.4 million","2158 * 0.8",[("2 158","S1")]),
 D("EUR 113.7 million","216 - 2158 * 0.2 * (216 - 143) / (2158 - 1850)",[("216","S1"),("2 158","S1"),("143","S1"),("1 850","S1")]),
 D("6.6%","(216 - 2158 * 0.2 * (216 - 143) / (2158 - 1850)) / (2158 * 0.8)",[("216","S1"),("2 158","S1"),("143","S1"),("1 850","S1")]),
 D("EUR 248.4 million","216 + 2158 * (0.427 - 0.412)",[("216","S1"),("2 158","S1"),("42.7%","S1"),("41.2%","S1")]),
 D("11.5%","(216 + 2158 * (0.427 - 0.412)) / 2158",[("216","S1"),("2 158","S1"),("42.7%","S1"),("41.2%","S1")]),
]
for v, raw, s in [("EUR 631 million","631","S1"),("EUR 279 million","279","S1"),("EUR 1,425 million","1 425","S1"),("EUR 680 million","680","S1"),
                  ("EUR 2,158 million","2 158","S1"),("EUR 839 million","839","S1"),("EUR 933 million","933","S1"),("EUR 386 million","386","S1"),
                  ("EUR 1,147 million","1 147","S1"),("EUR 216 million","216","S1"),("EUR 2,037 million","2 037","S2"),("EUR 6,024 million","6 024","S1"),
                  ("EUR 390 million","390","S4"),("EUR 2,332 million","2,332","S4"),("EUR 770 million","770","S4"),("EUR 605 million","605","S1"),
                  ("EUR 7,646 million","7,646","S4"),("EUR 476 million","476","S1"),("EUR 14,402 million","14 402","S1"),("EUR 750 million","750","S1"),
                  ("EUR 900 million","900","S3"),("EUR 1,315 million","1 315","S1"),("EUR 654 million","654","S1"),("EUR 2,880 million","2 880","S1"),
                  ("EUR 2,209 million","2 209","S1"),("EUR 254 million","254","S1"),("EUR 1,696 million","1 696","S1"),("EUR 800 million","800","S1"),
                  ("EUR 3,640 million","3 640","S1"),("EUR 1,850 million","1 850","S1"),("EUR 143 million","143","S1"),("EUR 1,825 million","1 825","S2"),
                  ("EUR 117 million","117","S2"),("EUR 166 million","166","S2"),
                  ("$1,951.7 million","1,951.7","S7"),("$1,262.6 million","1,262.6","S8"),("$2,650.4 million","2,650.4","S10")]:
    derived.append(ident(v, raw, s))

sections = [
 {"heading":"The order book: AI and cloud demand","kicker":"AI and cloud customers now order a year or more ahead because supply, not demand, is the constraint, and Nokia's network businesses are the ones taking the orders.","paragraphs":[
  P("Nokia's sales to AI & Cloud customers were EUR 631 million in the third quarter of 2026, up 126% from EUR 279 million a year earlier, or 123% at constant currency. Order intake from the same customers grew 118%, and the company booked EUR 1.5 billion of new AI & Cloud orders in the quarter. That followed EUR 2.8 billion of orders in the second quarter, when Nokia said it expected around half of them to convert to revenue over the next twelve months. Across the first nine months, AI & Cloud sales reached EUR 1,425 million, against EUR 680 million a year earlier.",["S1","S2"]),
  P("Customers are ordering further ahead because of supply. Nokia said in July that supply continues to be the main industry constraint, prompting its customers to place longer-term orders. Dell'Oro Group's third-quarter count shows the same thing from the market side: optical transport equipment grew 24 percent, optical vendor revenue from large cloud providers grew 75 percent, and the firm's analyst estimated that cloud growth would have exceeded 100 percent had supply been available. Major optical system vendors are now accepting orders for fulfilment in 2028.",["S2","S13"]),
  P("Nokia's own expectations have risen through the year. In January it expected its combined Optical and IP Networks businesses to grow 10-12% in 2026, in line with its long-term target. It then raised that assumption to 18-20%, and in October said growth would come in somewhat above it. For 2027 it expects the two businesses to grow between 25% and 30%, the clearest statement yet that management sees the AI order flow lasting beyond one buying cycle.",["S1","S3"]),
  P("The customer list is also widening beyond the largest US cloud companies. On 1 December 2026 Neysa, an Indian AI cloud provider, selected Nokia to supply the networking fabric for its AMD Instinct MI350X GPU cluster, reported as an 8,192-GPU cluster in Mumbai. In November Nokia joined Nscale, Skeleton Technologies, Telia and Verda in AI Gigafactory Northern, a consortium planning to bid for an EU AI gigafactory across sites in Finland, Estonia, Latvia and Sweden, with Nokia supplying the network that links them. And Nokia describes a partnership with Google in support of Google's EUR 13 billion investment in Finland, in which its optical and IP networks provide the connectivity.",["S1","S15","S16","S17"]),
 ]},
 {"heading":"The numbers","kicker":"Network Infrastructure grew 17% in the third quarter and its margin rose to 10.0%, but the gain came from leverage on costs, not from richer gross margins.","paragraphs":[
  P("Network Infrastructure, the segment that holds Nokia's optical, IP and fixed access businesses, had net sales of EUR 2,158 million in the third quarter of 2026, up 17% reported and 15% at constant currency. IP Networks grew 45% to EUR 839 million and Optical Networks 19% to EUR 933 million, while Fixed Networks fell 21% to EUR 386 million as Nokia prioritised higher-margin offerings. Together, Optical and IP Networks sold EUR 1,772 million, 30.3% more than a year earlier. The Americas carried the quarter, with segment sales up 25% to EUR 1,147 million.",["S1"]),
  P("Segment operating profit rose 51% to EUR 216 million and the operating margin to 10.0% from 7.7%. Gross margin went the other way, falling to 41.2% from 42.7%, which Nokia attributes to product mix and the ramp of new products for AI & Cloud customers in IP Networks; it expects a recovery in the fourth quarter from scale and pricing discipline. The margin gain therefore came from operating leverage: gross profit rose EUR 99 million while operating costs rose EUR 26 million.",["S1"]),
  P("The trend is steadier than one quarter suggests. Segment sales grew year over year in each of the first three quarters of 2026, from EUR 1,829 million in the first quarter to EUR 2,037 million in the second and EUR 2,158 million in the third, and the first nine months reached EUR 6,024 million, up 13%. The fourth quarter is seasonally the largest: in 2025 the segment earned EUR 390 million on sales of EUR 2,332 million, a 16.7% margin and more than half of its EUR 770 million operating profit for the year.",["S1","S2","S4"]),
  P("At group level, comparable operating profit rose 35% to EUR 605 million and the comparable operating margin to 11.7%, while the reported margin fell to 3.8% after EUR 357 million of restructuring and associated charges. Nokia has raised its 2026 restructuring charges to EUR 1.1 billion as it simplifies its operations and locations. Its full-year outlook for comparable operating profit is unchanged at EUR 2.1 billion to EUR 2.6 billion, and it expects to finish above the midpoint, with a 20% to 24% sequential rise in fourth-quarter sales.",["S1"]),
  P("Nokia's assumption of 12% to 14% Network Infrastructure growth for 2026 implies, on the recast 2025 base of EUR 7,646 million and taken at face value, fourth-quarter segment sales of about EUR 2.54 billion to EUR 2.69 billion, our arithmetic, against EUR 2,332 million a year earlier. Its long-term target, set in November 2025, is a segment operating margin of 13% to 17% by 2028.",["S1","S3","S4"]),
 ]},
 {"heading":"Unit economics: light on plant, heavy on working capital","kicker":"Each extra euro of segment sales earned about 24 cents of operating profit; the cash is going into inventory, not into plant.","paragraphs":[
  P("On the increment, Network Infrastructure earned EUR 73 million of extra operating profit on EUR 308 million of extra sales between the third quarters of 2025 and 2026, an incremental operating margin of 23.7%, well above the segment's 10.0% average. Over nine months the figure was 18.5%. The increment is diluted at the gross level: the extra sales carried a gross margin of 32.1%, against 41.2% on the whole, the cost of ramping new AI & Cloud products. What lifts the operating line is fixed cost that did not grow with sales.",["S1"]),
  P("Capital spending is modest. Group purchases of property, plant, equipment and intangible assets were EUR 476 million in the first nine months of 2026, 3.3% of group sales of EUR 14,402 million. Nokia now assumes EUR 750 million to EUR 850 million for the year, down from EUR 900 million to EUR 1.0 billion in January, partly because some manufacturing cash payments move into 2027; it says its optical manufacturing expansion remains on track.",["S1","S3"]),
  P("Working capital is where the growth is being paid for. Nokia put EUR 1,315 million into net working capital in the first nine months, including EUR 654 million of inventory, and now plans to invest an additional EUR 400 million this year to secure supply for 2027. Inventories stood at EUR 2,880 million at the end of September, against EUR 2,209 million at the end of 2025. Customer money covers little of it: contract liabilities rose only EUR 120 million over the same period. Net cash from operating activities was EUR 254 million in nine months, against EUR 1,696 million a year earlier, and free cash flow was negative EUR 205 million.",["S1"]),
  P("That is why Nokia lowered its free cash flow conversion assumption for 2026 to 35% to 55% of comparable operating profit, from 55% to 75%, with restructuring cash outflows of EUR 800 million to EUR 900 million also weighing on the year. Our estimate of the return on the extra capital, the nine-month gain in comparable operating profit after an assumed 26% tax rate, divided by nine-month capital spending plus the working capital build, is about 13.1%. That is respectable, but it rests on inventory that has yet to become sales.",["S1","S2"]),
  P("Against Nokia's own target the segment is still short: a 10.0% operating margin in the third quarter, against 13% to 17% by 2028. The fourth quarter of 2025, at 16.7%, shows the range is reachable at seasonal peak volume; the question is whether it holds across a year.",["S1","S3","S4"]),
 ]},
 {"heading":"Capacity and the value chain: where Nokia plays","kicker":"Nokia is building its own indium phosphide supply, because the laser chips inside optical modules are the scarcest part of the chain.","paragraphs":[
  P("Nokia is spending to secure the scarcest input in optical networking: the indium phosphide chips that make the lasers inside coherent optics. Its new San Jose fab is due to begin ramping production later in the fourth quarter of 2026, and in the second quarter it announced an investment to raise its advanced test and packaging capacity in Pennsylvania tenfold from the third quarter. Nokia says these investments support the demand it expects in 2027 and 2028.",["S2"]),
  P("It has also agreed to acquire NXP's Chandler semiconductor campus in Arizona. Subject to regulatory approvals, Nokia will lease manufacturing capacity in part of the site from early 2027, convert it to indium phosphide production for optical components, and then buy the whole site, with closing expected in the first quarter of 2029. The report does not give a price.",["S2"]),
  P("The bet matches the market's bottleneck. Yole Group forecasts that sales of bare indium phosphide and gallium arsenide dies for AI optical interconnects will grow roughly thirteenfold to $30 billion by 2031, with 74% of that value in scale-up links between accelerators. It estimates that available indium phosphide wafer capacity covers only 29% of 2026 demand, despite about $21 billion of investment announcements over five years.",["S14"]),
  P("On a data center campus Nokia plays in the networks: long-haul and data center interconnect optics, the IP routers that link halls and sites, and increasingly the switching fabric inside AI clusters, where it says it is working to expand its presence. In disaggregated open line systems, Ciena and Nokia together hold over 85 percent of the market, according to Dell'Oro. Compute, power and cooling belong to others, so Nokia's revenue follows the network share of each build rather than its total cost.",["S3","S13","S16","S17"]),
 ]},
 {"heading":"The wallet: where Nokia's network revenue sits","kicker":"","paragraphs":[
  P("Within Network Infrastructure, optical is the largest unit at EUR 933 million of third-quarter sales, followed by IP Networks at EUR 839 million and Fixed Networks at EUR 386 million. The first two are where AI & Cloud demand lands; Fixed Networks sells mainly to telecom operators and is shrinking by design. Nokia does not disclose its content per megawatt of AI capacity, so the size of its slice of each build cannot be measured from its reports.",["S1"]),
  P("The customer mix is moving with it. AI & Cloud customers accounted for 12.2% of group sales in the third quarter, up from 5.9% a year earlier, while sales to telecommunication providers, still the bulk at EUR 3,640 million, were barely higher. The EUR 352 million rise in AI & Cloud sales exceeded the EUR 308 million rise in Network Infrastructure sales, although Nokia reports its customer split only for the group as a whole.",["S1"]),
 ]},
 {"heading":"Against the peer set","kicker":"","paragraphs":[
  P("Against the optical component and module suppliers, Nokia's network growth looks modest. Lumentum's revenue grew 136.5%, Coherent's datacenter and communications segment 79.1%, Marvell's data center revenue 75% and Corning's Optical Communications 44%, against 17% for Nokia's Network Infrastructure. Component makers sit closest to the accelerators, where scale-up optics add new demand; Nokia mostly sells systems that carry traffic between racks, halls and sites.",["S1","S6","S7","S8","S10"]),
  P("Among systems vendors, Arista grew 58.5% and Ciena 37%. Nokia's segment includes the shrinking Fixed Networks unit; its Optical and IP Networks together grew 30.3%, a little short of Ciena's pace. Dell'Oro counts Ciena, Cisco Acacia and Nokia as the vendors that gained most share over the four quarters to the third quarter of 2026, with Ciena up 4 percentage points. Growth rates are in each company's own currency and fiscal quarter, so the comparison is indicative rather than like for like.",["S1","S9","S11","S13"]),
 ]},
 {"heading":"Market dynamics","kicker":"Coverage of Nokia more than tripled from January to October on operating news, and share-price commentary stayed a small part of it.","paragraphs":[
  P("Our weighted signal velocity counts distinct headlines per month, weighted by source tier. It rose from 26.45 in January to a peak of 100.00 in October, then eased to 83.25 in November. Operating news, covering networks, optics, contracts and results, led every month; in November it was 78.3% of the weighted total. Market commentary was 6.3% of the weighted total from January to November and never exceeded 5.55 in a month.",["S12"]),
  P("The steps follow the results calendar and the AI & Cloud news. Volume roughly doubled in July, the month Nokia reported EUR 2.8 billion of second-quarter AI & Cloud orders, and climbed again from September to October, when the third-quarter results were published. Only 70 of the 759 distinct headlines came from tier-one sources, so most of the coverage is trade reporting rather than company disclosure. Our reading is neutral: attention is following the order book rather than the share price.",["S12","S2","S1"]),
 ]},
]

v = json.load(open(f"{d}/raw/velocity.json"))
vel_rows = [{"month": r["month"], "raw": r["raw"], "weighted": r["weighted"], "by_theme": {"operating": r["operating"], "market": r["market"], "other": r["other"]}} for r in v["rows"]]

figures = [
 {"type":"agreements_timeline","title":"Orders, capacity and partnerships, February 2025 to December 2026","caption":"Each row starts in the month Nokia closed, announced or reported it. Values are as disclosed; order values are quarterly order intake, not single contracts, and no end date is shown unless one is stated.","cites":["S1","S2","S15","S16","S17"],"rows":[
  {"who":"Infinera acquisition","date":"2025-02","value":"EUR 200 million of net synergies targeted","note":"Closed at the end of February 2025; integration due to finish by the end of 2026, a year ahead of plan","start":None,"end":None,"kind":"acquisition"},
  {"who":"AI & Cloud orders, second quarter","date":"2026-Q2","value":"EUR 2.8 billion","note":"Around half expected to convert to revenue over the next twelve months","start":None,"end":None,"kind":"contract"},
  {"who":"San Jose fab","date":"2026-07","value":"Production ramp from the fourth quarter of 2026","note":"Indium phosphide optical components","start":None,"end":None,"kind":"capex"},
  {"who":"Pennsylvania test and packaging","date":"2026-07","value":"Capacity raised tenfold from the third quarter of 2026","note":"Supports demand expected in 2027 and 2028","start":None,"end":None,"kind":"capex"},
  {"who":"NXP Chandler campus, Arizona","date":"2026-07","value":"Price not disclosed","note":"Lease from early 2027, conversion to indium phosphide production, then full acquisition","start":"2027","end":"2029-Q1","kind":"capex"},
  {"who":"AI & Cloud orders, third quarter","date":"2026-Q3","value":"EUR 1.5 billion","note":"AI & Cloud order intake up 118% year over year","start":None,"end":None,"kind":"contract"},
  {"who":"Google, Finland","date":"2026-10","value":"Supports Google's EUR 13 billion investment","note":"Nokia optical and IP networks for AI infrastructure","start":None,"end":None,"kind":"partnership"},
  {"who":"AI Gigafactory Northern consortium","date":"2026-11","value":"Not disclosed","note":"Nokia to supply the network linking sites in Finland, Estonia, Latvia and Sweden","start":None,"end":None,"kind":"partnership"},
  {"who":"Neysa, India","date":"2026-12","value":"8,192-GPU cluster","note":"AI networking fabric for an AMD Instinct MI350X cluster in Mumbai","start":None,"end":None,"kind":"contract"},
 ]},
 {"type":"financials","title":"Nokia Network Infrastructure net sales and operating profit, by quarter","caption":"EUR millions, current segment structure, from each quarter's report; the line is segment operating profit. First-quarter figures are the half year less the second quarter. Q4 2025 is from the January 2026 recast.","labels":{"series":{"sales":"Segment net sales","net_income":"Segment operating profit"},"margin":"operating margin"},"cites":["S1","S2","S4"],"rows":[
  {"period":"Q1 2025","sales":"EUR 1,639 million","net_income":"EUR 112 million"},
  {"period":"Q2 2025","sales":"EUR 1,825 million","net_income":"EUR 117 million"},
  {"period":"Q3 2025","sales":"EUR 1,850 million","net_income":"EUR 143 million"},
  {"period":"Q4 2025","sales":"EUR 2,332 million","net_income":"EUR 390 million"},
  {"period":"Q1 2026","sales":"EUR 1,829 million","net_income":"EUR 121 million"},
  {"period":"Q2 2026","sales":"EUR 2,037 million","net_income":"EUR 166 million"},
  {"period":"Q3 2026","sales":"EUR 2,158 million","net_income":"EUR 216 million"}]},
 {"type":"unit_economics_bridge","title":"From margin to capital: the unit economics bridge","caption":"Left: Network Infrastructure operating margin on the base, on the increment and blended, third quarters. Centre: group capital spending against group operating cash flow, first nine months of 2026. Right: segment operating profit (in the net income column) under three scenarios (estimates).","method":"Segment net sales and operating profit from the Q3 2026 report. Capital spending is group purchases of property, plant and equipment and intangible assets; funding is group net cash from operating activities, nine months. Absorption cuts segment sales 10% or 20% with profit falling at the third quarter's incremental margin, or restores the Q3 2025 gross margin on Q3 2026 sales with costs held.","labels":{"funding":"Operating cash flow","series":{"sales":"Segment net sales","net_income":"Segment operating profit"},"margin":"operating margin"},"cites":["S1"],"rows":[
  {"panel":"margin","label":"Q3 2025, base","value":"7.7%","kind":"reported"},
  {"panel":"margin","label":"Year-over-year increment","value":"23.7%","kind":"derived"},
  {"panel":"margin","label":"Q3 2026, blended","value":"10.0%","kind":"reported"},
  {"panel":"capital","role":"capex","label":"Group capital spending, nine months 2026","value":"EUR 476 million","kind":"reported"},
  {"panel":"capital","role":"funding","label":"Group operating cash flow, nine months 2026","value":"EUR 254 million","kind":"reported"},
  {"panel":"absorption","label":"Q3 2026, actual","sales":"EUR 2,158 million","net_income":"EUR 216 million","margin":"10.0%","kind":"reported"}]},
 {"type":"where_they_play","title":"Where Nokia plays on a data center campus","caption":"Nokia sells the networks that connect a campus to the world and its halls to each other, and is moving into the switching fabric inside AI clusters; compute, power and cooling belong to other vendors.","cites":["S1","S3","S13","S16","S17"],"rows":[
  {"area":"carrier_longhaul","role":"plays","label":"Optical Networks","note":"Long-haul and data center interconnect; EUR 933 million of third-quarter sales, up 19%."},
  {"area":"campus_backbone","role":"plays","label":"Open line systems","note":"Ciena and Nokia hold over 85 percent of disaggregated open line systems."},
  {"area":"main_distribution","role":"plays","label":"IP Networks routing","note":"EUR 839 million of third-quarter sales, up 45%, led by AI & Cloud."},
  {"area":"rack_row","role":"plays","label":"AI cluster switching fabric","note":"Selected by Neysa for the networking fabric of an 8,192-GPU cluster."},
  {"area":"compute","role":"adjacent","label":"GPU systems","note":"Bought by Nokia's customers from accelerator vendors."},
  {"area":"power_train","role":"adjacent","label":"Power","note":"Outside Nokia's scope."},
  {"area":"cooling","role":"adjacent","label":"Cooling","note":"Outside Nokia's scope."}]},
 {"type":"profit_pool","title":"Where Nokia's network revenue sits, and what the AI build changes","caption":"Nokia's own third-quarter 2026 sales by unit, EUR; not a market size. Passive here is optical transport, active/system is IP routing and switching, and the grey layer is fixed access and the group customer view.","method":"Business-unit and customer-type net sales from the Q3 2026 report; AI & Cloud is a customer view across the whole group and overlaps the unit rows. The die-market row is a third-party forecast, not Nokia data.","labels":{"layers":{"passive":"Optical transport","active_system":"IP routing and switching","compute":"Fixed access and customer view"},"shift":"AI and cloud network build"},"cites":["S1","S13","S14"],"rows":[
  {"layer":"passive","item":"Optical Networks, third-quarter sales","value":"EUR 933 million","unit":"EUR","kind":"reported","cpo_effect":"Supply, not demand, sets volume: cloud optical revenue across vendors grew 75 percent in the third quarter and vendors are taking orders for 2028"},
  {"layer":"active_system","item":"IP Networks, third-quarter sales","value":"EUR 839 million","unit":"EUR","kind":"reported","cpo_effect":"New AI & Cloud products are ramping at a lower gross margin, which Nokia expects to recover in the fourth quarter"},
  {"layer":"compute","item":"Fixed Networks, third-quarter sales","value":"EUR 386 million","unit":"EUR","kind":"reported","cpo_effect":""},
  {"layer":"compute","item":"Group sales to AI & Cloud customers, third quarter","value":"EUR 631 million","unit":"EUR","kind":"reported","cpo_effect":"AI & Cloud rose to 12.2% of group sales from 5.9%"},
  {"layer":"passive","item":"Bare indium phosphide and gallium arsenide dies for AI optics, 2031","value":"$30 billion (est., Yole)","unit":"USD","kind":"estimate","cpo_effect":""},
  {"layer":"passive","item":"Nokia content per megawatt of AI capacity","value":"Not disclosed","unit":"EUR per MW","kind":"unsized","cpo_effect":""}]},
 {"type":"peers","title":"Peers by layer","caption":"Latest reported quarter. Layers: passive here means optical component, module and fiber suppliers; active/system means network systems vendors. Growth is year over year in each company's reporting currency, as reported; segments and fiscal periods differ, so the comparison is not like for like.","method":"Reported growth throughout. Coherent growth is Faraday arithmetic on its reported segment revenue. Nokia's row is Network Infrastructure, in euros; its constant-currency growth was 15%.","labels":{"layers":{"passive":"Optical components and modules","active_system":"Network systems"}},"cites":["S1","S6","S7","S8","S9","S10","S11"],"rows":[
  {"company":"Lumentum","segment":"Whole company","layer":"passive","currency":"USD","growth":136.5,"growth_basis":"reported","revenue":"$1,262.6 million","note":"Fiscal first quarter 2027"},
  {"company":"Coherent","segment":"Datacenter and Communications","layer":"passive","currency":"USD","growth":79.1,"growth_basis":"reported","revenue":"$1,951.7 million","note":"Fiscal first quarter 2027"},
  {"company":"Marvell","segment":"Data center","layer":"passive","currency":"USD","growth":75,"growth_basis":"reported","revenue":"$2,650.4 million","note":"Fiscal third quarter 2027"},
  {"company":"Corning","segment":"Optical Communications","layer":"passive","currency":"USD","growth":44,"growth_basis":"reported","revenue":"$2.38 billion"},
  {"company":"Arista Networks","segment":"Whole company","layer":"active_system","currency":"USD","growth":58.5,"growth_basis":"reported","revenue":"$3.66 billion"},
  {"company":"Ciena","segment":"Whole company","layer":"active_system","currency":"USD","growth":37,"growth_basis":"reported","revenue":"$1.67 billion","note":"Fiscal third quarter 2026"},
  {"company":"Nokia","segment":"Network Infrastructure","layer":"active_system","currency":"EUR","growth":17,"growth_basis":"reported","revenue":"EUR 2,158 million","note":"15% at constant currency"}]},
 {"type":"signal_velocity","title":"Signal velocity, weighted","caption":"Tier-weighted operating signal against tier-weighted market commentary, per month, January to November 2026; raw distinct-headline counts in the data table. December is excluded because the window holds only its first days.","method":"Each distinct headline is weighted by source tier: issuer or partner release, SEC filing or newswire 1.0, named trade or business publisher 0.6, social, aggregator or stock-commentary site 0.25. Each is classed by theme from its headline: operating (networks, optics, contracts, capacity, products, results), market commentary (share price, ratings, analysts) or other.","cites":["S12"],"rows":vel_rows},
]

ue = {"metrics":[
  {"key":"incremental_margin","label":"Incremental operating margin, Network Infrastructure, Q3 2026 against Q3 2025","value":"23.7%","kind":"derived","formula":"(216 - 143) / (2,158 - 1,850)","cites":["S1"]},
  {"key":"incremental_margin","label":"Incremental operating margin, Network Infrastructure, first nine months of 2026 against 2025","value":"18.5%","kind":"derived","formula":"(503 - 372) / (6,024 - 5,314)","cites":["S1"]},
  {"key":"incremental_margin","label":"Incremental gross margin, Network Infrastructure, Q3 2026 against Q3 2025","value":"32.1%","kind":"derived","formula":"(889 - 790) / (2,158 - 1,850)","cites":["S1"]},
  {"key":"capex_to_sales","label":"Group capital spending to group net sales, first nine months of 2026","value":"3.3%","kind":"derived","formula":"476 / 14,402","cites":["S1"]},
  {"key":"capex_to_sales","label":"Group capital spending to group net sales, Q3 2026","value":"3.76%","kind":"derived","formula":"194 / 5,154","cites":["S1"]},
  {"key":"incremental_roic","label":"After-tax gain in comparable operating profit over capital spending plus working capital build, first nine months of 2026","value":"~13.1%","kind":"estimate","formula":"(1,340 - 1,024) x (1 - 0.26) / (476 + 1,315); group basis, assumed tax rate from Nokia's ~26% comparable rate, same-period capital","cites":["S1"]},
  {"key":"customer_funding","label":"Rise in contract liabilities as a share of the inventory build, first nine months of 2026","value":"18.3%","kind":"derived","formula":"(1,682 - 1,562) / 654","cites":["S1"]},
  {"key":"other","label":"Group net cash from operating activities over capital spending, first nine months of 2026","value":"53.4%","kind":"derived","formula":"254 / 476","cites":["S1"]},
  {"key":"other","label":"Additional working capital Nokia plans to invest in 2026 to secure supply","value":"EUR 400 million","kind":"reported","formula":"","cites":["S1"]}],
 "absorption":[
  {"scenario":"Segment sales -10% against Q3 2026, profit falls at the 23.7% incremental margin","sales":"EUR 1,942.2 million","net_income":"EUR 164.9 million","margin":"8.5% (est.)","kind":"estimate"},
  {"scenario":"Segment sales -20% against Q3 2026, profit falls at the 23.7% incremental margin","sales":"EUR 1,726.4 million","net_income":"EUR 113.7 million","margin":"6.6% (est.)","kind":"estimate"},
  {"scenario":"Gross margin back to the Q3 2025 level of 42.7% on Q3 2026 sales, costs held","sales":"EUR 2,158 million","net_income":"EUR 248.4 million","margin":"11.5% (est.)","kind":"estimate"}],
 "verdict":"Nokia's network unit turns growth into profit at a reasonable rate but has not yet reached the margins it promises. The incremental operating margin was 23.7% in the third quarter and 18.5% over nine months, while the segment margin of 10.0% sits below the 13% to 17% target for 2028. Plant is not the constraint: group capital spending ran at 3.3% of sales. Working capital is: EUR 1,315 million went into it in nine months, and operating cash flow covered only 53.4% of capital spending. Our estimate of the after-tax return on the extra capital is about 13.1%. No cost of capital appears in the sources, so this briefing makes no accretion claim.",
 "cites":["S1","S3"]}

take = {"position":"We think Nokia has become a real supplier to the AI build through its optical and IP networks, with orders running ahead of sales; the open question is margin and cash, because gross margin fell on the product ramp and the growth is being funded with inventory rather than customer money.",
 "basis":"AI & Cloud sales up 126% and AI & Cloud order intake up 118% in the third quarter; EUR 2.8 billion and EUR 1.5 billion of AI & Cloud orders in the second and third quarters; a Network Infrastructure operating margin of 10.0% against a target of 13% to 17% by 2028; EUR 654 million of inventory added in nine months. This is market intelligence, not investment advice.",
 "confidence":"moderate",
 "personas":[
  {"persona":"hyperscale_procurement","implication":"Supply sets the delivery date. Nokia's customers are already placing longer-term orders, and Dell'Oro says major optical vendors are accepting orders for fulfilment in 2028. Buyers who need capacity in 2027 should secure allocations early and ask how much of it depends on the San Jose fab ramp and the Chandler lease, both still ahead.","cites":["S2","S13"]},
  {"persona":"institutional_investors","implication":"The 2027 test is whether 25% to 30% growth in Optical and IP Networks arrives with a better gross margin than the third quarter's 41.2%, which Nokia expects to recover in the fourth quarter. Watch cash conversion as well: the 2026 free cash flow assumption fell to 35% to 55% of comparable operating profit because of the working capital build.","cites":["S1"]},
  {"persona":"competing_vendors","implication":"Ciena and Nokia hold over 85 percent of disaggregated open line systems, and Nokia's IP Networks grew 45% in the quarter, led by AI & Cloud. Switching and optics rivals should expect Nokia to compete hard for position inside the data center, where it is still building presence, while its own gross margin absorbs the cost of new-product ramps.","cites":["S1","S13"]}]}

change_view = [
 {"title":"Gross margin does not recover","text":"Nokia expects segment gross margin to recover in the fourth quarter from scale and pricing. If it stays near the third quarter's 41.2%, operating leverage alone has to carry the margin toward the 13% to 17% target, and on our estimate a 10% fall in segment sales at the third quarter's incremental margin would take the operating margin from 10.0% to about 8.5%."},
 {"title":"Orders slow as supply catches up","text":"Today supply, not demand, sets the market size, and customers order years ahead to secure it. If capacity loosens in 2027 and cloud buyers stop ordering so far ahead, AI & Cloud order intake, up 118% in the third quarter, would slow, and the inventory Nokia has built would weigh on cash."},
 {"title":"The inventory build goes stale","text":"Nokia added EUR 654 million of inventory in nine months and plans an additional EUR 400 million of working capital this year. If optical product generations turn over faster than expected, part of that stock could lose value, and free cash flow, already negative EUR 205 million over nine months, would stay weak into 2027."},
]

watch = [
 {"when":"End of 2026, Infinera integration","date":"2026-12-31","estimated":False,"trigger":"Completion of the Infinera integration, one year ahead of plan, with EUR 200 million of net synergies.","cites":["S1"]},
 {"when":"28 January 2027, fourth-quarter and full year 2026 results","date":"2027-01-28","estimated":False,"trigger":"Whether comparable operating profit lands above the midpoint of the EUR 2.1 billion to EUR 2.6 billion range, and whether Network Infrastructure gross margin recovers from 41.2%.","cites":["S1","S5"]},
 {"when":"4 February 2027, EU AI gigafactory tender","date":"2027-02-04","estimated":False,"trigger":"Lot 1 deadline of the EuroHPC AI Gigafactory tender that AI Gigafactory Northern, with Nokia as network supplier, plans to bid in.","cites":["S15"]},
 {"when":"Early 2027, Chandler campus","date":"2027-03-31","estimated":True,"trigger":"Start of Nokia's leased indium phosphide capacity at the NXP Chandler campus in Arizona, subject to regulatory approvals.","cites":["S2"]},
 {"when":"22 April 2027, first-quarter 2027 report","date":"2027-04-22","estimated":False,"trigger":"First read on 2027 growth against the 25% to 30% Nokia expects for its combined Optical and IP Networks businesses.","cites":["S1","S5"]},
]

spec = {
 "company_uid":"cmp_0c23a8bf29a191f1",
 "title":"Nokia: the AI network order book is full; the margin is not yet",
 "subtitle":"Third-quarter 2026 sales to AI & Cloud customers rose 126% and Network Infrastructure grew 17%, but segment gross margin slipped to 41.2% and inventory is funding the growth.",
 "punchline":"AI and cloud orders are arriving faster than Nokia can ship them, so the question for its network business is no longer demand but margin and cash: gross margin fell and inventory is funding the growth.",
 "tier":"standard","as_of":"2026-12-03","byline":"Faraday Intelligence",
 "thesis":"Nokia has turned its optical and IP businesses into a real supplier to the AI build. Sales to AI & Cloud customers rose 126% in the third quarter of 2026, orders keep running ahead of sales, and Nokia expects its combined Optical and IP Networks to grow 25% to 30% in 2027. The weak points are gross margin, which fell on new-product ramps, and cash: the growth is being funded with inventory, not customer money.",
 "logo":None,
 "tiles":[
  {"value":"EUR 631 million","label":"Sales to AI & Cloud customers, third quarter of 2026, up 126% year over year","cites":["S1"]},
  {"value":"EUR 2,158 million","label":"Network Infrastructure net sales, third quarter of 2026, up 17% reported and 15% at constant currency","cites":["S1"]},
  {"value":"23.7%","label":"Incremental operating margin of Network Infrastructure, third quarter of 2026 against 2025","cites":["S1"]},
  {"value":"25% to 30%","label":"Growth Nokia expects in 2027 for its combined Optical and IP Networks businesses","cites":["S1"]}],
 "sections":sections,"figures":figures,"take":take,"unit_economics":ue,"change_view":change_view,"watch":watch,
 "sources":sources,"derived":derived,
 "change_log":"v1, 2026-12-03: spec written from BL4 evidence pack 39966e47-0be9-4e03-a10e-6aa5d508b15f and SEC EDGAR Form 6-K documents fetched 2026-12-03."}
json.dump(spec, open(f"{d}/spec.json","w"), ensure_ascii=False, indent=1)
print("ok")
