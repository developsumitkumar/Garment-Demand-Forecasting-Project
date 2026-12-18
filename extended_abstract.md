CENTER EXTENDED ABSTRACT

CENTER

CENTER SALES TRENDS AND DEMAND FORECASTING
CENTER IN APPAREL RETAIL

CENTER

CENTER [Student Name]
CENTER [Enrollment Number]
CENTER [Program Name]
CENTER [University Name]

CENTER

CENTER December 2026

PAGEBREAK
# Abstract

Garment manufacturers face seasonal and uneven demand. Without a data-driven view of which products, regions, and channels drive sales, they risk overstocking slow items and running short of fast ones. This study analyzes 36 months of U.S. clothing-store sales and 24 months of apparel and footwear orders in order to describe sales trends, to test the association of price and discount with units and revenue, and to forecast future demand for production and inventory planning.

The industry source is the U.S. Census Bureau series on clothing and clothing accessory store sales, not seasonally adjusted, distributed as FRED series RSCCASN. The descriptive window is January 2023 through December 2025. Forecasting models are estimated on January 2016 through December 2025 and scored on January through November 2026. The order source is the Stratum retail sales practice file, joined to its store table, and restricted to apparel and footwear from January 2023 through December 2024. The publisher describes that file as synthetic data. It is used as a worked ledger, not as the record of a named manufacturer.

Over the 36 months, clothing-store sales averaged 24,087.1 million dollars. Annual sales rose from 282,050 million dollars in 2023 to 299,896 million dollars in 2025. The within-year swing is much larger than that rise. The December seasonal index is 157.0, and the January index is 73.6. Calendar month accounts for 97.5 percent of the variation in the study window. A SARIMA(0, 1, 1)(1, 1, 1)12 model forecast January through November 2026 with a mean absolute percentage error of 1.26 percent, against 4.88 percent for a seasonal naive forecast. The planning forecast places December 2026 at 40,157.2 million dollars and January 2027 at 20,832.5 million dollars.

The order file contains 8,913 garment orders, 17,185 units, and 887,723.89 dollars of net revenue. Footwear contributes 53.28 percent of revenue from 38.18 percent of orders. In-store orders contribute 60.80 percent of revenue, while units per order do not differ by channel. Regional revenue totals differ, but order revenue does not differ significantly across regions. Discount is not associated with units sold. Discount is associated with lower revenue. Orders at a 30 percent discount have mean revenue about 24.70 percent below full-price orders, with almost the same mean units.

The design is descriptive and conclusive. Six hypotheses cover seasonality, region, channel, the unit effect of discount, the revenue effect of discount, and forecast accuracy against a seasonal naive benchmark. Industry sales are tested with a month regression. Order revenue, units, and discount are tested with nonparametric comparisons and with regressions that control for category, channel, region, list price, and month. Forecasts are judged on a holdout that was not used to estimate the models.

The study concludes that production and inventory should follow the seasonal calendar, that the forecast should be checked on months it did not see, and that mix and discount should be read from the ledger before goods are allocated or a price cut is treated as demand. Holiday goods should be finished before November, and January and February should be planned as trough months. A discount in the order file should be treated as a price decision, and as a possible clearance decision, until a firm’s own orders show that the discount adds units. The industry results are evidence about the published clothing-store series. The order results are evidence about the synthetic file and a method to be repeated on a firm’s own orders. The series is measured in current dollars, so the forecast is a revenue baseline rather than a unit baseline. That limit is carried into the recommendations.

PAGEBREAK
# Study Hypotheses

The study states six hypotheses. Each is tested at the 5 percent level, except the forecast comparison, which is decided by holdout error.

Hypothesis 1 concerns seasonality. The null hypothesis is that calendar month is not associated with monthly clothing-store sales in the 36-month window. The alternative is that calendar month is associated with those sales.

Hypothesis 2 concerns region. The null hypothesis is that the distribution of order revenue does not differ across the four regions in the order file. The alternative is that it does differ.

Hypothesis 3 concerns channel. The null hypothesis is that units per order do not differ between the in-store channel and the online channel. The alternative is that they differ.

Hypothesis 4 concerns discount and units. The null hypothesis is that discount is not associated with units sold after category, channel, region, list price, and month are taken into account. The alternative is that discount is associated with units sold.

Hypothesis 5 concerns discount and revenue. The null hypothesis is that discount is not associated with net revenue per order after the same controls. The alternative is that discount is associated with net revenue.

