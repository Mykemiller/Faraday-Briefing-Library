import json, sys
d = sys.argv[1]
E = "https://www.sec.gov/Archives/edgar/data/1513845/"
def P(text, cites): return {"text": text, "cites": cites}
def D(value, formula, inputs): return {"value": value, "formula": formula, "inputs": [{"value": v, "source": s} for v, s in inputs]}
def ident(value, raw, src): return D(value, raw.replace(",", ""), [(raw, src)])

sources = [
 ("S1","Nebius third quarter 2026 results release (Form 6-K exhibit 99.1)",E+"000110465926126008/tm2629571d1_ex99-1.htm","2026-11-12","VRF","Q3 2026 financial statements, capex, cash flow, balance sheet"),
 ("S2","Nebius letter to shareholders, third quarter 2026 (Form 6-K exhibit 99.2)",E+"000110465926126008/tm2629571d1_ex99-2.htm","2026-11-12","VRF","Backlog, prepayments, pricing, guidance, capacity, financing"),
 ("S3","Nebius second quarter 2026 results release (Form 6-K exhibit 99.1)",E+"000110465926094568/tm2622968d1_ex99-1.htm","2026-08-12","VRF","Q2 2026 revenue, operating loss, adjusted EBITDA"),
 ("S4","Nebius letter to shareholders, second quarter 2026 (Form 6-K exhibit 99.2)",E+"000110465926094568/tm2622968d1_ex99-2.htm","2026-08-12","VRF","Q2 deal terms, prepayment share, per-MW pricing"),
 ("S5","Nebius first quarter 2026 results release (Form 6-K exhibit 99.1)",E+"000110465926059872/tm2614392d1_ex99-1.htm","2026-05-13","VRF","Q1 2026 revenue and operating loss; Pennsylvania site"),
 ("S6","Nebius letter to shareholders, first quarter 2026 (Form 6-K exhibit 99.2)",E+"000110465926059872/tm2614392d1_ex99-2.htm","2026-05-13","VRF","Owned share of contracted power"),
 ("S7","Nebius fourth quarter and full year 2025 results release (Form 6-K exhibit 99.1)",E+"000110465926013946/tm266173d1_ex99-1.htm","2026-02-12","VRF","Q4 2025 and 2025 revenue and operating loss"),
 ("S8","Nebius shareholder letter, fourth quarter 2025 (Form 6-K exhibit 99.2)",E+"000110465926013946/tm266173d1_ex99-2.htm","2026-02-12","VRF","First Microsoft tranche delivery"),
 ("S9","Nebius letter to shareholders, third quarter 2025 (Form 6-K exhibit 99.2)",E+"000110465925109806/tm2530882d1_ex99-2.htm","2025-11-11","VRF","Microsoft and first Meta contract values"),
 ("S10","Nebius signs new AI infrastructure agreement with Meta (Form 6-K exhibit 99.1)",E+"000110465926027886/tm268879d1_ex99-1.htm","2026-03-16","VRF","Second Meta agreement terms"),
 ("S11","Nebius secures $3.5 billion senior secured facility with Citi (Form 6-K exhibit 99.1)",E+"000110465926117978/tm2628078d1_ex99-1.htm","2026-10-22","VRF","Citi facility size, tenor and pricing"),
 ("S12","CoreWeave third quarter 2026 results release (Form 8-K exhibit 99.1)","https://www.sec.gov/Archives/edgar/data/1769628/000176962826000461/coreweave3q26earningspress.htm","2026-11-10","VRF","Peer: revenue and backlog"),
 ("S13","Microsoft first quarter fiscal 2027 results release (Form 8-K exhibit 99.1)","https://www.sec.gov/Archives/edgar/data/789019/000119312526436122/msft-ex99_1.htm","2026-10-28","VRF","Peer: Azure revenue and growth"),
 ("S14","Amazon third quarter 2026 results release (Form 8-K exhibit 99.1)","https://www.sec.gov/Archives/edgar/data/1018724/000101872426000038/amzn-20260930xex991.htm","2026-10-29","VRF","Peer: AWS revenue and growth"),
 ("S15","Alphabet third quarter 2026 results release (Form 8-K exhibit 99.1)","https://www.sec.gov/Archives/edgar/data/1652044/000165204426000080/googexhibit991q32026.htm","2026-10-28","VRF","Peer: Google Cloud revenue and growth"),
 ("S16","Oracle first quarter fiscal 2027 results release (Form 8-K exhibit 99.1)","https://www.sec.gov/Archives/edgar/data/1341439/000119312526387905/orcl-ex99_1.htm","2026-09-10","VRF","Peer: cloud infrastructure revenue and growth"),
 ("S17","Applied Digital fiscal first quarter 2027 results release (Form 8-K exhibit 99.1)","https://www.sec.gov/Archives/edgar/data/1144879/000114487926000057/apldq127earningsrelease.htm","2026-10-07","VRF","Peer: revenue and growth"),
 ("S18","Faraday evidence pack: Nebius, distinct headlines per month, tier-weighted","faraday:evidence-pack/d9c28d9c-c56a-410f-86da-d38e2970b064","2026-12-03","VRF","Weighted signal velocity (counts only)"),
 ("S19","247 Wall St.: Nebius sinks 13% as Baird and BofA slash price targets over data center delays","https://247wallst.com/investing/2026/11/13/nebius-sinks-13-as-baird-and-bofa-slash-price-targets-over-data-center-delays-coreweave-tumbles-11-nvidia-falls-4/","2026-11-13","SRC","Share reaction and analyst price-target cuts"),
 ("S20","TechCrunch: Nebius tests the neocloud playbook with $40 billion in planned spending","https://techcrunch.com/2026/11/12/nebius-tests-the-neocloud-playbook-with-40-billion-in-planned-spending/","2026-11-12","SRC","Trade read of the financing model"),
 ("S21","FuelCellsWorks: Bloom Energy says first fuel cell power block ready at Nebius New Jersey data center","https://fuelcellsworks.com/2026/10/26/clean-energy/bloom-energy-says-first-fuel-cell-power-block-ready-at-nebius-new-jersey-data-center","2026-10-26","SRC","Vineland fuel-cell power"),
 ("S22","Converge Digest: AI infrastructure stocks slide as selloff hits networking, optics, neoclouds","https://convergedigest.com/ai-infrastructure-stocks-networking-neocloud-selloff-october-30-2026/","2026-10-30","SRC","Sector selloff; Microsoft third-party delivery delays"),
 ("S23","St. Louis Public Radio: watchdog says data center tax breaks will cost Missouri schools $2.3 billion over 20 years","https://www.stlpr.org/government-politics-issues/2026-11-30/watchdog-group-says-data-center-tax-breaks-will-cost-missouri-schools-2-3-billion-over-20-years","2026-11-30","SRC","Missouri Project Redbird scrutiny"),
]
sources = [dict(zip(["id","title","url","date","tier","used_for"], s)) for s in sources]

