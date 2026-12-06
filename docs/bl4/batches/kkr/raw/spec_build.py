import json, sys
d = sys.argv[1]
vel = json.load(open(f"{d}/raw/velocity.json"))

derived = []
def D(value, formula, inputs):
    derived.append({"value": value, "formula": formula, "inputs": [{"value": v, "source": s} for v, s in inputs]})

S1 = "S1"
Q3FEE = [("1,201,108", S1), ("327,864", S1), ("326,347", S1), ("1,063,553", S1), ("328,124", S1), ("73,177", S1)]
# --- core unit economics (Q3 2026 10-Q, $ thousands)
D("72.5%", "(1315970 - 1032936) / ((1201108 + 327864 + 326347) - (1063553 + 328124 + 73177))",
  [("1,315,970", S1), ("1,032,936", S1)] + Q3FEE)
D("73.0%", "(3546493 - 2742293) / ((3643576 + 801842 + 604808) - (2976650 + 823882 + 148191))",
  [("3,546,493", S1), ("2,742,293", S1), ("3,643,576", S1), ("801,842", S1), ("604,808", S1), ("2,976,650", S1), ("823,882", S1), ("148,191", S1)])
D("37.0%", "(1315970 - 1032936 - 220000) / ((1201108 + 327864 + 326347) - (1063553 + 328124 + 73177) - 220000)",
  [("1,315,970", S1), ("1,032,936", S1), ("$ 220 million", S1)] + Q3FEE)
D("58.8%", "(3546493 - 2742293 - 380000) / ((3643576 + 801842 + 604808) - (2976650 + 823882 + 148191) - 380000)",
  [("3,546,493", S1), ("2,742,293", S1), ("$ 380 million", S1), ("3,643,576", S1), ("801,842", S1), ("604,808", S1), ("2,976,650", S1), ("823,882", S1), ("148,191", S1)])
D("70.9%", "1315970 / (1201108 + 327864 + 326347)", [("1,315,970", S1), ("1,201,108", S1), ("327,864", S1), ("326,347", S1)])
D("70.5%", "1032936 / (1063553 + 328124 + 73177)", [("1,032,936", S1), ("1,063,553", S1), ("328,124", S1), ("73,177", S1)])
D("27.4%", "(1315970 - 1032936) / 1032936 * 100", [("1,315,970", S1), ("1,032,936", S1)])
D("29.3%", "(3546493 - 2742293) / 2742293 * 100", [("3,546,493", S1), ("2,742,293", S1)])
D("89.4%", "(326347 - 73177) / (1315970 - 1032936) * 100", [("326,347", S1), ("73,177", S1), ("1,315,970", S1), ("1,032,936", S1)])
D("4.5 times", "326347 / 73177", [("326,347", S1), ("73,177", S1)])
D("0.79%", "115378 / 14607553 * 100", [("115,378", S1), ("14,607,553", S1)])
D("2.28%", "115378 / (3643576 + 801842 + 604808) * 100", [("115,378", S1), ("3,643,576", S1), ("801,842", S1), ("604,808", S1)])
D("134.4%", "(3546493 - 2742293) / (115378 + 176640 + 306289) * 100",
  [("3,546,493", S1), ("2,742,293", S1), ("115,378", S1), ("176,640", S1), ("306,289", S1)])
D("96.5%", "100 - 28548565 / (804388 * 1000) * 100", [("28,548,565", S1), ("804,388", S1)])
D("0.90%", "394904 * 4 / (176485 * 1000) * 100", [("394,904", S1), ("176,485", S1)])
D("12.8%", "(394904 - 350225) / 350225 * 100", [("394,904", S1), ("350,225", S1)])
D("$236.5 million", "21.5 * 0.011 * 1000", [("$21.5 billion", S1), ("1.1%", S1)])
D("27.7%", "223 / 804 * 100", [("$223 billion", S1), ("$804 billion", S1)])
D("26.3%", "211719 / 804388 * 100", [("211,719", S1), ("804,388", S1)])
D("19.9%", "3805 / 19150 * 100", [("3,805", S1), ("19,150", S1)])
D("$19.15 billion", "19150 / 1000", [("19,150", S1)])
D("$15.46 billion", "15460 / 1000", [("15,460", S1)])
D("47.8%", "(197593 - 103083) / 197593 * 100", [("103,083", S1), ("197,593", S1)])
D("26.7%", "(324680 - 256350) / 256350 * 100", [("324,680", S1), ("256,350", S1)])
D("12.9%", "(1201108 - 1063553) / 1063553 * 100", [("1,201,108", S1), ("1,063,553", S1)])
D("$891.2 million", "(514920 + 376317) / 1000", [("514,920", S1), ("376,317", S1)])
D("$1,201.1 million", "1201108 / 1000", [("1,201,108", S1)])
D("$1,063.6 million", "1063553 / 1000", [("1,063,553", S1)])
D("$73.2 million", "73177 / 1000", [("73,177", S1)])
D("$14,607.6 million", "14607553 / 1000", [("14,607,553", S1)])
D("$28,548.6 million", "28548565 / 1000", [("28,548,565", S1)])
D("3.55%", "28548565 / (804388 * 1000) * 100", [("28,548,565", S1), ("804,388", S1)])
D("$7,143.2 million", "7143210 / 1000", [("7,143,210", S1)])
D("$115.4 million", "115378 / 1000", [("115,378", S1)])
D("$176.6 million", "176640 / 1000", [("176,640", S1)])
D("$306.3 million", "306289 / 1000", [("306,289", S1)])
D("$804.2 million", "(3546493 - 2742293) / 1000", [("3,546,493", S1), ("2,742,293", S1)])
D("$283.0 million", "(1315970 - 1032936) / 1000", [("1,315,970", S1), ("1,032,936", S1)])
D("$1,316.0 million", "1315970 / 1000", [("1,315,970", S1)])
D("$1,032.9 million", "1032936 / 1000", [("1,032,936", S1)])
D("$1,855.3 million", "(1201108 + 327864 + 326347) / 1000", [("1,201,108", S1), ("327,864", S1), ("326,347", S1)])
D("$326.3 million", "326347 / 1000", [("326,347", S1)])
D("$394.9 million", "394904 / 1000", [("394,904", S1)])
D("$350.2 million", "350225 / 1000", [("350,225", S1)])
D("$333.2 million", "333193 / 1000", [("333,193", S1)])
D("$103.1 million", "103083 / 1000", [("103,083", S1)])
D("$197.6 million", "197593 / 1000", [("197,593", S1)])
D("$3,546.5 million", "3546493 / 1000", [("3,546,493", S1)])
D("$5,050.2 million", "(3643576 + 801842 + 604808) / 1000", [("3,643,576", S1), ("801,842", S1), ("604,808", S1)])
D("$6,704 million", "6704", [("6,704", S1)])
D("$20,132 million", "20132", [("20,132", S1)])
D("$26,100 million", "26100", [("26,100", S1)])
D("$4,282 million", "4282", [("4,282", S1)])
D("$3,805 million", "3805", [("3,805", S1)])
# --- absorption scenarios (estimates), base = Q3 2026 fee revenue and FRE
D("$1,669.8 million", "(1201108 + 327864 + 326347) * 0.9 / 1000", [("1,201,108", S1), ("327,864", S1), ("326,347", S1)])
D("$1,130.4 million", "(1315970 - (1201108 + 327864 + 326347) * 0.1) / 1000", [("1,315,970", S1), ("1,201,108", S1), ("327,864", S1), ("326,347", S1)])
D("67.7%", "(1315970 - (1201108 + 327864 + 326347) * 0.1) / ((1201108 + 327864 + 326347) * 0.9)", [("1,315,970", S1), ("1,201,108", S1), ("327,864", S1), ("326,347", S1)])
D("$1,529.0 million", "(1201108 + 327864) / 1000", [("1,201,108", S1), ("327,864", S1)])
D("$989.6 million", "(1315970 - 326347) / 1000", [("1,315,970", S1), ("326,347", S1)])
D("64.7%", "(1315970 - 326347) / (1201108 + 327864)", [("1,315,970", S1), ("326,347", S1), ("1,201,108", S1), ("327,864", S1)])
D("$1,162.9 million", "(1315970 - (1201108 + 327864 + 326347) * 0.1 + 324680 * 0.1) / 1000",
  [("1,315,970", S1), ("1,201,108", S1), ("327,864", S1), ("326,347", S1), ("324,680", S1)])
