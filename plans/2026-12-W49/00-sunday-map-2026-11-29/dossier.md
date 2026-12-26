# Dossier 00: «خريطة الأسبوع» — US week Mon 30 Nov – Fri 4 Dec 2026
Researched Sat 28 Nov 2026 for publication Sun 29 Nov 2026. This is information, not advice or a recommendation. No religious rulings are included. "Compliant" refers only to the `status` column in `data/universe_us.csv` (screen as of 2026-11-06).
Prices are closes from Fri 27 Nov 2026, a shortened Black Friday session that closed at 1 p.m. ET.
Wording rule for slides: use «صعد» / «نزل» only. Never use «طارت».

Data notes:
- Prices come from TradingView (MCP quote batch plus daily bars) and are cross-checked against web quote pages and news extracts.
- November % = close 27 Nov vs close 30 Oct 2026 (the last October session), calculated from TradingView daily bars. The Oct 30 close was then checked separately on the web.
- stockanalysis.com page fetch failed (DNS block in this session), so search extracts were used instead.
- TradingView tool quota ran out partway through. The economic calendar came from web sources, not the TV calendar tool.

## Corrections to the brief (read first)
- **Nvidia did NOT close lower on 27 Nov.** It opened higher, reversed, and spent much of the session lower, but it **closed +0.80% at 150.49**.
  - Sources: TradingView and https://www.stocktitan.net/articles/stock-market-today-live-november-27-2026
- **Jensen Huang is back as Nvidia CEO.** He left on 12 Nov, and the board **reinstated him on Mon 23 Nov**. NVDA rose about 31% that day: 125.53 → 165.05, +31.5% on TV bars.
  - https://nvidianews.nvidia.com/news/nvidia-board-reinstates-jensen-huang-as-president-ceo-and-board-director
  - https://www.cnbc.com/2026/11/23/nvidia-jensen-huang-ceo.html
- **CrowdStrike is resolved. It already reported, on Mon 23 Nov,** together with its all-stock deal to buy Zscaler. It does not report this week.
  - https://www.cnbc.com/2026/11/23/crowdstrike-zscaler-aquisition-ai-cyberattacks.html
  - https://www.benzinga.com/markets/earnings/26/11/63546827/crowdstrike-beats-earnings-estimates-raises-guidance-yet-stock-plunges-after-zscaler-deal
- **HPE is `non_compliant`** (debt 35% of market cap). It is excluded, along with KR and DG.
- **MongoDB also reports Tue 1 Dec after close,** as do GitLab and Credo, according to Earnings Whispers.

## Compliance check (grep of data/universe_us.csv, asof 2026-11-06)
| Ticker | Company (CSV) | status | reasons |
|---|---|---|---|
| MRVL | Marvell Technology, Inc. | compliant | اجتاز فلتر النشاط والنسب |
| CRM | Salesforce, Inc. | compliant | اجتاز فلتر النشاط والنسب |
| MDB | MongoDB, Inc. | compliant | اجتاز فلتر النشاط والنسب |
| NVDA | NVIDIA Corporation | compliant | اجتاز فلتر النشاط والنسب |
| NTNX | Nutanix, Inc. | compliant | اجتاز فلتر النشاط والنسب |
| OKTA | Okta, Inc. | compliant | اجتاز فلتر النشاط والنسب |
| Alternates: MU, SNOW, ZS, AMBA, CRWD, SNDK | — | compliant (all six) | اجتاز فلتر النشاط والنسب |
| Excluded: KR, DG, HPE | — | non_compliant | debt 59% / 52% / 35% of market cap |
| Excluded: ORCL | — | non_compliant | debt 49% |

---

## 1. The six picks

### Could go UP (catalyst or good news)

| # | Ticker | Company | 27 Nov close | 27 Nov % | November % | Catalyst (date) | One-liner (Kuwaiti) |
|---|---|---|---|---|---|---|---|
| U1 | **MRVL** | Marvell Technology | **140.54** | **+7.34%** | **−28.4%** (worst November since 2000) | Q3 FY27 earnings, **Tue 1 Dec after close** | نزل ٢٨٪ بنوفمبر، ونتايجه الثلاثاء ممكن تقلب الصورة |
| U2 | **CRM** | Salesforce | **198.21** | **+0.51%** | **−13.5%** | Q3 FY27 earnings, **Wed 2 Dec after close** (date confirmed by the company) | التوقعات نازلة واجد، وأي نتيجة زينة الأربعاء ممكن تصعّده |
| U3 | **MDB** | MongoDB | **320.12** | **+2.10%** | **−9.3%** | Q3 FY27 earnings, **Tue 1 Dec after close** | فاق التوقعات آخر أربع فصول، ونتايجه بعد إغلاق الثلاثاء |

