# DAX measures

All measures live in the `_Measures` table, grouped in display folders. Generated from the model.


## Sales

### GMV
Gross merchandise value: what customers paid, incl. GST, after discounts.
```dax
GMV =
SUM ( fact_sales[GMV] )
```

### Units
```dax
Units =
SUM ( fact_sales[Units] )
```

### Orders
Orders containing the SKU (an order with two SKUs counts twice).
```dax
Orders =
SUM ( fact_sales[Orders] )
```

### Discounts
```dax
Discounts =
SUM ( fact_sales[Discount] )
```

### MRP Value
Units x MRP before any discount.
```dax
MRP Value =
[GMV] + [Discounts]
```

### Discount %
```dax
Discount % =
DIVIDE ( [Discounts], [MRP Value] )
```

### AOV
```dax
AOV =
DIVIDE ( [GMV], [Orders] )
```

### Avg Selling Price
```dax
Avg Selling Price =
DIVIDE ( [GMV], [Units] )
```

### GMV Share %
```dax
GMV Share % =
DIVIDE ( [GMV], CALCULATE ( [GMV], ALLSELECTED ( dim_channel ) ) )
```

### GMV (Cr)
```dax
GMV (Cr) =
DIVIDE ( [GMV], 10000000 )
```

### Latest Date
```dax
Latest Date =
CALCULATE ( MAX ( fact_sales[Date] ), ALL ( fact_sales ) )
```

### Q-comm GMV
```dax
Q-comm GMV =
CALCULATE ( [GMV], dim_channel[ChannelType] = "Quick-commerce" )
```

### Q-comm Share %
```dax
Q-comm Share % =
DIVIDE ( [Q-comm GMV], [GMV] )
```


## P&L

### GST
```dax
GST =
SUM ( fact_sales[GST] )
```

### Returns Value
Value of returned units, net of GST.
```dax
Returns Value =
SUM ( fact_returns[ReturnValue] )
```

### Net Sales
GMV minus GST minus returns.
```dax
Net Sales =
[GMV] - [GST] - [Returns Value]
```

### COGS
```dax
COGS =
SUM ( fact_sales[COGS] )
```

### Platform Fees
Marketplace / quick-commerce commission, or payment gateway fee for D2C.
```dax
Platform Fees =
SUM ( fact_sales[Commission] )
```

### Logistics Cost
```dax
Logistics Cost =
SUM ( fact_sales[Logistics] ) + SUM ( fact_returns[ReverseLogistics] )
```

### Ad Spend
```dax
Ad Spend =
SUM ( fact_ad_spend[Spend] )
```

### CM1
Contribution margin 1: net sales minus cost of goods.
```dax
CM1 =
[Net Sales] - [COGS]
```

### CM2
CM1 minus platform fees and logistics.
```dax
CM2 =
[CM1] - [Platform Fees] - [Logistics Cost]
```

### CM3
CM2 minus ad spend: profit before fixed costs.
```dax
CM3 =
[CM2] - [Ad Spend]
```

### CM1 %
```dax
CM1 % =
DIVIDE ( [CM1], [Net Sales] )
```

### CM2 %
```dax
CM2 % =
DIVIDE ( [CM2], [Net Sales] )
```

### CM3 %
```dax
CM3 % =
DIVIDE ( [CM3], [Net Sales] )
```

### CM2 per Unit
```dax
CM2 per Unit =
DIVIDE ( [CM2], [Units] )
```

### Net Sales (Cr)
```dax
Net Sales (Cr) =
DIVIDE ( [Net Sales], 10000000 )
```

### CM2 (Cr)
```dax
CM2 (Cr) =
DIVIDE ( [CM2], 10000000 )
```

### CM3 (Cr)
```dax
CM3 (Cr) =
DIVIDE ( [CM3], 10000000 )
```

### Ad Spend (Cr)
```dax
Ad Spend (Cr) =
DIVIDE ( [Ad Spend], 10000000 )
```

### P&L Waterfall Value
Signed P&L steps for the waterfall: MRP value down to CM3.
```dax
P&L Waterfall Value =
VAR _line = SELECTEDVALUE ( 'P&L Line'[Order] )
RETURN
    SWITCH (
        _line,
        1, [MRP Value],
        2, - [Discounts],
        3, - [GST],
        4, - [Returns Value],
        5, - [COGS],
        6, - [Platform Fees],
        7, - [Logistics Cost],
        8, - [Ad Spend]
    )
```


## Time

### GMV LY
Same period last year, capped at the latest actual date a year ago.
```dax
GMV LY =
VAR _maxActual = CALCULATE ( MAX ( fact_sales[Date] ), ALL ( fact_sales ) )
RETURN
    CALCULATE ( [GMV], SAMEPERIODLASTYEAR ( dim_date[Date] ), dim_date[Date] <= EDATE ( _maxActual, -12 ) )
```

### GMV YoY %
```dax
GMV YoY % =
DIVIDE ( [GMV] - [GMV LY], [GMV LY] )
```

### Net Sales LY
```dax
Net Sales LY =
VAR _maxActual = CALCULATE ( MAX ( fact_sales[Date] ), ALL ( fact_sales ) )
RETURN
    CALCULATE ( [Net Sales], SAMEPERIODLASTYEAR ( dim_date[Date] ), dim_date[Date] <= EDATE ( _maxActual, -12 ) )
```

### Net Sales YoY %
```dax
Net Sales YoY % =
DIVIDE ( [Net Sales] - [Net Sales LY], [Net Sales LY] )
```

### CM2 % LY
```dax
CM2 % LY =
VAR _maxActual = CALCULATE ( MAX ( fact_sales[Date] ), ALL ( fact_sales ) )
RETURN
    CALCULATE ( [CM2 %], SAMEPERIODLASTYEAR ( dim_date[Date] ), dim_date[Date] <= EDATE ( _maxActual, -12 ) )
```

### CM2 % Change (pts)
```dax
CM2 % Change (pts) =
IF ( NOT ISBLANK ( [CM2 % LY] ), [CM2 %] - [CM2 % LY] )
```

### GMV PM
```dax
GMV PM =
CALCULATE ( [GMV], DATEADD ( dim_date[Date], -1, MONTH ) )
```

### GMV MoM %
```dax
GMV MoM % =
DIVIDE ( [GMV] - [GMV PM], [GMV PM] )
```

### GMV FYTD
```dax
GMV FYTD =
TOTALYTD ( [GMV], dim_date[Date], "3/31" )
```

### GMV MTD
```dax
GMV MTD =
TOTALMTD ( [GMV], dim_date[Date] )
```

### Daily Run Rate (28d)
```dax
Daily Run Rate (28d) =
VAR _maxActual = CALCULATE ( MAX ( fact_sales[Date] ), ALL ( fact_sales ) )
RETURN
    DIVIDE ( CALCULATE ( [GMV], DATESINPERIOD ( dim_date[Date], _maxActual, -28, DAY ) ), 28 )
```


## Targets

### Target GMV
```dax
Target GMV =
SUM ( fact_targets[TargetGMV] )
```

### Target GMV to Date
```dax
Target GMV to Date =
VAR _maxActual = CALCULATE ( MAX ( fact_sales[Date] ), ALL ( fact_sales ) )
RETURN
    CALCULATE ( [Target GMV], dim_date[Date] <= _maxActual )
```

### GMV vs Target %
```dax
GMV vs Target % =
DIVIDE ( [GMV], [Target GMV to Date] )
```

### Forecast GMV
```dax
Forecast GMV =
VAR _maxActual = CALCULATE ( MAX ( fact_sales[Date] ), ALL ( fact_sales ) )
RETURN
    CALCULATE ( SUM ( fact_targets[ForecastGMV] ), dim_date[Date] > _maxActual )
```

### GMV Outlook
Actuals to date plus forecast for the remaining months.
```dax
GMV Outlook =
[GMV] + [Forecast GMV]
```

### Outlook vs Target %
```dax
Outlook vs Target % =
DIVIDE ( [GMV Outlook], [Target GMV] )
```