Hypothesis 6 concerns forecast accuracy. The null hypothesis is that the selected seasonal model does not have a lower holdout mean absolute percentage error than the seasonal naive forecast. The alternative is that its error is lower.

PAGEBREAK
# Literature Review

Apparel demand is difficult to plan because the selling season is short, the assortment is wide, and the shopper often decides at the point of purchase. Nenni, Giustiniano, and Pirolo (2013) reviewed fashion forecasting and organized the difficulty around short life cycles, short selling seasons, long replenishment lead times, volatile demand, and a large number of stock keeping units. They also noted that aggregate demand can be more predictable than the split of demand across styles. That distinction supports a study that forecasts the monthly market total and does not claim to have solved the style-level problem.

Fisher (1997) separated functional products, with stable demand, from innovative products, with unpredictable demand, and argued that the supply chain should match the demand pattern. Apparel contains both basic items and fashion items. Fisher, Hammond, Obermeyer, and Raman (1994) argued that firms facing uncertain demand can reduce the cost of being wrong by committing later and by keeping some capacity flexible. A seasonal baseline is still required, because fabric and capacity cannot all be left uncommitted until the season opens.

Christopher, Lowson, and Peck (2004) described fashion markets as short in cycle, volatile, and hard to predict, and they argued that a purely forecast-driven chain fits that market poorly. Bruce, Daly, and Towers (2004) found that textile and clothing chains often need both lean and agile practices, applied to different parts of the range. Abernathy, Dunlop, Hammond, and Weil (1999) documented lean retailing, in which replenishment follows point-of-sale information. Cachon and Swinney (2011) analyzed fast fashion as quick response combined with design that supports full-price selling. Caro and Gallien (2010) showed that store-level allocation remains a problem even after goods have been made. Lee, Padmanabhan, and Whang (1997) explained the bullwhip effect, in which order variation grows upstream, and they included price variation among its causes. A manufacturer that misreads a seasonal rise or a promotion as a new demand level will amplify that misreading in its own production orders.

The promotion literature is cautious about treating a discount as new demand. Blattberg, Briesch, and Fox (1995) concluded that temporary price cuts raise sales, but that much of the increase can come from switching and from pulling purchases forward. Gupta (1988) separated the effect of a promotion into timing, brand choice, and quantity. Jedidi, Mela, and Gupta (1999) and Pauwels, Hanssens, and Siddarth (2002) distinguished a short-run sales response from a lasting gain. The measurement implication is that units and revenue should both be reported, and that a discount should not be assumed to create volume.

Forecasting method follows the shape of the series. Holt (2004) and Winters (1960) provided exponential smoothing for trend and season. Box, Jenkins, Reinsel, and Ljung (2015) provided the ARIMA framework, including seasonal differences. Hyndman and Athanasopoulos (2021) recommend a seasonal naive benchmark for a seasonal series. Hyndman and Koehler (2006) recommend reporting more than one accuracy measure. Makridakis, Spiliotis, and Assimakopoulos (2020) showed, in the M4 competition, that holdout accuracy is the relevant test. Thomassey (2010) treated forecasting as a success factor in the clothing supply chain and listed seasonality, short histories, and volatile demand as the practical constraints.

The gap addressed by this study is a worked join of these strands. The literature supplies the seasonal diagnosis, the caution about promotions, and the holdout rule. It less often carries a public 36-month clothing series from a seasonal index through a checked forecast and then beside a ledger reading of category, region, channel, and discount. This study does that join, and it labels which source supports which conclusion.

PAGEBREAK
# Research Methodology

## Research Design

The design is descriptive and conclusive, and the price comparison is observational. The study measures trend, season, and mix, and it decides stated hypotheses by stated rules. Discounts, channels, and regions are not assigned by the researcher, so the discount result is an association. The design is quantitative and longitudinal. Industry questions use the month as the unit. Order questions use the order as the unit.

## Sampling Technique

No sample is drawn from either source. The industry analysis uses the published monthly values. The order analysis uses every apparel and footwear order in the file, 8,913 orders. The Census values are themselves survey estimates. The order file is synthetic and is not a probability sample of a real market. Results from the file describe the file.

## Data Collection

Both sources are secondary. The Census series was downloaded from FRED as RSCCASN on December 18, 2026. The order file and the store table were downloaded from the publisher on the same date and joined on the store identifier. No questionnaire was used. A confidential manufacturer ledger was not available, and none is invented in the report.

## Data Preparation