**Why each one (checkable):**
- **MRVL.** The stock has been sold off hard on two worries: dilution from its all-stock Lumentum deal, and the wider AI-chip selloff. That leaves expectations low going into the report.
  - Consensus: about $1.10 EPS on about $3.15B revenue. Company guidance is $1.05–1.15.
  - It rose 7.34% on Friday and 14.9% over the holiday week.
  - **Two-sided risk:** options price a move of about ±16%. After its last report it fell 10.3% despite a beat.
- **CRM.** Analysts at Oppenheimer and Morgan Stanley say the bar is now low after the stock's slide.
  - Company Q3 guide: revenue $11.42–11.50B and EPS $3.42–3.44. Consensus: $3.43 EPS on $11.46B.
  - The stock rose about 9% from 180.62 (20 Nov) to 197.21 (25 Nov).
  - Risks: slow large Agentforce deployments, and soft Q4 spending intentions (Oppenheimer).
- **MDB.** It beat consensus in each of the last four quarters (Zacks).
  - Company guide: revenue $756–761M and EPS $1.57–1.61. Consensus: about $1.60 EPS on about $759.6M.
  - Wells Fargo reiterated Buy after a positive customer survey.

**Sources per number:**
- MRVL
  - 140.54 / +7.34%: TradingView quote batch, https://www.gurufocus.com/news/9228927/marvell-technology-inc-mrvl-stock-up-73-but-gf-value-says-overvalued-gf-score-86100 , and https://finance.yahoo.com/quote/MRVL/ (extract: "140.54 +9.61 (7.34%) At close: Nov 27").
  - −28.4% November: TV bars (196.40 on 30 Oct → 140.54) and https://247wallst.com/investing/2026/11/28/marvell-stock-heads-into-tuesdays-earnings-on-pace-for-its-worst-november-since-2000/ ("28.4% in November").
  - Date Tue 1 Dec AMC: https://www.marketbeat.com/earnings/next-week/ and https://www.earningswhispers.com/calweek/20261130
  - ±16% options-implied move: https://www.gurufocus.com/news/9227763/marvell-options-price-in-16-earningsday-stock-swing — **مصدر واحد — لا ينقال**.
- CRM
  - 198.21 / +0.51%: TradingView, https://www.marketbeat.com/instant-alerts/price-salesforce-nyse-crm-share-price-breaks-above-200-day-moving-average-on-analyst-downgrade-2026-11-27/ , and https://www.google.com/finance/quote/CRM:NYSE
  - −13.5% November: TV bars (229.17 on 30 Oct). The 30 Oct close of 229.17 is confirmed by https://blockchain.news/stocks/crm and https://www.marketscreener.com/quote/stock/SALESFORCE-INC-12180/
  - Date Wed 2 Dec AMC: https://www.marketbeat.com/earnings/next-week/ and https://www.stocktitan.net/articles/earnings-calendar-week-of-november-30-2026
  - Guide and consensus: https://www.tradingview.com/news/zacks:d09661551094b:0-salesforce-before-q3-earnings-release-should-you-buy-the-stock-now/ and https://www.marketscreener.com/news/salesforce-set-to-exceed-earnings-estimates-amid-low-bar-agentforce-demand-oppenheimer-says-ce785ed3dd89ff24
