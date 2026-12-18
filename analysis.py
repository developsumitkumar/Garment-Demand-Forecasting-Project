"""Reproducible analysis for the apparel demand project.

Industry series: U.S. Census Bureau clothing-store sales, not seasonally
adjusted (FRED RSCCASN). Transaction file: Stratum (2026) synthetic retail
orders, CC0, joined to the published store table. Numbers written to
output/results.json are the only figures cited in the project documents.
"""

from __future__ import annotations

import json
import warnings
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats
from statsmodels.formula.api import ols
from statsmodels.stats.anova import anova_lm
from statsmodels.stats.diagnostic import acorr_ljungbox
from statsmodels.tsa.holtwinters import ExponentialSmoothing
from statsmodels.tsa.statespace.sarimax import SARIMAX
from statsmodels.tsa.stattools import adfuller

warnings.filterwarnings("ignore")

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
FIG = ROOT / "figures"
OUT = ROOT / "output"
FIG.mkdir(exist_ok=True)
OUT.mkdir(exist_ok=True)

NAVY = "#1F4E79"
TEAL = "#1F6F6A"
GOLD = "#A67C2D"
RUST = "#8C3A3A"
SLATE = "#4E5964"
LIGHT = "#E6EEF5"

plt.rcParams.update(
    {
        "font.family": "DejaVu Serif",
        "font.size": 11,
        "axes.titlesize": 13,
        "axes.titleweight": "medium",
        "axes.spines.top": False,
        "axes.spines.right": False,
        "figure.facecolor": "white",
        "axes.facecolor": "white",
        "axes.grid": True,
        "grid.color": "#E4E4E4",
        "grid.linewidth": 0.7,
        "axes.axisbelow": True,
    }
)


