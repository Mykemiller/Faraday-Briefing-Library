import fs from "node:fs";
const D = "/home/user/Faraday-Briefing-Library/docs/bl4/states/tx";
const P = (text, cites) => ({ text, cites });
const S = (id, title, url, date, tier, kind, used_for) => ({ id, title, url, date, tier, kind, used_for });

const sources = [
  S("S1", "Texas Legislature, 89(R) Senate Bill 6, enrolled text and vote certificates", "https://capitol.texas.gov/tlodocs/89R/billtext/html/SB00006F.htm", "2025-05-29", "VRF", "bill", "Large-load interconnection, cost recovery, curtailment and co-location statute; votes"),
  S("S2", "Public Utility Commission of Texas, 16 TAC §25.194 Large Load Interconnection Standards (Project No. 58481)", "https://www.puc.texas.gov/agency/rulesnlaws/subrules/electric/25.194/25.194.pdf", "2026-10-08", "VRF", "regulatory_order", "Study fee, financial security, applicability thresholds"),
  S("S3", "ERCOT news release: PUCT Approves ERCOT's Batch Zero Process for Connecting Large Electricity Users", "https://www.ercot.com/news/release/06182026-puct-approves-ercots", "2026-06-18", "VRF", "rto_report", "Large-load requests, Batch Zero design and schedule"),
  S("S4", "ERCOT Trending Topics: ERCOT's New Batch Connection Process for Large Electricity Users", "https://www.ercot.com/files/docs/2026/06/18/Trending-Topics-ERCOT-s-New-Batch-Connection-Process-for-Large-Electricity-Users-v2.pdf", "2026-06-18", "VRF", "rto_report", "Batch Zero milestones, pathways, peak demand"),
  S("S5", "ERCOT Market Notice M-A080326-01: Update Regarding Batch Zero Timelines and Processes", "https://www.ercot.com/services/comm/mkt_notices/M-A080326-01", "2026-08-03", "VRF", "rto_report", "Batch Zero classification pause after the Governor's letter"),
  S("S6", "Office of the Texas Governor: Governor Abbott Directs TCEQ To Halt Data Center Permits", "https://gov.texas.gov/news/post/governor-abbott-directs-tceq-to-halt-data-center-permits", "2026-09-21", "VRF", "official_statement", "Permit halt, water reporting directive, incentive repeal intent"),
  S("S7", "ERCOT: Data Center Impact RFI (Request for Information Regarding Data Center State and Community Impacts)", "https://www.ercot.com/about/legal/data-center-impact-rfi", "2026-12-03", "VRF", "rto_report", "Developer RFI scope, water questions, report timing"),
  S("S8", "ERCOT news release: ERCOT Releases Preliminary Long-Term Load Forecast for Years 2026–2032", "https://www.ercot.com/news/release/04152026-ercot-releases-preliminary", "2026-04-15", "VRF", "rto_report", "2032 demand forecast, all-time peak, large-load definition"),
  S("S9", "ERCOT Update to the Senate Committee on Business & Commerce", "https://www.ercot.com/files/docs/2026/04/01/ERCOT_LargeLoad_Update_April2026_B-C_-Hearing.pdf", "2026-04-01", "VRF", "rto_report", "Generation queue by fuel; large-load requests March 2026"),
  S("S10", "ERCOT, Report on Existing and Potential Electric System Constraints and Needs, December 2025", "https://www.ercot.com/files/docs/2025/12/23/2025-Report-on-Existing-and-Potential-Electric-System-Constraints-and-Needs.pdf", "2025-12-23", "VRF", "rto_report", "Large-load requests and approvals to energize, 2025"),
  S("S11", "ERCOT, Report on Existing and Potential Electric System Constraints and Needs, December 2024", "https://www.ercot.com/files/docs/2024/12/20/2024-report-on-existing-and-potential-electric-system-constraints-and-needs.pdf", "2024-12-20", "VRF", "rto_report", "Large-load requests and approvals to energize, 2024"),
  S("S12", "ERCOT, Report on Existing and Potential Electric System Constraints and Needs, December 2023", "https://www.ercot.com/files/docs/2023/12/22/2023-Report-on-Existing-and-Potential-Electric-System-Constraints-and-Needs.pdf", "2023-12-22", "VRF", "rto_report", "Large-load requests, approvals and studies approved, 2023"),
  S("S13", "ERCOT Board of Directors, CEO Update (Item 11, revised)", "https://www.ercot.com/files/docs/2026/06/01/11-CEO-Update-REVISED.pdf", "2026-06-01", "VRF", "rto_report", "New capacity since summer 2025; co-location approvals"),
  S("S14", "U.S. Energy Information Administration, Texas Electricity Profile 2024", "https://www.eia.gov/electricity/state/texas/", "2025-11-10", "VRF", "agency", "Capacity, generation, retail price ranks"),
  S("S15", "Faraday BL4 evidence pack, Texas (EIA-860 inventory, EPA SDWIS), queried 2026-12-03", "https://www.eia.gov/electricity/data/eia860/", "2026-12-03", "SRC", "database", "Operating generation by fuel; public water systems"),
  S("S16", "Texas Water Development Board, 2027 State Water Plan", "https://www.twdb.texas.gov/waterplanning/swp/2027/index.asp", "2026-07-23", "VRF", "agency", "State water plan adoption and amendment schedule"),
  S("S17", "Faraday Jurisdiction Watch — WRI Aqueduct 4.0 baseline water stress by Texas county band, queried 2026-12-03", "https://www.wri.org/aqueduct", "2026-12-03", "SRC", "database", "Counties by water stress band"),
  S("S18", "Faraday data center register — Texas records by lifecycle status, queried 2026-12-03", "https://www.jurisdiction-watch.com/jurisdiction/texas", "2026-12-03", "SRC", "database", "Facility counts by status"),
  S("S19", "City of Fort Worth, City Council legislative records (Legistar): data center matters", "https://webapi.legistar.com/v1/fortworthgov/matters?$filter=substringof('Data%20Center',MatterTitle)%20eq%20true&$orderby=MatterIntroDate%20desc&$top=15", "2026-06-23", "VRF", "local_record", "Rezonings, abatement and development agreements"),
  S("S20", "Austin County, Texas: BESS and Data Center Moratorium (executed order)", "https://www.austincounty.com/upload/page/0154/BESS%20and%20DATA%20Center%20Moratorium%20Executed.pdf", "2026-07-27", "VRF", "local_record", "County moratorium order"),
  S("S21", "Faraday moratorium inventory (Moratorium Nation dataset), Texas rows, queried 2026-12-03", "https://github.com/mjbommar/moratorium-data-2026", "2026-12-03", "SRC", "database", "Local moratoria and pauses"),
  S("S22", "Public Utility Commission of Texas, Project No. 59142, Item 53: Order Granting Good Cause Exceptions", "https://interchange.puc.texas.gov/Documents/59142_53_1675960.PDF", "2026-08-20", "VRF", "regulatory_order", "Batch Zero classification pause and good cause exceptions"),
  S("S23", "Public Utility Commission of Texas, Project No. 58482, Item 30: Proposal for Publication of New §25.521, Large Load Demand Management Service", "https://interchange.puc.texas.gov/Documents/58482_30_1669532.PDF", "2026-07-30", "VRF", "docket", "Proposed demand management rule"),
  S("S36", "ERCOT filing in PUCT Project No. 59142, Item 78: Batch Zero Verification and Audit Process, Data Center State and Community Impact RFI, and Medium Load RFI", "https://interchange.puc.texas.gov/Documents/59142_78_1699635.PDF", "2026-11-04", "VRF", "docket", "Status of the verification and audit"),
  S("S24", "U.S. Department of Energy, 2026 DOE 202(c) Orders", "https://www.energy.gov/ceser/2026-doe-202c-orders", "2026-11-30", "VRF", "regulatory_order", "Emergency orders to ERCOT, January 2026"),
  S("S25", "Federal Energy Regulatory Commission: FERC Launches Aggressive Targeted Action to Speed Large Load Integration", "https://www.ferc.gov/news-events/news/ferc-launches-aggressive-targeted-action-speed-large-load-integration", "2026-06-18", "VRF", "official_statement", "Show cause orders on large-load tariffs"),
  S("S26", "Texas Legislature, 90(R) House Bill 1271, introduced text", "https://capitol.texas.gov/tlodocs/90R/billtext/html/HB01271I.htm", "2026-11-20", "VRF", "bill", "Repeal of data center sales tax exemptions"),
  S("S27", "Texas Legislature, 90(R) House Bill 1273, introduced text", "https://capitol.texas.gov/tlodocs/90R/billtext/html/HB01273I.htm", "2026-11-20", "VRF", "bill", "Two-year moratorium and local option elections"),
  S("S28", "Texas Legislature, 90(R) Senate Bill 34, introduced text", "https://capitol.texas.gov/tlodocs/90R/billtext/html/SB00034I.htm", "2026-11-09", "VRF", "bill", "County zoning authority over large electricity users"),
  S("S29", "Faraday LegiScan bill feed — Texas 90th Legislature data center bills, queried 2026-12-03", "https://legiscan.com/TX", "2026-12-03", "SRC", "database", "Count of prefiled repeal bills"),
  S("S30", "Texas Comptroller of Public Accounts: State Sales Tax Exemption for Qualifying Data Centers and Qualifying Large Data Center Projects", "https://comptroller.texas.gov/taxes/data-centers/", "2026-12-03", "VRF", "agency", "Exemption scope, certification, term"),
  S("S31", "Legislative Reference Library of Texas: Legislative sessions and years", "https://lrl.texas.gov/sessions/sessionYears.cfm", "2026-12-03", "VRF", "agency", "90th regular session dates"),
  S("S32", "Faraday Jurisdiction Watch — JPAS readings, queried 2026-12-03", "https://www.jurisdiction-watch.com/jurisdiction/texas", "2026-12-03", "SRC", "database", "State JPAS composite and tier readings with state medians"),
  S("S33", "U.S. Senate, senators contact information (senators_cfm.xml)", "https://www.senate.gov/general/contact_information/senators_cfm.xml", "2026-12-03", "VRF", "other", "Texas senators"),
  S("S34", "Clerk of the U.S. House of Representatives, MemberData.xml", "https://clerk.house.gov/xml/lists/MemberData.xml", "2026-12-03", "VRF", "other", "Texas 12th District member"),
  S("S35", "National Governors Association: Governor Greg Abbott", "https://www.nga.org/governors/texas/", "2026-12-03", "SRC", "other", "Governor and term"),
];