- MDB
  - 320.12 / +2.10%: TradingView and https://finance.yahoo.com/quote/MDB/ (also https://aistockwire.com/stock/MDB).
  - −9.3% November: TV bars (352.96 on 30 Oct). The 30 Oct close of 352.96 is confirmed by https://www.quiverquant.com/stock/MDB/historical-prices/ and https://www.marketbeat.com/stocks/NASDAQ/MDB/sustainability/ (blockchain.news shows 348.92, an outlier).
  - Date Tue 1 Dec AMC: https://www.tipranks.com/news/mongodb-stock-mdb-wells-fargo-says-buy-ahead-of-earnings-after-positive-customer-survey and https://www.earningswhispers.com/calweek/20261130
  - Beat in the last four quarters: Zacks via https://finance.yahoo.com/markets/stocks/articles/mongodb-set-report-q3-earnings-161700688.html and https://www.tradingview.com/news/zacks:6c518dd70094b:0-mongodb-set-to-report-q3-earnings-is-the-mdb-stock-a-smart-buy/ — same author (Zacks), so treat as **مصدر واحد — لا ينقال** as a number. On a slide, say «فاق التوقعات بالفصول الأخيرة» without the count.
  - Wells Fargo $475 target: TipRanks only — **مصدر واحد — لا ينقال**.

### Could go DOWN (risky event or bad news)

| # | Ticker | Company | 27 Nov close | 27 Nov % | November % | Risk event (date) | One-liner (Kuwaiti) |
|---|---|---|---|---|---|---|---|
| D1 | **NVDA** | NVIDIA | **150.49** | **+0.80%** | **−26.5%** | SEC accounting report (Reuters, 20 Nov, unconfirmed). Huang appears before House committees **Tue 1 Dec**, general counsel **Wed 2 Dec** | حسب تقرير رويترز، SEC تراجع حساباتها، وما تأكد رسمياً |
| D2 | **NTNX** | Nutanix | **46.50** | **+0.43%** | **−30.8%** | CEO exit, unchanged revenue guide, and BofA downgrade (25 Nov). Overhang continues while a CEO search runs | الرئيس التنفيذي بيطلع، والتوقعات ما تحسنت، والسهم نزل ١٥٪ |
| D3 | **OKTA** | Okta | **207.46** | **+2.82%** | **−0.4%** (YTD more than +100%) | Q3 FY27 earnings, **Tue 1 Dec after close**. The bar is high after a big year | السهم صعد أكثر من الضعف هالسنة، وأي خيبة بالنتايج تضغط عليه |

**Why each one (checkable):**
- **NVDA.** On 20 Nov, Reuters reported (citing two people briefed) that SEC enforcement staff are examining potential accounting issues. **Neither the SEC nor Nvidia has confirmed this.** An inquiry is not a finding.
  - The stock fell 14.01% to 125.53 that day. It then rose about 31% on 23 Nov when Huang was reinstated. It has slipped since: 165.05 → 150.49.
  - This week: Huang appears before three House committees on Tue 1 Dec, and general counsel Tim Teter on Wed 2 Dec. Sources disagree on whether these sessions are public or closed-door.
  - A Senate Banking hearing on Thu 3 Dec rests on a single source (Wikipedia) — **مصدر واحد — لا ينقال**.
  - On-air phrasing must be exactly: «حسب تقرير رويترز، وما تأكد رسمياً».
  - Do not mention the personal allegations about Huang that appear in some coverage.
- **NTNX.** It reported Q1 FY27 on 24 Nov after close. Revenue rose 15% to $772.4M and results beat estimates.
  - But it kept FY27 revenue guidance at $3.18–3.23B, slightly below consensus. CEO Rajiv Ramaswami plans to step down once a successor is named. BofA cut the stock to Hold with a $62 target.
  - The stock fell about 15% on 25 Nov (54.59 → 46.30 on TV bars), its biggest one-day drop in at least a year.
  - No dated catalyst this week. The risk is that the overhang continues.
- **OKTA.** The stock is up well over 100% YTD and joined the S&P 500 on 4 Nov.
  - Consensus: about $0.93 EPS on about $816M revenue (+~10%). Price targets are clustered close to the current price, so upside may be limited unless the beat is big.
  - Options imply a swing of nearly ±19%. Last quarter it rose 28.6% the day after earnings, so this is **two-sided**.