### Gap to Target
```dax
Gap to Target =
[Target GMV] - [GMV Outlook]
```

### GMV Outlook (Cr)
```dax
GMV Outlook (Cr) =
DIVIDE ( [GMV Outlook], 10000000 )
```

### Target GMV (Cr)
```dax
Target GMV (Cr) =
DIVIDE ( [Target GMV], 10000000 )
```


## Q-comm

### Availability %
Share of listed dark stores where the SKU was in stock.
```dax
Availability % =
DIVIDE ( SUM ( fact_qcomm_inventory[DarkStoresInStock] ), SUM ( fact_qcomm_inventory[DarkStoresListed] ) )
```

### OOS %
```dax
OOS % =
IF ( NOT ISBLANK ( [Availability %] ), 1 - [Availability %] )
```

### Availability Target
```dax
Availability Target =
0.9
```

### Est. Lost GMV (OOS)
GMV that would have been sold if every listed dark store had stock.
```dax
Est. Lost GMV (OOS) =
DIVIDE ( [Q-comm GMV] * [OOS %], [Availability %] )
```

### Stock Units (Latest)
```dax
Stock Units (Latest) =
VAR _maxWeek = CALCULATE ( MAX ( fact_qcomm_inventory[WeekStart] ), ALL ( dim_date ) )
RETURN
    CALCULATE ( SUM ( fact_qcomm_inventory[StockUnits] ), dim_date[Date] = _maxWeek )
```

### Q-comm Daily Units (28d)
```dax
Q-comm Daily Units (28d) =
VAR _maxActual = CALCULATE ( MAX ( fact_sales[Date] ), ALL ( fact_sales ) )
RETURN
    DIVIDE ( CALCULATE ( [Units], dim_channel[ChannelType] = "Quick-commerce", DATESINPERIOD ( dim_date[Date], _maxActual, -28, DAY ) ), 28 )
```

### Days of Cover
```dax
Days of Cover =
DIVIDE ( [Stock Units (Latest)], [Q-comm Daily Units (28d)] )
```


## Marketing

### Attributed Sales
```dax
Attributed Sales =
SUM ( fact_ad_spend[AttributedSales] )
```

### ROAS
Attributed sales per rupee of ad spend.
```dax
ROAS =
DIVIDE ( [Attributed Sales], [Ad Spend] )
```

### ACoS
```dax
ACoS =
DIVIDE ( [Ad Spend], [Attributed Sales] )
```

### TACoS
Total advertising cost of sale: ad spend / all GMV.
```dax
TACoS =
DIVIDE ( [Ad Spend], [GMV] )
```

### Impressions
```dax
Impressions =
SUM ( fact_ad_spend[Impressions] )
```

### Clicks
```dax
Clicks =
SUM ( fact_ad_spend[Clicks] )
```

### CTR
```dax
CTR =
DIVIDE ( [Clicks], [Impressions] )
```

### CPC
```dax
CPC =
DIVIDE ( [Ad Spend], [Clicks] )
```

### Paid Share %
```dax
Paid Share % =
DIVIDE ( [Attributed Sales], [GMV] )
```

### Organic GMV
```dax
Organic GMV =
[GMV] - [Attributed Sales]
```


## D2C Customers

### D2C Customers
```dax
D2C Customers =
DISTINCTCOUNT ( fact_d2c_orders[CustomerID] )
```

### New Customers
```dax
New Customers =
CALCULATE ( DISTINCTCOUNT ( fact_d2c_orders[CustomerID] ), fact_d2c_orders[IsFirstOrder] = 1 )
```

### Returning Customers
```dax
Returning Customers =
[D2C Customers] - [New Customers]
```

### Repeat Customer %
```dax
Repeat Customer % =
DIVIDE ( [Returning Customers], [D2C Customers] )
```

### D2C Orders
```dax
D2C Orders =
DISTINCTCOUNT ( fact_d2c_orders[OrderID] )
```

### D2C GMV
```dax
D2C GMV =
SUM ( fact_d2c_orders[GMV] )
```

### D2C AOV
```dax
D2C AOV =
DIVIDE ( [D2C GMV], [D2C Orders] )
```

### Orders per Customer
```dax
Orders per Customer =
DIVIDE ( [D2C Orders], [D2C Customers] )
```

### CAC
Brand website ad spend per new customer.
```dax
CAC =
DIVIDE ( CALCULATE ( [Ad Spend], dim_channel[ChannelKey] = "D2C" ), [New Customers] )
```

### Avg Customer LTV (GMV)
```dax
Avg Customer LTV (GMV) =
AVERAGE ( dim_customer[LifetimeGMV] )
```

### LTV to CAC
Lifetime contribution (LTV x D2C CM2 %) per rupee of acquisition cost.
```dax
LTV to CAC =
DIVIDE ( [Avg Customer LTV (GMV)] * CALCULATE ( [CM2 %], dim_channel[ChannelKey] = "D2C" ), [CAC] )
```

### Customers (RFM)
```dax
Customers (RFM) =
COUNTROWS ( dim_customer )
```

### Cohort Size
```dax
Cohort Size =
COUNTROWS ( dim_customer )
```

### Cohort Retention %
Use with dim_customer[CohortMonth] on rows and fact_d2c_orders[MonthsSinceFirst] on columns.
```dax
Cohort Retention % =
DIVIDE ( [D2C Customers], [Cohort Size] )
```


## Returns & Ratings

### Returned Units
```dax
Returned Units =
SUM ( fact_returns[ReturnedUnits] )
```

### Return Rate %
```dax
Return Rate % =
DIVIDE ( [Returned Units], [Units] )
```

### Avg Rating
```dax
Avg Rating =
DIVIDE ( SUM ( fact_ratings[RatingPoints] ), SUM ( fact_ratings[RatingCount] ) )
```

### Ratings Count
```dax
Ratings Count =
SUM ( fact_ratings[RatingCount] )
```

### Low Rating %
Share of 1 and 2 star ratings.
```dax
Low Rating % =
DIVIDE ( SUM ( fact_ratings[LowRatings] ), SUM ( fact_ratings[RatingCount] ) )
```


## Products

### Product Rank
```dax
Product Rank =
IF ( NOT ISBLANK ( [Net Sales] ), RANKX ( ALLSELECTED ( dim_product[Product] ), [Net Sales] ) )
```

### Cumulative Net Sales %
```dax
Cumulative Net Sales % =
VAR _cur = [Net Sales]
VAR _tbl = ADDCOLUMNS ( ALLSELECTED ( dim_product[Product] ), "@ns", [Net Sales] )
VAR _run = SUMX ( FILTER ( _tbl, [@ns] >= _cur ), [@ns] )
RETURN
    IF ( NOT ISBLANK ( _cur ), DIVIDE ( _run, SUMX ( _tbl, [@ns] ) ) )
```

### ABC Class
A = SKUs making the first 70% of net sales, B = next 20%, C = last 10%.
```dax
ABC Class =
VAR _c = [Cumulative Net Sales %]
RETURN
    IF ( ISBLANK ( _c ), BLANK (), IF ( _c <= 0.7, "A", IF ( _c <= 0.9, "B", "C" ) ) )
```


## Pricing

### Price Index vs MRP
```dax
Price Index vs MRP =
DIVIDE ( [Avg Selling Price], DIVIDE ( [MRP Value], [Units] ) )
```

### Units per Day
```dax
Units per Day =
DIVIDE ( [Units], DISTINCTCOUNT ( fact_sales[Date] ) )
```

### Extra Discount Value
```dax
Extra Discount Value =
SELECTEDVALUE ( 'Extra Discount'[Extra Discount], 0 )
```

### Simulated CM2
CM2 if an extra discount is given, assuming 2.2% more units per 1% discount.
```dax
Simulated CM2 =
VAR _d = [Extra Discount Value]
VAR _k = 1 + 2.2 * _d
VAR _simGMV = [GMV] * ( 1 - _d ) * _k
VAR _simNet = DIVIDE ( [Net Sales], [GMV] ) * _simGMV
VAR _simFees = DIVIDE ( [Platform Fees], [GMV] ) * _simGMV
RETURN
    _simNet - [COGS] * _k - _simFees - [Logistics Cost] * _k
```