D("69.6%", "(1315970 - (1201108 + 327864 + 326347) * 0.1 + 324680 * 0.1) / ((1201108 + 327864 + 326347) * 0.9)",
  [("1,315,970", S1), ("1,201,108", S1), ("327,864", S1), ("326,347", S1), ("324,680", S1)])
# --- peers
D("58.2%", "1572052 / (2159457 + 540129)", [("1,572,052", "S5"), ("2,159,457", "S5"), ("540,129", "S5")])
# --- financials ($ millions): fee revenue = management fees + transaction and monitoring fees, net + fee related performance revenues
fin = [
 ("Q1 2025", (917334, 261509, 21277), 822603, "S3"),
 ("Q2 2025", (995763, 234249, 53737), 886754, "S2"),
 ("Q3 2025", (1063553, 328124, 73177), 1032936, "S1"),
 ("Q1 2026", (1192504, 252709, 23762), 1016375, "S3"),
 ("Q2 2026", (1249964, 221269, 254699), 1214148, "S2"),
 ("Q3 2026", (1201108, 327864, 326347), 1315970, "S1"),
]
fin_rows = {}
for p, parts, fre, src in fin:
    r1, r2 = round(sum(parts) / 1000, 1), round(fre / 1000, 1)
    D(f"{r1:,.1f}", f"({parts[0]} + {parts[1]} + {parts[2]}) / 1000", [(f"{x:,}", src) for x in parts])
    D(f"{r2:,.1f}", f"{fre} / 1000", [(f"{fre:,}", src)])
    fin_rows[p] = {"period": p, "sales": r1, "net_income": r2}
# Q4 2025 = full year 2025 (10-K) less first nine months of 2025 (Q3 2026 10-Q)
D("1,426.5", "((4100841 + 1092577 + 181784) - (2976650 + 823882 + 148191)) / 1000",
  [("4,100,841", "S4"), ("1,092,577", "S4"), ("181,784", "S4"), ("2,976,650", S1), ("823,882", S1), ("148,191", S1)])
D("972.0", "(3714313 - 2742293) / 1000", [("3,714,313", "S4"), ("2,742,293", S1)])
fin_rows["Q4 2025"] = {"period": "Q4 2025", "sales": 1426.5, "net_income": 972.0}
order = ["Q1 2025", "Q2 2025", "Q3 2025", "Q4 2025", "Q1 2026", "Q2 2026", "Q3 2026"]
fin_rows = [fin_rows[p] for p in order]
D("$3,714.3 million", "3714313 / 1000", [("3,714,313", "S4")])
D("$822.6 million", "822603 / 1000", [("822,603", "S3")])
D("$972.0 million", "(3714313 - 2742293) / 1000", [("3,714,313", "S4"), ("2,742,293", S1)])

def P(text, cites):
    return {"text": text, "cites": cites}