**Sources per number:**
- NVDA
  - 150.49 / +0.80%: TradingView and https://www.stocktitan.net/articles/stock-market-today-live-november-27-2026 (also https://finance.yahoo.com/markets/live/stock-market-today-firday-november-27-dow-sp-500-nasdaq-black-friday-holiday-091152065.html).
  - −26.5% November: TV bars (204.64 on 30 Oct). The 30 Oct close of 204.64 is confirmed by https://www.heygotrade.com/en/news/nvidia-nvda-stock-news-november-2-2026/ and https://www.debelegger.nl/en/stock/NVDA.US
  - −14.01% to 125.53 on 20 Nov: TV bars and https://www.heygotrade.com/en/news/nvidia-nvda-stock-news-november-23-2026/ (Investing.com says "11.5%" intraday and 24/7 Wall St "12%". Use the close figure).
  - Reuters SEC report: https://live.euronext.com/en/financial-news/nvidias-accounting-focus-us-sec-investigation-sources-say and https://finance.yahoo.com/markets/stocks/articles/nvidia-shares-sink-52-week-203654330.html
  - +31% on 23 Nov: https://www.cnbc.com/2026/11/23/nvidia-jensen-huang-ceo.html and TV bars (+31.5%). Al Jazeera and NPR say "more than 33%" at the open.
  - House dates of 1–2 Dec: https://www.axios.com/2026/11/17/nvidia-jensen-huang-congress-testify-dates and https://www.washingtonpost.com/technology/2026/11/17/lawmakers-set-date-nvidia-ceo-testify/
- NTNX
  - 46.50 / +0.43%: TradingView and https://finance.yahoo.com/quote/NTNX/ (MarketBeat says "falls 3.3%", which is an intraday figure. Ignore it).
  - −30.8% November: TV bars (67.21 on 30 Oct). The 30 Oct close is confirmed only by https://www.debelegger.nl/en/stock/NTNX.US — **مصدر واحد للرقم الشهري — لا ينقال**. Use the 25 Nov drop instead.
  - About 15% drop on 25 Nov: https://www.quantisnow.com/articles/nutanix-falls-15-3-as-ceo-search-and-bofa-downgrade-follow-a-beat (−15.3%), https://business-news-today.com/nutanix-shares-plunge-15-despite-15-revenue-growth-but-is-its-ceo-succession-the-bigger-risk/ (−15.2%), and TV bars (−15.2%). On a slide, write «نزل ١٥٪».
  - CEO exit and guidance: https://www.benzinga.com/trading-ideas/movers/26/11/63619853/nutanix-bets-on-enterprise-ai-ceo-to-step-down and https://unusualwhales.com/news/nutanix-stock-falls-ceo-ramaswami-exit-earnings-2026-11-25
  - BofA downgrade to Hold with a $62 target: Kalkine and Quantisnow (both above).
- OKTA
  - 207.46 / +2.82%: TradingView and https://www.google.com/finance/quote/OKTA:NASDAQ (Morningstar shows 207.50 after hours).
  - −0.4% November: TV bars (208.24 on 30 Oct). The 30 Oct close is confirmed by https://www.aaii.com/investingideas/article/552991-why-okta-inc8217s-okta-stock-is-down-533 and https://www.debelegger.nl/en/stock/OKTA.US
  - YTD: TV shows +138%. One preview says "133% YTD" (written before Friday). **The exact % conflicts.** On a slide, say «أكثر من الضعف هالسنة» (both sources agree on that).
  - Date Tue 1 Dec AMC: https://www.tipranks.com/news/who-owns-okta-stock-ahead-of-q3-earnings-on-december-1 and https://www.marketbeat.com/earnings/next-week/
  - About ±19% options move: TipRanks only — **مصدر واحد — لا ينقال**.

---

## 2. Alternates

**UP side**
- **MU (Micron).** Closed 646.95, +7.60% on 27 Nov, leading Friday's memory rally on a tight DRAM supply story. Goldman says "worst may be over".
  - Sources: TradingView and https://www.stocktitan.net/articles/stock-market-today-live-november-27-2026 / https://456xresearch.substack.com/p/micron-rebounds-760-as-dram-tightness
  - Counterpoint: on 27 Nov TrendForce warned that prices could level off in H2-2027 and fall in 2028.
  - No earnings this week (its report is in December, date not verified).
- **SNOW (Snowflake).** Earnings Wed 2 Dec after close. Closed 276.29, +3.20%.
  - Close from TradingView only — needs a second source before use.
- **ZS (Zscaler).** Being acquired by CrowdStrike at 1.135 CRWD shares per ZS share. Closed 239.49, while 1.135 × CRWD 217.20 ≈ 246.5, a spread of about 3%.
  - The ZS price follows CRWD and the deal, not its own news. Not a clean "up" story.
  - Deal terms: SEC 8-K https://www.sec.gov/Archives/edgar/data/0001713683/000119312526471211/d115803dex991.htm and CNBC (above).