### CM2 Impact of Discount
```dax
CM2 Impact of Discount =
[Simulated CM2] - [CM2]
```


## Supply Chain

### PO Qty Ordered
```dax
PO Qty Ordered =
SUM ( fact_purchase_orders[QtyOrdered] )
```

### PO Qty Received
```dax
PO Qty Received =
SUM ( fact_purchase_orders[QtyReceived] )
```

### Fill Rate %
```dax
Fill Rate % =
VAR _rec = FILTER ( fact_purchase_orders, fact_purchase_orders[Status] = "Received" )
RETURN
    DIVIDE ( SUMX ( _rec, fact_purchase_orders[QtyReceived] ), SUMX ( _rec, fact_purchase_orders[QtyOrdered] ) )
```

### On-time Delivery %
```dax
On-time Delivery % =
VAR _rec = FILTER ( fact_purchase_orders, fact_purchase_orders[Status] = "Received" )
RETURN
    DIVIDE ( COUNTROWS ( FILTER ( _rec, fact_purchase_orders[ReceivedDate] <= fact_purchase_orders[ExpectedDate] ) ), COUNTROWS ( _rec ) )
```

### Avg Delay Days
```dax
Avg Delay Days =
AVERAGEX ( FILTER ( fact_purchase_orders, fact_purchase_orders[Status] = "Received" ), MAX ( 0, INT ( fact_purchase_orders[ReceivedDate] - fact_purchase_orders[ExpectedDate] ) ) )
```

### Open POs
```dax
Open POs =
CALCULATE ( COUNTROWS ( fact_purchase_orders ), fact_purchase_orders[Status] = "Open" )
```

### Open PO Qty
```dax
Open PO Qty =
CALCULATE ( [PO Qty Ordered], fact_purchase_orders[Status] = "Open" )
```

### PO Value
```dax
PO Value =
SUMX ( fact_purchase_orders, fact_purchase_orders[QtyOrdered] * fact_purchase_orders[UnitCost] )
```

### PO Count
```dax
PO Count =
COUNTROWS ( fact_purchase_orders )
```


## Titles

### Title Period
```dax
Title Period =
"Data to " & FORMAT ( [Latest Date], "d mmm yyyy" ) & "  |  " &
    IF ( ISFILTERED ( dim_date[FY] ), CONCATENATEX ( VALUES ( dim_date[FY] ), dim_date[FY], ", " ), "All periods" ) & "  |  " &
    IF ( ISFILTERED ( dim_channel[Channel] ), CONCATENATEX ( VALUES ( dim_channel[Channel] ), dim_channel[Channel], ", " ), "All channels" )
```

### Headline GMV
```dax
Headline GMV =
"GMV ₹" & FORMAT ( [GMV] / 10000000, "#,0.0" ) & " Cr, " & FORMAT ( [GMV YoY %], "+0.0%;-0.0%" ) & " vs last year; quick-commerce is " & FORMAT ( [Q-comm Share %], "0%" ) & " of GMV"
```

### Headline Profit
```dax
Headline Profit =
"CM3 ₹" & FORMAT ( [CM3] / 10000000, "#,0.0" ) & " Cr (" & FORMAT ( [CM3 %], "0.0%" ) & " of net sales). Of every ₹100 at MRP, ₹" & FORMAT ( DIVIDE ( [CM3], [MRP Value] ) * 100, "0" ) & " is left after all variable costs"
```


## Crore

### COGS (Cr)
```dax
COGS (Cr) =
DIVIDE ( [COGS], 10000000 )
```

### Platform Fees (Cr)
```dax
Platform Fees (Cr) =
DIVIDE ( [Platform Fees], 10000000 )
```

### Logistics Cost (Cr)
```dax
Logistics Cost (Cr) =
DIVIDE ( [Logistics Cost], 10000000 )
```

### CM1 (Cr)
```dax
CM1 (Cr) =
DIVIDE ( [CM1], 10000000 )
```

### Returns Value (Cr)
```dax
Returns Value (Cr) =
DIVIDE ( [Returns Value], 10000000 )
```

### Attributed Sales (Cr)
```dax
Attributed Sales (Cr) =
DIVIDE ( [Attributed Sales], 10000000 )
```

### Target GMV to Date (Cr)
```dax
Target GMV to Date (Cr) =
DIVIDE ( [Target GMV to Date], 10000000 )
```

### Gap to Target (Cr)
```dax
Gap to Target (Cr) =
DIVIDE ( [Gap to Target], 10000000 )
```

### Est. Lost GMV (OOS) (Cr)
```dax
Est. Lost GMV (OOS) (Cr) =
DIVIDE ( [Est. Lost GMV (OOS)], 10000000 )
```

### D2C GMV (Cr)
```dax
D2C GMV (Cr) =
DIVIDE ( [D2C GMV], 10000000 )
```

### PO Value (Cr)
```dax
PO Value (Cr) =
DIVIDE ( [PO Value], 10000000 )
```

### Q-comm GMV (Cr)
```dax
Q-comm GMV (Cr) =
DIVIDE ( [Q-comm GMV], 10000000 )
```

### Simulated CM2 (Cr)
```dax
Simulated CM2 (Cr) =
DIVIDE ( [Simulated CM2], 10000000 )
```

### CM2 Impact of Discount (Cr)
```dax
CM2 Impact of Discount (Cr) =
DIVIDE ( [CM2 Impact of Discount], 10000000 )
```

### P&L Waterfall (Cr)
```dax
P&L Waterfall (Cr) =
DIVIDE ( [P&L Waterfall Value], 10000000 )
```


## KPI vs LY

### GMV PY
```dax
GMV PY =
VAR _maxActual = CALCULATE ( MAX ( fact_sales[Date] ), ALL ( fact_sales ) )
RETURN
    CALCULATE ( [GMV], SAMEPERIODLASTYEAR ( dim_date[Date] ), dim_date[Date] <= EDATE ( _maxActual, -12 ) )
```

### GMV vs LY
```dax
GMV vs LY =
VAR _cur = [GMV]
VAR _py = [GMV PY]
VAR _d = DIVIDE ( _cur - _py, _py )
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "No prior year", IF ( _d >= 0, "▲ ", "▼ " ) & FORMAT ( ABS ( _d ), "0.0%" ) & " vs LY" )
```

### GMV vs LY Color
```dax
GMV vs LY Color =
VAR _cur = [GMV]
VAR _py = [GMV PY]
VAR _d = DIVIDE ( _cur - _py, _py )
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "#9AA8BD", IF ( _d * 1 >= 0, "#3DD68C", "#FF6B6B" ) )
```

### Net Sales PY
```dax
Net Sales PY =
VAR _maxActual = CALCULATE ( MAX ( fact_sales[Date] ), ALL ( fact_sales ) )
RETURN
    CALCULATE ( [Net Sales], SAMEPERIODLASTYEAR ( dim_date[Date] ), dim_date[Date] <= EDATE ( _maxActual, -12 ) )
```

### Net Sales vs LY
```dax
Net Sales vs LY =
VAR _cur = [Net Sales]
VAR _py = [Net Sales PY]
VAR _d = DIVIDE ( _cur - _py, _py )
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "No prior year", IF ( _d >= 0, "▲ ", "▼ " ) & FORMAT ( ABS ( _d ), "0.0%" ) & " vs LY" )
```

### Net Sales vs LY Color
```dax
Net Sales vs LY Color =
VAR _cur = [Net Sales]
VAR _py = [Net Sales PY]
VAR _d = DIVIDE ( _cur - _py, _py )
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "#9AA8BD", IF ( _d * 1 >= 0, "#3DD68C", "#FF6B6B" ) )
```

### CM2 PY
```dax
CM2 PY =
VAR _maxActual = CALCULATE ( MAX ( fact_sales[Date] ), ALL ( fact_sales ) )
RETURN
    CALCULATE ( [CM2], SAMEPERIODLASTYEAR ( dim_date[Date] ), dim_date[Date] <= EDATE ( _maxActual, -12 ) )
```