sections = [
 {"heading": "The order book: what KKR committed to digital infrastructure", "kicker": "KKR sells no capacity; its demand evidence is the capital it raises and commits, and in 2026 that capital moved from buying single assets to building an integrated data center, power and fiber platform.", "paragraphs": [
  P("The year's defining commitment was Helix Digital Infrastructure. KKR launched it in June 2026 as an integrated AI infrastructure platform spanning hyperscale data-center development and operations, power generation, transmission and distribution, and fiber connectivity, with more than $10 billion of long-duration capital commitments from founding investors including KKR, the Kuwait Investment Authority, NVIDIA and Vistra. It is led by former AWS chief executive Adam Selipsky; NVIDIA is the strategic technology partner and Vistra the preferred power partner. In September Samsung Electronics and five Samsung affiliates committed a combined $1 billion, with Samsung Electronics contributing $500 million.", ["S11", "S12"]),
  P("Helix is now buying and building. Vistra, Diamondback Energy and Helix announced a joint venture to create a bridge-to-grid power solution for an AI data center campus at Bryant Ranch near Midland, Texas, an investment reported at $2.3 billion. Earlier in the year KKR and Oak Hill Capital made a new $2 billion investment in the data center operator GTR for European expansion, and a KKR-led consortium agreed to acquire STT GDC for $10.9 billion. In Korea, SK Telecom's AI data center company SK Horizon is backed by KRW 3.08 trillion (USD 2.24 billion) of investment from KKR and an IMM Investment-Stonebridge consortium, with a planned total capacity of 318 MW.", ["S13", "S24", "S16", "S18"]),
  P("None of these is a purchase commitment by a customer. Samsung did not disclose Helix's valuation, named sites, capacity targets or hyperscaler customers, and no supply contract with Samsung affiliates was announced; the Texas campus is a joint venture, not a lease. Each headline value is capital committed or a deal price, a ceiling on what will be deployed rather than a minimum anyone must buy. The one disclosed demand signal is indirect: Helix is among the prospective buyers being pitched majority stakes in U.S. operators such as EdgeCore, in a sale season where the DataBank deal alone could reach $25 billion.", ["S11", "S13", "S23"]),
  P("KKR is also harvesting. Ecolab agreed to buy the liquid cooling company CoolIT Systems from funds led by KKR for $4.75 billion in cash, 29x and 24x estimated next 12-months and 2027 adjusted EBITDA, and the deal closed in July. KKR, Singtel and Tata Communications are reportedly preparing to sell their stakes in STT GDC India. KKR's own filing shows the cycle at work: Global Impact Fund II, which held CoolIT, carries a gross IRR of 55.6% and a gross multiple of 2.2 times.", ["S14", "S22", "S1"]),
 ]},
 {"heading": "The numbers", "kicker": "Fee related earnings rose 27.4% in the third quarter and 29.3% over nine months, but most of the quarter's gain came from performance-linked fees rather than from management fees.", "paragraphs": [
  P("In the third quarter of 2026 KKR's Asset Management segment earned management fees of $1,201.1 million, up from $1,063.6 million, and fee related performance revenues of $326.3 million against $73.2 million. Fee related earnings reached $1,316.0 million against $1,032.9 million a year earlier, a 27.4% rise, and $3,546.5 million over nine months. We measure fee revenue as management fees, transaction and monitoring fees, net, and fee related performance revenues; it was $1,855.3 million in the quarter and $5,050.2 million over nine months.", ["S1"]),
  P("The quality of that growth needs a caveat. From the second quarter of 2026 KKR reports realized performance fees from its K-Series private equity vehicles inside fee related performance revenues; in the third quarter approximately $220 million, and $380 million over nine months, arrived that way, and KKR did not recast prior periods. The rise in fee related performance revenues explains 89.4% of the quarter's gain in fee related earnings. Management fees grew 12.9% while fee related compensation grew 26.7%.", ["S1"]),
  P("Real Assets, the business line that holds infrastructure and the digital platforms, is where the data center thesis shows up. Its management fees rose 12.8% to $394.9 million in the quarter, helped by infrastructure K-Series vehicles and Asia Infrastructure III. Real Assets AUM reached $211.7 billion, with $6,704 million of new capital raised in the quarter from infrastructure K-Series vehicles and Helix Digital Infrastructure, and the infrastructure portfolio rose 4% in value. Firm-wide, KKR managed $804 billion, of which $223 billion comes from Global Atlantic, its insurer.", ["S1"]),
  P("Seven quarters of fee related earnings show a rising line with one dip: $822.6 million in the first quarter of 2025, $1,032.9 million in the third, $972.0 million in the fourth (derived as the full year's $3,714.3 million less nine months), then three consecutive gains to $1,316.0 million. Realized performance income is lumpier: Real Assets realized $103.1 million in the third quarter against $197.6 million a year earlier, when KKR sold its stakes in Pinnacle Towers and Metronet, a fiber business.", ["S1", "S3", "S4"]),
 ]},
 {"heading": "Unit economics: a fee stream on long-duration infrastructure capital", "kicker": "Each extra dollar of fee revenue earned 72.5 cents of fee related earnings in the third quarter, but stripping out the reclassified K-Series fees leaves an underlying incremental margin nearer 37.0% (estimate).", "paragraphs": [
  P("On our fee revenue basis the incremental margin was 72.5% in the third quarter against a year earlier and 73.0% over nine months, and the quarter's fee related earnings margin edged up to 70.9% from 70.5%. Those ratios flatter the run-rate. If the roughly $220 million of reclassified K-Series fees had carried no matching cost, the quarter's incremental margin would fall to about 37.0%, and the nine-month figure to about 58.8% (estimates; we assume the reclassified fees carried no associated compensation).", ["S1"]),
  P("KKR itself spends little on hard assets. Purchases of fixed assets were $115.4 million in the first nine months of 2026, 0.79% of GAAP revenues of $14,607.6 million, or 2.28% of fee revenue. The data center capital sits in funds, vehicles and Helix. As a proxy for outside funding, Asset Management segment assets of $28,548.6 million equal about 3.55% of AUM, so roughly 96.5% of the capital KKR is paid to manage is not on its own asset management balance sheet; the proxy overstates KKR's own share because segment assets include receivables and cash.", ["S1"]),
  P("A rough incremental return follows. The nine-month gain in fee related earnings of $804.2 million, against fixed-asset purchases of $115.4 million, acquisitions of $176.6 million and $306.3 million of stock recorded in paid-in capital for the Arctos acquisition, gives about 134.4% before tax (estimate, same-period basis). The ratio is high because the business is capital-light, and it is inflated by the K-Series reclassification; it says nothing about the returns inside the funds.", ["S1"]),
  P("The fee rate is the other lever. Annualizing third-quarter Real Assets management fees over fee paying Real Assets AUM of $176.5 billion gives about 0.90% a year (estimate). KKR also discloses $21.5 billion of uncalled real assets commitments not yet earning fees, at an average annual fee rate of approximately 1.1%, which would add about $236.5 million a year once deployed, a date KKR says is not guaranteed. Its latest flagship infrastructure fund, Global Infrastructure Investors V, has $19.15 billion of commitments of which $15.46 billion is uncalled, so only 19.9% is invested.", ["S1"]),
 ]},
 {"heading": "Capacity and the value chain: where KKR plays", "kicker": "KKR now underwrites the whole site, from the generator and the transmission line to the building and the fiber, and has sold out of the cooling layer at a high multiple.", "paragraphs": [
  P("Helix's design is the strategic shift. Rather than treating a data center, generation capacity and network connectivity as separate investments, it coordinates them for hyperscale customers, and the Samsung group adds construction, thermal management, data center operation and battery backup capabilities, though without disclosed contracts. KKR's older footprint is large: a secondary profile counts a $15B take-private of CyrusOne in 2022 with GIP, $29B+ invested across 22 digital infrastructure companies in data centers and fiber, and a KKR-ECP $50B strategic partnership for data centers and power announced in October 2024.", ["S11", "S17"]),
  P("At the compute layer KKR is a financier rather than an owner. NVIDIA signed memorandums of understanding with Apollo, BlackRock, Blackstone, Brookfield, Goldman Sachs and KKR to establish independent compute financing platforms aimed at mobilizing more than $500 billion of third-party capital. KKR's allocation of that target is not disclosed. Interconnection and retail colocation remain with operators such as Equinix and Digital Realty, and the cooling layer is now an exit: CoolIT went to Ecolab, which expects about $550M of CoolIT revenue in the next 12 months.", ["S19", "S15"]),
 ]},
 {"heading": "The wallet: what each layer earns", "kicker": "", "paragraphs": [
  P("Digital infrastructure reaches KKR's income statement in three streams: management fees, of which Real Assets earned $394.9 million in the quarter; fee related performance revenues, $326.3 million firm-wide; and realized performance income when assets are sold, such as the $333.2 million from Global Impact Fund II, mainly the CoolIT sale. The capital at work dwarfs those fees, but no source in this briefing gives the data center share of Real Assets fees or Helix's fee terms, so KKR's cut of tenant spending is not sized.", ["S1", "S14"]),
  P("The architecture shift is from asset-by-asset buying to platforms that sell hyperscalers a bundle of land, power, building and fiber, financed by long-duration capital. The risk to the wallet is crowding: private equity accounted for $45.70 billion, or 72%, of the $63.35 billion invested in U.S. data centers in 2025, according to S&P Global Market Intelligence, and power availability is a key driver of deal pricing. If more capital chases the same sites, entry prices rise and the fee stream grows while fund returns compress.", ["S16"]),
 ]},
 {"heading": "Against the peer set", "kicker": "", "paragraphs": [
  P("Among alternative asset managers KKR grew fee related earnings 27.4% in the third quarter, against 23.0% at Apollo, 14% at Blue Owl and 6% at Blackstone, though KKR's figure carries the K-Series reclassification. Margins are not comparable across firms: KKR's 70.9% on our fee revenue basis compares with 58.4% at Apollo, 58.8% at Blue Owl and 58.2% at Blackstone, each on its own definition. The data center owner-operators grew their top lines 12% at Equinix on a normalized and constant currency basis (11% reported) and 21% at Digital Realty. No source gives a market share for KKR itself; the layers are not substitutes, so the comparison is not like for like.", ["S1", "S5", "S6", "S7", "S8", "S9"]),
 ]},
 {"heading": "Market dynamics", "kicker": "Faraday's weighted signal on KKR peaked in June and August, when Helix launched and the NVIDIA and SK Horizon deals landed, and operating news outweighed market commentary in every month.", "paragraphs": [
  P("Faraday's weighted signal rose from 13.1 in January to 40.45 in June and 40.35 in August, then eased to 30.35 in November. The operating strand peaked at 35.35 in June, the month Helix launched, and held at 34.65 in September when Samsung joined. Market commentary stayed low until November, when it reached 10.00 against 17.95 for operating news, as coverage turned to KKR's share price and the STT GDC India sale talks.", ["S10"]),
  P("The financing backdrop is tightening at the edges. AI data center campuses may require $15–30B in insurance coverage, and KKR and Blackstone have walked away from data center loans where natural disaster insurance was insufficient. U.S. data center debt has surpassed $1.3 trillion. KKR has also joined the private-credit leaseback model: Meta and Apollo structured a ~$29B leaseback underwritten by Apollo, Brookfield, KKR, Carlyle AlpInvest and PIMCO, which set a market-clearing price for compute-factory debt.", ["S20", "S21", "S25"]),
 ]},
]

