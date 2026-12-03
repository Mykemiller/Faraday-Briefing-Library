# Builds spec.json for the Capital Concentration Theater (BL4-10, FDY-581). Run from the topic folder.
import json, os, re
ROOT = '../..'
MAP = {}
for line in open('build/build-evidence.py'):
    m = re.match(r"\s*'(S\d+)': \('([^']+)','(S\d+)','([^']+)'\)", line)
    if m: MAP[m.group(1)] = (m.group(2), m.group(3))

def kind_of(title, tier):
    t = title.lower()
    if tier == 'SRC': return 'news'
    if '10-q' in t or 'prospectus' in t or ('8-k' in t and 'exhibit 99' not in t): return 'filing'
    return 'company_release'

USED = {
 'S2':'Microsoft quarter: cloud revenue, backlog, capital spending', 'S3':'Microsoft backlog timing, uncommenced leases, OpenAI interest and revenue',
 'S4':'Microsoft notes offering tranches', 'S5':'Alphabet quarter: Google Cloud growth', 'S6':'Alphabet capital expenditures, purchase commitments',
 'S7':'Alphabet proposed equity raise', 'S8':'Amazon quarter: AWS, capital spending, cash flow, 2026 outlook', 'S9':'Meta quarter: capital spending, revenue, cash, outlook',
 'S10':'Meta forward sale of shares', 'S11':'Meta notes offering', 'S12':'Oracle quarter: backlog, capital spending, free cash flow, equity program',
 'S13':'Oracle free cash flow timeline and leverage target', 'S14':'Oracle common stock and notes offerings', 'S15':'NVIDIA quarter: Data Center revenue, margin, outlook',
 'S16':'NVIDIA arrangements supporting neocloud customers', 'S17':'CoreWeave quarter: revenue, backlog, interest, capex plan, power', 'S18':'CoreWeave customer concentration and backlog timing',
 'S19':'CoreWeave convertible notes', 'S20':'Blackstone Digital Infrastructure Trust sale-leaseback terms', 'S21':'Blackstone assets under management and inflows',
 'S22':'Blue Owl assets under management by platform', 'S23':'Applied Digital lease and contracted revenue', 'S24':'Anthropic committed compute spend',
 'S25':'Anthropic and Amazon capacity agreement', 'S26':'Nebius financing facility', 'S27':'Equinix interest in the atNorth joint venture',
 'S28':'atNorth acquisition size and partners', 'S29':'AirTrunk capacity plan in Andhra Pradesh', 'S30':'CoreWeave capacity plans in India and Indonesia'}
sources = [{"id":"S1","title":"Faraday signals and taxonomy, The Capital Concentration, queried 3 December 2026","url":"faraday:evidence-pack/4ec70963-92f9-45ee-afed-499f8a6feec9","date":"2026-12-03","tier":"SRC","used_for":"Sectors, Threads, 90-day signal counts and monthly signal velocity","kind":"database"}]
for sid in sorted(MAP, key=lambda x:int(x[1:])):
    folder, key = MAP[sid]
    o = [x for x in json.load(open(os.path.join(ROOT, folder, 'spec.json')))['sources'] if x['id']==key][0]
    sources.append({"id":sid,"title":o['title'],"url":o['url'],"date":o['date'],"tier":o['tier'],"used_for":USED[sid],"kind":o.get('kind') or kind_of(o['title'],o['tier'])})

