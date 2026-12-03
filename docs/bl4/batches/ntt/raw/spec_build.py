import json, sys
d = sys.argv[1]
IR = "https://group.ntt/en/ir/library/"
def P(text, cites): return {"text": text, "cites": cites}
def D(value, formula, inputs): return {"value": value, "formula": formula, "inputs": [{"value": v, "source": s} for v, s in inputs]}
def ident(value, raw, src): return D(value, raw.replace(",", ""), [(raw, src)])

sources = [
 ("S1","NTT financial results release for the six months ended September 30, 2026",IR+"results/2026/pdf/fy2026q2kessan1104e.pdf","2026-11-04","VRF","First-half 2026 group results, forecast revision, segment revenue and profit, balance sheet, cash flow"),
 ("S2","NTT financial results presentation for the six months ended September 30, 2026",IR+"presentation/2026/261104e.pdf","2026-11-04","VRF","Results summary, revised forecast incl. capital investment, NTT DATA forecast, strategy topics, cash flow"),
 ("S3","NTT supplementary data for the six months ended September 30, 2026 (workbook)",IR+"results/2026/excel/fy2026q2data1104.xlsx","2026-11-04","VRF","Data Center Business quarterly revenue, EBITDA, operating profit, orders, backlog, assets, debt, capital investment; medium-term targets"),
 ("S4","NTT financial results release for the fiscal year ended March 31, 2026",IR+"results/2025/pdf/fy2025q4kessan0508e.pdf","2026-05-08","VRF","Full-year results, Global Solutions segment, capacity in MW, NTT DC REIT listing and sale"),
 ("S5","NTT financial results release for the three months ended June 30, 2026",IR+"results/2026/pdf/fy2026q1kessan0806e.pdf","2026-08-06","VRF","First-quarter 2026 group results"),
 ("S6","NTT DATA announces agreement with Bloom Energy (news release)","https://www.nttdata.com/en-us/news/2026/ntt-data-announces-agreement-with-bloom-energy","2026-11-05","VRF","900 MW onsite fuel-cell power for NTT Global Data Centers"),
 ("S7","Equinix third quarter 2026 results release (Form 8-K exhibit 99.1)","https://www.sec.gov/Archives/edgar/data/1101239/000110123926000178/a991eqix-q326xpr.htm","2026-10-28","VRF","Peer: revenue and growth"),
 ("S8","American Tower third quarter 2026 results release (Form 8-K exhibit 99.1)","https://www.sec.gov/Archives/edgar/data/1053507/000105350726000154/pressreleaseq32026.htm","2026-10-27","VRF","Peer: Data Centers segment growth"),
 ("S9","Digital Realty third quarter 2026 results release (Form 8-K exhibit 99.1)","https://www.sec.gov/Archives/edgar/data/1297996/000110465926120212/dlr-ex99d1.htm","2026-10-29","VRF","Peer: revenue and growth"),
 ("S10","Iron Mountain third quarter 2026 results release (Form 8-K exhibit 99.1)","https://www.sec.gov/Archives/edgar/data/1020569/000102056926000081/q32026earningspressrelea.htm","2026-11-05","VRF","Peer: revenue and organic growth"),
 ("S11","Applied Digital fiscal first quarter 2027 results release (Form 8-K exhibit 99.1)","https://www.sec.gov/Archives/edgar/data/1144879/000114487926000057/apldq127earningsrelease.htm","2026-10-07","VRF","Peer: revenue and growth"),
 ("S12","CoreWeave third quarter 2026 results release (Form 8-K exhibit 99.1)","https://www.sec.gov/Archives/edgar/data/1769628/000176962826000461/coreweave3q26earningspress.htm","2026-11-10","VRF","Peer: revenue and growth"),
 ("S13","Faraday evidence pack: NTT, distinct headlines per month, tier-weighted","faraday:evidence-pack/c612ed36-d8c9-41fb-9a73-5884dcfef41a","2026-12-03","VRF","Weighted signal velocity (counts only)"),
 ("S14","W.Media: B.Grimm Power and NTT Global Data Center sign MoU for a data center project in Thailand","https://w.media/b-grimm-power-and-ntt-global-data-center-sign-mou-for-a-multi-billion-dollar-data-center-project-in-thailand/","2026-11-25","SRC","400 MW Thailand MoU"),
 ("S15","W.Media: NTT Data in talks with Anthropic to build a data center in Osaka","https://w.media/ntt-data-in-talks-with-anthropic-to-build-us-6-3-billion-data-center-in-osaka/","2026-10-13","SRC","Reported Osaka data center talks, citing Nikkei Asia"),
]
sources = [dict(zip(["id","title","url","date","tier","used_for"], s)) for s in sources]