figures = [
 {"type": "agreements_timeline", "title": "Digital infrastructure commitments, sales and capital raises, 2026",
  "caption": "Each row starts in the month the commitment, sale or raise was disclosed or reported. Capital commitments and deal prices are ceilings on deployment; no row publishes a minimum purchase or committed lease.",
  "cites": ["S11", "S12", "S13", "S14", "S16", "S18", "S19", "S22", "S24"],
  "rows": [
   {"who": "GTR, European expansion (with Oak Hill Capital)", "date": "2026-02", "value": "$2 billion", "note": "New investment in the data center operator", "start": None, "end": None, "kind": "investment"},
   {"who": "CoolIT Systems sold to Ecolab", "date": "2026-03", "value": "$4.75 billion", "note": "Cash; 29x estimated next 12-months adjusted EBITDA; closed in July", "start": None, "end": None, "kind": "exit"},
   {"who": "STT GDC acquisition, KKR-led consortium", "date": "2026-05", "value": "$10.9 billion", "note": "Reported by S&P Global Market Intelligence", "start": None, "end": None, "kind": "investment"},
   {"who": "Helix Digital Infrastructure launch", "date": "2026-06", "value": "More than $10 billion", "note": "Long-duration commitments from KKR, Kuwait Investment Authority, NVIDIA and Vistra", "start": None, "end": None, "kind": "platform"},
   {"who": "NVIDIA compute financing memorandums", "date": "2026-08", "value": "More than $500 billion", "note": "Target across six partners; KKR's share not disclosed", "start": None, "end": None, "kind": "memorandum"},
   {"who": "SK Horizon, SK Telecom AI data center company", "date": "2026-09", "value": "USD 2.24 billion", "note": "With an IMM Investment-Stonebridge consortium; 318 MW planned", "start": None, "end": None, "kind": "investment"},
   {"who": "Samsung group commitment to Helix", "date": "2026-09", "value": "$1 billion", "note": "Samsung Electronics $500 million", "start": None, "end": None, "kind": "financing"},
   {"who": "STT GDC India stake sale", "date": "2026-11", "value": "Not disclosed", "note": "KKR, Singtel and Tata Communications reportedly appointing advisors", "start": None, "end": None, "kind": "exit"},
   {"who": "Bryant Ranch AI campus power joint venture, Texas", "date": "2026-12", "value": "$2.3 billion", "note": "Vistra, Diamondback Energy and Helix; bridge-to-grid power", "start": None, "end": None, "kind": "investment"},
  ]},
 {"type": "financials", "title": "KKR fee revenue and fee related earnings, by quarter",
  "caption": "$ millions, Asset Management segment, from the segment tables of each quarterly and annual report (converted from $ thousands). Fee revenue is management fees, transaction and monitoring fees, net, and fee related performance revenues. The fourth quarter of 2025 is derived as the full year less the first nine months. From the second quarter of 2026 fee related performance revenues include K-Series private equity fees that earlier periods reported elsewhere.",
  "labels": {"series": {"sales": "Fee revenue", "net_income": "Fee related earnings"}, "margin": "fee related earnings margin"},
  "cites": ["S1", "S2", "S3", "S4"], "rows": fin_rows},
 {"type": "unit_economics_bridge", "title": "From fee margin to capital: the unit economics bridge",
  "caption": "Left: fee related earnings margin on the base, the increment and the blend, third quarters. Centre: KKR's own fixed-asset purchases against its consolidated operating cash flow, nine months 2026. Right: fee related earnings under three stress cases (estimates).",
  "method": "Fee revenue is management fees, transaction and monitoring fees, net, and fee related performance revenues from the Asset Management segment table of the third-quarter report. Capital spending is purchases of fixed assets; operating cash is net cash provided by operating activities, which includes the insurance business. Absorption cuts third-quarter fee revenue by a tenth with costs fixed, removes fee related performance revenues, or cuts fee revenue by a tenth with fee related compensation falling in proportion.",
  "labels": {"funding": "Net cash from operating activities (consolidated)", "capital_head": "Capital: KKR's fixed-asset purchases vs operating cash", "absorption_head": "Absorption: fee related earnings if fees slip", "series": {"sales": "Fee revenue", "net_income": "Fee related earnings"}, "margin": "fee related earnings margin"},
  "cites": ["S1"],
  "rows": [
   {"panel": "margin", "label": "Q3 2025, base", "value": "70.5%", "kind": "derived"},
   {"panel": "margin", "label": "Year-over-year increment", "value": "72.5%", "kind": "derived"},
   {"panel": "margin", "label": "Q3 2026, blended", "value": "70.9%", "kind": "derived"},
   {"panel": "capital", "role": "capex", "label": "Purchases of fixed assets, nine months 2026", "value": "$115.4 million", "kind": "derived"},
   {"panel": "capital", "role": "funding", "label": "Net cash from operating activities, nine months 2026", "value": "$7,143.2 million", "kind": "derived"},
   {"panel": "absorption", "label": "Q3 2026, actual", "sales": "$1,855.3 million", "net_income": "$1,316.0 million", "margin": "70.9%", "kind": "derived"},
  ]},
 {"type": "where_they_play", "title": "Where KKR plays on a data center campus",
  "caption": "KKR's funds and Helix underwrite power, the building and fiber; KKR has exited the cooling layer and finances, rather than owns, compute.",
  "cites": ["S1", "S11", "S13", "S14", "S19"],
  "rows": [
   {"area": "power_train", "role": "plays", "label": "Generation, transmission and distribution", "note": "Helix spans power generation and T&D; Vistra is the preferred power partner; a $2.3 billion Texas bridge-to-grid joint venture."},
   {"area": "building_shell", "role": "plays", "label": "Hyperscale data center development", "note": "Helix develops and operates hyperscale data centers; Real Assets AUM $211.7 billion."},
   {"area": "carrier_longhaul", "role": "plays", "label": "Fiber connectivity", "note": "Fiber is one of Helix's four layers; KKR sold Metronet in the third quarter of 2025."},
   {"area": "cooling", "role": "adjacent", "label": "Liquid cooling, exited", "note": "CoolIT sold to Ecolab for $4.75 billion."},
   {"area": "compute", "role": "adjacent", "label": "Compute financing", "note": "NVIDIA memorandum to build a compute financing platform; KKR's share of the target is not disclosed."},
   {"area": "meet_me", "role": "adjacent", "label": "Interconnection", "note": "Run by operators such as Equinix and Digital Realty."},
  ]},
 {"type": "profit_pool", "title": "Where the digital infrastructure money sits, and what integrated platforms change",
  "caption": "USD. Quarterly fees, deal prices and capital commitments are shown side by side for scale only; they are different kinds of number. KKR's fee share of tenant spending is not sized: no source gives the data center share of Real Assets fees or Helix's fee terms.",
  "method": "Fees from the third-quarter 2026 report, converted from $ thousands where derived; deal values and commitments from the named secondary publishers.",
  "labels": {"layers": {"passive": "KKR fee and carry streams", "active_system": "Digital infrastructure assets and platforms", "compute": "Compute"}, "shift": "Integrated platforms"},
  "cites": ["S1", "S11", "S14", "S16", "S19"],
  "rows": [
   {"layer": "passive", "item": "KKR fee related earnings, Q3 2026", "value": "$1,316.0 million", "unit": "USD", "kind": "derived", "cpo_effect": "Platforms like Helix turn data center, power and fiber into one long-duration vehicle that pays management fees for longer"},
   {"layer": "passive", "item": "Real Assets management fees, Q3 2026", "value": "$394.9 million", "unit": "USD", "kind": "derived", "cpo_effect": ""},
   {"layer": "passive", "item": "Realized performance income, Global Impact Fund II (CoolIT sale), Q3 2026", "value": "$333.2 million", "unit": "USD", "kind": "derived", "cpo_effect": ""},
   {"layer": "active_system", "item": "Helix Digital Infrastructure committed capital at launch", "value": "$10 billion", "unit": "USD", "kind": "reported", "cpo_effect": "Hyperscalers buy a bundle of site, power and fiber instead of separate contracts"},
   {"layer": "active_system", "item": "STT GDC acquisition by KKR-led consortium", "value": "$10.9 billion", "unit": "USD", "kind": "reported", "cpo_effect": ""},
   {"layer": "active_system", "item": "CoolIT sale to Ecolab", "value": "$4.75 billion", "unit": "USD", "kind": "reported", "cpo_effect": ""},
   {"layer": "compute", "item": "KKR's share of NVIDIA's compute financing target", "value": "Not sized: the more than $500 billion target spans six partners and no source gives KKR's allocation", "unit": "USD", "kind": "unsized", "cpo_effect": ""},
  ]},
 {"type": "peers", "title": "Peers by layer",
  "caption": "Latest reported quarter, year-over-year growth in US dollars. Passive here means alternative asset managers, measured on fee related earnings; active/system means data center owner-operators, measured on revenue. The measures differ, so the comparison is not like for like.",
  "method": "Asset managers: growth in fee related earnings as reported (KKR derived from its segment table). Operators: revenue growth, constant-currency where given (Equinix normalized and constant currency).",
  "labels": {"layers": {"passive": "Alternative asset managers", "active_system": "Data center owner-operators"}},
  "cites": ["S1", "S5", "S6", "S7", "S8", "S9"],
  "rows": [
   {"company": "KKR", "segment": "Fee related earnings", "layer": "passive", "currency": "USD", "growth": 27.4, "growth_basis": "reported", "revenue": "FRE 1,315,970 (US$ thousands)", "note": "Includes reclassified K-Series fees; margin 70.9% on our fee revenue basis"},
   {"company": "Apollo", "segment": "Fee related earnings", "layer": "passive", "currency": "USD", "growth": 23.0, "growth_basis": "reported", "revenue": "FRE $802 (US$ millions)", "note": "FRE margin 58.4%"},
   {"company": "Blue Owl", "segment": "Fee related earnings", "layer": "passive", "currency": "USD", "growth": 14, "growth_basis": "reported", "revenue": "FRE 427,457 (US$ thousands)", "note": "FRE margin 58.8%"},
   {"company": "Blackstone", "segment": "Fee related earnings", "layer": "passive", "currency": "USD", "growth": 6, "growth_basis": "reported", "revenue": "FRE $1.6 billion", "note": "FRE margin 58.2% on fee revenue"},
   {"company": "Equinix", "segment": "Revenue", "layer": "active_system", "currency": "USD", "growth": 12, "growth_basis": "organic", "revenue": "$2.571 billion", "note": "Normalized and constant currency; 11% reported"},
   {"company": "Digital Realty", "segment": "Revenue", "layer": "active_system", "currency": "USD", "growth": 21, "growth_basis": "reported", "revenue": "$1.9 billion"},
  ]},
 {"type": "signal_velocity", "title": "Signal velocity, weighted",
  "caption": "Tier-weighted operating signal against tier-weighted market commentary, per month, January to November 2026; raw distinct-headline counts in the data table. December is excluded because the window holds only its first days.",
  "method": "Each distinct headline is weighted by source tier: issuer release, SEC filing or newswire 1.0, named trade or business publisher 0.6, social, aggregator or stock-commentary site 0.25. Each is classed by theme from its headline: operating (data centers, Helix, platforms, funds, deals, power, capacity, results), market commentary (share price, ratings, analysts, stakes) or other.",
  "cites": ["S10"],
  "rows": [{"month": x["m"], "raw": x["raw"], "weighted": float(x["weighted"]), "by_theme": {"operating": float(x["operating"]), "market": float(x["market"]), "other": float(x["other"])}} for x in vel]},
]

