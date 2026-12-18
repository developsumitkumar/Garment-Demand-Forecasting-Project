PAGEBREAK
# Chapter 5. Data Analysis and Interpretation

## Overview

This chapter reports the calculations in the order of the planning decision. It begins with the industry trend over the 36 study months. It then measures seasonality and tests Hypothesis 1. It compares the forecasts on the 2026 holdout and presents the planning forecast for December 2026 through November 2027. It then turns to the order file and reports category, region, channel, store, price, and discount. Each hypothesis is closed with a decision. The chapter ends by reading the industry results and the order results together, without pooling them into one dataset.

## Industry Trend, January 2023 to December 2025

Table 1 reports annual clothing-store sales and the January through November totals. Annual sales were 282,050 million dollars in 2023, 285,191 million dollars in 2024, and 299,896 million dollars in 2025. The rise was 1.11 percent from 2023 to 2024 and 5.16 percent from 2024 to 2025. Over the three years the annual total rose by 6.33 percent. The path is upward, and the pace is modest beside the within-year swing described in the next section.

TABLECAP Table 1 | Annual and January–November Clothing-Store Sales
| Period | Sales | Change |
| --- | --- | --- |
| Calendar 2023 | 282,050 | — |
| Calendar 2024 | 285,191 | 1.11% |
| Calendar 2025 | 299,896 | 5.16% |
| January–November 2023 | 244,797 | — |
| January–November 2024 | 248,095 | 1.35% |
| January–November 2025 | 260,791 | 5.12% |
| January–November 2026 | 273,867 | 5.01% |

Note. Sales are millions of current dollars. Source: U.S. Census Bureau, FRED series RSCCASN. Changes are percentage changes from the previous row of the same type.

The January through November comparison brings 2026 into the trend without waiting for December. Sales in those 11 months were 260,791 million dollars in 2025 and 273,867 million dollars in 2026, a rise of 5.01 percent. The market that the planning forecast must extend is therefore still growing at about the 2025 pace. A forecast that merely repeats last year would start from a level that the latest months have already left behind. That is one reason the seasonal naive forecast, reported later, is a useful benchmark and not the best planning number.

Figure 1 shows the 36 monthly values. The series does not wander without pattern. Each year repeats a low start, a rise into late spring, a softer September, and a sharp rise through November and December. The highest month in the window is December 2025, at 39,105 million dollars. The lowest is January 2024, at 17,405 million dollars. The highest month is more than twice the lowest month. A capacity plan built on the mean month of 24,087.1 million dollars would be far below December and far above January.

FIGURE fig1_industry_trend.png | Figure 1. U.S. clothing-store sales, January 2023 to December 2025. Sales are millions of current dollars, not seasonally adjusted. Source: U.S. Census Bureau, FRED series RSCCASN.

The coefficient of variation over the 36 months is 20.48 percent. That figure is a compact statement of uneven demand. It also mixes trend and season. The seasonal index separates the repeating monthly shape from the slower rise in the annual total.

## Seasonal Pattern

Table 2 reports the seasonal index. January is the trough, with an index of 73.6. February is next, at 80.4. December is the peak, with an index of 157.0. November is the second peak, at 113.4. August is the third, at 104.6. September, at 89.5, is the soft month between the late-summer rise and the holiday rise. May, at 103.9, is the spring month that clears the average.

TABLECAP Table 2 | Seasonal Index of Clothing-Store Sales, 2023–2025
| Month | Index | Position |
| --- | --- | --- |
| January | 73.6 | Trough |
| February | 80.4 | Below average |
| March | 95.0 | Near average |
| April | 93.2 | Near average |
| May | 103.9 | Above average |
| June | 95.0 | Near average |
| July | 98.3 | Near average |
| August | 104.6 | Above average |
| September | 89.5 | Below average |
| October | 96.0 | Near average |
| November | 113.4 | Peak season |
| December | 157.0 | Peak |

Note. Index = mean sales of the month in 2023–2025 divided by the mean of all 36 months, multiplied by 100. Source: Author’s calculation from FRED series RSCCASN.