derived = [
 # Data Center Business, group and Global Solutions (billions of yen, S3)
 D("17.1%","(151.5 - 129.4) / 129.4",[("151.5","S3"),("129.4","S3")]),
 D("4.8%","52.1 / 49.7 - 1",[("52.1","S3"),("49.7","S3")]),
 D("1.77%","(28.3 - 27.8) / 28.3",[("28.3","S3"),("27.8","S3")]),
 D("29.6%","52.4 / 176.8",[("52.4","S3"),("176.8","S3")]),
 D("16.2%","28.7 / 176.8",[("28.7","S3"),("176.8","S3")]),
 D("78.2%","138.3 / 176.8",[("138.3","S3"),("176.8","S3")]),
 D("¥255.2 billion","116.9 + 138.3",[("116.9","S3"),("138.3","S3")]),
 D("¥204.4 billion","102.1 + 102.3",[("102.1","S3"),("102.3","S3")]),
 D("¥40.3 billion","19.1 + 21.2",[("19.1","S3"),("21.2","S3")]),
 D("¥39.2 billion","24.5 + 14.7",[("24.5","S3"),("14.7","S3")]),
 D("¥79.4 billion","38.9 + 40.5",[("38.9","S3"),("40.5","S3")]),
 D("¥77.7 billion","43.0 + 34.7",[("43.0","S3"),("34.7","S3")]),
 D("¥50.8 billion","(116.9 + 138.3) - (102.1 + 102.3)",[("116.9","S3"),("138.3","S3"),("102.1","S3"),("102.3","S3")]),
 D("¥1.1 billion","(19.1 + 21.2) - (24.5 + 14.7)",[("19.1","S3"),("21.2","S3"),("24.5","S3"),("14.7","S3")]),
 D("2.17%","((19.1 + 21.2) - (24.5 + 14.7)) / ((116.9 + 138.3) - (102.1 + 102.3))",[("19.1","S3"),("21.2","S3"),("24.5","S3"),("14.7","S3"),("116.9","S3"),("138.3","S3"),("102.1","S3"),("102.3","S3")]),
 D("3.35%","((38.9 + 40.5) - (43.0 + 34.7)) / ((116.9 + 138.3) - (102.1 + 102.3))",[("38.9","S3"),("40.5","S3"),("43.0","S3"),("34.7","S3"),("116.9","S3"),("138.3","S3"),("102.1","S3"),("102.3","S3")]),
 D("15.8%","(19.1 + 21.2) / (116.9 + 138.3)",[("19.1","S3"),("21.2","S3"),("116.9","S3"),("138.3","S3")]),
 D("19.2%","(24.5 + 14.7) / (102.1 + 102.3)",[("24.5","S3"),("14.7","S3"),("102.1","S3"),("102.3","S3")]),
 D("31.1%","(38.9 + 40.5) / (116.9 + 138.3)",[("38.9","S3"),("40.5","S3"),("116.9","S3"),("138.3","S3")]),
 D("38.0%","(43.0 + 34.7) / (102.1 + 102.3)",[("43.0","S3"),("34.7","S3"),("102.1","S3"),("102.3","S3")]),
 D("¥216.6 billion","101.2 + 115.4",[("101.2","S3"),("115.4","S3")]),
 D("84.9%","(101.2 + 115.4) / (116.9 + 138.3)",[("101.2","S3"),("115.4","S3"),("116.9","S3"),("138.3","S3")]),
 D("72.6%","377.9 / 520.3",[("377.9","S3"),("520.3","S3")]),
 D("60.9%","(101.2 + 115.4) / (168.0 + 187.4)",[("101.2","S3"),("115.4","S3"),("168.0","S3"),("187.4","S3")]),
 D("¥355.4 billion","168.0 + 187.4",[("168.0","S3"),("187.4","S3")]),
 D("0.6%","((19.1 + 21.2) - (24.5 + 14.7)) * 2 / (2500.3 - 2134.0)",[("19.1","S3"),("21.2","S3"),("24.5","S3"),("14.7","S3"),("2,500.3","S3"),("2,134.0","S3")]),
 D("¥366.3 billion","2500.3 - 2134.0",[("2,500.3","S3"),("2,134.0","S3")]),
 D("3.2%","(19.1 + 21.2) * 2 / 2500.3",[("19.1","S3"),("21.2","S3"),("2,500.3","S3")]),
 D("48.8%","184.291 / 377.9",[("¥184,291 million","S4"),("377.9","S3")]),
 D("6.1 years","3113.4 / ((116.9 + 138.3) * 2)",[("3,113.4","S3"),("116.9","S3"),("138.3","S3")]),
 D("12.3 times","1947.8 / ((38.9 + 40.5) * 2)",[("1,947.8","S3"),("38.9","S3"),("40.5","S3")]),
 D("77.9%","1947.8 / 2500.3",[("1,947.8","S3"),("2,500.3","S3")]),
 D("2.1 times","1088.2 / 520.3",[("1,088.2","S3"),("520.3","S3")]),
 D("0.86 times","(99.0 + 119.5) / (116.9 + 138.3)",[("99.0","S3"),("119.5","S3"),("116.9","S3"),("138.3","S3")]),
 D("6.2%","(3320.3 - 3113.4) / 3320.3",[("3,320.3","S3"),("3,113.4","S3")]),
 D("18.7%","3577.9 / 3013.5 - 1",[("3,577.9","S3"),("3,013.5","S3")]),
 D("¥146.6 billion","226.0 - (38.9 + 40.5)",[("226.0","S3"),("38.9","S3"),("40.5","S3")]),
 D("¥19.3 billion","148.8 - 129.451",[("148.8","S3"),("¥129,451 million","S4")]),
 # Absorption scenarios on Global Solutions data center, first half of fiscal 2026 (estimates)
 D("¥229.7 billion","(116.9 + 138.3) * 0.9",[("116.9","S3"),("138.3","S3")]),
 D("¥14.8 billion","(19.1 + 21.2) - (116.9 + 138.3) * 0.1",[("19.1","S3"),("21.2","S3"),("116.9","S3"),("138.3","S3")]),
 D("6.4%","((19.1 + 21.2) - (116.9 + 138.3) * 0.1) / ((116.9 + 138.3) * 0.9)",[("19.1","S3"),("21.2","S3"),("116.9","S3"),("138.3","S3")]),
 D("¥204.2 billion","(116.9 + 138.3) * 0.8",[("116.9","S3"),("138.3","S3")]),
 D("loss of ¥10.7 billion","(116.9 + 138.3) * 0.2 - (19.1 + 21.2)",[("116.9","S3"),("138.3","S3"),("19.1","S3"),("21.2","S3")]),
 D("5.3%","((116.9 + 138.3) * 0.2 - (19.1 + 21.2)) / ((116.9 + 138.3) * 0.8)",[("116.9","S3"),("138.3","S3"),("19.1","S3"),("21.2","S3")]),
 D("¥57.9 billion","(116.9 + 138.3) * (43.0 + 34.7) / (102.1 + 102.3) - ((38.9 + 40.5) - (19.1 + 21.2))",[("116.9","S3"),("138.3","S3"),("43.0","S3"),("34.7","S3"),("102.1","S3"),("102.3","S3"),("38.9","S3"),("40.5","S3"),("19.1","S3"),("21.2","S3")]),
 D("22.7%","((116.9 + 138.3) * (43.0 + 34.7) / (102.1 + 102.3) - ((38.9 + 40.5) - (19.1 + 21.2))) / (116.9 + 138.3)",[("116.9","S3"),("138.3","S3"),("43.0","S3"),("34.7","S3"),("102.1","S3"),("102.3","S3"),("38.9","S3"),("40.5","S3"),("19.1","S3"),("21.2","S3")]),
 # Group and segment (millions of yen, S1/S4)
 D("1.78%","(830073 - (945029 - 129451)) / (945029 - 129451)",[("830,073","S1"),("945,029","S1"),("¥129,451 million","S4")]),
 D("3.3%","(144167 - (268977 - 129451)) / (268977 - 129451)",[("144,167","S1"),("268,977","S1"),("¥129,451 million","S4")]),
 D("10.9%","(2616808 - 2360466) / 2360466",[("2,616,808","S1"),("2,360,466","S1")]),
 D("46.4%","(268977 - 144167) / 268977",[("268,977","S1"),("144,167","S1")]),
 D("¥144.2 billion","144167 / 1000",[("144,167","S1")]),
 D("¥269.0 billion","268977 / 1000",[("268,977","S1")]),
 D("¥2,616.8 billion","2616808 / 1000",[("2,616,808","S1")]),
 D("¥1,218.2 billion","1218161 / 1000",[("1,218,161","S1")]),
 D("¥1,007.3 billion","1007274 / 1000",[("1,007,274","S1")]),
 D("¥777.4 billion","777395 / 1000",[("777,395","S1")]),
 D("¥624.8 billion","624827 / 1000",[("624,827","S1")]),
 D("¥127,001 million","127001",[("127,001","S1")]),
 D("¥392 million","392",[("392","S1")]),
 # Velocity (S13)
 D("7.0 times","155.75 / 22.25",[("155.75","S13"),("22.25","S13")]),
 D("75.6%","117.80 / 155.75",[("117.80","S13"),("155.75","S13")]),
 D("3.55%","(0.25 + 0.85 + 0.25 + 2.10 + 0.00 + 1.80 + 3.25 + 1.70 + 1.60 + 0.60 + 9.95) / (22.25 + 20.85 + 20.85 + 24.50 + 17.30 + 58.65 + 70.20 + 80.00 + 59.20 + 99.20 + 155.75)",
   [(x,"S13") for x in ["0.25","0.85","2.10","0.00","1.80","3.25","1.70","1.60","0.60","9.95","22.25","20.85","24.50","17.30","58.65","70.20","80.00","59.20","99.20","155.75"]]),
 # Peers (reused from the Equinix brief)
 D("168.2%","(3661 - 1365) / 1365",[("3,661","S12"),("1,365","S12")]),
 D("$3,661 million","3661",[("3,661","S12")]),
 D("$1,365 million","1365",[("1,365","S12")]),
]
for v, s in [("129.4","S3"),("254.1","S3"),("138.6","S3"),("136.5","S3"),("151.5","S3"),("176.8","S3"),("658.6","S3"),
             ("28.3","S3"),("155.4","S3"),("32.7","S3"),("21.4","S3"),("27.8","S3"),("28.7","S3"),("237.7","S3"),
             ("328.4","S3"),("52.4","S3"),("52.1","S3"),("49.7","S3"),("282.1","S3"),("226.0","S3"),("400.0","S3"),("520.3","S3"),("377.9","S3"),
             ("138.3","S3"),("116.9","S3"),("101.2","S3"),("115.4","S3"),("119.5","S3"),("440.0","S3"),("1,088.2","S3"),("3,113.4","S3"),("3,320.3","S3"),("3,199.7","S3"),
             ("2,500.3","S3"),("1,947.8","S3"),("3,577.9","S3"),("3,013.5","S3"),("148.8","S3"),("21.1","S3"),("96.1","S3"),("219.8","S3"),("804.0","S3"),
             ("5,004.6","S4"),("4,638.7","S4"),("488.2","S4"),("323.9","S4")]:
    derived.append(ident(f"¥{v} billion", v, s))

