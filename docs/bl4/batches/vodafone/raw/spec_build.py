import json, sys
d = sys.argv[1]
E = "https://www.sec.gov/Archives/edgar/data/839923/"
def P(text, cites): return {"text": text, "cites": cites}
def D(value, formula, inputs): return {"value": value, "formula": formula, "inputs": [{"value": v, "source": s} for v, s in inputs]}
def ident(value, raw, src): return D(value, raw.replace(",", ""), [(raw, src)])

sources = [
 ("S1","Vodafone Group H1 FY27 results (Form 6-K)",E+"000165495426009641/a4345c.htm","2026-11-10","VRF","H1 FY27 group and segment results, Business, data centres, cash flow, net debt, ROCE, guidance, portfolio"),
 ("S2","Vodafone Q1 FY27 trading update (Form 6-K)",E+"000165495426006907/a9477n.htm","2026-07-27","VRF","Q1 revenue by quarter, Business digital services, Safaricom guidance impact"),
 ("S3","Vodafone FY26 preliminary results (Form 6-K)",E+"000165495426004689/a9489d.htm","2026-05-12","VRF","FY26 revenue, capital additions, Business growth, strategy, Skaylink, Vantage Towers, ROCE"),
 ("S4","Vodafone Q3 FY26 trading update (Form 6-K)",E+"000165495426000933/a7811rtst.htm","2026-02-05","VRF","Q3 FY26 revenue"),
 ("S5","Vodafone completes the acquisition of Skaylink (Form 6-K)",E+"000165495425014031/a8403l.htm","2025-12-17","VRF","Skaylink consideration; subsea cable capacity"),
 ("S6","Vodafone sells stake in VodafoneZiggo to Liberty Global (Form 6-K)",E+"000165495426001340/a5448t.htm","2026-02-18","VRF","Sale terms, valuation multiples, Ziggo Group listing, services agreement"),
 ("S7","Vodafone Greece and PPC Group proposed fibre JV (Form 6-K)",E+"000165495426005835/a6552h.htm","2026-06-10","VRF","Greek fibre joint venture heads of terms; PPC investment plan"),
 ("S8","OXG secures new shareholder and funding (Form 6-K)",E+"000165495426009252/a0228b.htm","2026-10-30","VRF","Societe Generale 50% shareholding in OXG"),
 ("S9","VodafoneThree investor briefing (Form 6-K)",E+"000165495426008837/a0757y.htm","2026-10-08","VRF","UK network plan, AI-ready 5G standalone, UK targets"),
 ("S10","Vodafone Executive Committee changes (Form 6-K)",E+"000165495426010316/a6807f.htm","2026-12-03","VRF","Leadership changes; group scale"),
 ("S11","AT&T third-quarter 2026 results release (Form 8-K exhibit 99.1)","https://www.sec.gov/Archives/edgar/data/732717/000073271726000370/t-3q2026exhibit991.htm","2026-10-21","VRF","Peer: revenue and growth"),
 ("S12","Verizon third-quarter 2026 results release (Form 8-K exhibit 99)","https://www.sec.gov/Archives/edgar/data/732712/000073271226000049/a2026q3exhibit99.htm","2026-10-26","VRF","Peer: revenue and growth; AWS AI infrastructure agreement"),
 ("S13","T-Mobile US third-quarter 2026 results release (Form 8-K exhibit 99.1)","https://www.sec.gov/Archives/edgar/data/1283699/000128369926000128/tmus09302026ex991.htm","2026-10-28","VRF","Peer: total revenues and growth"),
 ("S14","Faraday evidence pack: Vodafone, distinct headlines per month, tier-weighted","faraday:evidence-pack/dfa9ae75-7f53-4349-8178-9fc830711d87","2026-12-05","VRF","Weighted signal velocity (counts only)"),
 ("S15","Converge Digest: Deutsche Telekom raises outlook as fiber gains and AI targets take shape","https://convergedigest.com/deutsche-telekom-q3-2026-fiber-ai-outlook/","2026-11-06","SRC","Peer: Deutsche Telekom Q3 2026 revenue, growth, AI targets"),
 ("S16","Telecom Review Africa: Orange's Africa and Middle East business fuels strong H1 2026 results","https://www.telecomreviewafrica.com/articles/telecom-operators/29046-oranges-africa-and-middle-east-business-fuels-strong-h1-2026-results/","2026-07-30","SRC","Peer: Orange H1 2026 revenue and growth"),
 ("S17","Converge Digest: VodafoneThree to trial Nokia AI-RAN on NVIDIA","https://convergedigest.com/vodafonethree-nokia-ai-ran-nvidia-uk-trial/","2026-11-18","SRC","AI-RAN trial scope and what was not disclosed"),
 ("S18","Data Center Dynamics: Vodafone to triple Safaricom's data center footprint to 35MW","https://www.datacenterdynamics.com/en/news/vodafone-to-triple-safaricoms-data-center-footprint-to-35mw/","2026-11-27","SRC","Safaricom data centre plan"),
 ("S19","Connecting Africa: Vodafone, Cassava, Elsewedy Electric unveil $1B Egypt data center project","https://www.connectingafrica.com/data-centers/vodafone-cassava-elsewedy-electric-unveil-1b-egypt-data-center-project","2026-09-09","SRC","Egypt data centre project"),
 ("S20","Capacity Media: Vodafone's Express Capacity launch targets fast AI delivery","https://capacityglobal.com/news/vodafones-express-capacity-launch-targets-fast-ai-delivery/","2026-10-16","SRC","Express Capacity data centre connectivity launch"),
 ("S21","Telecompaper: Vodafone, Ionos withdraw from consortium with Hochtief to build AI gigafactory","https://www.telecompaper.com/news/vodafone-ionos-withdraw-from-consortium-with-hochtief-to-build-ai-figafactory-report--1590973","2026-12-04","SRC","Withdrawal from AI gigafactory consortium (citing Handelsblatt)"),
 ("S22","Light Reading: Vodafone is sold on AI-RAN but not yet on need for GPUs","https://www.lightreading.com/5g/vodafone-is-sold-on-ai-ran-but-not-yet-on-need-for-gpus","2026-11-17","SRC","AI-RAN chip evaluation in Malaga"),
]
sources = [dict(zip(["id","title","url","date","tier","used_for"], s)) for s in sources]