derived = [
 D("56.4%","(465.8 + 5.2) / (980.8 - 146.1)",[("465.8","S1"),("5.2","S1"),("980.8","S1"),("146.1","S1")]),
 D("21.6%","(50.4 + 130.2) / (980.8 - 146.1)",[("50.4","S1"),("130.2","S1"),("980.8","S1"),("146.1","S1")]),
 D("57.6%","(465.8 - 236.2) / (980.8 - 582.3)",[("465.8","S1"),("236.2","S3"),("980.8","S1"),("582.3","S3")]),
 D("56.8%","(50.4 + 175.9) / (980.8 - 582.3)",[("50.4","S1"),("175.9","S3"),("980.8","S1"),("582.3","S3")]),
 D("5.1%","50.4 / 980.8",[("50.4","S1"),("980.8","S1")]),
 D("-89.1%","130.2 / 146.1",[("130.2","S1"),("146.1","S1")]),
 D("-30.2%","175.9 / 582.3",[("175.9","S3"),("582.3","S3")]),
 D("786.4%","15430.7 / 1962.1",[("15,430.7","S1"),("1,962.1","S1")]),
 D("744.3%","7300.4 / 980.8",[("7,300.4","S1"),("980.8","S1")]),
 D("9.0 times","27 / 3.0",[("27 billion","S2"),("3.0","S2")]),
 D("3.4 times","((40 + 45) / 2) / ((12 + 13) / 2)",[("40","S2"),("45 billion","S2"),("12","S2"),("13 billion","S2")]),
 D("5.9%","(831.5 + 79.9) / 15430.7",[("831.5","S1"),("79.9","S1"),("15,430.7","S1")]),
 D("0.7%","(361.7 - 253.5) / 15430.7",[("361.7","S1"),("253.5","S1"),("15,430.7","S1")]),
 D("50.7%","7829.0 / 15430.7",[("7,829.0","S1"),("15,430.7","S1")]),
 D("27.4%","4231.1 / 15430.7",[("4,231.1","S1"),("15,430.7","S1")]),
 D("$9,409.2 million","1445.5 + 7963.7",[("1,445.5","S1"),("7,963.7","S1")]),
 D("$1,577.5 million","275.5 + 1302.0",[("275.5","S1"),("1,302.0","S1")]),
 D("$655.8 million","980.8 - 325",[("980.8","S1"),("325 million","S2")]),
 D("12.6%","(980.8 - 325 - 582.3) / 582.3",[("980.8","S1"),("325 million","S2"),("582.3","S3")]),
 D("$14,190.8 million","187.5 + 14003.3",[("187.5","S1"),("14,003.3","S1")]),
 D("$4,127.7 million","24.5 + 4103.2",[("24.5","S1"),("4,103.2","S1")]),
 D("12.9 times","38.7 / 3.0",[("38.7 billion","S2"),("3.0","S2")]),
 D("$1,037.9 million","3000 - 1962.1",[("3.0","S2"),("1,962.1","S1")]),
 D("168.2%","(3661 - 1365) / 1365",[("3,661","S12"),("1,365","S12")]),
 D("3.7 times","3661 / 980.8",[("3,661","S12"),("980.8","S1")]),
 D("$33.2 billion","33165 / 1000",[("$33,165","S13")]),
 D("8.5 times","86.75 / 10.25",[("86.75","S18"),("10.25","S18")]),
 D("48.7%","42.25 / 86.75",[("42.25","S18"),("86.75","S18")]),
 D("66.6%","57.05 / 85.65",[("57.05","S18"),("85.65","S18")]),
 D("$471.0 million","465.8 + 5.2",[("465.8","S1"),("5.2","S1")]),
 D("$834.7 million","980.8 - 146.1",[("980.8","S1"),("146.1","S1")]),
 D("$911.4 million","831.5 + 79.9",[("831.5","S1"),("79.9","S1")]),
 D("$882.7 million","980.8 * 0.9",[("980.8","S1")]),
 D("$47.7 million","980.8 * 0.1 - 50.4",[("980.8","S1"),("50.4","S1")]),
 D("5.4%","(980.8 * 0.1 - 50.4) / (980.8 * 0.9)",[("980.8","S1"),("50.4","S1")]),
 D("$14.9 million","50.4 - 354.7 * 0.1",[("50.4","S1"),("354.7","S1")]),
 D("1.52%","(50.4 - 354.7 * 0.1) / 980.8",[("50.4","S1"),("354.7","S1"),("980.8","S1")]),
 D("$274.6 million","325 - 50.4",[("325 million","S2"),("50.4","S1")]),
 D("41.9%","(325 - 50.4) / (980.8 - 325)",[("325 million","S2"),("50.4","S1"),("980.8","S1")]),
 D("$327.8 million","3761.8 - 3434.0",[("3,761.8","S1"),("3,434.0","S1")]),
]
for v, raw, s in [("$50.4 million","50.4","S1"),("$175.9 million","175.9","S3"),("$5.2 million","5.2","S1"),
                  ("$37.5 million","37.5","S1"),("$112.5 million","112.5","S1"),("$49.5 million","49.5","S1"),
                  ("$354.7 million","354.7","S1"),("$15,430.7 million","15,430.7","S1"),("$1,962.1 million","1,962.1","S1"),
                  ("$5,553.3 million","5,553.3","S1"),("$19,341.9 million","19,341.9","S1"),("$7,829.0 million","7,829.0","S1"),
                  ("$4,231.1 million","4,231.1","S1"),("$3,761.8 million","3,761.8","S1"),("$3,434.0 million","3,434.0","S1"),
                  ("$273.0 million","273.0","S1"),("$3,661 million","3,661","S12")]:
    derived.append(ident(v, raw, s))