const thesis = "Texas remains the largest open door for data center load in the country, but the door now has a queue and a guard. Requests to ERCOT exceed 438,000 MW against an all-time peak of 85,508 MW, state rules now price the connection, and since August 2026 the Governor has paused approvals pending audits of power and water use. Developers who can verify demand, post security and bring their own supply still find a path; speculative projects face a slower, costlier one.";

const sections = [
  { key: "energy_posture", heading: "Energy posture", kicker: "The biggest grid in the country, with a queue five times its peak", paragraphs: [
    P("Texas offers data center developers the largest state power system in the country. The Electric Reliability Council of Texas runs the grid that serves about 90 percent of the state's electric load, and what has changed is the size of the line in front of it. ERCOT is tracking more than 438,000 MW of large load requests, nearly 89 percent of them from data centers. Its all-time peak demand is 85,508 MW, set on August 10, 2023, so the requests equal about 5.1 times the largest load the grid has ever carried. That ratio explains nearly every policy move described in this briefing.", ["S3", "S4", "S14"]),
    P("Supply is large, gas-led and cheap by national standards. The Energy Information Administration's 2024 profile ranks Texas first among the states for net summer capacity, at 168,317 MW, and first for net generation, at 566,502,688 MWh, with natural gas as the primary energy source. The average retail price of 9.79 cents per kWh places Texas 42nd in the agency's price ranking, among the lower-priced states. Of 201,308 MW of operating generators in the latest EIA-860 inventory, natural gas makes up 40.7%, wind 22.1%, solar 16.7%, batteries 9.0%, coal 7.7% and nuclear 2.55%.", ["S14", "S15"]),
    P("New supply is coming, mostly as storage and solar. ERCOT told the Senate Committee on Business & Commerce on April 1, 2026 that 2,008 active generation interconnection requests totalling 453,562 MW sat in its queue as of February 28: 177,642 MW of energy storage, 162,927 MW of solar, 60,715 MW of gas and 47,793 MW of wind. Gas capacity in the queue has grown 271% since the Texas Energy Fund passed in 2023. ERCOT's board heard in June that 10,848 MW of new capacity had connected since the previous summer, including more than 1,200 MW of natural gas.", ["S9", "S13"]),
    P("The binding constraint is therefore the connection process, not generation. Senate Bill 6, passed in 2025, told the Public Utility Commission of Texas to set large-load interconnection standards at a 75 megawatt threshold, with a flat study fee of at least $100,000, proof of site control and uniform financial commitments, and lets ERCOT direct large loads with on-site backup generation to deploy it or curtail before or during an energy emergency alert. The Commission's rule, 16 TAC §25.194, took effect on October 8, 2026. It applies to new sites of 75 MW or more and to co-location, sets the study fee at $100,000 and requires financial security of $50,000 per MW of requested peak demand, 20% of which a project forfeits if it is allocated capacity and then withdraws.", ["S1", "S2"]),
    P("ERCOT's answer to the queue is Batch Zero, a single study of every qualified project of 75 MW and greater that allocates capacity once rather than re-studying each request. The Commission approved it on June 18, 2026, with extra pathways for developers who bring their own generation or accept curtailment under local transmission constraints. The schedule then slipped. On August 3, 2026 ERCOT said that, following a letter from Governor Greg Abbott directing a verification process before any data center large load advanced, it would not tell utilities how projects were classified by August 7, 2026, and would seek a good cause exception. The Commission granted good cause exceptions on August 20, 2026. ERCOT still expects a final transmission plan in Fall 2027 and Batch 1 applications in Summer 2027, and says most requested projects expect to be operating by 2030.", ["S3", "S4", "S5", "S22"]),
  ] },
  { key: "water_posture", heading: "Water posture", kicker: "Stress is uneven, and water use is becoming a reported input", paragraphs: [
    P("Water is the slower-moving risk, and it is uneven across the state. On the World Resources Institute's Aqueduct 4.0 baseline measure, as banded by Jurisdiction Watch, 70 of Texas's 254 counties fall in the extremely high stress band and 41 more in the high band, so 111 counties, or 43.7%, sit in the two most stressed bands; 38 counties are in the low band. Public supply is fragmented: federal drinking water records show 7,165 active public water systems, 4,616 of them community systems serving 32,395,686 people. Faraday holds no Drought Monitor feed, so this briefing uses baseline stress, not current drought status.", ["S17", "S15"]),
    P("State water policy is moving from planning to disclosure. The Texas Water Development Board adopted the 2027 State Water Plan on July 23, 2026, the sixth plan built by 16 regional water planning groups, and took comments on a fuller amendment until September 25, 2026. On September 14, 2026 the Governor directed the Board to compel data centers to comply with water-use reporting requirements and to partner with ERCOT on an audit for additional water-use information. His statement of September 21, 2026 added that data centers must not use water needed by local communities and must report electricity and water usage.", ["S16", "S6"]),
    P("ERCOT has become the collection point. Its request for information went to all developers of data centers of 25 MW or more pursuing interconnection, with responses due on October 12, 2026, and it carries water source, consumption and cooling questions written with the water board. ERCOT and the Commission plan to publish a report from the answers in December. For a developer, the practical result is that water use is turning into a reported, audited input to interconnection rather than a local permitting detail, which favours closed-loop and reclaimed-water designs that are easy to document.", ["S7", "S6"]),
  ] },
  { key: "historical_footprint", heading: "Historical footprint", kicker: "Requests have run far ahead of energized load", paragraphs: [
    P("ERCOT's annual planning reports trace how fast the footprint question has grown. In December 2023 ERCOT tracked nearly 40 GW of large load interconnection requests and had approved 3,188 MW to energize since January 2022, with another 9,446 MW through planning studies. A year later requests stood at nearly 70.5 GW and approvals at 6,297 MW. By December 17, 2025 requests had reached nearly 238.6 GW, more than three times the 2024 level, while approvals to energize reached 7,502 MW. ERCOT notes that not every approved megawatt has been observed operating.", ["S12", "S11", "S10"]),
    P("Requests kept rising in 2026, to about 410 GW by March 26, 2026, about 87% of them data centers, and to more than 438,000 MW by June. The gap between requests and approvals is the central fact for anyone underwriting Texas capacity: approvals to energize equalled about 3.14% of tracked requests at the end of 2025. ERCOT's large-load figures also include cryptocurrency mining, industrial and oil and gas loads, so the data center share of energized load is smaller than the share of requests.", ["S9", "S3", "S10", "S8"]),
    P("Faraday's own register shows the same shape at the site level. Of 553 Texas data center records, 192 are cleared for publication: 93 operating, 33 under construction, 55 permitted, 9 announced and 2 of unknown status. None carries a consistent megawatt basis, so the timeline in this section uses ERCOT's utility-load figures instead, and it should be read as a measure of the grid's connection workload rather than of built data center capacity.", ["S18", "S10"]),
  ] },
  { key: "legislative_momentum", heading: "Legislative momentum", kicker: "From pricing the load to pausing it", paragraphs: [
    P("State law moved first, and toward pricing data center load rather than prohibiting it. Senate Bill 6 passed the Senate 31 to 0 on March 19, 2025, passed the House with amendments 103 to 25 on May 27, 2025, and won Senate concurrence 31 to 0 on May 29, 2025. Beyond the interconnection standards, it makes large loads contribute to the cost of connecting them, requires a reliability service that buys demand reductions from loads of at least 75 megawatts, and requires a curtailment protocol for transmission-voltage loads interconnected after December 31, 2025. It also puts net metering deals that pair new large loads with generators registered as of September 1, 2025 under ERCOT study and Commission approval.", ["S1"]),
    P("The Commission worked through that agenda in 2026. Its large-load interconnection rule took effect on October 8, 2026. Its proposed demand management rule, new §25.521, published on July 30, 2026 in Project 58482, would require ERCOT to develop a reliability service that competitively procures demand reductions from large load customers, and would require utilities serving transmission-voltage customers to write protocols for curtailing them during firm load shed. By May 2026 the Commission had approved two co-location net metering arrangements with conditions, with three more proceedings under way.", ["S2", "S23", "S13"]),
    P("The Governor's office then changed the tempo. After the August 3, 2026 letter that stopped Batch Zero classification, Governor Greg Abbott directed the water board on September 14, 2026 to compel data center water reporting, and on September 21, 2026 directed the Texas Commission on Environmental Quality to halt all permits sought by data centers until ERCOT completes its audit. His statement says no state agency shall move forward with regulatory approvals related to data center development until that information is acquired, and that data centers must cover all electrical infrastructure costs and abide by setback requirements. The Commission had already granted ERCOT good cause exceptions from Batch Zero deadlines on August 20, 2026, and ERCOT's November 4, 2026 filing in Project 59142 still reports a verification and audit process under way.", ["S6", "S5", "S22", "S36"]),
    P("The 90th Legislature, which convenes in January 2027, will take up the next round, and the prefiled bills point one way. House Bill 1271 would repeal the state sales and use tax exemptions for data centers and large data center projects, deny pending applications and let existing certifications run out; Faraday's bill feed shows seven other prefiled bills with the same repeal aim. House Bill 1273 would impose a two-year moratorium on permits and new electric service for covered data centers of 20 megawatts or more and require local option elections. Senate Bill 34 would let counties create zoning districts for large electricity users in unincorporated areas. The Governor's statement of September 21, 2026 says he will work with the Legislature next session to eliminate financial incentives for data centers.", ["S26", "S27", "S28", "S29", "S6"]),
    P("Local governments have moved faster than the Legislature. Austin County posted an executed moratorium order on battery storage and data centers on July 27, 2026. Faraday's moratorium inventory also lists a Hays County water-protection review period adopted on June 23, 2026, a 120-day Harlingen ordinance approved on June 17, 2026, and a 90-day Brownsville pause scheduled for final reading on November 4, 2026. Hill County adopted a moratorium on May 12, 2026 and rescinded it on June 4, 2026, after a developer's federal suit. Fort Worth shows both sides: its council approved data center planned developments in September 2025, excluded data centers from an industrial rezoning in June 2026, and continued a ten-year data center tax abatement in May 2026.", ["S20", "S21", "S19"]),
    P("Federal action has touched Texas mainly at the edges. On January 24, 2026 the Department of Energy issued Order No. 202-26-01, authorizing ERCOT to direct backup generation at data centers and other large loads as a last resort around an energy emergency, and on January 25, 2026 Order No. 202-26-04, directing ERCOT to dispatch specified resources as needed to maintain reliability. FERC's show cause orders of June 18, 2026 give the six grid operators under its jurisdiction 60 days to justify or reform large-load tariffs, which reaches only the share of Texas load outside ERCOT. Our momentum calls: local headwind, state headwind, federal mixed.", ["S24", "S25", "S3"]),
  ] },
  { key: "tax_incentives", heading: "Tax and incentives", kicker: "The main incentive is the most exposed", paragraphs: [
    P("Texas's main incentive is a state sales and use tax exemption for certified data centers, run by the Comptroller. It covers the 6.25 percent state tax on electricity, cooling, emergency generators, servers and other qualifying items, but not local sales taxes. Certification needs at least 100,000 square feet, 20 qualifying jobs and a capital investment of at least $200 million over five years; the exemption lasts 10 years, or 15 years for investment of at least $250 million, and is revoked if commitments are missed. It is now the most exposed incentive in the state: House Bill 1271 would repeal it for new projects, and the Governor has said he will seek to end data center incentives.", ["S30", "S26", "S6"]),
  ] },
];