The industry series was checked for missing months. The study window, the estimation window, and the holdout were cut as described above. Annual totals were formed from the unadjusted months. The order file was restricted to apparel and footwear. Revenue was checked against units, list price, and discount, and the identity held apart from rounding to the cent. Orders were aggregated by category, region, channel, store type, store, discount, and month. High December values were retained, because the peak is the object of study.

## Data Analysis and Hypothesis Testing

The seasonal index is the mean of a calendar month divided by the mean of all 36 months, multiplied by 100. Hypothesis 1 is tested by a regression of monthly sales on month indicators. Hypothesis 2 is tested by the Kruskal-Wallis test on order revenue across regions. Hypothesis 3 is tested by the Mann-Whitney test on units per order by channel. Hypotheses 4 and 5 are tested by regressions with robust standard errors, controlling for list price, category, channel, region, and month. Means by discount level, a Kruskal-Wallis test, an analysis of variance, and Spearman correlations are reported beside the regressions.

Four forecasts are compared: seasonal naive, additive Holt-Winters, multiplicative Holt-Winters, and a seasonal ARIMA model chosen by Akaike’s criterion from a small grid. Accuracy on the holdout is measured by mean absolute error, root mean squared error, and mean absolute percentage error. The planning forecast refits the selected model through November 2026 and reports an 80 percent band. A Dickey-Fuller test and a Ljung-Box test support the model description. Calculations were carried out in Python and can be recomputed from the retained files.

PAGEBREAK
# Results

## Industry Trend and Season

Clothing-store sales averaged 24,087.1 million dollars a month from January 2023 through December 2025. The lowest month was January 2024, at 17,405 million dollars. The highest month was December 2025, at 39,105 million dollars. The coefficient of variation was 20.48 percent. Annual sales were 282,050 million dollars in 2023, 285,191 million in 2024, and 299,896 million in 2025. The increases were 1.11 percent and 5.16 percent. January through November 2026 sales were 5.01 percent above the same months of 2025.

The seasonal index is 73.6 in January, 80.4 in February, 95.0 in March, 93.2 in April, 103.9 in May, 95.0 in June, 98.3 in July, 104.6 in August, 89.5 in September, 96.0 in October, 113.4 in November, and 157.0 in December. December runs 57.0 percent above the average month. December sales are 2.13 times January sales on the index. November and December together account for about 22.5 percent of annual sales in each study year. The month regression has an R-squared of .975, and F(11, 24) = 85.80, p < .001. The null hypothesis of no seasonal association is rejected.

## Forecast

On the estimation sample, the level series does not reject a unit root, and the seasonally differenced series does reject it at the 5 percent level. The selected model is SARIMA(0, 1, 1)(1, 1, 1)12. On January through November 2026 its mean absolute error is 300.2 million dollars, its root mean squared error is 360.8 million dollars, and its mean absolute percentage error is 1.26 percent. The seasonal naive error is 4.88 percent. Multiplicative Holt-Winters errs by 4.78 percent, and additive Holt-Winters errs by 4.91 percent. The selected model beats the naive benchmark. Residual autocorrelation is not detected at lags 12 and 24. A Holt-Winters model fit on only the 36 study months errs by 4.27 percent on the same holdout. The short window reveals the season and does not match the longer estimation history.

The planning forecast for December 2026 through November 2027 totals 329,386.2 million dollars. December 2026 is forecast at 40,157.2 million dollars, with an 80 percent band from 37,493.1 to 42,821.4. January 2027 is forecast at 20,832.5 million dollars, with a band from 16,248.5 to 25,416.5. The band widens at longer horizons. Later months of 2027 should be planned as ranges and revised as new months are published.

## Category, Region, and Channel

Apparel accounts for 61.82 percent of orders and 46.72 percent of revenue. Footwear accounts for 38.18 percent of orders and 53.28 percent of revenue. Mean list price is 41.75 dollars for apparel and 78.12 dollars for footwear. A unit plan and a revenue plan therefore rank the two categories differently.

The Northeast accounts for 34.42 percent of garment revenue, the South for 27.11 percent, the Midwest for 19.93 percent, and the West for 18.54 percent. The Kruskal-Wallis test on order revenue across regions gives a p value of .234. The null hypothesis of no regional difference in order revenue is not rejected. Regional totals differ with the number of stores and with store type. Both flagship stores are in the Northeast. Flagship revenue per store is 83,353.04 dollars, against 48,123.24 dollars for standard stores and 31,989.85 dollars for outlets. The two flagships account for 18.78 percent of revenue. The top five stores account for 35.86 percent.