sections = [
 {"heading":"The order book: capacity, power and the AI customer","kicker":"NTT's demand evidence is a data center order backlog worth about six years of current revenue, a 900 MW onsite power deal and a pipeline of large campuses that are not yet contracts.","paragraphs":[
  P("NTT, the Japanese telecom group formerly known as Nippon Telegraph and Telephone, owns one of the largest data center businesses in the world. At approximately 2,000 MW of power receiving capacity, the group says it is the largest in Japan and the third largest worldwide, on Structure Research figures that exclude Chinese operators. It has plans in place to expand to over 2,700 MW and aims for 3,000 MW by its fiscal 2030. Most of the international footprint sits in NTT DATA, which runs NTT Global Data Centers and which NTT converted into a wholly owned subsidiary in September 2025 to speed up investment in data centers and AI.",["S4"]),
  P("The order book is large but uneven. The data center business inside the Global Solutions segment reported an orders backlog of ¥3,113.4 billion at the end of September 2026, about 6.1 years of revenue at the first half's run rate. New orders were ¥1,088.2 billion in the fiscal year to March 2026, 2.1 times that year's data center revenue of ¥520.3 billion, but they slowed to ¥119.5 billion in the second quarter of the current year against ¥440.0 billion a year earlier, and orders in the first half covered only 0.86 times revenue. The backlog fell 6.2% in the second quarter, from ¥3,320.3 billion; the fall is larger than the quarter's orders less its revenue, and NTT does not explain the difference.",["S3"]),
  P("Power is now the constraint NTT is buying around. On November 5, 2026 NTT DATA agreed with Bloom Energy to deploy 900 MW of onsite fuel-cell power across multiple data center projects globally, with initial shipments starting in 2027. The fuel cells will serve as primary power, so capacity can come online in power-constrained markets without waiting for the grid; the companies say the relationship is designed to reach gigawatt scale, and it is Bloom's largest international project to date. In Japan, NTT DOCOMO BUSINESS launched an initiative with TEPCO Power Grid in August to build distributed data center infrastructure from containerized data centers.",["S6","S2"]),
  P("The large new campuses are still prospects. B.Grimm Power signed a memorandum of understanding with NTT Global Data Center to explore a 400 MW data center in Thailand with a proposed investment value of THB 113 billion, or $3.33 billion. In October, Nikkei Asia reported that NTT Data was nearing an agreement with Anthropic to build a data center in Osaka at a construction cost of ¥1 trillion, or US$ 6.3 billion. Neither NTT's results nor its releases in our evidence confirm the Osaka project, and an MoU is not an order, so we treat both as pipeline rather than backlog.",["S14","S15"]),
 ]},
 {"heading":"The numbers: a data center engine inside a telecom group","kicker":"The data center business is growing in the high teens, but group profit fell in the first half because last year's REIT sale gain did not repeat.","paragraphs":[
  P("NTT reports a group-wide Data Center Business that combines the Global Solutions data centers with those of NTT DOCOMO BUSINESS and the regional companies NTT EAST and NTT WEST. Its revenue was ¥176.8 billion in the second quarter of the fiscal year to March 2027 and ¥151.5 billion in the first, when it grew 17.1% year over year. EBITDA was ¥52.4 billion in the second quarter, a 29.6% margin, and operating profit ¥28.7 billion, a 16.2% margin. In the first quarter EBITDA grew 4.8% while operating profit fell 1.77%, so revenue is outrunning profit. NTT says these are internal management figures, unaudited and provided for reference only.",["S3"]),
  P("The year-ago second quarter is distorted. In July 2025 NTT listed NTT DC REIT on the Singapore Exchange and sold it shares in companies that own data center assets. The sale completed in the second quarter of the fiscal year to March 2026, and the ¥129,451 million gain was booked in Global Solutions operating profit. Data center operating profit in that quarter was ¥148.8 billion and revenue ¥219.8 billion, against ¥21.1 billion and ¥96.1 billion in the quarter before; removing the gain leaves an estimated ¥19.3 billion, in line with the quarters around it. NTT says the REIT shortens the investment recovery cycle for data centers.",["S4","S3"]),
  P("At group level the same gain explains the first-half profit decline. NTT's operating revenues reached a record ¥7,362.2 billion, up 8.7%, but operating profit fell 12.2% to ¥830.1 billion and profit attributable to NTT 16.0% to ¥500.2 billion. Excluding the REIT gain from the year-ago half, operating profit rose an estimated 1.78%. The Global Solutions segment, which holds NTT DATA, grew revenue 10.9% to ¥2,616.8 billion, while its segment profit fell 46.4% to ¥144.2 billion from ¥269.0 billion; excluding the gain it rose an estimated 3.3%.",["S1","S2","S4"]),
  P("NTT raised its forecast for the fiscal year to March 2027 to operating revenues of ¥15,080.0 billion and operating profit of ¥1,730.0 billion, mainly on strong results at DOCOMO, and lifted planned capital investment to ¥2,473.0 billion. NTT DATA's forecast is unchanged at ¥5,190.0 billion of revenue and ¥470.0 billion of operating profit, with ¥804.0 billion of capital investment. For the data center business inside Global Solutions, NTT forecasts EBITDA of ¥226.0 billion this year and targets ¥400.0 billion by its fiscal 2030, against ¥282.1 billion last year, a figure that includes the quarter of the REIT sale.",["S1","S2","S3"]),
 ]},
 {"heading":"Unit economics: heavy capital, thin increments","kicker":"Data center capital spending ran at about 85% of data center revenue in the first half, and the extra revenue earned almost no extra operating profit.","paragraphs":[
  P("We measure the increment on the data center business inside Global Solutions, the only part for which NTT publishes revenue, profit, assets, debt and capital spending together, and we compare the first half of the current year with the second half of the last to avoid the REIT quarter. Revenue rose ¥50.8 billion, from ¥204.4 billion to ¥255.2 billion. Operating profit rose ¥1.1 billion, from ¥39.2 billion to ¥40.3 billion, an incremental operating margin of 2.17%; EBITDA rose from ¥77.7 billion to ¥79.4 billion, an incremental EBITDA margin of 3.35%. Margins on the whole business fell: operating margin from 19.2% to 15.8% and EBITDA margin from 38.0% to 31.1%.",["S3"]),
  P("A falling margin on rising revenue is what new capacity looks like while it fills, and we read it that way, but NTT does not break out opening costs, so this is inference. What is reported is the capital going in. Data center capital investment in Global Solutions was ¥216.6 billion in the first half, 84.9% of data center revenue, after 72.6% in the fiscal year to March 2026, when revenue was inflated by the REIT quarter. Data centers took 60.9% of the segment's ¥355.4 billion of first-half capital investment.",["S3"]),
  P("Returns on that capital are thin today. Annualized first-half operating profit of the Global Solutions data centers is about 3.2% of their ¥2,500.3 billion of non-current assets. Our estimate of the incremental return, the annualized gain in operating profit between the two halves over the ¥366.3 billion rise in non-current assets in the year to September 2026, is about 0.6%. Both measures understate a business whose new halls have not yet filled, and both use operating profit before the amortization of acquisition intangibles, which NTT excludes. Interest-bearing liabilities attached to the business were ¥1,947.8 billion, 12.3 times annualized first-half EBITDA and 77.9% of non-current assets.",["S3"]),
  P("Customers are not funding the build; capital markets are. No customer prepayments or co-investment are disclosed. Instead NTT recycles assets: the REIT sale brought in ¥184,291 million of cash out of ¥222,159 million of total consideration, equal to 48.8% of the fiscal year's ¥377.9 billion of data center capital investment. Assets held for sale on the group balance sheet rose from ¥392 million to ¥127,001 million in the half. NTT does not say what they are, and any link to another data center sale is our inference.",["S4","S3","S1"]),
  P("The forecast needs a strong second half. Data center EBITDA of ¥226.0 billion for the year implies ¥146.6 billion in the second half, against ¥79.4 billion in the first. NTT does not say what closes the gap; a second asset sale would, and so would the timing of large contracts, but neither is stated. Cash is tight at group level for other reasons too: operating cash flow fell to ¥46.4 billion in the half, a decrease of ¥931.4 billion, while capital spending rose to ¥1,218.2 billion from ¥1,007.3 billion and inventories to ¥777.4 billion from ¥624.8 billion.",["S3","S2","S1"]),
 ]},
 {"heading":"Capacity and the value chain: where NTT plays","kicker":"NTT builds and owns the halls, connects them over its own networks and now procures its own power, while the servers belong to its customers.","paragraphs":[
  P("On a data center campus NTT plays as developer and operator: it owns the buildings and the power receiving capacity it reports in megawatts, and it leases space and power to customers. Its Global Solutions segment describes its offer as consulting, IT solutions, system development, maintenance and data center services, so NTT DATA can sell the services that run on top of the halls as well as the halls themselves.",["S1","S4"]),
  P("It is moving into the power train. The Bloom agreement puts NTT Global Data Centers in charge of onsite primary power across multiple projects, rather than relying only on utility connections, and the TEPCO initiative points the same way in Japan. As a telecom group it also owns the long-haul networks around the campus, and it is investing in photonics: NTT made the first investment of its IOWN AI Fund in iPronics and accelerated development of mass-production technologies for photonics-electronics convergence devices for AI computing.",["S6","S2"]),
  P("Compute is the newest layer. In September NTT DOCOMO BUSINESS launched GPUaaS, an AI development platform available from a single GPU, which puts NTT in the GPU cloud business that AI-dedicated operators occupy, though at an unsized scale. Servers, racks and cooling inside the halls belong to customers and vendors, so NTT's revenue follows the space, power and services it provides rather than the full cost of each build.",["S2"]),
 ]},
 {"heading":"The wallet: what NTT's data center business earns","kicker":"","paragraphs":[
  P("The group Data Center Business earned ¥658.6 billion of revenue and ¥328.4 billion of EBITDA in the fiscal year to March 2026, including the REIT quarter, and operating profit of ¥237.7 billion. The Global Solutions data centers were ¥520.3 billion of that revenue, inside a segment with ¥5,004.6 billion of revenue and ¥488.2 billion of operating profit, up 50.7%. NTT does not disclose revenue per megawatt, so its capture per unit of capacity cannot be measured from its reports.",["S3","S4"]),
  P("The shift that matters for this wallet is AI density and power. The Bloom agreement and the TEPCO initiative show NTT spending to supply power on site, which raises the capital per megawatt it carries, and the GPUaaS launch adds a compute layer for which NTT gives no revenue.",["S6","S2"]),
 ]},
 {"heading":"Against the peer set","kicker":"","paragraphs":[
  P("Among landlords, NTT's group Data Center Business grew 17.1% in the April to June quarter, ahead of Equinix at 12% on a normalized and constant currency basis and close to American Tower's data center segment at 16.3%. Digital Realty grew 21% and Iron Mountain, mostly a storage company, 12.8% organically. AI-dedicated operators are in another league: Applied Digital grew 322% and CoreWeave 168.2%, from much smaller bases and with GPU cloud revenue in the mix.",["S3","S7","S8","S9","S10","S11","S12"]),
  P("NTT's growth is in yen, from its own management figures, for a quarter that ended earlier than its peers' latest. The second quarter's year-over-year comparison is unusable because of the REIT sale, so the comparison is indicative rather than like for like.",["S3","S4"]),
 ]},
 {"heading":"Market dynamics","kicker":"Coverage of NTT rose sevenfold from January to November on data center and AI news, while share-price commentary stayed marginal.","paragraphs":[
  P("Our weighted signal velocity counts distinct headlines per month, weighted by source tier. It rose from 22.25 in January to 155.75 in November, 7.0 times higher, with a first step in June, when volume nearly quadrupled, and a peak in November. Operating news, covering data centers, contracts, capacity, power and results, led every month and was 75.6% of the weighted total in November. Market commentary was 3.55% of the weighted total from January to November.",["S13"]),
  P("The November peak coincides with the half-year results, the Bloom agreement and the Thailand MoU, and October's rise with the Osaka reports. Only 167 of the 978 distinct headlines from January to November came from tier-one sources, so most of the coverage is trade reporting rather than company disclosure. Our reading is neutral: attention is following the data center build rather than the share price.",["S13","S6","S14","S15"]),
 ]},
]