P = lambda text, *cites: {"text": text, "cites": list(cites)}
CAPEX = ["S8","S6","S2","S9"]
sections = [
 {"key":"forces","heading":"The forces at work","kicker":"Five forces, ranked by how much capital they move","paragraphs":[
  P("The first force is capex concentration. In the quarter to 30 September 2026, Amazon bought $77.3 billion of property and equipment, Alphabet's capital expenditures were $51.4 billion, Microsoft added $39.4 billion of property and equipment and Meta spent $34.91 billion, including principal payments on finance leases. Together that is $202.9 billion in a single quarter from four companies. Amazon still expects 2026 cash capital expenditures of approximately $220 billion, and Meta has narrowed its 2026 range to $135-145 billion. No other group of buyers in the sector operates at this scale, so the timing of their orders sets the order books of chip makers, equipment suppliers, developers and landlords. When these four accelerate, the whole supply chain accelerates; when one of them pauses, every supplier feels it within a quarter.", *CAPEX),
  P("The cash cost is visible in the filings. Amazon's free cash flow turned to an outflow of $42.4 billion for the trailing twelve months, driven primarily by a $94.8 billion year-over-year increase in purchases of property and equipment, even though operating cash flow reached $168.3 billion. Alphabet reports $924.4 billion of material purchase commitments, $213.4 billion of them due within 12 months. Microsoft has $364.6 billion of leases, primarily for data centers, that had not yet commenced and will start between fiscal year 2027 and fiscal year 2034. These are not plans that can be reversed in a quarter. They are contracts, and they keep the spending concentrated even if sentiment turns.", "S8","S6","S3"),
  P("The second force is backlog concentration. Microsoft's commercial remaining performance obligation rose 73% to $677 billion, and the company expects to recognise approximately 30% of its total over the next 12 months. Oracle's remaining performance obligations rose by $209 billion year over year to $664 billion after it booked more than $30 billion of additional AI cloud contracts in a single quarter. At CoreWeave the backlog is large but narrow: $132.3 billion of unsatisfied performance obligations, with two customers accounting for 24% and 30% of third-quarter revenue. Backlog this size guarantees demand for the sellers for years, but it also ties each seller's fortunes to a handful of buyers, and it means the same few buyers stand behind most of the contracted revenue in the sector.", "S2","S3","S12","S18"),
  P("The third force is supplier concentration. NVIDIA reported Data Center revenue of $107.6 billion in its third fiscal quarter, up 110%, out of total revenue of $115.8 billion, and it guided to $130.0 billion of revenue for the next quarter. That puts roughly 92.9% of its sales in one segment that serves the same short list of buyers. NVIDIA's own commentary says that neoclouds and frontier labs are growing faster than their balance sheets and long-term credit profiles can support, and that it has entered into arrangements that help select customers secure the land, power and data center capacity they need. The supplier is becoming a financier of its own demand, which tightens the loop between the chip maker and its largest customers.", "S15","S16"),
  P("The fourth force is balance-sheet financing. Operating cash flow no longer covers the build for every participant, so the largest names are raising capital at a scale the sector has not seen before. Alphabet proposed an $80 billion equity raise, including a $10 billion private placement from Berkshire Hathaway. Oracle agreed to issue $10 billion of common stock and completed $10 billion of notes in November. Meta sold notes in tranches of $3,250,000,000 and $4,000,000,000, and Microsoft agreed to sell notes totalling $25.0 billion. CoreWeave priced $3.7 billion of 2.875% convertible notes due 2033. Investors are now funding the concentration directly, which raises the cost of being wrong for everyone who holds the paper.", "S7","S14","S11","S4","S19"),
  P("The fifth force is private infrastructure capital. Blackstone Digital Infrastructure Trust has agreed to acquire a 75% controlling interest in two newly developed powered shell campuses totalling 647 MW, in a sale-leaseback with a highly rated cloud provider, at $5.0B aggregate gross value, a 7.0% initial cap rate and 2.75% annual rent escalators. Blackstone's total assets under management reached $1,368.3 billion, up 10%, with $63.3 billion of inflows in the quarter. Blue Owl manages $330 billion, of which digital infrastructure is 6%. This money buys finished buildings from the hyperscalers, which recycles their capital into the next build and deepens the landlords' dependence on the same tenants.", "S20","S21","S22"),
  P("Ranked by money moved, capex concentration comes first, backlog concentration second and supplier concentration third. Balance-sheet financing and private infrastructure capital move less money today, but they are the forces that would break first in a downturn, because they depend on investors' appetite rather than on contracts. Each force reinforces the others: the backlog justifies the capex, the capex fills the supplier's order book, and the financing keeps the capex going when operating cash flow falls short. That loop is why concentration has deepened rather than eased as the build has grown.", "S2","S15","S7"),
 ]},
 {"key":"sectors_threads","heading":"Sectors and Threads","kicker":"Where the signals fall","paragraphs":[
  P("Faraday recorded 1,383 signals in this Theater in the 90 days to 3 December 2026. They fall into four Sectors. Hyperscaler Activity carries the most, with 609 signals, and its largest Thread, Big 5 Capex & Campus Announcements, alone holds 499. Real Estate & Site Selection follows with 556 signals, led by Campus Portfolio Strategy & Build Models at 164 and International Markets at 82. M&A & Capital Markets has 321 signals, and New Entrants has 220. A single signal can belong to more than one Sector, so the Sector counts add up to more than the Theater total.", "S1"),
  P("Hyperscaler Activity is where the capex force shows up. The Big 5 Capex & Campus Announcements Thread tracks each quarterly capital plan and each new campus, and its volume rose as the largest buyers reported and updated their spending plans. The smaller Build-vs-Lease & Colocation Strategy Thread, with 56 signals, matters more than its size suggests: it records whether the hyperscalers own their buildings or lease them, which decides how much of the build lands on third-party balance sheets. Microsoft's $364.6 billion of leases not yet commenced shows how much of the answer is now leasing.", "S1","S3"),
  P("Real Estate & Site Selection captures the landlords and developers who build for those tenants. The Campus Portfolio Strategy & Build Models Thread follows the shift toward powered shells and sale-leasebacks, the structure Blackstone used for its 647 MW acquisition. Applied Digital, which reports more than 1.6 GW contracted, belongs to the same Thread. International Markets, with 82 signals, tracks the build moving abroad, which the regional section covers.", "S1","S20","S23"),
  P("M&A & Capital Markets is the financing force in signal form. PE & Infrastructure Fund Activity has 110 signals, GPU-Backed & Neocloud Financing 67 and Private Credit & DC Debt Financing 45. The neocloud Thread is small but carries the riskiest money: CoreWeave's $3.7 billion convertible and Nebius's $3.5 billion facility from Citi both sit in it.", "S1","S19","S26"),
  P("New Entrants has 220 signals. Neocloud Infrastructure holds 57 and AI Labs & Model Developers as Infrastructure Buyers 16. The second Thread is small, but the buyers in it are large: Anthropic's prospectus lists aggregate committed spend of approximately $900.9 billion, and its agreement with Amazon covers up to 5 gigawatts. AI labs are becoming direct buyers of capacity, which adds names to the demand side without spreading the risk much, because they buy from the same few clouds and chip suppliers.", "S1","S24","S25"),
  P("Read together, the Threads map onto the forces. Big 5 Capex & Campus Announcements is the capex force; Build-vs-Lease & Colocation Strategy and Campus Portfolio Strategy & Build Models are where private infrastructure capital enters; the three financing Threads under M&A & Capital Markets track balance-sheet financing; and AI Labs & Model Developers as Infrastructure Buyers is where new backlog originates. Supplier concentration has no Thread of its own in this Theater, because the chip supplier sits upstream of all of them.", "S1"),
 ]},
 {"key":"the_numbers","heading":"The numbers","kicker":"What the filings and the signal count say","paragraphs":[
  P("Capital spending is the clearest measure. The four largest US cloud buyers spent $202.9 billion in the September quarter. Oracle, whose fiscal first quarter ended in August, spent $28.5 billion on capital expenditures, more than three times the $8.5 billion of a year earlier, and its free cash flow was negative $5 billion for the quarter. To fund the gap, Oracle raised $19.9 billion through its at-the-market equity program in the same quarter. Meta's free cash flow was negative $2.12 billion, even with operating cash flow of $32.79 billion.", "S8","S6","S2","S9","S12"),
  P("Growth in cloud revenue explains why the spending continues. Azure revenue grew 48%, Google Cloud revenues grew 103%, AWS segment sales rose 39% to $46.0 billion and Oracle's infrastructure revenue rose 121% to $7.4 billion. CoreWeave's revenue grew 168.2% year over year. The fastest growth is at the smallest company, but the largest absolute dollars remain with the hyperscalers.", "S2","S5","S8","S12","S17"),
  P("Free cash flow shows where the strain sits. Alphabet's purchases of property and equipment reached $159.8 billion over the trailing twelve months, and its free cash flow was negative $9.1 billion in the September quarter, against positive $24.6 billion in the last quarter of 2025. Microsoft's quarterly depreciation expense rose to $11.1 billion from $7.1 billion a year earlier, the first sign of the cost that today's capex will load onto future income statements. The spending is concentrated, and so is the burden of paying for it: most of the depreciation and most of the new debt sit with the same few companies.", "S5","S3"),
  P("Backlog is the second measure. Microsoft's commercial backlog of $677 billion, Oracle's $664 billion and CoreWeave's revenue backlog of approximately $132.5 billion add up to about $1.47 trillion of contracted future revenue at three sellers. On the buying side, Anthropic expects approximately $451.6 billion of its $900.9 billion of committed spend to be incurred by the end of 2030, with approximately $70.7 billion due in the next 12 months. CoreWeave expects to recognise 36% of its backlog within 24 months.", "S2","S12","S17","S24","S18"),
  P("Faraday's signal count tells the same story from the outside. Weighted signal volume in this Theater rose from 26.5 in August to 163.0 in September, 297.5 in October and 268.5 in November. Raw volume moved from 51 to 308, 550 and 487 signals. Operating news, the framing that covers spending, contracts and financing rather than commentary, rose from 14.0 to 122.5 weighted signals over the same months. July is left out because most of its signals predate source tracking and cannot be counted once per source.", "S1"),
  P("Concentration ratios sharpen the picture. At CoreWeave, two customers made up 54% of third-quarter revenue. At NVIDIA, the Data Center segment is about 92.9% of revenue. At Microsoft, revenue from commercial arrangements with OpenAI, in which it holds an approximate 24% interest, was $10.0 billion. Each ratio says the same thing: the money in this Theater flows through very few relationships, and each of them is large enough to move the others.", "S18","S15","S3"),
 ]},
 {"key":"winners_losers","heading":"Winners and losers","kicker":"Who gains from concentration and who carries its risk","paragraphs":[
  P("NVIDIA is the clearest winner. Its Data Center revenue of $107.6 billion rose 110%, and its gross margin was 74.8%. Every force in this Theater routes money to it: the capex buys its systems, the backlog secures future orders, and its arrangements to help customers secure land, power and capacity keep the smaller buyers in the queue. The risk is the mirror image of the strength: if neocloud customers cannot fund themselves, some of that support could turn into exposure.", "S15","S16"),
  P("Microsoft and Alphabet win because they own both the demand and the infrastructure. Microsoft Cloud revenue was $63.9 billion, up 30%, and the company holds an approximate 24% interest in OpenAI, from which it earned $10.0 billion of commercial revenue. Alphabet's Google Cloud revenues grew 103%, and it has funded part of the build with an $80 billion equity raise rather than relying on debt alone. Both carry very large commitments, but both have the cash flow and credit to carry them.", "S2","S3","S5","S7"),
  P("Blackstone is the less obvious winner. It is not building AI systems; it is buying the finished buildings. The 647 MW sale-leaseback brings it long leases with a highly rated tenant, 2.75% annual rent escalators and a 7.0% initial cap rate, and its AirTrunk platform has signed a memorandum of understanding for 1.8 GW in Andhra Pradesh. Its total assets under management rose 10% to $1,368.3 billion. Blue Owl, with $330 billion under management, is an enabler on the same model. Owners of leased capacity collect rent whether or not the tenant's AI services earn a return.", "S20","S21","S29","S22"),
  P("CoreWeave sits on the losing side of the concentration, despite fast growth. Its revenue backlog is approximately $132.5 billion and it expects more than 1.85 gigawatts of active power at year-end, but two customers made up 54% of third-quarter revenue, net interest expense was $846 million and it posted a net loss of $709 million. Its 2026 capital expenditure plan of $37 billion to $39 billion leans on customer prepayments of approximately $9 billion and on the $3.7 billion convertible. If either large customer slows, CoreWeave has the least room of any company here to absorb it.", "S17","S18","S19"),
  P("Amazon, Meta, Oracle and Anthropic are the names to watch. Amazon and Meta have the cash flow to carry their plans, but Amazon's trailing free cash flow is an outflow of $42.4 billion and Meta has arranged a forward sale of 40,000,000 shares that settles by late 2027. Oracle has the most stretched balance sheet of the group: negative free cash flow of $5 billion in the quarter, a target to reach positive free cash flow in the second half of fiscal 2028, and net debt below 3.5 times adjusted EBITDA only in fiscal 2029. Anthropic is a buyer, not a builder, with approximately $900.9 billion of committed spend; it depends on the clouds and chip suppliers rather than the other way round.", "S8","S10","S12","S13","S24"),
  P("Applied Digital is the new entrant to follow. Its new 150 MW, 18-year lease with an investment-grade hyperscaler adds approximately $5.4 billion of base-term revenue and takes total contracted base-term revenue above $41 billion. It reports more than 1.6 GW contracted and a $5 billion programmatic equity partnership with Macquarie. It shows that a developer can win hyperscale tenants, and also that its revenue depends on the same buyers as everyone else.", "S23"),
  P("Beyond the named companies, the losers are the buyers and developers outside the circle. A developer without a hyperscale tenant cannot easily sell its building to an infrastructure fund, and a buyer without a supply agreement waits behind those that have one. NVIDIA's own commentary describes customers growing faster than their balance sheets can support. Concentration rewards whoever already holds the contracts, and it raises the price of entry for everyone else.", "S16","S20"),
 ]},
 {"key":"regional_angle","heading":"The regional angle","kicker":"The build is still American, but the money is moving abroad","paragraphs":[
  P("The concentration is overwhelmingly American. The four largest spenders, the dominant chip supplier and most of the contracted backlog belong to US companies. Applied Digital, based in Dallas, signed its newest 150 MW lease with a tier-one investment-grade hyperscaler, and Microsoft's $364.6 billion of uncommenced leases are primarily for data centers. Most of the capital in this Theater is still raised, spent and repaid inside the United States.", "S23","S3"),
  P("Europe is where infrastructure investors are buying platforms. CPP Investments and Equinix completed a $4 billion acquisition of atNorth, a Nordic developer with eight operational data centers, and Equinix records a 34% interest in the joint venture at $847 million. Nebius secured a $3.5 billion facility from Citi to fund its global capacity build-out.", "S28","S27","S26"),
  P("The neoclouds are the most international of the builders. CoreWeave grew total contracted power to over 4.6 GW and reports more than 1.3 GW of contracted power outside its home market, including India, Indonesia and Spain. That spreads its sites across more grids and more governments, but its customer list remains as concentrated as before, so the geographic spread does not reduce the exposure that matters most.", "S17"),
  P("Asia-Pacific is next. Blackstone-backed AirTrunk has signed a memorandum of understanding for 1.8 GW in Andhra Pradesh, including a 1.4 GW campus, and CoreWeave plans a 240 MW deployment in Navi Mumbai through AdaniConneX, spread across three 80 MW buildings, plus 360 MW in Indonesia. The International Markets Thread holds 82 signals in 90 days. The buyers and financiers are the same names, so going abroad spreads the geography of the build, not the concentration of its ownership.", "S29","S30","S1"),
 ]},
]