In-store orders account for 60.80 percent of revenue and online orders for 39.20 percent. Mean units are 1.920 in store and 1.941 online. Mean revenue is 99.62 dollars and 99.57 dollars. The Mann-Whitney test on units per order gives a p value of .460. The null hypothesis of no channel difference in units is not rejected. The channel difference in total revenue follows the difference in the number of orders.

## Price and Discount

Mean units are 1.914 at full price, 1.967 at 10 percent off, 1.887 at 20 percent off, and 1.994 at 30 percent off. Mean revenue is 106.17 dollars, 98.51 dollars, 81.68 dollars, and 79.95 dollars. Discounted orders are 40.09 percent of orders and 40.51 percent of units, but only 36.13 percent of revenue. The Kruskal-Wallis test on units by discount gives a p value of .068. The analysis of variance gives p = .097 and eta squared of .0007.

In the unit regression, the discount coefficient is 0.1448, t = 1.13, p = .260, with a 95 percent interval from -0.1070 to 0.3966. The null hypothesis that discount is unrelated to units is not rejected. In the revenue regression, the discount coefficient is -101.9938, t = -15.84, p < .001. A 10 percentage point discount is associated with 10.20 dollars less revenue per order. The null hypothesis that discount is unrelated to revenue is rejected. In this file, a deeper discount does not show a unit lift, and it does show a revenue loss.

## Interpretation

The industry results say that the planning problem is seasonal before it is a growth problem. A gradual rise of about 5 percent a year can be missed without disaster. A December peak that is more than twice the January trough cannot. The forecast result says that the seasonal shape is stable enough, on this series, for a checked model to track the following year closely. The order results say that totals can mislead. Category, region, and channel shares change meaning when they are read beside units, store type, and order counts. The discount result says that a price cut in this file gives away revenue and does not buy a detectable increase in units.

PAGEBREAK
# Recommendations

Production should be scheduled from the seasonal index, not from an annual total divided by 12. Holiday goods should be finished before November. January and February should be planned as trough months. The industry forecast should be used as a baseline, scaled to the firm’s own share, and revised when each new month is published. Near months can be committed more firmly than late-2027 months, whose bands are wide.

Capacity plans that are limited by minutes should follow units. Cash and assortment plans should follow revenue, and margin once cost is known. Shipments should follow stores and accounts. Region should be a reporting cut, not the only allocation key, because store type explains more of the revenue difference in this file than region does. Channel plans should share a unit forecast and should separate the stock point, because the typical order does not differ by channel.

A discount should not be entered in the demand forecast as extra units unless the firm’s own orders show a unit lift. In the practice file they do not. A markdown used to clear stock before the trough can still be rational, and it should be costed as a markdown. Safety stock should be larger in the peak months than in the trough months. Sales, production, and inventory should plan from one monthly baseline.

PAGEBREAK
# Implications of Theory and Practice

The results support a distinction that the fashion literature sometimes leaves implicit. Aggregate clothing sales are uneven within the year and regular across years. The seasonal index is almost unchanged from 2023 to 2025. That regularity is what makes a baseline forecast useful, even though style-level demand remains hard to predict. The unpredictability discussed by Nenni, Giustiniano, and Pirolo (2013) and by Christopher, Lowson, and Peck (2004) remains a style-level problem. The aggregate calendar is a separate planning object.

The discount result strengthens the caution in the promotion literature. A markdown is not evidence of demand. In this file it is evidence of a lower selling price. Practice should separate clearance pricing from volume pricing, and it should test the unit response before raising a production plan.

The forecast result supports the rule that a seasonal method must beat a seasonal naive benchmark on a holdout. Holt-Winters followed the shape of the year and still lost to the SARIMA model on this series. The short-window check supports a second practical rule. Thirty-six months are enough to measure the season. They were not enough, here, to match a model estimated on ten years. A firm with a short ledger should measure its own season and can borrow the industry shape when its history is too short for a stable seasonal model.

The limits of the study bound these implications. The industry series is retail sales in current dollars, not factory units. The order file is synthetic and has no cost or inventory field. The discount comparison is observational. The recommendations give the direction of the planning response. They do not compute an optimal production quantity, because the firm’s lead times and costs are not in the data.

The practical implication is a sequence. Measure the season. Forecast the next months and keep the range. Read mix by the measure that matches the constraint. Test the discount before calling it demand. Revise the forecast when the next month arrives. A sales record of 24 to 36 months is long enough to support that sequence. An annual total alone is not.
