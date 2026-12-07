-- Weighted signal velocity for Cushman & Wakefield, pack 100acb17-d965-42ea-8f2b-0fd4e15dc1a6 (BL4-06, 2026-12-05)
with it as (
  select (i->>'date')::date d, i->>'title' title, i->>'url' url, i->>'source_type' st,
         lower(coalesce(substring(i->>'url' from '^https?://([^/]+)'),'')) host
  from public.bl4_evidence_packs p, jsonb_array_elements(p.pack->'items') i
  where p.id='100acb17-d965-42ea-8f2b-0fd4e15dc1a6'
), c as (
  select *, lower(case when host like 'news.google.com%' then coalesce(substring(title from ' - ([^-]+)$'),'') else host end) pub
  from it where d >= '2026-01-01' and d < '2026-12-01'
), t as (
  select *,
   case
    when host ~ '(^|\.)(cushmanwakefield\.com|sec\.gov)$' or st in ('financial','sec_filing')
         or host ~ '(globenewswire|businesswire|prnewswire)' or pub ~ '(cushman|business wire|globenewswire|pr newswire)' then 1.0
    when st='social' or host ~ '(x\.com|twitter|reddit|linkedin|facebook|youtube|stocktitan|marketbeat|seekingalpha|zacks|fool\.com|finance\.yahoo|investing\.com|tipranks|simplywall|benzinga|msn\.com|nasdaq\.com|tradingview|gurufocus|americanbankingnews|defenseworld|etfdailynews|marketscreener|insidermonkey|stockstory|ainvest|theglobeandmail|marketwatch|investorplace|kalkine|stocktwits|finviz|moomoo|webull|substack)'
         or pub ~ '(marketbeat|seeking alpha|zacks|motley fool|yahoo|investing\.com|tipranks|simply wall|benzinga|msn|nasdaq|tradingview|gurufocus|american banking|defense world|etf daily|marketscreener|insider monkey|stockstory|ainvest|marketwatch|investorplace|kalkine|stocktwits|finviz|moomoo|ad hoc news|baystreet|stock titan|investing|sharecast)' then 0.25
    else 0.6 end w,
   case
    when host like '%cushmanwakefield.com' and url ~ '/insights' then 'other'
    when title ~* 'marketbeat' then 'other'
    when title ~* '(\mshares?\M|\mstock|price target|\mrating|analyst|upgrade|downgrade|dividend|holdings?\M|\mstake\M|position in|investor|outperform|underperform|valuation|short interest|nyse:\s*cwk|\(cwk\)|\mbuy\M|\msell\M|hedge fund|52-week|market cap|\moptions\M|bonds? offering|notes offering|senior notes|priced? .*notes|\mbeats?\M|\mmiss|whisper|term loan|repric)' then 'market'
    when title ~* '(trends|outlook|survey|vacancy|absorption|take-up|research|figures|market report|marketbeat|cost guide|market comparison|update h[12]|h[12] 20|largest .* market|market sees|sets record in|according to cushman|report)' then 'other'
    when title ~* '(data cent|datacent|data centre|campus|critical|facilit|services|capacity|\mmw\M|megawatt|acqui|deal|contract|partner|launch|open|build|invest|expan|results|revenue|earnings|quarter|guidance|\mai\M|power|construct|lease|leasing|leases|land|develop|hyperscal|joint venture|appoint|hire|names|sells|sale|brokered|arranges|secures|completes)' then 'operating'
    else 'other' end theme
  from c
), dd as (  -- distinct headlines: one row per month+title
  select to_char(d,'YYYY-MM') m, lower(btrim(title)) k, max(w) w, min(theme) theme from t group by 1,2
)
select m, count(*) raw, sum(case when w=1.0 then 1 else 0 end) t1, sum(case when w=0.6 then 1 else 0 end) t6, sum(case when w=0.25 then 1 else 0 end) t25,
 round(sum(w),2) weighted,
 round(sum(case when theme='operating' then w else 0 end),2) operating,
 round(sum(case when theme='market' then w else 0 end),2) market,
 round(sum(case when theme='other' then w else 0 end),2) other
from dd group by m order by m;