### CM2 vs LY
```dax
CM2 vs LY =
VAR _cur = [CM2]
VAR _py = [CM2 PY]
VAR _d = DIVIDE ( _cur - _py, _py )
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "No prior year", IF ( _d >= 0, "▲ ", "▼ " ) & FORMAT ( ABS ( _d ), "0.0%" ) & " vs LY" )
```

### CM2 vs LY Color
```dax
CM2 vs LY Color =
VAR _cur = [CM2]
VAR _py = [CM2 PY]
VAR _d = DIVIDE ( _cur - _py, _py )
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "#9AA8BD", IF ( _d * 1 >= 0, "#3DD68C", "#FF6B6B" ) )
```

### CM3 PY
```dax
CM3 PY =
VAR _maxActual = CALCULATE ( MAX ( fact_sales[Date] ), ALL ( fact_sales ) )
RETURN
    CALCULATE ( [CM3], SAMEPERIODLASTYEAR ( dim_date[Date] ), dim_date[Date] <= EDATE ( _maxActual, -12 ) )
```

### CM3 vs LY
```dax
CM3 vs LY =
VAR _cur = [CM3]
VAR _py = [CM3 PY]
VAR _d = DIVIDE ( _cur - _py, _py )
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "No prior year", IF ( _d >= 0, "▲ ", "▼ " ) & FORMAT ( ABS ( _d ), "0.0%" ) & " vs LY" )
```

### CM3 vs LY Color
```dax
CM3 vs LY Color =
VAR _cur = [CM3]
VAR _py = [CM3 PY]
VAR _d = DIVIDE ( _cur - _py, _py )
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "#9AA8BD", IF ( _d * 1 >= 0, "#3DD68C", "#FF6B6B" ) )
```

### CM2 % PY
```dax
CM2 % PY =
VAR _maxActual = CALCULATE ( MAX ( fact_sales[Date] ), ALL ( fact_sales ) )
RETURN
    CALCULATE ( [CM2 %], SAMEPERIODLASTYEAR ( dim_date[Date] ), dim_date[Date] <= EDATE ( _maxActual, -12 ) )
```

### CM2 % vs LY
```dax
CM2 % vs LY =
VAR _cur = [CM2 %]
VAR _py = [CM2 % PY]
VAR _d = _cur - _py
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "No prior year", IF ( _d >= 0, "▲ ", "▼ " ) & FORMAT ( ABS ( _d ) * 100, "0.0" ) & " pts vs LY" )
```

### CM2 % vs LY Color
```dax
CM2 % vs LY Color =
VAR _cur = [CM2 %]
VAR _py = [CM2 % PY]
VAR _d = _cur - _py
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "#9AA8BD", IF ( _d * 1 >= 0, "#3DD68C", "#FF6B6B" ) )
```

### Q-comm Share % PY
```dax
Q-comm Share % PY =
VAR _maxActual = CALCULATE ( MAX ( fact_sales[Date] ), ALL ( fact_sales ) )
RETURN
    CALCULATE ( [Q-comm Share %], SAMEPERIODLASTYEAR ( dim_date[Date] ), dim_date[Date] <= EDATE ( _maxActual, -12 ) )
```

### Q-comm Share % vs LY
```dax
Q-comm Share % vs LY =
VAR _cur = [Q-comm Share %]
VAR _py = [Q-comm Share % PY]
VAR _d = _cur - _py
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "No prior year", IF ( _d >= 0, "▲ ", "▼ " ) & FORMAT ( ABS ( _d ) * 100, "0.0" ) & " pts vs LY" )
```

### Q-comm Share % vs LY Color
```dax
Q-comm Share % vs LY Color =
VAR _cur = [Q-comm Share %]
VAR _py = [Q-comm Share % PY]
VAR _d = _cur - _py
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "#9AA8BD", IF ( _d * 1 >= 0, "#3DD68C", "#FF6B6B" ) )
```

### TACoS PY
```dax
TACoS PY =
VAR _maxActual = CALCULATE ( MAX ( fact_sales[Date] ), ALL ( fact_sales ) )
RETURN
    CALCULATE ( [TACoS], SAMEPERIODLASTYEAR ( dim_date[Date] ), dim_date[Date] <= EDATE ( _maxActual, -12 ) )
```

### TACoS vs LY
```dax
TACoS vs LY =
VAR _cur = [TACoS]
VAR _py = [TACoS PY]
VAR _d = _cur - _py
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "No prior year", IF ( _d >= 0, "▲ ", "▼ " ) & FORMAT ( ABS ( _d ) * 100, "0.0" ) & " pts vs LY" )
```

### TACoS vs LY Color
```dax
TACoS vs LY Color =
VAR _cur = [TACoS]
VAR _py = [TACoS PY]
VAR _d = _cur - _py
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "#9AA8BD", IF ( _d * -1 >= 0, "#3DD68C", "#FF6B6B" ) )
```

### Units PY
```dax
Units PY =
VAR _maxActual = CALCULATE ( MAX ( fact_sales[Date] ), ALL ( fact_sales ) )
RETURN
    CALCULATE ( [Units], SAMEPERIODLASTYEAR ( dim_date[Date] ), dim_date[Date] <= EDATE ( _maxActual, -12 ) )
```

### Units vs LY
```dax
Units vs LY =
VAR _cur = [Units]
VAR _py = [Units PY]
VAR _d = DIVIDE ( _cur - _py, _py )
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "No prior year", IF ( _d >= 0, "▲ ", "▼ " ) & FORMAT ( ABS ( _d ), "0.0%" ) & " vs LY" )
```

### Units vs LY Color
```dax
Units vs LY Color =
VAR _cur = [Units]
VAR _py = [Units PY]
VAR _d = DIVIDE ( _cur - _py, _py )
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "#9AA8BD", IF ( _d * 1 >= 0, "#3DD68C", "#FF6B6B" ) )
```

### Avg Selling Price PY
```dax
Avg Selling Price PY =
VAR _maxActual = CALCULATE ( MAX ( fact_sales[Date] ), ALL ( fact_sales ) )
RETURN
    CALCULATE ( [Avg Selling Price], SAMEPERIODLASTYEAR ( dim_date[Date] ), dim_date[Date] <= EDATE ( _maxActual, -12 ) )
```

### Avg Selling Price vs LY
```dax
Avg Selling Price vs LY =
VAR _cur = [Avg Selling Price]
VAR _py = [Avg Selling Price PY]
VAR _d = DIVIDE ( _cur - _py, _py )
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "No prior year", IF ( _d >= 0, "▲ ", "▼ " ) & FORMAT ( ABS ( _d ), "0.0%" ) & " vs LY" )
```

### Avg Selling Price vs LY Color
```dax
Avg Selling Price vs LY Color =
VAR _cur = [Avg Selling Price]
VAR _py = [Avg Selling Price PY]
VAR _d = DIVIDE ( _cur - _py, _py )
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "#9AA8BD", IF ( _d * 1 >= 0, "#3DD68C", "#FF6B6B" ) )
```

### Discount % PY
```dax
Discount % PY =
VAR _maxActual = CALCULATE ( MAX ( fact_sales[Date] ), ALL ( fact_sales ) )
RETURN
    CALCULATE ( [Discount %], SAMEPERIODLASTYEAR ( dim_date[Date] ), dim_date[Date] <= EDATE ( _maxActual, -12 ) )
```

### Discount % vs LY
```dax
Discount % vs LY =
VAR _cur = [Discount %]
VAR _py = [Discount % PY]
VAR _d = _cur - _py
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "No prior year", IF ( _d >= 0, "▲ ", "▼ " ) & FORMAT ( ABS ( _d ) * 100, "0.0" ) & " pts vs LY" )
```

### Discount % vs LY Color
```dax
Discount % vs LY Color =
VAR _cur = [Discount %]
VAR _py = [Discount % PY]
VAR _d = _cur - _py
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "#9AA8BD", IF ( _d * -1 >= 0, "#3DD68C", "#FF6B6B" ) )
```

