CENTER VIVA PREPARATION

CENTER

CENTER SALES TRENDS AND DEMAND FORECASTING
CENTER IN APPAREL RETAIL

CENTER

CENTER [Student Name]

PAGEBREAK
# Note on the Official Viva

The project instructions state that five descriptive viva questions will be released after the project work is uploaded, and that those questions must be answered before submission is complete. The five questions below are preparation questions drawn from this study. They are not a substitute for the official questions. When the official questions appear, answer those questions in your own words, using the figures in the project report.

# Question 1

Why did the study use the not-seasonally-adjusted clothing-store series, and what does the seasonal pattern imply for production?

The study uses FRED series RSCCASN, which is U.S. clothing and clothing accessory store sales, not seasonally adjusted. A seasonally adjusted series is built to remove the repeating monthly pattern so that the underlying trend is easier to see. The planning problem in this project is that repeating pattern. A manufacturer has to decide how much to make for December and how much to hold back for January. An adjusted series would hide the peak and the trough that those decisions follow.

Over January 2023 through December 2025, the December seasonal index is 157.0 and the January index is 73.6. December sales are 2.13 times January sales on that index. November and December together account for about 22.5 percent of annual sales in each of the three years. Calendar month accounts for 97.5 percent of the variation in the 36-month window, and the month test rejects the hypothesis that month is unrelated to sales. The production implication is that the factory calendar should not divide annual volume by 12. Goods for the holiday peak have to be finished before November. January and February should be planned as trough months.

# Question 2

How was the demand forecast built, and why was one method preferred?

Four forecasts were compared. The seasonal naive forecast sets each month equal to the same month one year earlier. Holt-Winters exponential smoothing was estimated with additive seasonality and with multiplicative seasonality. A seasonal ARIMA model was chosen by Akaike’s criterion from a small grid. The models other than the naive forecast were estimated on January 2016 through December 2025. A longer history was used for estimation because 36 months are a thin sample for a seasonal model, even though 36 months are enough to describe the current season.

Accuracy was scored once on January through November 2026, which the models were not allowed to see. The selected model, SARIMA(0, 1, 1)(1, 1, 1)12, had a mean absolute percentage error of 1.26 percent. The seasonal naive error was 4.88 percent. The two Holt-Winters errors were 4.91 percent and 4.78 percent. The SARIMA model was preferred because it had the lowest holdout error, not because it fitted the history more closely. A Holt-Winters model fit on only the 36 study months erred by 4.27 percent. That check shows that the short window contains a seasonal signal and that the longer history produces the better forecast.

The planning forecast refits the selected model through November 2026. December 2026 is forecast at 40,157.2 million dollars. January 2027 is forecast at 20,832.5 million dollars. The 80 percent band widens at longer horizons, so later months of 2027 should be planned as ranges and revised when new months are published.

# Question 3

What did the study find about region, channel, and category, and why can a sales total mislead a production plan?

In the order file, apparel accounts for 61.82 percent of orders and 46.72 percent of revenue. Footwear accounts for 38.18 percent of orders and 53.28 percent of revenue, because its average list price is higher. A plan that follows units will load more work onto apparel. A plan that follows revenue will give more weight to footwear. Both rankings are needed, because capacity in minutes follows units and cash follows revenue.

Regional revenue totals differ. The Northeast accounts for 34.42 percent of garment revenue. The Kruskal-Wallis test on order revenue across regions has a p value of .234, so the study does not reject the hypothesis that order revenue is the same across regions. The Northeast total is raised by store count and by store type. Both flagship stores are in the Northeast, and flagship revenue per store is much higher than outlet revenue per store. The two flagships account for 18.78 percent of revenue. A regional total can therefore be mistaken for a regional demand rate.

In-store orders account for 60.80 percent of revenue and online orders for 39.20 percent. Mean units and mean revenue per order are almost the same in the two channels, and the channel test on units has a p value of .460. The channel difference in the total follows the number of orders. Inventory still has to sit in different places for a store sale and an online sale. The quantity per order does not justify a separate unit forecast for the two channels.

# Question 4

What was the effect of discount on units and on revenue, and how should a manufacturer use that result?

Discount in the order file takes four values: 0, 10, 20, and 30 percent. Mean units are 1.914 at full price and 1.994 at a 30 percent discount. The unit means do not rise steadily. Orders at 20 percent off have the lowest mean units. Mean revenue falls from 106.17 dollars at full price to 79.95 dollars at a 30 percent discount, a decline of about 24.70 percent. Discounted orders are 40.09 percent of orders and 40.51 percent of units, but only 36.13 percent of revenue.

The controlled regression of units on discount, with category, channel, region, list price, and month included, gives a discount coefficient of 0.1448 and a p value of .260. The study does not reject the hypothesis that discount is unrelated to units. The same specification with revenue as the outcome gives a discount coefficient of -101.9938 and a p value below .001. A 10 percentage point discount is associated with about 10.20 dollars less revenue per order.

The planning use of the result is limited by the source. The order file is synthetic, so the coefficients are not a price elasticity for a real brand. The method should be repeated on the manufacturer’s own orders. On this file, a discount should not be entered in the demand forecast as extra units. A markdown can still be used to clear stock before a trough month, and it should be costed as a markdown rather than treated as new demand.

# Question 5

What are the main limitations of the study, and what should a garment manufacturer do with the findings?

The industry series is retail sales in current dollars. It is not factory output, and it is not a unit series. A rise in dollar sales can include a rise in price. Recent months can be revised. The forecast is an industry baseline in dollars. A manufacturer has to scale it to its own share, or forecast its own orders with the same method and use the industry forecast as a check on the seasonal shape.

The order file is a published synthetic practice dataset. Its publisher states that it does not represent a real company. The category, region, channel, and discount results describe that file. They show how a ledger should be read. They do not describe the shoppers of a named manufacturer. The file also has no cost, margin, style, size, or inventory field, so profit and stockouts cannot be measured. The discount comparison is observational, not a randomized price experiment.

Within those limits, the findings support a planning sequence. Measure the season. Forecast the next months and keep the range. Read mix by the measure that matches the constraint. Test the discount before calling it demand. Revise the forecast when the next month arrives. Production and inventory decisions improve when the 24 to 36 months of sales are read as a seasonal record, a mix record, and a checked forecast, rather than as one annual total.
