import fs from "node:fs";
const D = "/home/user/Faraday-Briefing-Library/docs/bl4/states/tx";
const raw = (f) => fs.readFileSync(`${D}/raw/${f}`, "utf8").split("\n").filter((l) => !/^(URL:|Fetched |Linked from|\(also )/.test(l)).join(" ").replace(/&ldquo;|&rdquo;/g, '"').replace(/&rsquo;/g, "'").replace(/&mdash;/g, "—").replace(/&ndash;/g, "–").replace(/\s+/g, " ").trim();
const pack = JSON.parse(fs.readFileSync(`${D}/pack.json`, "utf8"));
const g = pack.generation;
const mor = (re) => pack.items.find((i) => i.kind === "moratorium" && re.test(i.title)).title;
const bills = pack.items.filter((i) => i.kind === "legiscan_bill" && /90R/.test(i.url) && /(repeal|moratori)/i.test(i.title)).map((i) => `${i.date} | ${i.title.slice(0, 170)}`).join(" || ");
const ev = {
  S1: raw("sb6_enrolled.txt"),
  S2: "Adopting order: PUCT Project No. 58481, \"ORDER ADOPTING NEW 16 TAC §25.194\", filed 2026-09-18 (Interchange item 218); Texas Register acknowledgement \"Effective 10.08.2026\" (item 219). " + raw("puct_25-194_rule.txt"),
  S3: raw("ercot_batch_zero_2026-06-18.txt"),
  S4: raw("ercot_trending_batch_2026-06-18.txt"),
  S5: raw("ercot_market_notice_M-A080326-01.txt"),
  S6: raw("gov_tceq_halt_2026-09-21.txt"),
  S7: raw("ercot_data_center_impact_rfi.txt"),
  S8: raw("ercot_ltlf_2026-04-15.txt"),
  S9: raw("ercot_senate_bc_2026-04-01.txt"),
  S10: raw("ercot_constraints_needs_2023_2025.txt").split("[2024]")[0],
  S11: "[2024]" + raw("ercot_constraints_needs_2023_2025.txt").split("[2024]")[1].split("[2023]")[0],
  S12: "[2023]" + raw("ercot_constraints_needs_2023_2025.txt").split("[2023]")[1],
  S13: raw("ercot_ceo_update_2026-06-01.txt"),
  S14: raw("eia_tx_profile_2024.txt"),
  S15: `Faraday BL4 evidence pack for Texas, built 2026-12-03 from the Faraday database. EIA-860 generator inventory, report year ${g.report_year}: operating (OP) ${g.operating_mw} MW across ${g.by_status.OP.generators} generators. Operating MW by energy source: ` +
    g.operating_by_energy_source.map((r) => `${r.energy_source} ${r.mw}`).join("; ") +
    `. (NG natural gas; WND wind; SUN solar; MWH batteries; SUB subbituminous coal; NUC nuclear; LIG lignite; DFO distillate oil; WAT hydro; OG other gas; WH waste heat; BLQ black liquor.) EPA SDWIS: active public water systems ${pack.water.sdwis.active_systems}; active community water systems ${pack.water.sdwis.active_cws}; population served by community systems ${pack.water.sdwis.cws_population_served}. Drought monitor: ${pack.water.drought_monitor}`,
  S16: raw("twdb_2027_state_water_plan.txt"),
  S17: "Query result, Faraday Jurisdiction Watch water layer, queried 2026-12-03: select band, count(*) from jpas_attributes (attribute WTR-03, source wri_aqueduct_40_overlay, dataset_version aqueduct40_polygon_area_weighted_2026_07) joined to Texas county jurisdictions. Method: WRI Aqueduct 4.0 baseline-annual, county-polygon area-weighted mean bws_score, banded to 1-5 readiness (band 1 = most stressed). Texas counties by band: band 1 (Aqueduct category 4, extremely high) 70; band 2 (category 3, high) 41; band 3 (category 2, medium-high) 53; band 4 (category 1, low-medium) 52; band 5 (category 0, low) 38; 254 counties in total. Data: WRI Aqueduct 4.0 (CC-BY-4.0).",
  S18: "Query result, Faraday data center register (dc_facility_current), queried 2026-12-03, US-TX records by lifecycle_status and publishable: announced, publishable 9; construction, publishable 33; operational, publishable 93; permitted, publishable 55; unknown, publishable 2; unknown, not publishable 361. 553 records in total, 192 cleared for publication. capacity_value is null on every Texas record (no megawatt basis).",
  S19: raw("fortworth_legistar_dc_matters.txt"),
  S20: raw("austin_county_moratorium_order.txt"),
  S21: "Faraday moratorium inventory (moratorium_nation_inventory, Moratorium Nation dataset, CC-BY-4.0), Texas rows as carried in the BL4 pack built 2026-12-03, with date_enacted_iso: Hill County 2026-05-12; Harlingen 2026-06-17; Hays County 2026-06-23; Austin County 2026-07-27; Brownsville 2026-11-04. " +
    [/^Hill County/, /^Harlingen/, /^Hays County/, /^Austin County/, /^Brownsville/].map(mor).join(" || "),
  S22: raw("puct_59142_item53_order.txt"),
  S23: raw("puct_58482_item30_pfp.txt"),
  S36: raw("ercot_59142_item78_update.txt"),
  S24: raw("doe_202c_orders_2026.txt"),
  S25: raw("ferc_large_load_show_cause_2026-06-18.txt"),
  S26: "[HB 1271]" + raw("txleg_90r_bills.txt").split("[HB 1271]")[1].split("[HB 1273]")[0],
  S27: "[HB 1273]" + raw("txleg_90r_bills.txt").split("[HB 1273]")[1].split("[SB 34]")[0],
  S28: "[SB 34]" + raw("txleg_90r_bills.txt").split("[SB 34]")[1],
  S29: "Faraday LegiScan bill feed, Texas 90th Legislature (2027) data center bills matching repeal or moratorium, as carried in the BL4 pack built 2026-12-03 (filed date | bill: title): " + bills,
  S30: raw("comptroller_dc_exemption.txt"),
  S31: raw("lrl_session_years.txt"),
  S32: "Query result, 3 December 2026 (Jurisdiction Watch state readings computed 2026-11-30; rounded to one decimal). JPAS composite 66.1; state median 64.3. Community & Social 71.5 (median 64.6). Environmental Risk 20.8 (median 32.2). Incentives 100.0 (median 100.0). Labor & Workforce 81.4 (median 73.8). Network & Connectivity Infrastructure 90.6 (median 84.6). Power & Energy 62.9 (median 57.3). Regulatory Environment 69.1 (median 86.3). Real Estate / Site 50.6 (median 39.0). Water & Cooling Readiness 64.5 (median 72.6). All nine tier readings measured (not imputed). Unrounded: JPAS 66.13; COM 71.51; ENV 20.80; INC 100.00; LBR 81.40; NET 90.59; PWR 62.92; REG 69.09; RSC 50.58; WTR 64.50; medians JPAS 64.315; COM 64.585; ENV 32.185; INC 100; LBR 73.835; NET 84.645; PWR 57.29; REG 86.28; RSC 38.96; WTR 72.575.",
  S33: raw("officials.txt").split("2) https")[0].split("1) https")[1].replace(/^/, "https"),
  S34: raw("officials.txt").split("2) https")[1].split("3) https")[0].replace(/^/, "https"),
  S35: "https" + raw("officials.txt").split("3) https")[1],
  _note: "fetched via the Supabase http extension (public.abf_http_get, public.rb_fetch_text; PDFs through the r.jina.ai reader); HTML stripped by SQL regex; whitespace collapsed. Verbatim excerpts in docs/bl4/states/tx/raw/. S15, S17, S18, S21, S29 and S32 are Faraday database query results.",
};
fs.writeFileSync(`${D}/evidence.json`, JSON.stringify(ev, null, 2) + "\n");
console.log(Object.keys(ev).length, Object.entries(ev).map(([k, v]) => `${k}:${v.length}`).join(" "));