unit_economics = {
 "metrics": [
  {"key": "incremental_margin", "label": "Incremental fee related earnings margin, Q3 2026 against Q3 2025", "value": "72.5%", "kind": "derived", "formula": "(1,315,970 - 1,032,936) / ((1,201,108 + 327,864 + 326,347) - (1,063,553 + 328,124 + 73,177)); $ thousands, fee revenue = management fees + transaction and monitoring fees, net + fee related performance revenues", "cites": ["S1"]},
  {"key": "incremental_margin", "label": "Incremental fee related earnings margin, first nine months of 2026 against 2025", "value": "73.0%", "kind": "derived", "formula": "(3,546,493 - 2,742,293) / ((3,643,576 + 801,842 + 604,808) - (2,976,650 + 823,882 + 148,191))", "cites": ["S1"]},
  {"key": "incremental_margin", "label": "Incremental margin excluding reclassified K-Series fees, Q3 2026", "value": "37.0%", "kind": "estimate", "formula": "(1,315,970 - 1,032,936 - 220,000) / (390,465 - 220,000); removes approximately $220 million of K-Series fees from both lines, assuming no associated compensation", "cites": ["S1"]},
  {"key": "other", "label": "Fee related earnings margin, Q3 2026 (Q3 2025: 70.5%)", "value": "70.9%", "kind": "derived", "formula": "1,315,970 / (1,201,108 + 327,864 + 326,347)", "cites": ["S1"]},
  {"key": "capex_to_sales", "label": "Purchases of fixed assets to GAAP revenues, first nine months of 2026", "value": "0.79%", "kind": "derived", "formula": "115,378 / 14,607,553 x 100; consolidated GAAP revenues include the insurance business", "cites": ["S1"]},
  {"key": "capex_to_sales", "label": "Purchases of fixed assets to fee revenue, first nine months of 2026", "value": "2.28%", "kind": "derived", "formula": "115,378 / (3,643,576 + 801,842 + 604,808) x 100", "cites": ["S1"]},
  {"key": "incremental_roic", "label": "Incremental pre-tax return on fixed assets, acquisitions and Arctos stock, first nine months of 2026", "value": "134.4%", "kind": "estimate", "formula": "(3,546,493 - 2,742,293) / (115,378 + 176,640 + 306,289) x 100; nine-month gain in fee related earnings over fixed-asset purchases, acquisitions, net and Arctos stock recorded in paid-in capital, same-period basis, before tax", "cites": ["S1"]},
  {"key": "customer_funding", "label": "Share of AUM not matched by Asset Management segment assets (proxy for outside capital)", "value": "96.5%", "kind": "derived", "formula": "100 - 28,548,565 / (804,388 x 1,000) x 100; segment assets in $ thousands, AUM in $ millions", "cites": ["S1"]},
  {"key": "other", "label": "Annualized Real Assets management fee rate on fee paying Real Assets AUM, Q3 2026", "value": "0.90%", "kind": "estimate", "formula": "394,904 x 4 / (176,485 x 1,000) x 100; quarterly fees annualized", "cites": ["S1"]},
  {"key": "other", "label": "Annual fees on uncalled real assets commitments once deployed", "value": "$236.5 million", "kind": "estimate", "formula": "21.5 x 0.011 x 1,000; $21.5 billion at approximately 1.1%; timing not guaranteed", "cites": ["S1"]},
 ],
 "absorption": [
  {"scenario": "Fee revenue -10% against Q3 2026, costs held fixed", "sales": "$1,669.8 million", "net_income": "$1,130.4 million", "margin": "67.7% (est.)", "kind": "estimate"},
  {"scenario": "Fee related performance revenues fall to zero, costs held fixed", "sales": "$1,529.0 million", "net_income": "$989.6 million", "margin": "64.7% (est.)", "kind": "estimate"},
  {"scenario": "Fee revenue -10%, fee related compensation falls by the same 10%", "sales": "$1,669.8 million", "net_income": "$1,162.9 million", "margin": "69.6% (est.)", "kind": "estimate"},
 ],
 "verdict": "The digital infrastructure push looks attractive for KKR's shareholders because it needs little of their capital: fixed-asset purchases run at 0.79% of revenues and extra fee revenue earned 72.5 cents of fee related earnings in the quarter. No cost of capital appears in the sources, so this briefing makes no accretion claim for the funds or for Helix. The proof would be Real Assets management fees compounding as Global Infrastructure Investors V and Helix deploy, without leaning on reclassified performance fees.",
 "cites": ["S1"],
}

