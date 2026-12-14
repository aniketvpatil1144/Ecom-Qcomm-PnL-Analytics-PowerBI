# Data dictionary

All data is made-up sample data (`generate_data.py`). Amounts are in Indian rupees. Actuals run from 1 Apr 2025 to 30 Nov 2026.

## Files

| File | Rows |
|---|---:|
| `dim_channel.csv` | 6 |
| `dim_city.csv` | 8 |
| `dim_customer.csv` | 57,695 |
| `dim_date.csv` | 731 |
| `dim_product.csv` | 24 |
| `fact_ad_spend.csv` | 21,104 |
| `fact_d2c_orders.csv` | 187,344 |
| `fact_purchase_orders.csv` | 4,181 |
| `fact_qcomm_inventory.csv` | 38,016 |
| `fact_ratings.csv` | 5,254 |
| `fact_returns.csv` | 139,998 |
| `fact_sales_2025H1.csv` | 161,240 |
| `fact_sales_2025H2.csv` | 165,007 |
| `fact_sales_2026H1.csv` | 223,560 |
| `fact_targets.csv` | 144 |

## dim_date

Calendar 31 Mar 2025 – 31 Mar 2027. FY = Indian financial year (Apr–Mar), e.g. FY27 = Apr 2026 – Mar 2027.

| Column | Type |
|---|---|
| Date | dateTime (key) |
| Year | int64 |
| MonthNo | int64 |
| MonthName | string |
| MonthShort | string |
| MonthYear | string |
| MonthKey | int64 |
| MonthStart | dateTime |
| FY | string |
| FYNo | int64 |
| FYMonthNo | int64 |
| FYQuarter | string |
| WeekStart | dateTime |
| DayName | string |
| DayOfWeekNo | int64 |
| IsWeekend | string |
| IsActual | string |
| Event | string |

## dim_product

24 products in 5 categories.

| Column | Type |
|---|---|
| SKU | string |
| Product | string |
| Category | string |
| SubCategory | string |
| PackSize | string |
| MRP | int64 |
| UnitCOGS | int64 |
| GSTRate | double |
| LaunchDate | dateTime |

## dim_channel

6 sales channels with commission %, logistics cost per unit and channel manager (used for RLS).

| Column | Type |
|---|---|
| ChannelKey | string |
| Channel | string |
| ChannelType | string |
| CommissionPct | double |
| LogisticsPerUnit | int64 |
| ManagerName | string |
| ManagerEmail | string |
| SortOrder | int64 |
| ColorHex | string |

## dim_city

8 cities with region, tier and coordinates.

| Column | Type |
|---|---|
| City | string |
| State | string |
| Region | string |
| Tier | string |
| Latitude | double |
| Longitude | double |

## dim_customer

Brand website customers with acquisition source, cohort month and RFM scores as of 30 Nov 2026.

| Column | Type |
|---|---|
| CustomerID | string |
| City | string |
| AcquisitionSource | string |
| FirstOrderDate | dateTime |
| CohortMonth | dateTime |
| LastOrderDate | dateTime |
| Orders | int64 |
| LifetimeGMV | int64 |
| RecencyDays | int64 |
| R | int64 |
| F | int64 |
| M | int64 |
| RFMSegment | string |

## fact_sales

Daily sales by channel, city and SKU. Amounts in rupees. GMV = what customers paid incl. GST.

| Column | Type |
|---|---|
| Date | dateTime |
| ChannelKey | string |
| City | string |
| SKU | string |
| Units | int64 |
| Orders | int64 |
| GMV | int64 |
| Discount | int64 |
| GST | int64 |
| Commission | int64 |
| Logistics | int64 |
| COGS | int64 |

## fact_d2c_orders

Brand website order lines with customer IDs (for cohorts and RFM).

| Column | Type |
|---|---|
| OrderID | string |
| OrderDate | dateTime |
| CustomerID | string |
| ChannelKey | string |
| City | string |
| SKU | string |
| Units | int64 |
| GMV | int64 |
| Discount | int64 |
| IsFirstOrder | int64 |
| MonthsSinceFirst | int64 |

## fact_ad_spend

Weekly ad spend and platform-attributed sales by channel, SKU and campaign type.

| Column | Type |
|---|---|
| WeekStart | dateTime |
| ChannelKey | string |
| SKU | string |
| CampaignType | string |
| Spend | int64 |
| Impressions | int64 |
| Clicks | int64 |
| AttributedSales | int64 |
| AttributedOrders | int64 |