sections = [
 {"heading":"The order book","kicker":"Demand is no longer the constraint: customers have committed more than $12 billion since July, prepay more of each deal and pay more per megawatt.","paragraphs":[
  P("Nebius ended September 2026 with remaining performance obligations of $38.7 billion, up 3% from $37.5 billion at the end of June. Since the start of the third quarter, customers have committed over $12 billion in contract value, on what the company calls its strongest terms to date. Two anchor contracts sit behind the backlog. Microsoft's, announced in September 2025, was valued between $17.4 billion and $19.4 billion. Meta's second agreement, signed in March 2026, is a five-year deal for $12 billion of dedicated capacity starting early 2027, plus a commitment to buy up to $15 billion of further capacity, for a contract value of up to approximately $27 billion.",["S2","S9","S10"]),
  P("The terms moved in Nebius's favour during the year. On second-quarter deals, roughly 70% included prepayments, covering 50-60% of the associated capital spending. On third-quarter agreements, prepayments covered more than 100% of it, more than 90% of contract value carried a prepayment, and annual contract value per megawatt exceeded $25 million, up from more than $20 million. Prices rose on average more than 20% per GPU-hour against the second quarter. Expected payback on comparable one-to-three-year deals shortened to 1 year and 7 months from 1 year and 10 months. That is the company's revenue-basis calculation, which covers operating and capital costs but leaves out the prepayment benefit.",["S2","S4"]),
  P("Nebius has also started to let the market price its spare capacity. Reserve auctions cleared more than 15% above its reserve price, live spot prices at times exceeded its on-demand rate, and three- to six-month clusters are priced at more than twice the reserved rate. New multi-year customers in the quarter included Databricks, Datadog, Palantir, Snowflake and Cognition. That broadens a book that had leaned on two hyperscale buyers.",["S2"]),
  P("One headline metric is being retired. Annualized run-rate revenue reached $6.4 billion at the end of September, up 113% from $3.0 billion in June, but the company now says ARR is no longer the right measure of its business and points investors to revenue and pre-tax earnings instead. It had guided to ARR of $7-9 billion by December; it now expects ARR to exceed $7 billion for the month of February, a shift of about two months.",["S2"]),
 ]},
 {"heading":"The numbers","kicker":"Third-quarter revenue rose 571% and operating income turned positive for the first time in the series, but about a third of the quarter's revenue will not recur.","paragraphs":[
  P("Group revenue was $980.8 million in the third quarter of 2026, up 571% year over year and up 68% on the second quarter. Adjusted EBITDA was $465.8 million, against a loss of $5.2 million a year earlier. The AI cloud business alone earned adjusted EBITDA of $518.2 million on revenue of $973.8 million, a margin of 53.2%, and accounted for approximately 99% of group revenue. Income from operations was $50.4 million, the first positive quarter of the seven in our chart, after a loss of $175.9 million in the second quarter.",["S1","S2","S3"]),
  P("The quarter needs one adjustment. Approximately $325 million of revenue was non-recurring, recognised as Nebius enabled its architecture on partners' capacity under its asset-light model. Without it, revenue would have been about $655.8 million, 12.6% above the second quarter rather than 68%. The bottom line is still a loss: the net loss from continuing operations was $37.5 million, after $112.5 million of interest expense and $49.5 million of induced conversion expense on convertible notes.",["S1","S2"]),
  P("Guidance moved down on revenue and up on spending. Nebius now expects 2026 revenue at the low end of its $3.0-3.4 billion range, with an adjusted EBITDA margin of approximately 40%, and capital expenditures of approximately $27 billion, above its earlier $20-25 billion range. At the low end, the fourth quarter has to deliver about $1,037.9 million of revenue. For 2027 the company guides to revenue of $12-13 billion, approximately four times 2026, and to pre-tax breakeven in the fourth quarter of 2027, calculated after financing costs and on a five-year depreciation life for compute.",["S1","S2"]),
  P("That depreciation assumption matters. Depreciation and amortization was already $354.7 million in the third quarter, 36% of revenue, and it will climb as the $27 billion of 2026 capital comes into service. A shorter useful life for GPUs would push breakeven later, which is why the stress cases below include a 10% rise in depreciation.",["S1","S2"]),
 ]},
 {"heading":"Unit economics: a 56% incremental margin, funded by customers' cash","kicker":"Each extra revenue dollar earned about 56 cents of adjusted EBITDA, and customer prepayments, not profits, are paying for a build that runs at nearly eight times revenue.","paragraphs":[
  P("On the increment the business works. Between the third quarters of 2025 and 2026, revenue rose $834.7 million and adjusted EBITDA $471.0 million, an incremental adjusted EBITDA margin of 56.4%; against the second quarter the figure was 57.6%. At the operating line the year-over-year increment was 21.6%, held down by depreciation on new capacity. The quarter-on-quarter increment reached 56.8%, which lifted the operating margin from -30.2% in the second quarter to 5.1%.",["S1","S3"]),
  P("The capital bill is of a different order. Purchases of property, equipment and intangible assets were $15,430.7 million in the first nine months of 2026, against revenue of $1,962.1 million: capital spending of 786.4% of revenue. In the third quarter alone it was approximately $7.3 billion, or 744.3% of revenue. The full-year guide of approximately $27 billion against revenue at the low end of the $3.0-3.4 billion range is 9.0 times. On the 2027 midpoints, $40-45 billion of capital against $12-13 billion of revenue, the ratio falls to 3.4 times. That ratio, more than the growth rate, is the test of the 2027 plan.",["S1","S2"]),
  P("Returns on that capital are still mostly ahead. Over nine months the gain in adjusted EBITDA, $911.4 million, is about 5.9% of the period's capital spending (our estimate, before depreciation, interest and tax), and the gain in operating income is about 0.7%. Much of the spend is for capacity that is not yet earning: net property and equipment rose from $5,553.3 million at the end of 2025 to $19,341.9 million at the end of September.",["S1"]),
  P("Customers, not profits, are carrying the build. Deferred revenue rose $7,829.0 million in the nine months, equal to 50.7% of capital spending, and the deferred revenue balance reached $9,409.2 million from $1,577.5 million at the end of 2025. Operating cash flow of $4,231.1 million covered 27.4% of capital spending. The third quarter shows the limit of that model. Accounts receivable rose $3,761.8 million while deferred revenue rose $3,434.0 million, so the quarter's prepayments were largely billed rather than collected, and operating cash flow was negative $273.0 million.",["S1"]),
  P("The rest comes from capital markets. In 2026 Nebius raised $5.75 billion of convertible notes in August and approximately $1.0 billion of net proceeds under its at-the-market program in the third quarter, and total debt rose to $14,190.8 million from $4,127.7 million at the end of 2025. It aims to cover 75-85% of 2027 capital spending through advanced prepayments and asset-backed financing. The first asset-backed facility, $775 million at SOFR plus 2.50%, closed in July, and the company counts more than $40 billion of similar committed revenue, including its Microsoft and Meta agreements.",["S1","S2"]),
 ]},
 {"heading":"Capacity and the value chain","kicker":"Nebius's own sites are on time; the slippage is at third-party colocation, which is why the build is moving to owned campuses.","paragraphs":[
  P("Where Nebius relies on third parties, there have been delays. Delivery dates at a number of colocation sites shifted into the first half of 2027. In New Jersey, Nebius now expects to have delivered more than half of the capacity contracted with Microsoft by the end of the year, with the remaining tranches scheduled for 2Q27. The site operator, DataOne, began retiring temporary generation ahead of a move to permanent power, which reset the schedule. Bloom Energy fuel cells are taking over, and Bloom said its first fuel-cell power block at the Vineland site was operational in late October. The market's reaction to the results was sharp: the shares fell 13% as Baird and BofA cut their price targets.",["S2","S19","S21"]),
  P("The company's answer is ownership. Nebius says its owned sites are on time or ahead of schedule and will make up most of the gigawatts it brings to market. Owned capacity was already more than 75% of contracted power in May, when it added a Pennsylvania site of up to 1.2 GW. The new owned sites due to deploy capacity in 2027 are Missouri, Lappeenranta, a second site at Mäntsälä and Alabama, together more than 3 GW at scale, to be delivered over the next 3 to 3.5 years. Contracted power is more than 4 GW today against a year-end target of 5 GW, after a 300 MW expansion took the Missouri site to 1.1 GW.",["S2","S5","S6"]),
  P("The pipeline is also widening. Nebius holds exclusive rights to a planned 100 MW multi-campus project in Alberta targeted for 2027, a 50 MW colocation in South Carolina that will be its eighth US site, and two colocations in India, its first Asia-Pacific sites. The Missouri build has drawn local scrutiny: a watchdog report in November put Nebius's Project Redbird at $1.48 billion and estimated that three data center projects using Missouri's sales tax exemption could cost public schools $2.3 billion over 20 years.",["S2","S23"]),
  P("On the campus, Nebius plays the compute, the GPU rack rows and the storage and inference platform as a full-stack AI cloud, and increasingly the building shell and power train at its owned sites. At colocation sites the shell, the power and the cooling belong to the landlord, and long-haul networks are bought in. Each move to an owned site takes more of the campus, and more of the capital, onto Nebius's balance sheet.",["S2"]),
 ]},
 {"heading":"The wallet: what each layer earns","kicker":"","paragraphs":[
  P("The AI cloud dollars still sit mostly with the full-stack hyperscalers. In their latest quarters AWS took $46.0 billion of revenue, Azure $33.2 billion and Google Cloud $30.7 billion, and Oracle's cloud infrastructure $7.4 billion. The GPU clouds are far smaller: $3,661 million at CoreWeave, $973.8 million at Nebius's AI cloud and $341.9 million at Applied Digital. They are taking share at the margin rather than of the pool: Nebius's AI cloud grew 643% and CoreWeave 168.2%, against 39% to 121% at the hyperscale clouds.",["S2","S12","S13","S14","S15","S16","S17"]),
  P("What changes the wallet is the price per megawatt and who pays for the build. Annual contract value exceeded $25 million per MW on third-quarter deals, against $20-25 million on second-quarter deals, and Nebius has seen a price opportunity in the $40-50 million per MW range for short-term capacity. Because prepayments now cover the associated capital spending on new deals, customers are in effect funding the GPU layer. That moves the risk from Nebius's balance sheet to its delivery schedule.",["S2","S4"]),
 ]},
 {"heading":"Against the peer set","kicker":"","paragraphs":[
  P("Among the GPU clouds, Nebius is growing fastest from the smallest base. Group revenue rose 571%, against 322% at Applied Digital and 168.2% at CoreWeave, whose quarterly revenue of $3,661 million is still 3.7 times Nebius's $980.8 million. CoreWeave reports a revenue backlog of approximately $132.5 billion against Nebius's $38.7 billion of remaining performance obligations, but the measures differ: CoreWeave's backlog adds other amounts to its performance obligations.",["S1","S2","S12","S17"]),
  P("The hyperscale clouds grew more slowly from far larger bases: Oracle's cloud infrastructure 121%, Google Cloud 103%, Azure 48% and AWS 39%. The common thread is a capacity constraint. Microsoft said some third-party deliveries had shifted into the second half of its fiscal year, the same delay Nebius describes from the supplier side.",["S13","S14","S15","S16","S22"]),
 ]},
 {"heading":"Market dynamics","kicker":"Coverage of Nebius rose more than eightfold from January to November, and in November share-price commentary outweighed operating news for the first time.","paragraphs":[
  P("Our weighted signal velocity counts distinct headlines per month, weighted by source tier. It rose from 10.25 in January to 86.75 in November, 8.5 times. Until November, operating news (contracts, capacity and results) led every month; in October it was 66.6% of the weighted total. In November market commentary reached 42.25 against 34.75 for operating news, 48.7% of the total, the first month in which the market theme led.",["S18"]),
  P("The swing follows the share price rather than the business. Nebius fell 10.4% on October 30 in a sector selloff that also hit CoreWeave and the optical suppliers, and fell 13% after the third-quarter results. Our reading is neutral: attention has moved from what Nebius has signed to whether it can deliver and finance it.",["S19","S22"]),
 ]},
]