v = json.load(open(f"{d}/raw/velocity.json"))
vel_rows = [{"month": r["month"], "raw": r["raw"], "weighted": r["weighted"], "by_theme": {"operating": r["operating"], "market": r["market"], "other": r["other"]}} for r in v["rows"]]

Q = ["Q1 FY2025","Q2 FY2025","Q3 FY2025","Q4 FY2025","Q1 FY2026","Q2 FY2026"]
dc_rev = ["129.4","254.1","138.6","136.5","151.5","176.8"]
dc_op = ["28.3","155.4","32.7","21.4","27.8","28.7"]

figures = [
 {"type":"agreements_timeline","title":"Capacity, power, capital and pipeline, July 2025 to November 2026","caption":"Each row starts in the month NTT or its counterpart announced or completed it. Values are as disclosed; the MoU and the reported Osaka talks are not contracts, and no term is shown unless one is stated.","cites":["S2","S4","S6","S14","S15"],"rows":[
  {"who":"NTT DC REIT, Singapore Exchange","date":"2025-07","value":"¥222,159 million total consideration, ¥184,291 million in cash","note":"Sale of data center holding companies to the REIT completed in the second quarter","start":None,"end":None,"kind":"capex"},
  {"who":"NTT DATA Group","date":"2025-09","value":"Converted into a wholly owned subsidiary","note":"To speed investment in data centers and AI","start":None,"end":None,"kind":"acquisition"},
  {"who":"TEPCO Power Grid","date":"2026-08","value":"Not disclosed","note":"Distributed data center infrastructure from containerized data centers","start":None,"end":None,"kind":"partnership"},
  {"who":"GPUaaS launch","date":"2026-09","value":"From a single GPU","note":"AI development platform, NTT DOCOMO BUSINESS","start":None,"end":None,"kind":"capex"},
  {"who":"Anthropic, Osaka (reported)","date":"2026-10","value":"¥1 trillion construction cost (reported)","note":"Nikkei Asia report via W.Media; not confirmed by NTT","start":None,"end":None,"kind":"contract"},
  {"who":"Bloom Energy","date":"2026-11","value":"900 MW of onsite power","note":"Fuel cells as primary power; initial shipments starting in 2027","start":"2027","end":None,"kind":"contract"},
  {"who":"B.Grimm Power, Thailand","date":"2026-11","value":"400 MW, THB 113 billion proposed investment","note":"Memorandum of understanding to explore the project","start":None,"end":None,"kind":"partnership"},
 ]},
 {"type":"financials","title":"NTT Data Center Business revenue and operating profit, by quarter","caption":"Billions of yen, group-wide Data Center Business, internal management figures (unaudited). Fiscal years end in March. Q2 FY2025 includes the NTT DC REIT sale.","labels":{"series":{"sales":"Data Center Business revenue","net_income":"Data Center Business operating profit"},"margin":"operating margin"},"cites":["S3"],"rows":[
  {"period":q,"sales":f"¥{r} billion","net_income":f"¥{o} billion"} for q, r, o in zip(Q, dc_rev, dc_op)]},
 {"type":"unit_economics_bridge","title":"From margin to capital: the unit economics bridge","caption":"Left: operating margin of the Global Solutions data center business, second half of fiscal 2025, the increment, and first half of fiscal 2026. Centre: first-half capital investment against first-half EBITDA. Right: operating profit (in the net income column) under three scenarios (estimates).","method":"Global Solutions data center revenue, operating profit, EBITDA and capital investment from NTT's supplementary data. Absorption cuts first-half revenue 10% or 20% with operating costs held, or restores the second-half fiscal 2025 EBITDA margin on first-half revenue with depreciation held.","labels":{"funding":"Data center EBITDA","series":{"sales":"Data center revenue","net_income":"Data center operating profit"},"margin":"operating margin"},"cites":["S3"],"rows":[
  {"panel":"margin","label":"Second half fiscal 2025, base","value":"19.2%","kind":"derived"},
  {"panel":"margin","label":"Half-on-half increment","value":"2.17%","kind":"derived"},
  {"panel":"margin","label":"First half fiscal 2026, blended","value":"15.8%","kind":"derived"},
  {"panel":"capital","role":"capex","label":"Data center capital investment, first half fiscal 2026","value":"¥216.6 billion","kind":"derived"},
  {"panel":"capital","role":"funding","label":"Data center EBITDA, first half fiscal 2026","value":"¥79.4 billion","kind":"derived"},
  {"panel":"absorption","label":"First half fiscal 2026, actual","sales":"¥255.2 billion","net_income":"¥40.3 billion","margin":"15.8%","kind":"derived"}]},
 {"type":"where_they_play","title":"Where NTT plays on a data center campus","caption":"NTT develops and operates the halls, connects them over its own networks, is adding onsite power and offers GPU capacity; servers and cooling inside the halls belong to customers and vendors.","cites":["S1","S2","S4","S6"],"rows":[
  {"area":"building_shell","role":"plays","label":"Data center halls and power capacity","note":"About 2,000 MW today, third largest worldwide on Structure Research figures."},
  {"area":"power_train","role":"plays","label":"Onsite primary power","note":"900 MW of Bloom fuel cells from 2027; TEPCO containerized initiative in Japan."},
  {"area":"carrier_longhaul","role":"plays","label":"Telecom networks and photonics","note":"Group networks plus IOWN photonics-electronics development."},
  {"area":"compute","role":"plays","label":"GPUaaS","note":"AI development platform available from a single GPU."},
  {"area":"rack_row","role":"adjacent","label":"Customer servers and racks","note":"Owned by tenants."},
  {"area":"cooling","role":"adjacent","label":"Cooling","note":"Supplied by equipment vendors."}]},
 {"type":"profit_pool","title":"What NTT's data center business earns, and what AI density changes","caption":"NTT's own figures for the fiscal year to March 2026, yen; not a market size. Passive is the data center landlord business, active/system is the IT services segment that holds it, compute is GPU capacity.","method":"Data Center Business revenue and EBITDA from NTT's supplementary data (internal management figures, including the REIT quarter); Global Solutions segment revenue from the full-year results. The fiscal 2030 row is NTT's own target, not a forecast by Faraday.","labels":{"layers":{"passive":"Data center landlord","active_system":"IT services segment","compute":"GPU capacity"},"shift":"AI density and onsite power"},"cites":["S2","S3","S4","S6"],"rows":[
  {"layer":"passive","item":"Data Center Business revenue, fiscal year to March 2026","value":"¥658.6 billion","unit":"JPY","kind":"reported","cpo_effect":"Grid limits push power on site: NTT DATA contracted 900 MW of fuel-cell primary power"},
  {"layer":"passive","item":"Data Center Business EBITDA, fiscal year to March 2026","value":"¥328.4 billion","unit":"JPY","kind":"reported","cpo_effect":""},
  {"layer":"passive","item":"Global Solutions data center EBITDA target, fiscal 2030","value":"¥400.0 billion (company target, est.)","unit":"JPY","kind":"company_estimate","cpo_effect":""},
  {"layer":"active_system","item":"Global Solutions segment revenue, fiscal year to March 2026","value":"¥5,004.6 billion","unit":"JPY","kind":"reported","cpo_effect":"Services sold on top of the halls; segment operating profit rose 50.7%, helped by the REIT gain"},
  {"layer":"compute","item":"GPUaaS revenue","value":"Not disclosed","unit":"JPY","kind":"unsized","cpo_effect":""},
  {"layer":"passive","item":"NTT revenue per megawatt of capacity","value":"Not disclosed","unit":"JPY per MW","kind":"unsized","cpo_effect":""}]},
 {"type":"peers","title":"Peers by layer","caption":"Latest reported quarter, year-over-year growth in reporting currency. Layers: passive here means data center landlords and operators; active/system means AI-dedicated capacity and GPU clouds. Segments and fiscal periods differ, so the comparison is not like for like.","method":"Organic or constant-currency growth where given. NTT's row is its group Data Center Business for April to June 2026, derived from internal management figures; its July to September comparison includes the REIT sale. CoreWeave's growth is derived from its revenue table.","labels":{"layers":{"passive":"Data center landlords and operators","active_system":"AI-dedicated capacity and GPU clouds"}},"cites":["S3","S7","S8","S9","S10","S11","S12"],"rows":[
  {"company":"NTT","segment":"Data Center Business","layer":"passive","currency":"JPY","growth":17.1,"growth_basis":"reported","revenue":"¥151.5 billion","note":"April to June 2026; internal management figures"},
  {"company":"Equinix","segment":"Company","layer":"passive","currency":"USD","growth":12,"growth_basis":"organic","revenue":"$2.571 billion","note":"Normalized and constant currency; 11% as reported"},
  {"company":"American Tower","segment":"Data Centers","layer":"passive","currency":"USD","growth":16.3,"growth_basis":"reported","note":"Cash revenue growth"},
  {"company":"Digital Realty","segment":"Company","layer":"passive","currency":"USD","growth":21,"growth_basis":"reported","revenue":"$1.9 billion"},
  {"company":"Iron Mountain","segment":"Company","layer":"passive","currency":"USD","growth":12.8,"growth_basis":"organic","revenue":"$2.0 billion","note":"Whole company, mostly storage; 13.5% reported"},
  {"company":"Applied Digital","segment":"Company","layer":"active_system","currency":"USD","growth":322,"growth_basis":"reported","revenue":"$341.9 million","note":"Fiscal quarter ended in August"},
  {"company":"CoreWeave","segment":"Company","layer":"active_system","currency":"USD","growth":168.2,"growth_basis":"reported","revenue":"$3,661 million","note":"Growth derived from $3,661 million against $1,365 million"}]},
 {"type":"signal_velocity","title":"Signal velocity, weighted","caption":"Tier-weighted operating signal against tier-weighted market commentary, per month, January to November 2026; raw distinct-headline counts in the data table. December is excluded because the window holds only its first days.","method":"Each distinct headline is weighted by source tier: issuer or partner release, filing or newswire 1.0, named trade or business publisher 0.6, social, aggregator or stock-commentary site 0.25. Each is classed by theme from its headline: operating (data centers, contracts, capacity, power, products, results), market commentary (share price, ratings, analysts, REIT units) or other.","cites":["S13"],"rows":vel_rows},
]

