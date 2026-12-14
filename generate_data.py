"""
Sample data for "E-commerce & Quick-Commerce P&L Analytics" (Power BI project).

All data is made up. It imitates an Indian FMCG health-food brand selling on
Amazon and Flipkart (marketplaces), Blinkit, Zepto and Swiggy Instamart
(quick-commerce) and its own website (D2C), 1 Apr 2025 - 30 Nov 2026.

Run:  python generate_data.py      (writes CSV files to ./data)
"""
from pathlib import Path

import numpy as np
import pandas as pd

rng = np.random.default_rng(2026)
OUT = Path(__file__).parent / "data"
OUT.mkdir(exist_ok=True)

S0, S1 = pd.Timestamp("2025-04-01"), pd.Timestamp("2026-11-30")      # actuals
D0, D1 = pd.Timestamp("2025-03-31"), pd.Timestamp("2027-03-31")      # date table
days = pd.date_range(S0, S1, freq="D")
ND = len(days)
t_years = (days - S0).days.values / 365.25

# ---------------------------------------------------------------- dimensions
products = pd.DataFrame([
    # sku, product, category, subcategory, pack, mrp, cogs%, gst, popularity
    ("SKU01", "Protein Bar Choco Fudge (6)", "Snacks", "Protein bars", "6 x 60 g", 349, .38, .18, 1.00),
    ("SKU02", "Protein Bar Peanut Crunch (6)", "Snacks", "Protein bars", "6 x 60 g", 349, .38, .18, .75),
    ("SKU03", "Trail Mix Berry Blast", "Snacks", "Nuts & seeds", "200 g", 249, .45, .12, .70),
    ("SKU04", "Roasted Makhana Peri-Peri", "Snacks", "Healthy namkeen", "90 g", 149, .36, .12, .95),
    ("SKU05", "Baked Ragi Chips", "Snacks", "Healthy namkeen", "90 g", 99, .40, .12, .80),
    ("SKU06", "Dark Chocolate 70%", "Snacks", "Chocolate", "100 g", 175, .42, .18, .60),
    ("SKU07", "Cold Coffee Can (4)", "Beverages", "Ready to drink", "4 x 200 ml", 240, .44, .18, .65),
    ("SKU08", "Tender Coconut Water", "Beverages", "Ready to drink", "1 L", 120, .52, .12, .85),
    ("SKU09", "Electrolyte Drink (6)", "Beverages", "Hydration", "6 x 250 ml", 299, .41, .12, .45),
    ("SKU10", "Green Tea Classic", "Beverages", "Tea", "50 bags", 275, .33, .05, .40),
    ("SKU11", "Kombucha Ginger Lemon (4)", "Beverages", "Ready to drink", "4 x 250 ml", 360, .47, .12, .20),
    ("SKU12", "Rolled Oats", "Breakfast", "Oats", "1 kg", 199, .48, .05, .90),
    ("SKU13", "Granola Berry Nut", "Breakfast", "Granola & muesli", "450 g", 379, .42, .12, .45),
    ("SKU14", "Muesli No Added Sugar", "Breakfast", "Granola & muesli", "750 g", 425, .43, .12, .25),
    ("SKU15", "Instant Poha Cups (6)", "Breakfast", "Ready to eat", "6 x 80 g", 270, .46, .12, .35),
    ("SKU16", "Peanut Butter Crunchy", "Spreads", "Nut butters", "1 kg", 449, .44, .12, .70),
    ("SKU17", "Peanut Butter Creamy", "Spreads", "Nut butters", "500 g", 299, .45, .12, .55),
    ("SKU18", "Almond Butter Unsweetened", "Spreads", "Nut butters", "200 g", 399, .50, .12, .18),
    ("SKU19", "Raw Forest Honey", "Spreads", "Honey", "500 g", 329, .40, .05, .40),
    ("SKU20", "Whey Protein Chocolate", "Health & Nutrition", "Protein powder", "1 kg", 2199, .46, .18, .22),
    ("SKU21", "Plant Protein Vanilla", "Health & Nutrition", "Protein powder", "500 g", 1299, .45, .18, .10),
    ("SKU22", "Multivitamin Gummies", "Health & Nutrition", "Supplements", "30 gummies", 599, .30, .18, .20),
    ("SKU23", "Apple Cider Vinegar", "Health & Nutrition", "Wellness", "500 ml", 399, .34, .12, .30),
    ("SKU24", "Chia Seeds", "Health & Nutrition", "Seeds", "250 g", 199, .37, .05, .45),
], columns=["SKU", "Product", "Category", "SubCategory", "PackSize", "MRP", "cogs_pct", "GSTRate", "pop"])
products["UnitCOGS"] = (products.MRP * products.cogs_pct).round(0).astype(int)
products["LaunchDate"] = "2023-06-01"
products.loc[products.SKU.isin(["SKU11", "SKU21", "SKU22"]), "LaunchDate"] = "2025-01-15"
NS = len(products)
cat_of = products.Category.values