v = json.load(open(f"{d}/raw/velocity.json"))
vel_rows = [{"month": r["month"], "raw": r["raw"], "weighted": r["weighted"], "by_theme": {"operating": r["operating"], "market": r["market"], "other": r["other"]}} for r in v["rows"]]

figures = [
 {"type":"agreements_timeline","title":"Contracts and financing, September 2025 to October 2026","caption":"Each row starts in the month Nebius announced or closed it. Values are as disclosed; contract values are announced totals, not minimum commitments, and no end date is shown unless the term is stated.","cites":["S2","S5","S8","S9","S10","S11"],"rows":[
  {"who":"Microsoft AI infrastructure agreement","date":"2025-09","value":"$17.4 billion to $19.4 billion","note":"First tranche delivered November 2025; remaining New Jersey tranches now due 2Q27","start":None,"end":None,"kind":"contract"},
  {"who":"Meta, first agreement","date":"2025-11","value":"approximately $3 billion","note":"Five-year term","start":None,"end":None,"kind":"contract"},
  {"who":"Meta, second agreement","date":"2026-03","value":"up to approximately $27 billion","note":"$12 billion of dedicated capacity over five years from early 2027, plus up to $15 billion of further capacity","start":"2027","end":None,"kind":"contract"},
  {"who":"Pennsylvania owned site","date":"2026-05","value":"up to 1.2 GW","note":"Power and land secured for an owned AI factory","start":None,"end":None,"kind":"capex"},
  {"who":"First asset-backed facility","date":"2026-07","value":"$775 million","note":"SOFR plus 2.50%, secured on an investment-grade customer's long-term agreements","start":None,"end":None,"kind":"contract"},
  {"who":"Convertible notes","date":"2026-08","value":"$5.75 billion","note":"Largest single 2026 financing","start":None,"end":None,"kind":"contract"},
  {"who":"Citi senior secured facility","date":"2026-10","value":"$3.5 billion","note":"364-day maturity; Term SOFR plus 2.75%, rising to a maximum of 3.50%","start":"2026-10","end":"2027-10","kind":"contract"},
 ]},
 {"type":"financials","title":"Nebius revenue and operating income, by quarter","caption":"$ millions, GAAP, as reported in each quarter's results release; the line is income or loss from operations. The third quarter of 2026 includes approximately $325 million of non-recurring revenue.","labels":{"series":{"sales":"Revenue","net_income":"Income/(loss) from operations"},"margin":"operating margin"},"cites":["S1","S2","S3","S5","S7"],"rows":[
  {"period":"Q1 2025","sales":50.9,"net_income":-120.3},{"period":"Q2 2025","sales":105.1,"net_income":-111.2},
  {"period":"Q3 2025","sales":146.1,"net_income":-130.2},{"period":"Q4 2025","sales":227.7,"net_income":-234.5},
  {"period":"Q1 2026","sales":399.0,"net_income":-128.0},{"period":"Q2 2026","sales":582.3,"net_income":-175.9},
  {"period":"Q3 2026","sales":980.8,"net_income":50.4}]},
 {"type":"unit_economics_bridge","title":"From margin to capital: the unit economics bridge","caption":"Left: operating margin on the base, on the increment and blended, third quarters. Centre: nine-month capital spending against operating cash flow. Right: operating income (in the net income column) under three stress cases (estimates).","method":"GAAP income from operations and revenue from the third-quarter 2026 release. Capital spending is purchases of property and equipment and intangible assets; funding is net cash from operating activities, continuing operations, nine months. Absorption cuts revenue 10% with costs held fixed, raises quarterly depreciation and amortization by 10%, or removes the approximately $325 million of non-recurring revenue with costs held.","labels":{"funding":"Operating cash flow","series":{"sales":"Revenue","net_income":"Operating income"},"margin":"operating margin"},"cites":["S1","S2"],"rows":[
  {"panel":"margin","label":"Q3 2025, base","value":"-89.1%","kind":"derived"},
  {"panel":"margin","label":"Year-over-year increment","value":"21.6%","kind":"derived"},
  {"panel":"margin","label":"Q3 2026, blended","value":"5.1%","kind":"derived"},
  {"panel":"capital","role":"capex","label":"Capital spending, nine months 2026","value":"$15,430.7 million","kind":"reported"},
  {"panel":"capital","role":"funding","label":"Operating cash flow, nine months 2026","value":"$4,231.1 million","kind":"reported"},
  {"panel":"absorption","label":"Q3 2026, actual","sales":"$980.8 million","net_income":"$50.4 million","margin":"5.1%","kind":"reported"}]},
 {"type":"where_they_play","title":"Where Nebius plays on a data center campus","caption":"Nebius sells the compute and the platform, owns a growing share of its shells and power, and rents the rest from colocation landlords.","cites":["S2"],"rows":[
  {"area":"compute","role":"plays","label":"Nebius AI Cloud","note":"$973.8 million of AI cloud revenue in the third quarter of 2026 at a 53.2% adjusted EBITDA margin."},
  {"area":"rack_row","role":"plays","label":"Dedicated GPU clusters","note":"Annual contract value above $25 million per MW on third-quarter deals."},
  {"area":"storage","role":"plays","label":"Platform and Token Factory inference","note":"Token Factory is approaching a multi-hundred-million-dollar run rate."},
  {"area":"building_shell","role":"plays","label":"Owned data centers","note":"Missouri, Lappeenranta, a second Mäntsälä site and Alabama: more than 3 GW at scale."},
  {"area":"power_train","role":"plays","label":"Contracted power","note":"More than 4 GW contracted; 5 GW targeted by year-end 2026."},
  {"area":"cooling","role":"adjacent","label":"Colocation landlords","note":"Third-party sites, where some deliveries slipped into the first half of 2027."},
  {"area":"carrier_longhaul","role":"adjacent","label":"Long-haul networks","note":"Bought in from carriers."}]},
 {"type":"profit_pool","title":"Where the AI cloud dollars sit, and what prepaid builds change","caption":"Revenue in the named peer set, latest reported quarter, USD; not a market size. In this briefing the passive layer is the GPU clouds and active/system is the full-stack hyperscale clouds. The per-MW rows are Nebius's annual contract value per megawatt.","method":"Reported quarter revenue from each company's release; Oracle's quarter ends 31 August 2026 and Applied Digital's 31 August 2026, the others 30 September 2026. Nebius's row is its AI cloud segment.","labels":{"layers":{"passive":"GPU clouds","active_system":"Full-stack hyperscale clouds","compute":"Nebius pricing"},"shift":"Prepaid builds and owned sites","per_unit_head":"Nebius annual contract value per MW"},"cites":["S2","S4","S12","S13","S14","S15","S16","S17"],"rows":[
  {"layer":"passive","item":"Nebius AI cloud, quarter revenue","value":"$973.8 million","unit":"USD","kind":"reported","cpo_effect":"Prepayments covered more than 100% of associated capex on third-quarter agreements, so customers fund the GPU layer"},
  {"layer":"passive","item":"CoreWeave, quarter revenue","value":"$3,661 million","unit":"USD","kind":"reported","cpo_effect":""},
  {"layer":"passive","item":"Applied Digital, quarter revenue","value":"$341.9 million","unit":"USD","kind":"reported","cpo_effect":""},
  {"layer":"active_system","item":"AWS, quarter revenue","value":"$46.0 billion","unit":"USD","kind":"reported","cpo_effect":""},
  {"layer":"active_system","item":"Microsoft Azure, quarter revenue","value":"$33.2 billion","unit":"USD","kind":"reported","cpo_effect":""},
  {"layer":"active_system","item":"Google Cloud, quarter revenue","value":"$30.7 billion","unit":"USD","kind":"reported","cpo_effect":""},
  {"layer":"active_system","item":"Oracle cloud infrastructure, quarter revenue","value":"$7.4 billion","unit":"USD","kind":"reported","cpo_effect":""},
  {"layer":"compute","item":"Second-quarter 2026 deals","value":"$20-25 million","unit":"USD per MW","kind":"reported","cpo_effect":""},
  {"layer":"compute","item":"Third-quarter 2026 deals","value":"more than $25 million","unit":"USD per MW","kind":"reported","cpo_effect":"Prices rose more than 20% per GPU-hour against the second quarter"},
  {"layer":"compute","item":"Short-term capacity, price opportunity","value":"$40-50 million","unit":"USD per MW","kind":"reported","cpo_effect":""}]},
 {"type":"peers","title":"Peers by layer","caption":"Latest reported quarter. Layers: passive here means GPU clouds that rent dedicated accelerator capacity; active/system means full-stack hyperscale clouds. Growth is year over year in each company's reporting currency, as reported; segments and fiscal periods differ, so the comparison is not like for like.","method":"Reported growth throughout; none of these companies gives organic growth for the segment shown. CoreWeave growth is Faraday arithmetic on its reported revenue. Oracle's and Applied Digital's quarters end 31 August 2026.","labels":{"layers":{"passive":"GPU clouds","active_system":"Full-stack hyperscale clouds"}},"cites":["S1","S2","S12","S13","S14","S15","S16","S17"],"rows":[
  {"company":"Nebius","segment":"Whole company","layer":"passive","currency":"USD","growth":571,"growth_basis":"reported","revenue":"$980.8 million","note":"Includes approximately $325 million of non-recurring revenue"},
  {"company":"Applied Digital","segment":"Whole company","layer":"passive","currency":"USD","growth":322,"growth_basis":"reported","revenue":"$341.9 million","note":"Fiscal first quarter 2027"},
  {"company":"CoreWeave","segment":"Whole company","layer":"passive","currency":"USD","growth":168.2,"growth_basis":"reported","revenue":"$3,661 million"},
  {"company":"Oracle","segment":"Cloud infrastructure","layer":"active_system","currency":"USD","growth":121,"growth_basis":"reported","revenue":"$7.4 billion"},
  {"company":"Alphabet","segment":"Google Cloud","layer":"active_system","currency":"USD","growth":103,"growth_basis":"reported","revenue":"$30.7 billion"},
  {"company":"Microsoft","segment":"Azure","layer":"active_system","currency":"USD","growth":48,"growth_basis":"reported","revenue":"$33.2 billion"},
  {"company":"Amazon","segment":"AWS","layer":"active_system","currency":"USD","growth":39,"growth_basis":"reported","revenue":"$46.0 billion"}]},
 {"type":"signal_velocity","title":"Signal velocity, weighted","caption":"Tier-weighted operating signal against tier-weighted market commentary, per month, January to November 2026; raw distinct-headline counts in the data table. December is excluded because the window holds only its first days.","method":"Each distinct headline is weighted by source tier: issuer or partner release, SEC filing or newswire 1.0, named trade or business publisher 0.6, social, aggregator or stock-commentary site 0.25. Each is classed by theme from its headline: operating (contracts, capacity, products, results), market commentary (share price, ratings, analysts) or other.","cites":["S18"],"rows":vel_rows},
]