### Availability % PY
```dax
Availability % PY =
VAR _maxActual = CALCULATE ( MAX ( fact_sales[Date] ), ALL ( fact_sales ) )
RETURN
    CALCULATE ( [Availability %], SAMEPERIODLASTYEAR ( dim_date[Date] ), dim_date[Date] <= EDATE ( _maxActual, -12 ) )
```

### Availability % vs LY
```dax
Availability % vs LY =
VAR _cur = [Availability %]
VAR _py = [Availability % PY]
VAR _d = _cur - _py
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "No prior year", IF ( _d >= 0, "▲ ", "▼ " ) & FORMAT ( ABS ( _d ) * 100, "0.0" ) & " pts vs LY" )
```

### Availability % vs LY Color
```dax
Availability % vs LY Color =
VAR _cur = [Availability %]
VAR _py = [Availability % PY]
VAR _d = _cur - _py
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "#9AA8BD", IF ( _d * 1 >= 0, "#3DD68C", "#FF6B6B" ) )
```

### OOS % PY
```dax
OOS % PY =
VAR _maxActual = CALCULATE ( MAX ( fact_sales[Date] ), ALL ( fact_sales ) )
RETURN
    CALCULATE ( [OOS %], SAMEPERIODLASTYEAR ( dim_date[Date] ), dim_date[Date] <= EDATE ( _maxActual, -12 ) )
```

### OOS % vs LY
```dax
OOS % vs LY =
VAR _cur = [OOS %]
VAR _py = [OOS % PY]
VAR _d = _cur - _py
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "No prior year", IF ( _d >= 0, "▲ ", "▼ " ) & FORMAT ( ABS ( _d ) * 100, "0.0" ) & " pts vs LY" )
```

### OOS % vs LY Color
```dax
OOS % vs LY Color =
VAR _cur = [OOS %]
VAR _py = [OOS % PY]
VAR _d = _cur - _py
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "#9AA8BD", IF ( _d * -1 >= 0, "#3DD68C", "#FF6B6B" ) )
```

### Est. Lost GMV (OOS) PY
```dax
Est. Lost GMV (OOS) PY =
VAR _maxActual = CALCULATE ( MAX ( fact_sales[Date] ), ALL ( fact_sales ) )
RETURN
    CALCULATE ( [Est. Lost GMV (OOS)], SAMEPERIODLASTYEAR ( dim_date[Date] ), dim_date[Date] <= EDATE ( _maxActual, -12 ) )
```

### Est. Lost GMV (OOS) vs LY
```dax
Est. Lost GMV (OOS) vs LY =
VAR _cur = [Est. Lost GMV (OOS)]
VAR _py = [Est. Lost GMV (OOS) PY]
VAR _d = DIVIDE ( _cur - _py, _py )
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "No prior year", IF ( _d >= 0, "▲ ", "▼ " ) & FORMAT ( ABS ( _d ), "0.0%" ) & " vs LY" )
```

### Est. Lost GMV (OOS) vs LY Color
```dax
Est. Lost GMV (OOS) vs LY Color =
VAR _cur = [Est. Lost GMV (OOS)]
VAR _py = [Est. Lost GMV (OOS) PY]
VAR _d = DIVIDE ( _cur - _py, _py )
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "#9AA8BD", IF ( _d * -1 >= 0, "#3DD68C", "#FF6B6B" ) )
```

### Days of Cover PY
```dax
Days of Cover PY =
VAR _maxActual = CALCULATE ( MAX ( fact_sales[Date] ), ALL ( fact_sales ) )
RETURN
    CALCULATE ( [Days of Cover], SAMEPERIODLASTYEAR ( dim_date[Date] ), dim_date[Date] <= EDATE ( _maxActual, -12 ) )
```

### Days of Cover vs LY
```dax
Days of Cover vs LY =
VAR _cur = [Days of Cover]
VAR _py = [Days of Cover PY]
VAR _d = _cur - _py
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "No prior year", IF ( _d >= 0, "▲ ", "▼ " ) & FORMAT ( ABS ( _d ), "0.0" ) & " vs LY" )
```

### Days of Cover vs LY Color
```dax
Days of Cover vs LY Color =
VAR _cur = [Days of Cover]
VAR _py = [Days of Cover PY]
VAR _d = _cur - _py
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "#9AA8BD", "#9AA8BD" )
```

### Q-comm GMV PY
```dax
Q-comm GMV PY =
VAR _maxActual = CALCULATE ( MAX ( fact_sales[Date] ), ALL ( fact_sales ) )
RETURN
    CALCULATE ( [Q-comm GMV], SAMEPERIODLASTYEAR ( dim_date[Date] ), dim_date[Date] <= EDATE ( _maxActual, -12 ) )
```

### Q-comm GMV vs LY
```dax
Q-comm GMV vs LY =
VAR _cur = [Q-comm GMV]
VAR _py = [Q-comm GMV PY]
VAR _d = DIVIDE ( _cur - _py, _py )
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "No prior year", IF ( _d >= 0, "▲ ", "▼ " ) & FORMAT ( ABS ( _d ), "0.0%" ) & " vs LY" )
```

### Q-comm GMV vs LY Color
```dax
Q-comm GMV vs LY Color =
VAR _cur = [Q-comm GMV]
VAR _py = [Q-comm GMV PY]
VAR _d = DIVIDE ( _cur - _py, _py )
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "#9AA8BD", IF ( _d * 1 >= 0, "#3DD68C", "#FF6B6B" ) )
```

### Ad Spend PY
```dax
Ad Spend PY =
VAR _maxActual = CALCULATE ( MAX ( fact_sales[Date] ), ALL ( fact_sales ) )
RETURN
    CALCULATE ( [Ad Spend], SAMEPERIODLASTYEAR ( dim_date[Date] ), dim_date[Date] <= EDATE ( _maxActual, -12 ) )
```

### Ad Spend vs LY
```dax
Ad Spend vs LY =
VAR _cur = [Ad Spend]
VAR _py = [Ad Spend PY]
VAR _d = DIVIDE ( _cur - _py, _py )
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "No prior year", IF ( _d >= 0, "▲ ", "▼ " ) & FORMAT ( ABS ( _d ), "0.0%" ) & " vs LY" )
```

### Ad Spend vs LY Color
```dax
Ad Spend vs LY Color =
VAR _cur = [Ad Spend]
VAR _py = [Ad Spend PY]
VAR _d = DIVIDE ( _cur - _py, _py )
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "#9AA8BD", "#9AA8BD" )
```

### ROAS PY
```dax
ROAS PY =
VAR _maxActual = CALCULATE ( MAX ( fact_sales[Date] ), ALL ( fact_sales ) )
RETURN
    CALCULATE ( [ROAS], SAMEPERIODLASTYEAR ( dim_date[Date] ), dim_date[Date] <= EDATE ( _maxActual, -12 ) )
```

### ROAS vs LY
```dax
ROAS vs LY =
VAR _cur = [ROAS]
VAR _py = [ROAS PY]
VAR _d = _cur - _py
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "No prior year", IF ( _d >= 0, "▲ ", "▼ " ) & FORMAT ( ABS ( _d ), "0.00x" ) & " vs LY" )
```

### ROAS vs LY Color
```dax
ROAS vs LY Color =
VAR _cur = [ROAS]
VAR _py = [ROAS PY]
VAR _d = _cur - _py
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "#9AA8BD", IF ( _d * 1 >= 0, "#3DD68C", "#FF6B6B" ) )
```

### CTR PY
```dax
CTR PY =
VAR _maxActual = CALCULATE ( MAX ( fact_sales[Date] ), ALL ( fact_sales ) )
RETURN
    CALCULATE ( [CTR], SAMEPERIODLASTYEAR ( dim_date[Date] ), dim_date[Date] <= EDATE ( _maxActual, -12 ) )
```

### CTR vs LY
```dax
CTR vs LY =
VAR _cur = [CTR]
VAR _py = [CTR PY]
VAR _d = _cur - _py
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "No prior year", IF ( _d >= 0, "▲ ", "▼ " ) & FORMAT ( ABS ( _d ) * 100, "0.0" ) & " pts vs LY" )
```