December runs 57.0 percent above the average month. January runs 26.4 percent below it. December sales are 2.13 times January sales on the index. November and December together accounted for 22.47 percent of 2023 sales, 22.45 percent of 2024 sales, and 22.68 percent of 2025 sales. December alone accounted for 13.21 percent, 13.01 percent, and 13.04 percent of those three years. The peak is not a one-year accident. It is a stable share of the year.

FIGURE fig2_seasonal_index.png | Figure 2. Seasonal index of clothing-store sales, 2023–2025. The dashed line marks an average month. Source: Author’s calculation from FRED series RSCCASN.

The production meaning of Table 2 is direct. Goods that must be on the retail floor in November and December have to be finished before those months, which means cutting and sewing capacity has to be committed earlier still. Goods finished for a January delivery meet the trough, not the peak. A manufacturer that books fabric evenly across the year will be short of cloth before the holiday peak and long of cloth after it, unless finished stock is carried from the autumn into December and then deliberately run down.

Hypothesis 1 asked whether calendar month is associated with sales. The regression of the 36 monthly values on month indicators has an R-squared of .975 and an adjusted R-squared of .964. The joint test of the month indicators gives F(11, 24) = 85.80, p < .001. The null hypothesis H01 is rejected. Calendar month is associated with the level of clothing-store sales in the study window. The size of the association is the planning result. Month is not a minor control variable. It accounts for nearly all of the variation in these 36 observations.

## Stationarity and the Choice of Differences

The forecasting models are estimated on January 2016 through December 2025, so that each calendar month is observed 10 times. On that series, the augmented Dickey-Fuller statistic in levels is -1.332, with a p value of .614. The test does not reject a unit root in the level series. After a seasonal difference of 12 months, the statistic is -3.168, with a p value of .022. The seasonally differenced series is consistent with stationarity at the 5 percent level. The SARIMA grid therefore includes one seasonal difference, and it also includes one regular difference so that a drifting level can be removed. The result matches the visual pattern. The level of the market moves over the decade, and each month is tied to the same month a year earlier.

## Forecast Comparison on the 2026 Holdout

Table 3 reports holdout accuracy. The selected SARIMA model is SARIMA(0, 1, 1)(1, 1, 1)12. Its Akaike criterion on the estimation sample is 1,705.0, the lowest in the grid. The next two orders have criteria of 1,708.5 and 1,712.6. The multiplicative Holt-Winters model has a criterion of 1,815.5, and the additive form has a criterion of 1,821.8. The criterion already favors the SARIMA specification before the holdout is opened.

TABLECAP Table 3 | Forecast Accuracy on the 2026 Holdout
| Method | MAE | RMSE | MAPE |
| --- | --- | --- | --- |
| Seasonal naive | 1,188.7 | 1,211.9 | 4.88% |
| Holt-Winters, additive | 1,167.6 | 1,308.5 | 4.91% |
| Holt-Winters, multiplicative | 1,230.3 | 1,354.3 | 4.78% |
| SARIMA(0, 1, 1)(1, 1, 1)12 | 300.2 | 360.8 | 1.26% |

Note. Errors are computed on January through November 2026. MAE and RMSE are millions of dollars. Models other than the seasonal naive forecast were estimated on January 2016 through December 2025.

The SARIMA holdout error is 300.2 million dollars on mean absolute error, 360.8 million dollars on root mean squared error, and 1.26 percent on mean absolute percentage error. The seasonal naive error is 4.88 percent. The multiplicative Holt-Winters error is 4.78 percent, and the additive Holt-Winters error is 4.91 percent. All three benchmarks miss by nearly four times as much, in percentage terms, as the SARIMA model. Hypothesis 6 is supported. The selected seasonal model has a lower holdout percentage error than the seasonal naive forecast.

FIGURE fig3_holdout.png | Figure 3. Holdout forecasts against actual clothing-store sales, January to November 2026. Source: Author’s forecasts from FRED series RSCCASN.