S14ops = "8.40 + 5.20 + 19.85 + 7.25 + 9.20 + 10.00 + 21.00 + 16.80 + 59.30 + 40.00 + 42.40"
S14mkt = "0.00 + 1.80 + 0.00 + 0.60 + 0.85 + 1.80 + 1.80 + 2.45 + 0.60 + 3.50 + 3.80"
S14tot = "11.60 + 11.20 + 22.25 + 9.05 + 13.65 + 13.00 + 40.00 + 33.65 + 84.50 + 65.50 + 75.00"
v14 = lambda s: [(x.strip(), "S14") for x in s.split("+")]
derived = [
 D("€723 million","6451 - 5728",[("6,451","S1"),("5,728","S1")]),
 D("€2,244 million","21853 - 19609",[("21,853","S1"),("19,609","S1")]),
 D("32.2%","(6451 - 5728) / (21853 - 19609)",[("6,451","S1"),("5,728","S1"),("21,853","S1"),("19,609","S1")]),
 D("48.1%","(2058 - 1347) / (5427 - 3950)",[("2,058","S1"),("1,347","S1"),("5,427","S1"),("3,950","S1")]),
 D("€57 million","6053 - 5996",[("6,053","S1"),("5,996","S1")]),
 D("€52 million","2191 - 2139",[("2,191","S1"),("2,139","S1")]),
 D("15.2%","3320 / 21853",[("3,320","S1"),("21,853","S1")]),
 D("18.0%","7291 / 40461",[("7,291","S3"),("40,461","S3")]),
 D("18.6%","(3320 - 2800) / 2800",[("3,320","S1"),("2,800","S1")]),
 D("€3,131 million","6451 - 3320",[("6,451","S1"),("3,320","S1")]),
 D("€2,928 million","5728 - 2800",[("5,728","S1"),("2,800","S1")]),
 D("6.9%","(6451 - 3320) / (5728 - 2800) - 1",[("6,451","S1"),("3,320","S1"),("5,728","S1"),("2,800","S1")]),
 D("1.91","6354 / 3320",[("6,354","S1"),("3,320","S1")]),
 D("~7.2%","((6451 - 5728) - (4492 - 4095)) * (1 - 0.233) * 2 / 6957",[("6,451","S1"),("5,728","S1"),("4,492","S1"),("4,095","S1"),("23.3%","S1"),("6,957","S1")]),
 D("€10,224 million","19609 - 9385",[("19,609","S1"),("9,385","S2")]),
 D("€11,559 million","21853 - 10294",[("21,853","S1"),("10,294","S2")]),
 D("€10,400 million","40461 - 19609 - 10452",[("40,461","S3"),("19,609","S1"),("10,452","S4")]),
 D("€20,760.4 million","21853 * 0.95",[("21,853","S1")]),
 D("€6,099.0 million","6451 - 21853 * 0.05 * (6451 - 5728) / (21853 - 19609)",[("6,451","S1"),("21,853","S1"),("5,728","S1"),("19,609","S1")]),
 D("29.4%","(6451 - 21853 * 0.05 * (6451 - 5728) / (21853 - 19609)) / (21853 * 0.95)",[("6,451","S1"),("21,853","S1"),("5,728","S1"),("19,609","S1")]),
 D("€5,358.4 million","6451 - 21853 * 0.05",[("6,451","S1"),("21,853","S1")]),
 D("25.8%","(6451 - 21853 * 0.05) / (21853 * 0.95)",[("6,451","S1"),("21,853","S1")]),
 D("€21,415.9 million","21853 * 0.98",[("21,853","S1")]),
 D("€6,013.9 million","6451 - 21853 * 0.02",[("6,451","S1"),("21,853","S1")]),
 D("28.1%","(6451 - 21853 * 0.02) / (21853 * 0.98)",[("6,451","S1"),("21,853","S1")]),
 D("63.1%",f"({S14ops}) / ({S14tot})", v14(S14ops) + v14(S14tot)),
 D("4.5%",f"({S14mkt}) / ({S14tot})", v14(S14mkt) + v14(S14tot)),
]
for v, raw, s in [("€9,385 million","9,385","S2"),("€10,452 million","10,452","S4"),("€10,294 million","10,294","S2"),
                  ("€2,748 million","2,748","S1"),("€2,980 million","2,980","S1"),("€2,816 million","2,816","S1"),("€2,807 million","2,807","S1"),
                  ("€2,932 million","2,932","S1"),("€3,519 million","3,519","S1"),("€3,320 million","3,320","S1"),("€2,800 million","2,800","S1"),
                  ("€6,354 million","6,354","S1"),("€21,853 million","21,853","S1"),("€6,451 million","6,451","S1"),("€18,409 million","18,409","S1"),
                  ("€7,291 million","7,291","S3"),("€703 million","703","S1"),("€456 million","456","S1"),("€667 million","667","S1"),
                  ("€562 million","562","S1"),("€949 million","949","S1"),("€971 million","971","S1"),("€2,276 million","2,276","S1"),
                  ("€25,411 million","25,411","S1"),("$23,584 million","23,584","S13")]:
    derived.append(ident(v, raw, s))