ue = {"metrics":[
  {"key":"incremental_margin","label":"Incremental operating margin, Global Solutions data centers, first half fiscal 2026 against second half fiscal 2025","value":"2.17%","kind":"derived","formula":"((19.1 + 21.2) - (24.5 + 14.7)) / ((116.9 + 138.3) - (102.1 + 102.3))","cites":["S3"]},
  {"key":"incremental_margin","label":"Incremental EBITDA margin, same halves","value":"3.35%","kind":"derived","formula":"((38.9 + 40.5) - (43.0 + 34.7)) / ((116.9 + 138.3) - (102.1 + 102.3))","cites":["S3"]},
  {"key":"capex_to_sales","label":"Data center capital investment to data center revenue, first half fiscal 2026","value":"84.9%","kind":"derived","formula":"(101.2 + 115.4) / (116.9 + 138.3)","cites":["S3"]},
  {"key":"capex_to_sales","label":"Data center capital investment to data center revenue, fiscal year to March 2026 (revenue includes the REIT quarter)","value":"72.6%","kind":"derived","formula":"377.9 / 520.3","cites":["S3"]},
  {"key":"incremental_roic","label":"Annualized half-on-half gain in operating profit over the rise in non-current assets in the year to September 2026","value":"~0.6%","kind":"estimate","formula":"((19.1 + 21.2) - (24.5 + 14.7)) x 2 / (2,500.3 - 2,134.0); pre-tax, before acquisition amortization, capacity not yet filled","cites":["S3"]},
  {"key":"customer_funding","label":"Cash from the NTT DC REIT sale as a share of fiscal 2025 data center capital investment (no customer prepayments disclosed)","value":"48.8%","kind":"derived","formula":"184,291 million / 377.9 billion","cites":["S3","S4"]},
  {"key":"other","label":"Annualized first-half operating profit over non-current assets, Global Solutions data centers","value":"3.2%","kind":"derived","formula":"(19.1 + 21.2) x 2 / 2,500.3","cites":["S3"]},
  {"key":"other","label":"Interest-bearing liabilities over annualized first-half EBITDA, Global Solutions data centers","value":"12.3 times","kind":"derived","formula":"1,947.8 / ((38.9 + 40.5) x 2)","cites":["S3"]},
  {"key":"other","label":"Orders backlog in years of first-half revenue run rate","value":"6.1 years","kind":"derived","formula":"3,113.4 / ((116.9 + 138.3) x 2)","cites":["S3"]}],
 "absorption":[
  {"scenario":"Data center revenue -10% against the first half of fiscal 2026, operating costs held","sales":"¥229.7 billion","net_income":"¥14.8 billion","margin":"6.4% (est.)","kind":"estimate"},
  {"scenario":"Data center revenue -20% against the first half of fiscal 2026, operating costs held","sales":"¥204.2 billion","net_income":"loss of ¥10.7 billion","margin":"-5.3% (est.)","kind":"estimate"},
  {"scenario":"EBITDA margin back to the second half of fiscal 2025 on first-half revenue, depreciation held","sales":"¥255.2 billion","net_income":"¥57.9 billion","margin":"22.7% (est.)","kind":"estimate"}],
 "verdict":"NTT's data center business is in a heavy build phase, and its returns do not yet show the capital working. Capital investment ran at 84.9% of revenue in the first half, the incremental operating margin between halves was 2.17%, and annualized operating profit was about 3.2% of non-current assets, with interest-bearing liabilities at 12.3 times annualized EBITDA. What would prove the build is the EBITDA margin recovering toward the 38.0% of the second half of fiscal 2025 as new capacity fills; our scenario puts operating profit at about ¥57.9 billion a half if it did. No cost of capital appears in the sources, so this briefing makes no accretion claim.",
 "cites":["S3","S4"]}