const derived = [
  { value: "JPAS 66.1; COM 71.5; ENV 20.8; INC 100.0; LBR 81.4; NET 90.6; PWR 62.9; REG 69.1; RSC 50.6; WTR 64.5", formula: "select r.tier_code, r.tier_name, r.tier_quality, r.imputed, j.jpas_quality, j.jpas_quality_computed_at::date from public.jurisdictions j join public.v_jw_brief_tier_readings r on r.jurisdiction_id = j.id where j.level = 'state' and j.state_abbr = 'TX' order by r.tier_code", inputs: [{ value: "66.1, 71.5, 20.8, 100.0, 81.4, 90.6, 62.9, 69.1, 50.6, 64.5", source: "S32" }] },
  { value: "State medians: JPAS 64.3; COM 64.6; ENV 32.2; INC 100.0; LBR 73.8; NET 84.6; PWR 57.3; REG 86.3; RSC 39.0; WTR 72.6", formula: "select r.tier_code, percentile_cont(0.5) within group (order by r.tier_quality) from public.jurisdictions j join public.v_jw_brief_tier_readings r on r.jurisdiction_id = j.id where j.level = 'state' group by r.tier_code union all select 'JPAS', percentile_cont(0.5) within group (order by j.jpas_quality) from public.jurisdictions j where j.level = 'state'", inputs: [{ value: "64.3, 64.6, 32.2, 100.0, 73.8, 84.6, 57.3, 86.3, 39.0, 72.6", source: "S32" }] },
  { value: "40.7%", formula: "81948 / 201308 * 100", inputs: [{ value: "81948", source: "S15" }, { value: "201308", source: "S15" }] },
  { value: "22.1%", formula: "44512 / 201308 * 100", inputs: [{ value: "44512", source: "S15" }, { value: "201308", source: "S15" }] },
  { value: "16.7%", formula: "33658 / 201308 * 100", inputs: [{ value: "33658", source: "S15" }, { value: "201308", source: "S15" }] },
  { value: "9.0%", formula: "18205 / 201308 * 100", inputs: [{ value: "18205", source: "S15" }, { value: "201308", source: "S15" }] },
  { value: "7.7%", formula: "(13019 + 2555) / 201308 * 100", inputs: [{ value: "13019", source: "S15" }, { value: "2555", source: "S15" }, { value: "201308", source: "S15" }] },
  { value: "2.55%", formula: "5139 / 201308 * 100", inputs: [{ value: "5139", source: "S15" }, { value: "201308", source: "S15" }] },
  { value: "0.98%", formula: "(798 + 709 + 177 + 158 + 123) / 201308 * 100", inputs: [{ value: "798, 709, 177, 158, 123", source: "S15" }, { value: "201308", source: "S15" }] },
  { value: "5.1", formula: "438000 / 85508", inputs: [{ value: "438,000", source: "S4" }, { value: "85,508", source: "S4" }] },
  { value: "111", formula: "70 + 41", inputs: [{ value: "70", source: "S17" }, { value: "41", source: "S17" }] },
  { value: "43.7%", formula: "111 / 254 * 100", inputs: [{ value: "70, 41", source: "S17" }, { value: "254", source: "S17" }] },
  { value: "3.14%", formula: "7502 / 238600 * 100", inputs: [{ value: "7,502", source: "S10" }, { value: "238.6 GW", source: "S10" }] },
  { value: "27,400 MW", formula: "40000 - 3188 - 9446", inputs: [{ value: "40 GW", source: "S12" }, { value: "3,188", source: "S12" }, { value: "9,446", source: "S12" }] },
  { value: "64,200 MW", formula: "70500 - 6297", inputs: [{ value: "70.5 GW", source: "S11" }, { value: "6,297", source: "S11" }] },
  { value: "231,100 MW", formula: "238600 - 7502", inputs: [{ value: "238.6 GW", source: "S10" }, { value: "7,502", source: "S10" }] },
];