sections = [
 {"heading":"The demand evidence: where AI reaches Vodafone","kicker":"AI and sovereign-cloud demand reaches Vodafone through its business customers and a handful of small data centres, not through hyperscale capacity contracts.","paragraphs":[
  P("Vodafone Business is where the AI build shows up first. Business service revenue grew 5.8% on an organic basis in the first half of the 2027 financial year, the six months to September 2026, and 6.6% in the second quarter, which Vodafone calls its best-ever growth. The driver is digital services: Vodafone reported double-digit growth in digital services in Europe, and in the first quarter it named strong demand for its SaaS, IoT and cloud and security products, together with the build-up of specialist sales teams. Its FY26 results described the group's products and services as critical enablers of the Artificial Intelligence revolution, alongside demand for trusted, secure, sovereign and resilient services.",["S1","S2","S3"]),
  P("The hyperscaler relationships are partnerships rather than capacity sales. In the half, Vodafone was announced as the exclusive telecom partner for AWS' sovereign cloud solution in Germany, launched an AI concierge for small businesses in partnership with Google, and extended its managed cyber security services from Germany to Portugal, Ireland and Romania. Its own risk language lists strategic partnerships with Microsoft and Google among the arrangements it expects to benefit from. In December 2025 it completed the purchase of Skaylink, a cloud, digital transformation and security specialist, for €175 million, to accelerate professional and managed services, cloud and security in Germany and across Europe. In Germany, Business service revenue grew 3.7% organically on SaaS and cloud and security demand while core connectivity stayed under pressure.",["S1","S3","S5"]),
  P("Vodafone also builds and runs data centres of its own, but at small scale and mostly in its emerging markets. In September 2026 Vodafone Türkiye launched its sixth data centre, with an initial 4MW of capacity scaling to 20MW, selling storage, cloud computing, connectivity, managed services and cyber security to business and public sector customers; Business service revenue in Türkiye grew 40.0% on an organic basis, helped by data centre usage. The group says it is making targeted investments in data centres in Egypt, Kenya and Türkiye. Data Center Dynamics reported that Vodafone will triple Safaricom's data center capacity in Kenya and Ethiopia to 35MW, a plan complicated by the Kenyan court challenge to Vodacom's majority stake. In Egypt, Vodafone Business signed an agreement with Cassava Technologies and Elsewedy Electric for a data center project whose total investments are projected to reach $1 billion upon completion, according to Connecting Africa.",["S1","S18","S19"]),
  P("On the connectivity side, the products are capacity between sites. Vodafone has capacity on more than 70 subsea cable systems, and in October 2026 it launched Express Capacity, which Capacity Media framed as a bid to serve cloud providers and AI infrastructure developers racing to scale capacity across Europe. It has kept out of compute itself: Telecompaper, citing Handelsblatt, reported that Vodafone and the cloud and hosting provider Ionos have withdrawn from the consortium formed with Hochtief to build an AI gigafactory in Europe. Vodafone sells the network, the security and the sovereign wrapper around other companies' compute, not the compute itself.",["S5","S20","S21"]),
  P("None of these disclosures carries a minimum purchase commitment, and the large numbers attached to them are ceilings. The AWS role is described as an exclusive partnership with no value disclosed. The Egypt figure is the total investment projected upon completion for a project shared by three partners, not Vodafone's own spend. The Izmir site is 4MW today, and 20MW is a scaling plan. Against a group that reported €21.9 billion of revenue in the half, Vodafone's direct data centre business is small, and the company reports the growth rate of its digital services but not their revenue in euros.",["S1","S19"]),
 ]},
 {"heading":"The numbers","kicker":"Revenue rose 11.4% in the half, largely through consolidation; organic growth was 5.8% in service revenue and 6.4% in Adjusted EBITDAaL.","paragraphs":[
  P("Total revenue rose 11.4% to €21.9 billion in the first half of FY27 (H1 FY26: €19.6 billion), lifted by the consolidation of Safaricom, VodafoneThree and Telekom Romania and held back by foreign exchange. Service revenue grew 12.8% to €18.4 billion and 5.8% on an organic basis, with growth in every segment. Adjusted EBITDAaL, Vodafone's main profit measure, rose 12.6% to €6.5 billion and 6.4% organically, and the margin improved 0.5 percentage points on an organic basis to 29.5%. The statutory result went the other way: a loss of €3.6 billion, after a €4.85 billion impairment in Germany driven mainly by interest rates and a €2.2 billion write-down of UK deferred tax assets, partly offset by a €3.0 billion gain on the Safaricom transaction.",["S1"]),
  P("The second quarter was the stronger one. Adjusted EBITDAaL was €3,519 million in the second quarter against €2,932 million in the first, a margin of 30.4% against 28.5%, as Safaricom's results were consolidated from 1 July. Organic Adjusted EBITDAaL growth was 6.2% in the first quarter and 6.5% in the second, after 2.3% in each of the two quarters before. On our arithmetic from the half-year and quarterly releases, revenue was €10,294 million in the first quarter and €11,559 million in the second, against €9,385 million and €10,224 million a year earlier.",["S1","S2","S4"]),
  P("The segments diverge sharply. Germany, 30% of group service revenue, grew service revenue 0.4% organically while Adjusted EBITDAaL fell 3.2% on an organic basis, including a c. 2.0 percentage point impact from a legal provision on historical broadband price increases; its margin slipped to 35.3% from 36.5%. The UK grew service revenue 0.9% and Adjusted EBITDAaL 5.9% organically as merger synergies began to land. Africa carried the group: service revenue grew 13.4% organically and Adjusted EBITDAaL 18.0%, with the margin up 3.8 percentage points to 37.9%. Türkiye grew service revenue 32.8% on an organic basis, a measure that strips out hyperinflation accounting.",["S1"]),
  P("Management raised its FY27 guidance. Adjusted EBITDAaL is now expected at €13.2 to €13.4 billion and Adjusted free cash flow at €2.8 to €3.0 billion, up from €13.0 to €13.3 billion and €2.6 to €2.9 billion set in July; the new ranges imply organic growth of 7% and 21% at the mid-points. They include a nine-month Safaricom contribution of €1.1 billion of Adjusted EBITDAaL. For comparison, FY26 closed with revenue of €40.5 billion, Adjusted EBITDAaL of €11.4 billion and Adjusted free cash flow of €2.6 billion. The medium-term ambition is double-digit organic growth in Adjusted free cash flow, with capital intensity held broadly stable at about 18% of revenue.",["S1","S2","S3"]),
 ]},
 {"heading":"Unit economics: a strong margin on growth, a weak return on capital","kicker":"Each extra euro of revenue in the half brought 32 cents of Adjusted EBITDAaL, but the group still spends 15% to 18% of revenue on capital additions and earns a pre-tax return of 6.7% on capital employed.","paragraphs":[
  P("The incremental economics are good. Revenue rose by €2,244 million between the two half-years and Adjusted EBITDAaL by €723 million, an incremental margin of 32.2% against a 29.2% base, so growth lifted the blended margin to 29.5%. In Africa, where Safaricom's consolidation adds revenue and profit together, the incremental margin was 48.1%. In Germany it was negative: revenue rose €57 million while Adjusted EBITDAaL fell €52 million, which is the arithmetic behind the impairment.",["S1"]),
  P("Capital is the heavy side of the model. Capital additions were €3,320 million in the half, up 18.6% from €2,800 million and equal to 15.2% of revenue; in FY26 they were €7,291 million, 18.0% of revenue, in line with the group's stated capital intensity of about 18%. Africa's additions rose to €703 million from €456 million and the UK's to €667 million from €562 million, while Germany's eased to €949 million from €971 million. Measured the way Vodafone sets its UK targets, as Adjusted EBITDAaL less capital additions, operating free cash flow was €3,131 million in the half against €2,928 million, up 6.9%.",["S1","S3"]),
  P("Cash generation is seasonal and the half shows it. Inflow from operating activities rose 24.8% to €6,354 million, covering capital additions 1.91 times, but working capital absorbed €2,276 million and Adjusted free cash flow was an outflow of €440 million, an improvement of €143 million on the prior year. Net debt rose to €33,473 million from €25,411 million at the end of March, mainly because of €6,957 million of acquisitions and disposals: the €5,019 million buyout of the remaining 49% of VodafoneThree, the €1,379 million purchase of an additional 15% stake in Safaricom and €537 million of Safaricom net debt brought onto the balance sheet.",["S1"]),
  P("Returns have not kept pace. Pre-tax return on capital employed for the controlled operations was 6.7% for the 12 months to September, down from 7.2%, and the post-tax return including associates and joint ventures was 4.5%. On our estimate, the annualised after-tax gain in adjusted operating profit between the two halves, measured as Adjusted EBITDAaL less depreciation and amortisation of owned assets, is about 7.2% of the €6,957 million spent on acquisitions in the half. Much of that spend bought out minority holders, which lifts profit attributable to shareholders but not Adjusted EBITDAaL, so the estimate understates the return to owners. Vodafone discloses a cost of debt of about 3% but no group cost of capital. For the UK, where the £11 billion network plan sits, its own target is a return on capital employed exceeding the cost of capital by FY32 and materially above it by FY34.",["S1","S9"]),
 ]},
 {"heading":"Capacity and the value chain: where Vodafone plays","kicker":"Vodafone increasingly holds towers and new fibre through partly owned vehicles, and keeps the customer relationship, the radio network and the enterprise services on its own books.","paragraphs":[
  P("The towers and much of the new fibre now sit in vehicles Vodafone does not fully own. Vantage Towers, 44.7% owned, grew revenue 7.1% to €689 million in the half, adding 1,210 net new tenancies and 343 new macro sites, which took its tenancy ratio to 1.57x; it paid Vodafone €100 million of dividends, down from €156 million. In Germany, the OXG fibre joint venture has passed 1.1 million homes and has construction orders in place for 3.6 million households, and in October 2026 Societe Generale completed the purchase of a 50% shareholding in it, securing a committed funding partner. In Greece, Vodafone agreed heads of terms with the utility PPC for a potential 50:50 wholesale fibre joint venture covering more than 1.6 million homes; PPC's own plan carries a €24 bn investment programme that extends to data center infrastructure. In South Africa, Vodacom's open access fibre joint venture Maziv provides fibre connectivity to 3.2 million households.",["S1","S7","S8"]),
  P("Where Vodafone does spend its own capital is the radio and fixed network. VodafoneThree, wholly owned since the £4.3 billion buyout, is executing a 10-year £11 billion plan to build a next-generation 5G standalone, AI-ready network, targeting 99% 5G standalone population coverage by 2030. In Germany the 5G standalone network covers over 94% of the population and the gigabit broadband footprint 31.5 million households. How much AI enters the radio network is still open: VodafoneThree plans to test Nokia's AI-native RAN software on the NVIDIA Aerial RAN computer, first in a lab and then at selected sites, with no dates, site counts or commercial decision disclosed, according to Converge Digest, and Light Reading reported that Vodafone is investigating different network chips for AI-RAN at a Malaga facility.",["S1","S9","S17","S22"]),
  P("Two scaled platforms carry the enterprise and AI-adjacent demand. Vodafone runs over 260 million IoT connections, and Germany alone connected a further 5.5 million IoT devices in the half, driven by the automotive sector. And its reach is broad: around 380 million mobile and broadband customers, with networks in 17 countries.",["S1","S10"]),
 ]},
 {"heading":"The wallet: what Vodafone captures","kicker":"","paragraphs":[
  P("Vodafone does not publish revenue by infrastructure layer or a figure for AI-related sales, so the wallet below is built from what it does publish and leaves the AI line unsized. The passive layer it captures mostly through equity: Vantage Towers' €689 million of half-year revenue, and the homes passed or covered by its fibre joint ventures. The connectivity layer is its own €18.4 billion of half-year service revenue. The data centre layer is counted in megawatts, not euros: 4MW at the new Izmir site scaling to 20MW, and the plan reported by Data Center Dynamics to take Safaricom's capacity to 35MW. Nothing in the disclosures suggests that capacity is built to host large AI training clusters.",["S1","S18"]),
 ]},
 {"heading":"Against the peer set","kicker":"","paragraphs":[
  P("We compare Vodafone with two European and three US operators, grouped by home market because their growth drivers differ. Deutsche Telekom grew third-quarter revenue 7.5% to €31.102bn, or 5.5% organically, with T-Mobile US its largest earnings contributor; Orange grew first-half revenue 3.5% to EUR 20.9 billion. In the US, AT&T's third-quarter revenue rose 5.3% to $32.3 billion, Verizon's 1.5% to $34.3 billion and T-Mobile US's total revenues 7.4%. Vodafone's reported 11.4% leads the group but is mostly consolidation; its 5.8% organic service revenue growth sits close to Deutsche Telekom's 5.5% organic revenue growth. Periods differ, T-Mobile US is consolidated inside Deutsche Telekom, and growth bases mix reported and organic.",["S1","S11","S12","S13","S15","S16"]),
  P("The peers also show how differently operators are monetising the AI build. Verizon signed an agreement valued at $2.0+ billion with AWS to scale distributed compute for agentic and generative AI workloads, and says technology leaders are choosing its fiber network for the next generation of AI infrastructure. Deutsche Telekom has set targets for AI-related revenue and is expanding Industrial AI Cloud capacity at T-Systems. Vodafone's equivalent disclosures are partnerships and small sovereign data centres without contract values, which leaves it less exposed than Verizon or Deutsche Telekom to AI infrastructure demand, and less dependent on it.",["S12","S15"]),
 ]},
 {"heading":"Market dynamics","kicker":"Coverage of Vodafone rose sharply from July, and it was operating news, data centres, AI-RAN and partnerships, rather than share-price commentary.","paragraphs":[
  P("Faraday's evidence pack holds 678 distinct headlines on Vodafone for the twelve months to December. Weighted by source, the monthly signal rose from 11.60 in January to 40.00 in July and peaked at 84.50 in September, before 65.50 in October and 75.00 in November. Operating themes carried 63.1% of the weighted signal from January to November and market commentary only 4.5%. Only 15 of the 627 headlines in that window came from Vodafone itself or a newswire; 604 came from named trade and business publishers, so the signal reflects how the trade press reads Vodafone rather than how Vodafone markets itself.",["S14"]),
  P("The September peak coincides with the Egypt data centre agreement and the Izmir opening, and the November reading with the Safaricom data centre plan and the VodafoneThree AI-RAN trial. The data centre subplot is visible in the Business growth rate, not yet in the group's revenue mix.",["S14","S17","S18","S19"]),
  P("The one market price for Vodafone infrastructure in the period came from its own disposal. The €1.0 billion cash consideration for its 50% of VodafoneZiggo valued that business at 7.1x EV to CY2025 Adjusted EBITDA and 14.2x operating free cash flow, and Vodafone keeps a 10% stake in the enlarged Ziggo Group, which Liberty Global intends to list in Amsterdam in 2027. Vodafone will also provide services, including brand licensing, to VodafoneZiggo with expected charges of €625 million over the next 10 years.",["S6","S1"]),
  P("Two governance and legal points bear on the business-customer thesis. Marika Auramo, who as CEO of Vodafone Business drove what the group calls a period of growth acceleration with recent record results, is leaving, and Guillaume Boutin takes a new role as Chief Products & Platforms Officer with product management for consumer and business customers in his remit. And the Safaricom transaction remains contested: Kenya's High Court declared it null and void in September 2026, and the Court of Appeal in Nairobi ordered the prevailing status quo maintained pending its determination.",["S10","S1"]),
 ]},
]