take = {"position":"We think NTT owns one of the few data center platforms with the scale, power deals and parent-group backing to win large AI campuses, but the current numbers show a business spending ahead of its returns: margins are falling as capacity opens, the backlog shrank in the second quarter, and the year's forecast leans on an unexplained second half.",
 "basis":"About 2,000 MW of capacity with plans for over 2,700 MW; a ¥3,113.4 billion data center backlog; 900 MW of contracted onsite power; data center capital investment at 84.9% of revenue and an incremental operating margin of 2.17% in the first half; a forecast that implies ¥146.6 billion of second-half data center EBITDA against ¥79.4 billion in the first. This is market intelligence, not investment advice.",
 "confidence":"moderate",
 "personas":[
  {"persona":"hyperscale_procurement","implication":"NTT is solving for power before buyers ask: 900 MW of onsite fuel cells starting in 2027 and plans for over 2,700 MW of capacity mean it can offer delivery dates in power-constrained markets. Buyers should ask which sites the Bloom capacity serves and how fuel-cell power is priced against grid power in the lease.","cites":["S4","S6"]},
  {"persona":"institutional_investors","implication":"The test is the second half. NTT's data center EBITDA forecast of ¥226.0 billion requires ¥146.6 billion in the second half against ¥79.4 billion in the first, and assets held for sale jumped to ¥127,001 million without explanation. Watch whether the gap is closed by operations or by another asset sale, and whether margins recover as halls fill.","cites":["S1","S3"]},
  {"persona":"competing_vendors","implication":"NTT is moving into layers others sell: onsite power with Bloom, GPU capacity through GPUaaS, and photonics through IOWN. Power and cooling suppliers should expect NTT to buy at gigawatt scale and to favour solutions that bring capacity online ahead of grid connections, as the Bloom agreement does.","cites":["S2","S6"]}]}