channels = pd.DataFrame([
    ("AMZ", "Amazon", "Marketplace", .12, 22, "Rohan Mehta", "rohan.mehta@brand.example", 1, "#4DA3FF"),
    ("FLK", "Flipkart", "Marketplace", .13, 25, "Rohan Mehta", "rohan.mehta@brand.example", 2, "#FFB547"),
    ("BLK", "Blinkit", "Quick-commerce", .21, 7, "Sneha Iyer", "sneha.iyer@brand.example", 3, "#3DD68C"),
    ("ZPT", "Zepto", "Quick-commerce", .23, 8, "Sneha Iyer", "sneha.iyer@brand.example", 4, "#B48CFF"),
    ("SWG", "Swiggy Instamart", "Quick-commerce", .20, 7, "Sneha Iyer", "sneha.iyer@brand.example", 5, "#FF7AA8"),
    ("D2C", "Brand Website", "D2C", .022, 35, "Kabir Shah", "kabir.shah@brand.example", 6, "#3FD0E0"),
], columns=["ChannelKey", "Channel", "ChannelType", "CommissionPct", "LogisticsPerUnit",
            "ManagerName", "ManagerEmail", "SortOrder", "ColorHex"])

cities = pd.DataFrame([
    ("Mumbai", "Maharashtra", "West", "Tier 1", 19.0760, 72.8777, .19, 1.10, 90),
    ("Delhi NCR", "Delhi", "North", "Tier 1", 28.6139, 77.2090, .19, 1.10, 110),
    ("Bengaluru", "Karnataka", "South", "Tier 1", 12.9716, 77.5946, .17, 1.25, 95),
    ("Hyderabad", "Telangana", "South", "Tier 1", 17.3850, 78.4867, .11, .95, 55),
    ("Pune", "Maharashtra", "West", "Tier 1", 18.5204, 73.8567, .10, 1.00, 45),
    ("Chennai", "Tamil Nadu", "South", "Tier 1", 13.0827, 80.2707, .09, .85, 45),
    ("Kolkata", "West Bengal", "East", "Tier 1", 22.5726, 88.3639, .08, .70, 35),
    ("Ahmedabad", "Gujarat", "West", "Tier 2", 23.0225, 72.5714, .07, .75, 30),
], columns=["City", "State", "Region", "Tier", "Latitude", "Longitude", "w", "qw", "stores"])
NC = len(cities)

