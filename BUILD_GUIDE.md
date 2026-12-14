# Build guide: E-commerce & Quick-Commerce P&L Analytics

This guide takes you from the folder of files to a finished `.pbix` file, then covers each page and how to fix common problems.

---

## Part 1: Open the project and save it as a .pbix (about 10 minutes)

**1. Check the data folder.** The CSV files must be in:

`C:\Users\AniketPatil\Downloads\Ecom-Qcomm-PnL-Analytics-GitHub\data\`

That's where they were saved, so if you haven't moved the folder there's nothing to change.

**2. Open the project.** Double-click `Ecom-Qcomm-PnL-Analytics.pbip`. If Windows asks, choose Power BI Desktop.

> If Power BI says it can't open a Power BI Project, go to **File → Options and settings → Options → Preview features**, tick **Power BI Project (.pbip) save option**, restart Power BI Desktop and try again.

**3. Load the data.** The tables are empty the first time. Click **Home → Refresh**. It takes about a minute and loads around 900k rows.

> If you moved the folder: **Home → Transform data → Edit parameters**, set `DataFolder` to the new path (keep the `\` at the end), click OK, then **Apply changes**.

**4. Theme.** The Midnight theme is built into the report. If you ever need it again, `theme\Midnight.json` can be imported from **View → Themes → Browse for themes**.

**5. Save as .pbix.** Go to **File → Save as**, choose *Power BI file (.pbix)* and name it `Ecom-Qcomm-PnL-Analytics.pbix`. That's your .pbix.

**6. Quick check.** On **Executive overview**, select **FY27** in the FY slicer. The GMV card should show about **₹93.6 Cr** and GMV YoY % about **+38.4%**.

### Layout

Every page is 1540 × 900. The **left panel** has **page buttons** at the top (the current page is highlighted) and the **filters** below: financial year, channel, category and city, plus a **Reset all filters** button. On the SKU deep dive page the Product filter is at the top right. Filters are synced, so a selection follows you to every page. FY27 is selected when the report opens. In Power BI Desktop, hold **Ctrl** while clicking a button; in the published report a normal click works.

### If the report doesn't open

Rebuild the pages with Part 3: every measure is already in the model. It uses the same data model and measures with a blank report page. Do steps 3–5, then build the pages with Part 3 below. Each page takes about 10–15 minutes, because every measure is already there and you only drag fields onto visuals.

---

## Part 2: Polish (about 20 minutes, do this once)

The pages come with all visuals placed and connected to the right fields. These finishing touches are easier to do by hand.

1. **Number formats on cards.** The `(Cr)` measures already show "₹93.58 Cr". For the other cards, select each one and set **Format → Callout value → Display units** to *Auto* or *None*.
2. **Channel colours.** On the GMV by month chart, set the series colours to match `dim_channel[ColorHex]`: Amazon #4DA3FF, Flipkart #FFB547, Blinkit #3DD68C, Zepto #B48CFF, Swiggy Instamart #FF7AA8, Brand Website #3FD0E0. Do the same on the other charts that show channels.
3. **Conditional formatting.**
   - Q-comm availability heatmap (matrix): **Cell elements → Background colour → Gradient**, with minimum red #FF6B6B at 0.80, middle amber #FFB547 at 0.90 and maximum green #3DD68C at 0.97.
   - Cohort retention matrix: background colour gradient from #17233A (0%) to #4DA3FF (35%).
   - Channel scorecard: **Data bars** on GMV, and font colour rules on CM3 % (below 0 red, above 10% green).
4. **Waterfall.** Turn on **Data labels**. Under **Sentiment colours**, set Increase #4DA3FF, Decrease #FF6B6B and Total #3DD68C. The theme does this too.
5. **Make page 8 a drill-through.** Open **SKU deep dive**. In the Visualizations pane, under **Drill through**, drag `dim_product[Product]` into the box. Then on any other page, right-click a product and choose **Drill through → SKU deep dive**.
6. **Field parameter.** On Executive overview, add a slicer with `Metric Selector[Metric]` and a line chart with `dim_date[MonthYear]` on the X-axis and `Metric Selector[Metric]` on the Y-axis. The slicer now switches the line between GMV, net sales, CM2, CM3, units and ad spend.
7. **What-if slider.** On Pricing & discounts, select the `Extra Discount` slicer, then **Format → Slicer settings → Style → Single value**.
8. **Page navigation (optional).** Insert **Buttons → Navigator → Page navigator** at the top of each page.
9. **Test security.** Go to **Modeling → View as**, tick *Quick-commerce Team*, and every page shows only Blinkit, Zepto and Instamart.

Save again (**Ctrl+S**).

---

## Part 3: Page-by-page reference

Every page has the same header: a title, a `[Title Period]` card and four synced dropdown slicers (`dim_date[FY]`, `dim_channel[Channel]`, `dim_product[Category]`, `dim_city[City]`). Measures are in the `_Measures` table, in folders.

### 1. Executive overview
| Visual | Fields |
|---|---|
| 2 text cards | `[Headline GMV]`, `[Headline Profit]` |
| 6 cards | `[GMV (Cr)]`, `[GMV YoY %]`, `[Net Sales (Cr)]`, `[CM2 %]`, `[CM3 (Cr)]`, `[Q-comm Share %]` |
| Stacked column | X `dim_date[MonthYear]`, Y `[GMV]`, Legend `dim_channel[Channel]` |
| Waterfall | Category `'P&L Line'[Line]`, Y `[P&L Waterfall Value]` |
| Table | `dim_channel[Channel]`, `[GMV]`, `[GMV YoY %]`, `[GMV Share %]`, `[CM2 %]`, `[CM3 %]`, `[TACoS]` |
| Donut | Legend `dim_channel[ChannelType]`, Values `[GMV]` |

### 2. Channel P&L
| Visual | Fields |
|---|---|
| Matrix | Rows `ChannelType` → `Channel`. Values `[Net Sales]`, `[COGS]`, `[CM1 %]`, `[Platform Fees]`, `[Logistics Cost]`, `[CM2 %]`, `[Ad Spend]`, `[CM3]`, `[CM3 %]` |
| Clustered bar | Y-axis `Channel`, X `[CM2 %]`, `[CM3 %]` |
| Stacked column | X `MonthYear`, Y `[CM3]`, Legend `ChannelType` |
| Matrix (calculation group) | Rows `Channel`, Columns `'Time Intelligence'[Period]`, Values `[GMV]` |

### 3. Product performance
| Visual | Fields |
|---|---|
| 5 cards | `[Net Sales (Cr)]`, `[CM2 %]`, `[Units]`, `[Avg Selling Price]`, `[Discount %]` |
| Line and column (Pareto) | X `dim_product[Product]` sorted by `[Net Sales]` descending, Column `[Net Sales]`, Line `[Cumulative Net Sales %]` |
| Bar | `Category` × `[CM2]` |
| Table | `Product`, `Category`, `[Net Sales]`, `[CM2]`, `[CM2 %]`, `[CM2 per Unit]`, `[Discount %]`, `[Product Rank]`, `[ABC Class]` |
| Scatter | Values `Product`, X `[Discount %]`, Y `[CM2 %]`, Size `[Net Sales]` |

### 4. Q-comm availability
| Visual | Fields |
|---|---|
| 5 cards | `[Availability %]`, `[OOS %]`, `[Est. Lost GMV (OOS)]`, `[Days of Cover]`, `[Q-comm GMV]` |
| Line | X `dim_date[WeekStart]`, Y `[Availability %]`, Legend `Channel`. Add a constant line at 0.9 (**Analytics → Constant line**) |
| Matrix (heatmap) | Rows `dim_city[City]`, Columns `Channel`, Values `[Availability %]` |
| Bar | `Product` × `[Availability %]`, sorted ascending |
| Table | `City`, `Product`, `[Availability %]`, `[Est. Lost GMV (OOS)]`, `[Stock Units (Latest)]`, `[Days of Cover]` |

### 5. Marketing
| Visual | Fields |
|---|---|
| 6 cards | `[Ad Spend (Cr)]`, `[ROAS]`, `[TACoS]`, `[CTR]`, `[CPC]`, `[Paid Share %]` |
| Line and column | X `Channel`, Column `[Ad Spend]`, Line `[ROAS]` |
| Line | X `MonthYear`, Y `[TACoS]`, Legend `ChannelType` |
| Table | `fact_ad_spend[CampaignType]`, `Channel`, `[Ad Spend]`, `[Attributed Sales]`, `[ROAS]`, `[ACoS]`, `[CTR]`, `[CPC]` |
| Bar | `Category` × `[ROAS]` |

### 6. D2C customers
| Visual | Fields |
|---|---|
| 6 cards | `[D2C Customers]`, `[New Customers]`, `[Repeat Customer %]`, `[D2C AOV]`, `[CAC]`, `[LTV to CAC]` |
| Stacked column | X `MonthYear`, Y `[New Customers]`, `[Returning Customers]` |
| Donut | `dim_customer[RFMSegment]` × `[Customers (RFM)]` |
| Bar | `dim_customer[AcquisitionSource]` × `[New Customers]` |
| Matrix (cohorts) | Rows `dim_customer[CohortMonth]`, Columns `fact_d2c_orders[MonthsSinceFirst]`, Values `[Cohort Retention %]` |

For the cohort matrix, clear the FY slicer, because cohorts need the full history.

### 7. Returns & ratings
| Visual | Fields |
|---|---|
| 5 cards | `[Return Rate %]`, `[Returned Units]`, `[Returns Value]`, `[Avg Rating]`, `[Low Rating %]` |
| Bar | `Channel` × `[Return Rate %]` |
| Donut | `fact_returns[Reason]` × `[Returned Units]` |
| Line | X `MonthYear`, Y `[Avg Rating]`, Legend `Channel` |
| Matrix | Rows `Category`, Columns `Channel`, Values `[Return Rate %]` |
| Table | `Product`, `[Return Rate %]`, `[Returns Value]`, `[Avg Rating]`, `[Low Rating %]`, `[Ratings Count]` |

### 8. SKU deep dive
A `Product` slicer (single select), FY and City slicers, 7 cards (`[Net Sales (Cr)]`, `[CM2 %]`, `[Units]`, `[Avg Selling Price]`, `[Return Rate %]`, `[Avg Rating]`, `[Availability %]`), a GMV by month line by channel, a CM2 % by channel bar and a channel breakdown table.

### 9. Pricing & discounts
| Visual | Fields |
|---|---|
| What-if slicer | `'Extra Discount'[Extra Discount]` (set to Single value) |
| 5 cards | `[Discount %]`, `[Price Index vs MRP]`, `[CM2]`, `[Simulated CM2]`, `[CM2 Impact of Discount]` |
| Clustered column | `Channel` × `[Discount %]`, `[CM2 %]` |
| Scatter | Values `Product`, X `[Discount %]`, Y `[Units per Day]`, Size `[GMV]` |
| Line | `MonthYear` × `[Discount %]` by `ChannelType` |
| Table | `Product`, `dim_product[MRP]`, `[Avg Selling Price]`, `[Discount %]`, `[Units per Day]`, `[CM2 %]` |

### 10. Forecast vs target (select FY27)
| Visual | Fields |
|---|---|
| 6 cards | `[GMV (Cr)]`, `[GMV vs Target %]`, `[GMV Outlook (Cr)]`, `[Target GMV (Cr)]`, `[Outlook vs Target %]`, `[Daily Run Rate (28d)]` |
| Line and column | X `MonthYear`, Column `[GMV Outlook]`, Line `[Target GMV]` |
| Gauge | Value `[GMV Outlook]`, Target `[Target GMV]` |
| Table | `Channel`, `[GMV]`, `[Target GMV to Date]`, `[GMV vs Target %]`, `[GMV Outlook]`, `[Target GMV]`, `[Outlook vs Target %]`, `[Gap to Target]` |

### 11. Supply chain
| Visual | Fields |
|---|---|
| 6 cards | `[Fill Rate %]`, `[On-time Delivery %]`, `[Avg Delay Days]`, `[Open POs]`, `[Open PO Qty]`, `[PO Value]` |
| 2 bars | `fact_purchase_orders[Supplier]` × `[On-time Delivery %]` and × `[Fill Rate %]` |
| Matrix | Rows `fact_purchase_orders[WarehouseCity]`, Values `[Fill Rate %]`, `[On-time Delivery %]`, `[Open PO Qty]` |
| Clustered column | `MonthYear` × `[PO Qty Ordered]`, `[PO Qty Received]` |
| Table | `PO_ID`, `Supplier`, `WarehouseCity`, `ExpectedDate`, `ReceivedDate`, `QtyOrdered`, `QtyReceived`, `Status` |

---

## Troubleshooting

| Problem | Fix |
|---|---|
| "Couldn't find file …\data\dim_date.csv" when refreshing | `DataFolder` points to the wrong place. **Transform data → Edit parameters**, paste the full path of the `data` folder and end it with `\` |
| Report opens but some visuals show an error or "Can't display" | Select the visual and re-add the fields listed in Part 3. The model and measures are fine |
| The whole report fails to open | Rebuild the pages from Part 3: the model and every measure are already in place |
| Numbers look too big or too small on cards | Set **Display units** on the card, or use the `(Cr)` version of the measure |
| YoY % looks low when FY27 is selected | It's capped at the latest actual date (30 Nov), so it compares Apr–Nov 2026 with Apr–Nov 2025. That's intended |
| Month axis is in the wrong order | `MonthYear` is sorted by `MonthKey`. Check **Column tools → Sort by column** |
| Weekly measures (returns, ads, availability) slightly differ by month | Weekly facts are dated by the Monday the week starts on, so a week belongs to the month its Monday falls in |

## Publishing to GitHub

Commit the whole folder, including the `data` folder (each file is under 25 MB, so GitHub's website upload works). The `.gitignore` already excludes Power BI's local cache files. Add screenshots of each page to an `images/` folder and link them in the README.