def conv(obj):
    if isinstance(obj, dict):
        return {str(k): conv(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [conv(v) for v in obj]
    if isinstance(obj, (np.integer,)):
        return int(obj)
    if isinstance(obj, (np.floating,)):
        if np.isnan(obj):
            return None
        return float(obj)
    if isinstance(obj, float):
        if np.isnan(obj):
            return None
        return obj
    if isinstance(obj, (pd.Timestamp,)):
        return obj.strftime("%Y-%m-%d")
    return obj


def r(x, n=2):
    return round(float(x), n)


def mape(y, yhat):
    y = np.asarray(y, dtype=float)
    yhat = np.asarray(yhat, dtype=float)
    return float(np.mean(np.abs((y - yhat) / y)) * 100)


def mae(y, yhat):
    return float(np.mean(np.abs(np.asarray(y, float) - np.asarray(yhat, float))))


def rmse(y, yhat):
    e = np.asarray(y, float) - np.asarray(yhat, float)
    return float(np.sqrt(np.mean(e**2)))


def scores(y, yhat):
    return {"MAE": r(mae(y, yhat), 1), "RMSE": r(rmse(y, yhat), 1), "MAPE": r(mape(y, yhat), 2)}


def savefig(fig, name):
    path = FIG / name
    fig.tight_layout()
    fig.savefig(path, dpi=140, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    return name


# ---------------------------------------------------------------------------
# Census industry series
# ---------------------------------------------------------------------------
census = pd.read_csv(DATA / "RSCCASN.csv", parse_dates=["observation_date"])
census = census.rename(columns={"observation_date": "date", "RSCCASN": "sales"}).set_index("date").sort_index()
census = census.asfreq("MS")
assert census["sales"].isna().sum() == 0

study = census.loc["2023-01-01":"2025-12-01"].copy()
hold = census.loc["2026-01-01":"2026-11-01"].copy()
train_long = census.loc["2016-01-01":"2025-12-01"].copy()
assert len(study) == 36
assert len(hold) == 11

annual = study.groupby(study.index.year)["sales"].sum()
jan_nov = census.loc["2023-01-01":"2026-11-01"].copy()
jan_nov_totals = {}
for year in (2023, 2024, 2025, 2026):
    sl = jan_nov.loc[f"{year}-01-01":f"{year}-11-01", "sales"]
    jan_nov_totals[str(year)] = r(sl.sum(), 1)

month_means = study.groupby(study.index.month)["sales"].mean()
grand = float(study["sales"].mean())
seasonal_index = (month_means / grand) * 100
month_names = [
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December",
]

# Month-factor test on the 36-month window
month_dummies = pd.get_dummies(study.index.month, prefix="m", drop_first=True, dtype=float)
month_dummies.index = study.index
X = sm.add_constant(month_dummies)
month_model = sm.OLS(study["sales"].astype(float), X).fit()

adf_level = adfuller(train_long["sales"].astype(float), autolag="AIC")
adf_seas = adfuller(train_long["sales"].diff(12).dropna().astype(float), autolag="AIC")

# Forecast bake-off. Specifications chosen on data through Dec 2025.
y_train = train_long["sales"].astype(float)
y_hold = hold["sales"].astype(float)

hw_add = ExponentialSmoothing(
    y_train, trend="add", seasonal="add", seasonal_periods=12, initialization_method="estimated"
).fit(optimized=True)
hw_mul = ExponentialSmoothing(
    y_train, trend="add", seasonal="mul", seasonal_periods=12, initialization_method="estimated"
).fit(optimized=True)

sarima_grid = []
for p in (0, 1):
    for q in (0, 1):
        for P in (0, 1):
            for Q in (0, 1):
                order = (p, 1, q)
                seasonal_order = (P, 1, Q, 12)
                try:
                    fit = SARIMAX(
                        y_train,
                        order=order,
                        seasonal_order=seasonal_order,
                        enforce_stationarity=False,
                        enforce_invertibility=False,
                    ).fit(disp=False, maxiter=80)
                    sarima_grid.append(
                        {
                            "order": order,
                            "seasonal_order": seasonal_order,
                            "aic": float(fit.aic),
                            "fit": fit,
                        }
                    )
                except Exception:
                    continue

sarima_grid.sort(key=lambda d: d["aic"])
best_sarima = sarima_grid[0]

# Seasonal naive: each holdout month is forecast by the same month one year earlier.
naive = census["sales"].shift(12).loc[y_hold.index]

candidates = {
    "seasonal_naive": {
        "aic": None,
        "pred": naive.astype(float),
        "label": "Seasonal naive",
    },
    "holt_winters_additive": {
        "aic": float(hw_add.aic),
        "pred": hw_add.forecast(len(y_hold)),
        "label": "Holt-Winters, additive season",
    },
    "holt_winters_multiplicative": {
        "aic": float(hw_mul.aic),
        "pred": hw_mul.forecast(len(y_hold)),
        "label": "Holt-Winters, multiplicative season",
    },
    "sarima": {
        "aic": best_sarima["aic"],
        "pred": best_sarima["fit"].get_forecast(len(y_hold)).predicted_mean,
        "label": f"SARIMA{best_sarima['order']}x{best_sarima['seasonal_order']}",
        "order": best_sarima["order"],
        "seasonal_order": best_sarima["seasonal_order"],
    },
}

score_table = {}
for key, spec in candidates.items():
    pred = pd.Series(np.asarray(spec["pred"], float), index=y_hold.index)
    spec["pred"] = pred
    score_table[key] = {
        "label": spec["label"],
        "aic_through_2025": None if spec["aic"] is None else r(spec["aic"], 1),
        **scores(y_hold.values, pred.values),
    }

winner_key = min(score_table, key=lambda k: score_table[k]["MAPE"])

# Refit winner through November 2026 for the planning forecast (Dec 2026-Nov 2027).
y_full = census.loc["2016-01-01":"2026-11-01", "sales"].astype(float)
horizon = pd.date_range("2026-12-01", periods=12, freq="MS")

if winner_key == "seasonal_naive":
    plan = census["sales"].shift(12).iloc[-12:]
    # next 12 months seasonal naive is last 12 actuals
    plan_vals = y_full.iloc[-12:].to_numpy()
    plan_lo = plan_vals * 0.95
    plan_hi = plan_vals * 1.05
    interval_note = "The seasonal-naive band is a simple plus or minus 5 percent illustration, not a statistical interval."
elif winner_key == "holt_winters_additive":
    refit = ExponentialSmoothing(
        y_full, trend="add", seasonal="add", seasonal_periods=12, initialization_method="estimated"
    ).fit(optimized=True)
    plan_vals = np.asarray(refit.forecast(12), float)
    # Companion SARIMA interval, labeled separately
    interval_note = "Point forecast is Holt-Winters. The 80 percent band is from the companion SARIMA, refit through November 2026."
elif winner_key == "holt_winters_multiplicative":
    refit = ExponentialSmoothing(
        y_full, trend="add", seasonal="mul", seasonal_periods=12, initialization_method="estimated"
    ).fit(optimized=True)
    plan_vals = np.asarray(refit.forecast(12), float)
    interval_note = "Point forecast is Holt-Winters. The 80 percent band is from the companion SARIMA, refit through November 2026."
else:
    refit = SARIMAX(
        y_full,
        order=best_sarima["order"],
        seasonal_order=best_sarima["seasonal_order"],
        enforce_stationarity=False,
        enforce_invertibility=False,
    ).fit(disp=False, maxiter=80)
    plan_vals = np.asarray(refit.get_forecast(12).predicted_mean, float)
    interval_note = "Point forecast and 80 percent band are from the same SARIMA specification, refit through November 2026."

sarima_full = SARIMAX(
    y_full,
    order=best_sarima["order"],
    seasonal_order=best_sarima["seasonal_order"],
    enforce_stationarity=False,
    enforce_invertibility=False,
).fit(disp=False, maxiter=80)
fc = sarima_full.get_forecast(12)
ci = fc.conf_int(alpha=0.20)
plan_lo = ci.iloc[:, 0].to_numpy()
plan_hi = ci.iloc[:, 1].to_numpy()
resid = best_sarima["fit"].resid.iloc[24:]
lb = acorr_ljungbox(resid, lags=[12, 24], return_df=True)

# Short-window Holt-Winters on the 36 study months only, scored on 2026.
hw_short = ExponentialSmoothing(
    study["sales"].astype(float),
    trend="add",
    seasonal="add",
    seasonal_periods=12,
    initialization_method="estimated",
).fit(optimized=True)
short_pred = np.asarray(hw_short.forecast(11), float)
short_scores = scores(y_hold.values, short_pred)

planning_rows = []
for i, dt in enumerate(horizon):
    planning_rows.append(
        {
            "month": dt.strftime("%Y-%m"),
            "point": r(plan_vals[i], 1),
            "low80": r(plan_lo[i], 1),
            "high80": r(plan_hi[i], 1),
        }
    )

holdout_rows = []
for dt in y_hold.index:
    row = {"month": dt.strftime("%Y-%m"), "actual": r(y_hold.loc[dt], 1)}
    for key, spec in candidates.items():
        row[key] = r(spec["pred"].loc[dt], 1)
    holdout_rows.append(row)

# Peak planning: share of annual sales in the top 3 index months
top3 = seasonal_index.sort_values(ascending=False).head(3)
bottom3 = seasonal_index.sort_values().head(3)

census_block = {
    "source": "U.S. Census Bureau, Advance Monthly Retail Trade Survey, clothing and clothing accessory stores, not seasonally adjusted. FRED series RSCCASN. Millions of dollars.",
    "study_window": "2023-01 to 2025-12",
    "n_months": 36,
    "holdout": "2026-01 to 2026-11",
    "estimation_window": "2016-01 to 2025-12",
    "mean_monthly": r(grand, 1),
    "min_month": {"month": study["sales"].idxmin().strftime("%Y-%m"), "value": r(study["sales"].min(), 1)},
    "max_month": {"month": study["sales"].idxmax().strftime("%Y-%m"), "value": r(study["sales"].max(), 1)},
    "cv_percent": r(study["sales"].std(ddof=1) / grand * 100, 2),
    "annual_totals": {str(k): r(v, 1) for k, v in annual.items()},
    "yoy_2024": r((annual.loc[2024] / annual.loc[2023] - 1) * 100, 2),
    "yoy_2025": r((annual.loc[2025] / annual.loc[2024] - 1) * 100, 2),
    "three_year_change": r((annual.loc[2025] / annual.loc[2023] - 1) * 100, 2),
    "jan_nov_totals": jan_nov_totals,
    "jan_nov_2026_vs_2025": r((jan_nov_totals["2026"] / jan_nov_totals["2025"] - 1) * 100, 2),
    "seasonal_index": {month_names[m - 1]: r(seasonal_index.loc[m], 1) for m in range(1, 13)},
    "peak_month_name": month_names[int(seasonal_index.idxmax()) - 1],
    "trough_month_name": month_names[int(seasonal_index.idxmin()) - 1],
    "peak_index": r(seasonal_index.max(), 1),
    "trough_index": r(seasonal_index.min(), 1),
    "peak_vs_trough": r(seasonal_index.max() / seasonal_index.min(), 2),
    "december_vs_average": r(seasonal_index.loc[12] - 100, 1),
    "top3_months": [{"month": month_names[int(i) - 1], "index": r(v, 1)} for i, v in top3.items()],
    "bottom3_months": [{"month": month_names[int(i) - 1], "index": r(v, 1)} for i, v in bottom3.items()],
    "month_regression": {
        "r_squared": r(month_model.rsquared, 3),
        "adj_r_squared": r(month_model.rsquared_adj, 3),
        "f_stat": r(month_model.fvalue, 2),
        "f_pvalue": float(month_model.f_pvalue),
        "df_model": int(month_model.df_model),
        "df_resid": int(month_model.df_resid),
    },
    "adf_level": {"stat": r(adf_level[0], 3), "pvalue": float(adf_level[1]), "lags": int(adf_level[2])},
    "adf_seasonal_diff": {"stat": r(adf_seas[0], 3), "pvalue": float(adf_seas[1]), "lags": int(adf_seas[2])},
    "scores": score_table,
    "winner": winner_key,
    "winner_label": score_table[winner_key]["label"],
    "sarima_order": list(best_sarima["order"]),
    "sarima_seasonal_order": list(best_sarima["seasonal_order"]),
    "sarima_aic_top3": [
        {"order": list(g["order"]), "seasonal": list(g["seasonal_order"]), "aic": r(g["aic"], 1)}
        for g in sarima_grid[:3]
    ],
    "ljung_box": {
        "lag12_stat": r(lb.loc[12, "lb_stat"], 2),
        "lag12_pvalue": float(lb.loc[12, "lb_pvalue"]),
        "lag24_stat": r(lb.loc[24, "lb_stat"], 2),
        "lag24_pvalue": float(lb.loc[24, "lb_pvalue"]),
    },
    "short_window_hw_scores": short_scores,
    "planning": planning_rows,
    "planning_total": r(float(np.sum(plan_vals)), 1),
    "interval_note": interval_note,
    "holdout_detail": holdout_rows,
    "study_monthly": [
        {"month": dt.strftime("%Y-%m"), "sales": r(v, 1)}
        for dt, v in study["sales"].items()
    ],
}

# ---------------------------------------------------------------------------
# Transaction file
# ---------------------------------------------------------------------------
orders = pd.read_csv(DATA / "stratum_retail_sales.csv", parse_dates=["Date"])
stores = pd.read_csv(DATA / "stores.csv")
orders = orders.merge(stores, on="StoreID", how="left")
assert orders["Region"].isna().sum() == 0
garment = orders[orders["ProductCategory"].isin(["Apparel", "Footwear"])].copy()
garment["Year"] = garment["Date"].dt.year
garment["Month"] = garment["Date"].dt.month
garment["YearMonth"] = garment["Date"].dt.to_period("M").astype(str)
garment["NetPrice"] = garment["UnitPrice"] * (1 - garment["Discount"])
garment["DiscountLabel"] = (garment["Discount"] * 100).round().astype(int).astype(str) + "%"

n_orders = int(len(garment))
units_total = int(garment["Units"].sum())
revenue_total = float(garment["Revenue"].sum())

by_cat = (
    garment.groupby("ProductCategory")
    .agg(orders=("OrderID", "size"), units=("Units", "sum"), revenue=("Revenue", "sum"), avg_price=("UnitPrice", "mean"), avg_discount=("Discount", "mean"))
    .reset_index()
)
by_channel = (
    garment.groupby("Channel")
    .agg(orders=("OrderID", "size"), units=("Units", "sum"), revenue=("Revenue", "sum"))
    .reset_index()
)
by_region = (
    garment.groupby("Region")
    .agg(orders=("OrderID", "size"), units=("Units", "sum"), revenue=("Revenue", "sum"), stores=("StoreID", "nunique"))
    .reset_index()
    .sort_values("revenue", ascending=False)
)
by_type = (
    garment.groupby("StoreType")
    .agg(orders=("OrderID", "size"), units=("Units", "sum"), revenue=("Revenue", "sum"), stores=("StoreID", "nunique"))
    .reset_index()
)
by_discount = (
    garment.groupby("Discount")
    .agg(orders=("OrderID", "size"), units=("Units", "sum"), revenue=("Revenue", "sum"), mean_units=("Units", "mean"), mean_revenue=("Revenue", "mean"), mean_price=("UnitPrice", "mean"))
    .reset_index()
    .sort_values("Discount")
)
by_store = (
    garment.groupby(["StoreID", "StoreName", "Region", "StoreType"])
    .agg(orders=("OrderID", "size"), units=("Units", "sum"), revenue=("Revenue", "sum"))
    .reset_index()
    .sort_values("revenue", ascending=False)
)
by_store["share"] = by_store["revenue"] / by_store["revenue"].sum()
by_store["cum_share"] = by_store["share"].cumsum()
monthly = garment.groupby("YearMonth").agg(orders=("OrderID", "size"), units=("Units", "sum"), revenue=("Revenue", "sum")).reset_index()

# Tests
groups_region = [g["Revenue"].values for _, g in garment.groupby("Region")]
kw_region = stats.kruskal(*groups_region)
groups_channel = [g["Units"].values for _, g in garment.groupby("Channel")]
mw_channel = stats.mannwhitneyu(*groups_channel, alternative="two-sided")
groups_disc = [g["Units"].values for _, g in garment.groupby("Discount")]
kw_disc = stats.kruskal(*groups_disc)
groups_cat = [g["Revenue"].values for _, g in garment.groupby("ProductCategory")]
mw_cat = stats.mannwhitneyu(*groups_cat, alternative="two-sided")

# ANOVA discount on units, eta squared
aov = ols("Units ~ C(Discount)", data=garment).fit()
aov_table = anova_lm(aov, typ=2)
ss_between = float(aov_table.loc["C(Discount)", "sum_sq"])
ss_resid = float(aov_table.loc["Residual", "sum_sq"])
eta_sq = ss_between / (ss_between + ss_resid)

# Controlled OLS
reg = ols(
    "Units ~ Discount + UnitPrice + C(ProductCategory) + C(Channel) + C(Region) + C(Month)",
    data=garment,
).fit(cov_type="HC1")
reg_rev = ols(
    "Revenue ~ Discount + UnitPrice + C(ProductCategory) + C(Channel) + C(Region) + C(Month)",
    data=garment,
).fit(cov_type="HC1")

def coef_row(model, name):
    return {
        "coef": r(model.params[name], 4),
        "se": r(model.bse[name], 4),
        "t": r(model.tvalues[name], 2),
        "p": float(model.pvalues[name]),
        "ci_low": r(model.conf_int().loc[name, 0], 4),
        "ci_high": r(model.conf_int().loc[name, 1], 4),
    }

# Practical lift: mean units at 0 vs 0.3, and regression effect of 0.10 and 0.30
mean_u0 = float(garment.loc[garment["Discount"] == 0, "Units"].mean())
mean_u30 = float(garment.loc[garment["Discount"] == 0.3, "Units"].mean())
mean_r0 = float(garment.loc[garment["Discount"] == 0, "Revenue"].mean())
mean_r30 = float(garment.loc[garment["Discount"] == 0.3, "Revenue"].mean())

# Channel means
ch = garment.groupby("Channel")[["Units", "Revenue"]].mean()
# Region revenue per store
region_rows = []
for _, row in by_region.iterrows():
    region_rows.append(
        {
            "region": row["Region"],
            "orders": int(row["orders"]),
            "units": int(row["units"]),
            "revenue": r(row["revenue"], 2),
            "share": r(row["revenue"] / revenue_total * 100, 2),
            "stores": int(row["stores"]),
            "revenue_per_store": r(row["revenue"] / row["stores"], 2),
        }
    )

type_rows = []
for _, row in by_type.iterrows():
    type_rows.append(
        {
            "store_type": row["StoreType"],
            "orders": int(row["orders"]),
            "units": int(row["units"]),
            "revenue": r(row["revenue"], 2),
            "share": r(row["revenue"] / revenue_total * 100, 2),
            "stores": int(row["stores"]),
            "revenue_per_store": r(row["revenue"] / row["stores"], 2),
        }
    )

# Top store concentration
top5_share = float(by_store.head(5)["share"].sum())
top1 = by_store.iloc[0]

# Monthly seasonal index on transactions (average of the two years)
g2 = garment.copy()
g2["cal_month"] = g2["Date"].dt.month
month_rev = g2.groupby("cal_month")["Revenue"].sum()
# two observations of each month (2023 and 2024), sum is fine for index of total
txn_index = month_rev / month_rev.mean() * 100

# Correlation discount and units, price and units
spear_d = stats.spearmanr(garment["Discount"], garment["Units"])
spear_p = stats.spearmanr(garment["NetPrice"], garment["Units"])

# Share of units and revenue on discount > 0
promo = garment["Discount"] > 0
promo_unit_share = float(garment.loc[promo, "Units"].sum() / units_total)
promo_rev_share = float(garment.loc[promo, "Revenue"].sum() / revenue_total)
promo_order_share = float(promo.mean())

cat_rows = []
for _, row in by_cat.iterrows():
    cat_rows.append(
        {
            "category": row["ProductCategory"],
            "orders": int(row["orders"]),
            "units": int(row["units"]),
            "revenue": r(row["revenue"], 2),
            "share_orders": r(row["orders"] / n_orders * 100, 2),
            "share_units": r(row["units"] / units_total * 100, 2),
            "share_revenue": r(row["revenue"] / revenue_total * 100, 2),
            "avg_list_price": r(row["avg_price"], 2),
            "avg_discount": r(row["avg_discount"] * 100, 2),
        }
    )

ch_rows = []
for _, row in by_channel.iterrows():
    ch_rows.append(
        {
            "channel": row["Channel"],
            "orders": int(row["orders"]),
            "units": int(row["units"]),
            "revenue": r(row["revenue"], 2),
            "share_revenue": r(row["revenue"] / revenue_total * 100, 2),
            "mean_units": r(ch.loc[row["Channel"], "Units"], 3),
            "mean_revenue": r(ch.loc[row["Channel"], "Revenue"], 2),
        }
    )

disc_rows = []
for _, row in by_discount.iterrows():
    disc_rows.append(
        {
            "discount": r(row["Discount"], 2),
            "label": f"{int(round(row['Discount']*100))}%",
            "orders": int(row["orders"]),
            "order_share": r(row["orders"] / n_orders * 100, 2),
            "units": int(row["units"]),
            "mean_units": r(row["mean_units"], 3),
            "revenue": r(row["revenue"], 2),
            "mean_revenue": r(row["mean_revenue"], 2),
            "mean_list_price": r(row["mean_price"], 2),
        }
    )

store_rows = []
for _, row in by_store.iterrows():
    store_rows.append(
        {
            "store_id": row["StoreID"],
            "name": row["StoreName"],
            "region": row["Region"],
            "type": row["StoreType"],
            "orders": int(row["orders"]),
            "revenue": r(row["revenue"], 2),
            "share": r(row["share"] * 100, 2),
            "cum_share": r(row["cum_share"] * 100, 2),
        }
    )

txn = {
    "source": "Stratum (2026). Synthetic retail orders released CC0 for statistics practice, joined to the published store table. Not a real company's ledger. Apparel and Footwear orders only.",
    "window": "2023-01-01 to 2024-12-28",
    "n_orders": n_orders,
    "n_stores": int(garment["StoreID"].nunique()),
    "units": units_total,
    "revenue": r(revenue_total, 2),
    "mean_units": r(garment["Units"].mean(), 3),
    "mean_revenue": r(garment["Revenue"].mean(), 2),
    "mean_list_price": r(garment["UnitPrice"].mean(), 2),
    "mean_discount_pct": r(garment["Discount"].mean() * 100, 2),
    "categories": cat_rows,
    "channels": ch_rows,
    "regions": region_rows,
    "store_types": type_rows,
    "discounts": disc_rows,
    "stores": store_rows,
    "top5_revenue_share": r(top5_share * 100, 2),
    "top_store": {
        "name": top1["StoreName"],
        "revenue": r(top1["revenue"], 2),
        "share": r(top1["share"] * 100, 2),
    },
    "promo_order_share": r(promo_order_share * 100, 2),
    "promo_unit_share": r(promo_unit_share * 100, 2),
    "promo_revenue_share": r(promo_rev_share * 100, 2),
    "discount_unit_lift_30_vs_0": r((mean_u30 / mean_u0 - 1) * 100, 2),
    "discount_revenue_lift_30_vs_0": r((mean_r30 / mean_r0 - 1) * 100, 2),
    "mean_units_0": r(mean_u0, 3),
    "mean_units_30": r(mean_u30, 3),
    "mean_revenue_0": r(mean_r0, 2),
    "mean_revenue_30": r(mean_r30, 2),
    "tests": {
        "kruskal_region_revenue": {"stat": r(kw_region.statistic, 2), "p": float(kw_region.pvalue)},
        "mannwhitney_channel_units": {"stat": r(mw_channel.statistic, 1), "p": float(mw_channel.pvalue)},
        "kruskal_discount_units": {"stat": r(kw_disc.statistic, 2), "p": float(kw_disc.pvalue)},
        "mannwhitney_category_revenue": {"stat": r(mw_cat.statistic, 1), "p": float(mw_cat.pvalue)},
        "anova_discount_units": {
            "f": r(float(aov_table.loc["C(Discount)", "F"]), 2),
            "p": float(aov_table.loc["C(Discount)", "PR(>F)"]),
            "eta_sq": r(eta_sq, 4),
        },
        "spearman_discount_units": {"rho": r(spear_d.correlation, 3), "p": float(spear_d.pvalue)},
        "spearman_netprice_units": {"rho": r(spear_p.correlation, 3), "p": float(spear_p.pvalue)},
    },
    "regression_units": {
        "n": int(reg.nobs),
        "r_squared": r(reg.rsquared, 4),
        "adj_r_squared": r(reg.rsquared_adj, 4),
        "discount": coef_row(reg, "Discount"),
        "unit_price": coef_row(reg, "UnitPrice"),
        "effect_10pp": r(reg.params["Discount"] * 0.10, 3),
        "effect_30pp": r(reg.params["Discount"] * 0.30, 3),
    },
    "regression_revenue": {
        "n": int(reg_rev.nobs),
        "r_squared": r(reg_rev.rsquared, 4),
        "discount": coef_row(reg_rev, "Discount"),
        "unit_price": coef_row(reg_rev, "UnitPrice"),
        "effect_10pp": r(reg_rev.params["Discount"] * 0.10, 2),
        "effect_30pp": r(reg_rev.params["Discount"] * 0.30, 2),
    },
    "txn_seasonal_index": {month_names[m - 1]: r(txn_index.loc[m], 1) for m in range(1, 13)},
    "monthly": [
        {"month": row["YearMonth"], "orders": int(row["orders"]), "units": int(row["units"]), "revenue": r(row["revenue"], 2)}
        for _, row in monthly.iterrows()
    ],
}

# ---------------------------------------------------------------------------
# Figures
# ---------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(8.2, 4.4))
ax.plot(study.index, study["sales"], color=NAVY, linewidth=2.0)
ax.fill_between(study.index, study["sales"], color=NAVY, alpha=0.08)
ax.set_title("U.S. clothing-store sales, January 2023 to December 2025")
ax.set_ylabel("Millions of dollars")
ax.set_xlabel("")
fig.text(0.01, -0.02, "Source: U.S. Census Bureau via FRED series RSCCASN. Not seasonally adjusted.", fontsize=8, color=SLATE)
savefig(fig, "fig1_industry_trend.png")

fig, ax = plt.subplots(figsize=(8.2, 4.4))
colors = [RUST if v >= 110 else (TEAL if v <= 90 else NAVY) for v in seasonal_index.values]
ax.bar(month_names, seasonal_index.values, color=colors, width=0.72)
ax.axhline(100, color=SLATE, linewidth=1, linestyle="--")
ax.set_title("Seasonal index of clothing-store sales, 2023–2025")
ax.set_ylabel("Index (average month = 100)")
ax.tick_params(axis="x", rotation=45)
fig.text(0.01, -0.02, "Source: Author's calculation from FRED series RSCCASN. Index = month mean / grand mean × 100.", fontsize=8, color=SLATE)
savefig(fig, "fig2_seasonal_index.png")

fig, ax = plt.subplots(figsize=(8.2, 4.6))
ax.plot(y_hold.index, y_hold.values, color="black", linewidth=2.2, marker="o", label="Actual")
style = {
    "seasonal_naive": (SLATE, "--"),
    "holt_winters_additive": (GOLD, "-"),
    "holt_winters_multiplicative": (TEAL, "-"),
    "sarima": (NAVY, "-"),
}
for key, spec in candidates.items():
    ax.plot(y_hold.index, spec["pred"].values, color=style[key][0], linestyle=style[key][1], linewidth=1.6, label=spec["label"])
ax.set_title("Holdout forecasts against actual clothing-store sales, 2026")
ax.set_ylabel("Millions of dollars")
ax.legend(frameon=False, fontsize=8, ncol=2)
fig.text(0.01, -0.02, "Models estimated on January 2016–December 2025 and scored on January–November 2026.", fontsize=8, color=SLATE)
savefig(fig, "fig3_holdout.png")

fig, ax = plt.subplots(figsize=(8.2, 4.6))
hist = census.loc["2023-01-01":"2026-11-01", "sales"]
ax.plot(hist.index, hist.values, color=NAVY, linewidth=2.0, label="Actual")
ax.plot(horizon, plan_vals, color=RUST, linewidth=2.0, label="Planning forecast")
ax.fill_between(horizon, plan_lo, plan_hi, color=RUST, alpha=0.15, label="80 percent SARIMA band")
ax.set_title("Planning forecast, December 2026 to November 2027")
ax.set_ylabel("Millions of dollars")
ax.legend(frameon=False, fontsize=8)
fig.text(0.01, -0.04, interval_note, fontsize=8, color=SLATE)
savefig(fig, "fig4_planning_forecast.png")

fig, ax = plt.subplots(figsize=(7.6, 4.4))
regions_order = [row["region"] for row in region_rows]
rev_m = [row["revenue"] / 1e6 for row in region_rows]
ax.barh(regions_order[::-1], rev_m[::-1], color=NAVY)
ax.set_xlabel("Net revenue, millions of dollars")
ax.set_title("Garment revenue by region, 2023–2024")
fig.text(0.01, -0.02, "Source: Stratum synthetic retail file, Apparel and Footwear orders. Not a real firm.", fontsize=8, color=SLATE)
savefig(fig, "fig5_region_revenue.png")

fig, ax = plt.subplots(figsize=(7.6, 4.4))
labels = [row["label"] for row in disc_rows]
x = np.arange(len(labels))
w = 0.38
ax.bar(x - w / 2, [row["mean_units"] for row in disc_rows], width=w, color=NAVY, label="Mean units per order")
ax2 = ax.twinx()
ax2.bar(x + w / 2, [row["mean_revenue"] for row in disc_rows], width=w, color=GOLD, label="Mean revenue per order")
ax2.grid(False)
ax.set_xticks(x)
ax.set_xticklabels(labels)
ax.set_ylabel("Units")
ax2.set_ylabel("Dollars")
ax.set_title("Units and revenue per order by discount")
h1, l1 = ax.get_legend_handles_labels()
h2, l2 = ax2.get_legend_handles_labels()
ax.legend(h1 + h2, l1 + l2, frameon=False, fontsize=8, loc="upper left")
fig.text(0.01, -0.02, "Source: Stratum synthetic retail file, Apparel and Footwear. Discount is the fractional markdown.", fontsize=8, color=SLATE)
savefig(fig, "fig6_discount.png")

fig, ax = plt.subplots(figsize=(8.2, 4.4))
shares = by_store["cum_share"].to_numpy() * 100
ax.plot(np.arange(1, len(shares) + 1), shares, color=NAVY, marker="o", linewidth=2)
ax.axhline(80, color=RUST, linestyle="--", linewidth=1)
ax.set_xlabel("Stores, ranked by garment revenue")
ax.set_ylabel("Cumulative revenue share, percent")
ax.set_title("Concentration of garment revenue across 20 stores")
ax.set_xticks(range(1, 21))
fig.text(0.01, -0.02, "Source: Stratum synthetic retail file, Apparel and Footwear, 2023–2024.", fontsize=8, color=SLATE)
savefig(fig, "fig7_store_concentration.png")

fig, ax = plt.subplots(figsize=(8.2, 4.4))
# channel x category revenue
pivot = garment.pivot_table(index="ProductCategory", columns="Channel", values="Revenue", aggfunc="sum") / 1e6
pivot = pivot.reindex(["Apparel", "Footwear"])
xpos = np.arange(len(pivot.index))
ax.bar(xpos - 0.18, pivot["In-Store"], width=0.36, color=NAVY, label="In-store")
ax.bar(xpos + 0.18, pivot["Online"], width=0.36, color=TEAL, label="Online")
ax.set_xticks(xpos)
ax.set_xticklabels(pivot.index)
ax.set_ylabel("Net revenue, millions of dollars")
ax.set_title("Garment revenue by category and channel")
ax.legend(frameon=False)
fig.text(0.01, -0.02, "Source: Stratum synthetic retail file, 2023–2024. Not a real firm.", fontsize=8, color=SLATE)
savefig(fig, "fig8_category_channel.png")

results = {"census": census_block, "transactions": txn}
(OUT / "results.json").write_text(json.dumps(conv(results), indent=2))

print("WINNER", winner_key, score_table[winner_key])
print("SCORES")
for k, v in score_table.items():
    print(k, v)
print("SEASON", census_block["seasonal_index"])
print("YOY", census_block["yoy_2024"], census_block["yoy_2025"], "3y", census_block["three_year_change"])
print("MONTH F", census_block["month_regression"])
print("ADF", census_block["adf_level"], census_block["adf_seasonal_diff"])
print("SHORT", short_scores)
print("PLAN TOTAL", census_block["planning_total"])
print("LB", census_block["ljung_box"])
print("--- TXN ---")
print("n", n_orders, "rev", revenue_total, "units", units_total)
print("CAT", cat_rows)
print("CH", ch_rows)
print("REG", region_rows)
print("TYPE", type_rows)
print("DISC", disc_rows)
print("TESTS", txn["tests"])
print("REG U", txn["regression_units"])
print("REG R", txn["regression_revenue"])
print("TOP5", txn["top5_revenue_share"], txn["top_store"])
print("PROMO", txn["promo_order_share"], txn["promo_unit_share"], txn["promo_revenue_share"])
print("TXN SEASON", txn["txn_seasonal_index"])
print("wrote", OUT / "results.json")