Figure 3 shows why the percentage errors differ. The seasonal naive forecast and both Holt-Winters forecasts follow the shape of the year, which is why their errors are not large in absolute terms. They sit below or above the actual path for several months in a row. The SARIMA forecast stays close to the actual path. In March 2026 the actual value was 24,984 million dollars and the SARIMA forecast was 24,983.6 million dollars. In September 2026 the actual value was 23,571 million dollars and the forecast was 23,580.6 million dollars. The largest SARIMA miss in the holdout is February 2026, where the actual value was 20,874 million dollars and the forecast was 21,519.3 million dollars. Even that miss is small beside the seasonal swing from January to December.

The Ljung-Box statistic on the SARIMA residuals is 5.99 at lag 12, with a p value of .917, and 11.07 at lag 24, with a p value of .988. The test does not find leftover autocorrelation at those lags. The model has absorbed the dependence that the test examines. The holdout result is the stronger evidence, because a clean residual on the estimation sample does not guarantee a good forecast. In this case both checks point the same way.

The short-window check is less favorable, and it should be reported. An additive Holt-Winters model fit only on the 36 study months forecasts the 2026 holdout with a mean absolute percentage error of 4.27 percent. That error is lower than the seasonal naive error of 4.88 percent, so even 36 months contain a usable seasonal signal. It is still more than three times the SARIMA error of 1.26 percent. The problem statement asks for 24 to 36 months of analysis, and that span is enough to describe the season. It is a thin span on which to estimate a seasonal forecasting model. The planning forecast therefore uses the longer estimation history, while the description of the current market stays with the 36-month window.

## Planning Forecast, December 2026 to November 2027

The SARIMA model was refit through November 2026 and used to forecast the next 12 months. Table 9, placed with the planning discussion and repeated in Appendix C, reports the point forecast and the 80 percent band. The 12-month total is 329,386.2 million dollars. December 2026 is the peak month of the forecast, at 40,157.2 million dollars, with a band from 37,493.1 to 42,821.4 million dollars. January 2027 is the trough, at 20,832.5 million dollars, with a band from 16,248.5 to 25,416.5 million dollars.

TABLECAP Table 9 | Planning Forecast for Clothing-Store Sales
| Month | Point | Low 80% | High 80% |
| --- | --- | --- | --- |
| December 2026 | 40,157.2 | 37,493.1 | 42,821.4 |
| January 2027 | 20,832.5 | 16,248.5 | 25,416.5 |
| February 2027 | 22,314.9 | 16,404.8 | 28,225.0 |
| March 2027 | 26,219.8 | 19,230.9 | 33,208.6 |
| April 2027 | 25,716.8 | 17,794.6 | 33,638.9 |
| May 2027 | 28,683.4 | 19,927.0 | 37,439.9 |
| June 2027 | 26,122.8 | 16,604.8 | 35,640.7 |
| July 2027 | 27,433.8 | 17,211.0 | 37,656.7 |
| August 2027 | 28,773.9 | 17,891.7 | 39,656.1 |
| September 2027 | 24,957.4 | 13,453.6 | 36,461.3 |
| October 2027 | 26,976.6 | 14,883.1 | 39,070.1 |
| November 2027 | 31,197.0 | 18,541.2 | 43,852.7 |

Note. Values are millions of current dollars. The point forecast and the band are from SARIMA(0, 1, 1)(1, 1, 1)12, refit through November 2026.

FIGURE fig4_planning_forecast.png | Figure 4. Planning forecast of clothing-store sales, December 2026 to November 2027, with the 80 percent band. Source: Author’s forecast from FRED series RSCCASN.

The band widens as the horizon lengthens. The December 2026 band is relatively tight, because that month is close and the seasonal pattern is strong. By September 2027 the band runs from 13,453.6 to 36,461.3 million dollars around a point of 24,957.4. A production plan can treat December 2026 as a committed peak. It should treat the second half of 2027 as a range, and it should revise that range as each new Census month is published. The forecast is an industry baseline. A manufacturer’s own orders will sit above or below the industry path according to share, price point, and customer mix. The shape of the baseline is the part that should travel into the factory calendar.

## Order File: Category