take = {
 "position": "We think KKR's data center business is best read as a long-duration fee stream wrapped around power: Helix bundles generation, buildings and fiber for hyperscalers, KKR earns fees with little of its own capital, and the real test is whether Real Assets fees keep compounding once the reclassified K-Series fees are set aside.",
 "basis": "Third-quarter 2026 fee related earnings of $1,316.0 million, up 27.4%, with fee related performance revenues explaining 89.4% of the gain; Real Assets management fees up 12.8%; Helix launched with more than $10 billion of commitments; CoolIT sold for $4.75 billion; fixed-asset purchases at 0.79% of revenues. This is market intelligence, not investment advice.",
 "confidence": "moderate",
 "personas": [
  {"persona": "hyperscale_procurement", "implication": "KKR now offers hyperscalers a single counterparty for site, power and fiber through Helix, backed by more than $10 billion of long-duration commitments and Vistra as preferred power partner. Expect bundled pricing and bridge-to-grid power, as at the $2.3 billion Texas campus; no Helix customer, site list or capacity target has been disclosed.", "cites": ["S11", "S13"]},
  {"persona": "institutional_investors", "implication": "KKR's 27.4% growth in fee related earnings is partly an accounting change: approximately $220 million of K-Series fees moved into fee related performance revenues, which explain 89.4% of the quarter's gain. Track Real Assets management fees, up 12.8%, and deployment of the $15.46 billion still uncalled in Global Infrastructure Investors V.", "cites": ["S1"]},
  {"persona": "competing_vendors", "implication": "For rival managers and developers, KKR is both buyer and seller: it sold CoolIT at 29x estimated next 12-months adjusted EBITDA while Helix shops for operators such as EdgeCore. Private equity already supplied 72% of U.S. data center investment in 2025, so sellers face a crowded but well-funded bid.", "cites": ["S14", "S23", "S16"]},
 ],
}