change_view = [
 {"title":"Margins keep falling as capacity opens","text":"Our view assumes the drop in EBITDA margin from 38.0% to 31.1% reflects new halls that have not yet filled. If margins do not recover as they fill, the business carries interest-bearing liabilities of 12.3 times annualized EBITDA on a thin return, and on our estimate a 10% fall in revenue with costs held would cut first-half operating profit from ¥40.3 billion to about ¥14.8 billion."},
 {"title":"The second half depends on a sale","text":"The data center EBITDA forecast implies ¥146.6 billion in the second half. If that depends on another REIT-style asset sale rather than operations, the recurring earnings power is closer to the first half's ¥79.4 billion, and the fiscal 2030 target of ¥400.0 billion would rest on capital recycling more than on leasing."},
 {"title":"The AI pipeline does not convert","text":"The Osaka project and the Thailand MoU are not orders, and orders in the first half covered only 0.86 times revenue while the backlog fell. If large AI customers sign with other operators, NTT's capacity plan of over 2,700 MW would fill more slowly than its capital spending."},
]

watch = [
 {"when":"Early February 2027, results for the nine months to December 2026","date":"2027-02-05","estimated":True,"trigger":"Whether Global Solutions data center EBITDA is on track for the ¥226.0 billion annual forecast, which needs ¥146.6 billion in the second half, and whether the assets held for sale are sold.","cites":["S1","S3"]},
 {"when":"First quarter 2027, Osaka data center","date":"2027-03-31","estimated":True,"trigger":"Whether NTT DATA confirms the reported ¥1 trillion Osaka data center with Anthropic.","cites":["S15"]},
 {"when":"Mid-May 2027, full-year results","date":"2027-05-12","estimated":True,"trigger":"Full-year data center EBITDA against the forecast, capital investment against the ¥2,473.0 billion plan, and the first progress report toward the ¥400.0 billion fiscal 2030 target.","cites":["S2","S3"]},
 {"when":"2027, first Bloom fuel-cell shipments","date":"2027-06-30","estimated":True,"trigger":"Initial shipments under the 900 MW onsite power agreement, and which data center projects they serve.","cites":["S6"]},
 {"when":"2027, Thailand project","date":"2027-09-30","estimated":True,"trigger":"Whether the B.Grimm Power MoU for a 400 MW data center becomes a definitive agreement.","cites":["S14"]},
]