figures = [
 {"type":"agreements_timeline","title":"Deals, partnerships and capacity steps, December 2025 to November 2026","caption":"Each row starts in the month Vodafone or the cited publisher reported it. Values are as disclosed; the Egypt figure is the total projected investment for a three-partner project and the data centre megawatts include plans. Only the VodafoneZiggo services agreement has a stated term.",
  "cites":["S1","S5","S6","S7","S8","S17","S18","S19"],"rows":[
  {"who":"Skaylink acquisition","date":"2025-12","value":"€175 million","note":"Cloud, digital transformation and security specialist; completed in December 2025","start":None,"end":None,"kind":"acquisition"},
  {"who":"VodafoneZiggo sale agreed","date":"2026-02","value":"€1.0 billion in cash and a 10% stake in Ziggo Group","note":"Valued VodafoneZiggo at 7.1x EV to CY2025 Adjusted EBITDA; completed at the end of July 2026","start":None,"end":None,"kind":"divestment"},
  {"who":"Greece fibre joint venture with PPC","date":"2026-06","value":"Heads of terms for a 50:50 joint venture","note":"Combined networks cover more than 1.6 million homes; subject to due diligence and approvals","start":None,"end":None,"kind":"partnership"},
  {"who":"Safaricom control","date":"2026-06","value":"KES 204 billion (€1.4 billion) for 15% from the Government of Kenya","note":"Shareholding raised to 55%; consolidated from July; under legal challenge","start":None,"end":None,"kind":"acquisition"},
  {"who":"VodafoneThree buyout","date":"2026-07","value":"£4.3 billion (€5.0 billion)","note":"Buyout of the 49% held by CK Hutchison; Vodafone now owns 100%","start":None,"end":None,"kind":"acquisition"},
  {"who":"VodafoneZiggo services agreement","date":"2026-07","value":"€625 million over 10 years","note":"Brand licensing and other services after the sale; term runs ten years from completion","start":"2026-07","end":"2036-07","kind":"contract"},
  {"who":"Izmir sovereign data centre","date":"2026-09","value":"4MW initial, scaling to 20MW","note":"Vodafone Türkiye's sixth data centre","start":None,"end":None,"kind":"capex"},
  {"who":"Egypt data centre project","date":"2026-09","value":"$1 billion total projected investment (ceiling)","note":"With Cassava Technologies and Elsewedy Electric","start":None,"end":None,"kind":"partnership"},
  {"who":"OXG funding partner","date":"2026-10","value":"50% shareholding acquired by Societe Generale","note":"Committed funding for the German fibre build","start":None,"end":None,"kind":"partnership"},
  {"who":"VodafoneThree AI-RAN trial","date":"2026-11","value":"No value disclosed","note":"Nokia software on NVIDIA hardware; lab, then selected sites","start":None,"end":None,"kind":"trial"},
  {"who":"Safaricom data centre expansion","date":"2026-11","value":"Capacity to triple to 35MW","note":"Kenya and Ethiopia","start":None,"end":None,"kind":"capex"},
 ]},
 {"type":"financials","title":"Vodafone Group revenue and Adjusted EBITDAaL, by quarter","caption":"EUR millions. Vodafone's financial year ends 31 March, so Q1 FY27 is April to June 2026. Second- and fourth-quarter revenue is Faraday arithmetic (half year or full year less the reported quarters); Adjusted EBITDAaL is as reported per quarter. Safaricom is consolidated from July 2026.",
  "labels":{"series":{"sales":"Revenue","net_income":"Adjusted EBITDAaL"},"margin":"Adjusted EBITDAaL margin"},
  "cites":["S1","S2","S3","S4"],"rows":[
  {"period":"Q1 FY26","sales":"€9,385 million","net_income":"€2,748 million"},
  {"period":"Q2 FY26","sales":"€10,224 million","net_income":"€2,980 million"},
  {"period":"Q3 FY26","sales":"€10,452 million","net_income":"€2,816 million"},
  {"period":"Q4 FY26","sales":"€10,400 million","net_income":"€2,807 million"},
  {"period":"Q1 FY27","sales":"€10,294 million","net_income":"€2,932 million"},
  {"period":"Q2 FY27","sales":"€11,559 million","net_income":"€3,519 million"},
 ]},
 {"type":"unit_economics_bridge","title":"From margin to capital: the unit economics bridge","caption":"Left: Adjusted EBITDAaL margin on the base, on the increment and blended, first halves of FY26 and FY27. Centre: capital additions against inflow from operating activities, first half of FY27. Right: Adjusted EBITDAaL (in the net income column) under three scenarios (estimates).",
  "method":"Revenue, Adjusted EBITDAaL and capital additions from the H1 FY27 results. Absorption cuts revenue 5% with Adjusted EBITDAaL falling at the half's 32.2% incremental margin, cuts revenue 5% with costs held, or cuts revenue 2% with costs held.",
  "labels":{"funding":"Operating cash flow","series":{"sales":"Revenue","net_income":"Adjusted EBITDAaL"},"margin":"Adjusted EBITDAaL margin"},
  "cites":["S1"],"rows":[
  {"panel":"margin","label":"H1 FY26, base","value":"29.2%","kind":"reported"},
  {"panel":"margin","label":"Year-over-year increment","value":"32.2%","kind":"derived"},
  {"panel":"margin","label":"H1 FY27, blended","value":"29.5%","kind":"reported"},
  {"panel":"capital","role":"capex","label":"Capital additions, H1 FY27","value":"€3,320 million","kind":"reported"},
  {"panel":"capital","role":"funding","label":"Inflow from operating activities, H1 FY27","value":"€6,354 million","kind":"reported"},
  {"panel":"absorption","label":"H1 FY27, actual","sales":"€21,853 million","net_income":"€6,451 million","margin":"29.5%","kind":"reported"},
 ]},
 {"type":"where_they_play","title":"Where Vodafone plays around a data center campus","caption":"Vodafone sells the connectivity into and between data centres, the enterprise services on top, and a small number of its own sovereign sites; compute, power and cooling belong to others.",
  "cites":["S1","S5","S7","S20","S21"],"rows":[
  {"area":"carrier_longhaul","role":"plays","label":"Subsea and long-haul capacity","note":"Capacity on more than 70 subsea cable systems."},
  {"area":"campus_backbone","role":"plays","label":"Data centre connectivity","note":"Express Capacity, launched for cloud providers and AI infrastructure developers scaling across Europe."},
  {"area":"meet_me","role":"plays","label":"Sovereign cloud access","note":"Exclusive telecom partner for AWS' sovereign cloud solution in Germany."},
  {"area":"building_shell","role":"plays","label":"Own sovereign data centres","note":"Sixth site opened in Izmir at 4MW, scaling to 20MW; investments in Egypt and Kenya."},
  {"area":"main_distribution","role":"plays","label":"Managed cloud, SaaS and security","note":"Skaylink bought for €175 million; Germany Business grew 3.7% organically on these services."},
  {"area":"compute","role":"adjacent","label":"Hyperscaler and AI compute","note":"Owned by cloud providers; Vodafone left a Hochtief-led AI gigafactory consortium, Telecompaper reported."},
  {"area":"power_train","role":"adjacent","label":"Power","note":"Not a Vodafone business; its Greek fibre partner PPC plans a €24 bn programme including data center infrastructure."},
  {"area":"cooling","role":"adjacent","label":"Cooling and plant","note":"Supplied by data centre operators and equipment vendors."},
 ]},
 {"type":"profit_pool","title":"Where Vodafone's infrastructure revenue sits, and what AI demand changes","caption":"Vodafone's own figures, first half of FY27, plus one reported plan; not a market size. Passive here is towers and fibre held through joint ventures, active/system is Vodafone's connectivity services, and the grey layer is data centres and digital services.",
  "method":"Vantage Towers revenue is the joint venture's (Vodafone owns 44.7%); fibre rows are homes passed or covered. Data centre rows are megawatts; the Safaricom row is a plan reported by Data Center Dynamics. Digital services revenue is not disclosed in euros and is left unsized.",
  "labels":{"layers":{"passive":"Towers and fibre (joint ventures)","active_system":"Connectivity services","compute":"Data centres and digital services"},"shift":"AI and sovereign-cloud demand","per_unit_head":"Data centre megawatts"},
  "cites":["S1","S5","S7","S8","S18"],"rows":[
  {"layer":"passive","item":"Vantage Towers revenue, H1 FY27","value":"€689 million","unit":"EUR","kind":"reported","cpo_effect":"Tenancy ratio rose to 1.57x on 1,210 net new tenancies; Vodafone earns this through dividends, €100 million in the half"},
  {"layer":"passive","item":"OXG fibre joint venture, homes passed (Germany)","value":"1.1 million","unit":"homes","kind":"reported","cpo_effect":"Societe Generale's 50% shareholding gives the build a committed funding partner"},
  {"layer":"passive","item":"Greece fibre joint venture with PPC, homes covered (proposed)","value":"1.6 million","unit":"homes","kind":"reported","cpo_effect":""},
  {"layer":"active_system","item":"Group service revenue, H1 FY27","value":"€18,409 million","unit":"EUR","kind":"reported","cpo_effect":"AI and sovereign-cloud demand lifts Business digital services; Business service revenue grew 5.8% organically, the same rate as the group"},
  {"layer":"compute","item":"Izmir data centre, initial capacity","value":"4MW","unit":"MW","kind":"reported","cpo_effect":"Sovereign storage, cloud, managed services and security for business and public sector customers"},
  {"layer":"compute","item":"Izmir data centre, planned capacity","value":"20MW (company plan, est.)","unit":"MW","kind":"company_estimate","cpo_effect":""},
  {"layer":"compute","item":"Safaricom data centres, planned capacity","value":"35MW (company plan, est.)","unit":"MW","kind":"company_estimate","cpo_effect":"Reported plan to triple capacity in Kenya and Ethiopia"},
  {"layer":"compute","item":"Skaylink cloud and security specialist, purchase price","value":"€175 million","unit":"EUR","kind":"reported","cpo_effect":"Adds professional, managed, cloud and security services"},
  {"layer":"compute","item":"Vodafone Business digital services revenue","value":"Not disclosed: Vodafone reports growth rates only","unit":"EUR","kind":"unsized","cpo_effect":"Double-digit growth in Europe, but no revenue base to size the AI share"},
 ]},
 {"type":"peers","title":"Peers by home market","caption":"Latest reported period for each company. Layers here are home markets: European operators and US operators. Growth is year over year in each company's reporting currency; Deutsche Telekom's bar is reported growth with its organic figure marked. Periods differ and T-Mobile US is consolidated within Deutsche Telekom, so the comparison is not like for like.",
  "method":"Vodafone: total revenue, half year to September 2026. Deutsche Telekom (Converge Digest) and Orange (Telecom Review Africa) are secondary reports of company results. AT&T, Verizon and T-Mobile US from their third-quarter 2026 releases.",
  "labels":{"layers":{"passive":"European operators","active_system":"US operators"}},
  "cites":["S1","S11","S12","S13","S15","S16"],"rows":[
  {"company":"Vodafone","segment":"Whole company","layer":"passive","currency":"EUR","growth":11.4,"growth_basis":"reported","revenue":"€21.9 billion","note":"First half of FY27; organic service revenue growth 5.8%"},
  {"company":"Deutsche Telekom","segment":"Whole company","layer":"passive","currency":"EUR","growth":5.5,"growth_basis":"organic","revenue":"€31.102bn","note":"Third quarter of 2026; 7.5% reported"},
  {"company":"Orange","segment":"Whole company","layer":"passive","currency":"EUR","growth":3.5,"growth_basis":"reported","revenue":"EUR 20.9 billion","note":"First half of 2026"},
  {"company":"T-Mobile US","segment":"Whole company","layer":"active_system","currency":"USD","growth":7.4,"growth_basis":"reported","revenue":"$23,584 million","note":"Third quarter of 2026; consolidated by Deutsche Telekom"},
  {"company":"AT&T","segment":"Whole company","layer":"active_system","currency":"USD","growth":5.3,"growth_basis":"reported","revenue":"$32.3 billion","note":"Third quarter of 2026"},
  {"company":"Verizon","segment":"Whole company","layer":"active_system","currency":"USD","growth":1.5,"growth_basis":"reported","revenue":"$34.3 billion","note":"Third quarter of 2026"},
 ]},
]
vel = json.load(open(f"{d}/raw/velocity.json"))["rows"]
figures.append({"type":"signal_velocity","title":"Signal velocity, weighted","caption":"Tier-weighted operating signal against tier-weighted market commentary, per month, January to November 2026; raw distinct-headline counts in the data table. December is excluded because the window holds only its first days.",
  "method":"Each distinct headline is weighted by source tier: issuer or partner release, SEC filing or newswire 1.0, named trade or business publisher 0.6, social, aggregator or stock-commentary site 0.25. Each is classed by theme from its headline: operating (networks, data centres, contracts, spectrum, satellite, products, results), market commentary (share price, ratings, analysts, stakes) or other.",
  "cites":["S14"],"rows":[{"month":x["month"],"raw":x["raw"],"weighted":x["weighted"],"by_theme":{"operating":x["operating"],"market":x["market"],"other":x["other"]}} for x in vel]})