change_view = [
 {"title": "Fee growth proves to be reclassification", "text": "If management fees slow while the K-Series fees that now sit in fee related performance revenues fade, the 27.4% growth rate overstates the franchise. Our estimate: with fee related performance revenues at zero and costs held, third-quarter fee related earnings would fall from $1,316.0 million to about $989.6 million and the margin from 70.9% to 64.7%."},
 {"title": "Data center capital stops clearing", "text": "If lenders, insurers and buyers demand higher returns, as KKR's own retreat from loans with insufficient disaster insurance suggests they might, deployment of Global Infrastructure Investors V and Helix slows and the $21.5 billion of fee-eligible commitments stays idle. Fee revenue 10% below the third-quarter level with costs held would cut fee related earnings to about $1,130.4 million and the margin to 67.7% (estimate)."},
 {"title": "Helix stays a commitment, not a business", "text": "If Helix fails to sign hyperscale customers or close acquisitions such as a stake in EdgeCore, the more than $10 billion of commitments remain ceilings, Real Assets inflows depend on K-Series vehicles alone, and exits such as the STT GDC India sale become the main source of realized income, which fell 47.8% in Real Assets in the third quarter."},
]

watch = [
 {"when": "January 2027, STT GDC India stake sale", "date": "2027-01-31", "estimated": True, "trigger": "Whether KKR, Singtel and Tata Communications agree a sale of their STT GDC India stakes, and at what value; a test of exit pricing for Asian data center platforms.", "cites": ["S22"]},
 {"when": "Early February 2027, KKR fourth-quarter 2026 results", "date": "2027-02-05", "estimated": True, "trigger": "Whether management fees keep growing near the third quarter's 12.9% and Real Assets management fees near 12.8%, with fee related performance revenues no longer the main driver.", "cites": ["S1"]},
 {"when": "First quarter of 2027, Helix acquisitions", "date": "2027-03-31", "estimated": True, "trigger": "Whether Helix agrees a majority stake in a U.S. operator such as EdgeCore and names its first hyperscale customers.", "cites": ["S23", "S11"]},
 {"when": "First half of 2027, Texas campus power", "date": "2027-06-30", "estimated": True, "trigger": "Whether the $2.3 billion Vistra, Diamondback and Helix bridge-to-grid joint venture reaches financing and construction at Bryant Ranch.", "cites": ["S13"]},
]

