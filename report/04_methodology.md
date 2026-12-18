PAGEBREAK
# Chapter 4. Research Methodology

## Research Design

The study uses a descriptive and conclusive design, with an observational comparison for price and discount. It is descriptive because the first task is to measure the level, the trend, the season, and the mix of sales. It is conclusive because the hypotheses are stated in advance and are accepted or rejected by stated decision rules. It is observational because discounts, channels, and regions are not assigned by the researcher. The discount result is therefore an association inside the order file. It is not the result of a randomized price experiment.

The design is quantitative. Every finding that supports a recommendation is tied to a count, a mean, a test statistic, or a forecast error. Qualitative judgment enters only in the recommendations, where the firm’s costs are not in the data and the action has to be stated as a planning rule.

The time dimension is longitudinal. The industry series is a monthly time series. The order file is a set of dated transactions that is also aggregated to months when the seasonal shape of the file is described. Cross-sectional comparisons are used for category, region, channel, store type, and discount.

## Population, Sampling, and the Unit of Analysis

The industry population is the set of monthly clothing and clothing accessory store sales published for the United States. The study does not draw a sample from that series. It uses the published monthly values. The Census Bureau produces those values from its retail surveys, so each published month is itself an estimate. For the purpose of this project, the published series is the population of observations under study.

The order-file population is the set of apparel and footwear orders in the Stratum retail sales file over the dates the file covers. Again, the study uses the full set of those orders rather than a sample. There are 8,913 such orders. Because the file is synthetic, the orders are not a probability sample of any real market. The tests reported for the file describe that file. They are not generalized to all garment retailers.

The unit of analysis differs by question. For trend, seasonality, and forecasting, the unit is the month. For mix, price, and discount, the unit is the order. Store and region totals are sums of orders. Using the order as the unit for the discount test is appropriate because discount is recorded on the order. Using the month as the unit for the forecast is appropriate because the production calendar in this study is monthly.

## Data Collection

Both sources are secondary. No questionnaire was administered, and no firm was asked to release a confidential ledger. Secondary data are appropriate here because the problem asks for 24 to 36 months of sales, and a published monthly series already covers that span with a documented definition.

The Census series was downloaded from FRED as series RSCCASN on December 18, 2026. The extract runs from January 1992 through November 2026. The order file and the store table were downloaded from the publisher on the same date. The store table was joined to the orders on the store identifier. Every order matched a store. No order was dropped for a missing region.

## Data Preparation

The industry series was checked for missing months. None were missing. The study window was cut as January 2023 through December 2025. The estimation window for forecasting was cut as January 2016 through December 2025. The holdout was cut as January 2026 through November 2026. Annual totals were formed by summing the 12 unadjusted monthly values. January through November totals were formed in the same way so that 2026, which is incomplete, could be compared with the same months of earlier years.

The order file was restricted to apparel and footwear. Dates were converted to calendar months. Discount was kept as a fraction and also labeled as 0 percent, 10 percent, 20 percent, and 30 percent. Net price was computed as list price multiplied by one minus the discount, as a check on the recorded revenue. Orders were then aggregated by category, region, channel, store type, store, discount, and month.

No outlier deletion was applied. A high December value is the phenomenon under study, not an error. A large order in the transaction file was retained, because the file’s unit quantities are small integers and there is no documented basis for calling a five-unit order an error.

## Variables

The industry outcome is monthly sales in millions of current dollars. The time variables are year and calendar month.

The order outcomes are units and net revenue. The explanatory fields are product category, region, channel, store type, list price, discount, and calendar month. Store identity is used for the concentration analysis. Floor area and opening year are available in the store table and are not used in the hypothesis tests, because the hypotheses concern demand mix and price rather than store productivity.

## Tools

The calculations were carried out in Python. The libraries used were pandas for preparation, SciPy for nonparametric tests, statsmodels for regression, unit-root tests, exponential smoothing, and SARIMA, and matplotlib for the figures. The same script produces the tables and the figures cited in Chapter 5. The script and the downloaded files are retained with the project so that the numbers can be recomputed.

## Techniques of Analysis

### Descriptive measures

The industry analysis reports the mean, the minimum, the maximum, the coefficient of variation, annual totals, and year-to-year percentage changes. The seasonal index for a calendar month is the mean sales of that month across 2023, 2024, and 2025, divided by the mean of all 36 months, multiplied by 100. An index of 100 is an average month. An index of 157 means that the month runs 57 percent above the average month.

The order analysis reports orders, units, revenue, shares, and means. Shares are used when the question is contribution. Means are used when the question is whether a typical order differs.

### Test of seasonality

Hypothesis 1 is tested by regressing the 36 monthly sales values on indicator variables for calendar month, with one month omitted as the reference. The joint F test of the month indicators is the decision statistic. A p value below .05 leads to rejection of the null hypothesis that month is unrelated to sales. The R-squared of the regression is reported as a measure of how much of the 36-month variation the calendar accounts for. The seasonal index is the descriptive companion of the test.