The order analysis now turns to the synthetic file. The results describe 8,913 apparel and footwear orders. They are a worked reading of a ledger. They are not estimates for a named manufacturer.

Table 4 reports the category split. Apparel accounts for 5,510 orders, 61.82 percent of orders, and 10,653 units, 61.99 percent of units. Footwear accounts for 3,403 orders and 6,532 units. Revenue reverses the unit ranking. Footwear revenue is 472,969.67 dollars, 53.28 percent of garment revenue. Apparel revenue is 414,754.22 dollars, 46.72 percent. The reason is price. The average list price is 78.12 dollars for footwear and 41.75 dollars for apparel. Average discount is similar, 6.94 percent for footwear and 6.72 percent for apparel, so the revenue gap is not a discount gap.

TABLECAP Table 4 | Garment Orders by Category
| Category | Orders | Units | Revenue | Revenue share | Mean list price |
| --- | --- | --- | --- | --- | --- |
| Apparel | 5,510 | 10,653 | 414,754.22 | 46.72% | 41.75 |
| Footwear | 3,403 | 6,532 | 472,969.67 | 53.28% | 78.12 |

Note. Revenue is in dollars. Source: Stratum synthetic retail file, 2023–2024. Not a real firm.

The Mann-Whitney test on order revenue between the two categories rejects equality, with p < .001. A production plan that allocates capacity by units will favor apparel. A plan that allocates by revenue will favor footwear. Both plans can be right for different constraints. Cutting and sewing minutes may follow units. Cash and margin, if footwear margin is not lower, may follow revenue. The file has no minute standard and no margin, so the study reports both rankings and does not collapse them into one.

FIGURE fig8_category_channel.png | Figure 8. Garment revenue by category and channel, 2023–2024. Source: Stratum synthetic retail file. Not a real firm.

## Order File: Region and Store

Table 5 reports the regional split. The Northeast accounts for 305,582.43 dollars, 34.42 percent of garment revenue, from six stores. The South accounts for 240,654.14 dollars, 27.11 percent, also from six stores. The Midwest accounts for 176,887.40 dollars, 19.93 percent, from four stores. The West accounts for 164,599.92 dollars, 18.54 percent, from four stores. Revenue per store is highest in the Northeast, at 50,930.40 dollars, and lowest in the South, at 40,109.02 dollars.

TABLECAP Table 5 | Garment Orders by Region
| Region | Stores | Orders | Revenue | Share | Revenue per store |
| --- | --- | --- | --- | --- | --- |
| Northeast | 6 | 3,063 | 305,582.43 | 34.42% | 50,930.40 |
| South | 6 | 2,466 | 240,654.14 | 27.11% | 40,109.02 |
| Midwest | 4 | 1,755 | 176,887.40 | 19.93% | 44,221.85 |
| West | 4 | 1,629 | 164,599.92 | 18.54% | 41,149.98 |

Note. Revenue is in dollars. Source: Stratum synthetic retail file joined to the store table. Not a real firm.

FIGURE fig5_region_revenue.png | Figure 5. Garment revenue by region, 2023–2024. Source: Stratum synthetic retail file. Not a real firm.

Hypothesis 2 asked whether order revenue differs across regions. The Kruskal-Wallis statistic is 4.27, with a p value of .234. The null hypothesis H02 is not rejected. The typical order does not differ significantly across regions. The regional totals still differ, and the difference is largely a difference in the number of stores and in store type. Both flagship stores are in the Northeast. Flagship revenue per store is 83,353.04 dollars. Standard stores average 48,123.24 dollars. Outlets average 31,989.85 dollars. A regional ranking that ignores store type will credit the Northeast with a demand advantage that the order-level test does not support.

The store ranking makes the same point at the door level. The Newark flagship records 83,374.39 dollars, 9.39 percent of garment revenue. The Boston flagship records 83,331.68 dollars, also 9.39 percent. Together the two flagships account for 18.78 percent of revenue from 2 of 20 stores. The top five stores account for 35.86 percent. The lowest store, the Newark outlet, accounts for 3.22 percent. Figure 7 shows the cumulative share. The curve rises quickly and then flattens. A replenishment plan that ships equal quantities to every store would overstock the outlets and understock the flagships.