ue = {"metrics":[
  {"key":"incremental_margin","label":"Incremental Adjusted EBITDAaL margin, Group, H1 FY27 against H1 FY26","value":"32.2%","kind":"derived","formula":"(6,451 - 5,728) / (21,853 - 19,609)","cites":["S1"]},
  {"key":"incremental_margin","label":"Incremental Adjusted EBITDAaL margin, Africa, H1 FY27 against H1 FY26 (includes Safaricom consolidation)","value":"48.1%","kind":"derived","formula":"(2,058 - 1,347) / (5,427 - 3,950)","cites":["S1"]},
  {"key":"capex_to_sales","label":"Capital additions to revenue, H1 FY27","value":"15.2%","kind":"derived","formula":"3,320 / 21,853","cites":["S1"]},
  {"key":"capex_to_sales","label":"Capital additions to revenue, FY26","value":"18.0%","kind":"derived","formula":"7,291 / 40,461","cites":["S3"]},
  {"key":"incremental_roic","label":"Annualised after-tax gain in Adjusted EBITDAaL less owned depreciation and amortisation, over acquisitions and disposals spend, H1 FY27","value":"~7.2%","kind":"estimate","formula":"((6,451 - 5,728) - (4,492 - 4,095)) x (1 - 0.233) x 2 / 6,957; tax at the 23.3% adjusted effective rate; half-year gain doubled; same-period capital","cites":["S1"]},
  {"key":"other","label":"Pre-tax return on capital employed (controlled), 12 months to September 2026","value":"6.7%","kind":"reported","formula":"","cites":["S1"]},
  {"key":"other","label":"Operating free cash flow (Adjusted EBITDAaL less capital additions), H1 FY27","value":"€3,131 million","kind":"derived","formula":"6,451 - 3,320","cites":["S1"]},
  {"key":"other","label":"Adjusted free cash flow, H1 FY27","value":"€440 million outflow","kind":"reported","formula":"","cites":["S1"]},
 ],
 "absorption":[
  {"scenario":"Revenue -5% against H1 FY27, Adjusted EBITDAaL falls at the 32.2% incremental margin","sales":"€20,760.4 million","net_income":"€6,099.0 million","margin":"29.4% (est.)","kind":"estimate"},
  {"scenario":"Revenue -5% against H1 FY27, costs held","sales":"€20,760.4 million","net_income":"€5,358.4 million","margin":"25.8% (est.)","kind":"estimate"},
  {"scenario":"Revenue -2% against H1 FY27 (digital services stall), costs held","sales":"€21,415.9 million","net_income":"€6,013.9 million","margin":"28.1% (est.)","kind":"estimate"},
 ],
 "verdict":"Vodafone turns growth into profit well at the margin but earns a thin return on the capital behind it. The incremental Adjusted EBITDAaL margin was 32.2% against a 29.2% base, and capital additions ran at 15.2% of revenue in the half, below the 18.0% of FY26. The weak point is return: pre-tax return on capital employed was 6.7%, down from 7.2%, and our estimate of the annualised after-tax return on the half's acquisition spend is about 7.2%. Vodafone states a cost of debt of about 3% but no group cost of capital, so this briefing makes no accretion claim; the proof would be the UK target of a return above the cost of capital by FY32.",
 "cites":["S1","S3"]}