ue = {"metrics":[
  {"key":"incremental_margin","label":"Incremental adjusted EBITDA margin, Q3 2026 against Q3 2025","value":"56.4%","kind":"derived","formula":"(465.8 + 5.2) / (980.8 - 146.1)","cites":["S1"]},
  {"key":"incremental_margin","label":"Incremental operating margin, Q3 2026 against Q3 2025","value":"21.6%","kind":"derived","formula":"(50.4 + 130.2) / (980.8 - 146.1)","cites":["S1"]},
  {"key":"incremental_margin","label":"Incremental operating margin, Q3 2026 against Q2 2026","value":"56.8%","kind":"derived","formula":"(50.4 + 175.9) / (980.8 - 582.3)","cites":["S1","S3"]},
  {"key":"capex_to_sales","label":"Capital spending to revenue, first nine months of 2026","value":"786.4%","kind":"derived","formula":"15,430.7 / 1,962.1","cites":["S1"]},
  {"key":"capex_to_sales","label":"Capital spending to revenue, Q3 2026","value":"744.3%","kind":"derived","formula":"7,300.4 / 980.8","cites":["S1"]},
  {"key":"capex_to_sales","label":"2026 capital guidance to the low end of 2026 revenue guidance","value":"9.0 times","kind":"derived","formula":"approximately $27 billion over $3.0 billion, the low end of the $3.0-3.4 billion range","cites":["S2"]},
  {"key":"capex_to_sales","label":"2027 capital guidance midpoint to 2027 revenue guidance midpoint","value":"3.4 times","kind":"derived","formula":"midpoint of $40-45 billion over midpoint of $12-13 billion","cites":["S2"]},
  {"key":"incremental_roic","label":"Nine-month gain in adjusted EBITDA over nine-month capital spending, 2026","value":"~5.9%","kind":"estimate","formula":"(831.5 + 79.9) / 15,430.7; before depreciation, interest and tax, same-period basis, with much of the spend not yet earning","cites":["S1"]},
  {"key":"incremental_roic","label":"The same, on income from operations","value":"~0.7%","kind":"estimate","formula":"(-253.5 + 361.7) / 15,430.7; before interest and tax","cites":["S1"]},
  {"key":"customer_funding","label":"Share of associated capital spending covered by prepayments, Q3 2026 agreements","value":">100%","kind":"reported","formula":"","cites":["S2"]},
  {"key":"customer_funding","label":"Nine-month rise in deferred revenue over nine-month capital spending, 2026","value":"50.7%","kind":"derived","formula":"7,829.0 / 15,430.7","cites":["S1"]},
  {"key":"other","label":"Operating cash flow over capital spending, first nine months of 2026","value":"27.4%","kind":"derived","formula":"4,231.1 / 15,430.7","cites":["S1"]},
  {"key":"other","label":"Expected payback on comparable 1-3 year deals, revenue basis, excluding prepayments, Q3 2026","value":"1 year 7 months","kind":"reported","formula":"","cites":["S2"]}],
 "absorption":[
  {"scenario":"Revenue -10% against Q3 2026, costs held fixed","sales":"$882.7 million","net_income":"-$47.7 million","margin":"-5.4% (est.)","kind":"estimate"},
  {"scenario":"Depreciation and amortization +10% against Q3 2026, revenue unchanged","sales":"$980.8 million","net_income":"$14.9 million","margin":"1.52% (est.)","kind":"estimate"},
  {"scenario":"Q3 2026 without the approximately $325 million of non-recurring revenue, costs held","sales":"$655.8 million","net_income":"-$274.6 million","margin":"-41.9% (est.)","kind":"estimate"}],
 "verdict":"On the evidence the business earns well on each extra dollar but has not yet earned its capital. The incremental adjusted EBITDA margin is 56.4% and payback on comparable deals is 1 year and 7 months, yet capital spending runs at 786.4% of revenue and the nine-month return on it is about 5.9% before depreciation (estimate). No cost of capital appears in the sources, so this briefing makes no accretion claim. The proof would be 2027 revenue of $12-13 billion arriving on $40-45 billion of capital, with prepayments still covering the new builds.",
 "cites":["S1","S2"]}