**DOWN side**
- **AMBA (Ambarella).** Guided Q4 revenue to $70–75M, about $39.7M below estimates, blaming the memory shortage. Morgan Stanley downgraded to equal-weight with a $42 target. Closed 35.24, −1.23%.
  - Sources: https://247wallst.com/investing/2026/11/25/the-memory-shortage-has-a-new-victim-ambarella-stock-crashes-37/ and https://www.ebc.com/forex/ambarella-stock-plunges-q4-revenue-guidance-miss
  - Close from TV only.
- **CRWD (CrowdStrike).** Dilution worries after the all-stock Zscaler deal: ZS holders would own 15.9% of the combined company. The stock fell about 9% on 23 Nov. Closed 217.20, +3.77%.
  - Sources: CNBC and Benzinga (above).
  - The deal is a long-dated risk, not a this-week event.
- **SNDK (SanDisk).** Extremely volatile: +15.96% to 85.36 on 27 Nov, yet down about 48–50% over the past month.
  - Sources: TradingView and https://cryptobriefing.com/sandisk-surges-memory-stocks-rebound
  - Flag: TV shows YTD +179% at 85.36, which looks inconsistent with the price history (possible corporate action or data issue). Verify before using any SNDK YTD number.

---

## 3. Calendar for the week (ET is EST = UTC−5. Kuwait = UTC+3, i.e. **Kuwait = ET + 8 hours**)

US regular session: 9:30 a.m.–4:00 p.m. ET = **5:30 p.m.–12:00 midnight Kuwait**. "After close" (AMC) results land after midnight Kuwait, in the early hours of the next day.

| Day (ET) | ET | Kuwait | Event | Sources |
|---|---|---|---|---|
| Mon 30 Nov | — | — | No top-tier US data confirmed. (One Substack calendar puts ISM on Monday. **Conflict.** Most sources say Tuesday.) | https://economicweekly.substack.com/p/economic-weekly-november-27-2026 |
| Tue 1 Dec | 10:00 a.m. | 6:00 p.m. Tue | **ISM Manufacturing (Nov).** Consensus about 55.0–55.2 vs 55.5 prior. JOLTS (Oct) also due | https://www.usbank.com/corporate-and-commercial-banking/insights/economy/outlook/weekly.html , https://www.theglobeandmail.com/investing/markets/inside-the-market/article-calendar-what-investors-need-to-know-for-the-week-ahead-168/ |
| Tue 1 Dec | daytime | daytime / evening | **Huang before three House committees** (format disputed: public vs closed-door) | Axios, WaPo (above) |
| Tue 1 Dec | ~4:05 p.m.+ (AMC) | ~00:05 a.m. **Wed 2 Dec** onward | **Earnings: MRVL, OKTA, MDB** (also GTLB and CRDO, both compliant) | MarketBeat, Earnings Whispers (above) |
| Wed 2 Dec | 8:15 a.m. | 4:15 p.m. Wed | **ADP employment (Nov).** Consensus about 80k vs 86k prior | US Bank, Globe and Mail (above) |
| Wed 2 Dec | daytime | daytime / evening | Nvidia general counsel Tim Teter before House committees | Axios, WaPo (above) |
| Wed 2 Dec | AMC | ~00:05 a.m. **Thu 3 Dec** onward | **Earnings: CRM, SNOW** | MarketBeat, StockTitan (above) |
| Thu 3 Dec | — | — | Senate Banking hearing with Huang — **مصدر واحد — لا ينقال** (Admiral Markets said no date had been set as of 18 Nov) | https://en.wikipedia.org/wiki/Jensen_Huang_scandal |
| Fri 4 Dec | 8:30 a.m. | 4:30 p.m. Fri | **Jobs report (Nov).** Consensus about +90k vs +165k in Oct. Unemployment 4.1% expected, 4.1% prior. Last jobs report before the Fed | US Bank, Globe and Mail (above) |
| Tue–Wed 8–9 Dec (following week) | decision 2:00 p.m. Wed | 10:00 p.m. Wed 9 Dec | **FOMC.** Markets price about 95–100% odds of a **25bp hike** (current range 3.75–4.00%) | https://www.fool.com/investing/2026/11/27/latest-interest-rate-forecast-is-in-spells-trouble-historically-expensive-ai-bull-market/ (100%), https://marketspeaker.com/briefs/december-fed-rate-hike-odds-98-percent-cme-fedwatch/ (97.8% on 25 Nov) |