take = {"position":"We read Vodafone as a European and African connectivity company whose exposure to AI infrastructure is real but small: AI and sovereign-cloud demand is lifting Vodafone Business and a few owned data centres, while the investment case still rests on Germany's turnaround, UK synergies, Africa's growth and cash conversion.",
 "basis":"Vodafone Business organic service revenue up 5.8% in the first half of FY27 and 6.6% in the second quarter; a sixth sovereign data centre at 4MW scaling to 20MW; FY27 guidance raised to €13.2 to €13.4 billion of Adjusted EBITDAaL and €2.8 to €3.0 billion of Adjusted free cash flow; an incremental margin of 32.2% against a pre-tax return on capital employed of 6.7%. This is market intelligence, not investment advice.",
 "confidence":"moderate",
 "personas":[
  {"persona":"hyperscale_procurement","implication":"In its markets, Vodafone is a partner for sovereign cloud and connectivity rather than a capacity landlord. It is the exclusive telecom partner for AWS' sovereign cloud in Germany and is adding small sovereign sites, such as Izmir at 4MW scaling to 20MW, and a reported plan to take Safaricom to 35MW. Buyers needing in-country capacity in Türkiye, Kenya or Egypt should ask for firm delivery dates and minimum terms, which none of the announcements disclose.","cites":["S1","S18"]},
  {"persona":"institutional_investors","implication":"The FY27 test is cash, not AI. Guidance implies 21% organic growth in Adjusted free cash flow at the mid-point, from a first half that was an outflow of €440 million. Watch the second-half working capital reversal, the Safaricom appeal behind €1.1 billion of guided Adjusted EBITDAaL, and whether pre-tax return on capital employed recovers from 6.7%.","cites":["S1","S2"]},
  {"persona":"competing_vendors","implication":"Vodafone's own network capital goes mainly to the UK, where VodafoneThree is building a 5G standalone, AI-ready network under a 10-year £11 billion plan. Its AI-RAN stance is open: it plans to trial Nokia software on NVIDIA hardware while evaluating other network chips in Malaga, so radio vendors can still compete on cost and power per site rather than on GPU attach.","cites":["S9","S17","S22"]},
 ]}