take = {"position":"We think Nebius has the demand and the pricing to justify its build, and customers are funding more of it than at any point this year; the case now rests on delivery, because every slipped site defers revenue while interest and depreciation keep accruing.",
 "basis":"Remaining performance obligations of $38.7 billion; prepayments covering more than 100% of associated capital spending on third-quarter agreements; an incremental adjusted EBITDA margin of 56.4%; capital spending at 786.4% of nine-month revenue; colocation deliveries moved into the first half of 2027. This is market intelligence, not investment advice.",
 "confidence":"moderate",
 "personas":[
  {"persona":"hyperscale_procurement","implication":"Nebius is now pricing capacity rather than discounting it: annual contract value above $25 million per MW, prices up more than 20% per GPU-hour and prepayments on more than 90% of contract value. Buyers have more to gain negotiating delivery dates and remedies than price, because the New Jersey slip to 2Q27 shows where the risk sits.","cites":["S2"]},
  {"persona":"institutional_investors","implication":"The 2027 case is revenue of $12-13 billion and pre-tax breakeven in the fourth quarter, with 75-85% of capital funded by prepayments and asset-backed financing. Watch cash collection: in the third quarter receivables rose faster than deferred revenue and operating cash flow was negative, so billed prepayments are not yet cash.","cites":["S1","S2"]},
  {"persona":"competing_vendors","implication":"Nebius's shift to owned campuses of more than 3 GW, with Bloom fuel cells already supplying New Jersey, makes it a direct buyer of power trains, shells and cooling. Colocation landlords lose share of its build each time a third-party delivery slips and pushes it toward its own sites.","cites":["S2","S21"]}]}

