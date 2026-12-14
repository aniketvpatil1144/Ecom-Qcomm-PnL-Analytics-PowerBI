# E-commerce & Quick-Commerce P&L Analytics (Power BI)

An 11-page Power BI report for an Indian health-food brand that sells on **Amazon and Flipkart** (marketplaces), **Blinkit, Zepto and Swiggy Instamart** (quick-commerce) and its **own website** (D2C). It goes beyond "how much did we sell" to **"did we make money, and where are we losing it?"**, from MRP down to contribution margin, for every channel, city and product.

> **Demo project:** all data is made-up sample data generated with `generate_data.py`. No real brand, client or platform data is used.

**Tools:** Power BI Desktop · Power Query (M) · DAX · star-schema data model · calculation groups · field parameters · what-if parameters · row-level security · Python (data generation)

---

## Business questions (FY27 YTD, Apr–Nov 2026)

| # | Question | Answer from the data |
|---|----------|----------------------|
| 1 | How fast are we growing? | GMV is **₹93.6 Cr, up 38% year on year**. Quick-commerce grew from 38% to **48% of GMV** |
| 2 | Are we profitable after all variable costs? | **CM2 16.1%** of net sales (up from 15.0% last year) and **CM3 6.9%** (₹5.6 Cr). Of every ₹100 at MRP, only **₹5** is left after discounts, GST, returns, COGS, fees, logistics and ads |
| 3 | Which channels make or lose money? | **Swiggy Instamart (16.3%) and Blinkit (14.6%)** have the best CM3. **Flipkart loses money after ads (−2.3% CM3)**, and Amazon barely breaks even (+2.2%) because of fees, logistics and ~9% TACoS |
| 4 | How much do stock-outs cost? | Quick-commerce availability is **93.6%**, and stock-outs cost an estimated **₹3.1 Cr** of GMV. **Zepto Hyderabad (84.9%)** and **Instamart Chennai (88.0%)** are below the 90% target |
| 5 | Is ad spend working? | TACoS is **7.8%** overall. Quick-commerce search ads return the most, while the brand website needs **17% TACoS** and has an LTV:CAC of only **1.35x** |
| 6 | Do website customers come back? | **21%** of a month's new customers order again the next month and **13%** after 3 months, so retention is the main lever for D2C profit |
| 7 | Why do customers return products? | The return rate is **2.8%** (Flipkart 5.9%, Amazon 4.5%). Top reasons: **damaged in transit**, **leakage or broken seal** and **near expiry** |
| 8 | Will we hit the FY27 target? | The full-year outlook is **₹150.6 Cr, 97.9% of target**. Blinkit and Zepto will beat target, while **Flipkart (90.7%)** has the biggest gap |
| 9 | Are suppliers reliable? | The fill rate is **94.7%** but on-time delivery only **76%**. **Vitalis Nutrition Labs** (protein powders) is on time only **55%** of the time |

## Dashboard

![Executive overview](images/01-executive-overview.png)

<details>
<summary><b>See all 11 pages</b></summary>

### Channel P&L
P&L by channel (CM1 → CM3), margin after fees vs after ads, calculation-group matrix

![Channel P&L](images/02-channel-pnl.png)

### Product performance
Pareto 80/20, CM2 by category, product scorecard with ABC classes

![Product performance](images/03-product-performance.png)

### Quick-commerce availability
Weekly availability, city × platform heatmap, lost GMV from stock-outs

![Quick-commerce availability](images/04-qcomm-availability.png)

### Marketing
Ad spend vs ROAS, TACoS trend, campaign performance

![Marketing](images/05-marketing.png)

### D2C customers
New vs returning, RFM segments, acquisition source, cohort retention

![D2C customers](images/06-d2c-customers.png)

### Returns & ratings
Return rate by channel, return reasons, rating trend, products to fix

![Returns & ratings](images/07-returns-ratings.png)

### SKU deep dive
Everything about one product

![SKU deep dive](images/08-sku-deep-dive.png)

### Pricing & discounts
What-if extra-discount slider and its CM2 impact, price ladder

![Pricing & discounts](images/09-pricing-discounts.png)

### Forecast vs target
Actual + forecast vs target, full-year outlook gauge, gap by channel

![Forecast vs target](images/10-forecast-vs-target.png)

### Supply chain
Fill rate and on-time delivery by supplier and warehouse, open POs

![Supply chain](images/11-supply-chain.png)

</details>

## Report pages