change_view = [
 {"title":"Business growth fades with its leader","text":"Vodafone Business reached 6.6% organic growth in the second quarter, its best ever, and the executive who led it is leaving. If digital services growth stalls, our estimate is that a 2% revenue shortfall with costs held would cut half-year Adjusted EBITDAaL from €6,451 million to about €6,013.9 million, a margin of 28.1% against 29.5%, and would remove the one part of the story tied to AI demand."},
 {"title":"Kenya unwinds Safaricom","text":"The FY27 guidance includes a nine-month Safaricom contribution of €1.1 billion of Adjusted EBITDAaL. Kenya's High Court declared the acquisition null and void in September 2026 and the case is before the Court of Appeal. An adverse final ruling would take that contribution out of the numbers and reopen the data centre plan for Safaricom."},
 {"title":"Germany keeps sliding","text":"Germany is 30% of group service revenue and its Adjusted EBITDAaL fell 3.2% organically in the half, after a €4.85 billion impairment. On our estimate, a 5% fall in group revenue with costs held would take the half-year Adjusted EBITDAaL margin from 29.5% to about 25.8%, which shows how little room the fixed-cost base leaves if the German turnaround stalls."},
]

watch = [
 {"when":"1 January 2027, Executive Committee changes take effect","date":"2027-01-01","estimated":False,"trigger":"Marika Auramo leaves as CEO of Vodafone Business and Guillaume Boutin takes on product management for business customers; watch whether Business growth holds through the handover.","cites":["S10"]},
 {"when":"3 February 2027, interim dividend paid","date":"2027-02-03","estimated":False,"trigger":"Payment of the interim dividend of 2.306 eurocents per share, up 2.5%, in line with the progressive dividend policy.","cites":["S1"]},
 {"when":"Early February 2027, Q3 FY27 trading update","date":"2027-02-04","estimated":True,"trigger":"Whether Vodafone Business keeps growing above 6% organically after the second quarter's 6.6%, and whether Germany's organic service revenue returns to growth. Last year's update came on 5 February.","cites":["S1","S4"]},
 {"when":"Mid-May 2027, FY27 preliminary results","date":"2027-05-11","estimated":True,"trigger":"Delivery against Adjusted EBITDAaL of €13.2 to €13.4 billion and Adjusted free cash flow of €2.8 to €3.0 billion, and any disclosure of digital services or data centre revenue in euros. Last year's results came on 12 May.","cites":["S1","S3"]},
 {"when":"2027, Ziggo Group listing","date":None,"estimated":True,"trigger":"Liberty Global intends to list Ziggo Group in Amsterdam, which would put a market price on Vodafone's 10% stake.","cites":["S6"]},
]