### Tests of region, channel, and category

Hypothesis 2 is tested with the Kruskal-Wallis test on order revenue across the four regions. The test is used because order revenue is skewed and because the hypothesis concerns a difference in distribution, not only a difference in means. A p value below .05 leads to rejection of the null.

Hypothesis 3 is tested with the Mann-Whitney test on units per order between the in-store channel and the online channel. The same test is reported for category revenue, as a supporting comparison between apparel and footwear. Channel and category shares of total revenue are reported separately, because a share can differ even when the typical order does not.

### Tests of discount and price

The discount comparison begins with means of units and revenue at each discount level. The Kruskal-Wallis test and a one-way analysis of variance are reported for units across the four discount levels. Eta squared is reported so that a statistically noticeable difference, if one appears, can be judged for size.

Hypothesis 4 is tested with a linear regression of units on discount, list price, category, channel, region, and calendar month. Standard errors are robust to heteroskedasticity. The decision statistic is the p value of the discount coefficient. Hypothesis 5 uses the same specification with net revenue as the outcome. A 95 percent confidence interval is reported for each discount coefficient. Spearman correlations of discount with units, and of net price with units, are reported as unadjusted companions.

The regression is an association model. Discount is not randomly assigned. If discounted orders differ from full-price orders in ways the controls do not capture, the coefficient can still be biased. The controls that the file allows are included. Cost, customer identity, and style are not available and cannot be controlled.

### Forecasting procedure

Four forecasts are compared.

The seasonal naive forecast sets each month equal to the same month one year earlier. It uses no estimated parameters. It is the benchmark.

Holt-Winters exponential smoothing is estimated in additive and multiplicative seasonal forms, each with an additive trend and a seasonal period of 12. Smoothing parameters are estimated by the software’s optimization. The two forms are compared by Akaike’s information criterion on the estimation sample.

A seasonal ARIMA model is chosen from a grid. The nonseasonal order uses one regular difference, with autoregressive and moving-average orders of 0 or 1. The seasonal order uses one seasonal difference, with seasonal autoregressive and moving-average orders of 0 or 1, and a period of 12. The order with the lowest Akaike criterion on January 2016 through December 2025 is retained. The grid is deliberately small. A larger grid would invite a closer fit to the history without a clear gain for a monthly planning forecast.

All four forecasts are then scored on January through November 2026. The scores are mean absolute error, root mean squared error, and mean absolute percentage error. The method with the lowest percentage error is used for the planning forecast. That choice is a holdout comparison among methods whose forms were fixed before the holdout was scored. It is not a further search over model orders on the holdout.

The planning forecast is produced by refitting the selected method on January 2016 through November 2026 and forecasting December 2026 through November 2027. An 80 percent prediction band is taken from the selected SARIMA model, refit on the same months. The band is reported so that later months, for which uncertainty is wider, are not planned as if the point forecast were certain.

A further check fits an additive Holt-Winters model on the 36 study months alone and scores it on the same 2026 holdout. The check asks whether the short window named in the problem statement is long enough to support a seasonal forecast, even if a longer history gives a better one.

### Residual and stationarity checks

The augmented Dickey-Fuller test is applied to the estimation series in levels and after a seasonal difference of 12. The Ljung-Box test is applied to the SARIMA residuals at lags 12 and 24. These checks support the model description. They do not replace the holdout.

## Decision Rules and Significance

A hypothesis test rejects its null hypothesis when the p value is below .05. Forecast hypothesis 6 is supported when the selected model’s holdout percentage error is lower than the seasonal naive error. Practical importance is discussed separately from statistical significance. With 8,913 orders, a small difference can produce a small p value. The report therefore gives the size of each difference in units, dollars, or percentage points, and it does not treat a small p value as proof that the difference matters for production.

## Reliability, Validity, and Reproducibility

Reliability of the industry series rests on the Census Bureau’s published methodology and on the use of a single downloaded extract. Reliability of the order results rests on the arithmetic identity between revenue and the price-discount formula, which was checked before any test was run. Validity of the industry conclusions is limited by the use of dollar sales rather than units, and by the gap between retail sales and factory orders. Validity of the order conclusions is limited by the synthetic origin of the file. Those limits are not repaired by a larger sample of the same synthetic orders. They are repaired only by repeating the order analysis on a real ledger.

Reproducibility is handled by retaining the source files, the analysis script, and the result file from which the chapter tables were taken. A reader who reruns the script on the same files should obtain the same seasonal indices, the same test statistics, and the same forecast errors, apart from trivial rounding.

## Ethical Considerations

The industry series is a public statistical release and contains no personal data. The order file is published as synthetic data and contains no real customer. The report does not name a real manufacturer, and it does not invent one. Where the problem statement asks for a company or dataset name, the dataset names are given: FRED series RSCCASN for the industry analysis, and the Stratum retail sales file for the order analysis. The certificate and declaration pages are left for the student’s own signature. No signature has been applied on the student’s behalf.