### CTR vs LY Color
```dax
CTR vs LY Color =
VAR _cur = [CTR]
VAR _py = [CTR PY]
VAR _d = _cur - _py
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "#9AA8BD", IF ( _d * 1 >= 0, "#3DD68C", "#FF6B6B" ) )
```

### CPC PY
```dax
CPC PY =
VAR _maxActual = CALCULATE ( MAX ( fact_sales[Date] ), ALL ( fact_sales ) )
RETURN
    CALCULATE ( [CPC], SAMEPERIODLASTYEAR ( dim_date[Date] ), dim_date[Date] <= EDATE ( _maxActual, -12 ) )
```

### CPC vs LY
```dax
CPC vs LY =
VAR _cur = [CPC]
VAR _py = [CPC PY]
VAR _d = DIVIDE ( _cur - _py, _py )
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "No prior year", IF ( _d >= 0, "▲ ", "▼ " ) & FORMAT ( ABS ( _d ), "0.0%" ) & " vs LY" )
```

### CPC vs LY Color
```dax
CPC vs LY Color =
VAR _cur = [CPC]
VAR _py = [CPC PY]
VAR _d = DIVIDE ( _cur - _py, _py )
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "#9AA8BD", IF ( _d * -1 >= 0, "#3DD68C", "#FF6B6B" ) )
```

### Paid Share % PY
```dax
Paid Share % PY =
VAR _maxActual = CALCULATE ( MAX ( fact_sales[Date] ), ALL ( fact_sales ) )
RETURN
    CALCULATE ( [Paid Share %], SAMEPERIODLASTYEAR ( dim_date[Date] ), dim_date[Date] <= EDATE ( _maxActual, -12 ) )
```

### Paid Share % vs LY
```dax
Paid Share % vs LY =
VAR _cur = [Paid Share %]
VAR _py = [Paid Share % PY]
VAR _d = _cur - _py
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "No prior year", IF ( _d >= 0, "▲ ", "▼ " ) & FORMAT ( ABS ( _d ) * 100, "0.0" ) & " pts vs LY" )
```

### Paid Share % vs LY Color
```dax
Paid Share % vs LY Color =
VAR _cur = [Paid Share %]
VAR _py = [Paid Share % PY]
VAR _d = _cur - _py
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "#9AA8BD", "#9AA8BD" )
```

### D2C Customers PY
```dax
D2C Customers PY =
VAR _maxActual = CALCULATE ( MAX ( fact_sales[Date] ), ALL ( fact_sales ) )
RETURN
    CALCULATE ( [D2C Customers], SAMEPERIODLASTYEAR ( dim_date[Date] ), dim_date[Date] <= EDATE ( _maxActual, -12 ) )
```

### D2C Customers vs LY
```dax
D2C Customers vs LY =
VAR _cur = [D2C Customers]
VAR _py = [D2C Customers PY]
VAR _d = DIVIDE ( _cur - _py, _py )
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "No prior year", IF ( _d >= 0, "▲ ", "▼ " ) & FORMAT ( ABS ( _d ), "0.0%" ) & " vs LY" )
```

### D2C Customers vs LY Color
```dax
D2C Customers vs LY Color =
VAR _cur = [D2C Customers]
VAR _py = [D2C Customers PY]
VAR _d = DIVIDE ( _cur - _py, _py )
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "#9AA8BD", IF ( _d * 1 >= 0, "#3DD68C", "#FF6B6B" ) )
```

### New Customers PY
```dax
New Customers PY =
VAR _maxActual = CALCULATE ( MAX ( fact_sales[Date] ), ALL ( fact_sales ) )
RETURN
    CALCULATE ( [New Customers], SAMEPERIODLASTYEAR ( dim_date[Date] ), dim_date[Date] <= EDATE ( _maxActual, -12 ) )
```

### New Customers vs LY
```dax
New Customers vs LY =
VAR _cur = [New Customers]
VAR _py = [New Customers PY]
VAR _d = DIVIDE ( _cur - _py, _py )
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "No prior year", IF ( _d >= 0, "▲ ", "▼ " ) & FORMAT ( ABS ( _d ), "0.0%" ) & " vs LY" )
```

### New Customers vs LY Color
```dax
New Customers vs LY Color =
VAR _cur = [New Customers]
VAR _py = [New Customers PY]
VAR _d = DIVIDE ( _cur - _py, _py )
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "#9AA8BD", IF ( _d * 1 >= 0, "#3DD68C", "#FF6B6B" ) )
```

### Repeat Customer % PY
```dax
Repeat Customer % PY =
VAR _maxActual = CALCULATE ( MAX ( fact_sales[Date] ), ALL ( fact_sales ) )
RETURN
    CALCULATE ( [Repeat Customer %], SAMEPERIODLASTYEAR ( dim_date[Date] ), dim_date[Date] <= EDATE ( _maxActual, -12 ) )
```

### Repeat Customer % vs LY
```dax
Repeat Customer % vs LY =
VAR _cur = [Repeat Customer %]
VAR _py = [Repeat Customer % PY]
VAR _d = _cur - _py
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "No prior year", IF ( _d >= 0, "▲ ", "▼ " ) & FORMAT ( ABS ( _d ) * 100, "0.0" ) & " pts vs LY" )
```

### Repeat Customer % vs LY Color
```dax
Repeat Customer % vs LY Color =
VAR _cur = [Repeat Customer %]
VAR _py = [Repeat Customer % PY]
VAR _d = _cur - _py
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "#9AA8BD", IF ( _d * 1 >= 0, "#3DD68C", "#FF6B6B" ) )
```

### D2C AOV PY
```dax
D2C AOV PY =
VAR _maxActual = CALCULATE ( MAX ( fact_sales[Date] ), ALL ( fact_sales ) )
RETURN
    CALCULATE ( [D2C AOV], SAMEPERIODLASTYEAR ( dim_date[Date] ), dim_date[Date] <= EDATE ( _maxActual, -12 ) )
```

### D2C AOV vs LY
```dax
D2C AOV vs LY =
VAR _cur = [D2C AOV]
VAR _py = [D2C AOV PY]
VAR _d = DIVIDE ( _cur - _py, _py )
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "No prior year", IF ( _d >= 0, "▲ ", "▼ " ) & FORMAT ( ABS ( _d ), "0.0%" ) & " vs LY" )
```

### D2C AOV vs LY Color
```dax
D2C AOV vs LY Color =
VAR _cur = [D2C AOV]
VAR _py = [D2C AOV PY]
VAR _d = DIVIDE ( _cur - _py, _py )
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "#9AA8BD", IF ( _d * 1 >= 0, "#3DD68C", "#FF6B6B" ) )
```

### CAC PY
```dax
CAC PY =
VAR _maxActual = CALCULATE ( MAX ( fact_sales[Date] ), ALL ( fact_sales ) )
RETURN
    CALCULATE ( [CAC], SAMEPERIODLASTYEAR ( dim_date[Date] ), dim_date[Date] <= EDATE ( _maxActual, -12 ) )
```

### CAC vs LY
```dax
CAC vs LY =
VAR _cur = [CAC]
VAR _py = [CAC PY]
VAR _d = DIVIDE ( _cur - _py, _py )
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "No prior year", IF ( _d >= 0, "▲ ", "▼ " ) & FORMAT ( ABS ( _d ), "0.0%" ) & " vs LY" )
```

### CAC vs LY Color
```dax
CAC vs LY Color =
VAR _cur = [CAC]
VAR _py = [CAC PY]
VAR _d = DIVIDE ( _cur - _py, _py )
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "#9AA8BD", IF ( _d * -1 >= 0, "#3DD68C", "#FF6B6B" ) )
```

### Return Rate % PY
```dax
Return Rate % PY =
VAR _maxActual = CALCULATE ( MAX ( fact_sales[Date] ), ALL ( fact_sales ) )
RETURN
    CALCULATE ( [Return Rate %], SAMEPERIODLASTYEAR ( dim_date[Date] ), dim_date[Date] <= EDATE ( _maxActual, -12 ) )
```