spec = {"company_uid":"cmp_84bc7eaa45ea2645",
 "title":"Vodafone: AI reaches the business line, not the balance sheet",
 "subtitle":"Vodafone Business grew 5.8% organically in the first half of FY27 and a sixth sovereign data centre opened, but connectivity, Africa and cash conversion still drive the numbers.",
 "punchline":"AI demand reaches Vodafone through business customers and small sovereign data centres, not hyperscale deals. The shares still turn on cash: Germany, UK synergies, Africa and a guided 21% rise in free cash flow.",
 "tier":"standard","as_of":"2026-12-05","byline":"Faraday Intelligence",
 "thesis":"Vodafone is a connectivity company that the AI build touches at the edges. AI and sovereign-cloud demand arrives through Vodafone Business, whose organic service revenue grew 5.8% in the half and 6.6% in the second quarter, and through small owned data centres in Türkiye, Egypt and Kenya. The money still comes from networks: organic Adjusted EBITDAaL rose 6.4% and guidance went up, but returns on capital remain thin at 6.7%.",
 "logo":None,
 "tiles":[
  {"value":"5.8%","label":"Vodafone Business organic service revenue growth, first half of FY27; 6.6% in the second quarter, its best ever","cites":["S1"]},
  {"value":"4MW to 20MW","label":"Initial and planned capacity of Vodafone's sixth sovereign data centre, opened in Izmir, Türkiye, in September 2026","cites":["S1"]},
  {"value":"32.2%","label":"Incremental Adjusted EBITDAaL margin, first half of FY27 against a year earlier, on a 29.2% base","cites":["S1"]},
  {"value":"€2.8 to €3.0 billion","label":"Upgraded FY27 guidance for Adjusted free cash flow, implying 21% organic growth at the mid-point","cites":["S1"]}],
 "sections":sections,"figures":figures,"take":take,"unit_economics":ue,"change_view":change_view,"watch":watch,
 "sources":sources,"derived":derived,
 "change_log":"v1, 2026-12-05: spec written from BL4 evidence pack dfa9ae75-7f53-4349-8178-9fc830711d87 and SEC EDGAR Form 6-K and 8-K documents fetched 2026-12-05."}
json.dump(spec, open(f"{d}/spec.json","w"), ensure_ascii=False, indent=1)
print("ok")