FIGURE fig7_store_concentration.png | Figure 7. Cumulative share of garment revenue across 20 stores, ranked from highest revenue to lowest. Source: Stratum synthetic retail file. Not a real firm.

Store type also changes the reading of the channel, because online orders in this file are still attached to a store identifier. The study does not split online revenue by the store’s region in the hypothesis tests. The regional test is a test of orders as recorded. A manufacturer with a true ship-from region for online orders should repeat the regional cut on that field.

## Order File: Channel

Table 6 reports the channel split. In-store orders number 5,418 and produce 539,718.23 dollars, 60.80 percent of revenue. Online orders number 3,495 and produce 348,005.66 dollars, 39.20 percent. Mean units are 1.920 in store and 1.941 online. Mean revenue is 99.62 dollars in store and 99.57 dollars online. The channel shares of revenue follow the channel shares of orders. They do not follow a difference in basket size.

TABLECAP Table 6 | Garment Orders by Channel
| Channel | Orders | Units | Revenue | Revenue share | Mean units | Mean revenue |
| --- | --- | --- | --- | --- | --- | --- |
| In-store | 5,418 | 10,402 | 539,718.23 | 60.80% | 1.920 | 99.62 |
| Online | 3,495 | 6,783 | 348,005.66 | 39.20% | 1.941 | 99.57 |

Note. Revenue is in dollars. Source: Stratum synthetic retail file. Not a real firm.

Hypothesis 3 asked whether units per order differ by channel. The Mann-Whitney statistic is 9,386,780, with a p value of .460. The null hypothesis H03 is not rejected. Units per order do not differ between the two channels. The operational implication is that online demand in this file is additional order volume, not a different kind of basket. Inventory still has to be positioned differently, because an online order is fulfilled from a different stock point than a store sale. The quantity per order, however, does not justify a separate unit forecast for the two channels.

## Order File: Discount and Price

Table 7 reports the discount comparison. Full-price orders are 5,340 of the 8,913 orders, 59.91 percent. Orders at 10 percent off are 20.09 percent, orders at 20 percent off are 12.04 percent, and orders at 30 percent off are 7.95 percent. Mean units are 1.914 at full price, 1.967 at 10 percent, 1.887 at 20 percent, and 1.994 at 30 percent. The unit means do not rise steadily with the discount. The 20 percent orders have the lowest mean units. The 30 percent orders have mean units 4.18 percent above the full-price mean.

Mean revenue moves in the other direction. It is 106.17 dollars at full price, 98.51 dollars at 10 percent, 81.68 dollars at 20 percent, and 79.95 dollars at 30 percent. Revenue per order at 30 percent is 24.70 percent below revenue per order at full price. Discounted orders are 40.09 percent of orders and 40.51 percent of units, but only 36.13 percent of revenue. The discount buys a similar share of units and a smaller share of revenue.

TABLECAP Table 7 | Units and Revenue by Discount
| Discount | Orders | Order share | Mean units | Mean revenue |
| --- | --- | --- | --- | --- |
| 0% | 5,340 | 59.91% | 1.914 | 106.17 |
| 10% | 1,791 | 20.09% | 1.967 | 98.51 |
| 20% | 1,073 | 12.04% | 1.887 | 81.68 |
| 30% | 709 | 7.95% | 1.994 | 79.95 |

Note. Mean revenue is dollars per order. Source: Stratum synthetic retail file. Not a real firm.

FIGURE fig6_discount.png | Figure 6. Mean units and mean revenue per order by discount. Source: Stratum synthetic retail file. Not a real firm.

The unadjusted tests agree with the flat unit pattern. The Kruskal-Wallis statistic for units across discount levels is 7.12, with a p value of .068. The analysis of variance gives F = 2.11, p = .097, and eta squared of .0007. The Spearman correlation between discount and units is .015, with a p value of .147. The Spearman correlation between net price and units is -.010, with a p value of .339. None of these results supports a unit response to price in this file.