UID = {'NVIDIA':'cmp_540df7f83845146f','Microsoft':'cmp_5f532a3fc4f1ea40','Alphabet':'cmp_c822c1b63853ed27','Amazon':'cmp_471d41bfea8b0180','Meta':'cmp_e9a23cbc45515895',
       'Oracle':'cmp_a189c633d9995e11','Blackstone':'cmp_aad787abb88334f6','Applied Digital':'cmp_dd683466625f4131','Anthropic':'cmp_556dcd26a54fb752','CoreWeave':'cmp_115f2b3f0dc7f35f'}
C = lambda name, role, stance, mech, *cites: {"name":name,"company_uid":UID.get(name),"role":role,"stance":stance,"mechanism":mech,"cites":list(cites)}
companies = [
 C("NVIDIA","Accelerator supplier","winner","Data Center revenue of $107.6 billion, up 110%, with a gross margin of 74.8%; it also helps select customers secure land, power and capacity.","S15","S16"),
 C("Microsoft","Hyperscale cloud provider","winner","Commercial backlog up 73% to $677 billion; Azure revenue up 48%; an approximate 24% interest in OpenAI.","S2","S3"),
 C("Alphabet","Hyperscale cloud provider","winner","Google Cloud revenues up 103%; capital expenditures of $51.4 billion in the quarter; an $80 billion equity raise.","S5","S6","S7"),
 C("Blackstone","Infrastructure investor and landlord","winner","Agreed a 647 MW sale-leaseback at $5.0B gross value and a 7.0% initial cap rate; assets under management up 10%.","S20","S21"),
 C("Blue Owl","Infrastructure investor","enabler","Manages $330 billion, with digital infrastructure at 6% of the total.","S22"),
 C("CoreWeave","Neocloud operator","loser","Two customers made up 24% and 30% of third-quarter revenue; $132.3 billion of backlog; $3.7 billion of convertible notes.","S18","S19"),
 C("Amazon","Hyperscale cloud provider","watch","Capital spending of approximately $220 billion expected in 2026; trailing free cash flow an outflow of $42.4 billion.","S8"),
 C("Meta","Hyperscale buyer","watch","Capital expenditures of $34.91 billion in the quarter; 2026 outlook of $135-145 billion; forward sale of 40,000,000 shares.","S9","S10"),
 C("Oracle","Cloud infrastructure provider","watch","Backlog of $664 billion; free cash flow negative $5 billion in the quarter; $10 billion of new common stock.","S12","S14"),
 C("Anthropic","AI lab buying capacity","watch","Aggregate committed spend of approximately $900.9 billion, with approximately $70.7 billion due in the next 12 months.","S24"),
 C("Applied Digital","Data center developer","new_entrant","New 150 MW, 18-year lease; contracted base-term revenue above $41 billion; more than 1.6 GW contracted.","S23"),
]
forces = [
 {"rank":1,"name":"Capex concentration","mechanism":"Four hyperscalers place most of the orders, so the timing of their spending sets every supplier's order book.","metric":"$202.9 billion of capital spending by four hyperscalers in the quarter to September 2026","who_it_hurts":"Suppliers and developers dependent on one or two of these buyers","horizon":"Through 2027","cites":CAPEX},
 {"rank":2,"name":"Backlog concentration","mechanism":"Very large contracted backlogs rest on a handful of buyers, so a few customers decide the sellers' revenue for years.","metric":"$677 billion commercial remaining performance obligation at Microsoft, up 73%","who_it_hurts":"Sellers with two or three dominant customers","horizon":"Through 2028","cites":["S2","S18"]},
 {"rank":3,"name":"Supplier concentration","mechanism":"One accelerator supplier takes most of the chip spending and now helps its customers finance capacity.","metric":"$107.6 billion of NVIDIA Data Center revenue in one quarter, up 110%","who_it_hurts":"Buyers without long-dated supply agreements","horizon":"Through 2027","cites":["S15","S16"]},
 {"rank":4,"name":"Balance-sheet financing","mechanism":"Equity, notes and convertibles now fill the gap between operating cash flow and capital spending.","metric":"$80 billion equity raise proposed by Alphabet","who_it_hurts":"Neoclouds and leveraged builders if credit markets tighten","horizon":"Through 2027","cites":["S7","S19"]},
 {"rank":5,"name":"Private infrastructure capital","mechanism":"Infrastructure funds buy finished, leased buildings from hyperscalers, recycling their capital into the next build.","metric":"$5.0B aggregate gross value for 647 MW of powered shell campuses at a 7.0% initial cap rate","who_it_hurts":"Developers without a hyperscale tenant to anchor a sale","horizon":"Through 2028","cites":["S20"]},
]
S1R = [("2026-08",51,26.5,14,1,11.5),("2026-09",308,163,67,21.5,74.5),("2026-10",550,297.5,129,24,144.5),("2026-11",487,268.5,122.5,13,133)]
tm = lambda nid,nt,label,parent,count,**k: dict({"node_id":nid,"node_type":nt,"label":label,"parent_id":parent,"signal_count_90d":count,"source_ref":"S1"},**k)
figures = [
 {"type":"theater_map","title":"The Capital Concentration: Sectors and Threads","caption":"Signals recorded in the last 90 days, by Sector and Thread. A signal can sit in more than one Sector.","cites":["S1"],"rows":[
   tm("theater","theater","The Capital Concentration",None,1383),
   tm("sec_hyper","sector","Hyperscaler Activity","theater",609,force="Capex concentration",exposure="high",companies=["Amazon","Microsoft","Alphabet","Meta"]),
   tm("sec_realestate","sector","Real Estate & Site Selection","theater",556,force="Private infrastructure capital",exposure="medium",companies=["Blackstone","Applied Digital"]),
   tm("sec_capital","sector","M&A & Capital Markets","theater",321,force="Balance-sheet financing",exposure="high",companies=["CoreWeave","Oracle"]),
   tm("sec_entrants","sector","New Entrants","theater",220,force="Backlog concentration",exposure="medium",companies=["Anthropic"]),
   tm("th_big5","thread","Big 5 Capex & Campus Announcements","sec_hyper",499,force="Capex concentration"),
   tm("th_buildlease","thread","Build-vs-Lease & Colocation Strategy","sec_hyper",56),
   tm("th_campus","thread","Campus Portfolio Strategy & Build Models","sec_realestate",164,force="Private infrastructure capital"),
   tm("th_intl","thread","International Markets","sec_realestate",82),
   tm("th_pe","thread","PE & Infrastructure Fund Activity","sec_capital",110,force="Private infrastructure capital"),
   tm("th_gpufin","thread","GPU-Backed & Neocloud Financing","sec_capital",67,force="Balance-sheet financing"),
   tm("th_credit","thread","Private Credit & DC Debt Financing","sec_capital",45),
   tm("th_neocloud","thread","Neocloud Infrastructure","sec_entrants",57),
   tm("th_labs","thread","AI Labs & Model Developers as Infrastructure Buyers","sec_entrants",16,force="Backlog concentration"),
 ]},
 {"type":"signal_velocity","title":"Signal velocity: spending and financing news drive the rise","caption":"Monthly signals in this Theater, August to November 2026.",
  "method":"Each signal counts once per source document per month; High conviction weighs 1.0, Medium 0.5 and Low 0.25, split by framing into operating news, market commentary and other. July is excluded because most of its signals carry no source document and cannot be de-duplicated.",
  "cites":["S1"],"rows":[{"month":m,"raw":r,"weighted":w,"by_theme":{"operating":o,"market":mk,"other":ot}} for m,r,w,o,mk,ot in S1R]},
 {"type":"capital_flows","title":"Where the capital is going","caption":"Reported capital spending and recent financings, US$ millions.","cites":["S8","S6","S2","S9","S12","S7","S14","S19","S26","S20","S27"],"rows":[
   {"from":"Amazon","to":"Property and equipment","amount_usd_m":77259,"period":"2026 Q3","flow_type":"capex_commitment","status":"reported","source_ref":"S8"},
   {"from":"Alphabet","to":"Capital expenditures","amount_usd_m":51400,"period":"2026 Q3","flow_type":"capex_commitment","status":"reported","source_ref":"S6"},
   {"from":"Microsoft","to":"Property and equipment","amount_usd_m":39367,"period":"Fiscal 2027 Q1","flow_type":"capex_commitment","status":"reported","source_ref":"S2"},
   {"from":"Meta","to":"Capital expenditures incl. finance leases","amount_usd_m":34910,"period":"2026 Q3","flow_type":"capex_commitment","status":"reported","source_ref":"S9"},
   {"from":"Oracle","to":"Capital expenditures","amount_usd_m":28499,"period":"Fiscal 2027 Q1","flow_type":"capex_commitment","status":"reported","source_ref":"S12"},
   {"from":"Equity investors","to":"Alphabet","amount_usd_m":80000,"period":"2026 Q2","flow_type":"equity","status":"announced","source_ref":"S7"},
   {"from":"Underwriters","to":"Oracle common stock","amount_usd_m":10000,"period":"2026 Q4","flow_type":"equity","status":"announced","source_ref":"S14"},
   {"from":"Noteholders","to":"Oracle notes","amount_usd_m":10000,"period":"2026 Q4","flow_type":"debt","status":"completed","source_ref":"S14"},
   {"from":"Noteholders","to":"CoreWeave convertible notes","amount_usd_m":3700,"period":"2026 Q3","flow_type":"debt","status":"committed","source_ref":"S19"},
   {"from":"Citi","to":"Nebius","amount_usd_m":3500,"period":"2026 Q4","flow_type":"debt","status":"committed","source_ref":"S26"},
   {"from":"Blackstone Digital Infrastructure Trust","to":"Powered shell campuses (sale-leaseback)","amount_usd_m":5000,"period":"2026 Q4","flow_type":"m_and_a","status":"announced","source_ref":"S20"},
   {"from":"Equinix","to":"atNorth joint venture","amount_usd_m":847,"period":"2026 Q3","flow_type":"equity","status":"closed","source_ref":"S27"},
 ]},
 {"type":"peers","title":"Growth among the companies named","caption":"Latest reported year-over-year growth, by layer.","cites":["S15","S2","S5","S8","S12","S17","S21","S22"],
  "labels":{"layers":{"passive":"Landlords and capital","active_system":"Chips and cloud"}},"rows":[
   {"company":"NVIDIA","layer":"active_system","currency":"USD","growth":110,"growth_basis":"reported","segment":"Data Center"},
   {"company":"Oracle","layer":"active_system","currency":"USD","growth":121,"growth_basis":"reported","segment":"Cloud infrastructure"},
   {"company":"Alphabet","layer":"active_system","currency":"USD","growth":103,"growth_basis":"reported","segment":"Google Cloud"},
   {"company":"Microsoft","layer":"active_system","currency":"USD","growth":48,"growth_basis":"reported","segment":"Azure"},
   {"company":"Amazon","layer":"active_system","currency":"USD","growth":39,"growth_basis":"reported","segment":"AWS"},
   {"company":"CoreWeave","layer":"active_system","currency":"USD","growth":168.2,"growth_basis":"reported","segment":"Revenue"},
   {"company":"Blue Owl","layer":"passive","currency":"USD","growth":27,"growth_basis":"reported","segment":"Real assets AUM"},
   {"company":"Blackstone","layer":"passive","currency":"USD","growth":10,"growth_basis":"reported","segment":"Total AUM"},
 ]},
]
D = lambda value, formula, *inputs: {"value":value,"formula":formula,"inputs":[{"value":v,"source":s} for v,s in inputs]}
derived = [
 D("$202.9 billion","(77259 + 51400 + 39367 + 34910) / 1000",("77,259","S8"),("51.4 billion","S6"),("39,367","S2"),("34.91 billion","S9")),
 D("$77.3 billion","77259 / 1000",("77,259","S8")),
 D("$39.4 billion","39367 / 1000",("39,367","S2")),
 D("51,400","51.4 * 1000",("51.4 billion","S6")),
 D("34,910","34.91 * 1000",("34.91 billion","S9")),
 D("$28.5 billion","28499 / 1000",("28,499","S12")),
 D("$8.5 billion","8502 / 1000",("8,502","S12")),
 D("$19.9 billion","19909 / 1000",("19,909","S12")),
 D("$25.0 billion","(1000000000 + 2000000000 + 1000000000 + 3250000000 + 3250000000 + 2500000000 + 4000000000 + 2000000000 + 4000000000 + 2000000000) / 1000000000",("$1,000,000,000","S4"),("$2,000,000,000","S4"),("$3,250,000,000","S4"),("$2,500,000,000","S4"),("$4,000,000,000","S4")),
 D("92.9%","107.6 / 115.8 * 100",("$107.6 billion","S15"),("$115.8 billion","S15")),
 D("168.2%","(3661 / 1365 - 1) * 100",("3,661","S17"),("1,365","S17")),
 D("54%","24 + 30",("24 %","S18"),("30 %","S18")),
 D("$1.47 trillion","(677 + 664 + 132.5) / 1000",("$677 billion","S2"),("$664 billion","S12"),("$132.5 billion","S17")),
 D("$846 million","846",("(846)","S17")),
 D("$709 million","709",("(709)","S17")),
 D("$847 million","847",("847","S27")),
 D("$159.8 billion","159804 / 1000",("(159,804)","S5")),
 D("$9.1 billion","9065 / 1000",("(9,065)","S5")),
 D("$24.6 billion","24551 / 1000",("24,551","S5")),
 D("80,000","80 * 1000",("$80 billion","S7")),
 D("10,000","10 * 1000",("$10 Billion","S14")),
 D("3,700","3.7 * 1000",("$3.7 billion","S19")),
 D("3,500","3.5 * 1000",("$3.5 billion","S26")),
 D("5,000","5.0 * 1000",("$5.0B","S20")),
]
spec = {
 "profile":"topic-theater",
 "subject":{"type":"theater","key":"T-004","name":"The Capital Concentration","briefing_id":"4ec70963-92f9-45ee-afed-499f8a6feec9"},
 "title":"The Capital Concentration: four buyers, one supplier and the funds that finance them",
 "subtitle":"How the AI data center build came to depend on a short list of companies, and what would loosen their grip",
 "punchline":"Four hyperscalers spent $202.9 billion in one quarter, one chip supplier takes most of it, and investors now fund the gap, so the whole build rises or stalls with a handful of balance sheets.",
 "tier":"deep","as_of":"2026-12-03","byline":"Faraday Intelligence topics desk",
 "thesis":"Capital for AI data centers is concentrating in fewer hands: four hyperscalers, one chip supplier and a short list of private infrastructure funds now set the pace for everyone else. Through 2027 that concentration should deepen, because backlogs, purchase commitments and leases already lock in the spending. The view fails if one of the four largest buyers cuts its capital plan sharply, or if credit markets stop funding neoclouds.",
 "tiles":[
  {"value":"$202.9 billion","label":"capital spending by four hyperscalers in the quarter to September 2026","cites":CAPEX},
  {"value":"$677 billion","label":"Microsoft commercial remaining performance obligation, up 73%","cites":["S2"]},
  {"value":"$107.6 billion","label":"NVIDIA Data Center revenue in one quarter, up 110%","cites":["S15"]},
  {"value":"1,383","label":"signals recorded in this Theater in the last 90 days","cites":["S1"]},
 ],
 "sections":sections,"figures":figures,
 "take":{"position":"We expect capital in AI data centers to stay concentrated in a few hyperscalers, one chip supplier and a short list of private infrastructure funds through 2027, because backlogs, purchase commitments and leases already lock in most of the next two years of spending.",
  "basis":"Based on the company filings and releases cited above and on Faraday's signal counts for this Theater.","confidence":"moderate",
  "personas":[
   {"persona":"hyperscale_strategy","implication":"Concentration cuts both ways for the largest buyers: it gives them pricing power over landlords and developers, but it ties their delivery schedules to one chip supplier, so long-dated supply agreements and second-source silicon programs are worth more than another quarter of spot purchases.","cites":["S15","S16"]},
   {"persona":"institutional_investors","implication":"Owning finished, leased capacity, as in Blackstone's 647 MW sale-leaseback at a 7.0% initial cap rate, carries tenant concentration but little technology risk, while neocloud equity and convertible debt carry both; the gap in risk is wider than the gap in yield suggests.","cites":["S20","S19"]},
   {"persona":"energy_and_equipment_suppliers","implication":"Order books are as concentrated as the spending: with four buyers spending $202.9 billion in one quarter, suppliers should weigh prepayments, cancellation terms and customer mix as heavily as volume, because one buyer's pause would show up quickly in their backlog.","cites":CAPEX},
  ]},
 "unit_economics":None,
 "change_view":[
  {"title":"A top buyer cuts its plan","text":"If Amazon, Microsoft, Alphabet or Meta cuts its capital plan sharply, the first force weakens, the supplier's order book thins and landlords lose pricing power. Our view that concentration deepens through 2027 would then be wrong, because the largest buyer group would be shrinking."},
  {"title":"Neocloud credit closes","text":"If debt and convertible markets stop funding neoclouds, CoreWeave and its peers slow, NVIDIA's support arrangements turn into exposure and the build concentrates even further in the hyperscalers. That is the direction we expect, but at a smaller total size and with more stress among suppliers."},
  {"title":"Demand broadens","text":"If many new buyers sign large contracts that do not depend on the same clouds and chip suppliers, concentration would ease even as spending grows. We would see it first as a rising share of New Entrants signals and as backlogs spread across more customers in the filings."},
 ],
 "watch":[
  {"when":"1 April 2027","date":"2027-04-01","estimated":False,"trigger":"Interest on CoreWeave's $3.7 billion of 2.875% convertible notes starts to fall due. Whether it refinances or raises again around this date will show whether neocloud funding stays open.","cites":["S19"]},
  {"when":"19 November 2027","date":"2027-11-19","estimated":False,"trigger":"Latest settlement date for Meta's forward sale of 40,000,000 shares. Settling early or in full would signal that Meta wants the equity to fund its capital plan.","cites":["S10"]},
  {"when":"30 September 2028","date":"2028-09-30","estimated":False,"trigger":"End of the 24-month window in which CoreWeave expects to recognise 36% of its $132.3 billion backlog. Delivery on schedule would ease the customer-concentration risk; slippage would sharpen it.","cites":["S18"]},
  {"when":"31 December 2030","date":"2030-12-31","estimated":False,"trigger":"Date by which Anthropic expects approximately $451.6 billion of its committed spend to be incurred, the clearest single test of whether AI labs keep buying at this scale.","cites":["S24"]},
 ],
 "sources":sources,"derived":derived,"companies":companies,
 "momentum_call":{"call":"accelerating","because":"Weighted signal volume rose from 26.5 in August to 268.5 in November, and operating news on spending, contracts and financing grew from 14.0 to 122.5 weighted signals.","cites":["S1"]},
 "change_log":"2026-12-03: first edition, BL4-10 topic-theater pilot.",
 "forces":forces,
}
json.dump(spec, open('spec.json','w'), indent=1, ensure_ascii=False)
print('written')