const J = (tier_code, tier_label, score, state_median) => ({ tier_code, tier_label, score, measured: true, state_median, computed_at: "2026-11-30" });
const E = (group, label, entity, value, unit, basis, kind, as_of, source_ref, extra = {}) => ({ group, label, entity, value, unit, basis, kind, as_of, source_ref, ...extra });
const M = (tier, date, event, status, effect, source_ref, extra = {}) => ({ tier, date, event, status, effect, source_ref, ...extra });

const figures = [
  { type: "jpas_profile", title: "Jurisdiction Watch readings: strong on network, labor and incentives, weak on environmental risk and regulation", caption: "State-level JPAS readings on a 0 to 100 scale, with the median of all states, computed 30 November 2026. All readings are measured, none imputed.", rows: [
    J("JPAS", "Composite", 66.1, 64.3), J("PWR", "Power & Energy", 62.9, 57.3), J("WTR", "Water & Cooling Readiness", 64.5, 72.6), J("NET", "Network & Connectivity Infrastructure", 90.6, 84.6), J("COM", "Community & Social", 71.5, 64.6), J("REG", "Regulatory Environment", 69.1, 86.3), J("INC", "Incentives", 100, 100), J("ENV", "Environmental Risk", 20.8, 32.2), J("LBR", "Labor & Workforce", 81.4, 73.8), J("RSC", "Real Estate / Site", 50.6, 39),
  ], cites: ["S32"] },
  { type: "energy_posture", title: "A gas-led fleet, a storage-and-solar queue and large-load requests far above peak", caption: "Operating generating capacity by fuel (EIA-860, nameplate share), ERCOT generation queue by fuel as of February 2026, and four posture metrics.", rows: [
    E("generation_mix", "Natural gas", "Texas operating generators (EIA-860)", 40.7, "%", "nameplate_generation", "actual", "2026-12-03", "S15"),
    E("generation_mix", "Wind", "Texas operating generators (EIA-860)", 22.1, "%", "nameplate_generation", "actual", "2026-12-03", "S15"),
    E("generation_mix", "Solar", "Texas operating generators (EIA-860)", 16.7, "%", "nameplate_generation", "actual", "2026-12-03", "S15"),
    E("generation_mix", "Batteries", "Texas operating generators (EIA-860)", 9.0, "%", "nameplate_generation", "actual", "2026-12-03", "S15"),
    E("generation_mix", "Coal", "Texas operating generators (EIA-860)", 7.7, "%", "nameplate_generation", "actual", "2026-12-03", "S15"),
    E("generation_mix", "Nuclear", "Texas operating generators (EIA-860)", 2.55, "%", "nameplate_generation", "actual", "2026-12-03", "S15"),
    E("generation_mix", "Other", "Texas operating generators (EIA-860)", 0.98, "%", "nameplate_generation", "actual", "2026-12-03", "S15"),
    E("queue", "Energy storage", "ERCOT", 177642, "MW", "nameplate_generation", "actual", "2026-02-28", "S9"),
    E("queue", "Solar", "ERCOT", 162927, "MW", "nameplate_generation", "actual", "2026-02-28", "S9"),
    E("queue", "Gas", "ERCOT", 60715, "MW", "nameplate_generation", "actual", "2026-02-28", "S9"),
    E("queue", "Wind", "ERCOT", 47793, "MW", "nameplate_generation", "actual", "2026-02-28", "S9"),
    E("metric", "Large-load requests tracked", "ERCOT", 438000, "MW", "utility_load", "actual", "2026-06-18", "S3", { direction: "neutral" }),
    E("metric", "All-time peak demand", "ERCOT", 85508, "MW", "utility_load", "actual", "2023-08-10", "S8", { direction: "neutral" }),
    E("metric", "Preliminary demand forecast for 2032", "ERCOT", 367790, "MW", "utility_load", "forecast", "2026-04-15", "S8", { direction: "neutral" }),
    E("metric", "Average retail price", "Texas (EIA)", 9.79, "cents/kWh", "price", "actual", "2024-12-31", "S14", { direction: "lower_better" }),
  ], cites: ["S15", "S9", "S3", "S8", "S14"] },
  { type: "water_stress", title: "More than two in five Texas counties sit in the two most stressed water bands", caption: "Texas counties by WRI Aqueduct 4.0 baseline water stress band, county-polygon area-weighted, with the number of counties in each band. No county is named; Faraday holds no current drought feed.", rows: [
    { area: "Extremely high baseline stress band", stress_band: "extremely_high", note: "70 of 254 counties", as_of: "2026-07-12", source_ref: "S17" },
    { area: "High baseline stress band", stress_band: "high", note: "41 of 254 counties", as_of: "2026-07-12", source_ref: "S17" },
    { area: "Medium-high baseline stress band", stress_band: "medium_high", note: "53 of 254 counties", as_of: "2026-07-12", source_ref: "S17" },
    { area: "Low-medium baseline stress band", stress_band: "low_medium", note: "52 of 254 counties", as_of: "2026-07-12", source_ref: "S17" },
    { area: "Low baseline stress band", stress_band: "low", note: "38 of 254 counties", as_of: "2026-07-12", source_ref: "S17" },
  ], cites: ["S17"] },
  { type: "footprint_timeline", title: "Large-load requests have outrun approvals to energize", caption: "ERCOT large loads at each December planning report, utility-load megawatts, 2023 to 2025: approved to energize since January 2022, planning studies approved (reported separately only in 2023) and the remaining requests. Large loads include crypto mining and industrial users as well as data centers.", rows: [
    { period: "2023", operating_mw: 3188, under_construction_mw: 9446, announced_mw: 27400, basis: "utility_load", kind: "actual", event: "Requests tracked: nearly 40 GW", source_ref: "S12" },
    { period: "2024", operating_mw: 6297, under_construction_mw: 0, announced_mw: 64200, basis: "utility_load", kind: "actual", event: "Requests tracked: nearly 70.5 GW", source_ref: "S11" },
    { period: "2025", operating_mw: 7502, under_construction_mw: 0, announced_mw: 231100, basis: "utility_load", kind: "actual", event: "Requests tracked: nearly 238.6 GW; about 410 GW by March 26, 2026", source_ref: "S10" },
  ], cites: ["S12", "S11", "S10", "S9"] },
  { type: "momentum_matrix", title: "Local headwind, state headwind, federal mixed", caption: "Dated actions from 2025 to November 2026 by tier of government and their effect on data center development.", rows: [
    M("local", "2025-09-30", "Fort Worth council approves planned-development rezonings for data center use", "approved", "tailwind", "S19", { instrument: "ZC-25-131, ZC-25-132", locality: "Fort Worth", actor: "Fort Worth City Council" }),
    M("local", "2026-05-12", "Fort Worth continues a ten-year tax abatement for a data center at Veale Ranch", "pending", "mixed", "S19", { instrument: "M&C 26-0243", locality: "Fort Worth", actor: "Fort Worth City Council" }),
    M("local", "2026-06-09", "Fort Worth approves an industrial rezoning that excludes data center use", "approved", "headwind", "S19", { instrument: "ZC-26-039", locality: "Fort Worth", actor: "Fort Worth City Council" }),
    M("local", "2026-07-27", "Austin County posts its executed battery storage and data center moratorium order", "adopted", "headwind", "S20", { locality: "Austin County", actor: "Austin County Commissioners Court" }),
    M("state", "2025-05-29", "Senate Bill 6 passes the Legislature: large-load standards, cost recovery and curtailment", "passed_legislature", "mixed", "S1", { instrument: "S.B. No. 6", actor: "Texas Legislature" }),
    M("state", "2026-08-20", "Commission grants ERCOT good cause exceptions from Batch Zero deadlines", "approved", "headwind", "S22", { instrument: "Project No. 59142", actor: "Public Utility Commission of Texas" }),
    M("state", "2026-09-14", "Governor directs the water board to compel data center water-use reporting", "statement", "headwind", "S6", { actor: "Governor Greg Abbott" }),
    M("state", "2026-09-21", "Governor directs TCEQ to halt data center permits until ERCOT's audit is complete", "statement", "headwind", "S6", { actor: "Governor Greg Abbott" }),
    M("state", "2026-10-08", "Large-load interconnection rule takes effect: $100,000 study fee, $50,000 per MW security", "adopted", "mixed", "S2", { instrument: "16 TAC §25.194", actor: "Public Utility Commission of Texas" }),
    M("state", "2026-11-20", "House Bill 1271 prefiled to repeal the data center sales tax exemptions", "filed", "headwind", "S26", { instrument: "H.B. No. 1271" }),
    M("state", "2026-11-20", "House Bill 1273 prefiled: two-year moratorium and local option elections", "filed", "headwind", "S27", { instrument: "H.B. No. 1273" }),
    M("federal", "2026-01-24", "DOE emergency order lets ERCOT direct data center backup generation as a last resort", "decided", "mixed", "S24", { instrument: "Order No. 202-26-01", actor: "U.S. Department of Energy" }),
    M("federal", "2026-01-25", "DOE emergency order directs ERCOT to dispatch specified resources for reliability", "decided", "mixed", "S24", { instrument: "Order No. 202-26-04", actor: "U.S. Department of Energy" }),
    M("federal", "2026-06-18", "FERC show cause orders on large-load tariffs for the six grid operators it regulates", "decided", "tailwind", "S25", { actor: "Federal Energy Regulatory Commission" }),
  ], cites: ["S19", "S20", "S1", "S22", "S6", "S2", "S26", "S27", "S24", "S25"] },
];