# ---------------------------------------------------------------- date table
dd = pd.DataFrame({"Date": pd.date_range(D0, D1, freq="D")})
d = dd.Date
dd["Year"] = d.dt.year
dd["MonthNo"] = d.dt.month
dd["MonthName"] = d.dt.strftime("%B")
dd["MonthShort"] = d.dt.strftime("%b")
dd["MonthYear"] = d.dt.strftime("%b-%y")
dd["MonthKey"] = d.dt.year * 100 + d.dt.month
dd["MonthStart"] = d.dt.to_period("M").dt.start_time
fy = np.where(d.dt.month >= 4, d.dt.year + 1, d.dt.year)
dd["FY"] = ["FY" + str(y)[2:] for y in fy]
dd["FYNo"] = fy
dd["FYMonthNo"] = (d.dt.month - 4) % 12 + 1
dd["FYQuarter"] = dd.FY + " Q" + ((dd.FYMonthNo - 1) // 3 + 1).astype(str)
dd["WeekStart"] = d - pd.to_timedelta(d.dt.dayofweek, unit="D")
dd["DayName"] = d.dt.strftime("%a")
dd["DayOfWeekNo"] = d.dt.dayofweek + 1
dd["IsWeekend"] = np.where(d.dt.dayofweek >= 5, "Weekend", "Weekday")
dd["IsActual"] = np.where(d <= S1, "Actual", "Future")

EVENTS = [  # name, start, end, channels, uplift, extra discount, categories (None = all)
    ("Prime Day", "2025-07-12", "2025-07-14", ["AMZ"], 2.4, .18, None),
    ("Prime Day", "2026-07-11", "2026-07-13", ["AMZ"], 2.4, .18, None),
    ("Festive Sale", "2025-09-23", "2025-10-05", ["AMZ", "FLK"], 2.1, .15, None),
    ("Festive Sale", "2026-10-01", "2026-10-12", ["AMZ", "FLK"], 2.1, .15, None),
    ("Republic Day Sale", "2026-01-16", "2026-01-19", ["AMZ", "FLK"], 1.5, .10, None),
    ("Founders Week", "2025-08-14", "2025-08-17", ["D2C"], 2.5, .12, None),
    ("Founders Week", "2026-08-13", "2026-08-16", ["D2C"], 2.5, .12, None),
    ("New Year Eve", "2025-12-31", "2025-12-31", ["BLK", "ZPT", "SWG"], 1.5, 0, ["Snacks", "Beverages"]),
    ("Holi", "2026-03-03", "2026-03-04", ["BLK", "ZPT", "SWG"], 1.35, 0, ["Snacks", "Beverages"]),
]
DIWALI = [pd.Timestamp("2025-10-20"), pd.Timestamp("2026-11-08")]
ev_name = pd.Series("", index=dd.Date)
for name, a, b, *_ in EVENTS:
    ev_name.loc[a:b] = name
for dw in DIWALI:
    ev_name.loc[dw - pd.Timedelta(days=6):dw] = "Diwali"
dd["Event"] = ev_name.values
dd.to_csv(OUT / "dim_date.csv", index=False, date_format="%Y-%m-%d")

# ---------------------------------------------------------------- shared factors
ch_keys = ["AMZ", "FLK", "BLK", "ZPT", "SWG"]
share0 = np.array([.36, .22, .19, .13, .10])
growth = np.array([.16, .08, .75, 1.0, .35])
wk = {"m": np.array([1.0, .97, .97, .98, 1.0, 1.04, 1.04]),
      "q": np.array([.90, .88, .90, .95, 1.05, 1.18, 1.20])}
base_disc = {"AMZ": .16, "FLK": .18, "BLK": .08, "ZPT": .09, "SWG": .08}
qcomm_excl = {"SKU20", "SKU21", "SKU14", "SKU11", "SKU22", "SKU18"}
mkt_excl = {"SKU08", "SKU15"}
doy = days.dayofyear.values


def season(cat):
    a = 2 * np.pi * doy / 365.25
    if cat == "Beverages":
        return 1 + .35 * np.cos(a - 2 * np.pi * 135 / 365.25)
    if cat in ("Breakfast", "Spreads"):
        return 1 + .15 * np.cos(a - 2 * np.pi * 15 / 365.25)
    if cat == "Snacks":
        return 1 + .10 * np.cos(a - 2 * np.pi * 300 / 365.25)
    jan = np.where(days.month == 1, 1.20, 1.0)   # resolution season
    return jan


SEASON = np.stack([season(c) for c in cat_of], axis=1)   # ND x NS


def event_factor(ch):
    up = np.ones((ND, NS)); disc = np.zeros((ND, NS))
    for name, a, b, chs, u, ex, cats in EVENTS:
        if ch not in chs:
            continue
        m = (days >= a) & (days <= b)
        cm = np.ones(NS, bool) if cats is None else np.isin(cat_of, cats)
        up[np.ix_(m, cm)] *= u
        disc[np.ix_(m, cm)] += ex
    for dw in DIWALI:
        delta = (dw - days).days.values
        ramp = np.where((delta >= 0) & (delta <= 6), (7 - delta) / 7, 0)
        strength = .9 if ch in ("BLK", "ZPT", "SWG") else .45
        catm = np.where(cat_of == "Snacks", 1.0, .35)
        up *= 1 + strength * ramp[:, None] * catm[None, :]
    if ch in ("BLK", "ZPT", "SWG"):   # IPL evenings
        m = (days >= "2026-03-28") & (days <= "2026-05-31")
        up[np.ix_(m, np.isin(cat_of, ["Snacks", "Beverages"]))] *= 1.08
    return up, disc


def promo_calendar():
    """Brand-funded promos: 3-5 days every ~5-7 weeks per SKU, 10-20% extra off."""
    p = np.zeros((ND, NS))
    for s in range(NS):
        i = int(rng.integers(3, 35))
        while i < ND:
            n = int(rng.integers(3, 6))
            p[i:i + n, s] = rng.choice([.10, .15, .20])
            i += n + int(rng.integers(35, 50))
    return p


# ---------------------------------------------------------------- q-comm availability (weekly)
weeks = pd.date_range(days[0] - pd.Timedelta(days=days[0].dayofweek), S1, freq="7D")
NW = len(weeks)
week_idx = ((days - weeks[0]).days.values // 7)
avail = {}
inv_rows = []
for ch in ["BLK", "ZPT", "SWG"]:
    A = np.clip(rng.normal(.945, .03, (NW, NC, NS)), .55, 1.0)
    ci = cities.City.tolist()
    if ch == "ZPT":
        A[:, ci.index("Hyderabad"), :] -= .09
    if ch == "SWG":
        A[:, ci.index("Chennai"), :] -= .06
    for dw in DIWALI:   # festive stock-outs on snacks
        wi = int(((dw - weeks[0]).days) // 7)
        A[max(wi - 1, 0):wi + 1][:, :, cat_of == "Snacks"] -= .10
    late = weeks >= "2026-10-01"
    for s in ["SKU01", "SKU04"]:
        A[late, :, products.SKU.tolist().index(s)] -= .08
    A = np.clip(A, .55, 1.0)
    avail[ch] = A
    store_mult = {"BLK": 1.0, "ZPT": .8, "SWG": .7}[ch]
    for c in range(NC):
        listed = int(cities.stores[c] * store_mult)
        for s in range(NS):
            if products.SKU[s] in qcomm_excl:
                continue
            for w in range(NW):
                inv_rows.append((weeks[w], ch, cities.City[c], products.SKU[s], listed,
                                 int(round(listed * A[w, c, s]))))

# ---------------------------------------------------------------- marketplace + q-comm daily sales
rows = []
for k, ch in enumerate(ch_keys):
    is_q = ch in ("BLK", "ZPT", "SWG")
    up, ev_disc = event_factor(ch)
    promo = promo_calendar()
    disc = np.clip(base_disc[ch] + ev_disc + promo + rng.normal(0, .015, (ND, NS)), 0, .5)
    lift = (1 + 2.2 * promo) * up
    g = (1 + growth[k]) ** t_years
    wkf = wk["q" if is_q else "m"][days.dayofweek.values]
    excl = qcomm_excl if is_q else mkt_excl
    smask = ~products.SKU.isin(excl).values
    cw = (cities.w * (cities.qw if is_q else 1)).values
    cw = cw / cw.sum()
    for c in range(NC):
        mean = (9000 * share0[k] * cw[c] * products["pop"].values[None, :] / products["pop"].sum() * 1.15
                * g[:, None] * wkf[:, None] * SEASON * lift)
        if is_q:
            mean = mean * avail[ch][week_idx, c, :]
        noise = rng.gamma(12, 1 / 12, mean.shape)
        units = rng.poisson(mean * noise)
        units[:, ~smask] = 0
        di, si = np.nonzero(units)
        u = units[di, si]
        mrp = products.MRP.values[si]
        price = mrp * (1 - disc[di, si])
        gmv = np.round(u * price)
        upo = 1.12 if is_q else 1.25
        rows.append(pd.DataFrame({
            "Date": days[di], "ChannelKey": ch, "City": cities.City[c], "SKU": products.SKU.values[si],
            "Units": u, "Orders": np.maximum(1, np.round(u / upo)).astype(int),
            "GMV": gmv, "Discount": np.round(u * mrp - gmv),
            "GST": np.round(gmv * products.GSTRate.values[si] / (1 + products.GSTRate.values[si])),
            "Commission": np.round(gmv * channels.set_index("ChannelKey").CommissionPct[ch]),
            "Logistics": u * channels.set_index("ChannelKey").LogisticsPerUnit[ch],
            "COGS": u * products.UnitCOGS.values[si],
        }))

# ---------------------------------------------------------------- D2C customers and orders
src = ["Meta Ads", "Google Ads", "Influencer", "Organic Search", "Referral", "Marketplace Insert"]
src_p = [.34, .24, .11, .18, .07, .06]
stay = {"Meta Ads": .42, "Google Ads": .50, "Influencer": .38, "Organic Search": .62,
        "Referral": .66, "Marketplace Insert": .55}   # chance of each further order
d2c_skus = products[~products.SKU.isin(mkt_excl)].reset_index(drop=True)
d2c_w = (d2c_skus["pop"] * np.where(d2c_skus.Category == "Health & Nutrition", 3.0, 1.0)).values
d2c_w = d2c_w / d2c_w.sum()
ev_d2c = pd.Series(1.0, index=days)
for name, a, b, chs, u, ex, cats in EVENTS:
    if "D2C" in chs:
        ev_d2c.loc[a:b] = u
for dw in DIWALI:
    ev_d2c.loc[dw - pd.Timedelta(days=6):dw] *= 1.5
ev_d2c[days.month == 1] *= 1.25
new_per_day = rng.poisson(72 * 1.30 ** t_years * ev_d2c.values * wk["m"][days.dayofweek.values])

cust, orders = [], []
cid = 0
city_p = cities.w.values / cities.w.sum()
for i, n in enumerate(new_per_day):
    for _ in range(n):
        cid += 1
        s = rng.choice(src, p=src_p)
        c = rng.choice(cities.City.values, p=city_p)
        dt = days[i]
        k = 0
        while dt <= S1:
            orders.append((cid, dt, c, k == 0))
            k += 1
            if rng.random() > stay[s] * (0.9 if k == 1 else 1.0):
                break
            dt = dt + pd.Timedelta(days=int(rng.gamma(2.2, 19)) + 5)
        cust.append((f"C{cid:06d}", c, s))

od = pd.DataFrame(orders, columns=["cid", "OrderDate", "City", "IsFirstOrder"])
od = od.sort_values(["OrderDate", "cid"]).reset_index(drop=True)
od["OrderID"] = [f"WEB{100001 + i}" for i in range(len(od))]
od["CustomerID"] = [f"C{x:06d}" for x in od.cid]
nlines = 1 + rng.poisson(.9, len(od))
li = np.repeat(np.arange(len(od)), nlines)
lines = od.iloc[li].reset_index(drop=True)
lines["SKU"] = d2c_skus.SKU.values[rng.choice(len(d2c_skus), size=len(lines), p=d2c_w)]
lines = lines.drop_duplicates(["OrderID", "SKU"]).reset_index(drop=True)
lines["Units"] = rng.choice([1, 2, 3], size=len(lines), p=[.65, .28, .07])
pm = products.set_index("SKU")
mrp = pm.MRP.reindex(lines.SKU).values
evd = ev_d2c.reindex(lines.OrderDate).values
dr = .12 + np.where(lines.IsFirstOrder, .10, 0) + np.where(evd > 1.4, .10, 0)
lines["GMV"] = np.round(lines.Units * mrp * (1 - dr))
lines["Discount"] = np.round(lines.Units * mrp - lines.GMV)
first = od.groupby("CustomerID").OrderDate.min()
fo = first.reindex(lines.CustomerID).values
lines["MonthsSinceFirst"] = ((lines.OrderDate.dt.year - pd.DatetimeIndex(fo).year) * 12
                             + lines.OrderDate.dt.month - pd.DatetimeIndex(fo).month)
lines["IsFirstOrder"] = lines.IsFirstOrder.astype(int)
lines["ChannelKey"] = "D2C"
d2c_out = lines[["OrderID", "OrderDate", "CustomerID", "ChannelKey", "City", "SKU", "Units", "GMV",
                 "Discount", "IsFirstOrder", "MonthsSinceFirst"]]
d2c_out.to_csv(OUT / "fact_d2c_orders.csv", index=False, date_format="%Y-%m-%d")

g = lines.groupby(["OrderDate", "City", "SKU"])
d2c_daily = g.agg(Units=("Units", "sum"), Orders=("OrderID", "nunique"),
                  GMV=("GMV", "sum"), Discount=("Discount", "sum")).reset_index()
d2c_daily = d2c_daily.rename(columns={"OrderDate": "Date"})
gst = pm.GSTRate.reindex(d2c_daily.SKU).values
d2c_daily["ChannelKey"] = "D2C"
d2c_daily["GST"] = np.round(d2c_daily.GMV * gst / (1 + gst))
d2c_daily["Commission"] = np.round(d2c_daily.GMV * .022)
d2c_daily["Logistics"] = d2c_daily.Units * 35
d2c_daily["COGS"] = d2c_daily.Units * pm.UnitCOGS.reindex(d2c_daily.SKU).values
rows.append(d2c_daily)

sales = pd.concat(rows, ignore_index=True)
cols = ["Date", "ChannelKey", "City", "SKU", "Units", "Orders", "GMV", "Discount", "GST",
        "Commission", "Logistics", "COGS"]
sales = sales[cols].sort_values(["Date", "ChannelKey", "City", "SKU"]).reset_index(drop=True)
for c in cols[4:]:
    sales[c] = sales[c].astype(np.int64)
parts = [("fact_sales_2025H1.csv", "2025-04-01", "2025-09-30"),
         ("fact_sales_2025H2.csv", "2025-10-01", "2026-03-31"),
         ("fact_sales_2026H1.csv", "2026-04-01", "2026-11-30")]
for f, a, b in parts:
    sales[(sales.Date >= a) & (sales.Date <= b)].to_csv(OUT / f, index=False, date_format="%Y-%m-%d")

# customers with RFM as of 30 Nov 2026
cdf = pd.DataFrame(cust, columns=["CustomerID", "City", "AcquisitionSource"])
agg = lines.groupby("CustomerID").agg(FirstOrderDate=("OrderDate", "min"), LastOrderDate=("OrderDate", "max"),
                                      Orders=("OrderID", "nunique"), LifetimeGMV=("GMV", "sum"))
cdf = cdf.merge(agg, on="CustomerID")
cdf["CohortMonth"] = cdf.FirstOrderDate.dt.to_period("M").dt.start_time
cdf["RecencyDays"] = (S1 - cdf.LastOrderDate).dt.days
cdf["R"] = pd.qcut(cdf.RecencyDays.rank(method="first"), 5, labels=[5, 4, 3, 2, 1]).astype(int)
cdf["F"] = np.select([cdf.Orders >= 5, cdf.Orders == 4, cdf.Orders == 3, cdf.Orders == 2], [5, 4, 3, 2], 1)
cdf["M"] = pd.qcut(cdf.LifetimeGMV.rank(method="first"), 5, labels=[1, 2, 3, 4, 5]).astype(int)
cdf["RFMSegment"] = np.select(
    [(cdf.R >= 4) & (cdf.F >= 4), (cdf.F >= 3) & (cdf.R >= 3), (cdf.R >= 4) & (cdf.F == 1),
     (cdf.R >= 3) & (cdf.F >= 2), (cdf.R <= 2) & (cdf.F >= 3), (cdf.R <= 2)],
    ["Champions", "Loyal", "New", "Potential Loyalist", "At Risk", "Hibernating"], "Needs Attention")
cdf[["CustomerID", "City", "AcquisitionSource", "FirstOrderDate", "CohortMonth", "LastOrderDate",
     "Orders", "LifetimeGMV", "RecencyDays", "R", "F", "M", "RFMSegment"]].to_csv(
    OUT / "dim_customer.csv", index=False, date_format="%Y-%m-%d")

# ---------------------------------------------------------------- q-comm inventory (weekly)
inv = pd.DataFrame(inv_rows, columns=["WeekStart", "ChannelKey", "City", "SKU", "DarkStoresListed", "DarkStoresInStock"])
sw = sales.assign(WeekStart=sales.Date - pd.to_timedelta(sales.Date.dt.dayofweek, unit="D"))
wk_units = sw.groupby(["WeekStart", "ChannelKey", "City", "SKU"]).Units.sum()
avg_daily = (wk_units.reindex(pd.MultiIndex.from_frame(inv[["WeekStart", "ChannelKey", "City", "SKU"]])).fillna(0).values / 7)
cover = rng.uniform(5, 13, len(inv)) * (inv.DarkStoresInStock / inv.DarkStoresListed.clip(lower=1)).values
inv["StockUnits"] = np.round(avg_daily * cover).astype(int)
inv.to_csv(OUT / "fact_qcomm_inventory.csv", index=False, date_format="%Y-%m-%d")

# ---------------------------------------------------------------- returns (weekly, by reason)
rate = {"AMZ": .045, "FLK": .06, "D2C": .03, "BLK": .008, "ZPT": .010, "SWG": .009}
catf = {"Spreads": 1.3, "Beverages": 1.2, "Health & Nutrition": 1.1, "Snacks": .9, "Breakfast": .8}
rev_log = {"AMZ": 35, "FLK": 35, "D2C": 50, "BLK": 0, "ZPT": 0, "SWG": 0}
wkagg = sw.groupby(["WeekStart", "ChannelKey", "City", "SKU"]).agg(Units=("Units", "sum"), GMV=("GMV", "sum"),
                                                                   GST=("GST", "sum")).reset_index()
cat_w = pm.Category.reindex(wkagg.SKU).values
p = wkagg.ChannelKey.map(rate).values * np.vectorize(catf.get)(cat_w)
wkagg["Ret"] = rng.binomial(wkagg.Units.values, np.clip(p, 0, 1))
wkagg = wkagg[wkagg.Ret > 0].reset_index(drop=True)
reasons_m = ["Damaged in transit", "Leakage or broken seal", "Near expiry", "Wrong item delivered",
             "Taste not liked", "Changed mind"]
reasons_q = ["Damaged in transit", "Near expiry", "Leakage or broken seal"]
ret_rows = []
for r in wkagg.itertuples(index=False):
    if r.ChannelKey in ("BLK", "ZPT", "SWG"):
        names, pr = reasons_q, np.array([.45, .35, .20])
    else:
        leak = .14 * (1.8 if pm.Category[r.SKU] in ("Spreads", "Beverages") else 1)
        names, pr = reasons_m, np.array([.28, leak, .12, .12, .16, .18])
    split = rng.multinomial(r.Ret, pr / pr.sum())
    net_unit = (r.GMV - r.GST) / r.Units
    for nm, q in zip(names, split):
        if q:
            ret_rows.append((r.WeekStart, r.ChannelKey, r.City, r.SKU, nm, int(q), int(round(q * net_unit)),
                             int(q * rev_log[r.ChannelKey])))
returns = pd.DataFrame(ret_rows, columns=["WeekStart", "ChannelKey", "City", "SKU", "Reason", "ReturnedUnits",
                                          "ReturnValue", "ReverseLogistics"])
returns.to_csv(OUT / "fact_returns.csv", index=False, date_format="%Y-%m-%d")

# ---------------------------------------------------------------- ratings (weekly)
ret_rate_sku = returns.groupby("SKU").ReturnedUnits.sum() / sales.groupby("SKU").Units.sum()
base_star = (4.55 - 6 * ret_rate_sku.reindex(products.SKU).fillna(.02)).clip(3.5, 4.6)
rt = sw[sw.ChannelKey.isin(["AMZ", "FLK", "D2C"])].groupby(["WeekStart", "ChannelKey", "SKU"]).Units.sum().reset_index()
rat_rows = []
for r in rt.itertuples(index=False):
    n = rng.poisson(r.Units * .012)
    if n == 0:
        continue
    mu = base_star[r.SKU] + rng.normal(0, .08)
    p5 = np.clip(np.array([.03, .03, .08, .25, .61]) + (mu - 4.3) * np.array([-.04, -.03, -.05, 0, .12]), .005, None)
    stars = rng.multinomial(n, p5 / p5.sum())
    rat_rows.append((r.WeekStart, r.ChannelKey, r.SKU, int(n), int((stars * np.arange(1, 6)).sum()),
                     int(stars[0] + stars[1])))
ratings = pd.DataFrame(rat_rows, columns=["WeekStart", "ChannelKey", "SKU", "RatingCount", "RatingPoints", "LowRatings"])
ratings.to_csv(OUT / "fact_ratings.csv", index=False, date_format="%Y-%m-%d")

# ---------------------------------------------------------------- ad spend (weekly)
camp = {"AMZ": [("Sponsored Products", .70, 4.6, 180, .006), ("Sponsored Brands", .30, 3.1, 120, .004)],
        "FLK": [("Product Listing Ads", .75, 4.2, 170, .006), ("Display Ads", .25, 1.9, 60, .0015)],
        "BLK": [("Search Ads", .70, 5.4, 220, .012), ("Banner Ads", .30, 2.3, 90, .003)],
        "ZPT": [("Search Ads", .70, 5.0, 220, .012), ("Banner Ads", .30, 2.1, 90, .003)],
        "SWG": [("Search Ads", .70, 5.2, 220, .012), ("Banner Ads", .30, 2.2, 90, .003)],
        "D2C": [("Meta Ads", .60, 2.6, 150, .009), ("Google Ads", .40, 3.6, 260, .020)]}
tacos = {"AMZ": .095, "FLK": .085, "BLK": .055, "ZPT": .07, "SWG": .05, "D2C": .17}
wg = sw.groupby(["WeekStart", "ChannelKey", "SKU"]).GMV.sum().reset_index()
ad_rows = []
for r in wg.itertuples(index=False):
    for name, sh, roas, cpm, ctr in camp[r.ChannelKey]:
        spend = r.GMV * tacos[r.ChannelKey] * sh * rng.uniform(.75, 1.25)
        if spend < 200:
            continue
        imp = spend / cpm * 1000
        clk = imp * ctr * rng.uniform(.8, 1.2)
        att = spend * roas * rng.uniform(.75, 1.25)
        ad_rows.append((r.WeekStart, r.ChannelKey, r.SKU, name, int(round(spend)), int(imp), int(clk),
                        int(round(att)), int(round(att / (pm.MRP[r.SKU] * .9 * 1.2)))))
ads = pd.DataFrame(ad_rows, columns=["WeekStart", "ChannelKey", "SKU", "CampaignType", "Spend", "Impressions",
                                     "Clicks", "AttributedSales", "AttributedOrders"])
ads.to_csv(OUT / "fact_ad_spend.csv", index=False, date_format="%Y-%m-%d")

# ---------------------------------------------------------------- targets and forecast (monthly)
sales["MonthStart"] = sales.Date.dt.to_period("M").dt.start_time
mg = sales.groupby(["MonthStart", "ChannelKey"]).GMV.sum()
bias = {"AMZ": 1.03, "FLK": 1.10, "BLK": .95, "ZPT": .97, "SWG": 1.05, "D2C": 1.06}
tg_rows = []
months = pd.date_range("2025-04-01", "2027-03-01", freq="MS")
for m in months:
    for ch in channels.ChannelKey:
        if m <= S1:
            act = mg.get((m, ch), np.nan)
            target = act * bias[ch] * rng.uniform(.97, 1.03)
            fc = np.nan
        else:
            ly = mg.get((m - pd.DateOffset(years=1), ch), np.nan)
            recent = mg.loc[(slice("2026-09-01", "2026-11-01"), ch)].sum()
            prior = mg.loc[(slice("2025-09-01", "2025-11-01"), ch)].sum()
            yoy = recent / prior
            fc = ly * yoy * rng.uniform(.97, 1.03)
            target = ly * yoy * bias[ch] * 1.02
        tg_rows.append((m, ch, int(round(target)), None if np.isnan(fc) else int(round(fc))))
targets = pd.DataFrame(tg_rows, columns=["MonthStart", "ChannelKey", "TargetGMV", "ForecastGMV"])
targets["ForecastGMV"] = targets.ForecastGMV.astype("Int64")
targets.to_csv(OUT / "fact_targets.csv", index=False, date_format="%Y-%m-%d")

# ---------------------------------------------------------------- purchase orders
suppliers = {"Snacks": ("Sahyadri Agro Foods", .96, .85, 12), "Beverages": ("Nilgiri Beverages Pvt Ltd", .94, .80, 10),
             "Breakfast": ("Deccan Grain Mills", .97, .88, 9), "Spreads": ("Golden Spoon Foods", .95, .78, 14),
             "Health & Nutrition": ("Vitalis Nutrition Labs", .88, .62, 18)}
wh = ["Mumbai", "Delhi NCR", "Bengaluru", "Kolkata"]
sku_daily = sales.groupby("SKU").Units.sum() / ND
po_rows, po_id = [], 50001
for s in products.itertuples(index=False):
    sup, fill, ontime, lead = suppliers[s.Category]
    for w in wh:
        dt = S0 + pd.Timedelta(days=int(rng.integers(0, 10)))
        while dt <= S1:
            qty = int(round(sku_daily[s.SKU] / 4 * 14 * rng.uniform(.8, 1.3) / 12) * 12) or 12
            exp = dt + pd.Timedelta(days=lead)
            late = 0 if rng.random() < ontime else int(rng.integers(2, 12))
            rec = exp + pd.Timedelta(days=late - int(rng.integers(0, 2)))
            got = int(min(qty, round(qty * rng.normal(fill, .04) / 12) * 12))
            if rec > S1:
                rec, got, status = pd.NaT, 0, "Open"
            else:
                status = "Received"
            po_rows.append((f"PO{po_id}", s.SKU, sup, w, dt, exp, rec, qty, got, s.UnitCOGS, status))
            po_id += 1
            dt = dt + pd.Timedelta(days=int(rng.integers(12, 17)))
po = pd.DataFrame(po_rows, columns=["PO_ID", "SKU", "Supplier", "WarehouseCity", "OrderDate", "ExpectedDate",
                                    "ReceivedDate", "QtyOrdered", "QtyReceived", "UnitCost", "Status"])
po.to_csv(OUT / "fact_purchase_orders.csv", index=False, date_format="%Y-%m-%d")

# ---------------------------------------------------------------- dimensions out
products[["SKU", "Product", "Category", "SubCategory", "PackSize", "MRP", "UnitCOGS", "GSTRate", "LaunchDate"]].to_csv(
    OUT / "dim_product.csv", index=False)
channels.to_csv(OUT / "dim_channel.csv", index=False)
cities[["City", "State", "Region", "Tier", "Latitude", "Longitude"]].to_csv(OUT / "dim_city.csv", index=False)

print(f"fact_sales rows: {len(sales):,}  GMV: Rs {sales.GMV.sum() / 1e7:,.1f} Cr")
print(f"D2C orders: {od.OrderID.nunique():,}  customers: {len(cdf):,}")