## fact_qcomm_inventory

Weekly quick-commerce dark-store availability and stock.

| Column | Type |
|---|---|
| WeekStart | dateTime |
| ChannelKey | string |
| City | string |
| SKU | string |
| DarkStoresListed | int64 |
| DarkStoresInStock | int64 |
| StockUnits | int64 |

## fact_returns

Weekly returns by reason. ReturnValue is net of GST.

| Column | Type |
|---|---|
| WeekStart | dateTime |
| ChannelKey | string |
| City | string |
| SKU | string |
| Reason | string |
| ReturnedUnits | int64 |
| ReturnValue | int64 |
| ReverseLogistics | int64 |

## fact_ratings

Weekly ratings on Amazon, Flipkart and the brand website.

| Column | Type |
|---|---|
| WeekStart | dateTime |
| ChannelKey | string |
| SKU | string |
| RatingCount | int64 |
| RatingPoints | int64 |
| LowRatings | int64 |

## fact_targets

Monthly GMV target per channel, plus latest forecast for Dec 2026 - Mar 2027.

| Column | Type |
|---|---|
| MonthStart | dateTime |
| ChannelKey | string |
| TargetGMV | double |
| ForecastGMV | double |

## fact_purchase_orders

Purchase orders to co-manufacturers, by warehouse city.

| Column | Type |
|---|---|
| PO_ID | string |
| SKU | string |
| Supplier | string |
| WarehouseCity | string |
| OrderDate | dateTime |
| ExpectedDate | dateTime |
| ReceivedDate | dateTime |
| QtyOrdered | int64 |
| QtyReceived | int64 |
| UnitCost | int64 |
| Status | string |

## Helper tables

- `_Measures`: holds all 245 measures (see MEASURES.md).
- `P&L Line`: the 8 steps of the MRP-to-CM3 waterfall.
- `Extra Discount`: what-if parameter, 0% to 25%.
- `Metric Selector`: field parameter for switching chart metrics.
- `Time Intelligence`: calculation group (Current, MTD, FYTD, Last Year, YoY %).

## Relationships

All are many-to-one, single direction, from fact to dimension:

- `fact_sales[Date]` → `dim_date[Date]`
- `fact_sales[ChannelKey]` → `dim_channel[ChannelKey]`
- `fact_sales[City]` → `dim_city[City]`
- `fact_sales[SKU]` → `dim_product[SKU]`
- `fact_d2c_orders[OrderDate]` → `dim_date[Date]`
- `fact_d2c_orders[ChannelKey]` → `dim_channel[ChannelKey]`
- `fact_d2c_orders[City]` → `dim_city[City]`
- `fact_d2c_orders[SKU]` → `dim_product[SKU]`
- `fact_d2c_orders[CustomerID]` → `dim_customer[CustomerID]`
- `fact_ad_spend[WeekStart]` → `dim_date[Date]`
- `fact_ad_spend[ChannelKey]` → `dim_channel[ChannelKey]`
- `fact_ad_spend[SKU]` → `dim_product[SKU]`
- `fact_qcomm_inventory[WeekStart]` → `dim_date[Date]`
- `fact_qcomm_inventory[ChannelKey]` → `dim_channel[ChannelKey]`
- `fact_qcomm_inventory[City]` → `dim_city[City]`
- `fact_qcomm_inventory[SKU]` → `dim_product[SKU]`
- `fact_returns[WeekStart]` → `dim_date[Date]`
- `fact_returns[ChannelKey]` → `dim_channel[ChannelKey]`
- `fact_returns[City]` → `dim_city[City]`
- `fact_returns[SKU]` → `dim_product[SKU]`
- `fact_ratings[WeekStart]` → `dim_date[Date]`
- `fact_ratings[ChannelKey]` → `dim_channel[ChannelKey]`
- `fact_ratings[SKU]` → `dim_product[SKU]`
- `fact_targets[MonthStart]` → `dim_date[Date]`
- `fact_targets[ChannelKey]` → `dim_channel[ChannelKey]`
- `fact_purchase_orders[OrderDate]` → `dim_date[Date]`
- `fact_purchase_orders[SKU]` → `dim_product[SKU]`
- `fact_purchase_orders[WarehouseCity]` → `dim_city[City]`
- `fact_purchase_orders[ExpectedDate]` → `dim_date[Date]` (inactive)