### Return Rate % vs LY
```dax
Return Rate % vs LY =
VAR _cur = [Return Rate %]
VAR _py = [Return Rate % PY]
VAR _d = _cur - _py
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "No prior year", IF ( _d >= 0, "▲ ", "▼ " ) & FORMAT ( ABS ( _d ) * 100, "0.0" ) & " pts vs LY" )
```

### Return Rate % vs LY Color
```dax
Return Rate % vs LY Color =
VAR _cur = [Return Rate %]
VAR _py = [Return Rate % PY]
VAR _d = _cur - _py
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "#9AA8BD", IF ( _d * -1 >= 0, "#3DD68C", "#FF6B6B" ) )
```

### Returned Units PY
```dax
Returned Units PY =
VAR _maxActual = CALCULATE ( MAX ( fact_sales[Date] ), ALL ( fact_sales ) )
RETURN
    CALCULATE ( [Returned Units], SAMEPERIODLASTYEAR ( dim_date[Date] ), dim_date[Date] <= EDATE ( _maxActual, -12 ) )
```

### Returned Units vs LY
```dax
Returned Units vs LY =
VAR _cur = [Returned Units]
VAR _py = [Returned Units PY]
VAR _d = DIVIDE ( _cur - _py, _py )
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "No prior year", IF ( _d >= 0, "▲ ", "▼ " ) & FORMAT ( ABS ( _d ), "0.0%" ) & " vs LY" )
```

### Returned Units vs LY Color
```dax
Returned Units vs LY Color =
VAR _cur = [Returned Units]
VAR _py = [Returned Units PY]
VAR _d = DIVIDE ( _cur - _py, _py )
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "#9AA8BD", IF ( _d * -1 >= 0, "#3DD68C", "#FF6B6B" ) )
```

### Returns Value PY
```dax
Returns Value PY =
VAR _maxActual = CALCULATE ( MAX ( fact_sales[Date] ), ALL ( fact_sales ) )
RETURN
    CALCULATE ( [Returns Value], SAMEPERIODLASTYEAR ( dim_date[Date] ), dim_date[Date] <= EDATE ( _maxActual, -12 ) )
```

### Returns Value vs LY
```dax
Returns Value vs LY =
VAR _cur = [Returns Value]
VAR _py = [Returns Value PY]
VAR _d = DIVIDE ( _cur - _py, _py )
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "No prior year", IF ( _d >= 0, "▲ ", "▼ " ) & FORMAT ( ABS ( _d ), "0.0%" ) & " vs LY" )
```

### Returns Value vs LY Color
```dax
Returns Value vs LY Color =
VAR _cur = [Returns Value]
VAR _py = [Returns Value PY]
VAR _d = DIVIDE ( _cur - _py, _py )
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "#9AA8BD", IF ( _d * -1 >= 0, "#3DD68C", "#FF6B6B" ) )
```

### Avg Rating PY
```dax
Avg Rating PY =
VAR _maxActual = CALCULATE ( MAX ( fact_sales[Date] ), ALL ( fact_sales ) )
RETURN
    CALCULATE ( [Avg Rating], SAMEPERIODLASTYEAR ( dim_date[Date] ), dim_date[Date] <= EDATE ( _maxActual, -12 ) )
```

### Avg Rating vs LY
```dax
Avg Rating vs LY =
VAR _cur = [Avg Rating]
VAR _py = [Avg Rating PY]
VAR _d = _cur - _py
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "No prior year", IF ( _d >= 0, "▲ ", "▼ " ) & FORMAT ( ABS ( _d ), "0.00" ) & " vs LY" )
```

### Avg Rating vs LY Color
```dax
Avg Rating vs LY Color =
VAR _cur = [Avg Rating]
VAR _py = [Avg Rating PY]
VAR _d = _cur - _py
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "#9AA8BD", IF ( _d * 1 >= 0, "#3DD68C", "#FF6B6B" ) )
```

### Low Rating % PY
```dax
Low Rating % PY =
VAR _maxActual = CALCULATE ( MAX ( fact_sales[Date] ), ALL ( fact_sales ) )
RETURN
    CALCULATE ( [Low Rating %], SAMEPERIODLASTYEAR ( dim_date[Date] ), dim_date[Date] <= EDATE ( _maxActual, -12 ) )
```

### Low Rating % vs LY
```dax
Low Rating % vs LY =
VAR _cur = [Low Rating %]
VAR _py = [Low Rating % PY]
VAR _d = _cur - _py
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "No prior year", IF ( _d >= 0, "▲ ", "▼ " ) & FORMAT ( ABS ( _d ) * 100, "0.0" ) & " pts vs LY" )
```

### Low Rating % vs LY Color
```dax
Low Rating % vs LY Color =
VAR _cur = [Low Rating %]
VAR _py = [Low Rating % PY]
VAR _d = _cur - _py
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "#9AA8BD", IF ( _d * -1 >= 0, "#3DD68C", "#FF6B6B" ) )
```

### Price Index vs MRP PY
```dax
Price Index vs MRP PY =
VAR _maxActual = CALCULATE ( MAX ( fact_sales[Date] ), ALL ( fact_sales ) )
RETURN
    CALCULATE ( [Price Index vs MRP], SAMEPERIODLASTYEAR ( dim_date[Date] ), dim_date[Date] <= EDATE ( _maxActual, -12 ) )
```

### Price Index vs MRP vs LY
```dax
Price Index vs MRP vs LY =
VAR _cur = [Price Index vs MRP]
VAR _py = [Price Index vs MRP PY]
VAR _d = _cur - _py
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "No prior year", IF ( _d >= 0, "▲ ", "▼ " ) & FORMAT ( ABS ( _d ) * 100, "0.0" ) & " pts vs LY" )
```

### Price Index vs MRP vs LY Color
```dax
Price Index vs MRP vs LY Color =
VAR _cur = [Price Index vs MRP]
VAR _py = [Price Index vs MRP PY]
VAR _d = _cur - _py
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "#9AA8BD", IF ( _d * 1 >= 0, "#3DD68C", "#FF6B6B" ) )
```

### Fill Rate % PY
```dax
Fill Rate % PY =
VAR _maxActual = CALCULATE ( MAX ( fact_sales[Date] ), ALL ( fact_sales ) )
RETURN
    CALCULATE ( [Fill Rate %], SAMEPERIODLASTYEAR ( dim_date[Date] ), dim_date[Date] <= EDATE ( _maxActual, -12 ) )
```

### Fill Rate % vs LY
```dax
Fill Rate % vs LY =
VAR _cur = [Fill Rate %]
VAR _py = [Fill Rate % PY]
VAR _d = _cur - _py
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "No prior year", IF ( _d >= 0, "▲ ", "▼ " ) & FORMAT ( ABS ( _d ) * 100, "0.0" ) & " pts vs LY" )
```

### Fill Rate % vs LY Color
```dax
Fill Rate % vs LY Color =
VAR _cur = [Fill Rate %]
VAR _py = [Fill Rate % PY]
VAR _d = _cur - _py
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "#9AA8BD", IF ( _d * 1 >= 0, "#3DD68C", "#FF6B6B" ) )
```

### On-time Delivery % PY
```dax
On-time Delivery % PY =
VAR _maxActual = CALCULATE ( MAX ( fact_sales[Date] ), ALL ( fact_sales ) )
RETURN
    CALCULATE ( [On-time Delivery %], SAMEPERIODLASTYEAR ( dim_date[Date] ), dim_date[Date] <= EDATE ( _maxActual, -12 ) )
```

### On-time Delivery % vs LY
```dax
On-time Delivery % vs LY =
VAR _cur = [On-time Delivery %]
VAR _py = [On-time Delivery % PY]
VAR _d = _cur - _py
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "No prior year", IF ( _d >= 0, "▲ ", "▼ " ) & FORMAT ( ABS ( _d ) * 100, "0.0" ) & " pts vs LY" )
```

### On-time Delivery % vs LY Color
```dax
On-time Delivery % vs LY Color =
VAR _cur = [On-time Delivery %]
VAR _py = [On-time Delivery % PY]
VAR _d = _cur - _py
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "#9AA8BD", IF ( _d * 1 >= 0, "#3DD68C", "#FF6B6B" ) )
```