sources = [
 {"id": "S1", "title": "KKR & Co. Inc. quarterly report for the period ended 30 September 2026 (Form 10-Q), verbatim excerpts", "url": "https://www.sec.gov/Archives/edgar/data/1404912/000140491226000034/kkr-20260930.htm", "date": "2026-11-09", "tier": "VRF", "used_for": "Segment results, K-Series reclassification, management fees by business line, realized performance income, AUM and FPAUM, cash flow statement, infrastructure fund metrics"},
 {"id": "S2", "title": "KKR & Co. Inc. quarterly report for the period ended 30 June 2026 (Form 10-Q), segment results", "url": "https://www.sec.gov/Archives/edgar/data/1404912/000140491226000027/kkr-20260630.htm", "date": "2026-08-06", "tier": "VRF", "used_for": "Second-quarter 2026 and 2025 Asset Management segment results"},
 {"id": "S3", "title": "KKR & Co. Inc. quarterly report for the period ended 31 March 2026 (Form 10-Q), segment results", "url": "https://www.sec.gov/Archives/edgar/data/1404912/000140491226000017/kkr-20260331.htm", "date": "2026-05-08", "tier": "VRF", "used_for": "First-quarter 2026 and 2025 Asset Management segment results"},
 {"id": "S4", "title": "KKR & Co. Inc. annual report for 2025 (Form 10-K), segment results", "url": "https://www.sec.gov/Archives/edgar/data/1404912/000140491226000007/kkr-20251231.htm", "date": "2026-02-27", "tier": "VRF", "used_for": "Full-year 2025 Asset Management segment results"},
 {"id": "S5", "title": "Blackstone third quarter 2026 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1393818/000119312526428297/d160590dex991.htm", "date": "2026-10-22", "tier": "VRF", "used_for": "Peer fee related earnings growth and margin"},
 {"id": "S6", "title": "Apollo third quarter 2026 earnings release (Form 8-K exhibit 99.2)", "url": "https://www.sec.gov/Archives/edgar/data/1858681/000185868126000063/agmearningsrelease3q2026.htm", "date": "2026-11-03", "tier": "VRF", "used_for": "Peer fee related earnings growth and margin"},
 {"id": "S7", "title": "Blue Owl third quarter 2026 earnings presentation (Form 8-K exhibit 99.2)", "url": "https://www.sec.gov/Archives/edgar/data/1823945/000182394526000050/blueowlearningsdeck93026.htm", "date": "2026-10-29", "tier": "VRF", "used_for": "Peer fee related earnings growth and margin"},
 {"id": "S8", "title": "Equinix third quarter 2026 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1101239/000110123926000178/a991eqix-q326xpr.htm", "date": "2026-10-28", "tier": "VRF", "used_for": "Peer revenue growth"},
 {"id": "S9", "title": "Digital Realty third quarter 2026 results release (Form 8-K exhibit 99.1)", "url": "https://www.sec.gov/Archives/edgar/data/1297996/000110465926120212/dlr-ex99d1.htm", "date": "2026-10-29", "tier": "VRF", "used_for": "Peer revenue growth"},
 {"id": "S10", "title": "Faraday evidence pack: KKR, distinct headlines per month, tier-weighted", "url": "faraday:evidence-pack/0b773201-31c0-4279-be03-dc5a6f945243", "date": "2026-12-05", "tier": "VRF", "used_for": "Weighted signal velocity"},
 {"id": "S11", "title": "Converge Digest: Samsung commits $1B to KKR's Helix AI infrastructure", "url": "https://convergedigest.com/samsung-1-billion-helix-ai-infrastructure/", "date": "2026-09-30", "tier": "SRC", "used_for": "Helix scope, founding investors, Samsung commitment and disclosure gaps"},
 {"id": "S12", "title": "Capital and Compute: Helix Digital Infrastructure launches with $10B+ in committed capital", "url": "https://capitalandcompute.net/blog/ai-data-center-financing-2026/", "date": "2026-09-29", "tier": "SRC", "used_for": "Helix launch"},
 {"id": "S13", "title": "W.Media: Vistra, Diamondback and Helix target US$ 2.3 billion investment in West Texas AI campus", "url": "https://w.media/vistra-diamondback-and-helix-target-us-2-3-billion-investment-in-west-texas-ai-campus/", "date": "2026-12-02", "tier": "SRC", "used_for": "Texas bridge-to-grid joint venture"},
 {"id": "S14", "title": "Memoori: Liquid cooling M&A, deals reshaping data centers in 2026", "url": "https://memoori.com/liquid-cooling-ma-deals-reshaping-data-centers-in-2026/", "date": "2026-08-19", "tier": "SRC", "used_for": "CoolIT sale price, multiple and closing"},
 {"id": "S15", "title": "Data Center Richness: Ecolab to acquire CoolIT Systems for $4.75B", "url": "https://datacenterrichness.substack.com/p/ecolab-to-acquire-coolit-systems", "date": "2026-03-20", "tier": "SRC", "used_for": "CoolIT projected revenue"},
 {"id": "S16", "title": "S&P Global Market Intelligence: Private equity investment surge sends US data center deals to 5-year high", "url": "https://www.spglobal.com/market-intelligence/en/news-insights/articles/2026/5/private-equity-investment-surge-sends-us-data-center-deals-to-5-year-high-100947405", "date": "2026-05-12", "tier": "SRC", "used_for": "Private equity share of U.S. data center investment, STT GDC price"},
 {"id": "S17", "title": "Bisnow: KKR invests billions in portfolio of Brookfield-backed Compass Datacenters (KKR data center strategy profile)", "url": "https://www.bisnow.com/national/news/data-center-capital-markets/kkr-invests-billions-in-portfolio-of-brookfield-backed-compass-datacenters-132236", "date": "2025-12-08", "tier": "SRC", "used_for": "Historical digital infrastructure footprint"},
 {"id": "S18", "title": "Subsea Cables: SK Telecom to establish SK Horizon for AI data center and subsea infrastructure expansion", "url": "https://www.subseacables.net/industry-news/sk-telecom-to-establish-sk-horizon-for-ai-data-center-and-subsea-infrastructure-expansion/", "date": "2026-09-01", "tier": "SRC", "used_for": "SK Horizon investment and capacity"},
 {"id": "S19", "title": "Converge Digest: NVIDIA and global capital giants target $500B+ financing for AI compute", "url": "https://convergedigest.com/nvidia-500-billion-ai-compute-financing-platforms/", "date": "2026-08-11", "tier": "SRC", "used_for": "Compute financing memorandums"},
 {"id": "S20", "title": "Investing.com: AI data centers are running into an insurance problem", "url": "https://www.investing.com/analysis/ai-data-centers-are-running-into-an-insurance-problem-200691349", "date": "2026-11-12", "tier": "SRC", "used_for": "Insurance capacity and loans KKR walked away from"},
 {"id": "S21", "title": "Crypto Briefing: Major lenders face challenges financing novel asset class, data centres", "url": "https://cryptobriefing.com/lenders-challenges-financing-data-centres/", "date": "2026-08-26", "tier": "SRC", "used_for": "U.S. data center debt"},
 {"id": "S22", "title": "W.Media: Key STT GDC India shareholders bring in advisors for stake sale", "url": "https://w.media/key-stt-gdc-india-shareholders-bring-in-advisors-for-stake-sale-report/", "date": "2026-11-05", "tier": "SRC", "used_for": "STT GDC India stake sale"},
 {"id": "S23", "title": "Bisnow: Data center firms DataBank, EdgeCore reportedly courting buyers", "url": "https://www.bisnow.com/national/news/data-center-capital-markets/databank-edgecore-courting-buyers-potential-sales-135412", "date": "2026-07-14", "tier": "SRC", "used_for": "Helix as prospective buyer of U.S. operators"},
 {"id": "S24", "title": "Data Center Knowledge: New data center developments, February 2026", "url": "https://www.datacenterknowledge.com/data-center-construction/new-data-center-developments-february-2026", "date": "2026-02-04", "tier": "SRC", "used_for": "GTR investment"},
 {"id": "S25", "title": "Global Data Center Hub: Why Meta's $26B leaseback rewrote AI infrastructure financing", "url": "https://www.globaldatacenterhub.com/p/why-metas-26b-leaseback-rewrote-ai", "date": "2026-05-20", "tier": "SRC", "used_for": "Hyperscaler leaseback underwritten in part by KKR"},
]

spec = {
 "company_uid": "cmp_18b38bcbe603c320",
 "title": "KKR: a fee stream built around power, buildings and fiber",
 "subtitle": "Helix bundles generation, data centers and fiber for hyperscalers on more than $10 billion of commitments, while KKR's own capital spending stays below 1% of revenues.",
 "punchline": "KKR earns from the AI build as a fee collector on long-duration capital wrapped around power, so the franchise is only as strong as Real Assets fees once the reclassified K-Series fees are set aside.",
 "tier": "standard",
 "as_of": "2026-12-05",
 "byline": "Faraday Intelligence",
 "thesis": "KKR has turned its digital infrastructure investing into a platform business: Helix bundles power generation, transmission, data centers and fiber for hyperscalers, backed by more than $10 billion of commitments. Fee related earnings rose 27.4% in the third quarter of 2026 while KKR's fixed-asset purchases stayed under 1% of revenues, but most of that gain came from reclassified K-Series performance fees. The durable signal is Real Assets management fees, up 12.8%.",
 "logo": None,
 "tiles": [
  {"value": "More than $10 billion", "label": "Long-duration capital committed to Helix Digital Infrastructure at launch, before Samsung's $1 billion", "cites": ["S11"]},
  {"value": "72.5%", "label": "Incremental fee related earnings margin, Q3 2026 against Q3 2025 (derived; about 37.0% excluding reclassified K-Series fees, estimate)", "cites": ["S1"]},
  {"value": "12.8%", "label": "Growth in Real Assets management fees, Q3 2026 against Q3 2025, to $394.9 million (derived)", "cites": ["S1"]},
  {"value": "$333.2 million", "label": "Q3 2026 realized performance income from Global Impact Fund II, mainly the CoolIT liquid cooling sale (derived)", "cites": ["S1"]},
 ],
 "sections": sections,
 "figures": figures,
 "take": take,
 "unit_economics": unit_economics,
 "change_view": change_view,
 "watch": watch,
 "sources": sources,
 "derived": derived,
 "change_log": "v1, 2026-12-05: spec written from BL4 evidence pack 0b773201-31c0-4279-be03-dc5a6f945243 and SEC EDGAR primary documents fetched the same day.",
}
json.dump(spec, open(f"{d}/spec.json", "w"), ensure_ascii=False, indent=1)
print("derived", len(derived))