Earnings times: the companies give a call time (typically 4:30–5:00 p.m. ET = 00:30–01:00 Kuwait). StockTitan notes only Salesforce had formally confirmed its date when they wrote. **Check each IR page on Sunday morning before posting.**

## Market backdrop (for the intro slide)
- **Nasdaq +2.31% to 24,129.50** on 27 Nov.
  - Sources: TradingView and https://www.stocktitan.net/articles/stock-market-today-live-november-27-2026 / https://thebostonreport.com/2026/11/28/stocks-black-friday-half-day-close-weekly-gains-november-27-2026
- **+6.68% for the holiday week.**
  - Sources: https://finance.biggo.com/news/94218d89-8592-4b2f-a61c-1e75d032506d and StockTitan.
- **S&P 500 +1.60% to 7,297.49.**
  - Source: https://www.bbntimes.com/financial/s-p-500-rises-1-60-to-7-297-49-on-black-friday-capping-its-best-week-since-april-2025 and StockTitan.
- **About 12.6% below the 6 Oct record close of 27,599.89.**
  - Record from Reuters via https://gvwire.com/2026/11/05/nasdaq-set-to-confirm-correction-as-ai-spending-worries-mount/ and https://www.thestar.com.my/tech/tech-news/2026/11/05/nasdaq-set-for-correction-as-investors-reassess-ai-spending-boom
  - 24,129.50 / 27,599.89 − 1 = −12.57%. This is a derived figure. On a slide, say «تقريباً ١٢٪ تحت القمة».
- **Friday's leaders:** SanDisk +15.96%, Micron +7.60%, AMD +4.56%, Broadcom +3.82%. Nvidia lagged at +0.80%.
  - Sources: TradingView quote batch and StockTitan / cryptobriefing.
- **Not verified:** the brief's "Nvidia ~48% off its October high". TV bars only show a high of 219.99 on 28 Oct. The October record itself was not checked, so do not use 48%.

## 4. Caveats
- **Information, not a recommendation.** "Could go up" and "could go down" describe catalysts, not forecasts. Every earnings pick (MRVL, CRM, MDB, OKTA) is **two-sided**: options price ±16–19% swings in either direction.
- **Macro can swamp single stocks this week.** A strong jobs number on Fri 4 Dec could reinforce the nearly fully priced 8–9 Dec hike. A hot ISM or ADP could hit rate-sensitive tech across the board.
- **Nvidia:** only use «حسب تقرير رويترز، وما تأكد رسمياً». Do not mention or imply wrongdoing, and do not repeat the personal allegations about Huang. The board said its own committee investigation "will proceed to conclusion" (NVIDIA press release).
- **Nutanix and Ambarella have already fallen a lot.** "Could go down" here means overhang and negative news flow. Sharp rebounds are also possible.
- **The Marvell–Lumentum deal size** ("$115B all-stock") appears in one or two secondary sources only. Do not put the figure on a slide. Say «صفقة الاستحواذ على لومينتوم».
- **Compliance status is as of the 2026-11-06 screen.** The weekly refresh could change it. Re-grep on Sunday if `screen-refresh` ran.
- **November % is computed vs the 30 Oct close.** TradingView's own "Perf.1M" is a trailing 1-month window and differs, e.g. MRVL −43.2% (trailing) vs −28.4% (calendar November). Label slides «بنوفمبر».
- **The 27 Nov session closed at 1 p.m. ET.** Some sites show slightly different after-hours prices (OKTA 207.50, MDB 319.98). Use the official closes above.

## Unresolved conflicts
1. Format of Huang's 1 Dec House appearance: public (WaPo) vs closed-door (Engadget, Wikipedia).
2. Senate hearing on 3 Dec: single source.
3. ISM date: Tuesday (most sources) vs Monday (one Substack).
4. OKTA YTD: +138% (TV) vs +133% (earlier preview). Use «أكثر من الضعف».
5. NTNX November %: single-source 30 Oct close, so it is not for air.
6. SNDK YTD figure looks inconsistent.