### Avg Delay Days PY
```dax
Avg Delay Days PY =
VAR _maxActual = CALCULATE ( MAX ( fact_sales[Date] ), ALL ( fact_sales ) )
RETURN
    CALCULATE ( [Avg Delay Days], SAMEPERIODLASTYEAR ( dim_date[Date] ), dim_date[Date] <= EDATE ( _maxActual, -12 ) )
```

### Avg Delay Days vs LY
```dax
Avg Delay Days vs LY =
VAR _cur = [Avg Delay Days]
VAR _py = [Avg Delay Days PY]
VAR _d = _cur - _py
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "No prior year", IF ( _d >= 0, "▲ ", "▼ " ) & FORMAT ( ABS ( _d ), "0.0" ) & " vs LY" )
```

### Avg Delay Days vs LY Color
```dax
Avg Delay Days vs LY Color =
VAR _cur = [Avg Delay Days]
VAR _py = [Avg Delay Days PY]
VAR _d = _cur - _py
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "#9AA8BD", IF ( _d * -1 >= 0, "#3DD68C", "#FF6B6B" ) )
```

### PO Value PY
```dax
PO Value PY =
VAR _maxActual = CALCULATE ( MAX ( fact_sales[Date] ), ALL ( fact_sales ) )
RETURN
    CALCULATE ( [PO Value], SAMEPERIODLASTYEAR ( dim_date[Date] ), dim_date[Date] <= EDATE ( _maxActual, -12 ) )
```

### PO Value vs LY
```dax
PO Value vs LY =
VAR _cur = [PO Value]
VAR _py = [PO Value PY]
VAR _d = DIVIDE ( _cur - _py, _py )
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "No prior year", IF ( _d >= 0, "▲ ", "▼ " ) & FORMAT ( ABS ( _d ), "0.0%" ) & " vs LY" )
```

### PO Value vs LY Color
```dax
PO Value vs LY Color =
VAR _cur = [PO Value]
VAR _py = [PO Value PY]
VAR _d = DIVIDE ( _cur - _py, _py )
RETURN
    IF ( ISBLANK ( _cur ) || ISBLANK ( _py ), "#9AA8BD", "#9AA8BD" )
```

### GMV vs Target Label
```dax
GMV vs Target Label =
VAR _r = [GMV vs Target %]
RETURN
    IF ( ISBLANK ( _r ), "", IF ( _r >= 1, "▲ ", "▼ " ) & FORMAT ( ABS ( _r - 1 ), "0.0%" ) & IF ( _r >= 1, " above target", " below target" ) )
```

### GMV vs Target Color
```dax
GMV vs Target Color =
VAR _r = [GMV vs Target %]
RETURN
    IF ( ISBLANK ( _r ), "#9AA8BD", IF ( _r >= 1, "#3DD68C", "#FF6B6B" ) )
```

### Outlook vs Target Label
```dax
Outlook vs Target Label =
VAR _r = [Outlook vs Target %]
RETURN
    IF ( ISBLANK ( _r ), "", IF ( _r >= 1, "▲ ", "▼ " ) & FORMAT ( ABS ( _r - 1 ), "0.0%" ) & IF ( _r >= 1, " above target", " below target" ) )
```

### Outlook vs Target Color
```dax
Outlook vs Target Color =
VAR _r = [Outlook vs Target %]
RETURN
    IF ( ISBLANK ( _r ), "#9AA8BD", IF ( _r >= 1, "#3DD68C", "#FF6B6B" ) )
```

### CM2 Impact Color
```dax
CM2 Impact Color =
IF ( [CM2 Impact of Discount] >= 0, "#3DD68C", "#FF6B6B" )
```

### Simulated CM2 Label
```dax
Simulated CM2 Label =
"With " & FORMAT ( [Extra Discount Value], "0%" ) & " extra discount"
```

### Run Rate Label
```dax
Run Rate Label =
"Average GMV per day, last 28 days"
```

### Open PO Label
```dax
Open PO Label =
"Awaiting delivery"
```


## Formatting

### Availability Cell Color
```dax
Availability Cell Color =
VAR _v = [Availability %]
RETURN
    IF ( ISBLANK ( _v ), BLANK (), IF ( _v < 0.88, "#5C2430", IF ( _v < 0.92, "#5A4A1F", "#1E4D3A" ) ) )
```

### Return Rate Cell Color
```dax
Return Rate Cell Color =
VAR _v = [Return Rate %]
RETURN
    IF ( ISBLANK ( _v ), BLANK (), IF ( _v >= 0.05, "#5C2430", IF ( _v >= 0.02, "#5A4A1F", "#1E4D3A" ) ) )
```

### Retention Cell Color
```dax
Retention Cell Color =
VAR _v = [Cohort Retention %]
RETURN
    IF ( ISBLANK ( _v ), BLANK (), IF ( _v >= 0.3, "#2F6FB8", IF ( _v >= 0.2, "#28599A", IF ( _v >= 0.1, "#21446F", "#1C3352" ) ) ) )
```

### CM3 % Font Color
```dax
CM3 % Font Color =
VAR _v = [CM3 %]
RETURN
    IF ( ISBLANK ( _v ), BLANK (), IF ( _v < 0, "#FF6B6B", IF ( _v < 0.05, "#FFB547", "#3DD68C" ) ) )
```

### CM2 % Font Color
```dax
CM2 % Font Color =
VAR _v = [CM2 %]
RETURN
    IF ( ISBLANK ( _v ), BLANK (), IF ( _v < 0.1, "#FF6B6B", IF ( _v < 0.18, "#FFB547", "#3DD68C" ) ) )
```

### YoY Font Color
```dax
YoY Font Color =
VAR _v = [GMV YoY %]
RETURN
    IF ( ISBLANK ( _v ), BLANK (), IF ( _v >= 0, "#3DD68C", "#FF6B6B" ) )
```

### Return Rate Font Color
```dax
Return Rate Font Color =
VAR _v = [Return Rate %]
RETURN
    IF ( ISBLANK ( _v ), BLANK (), IF ( _v >= 0.05, "#FF6B6B", IF ( _v >= 0.02, "#FFB547", "#3DD68C" ) ) )
```

### Target Font Color
```dax
Target Font Color =
VAR _v = [Outlook vs Target %]
RETURN
    IF ( ISBLANK ( _v ), BLANK (), IF ( _v >= 1, "#3DD68C", IF ( _v >= 0.95, "#FFB547", "#FF6B6B" ) ) )
```

### Supplier Font Color
```dax
Supplier Font Color =
VAR _v = [On-time Delivery %]
RETURN
    IF ( ISBLANK ( _v ), BLANK (), IF ( _v >= 0.85, "#3DD68C", IF ( _v >= 0.7, "#FFB547", "#FF6B6B" ) ) )
```


## Calculation group: Time Intelligence

### Current
```dax
SELECTEDMEASURE ()
```

### MTD
```dax
CALCULATE ( SELECTEDMEASURE (), DATESMTD ( dim_date[Date] ) )
```

### FYTD
```dax
CALCULATE ( SELECTEDMEASURE (), DATESYTD ( dim_date[Date], "3/31" ) )
```

### Last Year
```dax
CALCULATE ( SELECTEDMEASURE (), SAMEPERIODLASTYEAR ( dim_date[Date] ) )
```

### YoY %
```dax
VAR _cur = SELECTEDMEASURE ()
VAR _ly = CALCULATE ( SELECTEDMEASURE (), SAMEPERIODLASTYEAR ( dim_date[Date] ) )
RETURN
    DIVIDE ( _cur - _ly, _ly )
```

## Row-level security

- **Channel Manager**: `dim_channel[ManagerEmail] = USERPRINCIPALNAME ()` on `dim_channel`
- **Marketplace Team**: `dim_channel[ChannelType] = "Marketplace"` on `dim_channel`
- **Quick-commerce Team**: `dim_channel[ChannelType] = "Quick-commerce"` on `dim_channel`