Hypothesis 4 is the controlled test. In the regression of units on discount, list price, category, channel, region, and month, the discount coefficient is 0.1448, with a robust standard error of 0.1285, t = 1.13, and p = .260. The 95 percent confidence interval runs from -0.1070 to 0.3966. A 10 percentage point higher discount is associated with 0.014 additional units per order, and a 30 percentage point higher discount with 0.043 additional units. Both quantities are small, and the interval includes zero. The regression R-squared is .0035. The null hypothesis H04 is not rejected. Discount is not associated with units sold after the controls.

Hypothesis 5 uses revenue as the outcome. The discount coefficient is -101.9938, with a robust standard error of 6.4386, t = -15.84, and p < .001. The 95 percent confidence interval runs from -114.6132 to -89.3743. A 10 percentage point discount is associated with 10.20 dollars less revenue per order. A 30 percentage point discount is associated with 30.60 dollars less. The list-price coefficient is 1.7472, p < .001. The revenue regression R-squared is .2983. The null hypothesis H05 is rejected. Discount is associated with lower order revenue.

The joint reading of Hypotheses 4 and 5 is the commercial result. In this file, a deeper discount does not produce a detectable rise in units, and it does produce a clear fall in revenue. A manufacturer or a retail customer who defends a 30 percent markdown as a volume action would not find support in these orders. A markdown used to clear stock before a trough month could still be rational, but that defense is about avoiding leftover inventory. It is not about creating demand. Because the file is synthetic, the numerical coefficients should not be copied into a real price list. The test itself should be copied. A firm should estimate the same two equations on its own orders before it builds a production increase on a planned discount.

## Seasonality Inside the Order File

The order file covers only two years, so its seasonal index is thinner than the Census index. It is still worth a look, because a manufacturer’s ledger will usually be shorter than the industry series. In the file, the December revenue index is 134.1 and the November index is 126.4. January is 81.8 and February is 80.9. The peak and the trough fall in the same months as in the Census series, although the December peak is less extreme. The agreement is useful as a check on the planning calendar. It is not an independent confirmation of the Census index, because the order file is synthetic and was built with a seasonal pattern of its own. The Census index remains the industry evidence. The file index shows that a 24-month ledger can still reveal the same planning months.

## Hypothesis Summary

Table 8 collects the decisions. Two hypotheses are rejected in the direction of a real association: month and industry sales, and discount and order revenue. The forecast comparison supports the selected model over the seasonal naive benchmark. Three hypotheses are not rejected: region and order revenue, channel and units, and discount and units. The non-rejections are findings. They say that, in this file, the typical order does not change with region, channel, or discount, even though totals and revenue do change for other reasons.

TABLECAP Table 8 | Hypothesis Tests
| Hypothesis | Test | Statistic | p | Decision |
| --- | --- | --- | --- | --- |
| H1 Month and sales | Month regression | F = 85.80 | < .001 | Reject null |
| H2 Region and revenue | Kruskal-Wallis | 4.27 | .234 | Do not reject |
| H3 Channel and units | Mann-Whitney | See text | .460 | Do not reject |
| H4 Discount and units | Robust regression | t = 1.13 | .260 | Do not reject |
| H5 Discount and revenue | Robust regression | t = -15.84 | < .001 | Reject null |
| H6 Forecast accuracy | Holdout MAPE | 1.26% vs 4.88% | — | Model beats naive |

## Reading the Two Sources Together

The industry series and the order file answer different halves of the problem, and they meet in the planning calendar. The industry series says that demand is seasonal, that December is the peak, that January is the trough, and that a SARIMA forecast can track the next year closely enough to book capacity. The order file says that category rankings change when the measure changes from units to revenue, that regional totals can mislead if store type is ignored, that channel totals can mislead if order counts are ignored, and that a discount can reduce revenue without adding units. A manufacturer that uses only the industry forecast will time production correctly and may still ship the wrong mix. A manufacturer that uses only a short ledger may see the mix and still miss the industry peak. The recommendations in Chapter 6 keep both readings in force.