change_view = [
 {"title":"Owned sites slip as well","text":"If the owned campuses in Missouri, Finland and Alabama run into the same delays as colocation, 2027 revenue would fall short of the $12-13 billion guide while $40-45 billion of capital is already committed. The third quarter shows the cost of missing revenue: without the roughly $325 million of non-recurring revenue, operating income would have been a loss of about $274.6 million (estimate)."},
 {"title":"Prepayments stop arriving as cash","text":"Third-quarter receivables rose $3,761.8 million against $3,434.0 million of new deferred revenue. If customers pay later, or stop paying ahead, Nebius would lean harder on the convertible debt and equity that funded 2026, and its target of covering 75-85% of 2027 capital through prepayments and asset-backed financing would not hold."},
 {"title":"Scarcity pricing reverses","text":"Contract values above $25 million per MW and short-term clusters at more than twice the reserved rate reflect scarce supply. If capacity loosens as rivals deliver, a 10% revenue fall with costs held fixed would take third-quarter operating income from $50.4 million to a loss of about $47.7 million (estimate)."},
]

watch = [
 {"when":"End of 2026","date":"2026-12-31","estimated":False,"trigger":"Whether capital spending lands near the approximately $27 billion guide and contracted power reaches 5 GW, from more than 4 GW now.","cites":["S2"]},
 {"when":"February 2027, fourth-quarter 2026 results","date":"2027-02-12","estimated":True,"trigger":"Whether 2026 revenue reaches the low end of the $3.0-3.4 billion range and whether ARR exceeds $7 billion for the month of February, as now guided.","cites":["S2"]},
 {"when":"Early 2027, Meta dedicated capacity","date":"2027-03-31","estimated":True,"trigger":"Start of the $12 billion, five-year Meta deployment on the NVIDIA Vera Rubin platform.","cites":["S10"]},
 {"when":"Second quarter of 2027, New Jersey","date":"2027-06-30","estimated":True,"trigger":"Delivery of the remaining New Jersey tranches contracted with Microsoft, scheduled for 2Q27.","cites":["S2"]},
 {"when":"October 2027, Citi facility maturity","date":"2027-10-21","estimated":True,"trigger":"Repayment or refinancing of the $3.5 billion senior secured facility, which has a 364-day maturity.","cites":["S11"]},
 {"when":"Fourth quarter of 2027","date":"2027-12-31","estimated":False,"trigger":"Pre-tax breakeven, the company's target, on revenue of $12-13 billion for 2027.","cites":["S2"]},
]