const spec = {
  profile: "jurisdiction-state",
  subject: { type: "jurisdiction", key: "US-TX", name: "Texas", code: "TX" },
  title: "Texas: the open grid adds a gate",
  subtitle: "ERCOT's large-load queue, the 2026 approval pause and the repeal bills waiting for the 2027 session",
  punchline: "Texas still wants data centers on its grid, but since 2026 it wants proof, payment and patience first.",
  tier: "standard",
  as_of: "2026-12-03",
  byline: "Faraday Intelligence jurisdiction desk",
  thesis,
  tiles: [
    { value: "438,000 MW", label: "of large-load requests tracked by ERCOT, nearly 89 percent from data centers", cites: ["S3"] },
    { value: "75 MW", label: "threshold for the Senate Bill 6 large-load rules, with a study fee of at least $100,000", cites: ["S1"] },
    { value: "7,502 MW", label: "approved to energize since January 2022, against nearly 238.6 GW of requests", cites: ["S10"] },
    { value: "66.1", label: "Jurisdiction Watch composite, above the state median of 64.3", cites: ["S32"] },
  ],
  sections,
  figures,
  take: {
    position: "We rate Texas a gaining market through 2027 for well-capitalized developers who can verify demand, post $50,000 per MW of security and bring their own generation or accept curtailment, and a slowing one for speculative requests. The state is not closing to data centers; it is making them prove, pay for and share the grid they want.",
    basis: "Based on Senate Bill 6, 16 TAC §25.194, ERCOT's Batch Zero filings and planning reports, the Governor's directives of September 2026, the 2027 State Water Plan and the bills prefiled for the 2027 session.",
    confidence: "moderate",
    personas: [
      { persona: "site_selection_developers", implication: "Assume Batch Zero classifications and new approvals stay paused until the audit ends; budget the $100,000 study fee and $50,000 per MW of security, and favour sites with on-site generation or curtailable designs, which the batch framework lets connect at higher load levels.", cites: ["S2", "S4", "S5"] },
      { persona: "utility_infrastructure_investors", implication: "Demand is not the constraint: 453,562 MW of generation requests and more than 438,000 MW of large-load requests sit in ERCOT's queues. Value accrues to firm and flexible supply placed beside load, and to transmission, where ERCOT's final Batch Zero plan is expected in Fall 2027.", cites: ["S9", "S3"] },
      { persona: "state_local_policymakers", implication: "Texas has chosen verification and cost recovery over a statewide ban, but the 2027 session will decide whether the sales tax exemption survives; counties weighing a pause should note that Hill County rescinded its moratorium after a developer's federal suit.", cites: ["S1", "S26", "S21"] },
    ],
  },
  unit_economics: null,
  change_view: [
    { title: "The audit clears projects", text: "If the ERCOT and Commission report and the verification process release Batch Zero classifications early in 2027 with modest cuts, the pause becomes a one-time cleanup of speculative requests and we would move the state call toward mixed." },
    { title: "The exemption is repealed", text: "If the Legislature repeals the sales tax exemption, new Texas projects lose the state tax saving on electricity and equipment; we would cut our call for equipment-heavy and speculative builds while leaving certified projects unaffected." },
    { title: "County powers spread", text: "If more counties follow Austin County, or Senate Bill 34 gives counties zoning power over large loads, siting shifts toward incorporated industrial land; a court loss for a county pause would push the other way." },
  ],
  watch: [
    { when: "10 December 2026", date: "2026-12-10", estimated: false, kind: "filing_deadline", trigger: "Deadline for ERCOT and the Commission to publish their data center impact report from the request sent to developers of 25 MW or more.", cites: ["S7"] },
    { when: "31 December 2026", date: "2026-12-31", estimated: false, kind: "filing_deadline", trigger: "Deadline in Senate Bill 6 for the Commission to amend wholesale transmission charge rules after its review of the four coincident peak method.", cites: ["S1"] },
    { when: "12 January 2027", date: "2027-01-12", estimated: false, kind: "session", trigger: "The 90th Legislature convenes; House Bill 1271, House Bill 1273 and Senate Bill 34 become eligible for committee referral.", cites: ["S31", "S26", "S27", "S28"] },
    { when: "31 May 2027", date: "2027-05-31", estimated: false, kind: "session", trigger: "Last day of the 90th regular session: a repeal of the data center sales tax exemption must pass by then or wait for a special session.", cites: ["S31", "S26"] },
    { when: "December 2026 (tentative)", date: "2026-12-15", estimated: true, kind: "vote", trigger: "Texas Water Development Board considers adopting the amended 2027 State Water Plan at a meeting tentatively set for December 2026.", cites: ["S16"] },
    { when: "June 2027 (planned)", date: "2027-06-30", estimated: true, kind: "filing_deadline", trigger: "Batch Zero commitment deadline, currently planned for June 2027, when developers must post financial security and prove site control.", cites: ["S4"] },
  ],
  sources,
  derived,
  officials: [
    { name: "Greg Abbott", office: "Governor of Texas", role: "governor", as_of: "2026-12-03", cites: ["S35", "S6"] },
    { name: "John Cornyn", office: "U.S. Senator for Texas", role: "us_senator", as_of: "2026-12-03", cites: ["S33"] },
    { name: "Ted Cruz", office: "U.S. Senator for Texas", role: "us_senator", as_of: "2026-12-03", cites: ["S33"] },
    { name: "Craig Goldman", office: "U.S. Representative, Texas 12th District (Fort Worth)", role: "us_representative", as_of: "2026-12-03", cites: ["S34"] },
  ],
  momentum_call: {
    local: { call: "headwind", because: "In 2026 the leading local actions restricted siting: Austin County executed a moratorium order and Fort Worth excluded data centers from an industrial rezoning, while its data center abatement stalled.", cites: ["S20", "S19"] },
    state: { call: "headwind", because: "The Governor paused data center approvals pending audits, the Commission extended Batch Zero deadlines, and prefiled bills would repeal the sales tax exemption or impose a two-year moratorium.", cites: ["S6", "S22", "S26", "S27"] },
    federal: { call: "mixed", because: "Federal emergency orders let ERCOT call on data center backup generation in January 2026, and FERC's June large-load orders speed access only outside ERCOT.", cites: ["S24", "S25"] },
  },
  change_log: "2026-12-03: first build of the Texas state profile (BL4-10, FDY-581, Lane B).",
};
fs.writeFileSync(`${D}/spec.json`, JSON.stringify(spec, null, 2) + "\n");
console.log("ok");