spec = {
 "company_uid":"cmp_ccb3669c87b2d028",
 "title":"NTT: a top-three data center operator spending ahead of its returns",
 "subtitle":"NTT's data center business grew 17.1% in its first fiscal quarter and has a ¥3,113.4 billion backlog, but margins fell as capital investment reached 84.9% of revenue.",
 "punchline":"NTT has the capacity, power deals and backlog to win large AI campuses, but its data center margins are falling while it spends, so the value of the build depends on halls filling and a strong second half.",
 "tier":"standard","as_of":"2026-12-03","byline":"Faraday Intelligence",
 "thesis":"NTT, the Japanese telecom group, runs the third-largest data center platform in the world outside China at about 2,000 MW, with a ¥3,113.4 billion backlog and 900 MW of contracted onsite power. Its data center revenue is growing in the high teens, but margins are falling as new capacity opens, capital spending runs near revenue, and this year's forecast leans on a second half NTT has not explained.",
 "logo":None,
 "tiles":[
  {"value":"~2,000 MW","label":"NTT Group data center power receiving capacity, third largest worldwide excluding China; plans for over 2,700 MW","cites":["S4"]},
  {"value":"¥176.8 billion","label":"Group Data Center Business revenue, July to September 2026; first-quarter growth 17.1%","cites":["S3"]},
  {"value":"¥3,113.4 billion","label":"Global Solutions data center orders backlog at the end of September 2026","cites":["S3"]},
  {"value":"84.9%","label":"Data center capital investment to data center revenue, first half of the fiscal year to March 2027","cites":["S3"]}],
 "sections":sections,"figures":figures,"take":take,"unit_economics":ue,"change_view":change_view,"watch":watch,
 "sources":sources,"derived":derived,
 "change_log":"v1, 2026-12-03: spec written from BL4 evidence pack c612ed36-d8c9-41fb-9a73-5884dcfef41a and NTT investor-relations documents fetched 2026-12-03."}
json.dump(spec, open(f"{d}/spec.json","w"), ensure_ascii=False, indent=1)
print("ok")