| Page | What it shows |
|------|---------------|
| 1. Executive overview | Headline insights, KPI cards, GMV by month and channel, MRP-to-profit waterfall, channel scorecard |
| 2. Channel P&L | Full P&L by channel (CM1, CM2, CM3), margin comparison, CM3 trend, calculation-group matrix (MTD, FYTD, LY, YoY %) |
| 3. Product performance | Pareto (80/20) chart, ABC classes, CM2 by category, discount vs margin bubble chart |
| 4. Q-comm availability | Weekly availability by platform, city × platform heatmap, lost GMV from stock-outs, days of cover |
| 5. Marketing | Ad spend, ROAS, TACoS, CTR, CPC by channel, campaign type and category |
| 6. D2C customers | New vs returning, RFM segments, acquisition source, CAC, LTV:CAC, cohort retention matrix |
| 7. Returns & ratings | Return rate by channel and category, return reasons, rating trend, products to fix |
| 8. SKU deep dive | Everything about one product (can be set up as a drill-through page) |
| 9. Pricing & discounts | Discount depth, price index vs MRP, and a **what-if slider** showing the CM2 impact of an extra discount |
| 10. Forecast vs target | Actual + forecast vs monthly target, full-year outlook gauge, gap to target by channel |
| 11. Supply chain | Fill rate, on-time delivery, delays by supplier and warehouse, open purchase orders |

## Data model

Star schema with 5 dimensions and 8 fact tables (about 550k daily sales rows, 100k website orders):

```
                      dim_date (Indian FY, sale events)
                             │
 dim_product ──┬── fact_sales ──────────┬── dim_channel ── (RLS by channel manager)
               ├── fact_returns          │
               ├── fact_ad_spend         ├── dim_city
               ├── fact_qcomm_inventory  │
               ├── fact_ratings          │
               ├── fact_purchase_orders  │
               └── fact_d2c_orders ── dim_customer (RFM, cohorts)
                   fact_targets (month × channel)
```

**Advanced features:**
- **245 DAX measures** in 15 display folders: P&L (CM1–CM3), YoY with a cap at the latest actual date, Pareto/ABC, run-rate outlook, availability and lost sales, ROAS/TACoS, CAC and LTV:CAC, cohort retention
- **Calculation group** `Time Intelligence`: Current, MTD, FYTD, Last Year and YoY % for any measure
- **Field parameter** `Metric Selector`: switch a chart between GMV, net sales, CM2, CM3, units and ad spend
- **What-if parameter** `Extra Discount`, using a price elasticity of 2.2
- **Row-level security:** Channel Manager (by email), Marketplace Team and Quick-commerce Team roles
- **Dynamic titles** that update with the filters
- **App-style layout:** always-open filter panel on the left with synced slicers and a reset-filters button
- **KPI cards** with green ▲ / red ▼ vs last year (colours flip for cost metrics), colour-coded tables and heatmaps

Full lists: [`MEASURES.md`](MEASURES.md) and [`DATA_DICTIONARY.md`](DATA_DICTIONARY.md).

## How the P&L works

| Line | Formula |
|------|---------|
| MRP value | Units × MRP |
| GMV | MRP value − discounts (what the customer paid, incl. GST) |
| Net sales | GMV − GST − returns |
| CM1 | Net sales − COGS |
| CM2 | CM1 − platform fees (commission / payment gateway) − logistics (incl. reverse logistics) |
| CM3 | CM2 − ad spend |

## Open it yourself

**Quickest:** download `Ecom-Qcomm-PnL-Analytics.pbix` and open it in Power BI Desktop (data included).

**From the project files:**

1. Download or clone this repo.
2. Open `Ecom-Qcomm-PnL-Analytics.pbip` in Power BI Desktop.
3. In **Transform data → Edit parameters**, set `DataFolder` to the full path of the `data` folder, ending with `\`.
4. Click **Refresh**. The Midnight theme is built in.

Step-by-step instructions and troubleshooting are in [`BUILD_GUIDE.md`](BUILD_GUIDE.md).

## Files

```
Ecom-Qcomm-PnL-Analytics.pbix               ready-to-open Power BI file
Ecom-Qcomm-PnL-Analytics.pbip               Power BI project (text format, good for Git)
Ecom-Qcomm-PnL-Analytics.Report/            11 report pages
Ecom-Qcomm-PnL-Analytics.SemanticModel/     data model, Power Query, DAX, RLS
data/                                       15 CSV files
theme/Midnight.json                         dark theme
generate_data.py                            rebuilds the sample data
images/                                     screenshots of all 11 pages
```

---

**Aniket Patil** · Senior Data Analyst · [Portfolio](https://aniketvpatil1144.github.io) · [LinkedIn](https://www.linkedin.com/in/aniket-v-patil)