spec = {
 "company_uid":"cmp_fe1704f586646f14",
 "title":"Nebius: the demand is paid for; the delivery is not",
 "subtitle":"Third-quarter 2026 revenue rose 571% and customer prepayments now cover new builds, but third-party sites slipped into 2027 and capital spending runs near eight times revenue.",
 "punchline":"Customers now pay for Nebius's build in advance, so the risk has moved from finding demand to delivering megawatts on time: each slipped site defers revenue while debt and depreciation keep running.",
 "tier":"standard","as_of":"2026-12-03","byline":"Faraday Intelligence",
 "thesis":"Nebius has solved its demand problem and moved its risk onto delivery. Remaining performance obligations of $38.7 billion and prepayments that covered more than 100% of capital spending on third-quarter deals mean customers fund much of the build. But third-party sites slipped into 2027, roughly $325 million of non-recurring revenue flattered the quarter, and capital spending ran at 786.4% of nine-month revenue. The 2027 plan turns on owned sites arriving on schedule.",
 "logo":None,
 "tiles":[
  {"value":"$38.7 billion","label":"Remaining performance obligations at the end of September 2026, up 3% from June","cites":["S2"]},
  {"value":">100%","label":"Share of associated capital spending covered by prepayments on third-quarter 2026 agreements, up from 50-60% in the second quarter","cites":["S2"]},
  {"value":"786.4%","label":"Capital spending as a share of revenue, first nine months of 2026","cites":["S1"]},
  {"value":"$12-13 billion","label":"2027 revenue outlook, against capital spending of $40-45 billion","cites":["S2"]}],
 "sections":sections,"figures":figures,"take":take,"unit_economics":ue,"change_view":change_view,"watch":watch,
 "sources":sources,"derived":derived,
 "change_log":"v1, 2026-12-03: spec written from BL4 evidence pack d9c28d9c-c56a-410f-86da-d38e2970b064 and SEC EDGAR primary documents fetched 2026-12-02 and 2026-12-03."}
json.dump(spec, open(f"{d}/spec.json","w"), ensure_ascii=False, indent=1)
print("ok")
