PAGEBREAK
# Chapter 6. Findings, Recommendations, and Conclusion

## Findings Against the Objectives

The first objective was to describe the level and the trend of clothing-store sales over 36 months. Sales averaged 24,087.1 million dollars a month. Annual sales rose from 282,050 million dollars in 2023 to 299,896 million dollars in 2025, an increase of 6.33 percent. The rise continued into 2026. January through November sales were 5.01 percent above the same months of 2025. The market is growing, and the growth is gradual.

The second objective was to measure seasonality. December is the peak, with a seasonal index of 157.0. January is the trough, with an index of 73.6. November and December together account for about 22.5 percent of annual sales in each of the three study years. Calendar month accounts for 97.5 percent of the variation in the 36-month window, and the month test rejects the null hypothesis of no seasonal association. Uneven demand is the dominant feature of the series.

The third objective was to examine mix in the order file. Footwear produces more revenue than apparel, while apparel produces more units. In-store orders produce 60.80 percent of revenue because there are more of them, not because the typical order is larger. Regional revenue totals differ, and the order-level test does not find a significant regional difference in revenue. Store type separates the doors more clearly than region does. Two flagship stores produce 18.78 percent of revenue.

The fourth objective was to test price and discount. Discount is not associated with units after controls. Discount is associated with lower revenue. A 30 percent discount corresponds to about 24.70 percent lower revenue per order than a full-price order, with almost the same units. List price is strongly associated with revenue and is not associated with units in the unit regression.

The fifth objective was to forecast and to compare methods. SARIMA(0, 1, 1)(1, 1, 1)12 forecast the 2026 holdout with a mean absolute percentage error of 1.26 percent. The seasonal naive forecast erred by 4.88 percent. The planning forecast places December 2026 at 40,157.2 million dollars and January 2027 at 20,832.5 million dollars. The 12-month total from December 2026 through November 2027 is 329,386.2 million dollars.

The sixth objective was to turn these results into planning guidance. The recommendations below do that. They are written for a garment manufacturer that sells into a seasonal clothing market. They are not a substitute for the manufacturer’s own cost data.

## Recommendations for Production and Inventory

### Build the factory calendar around the seasonal index

The production calendar should not divide annual volume by 12. December demand in the industry series runs 57 percent above the average month, and January demand runs 26 percent below it. Fabric booking, cutting, and sewing for the holiday peak should be scheduled so that finished goods are available before November. January and February should be planned as trough months, with lower finished-goods targets and with maintenance, sampling, and training placed in those weeks where the order book allows it. September is a secondary soft month, with an index of 89.5, and it should not be staffed as if it were August or October.

### Use the forecast as a baseline, and revise it monthly

The planning forecast gives a point and a range for each of the next 12 months. December 2026 can be treated as a near-term commitment, because the holdout error was small and the December band is relatively narrow. Months later in 2027 should be treated as ranges. When the next Census month is published, the model should be refit and the remaining horizon should be replaced. A manufacturer should also scale the industry baseline to its own share. If the firm’s orders have historically been a stable fraction of the market, that fraction can be applied to the monthly forecast. If the fraction is not stable, the firm should forecast its own orders with the same method and use the industry forecast as a check on the seasonal shape.

### Separate unit plans from revenue plans

Apparel and footwear do not rank the same way on units and on revenue. A cutting plan that follows units will put more load on apparel. A revenue plan will put more weight on footwear. The firm should keep both rankings in the monthly review. Capacity constraints that are measured in minutes should follow units and standard minutes. Cash and assortment investment should follow revenue and margin, once margin is known from the firm’s own cost records.

### Do not read a regional total as a regional demand rate

In the order file, regional revenue differs and order revenue does not. The Northeast total is raised by the presence of both flagship stores. A manufacturer shipping to retail customers should allocate by store or by account, and should use region as a reporting cut rather than as the only allocation key. Equal shipments to every door will miss the concentration shown in the store ranking. The top five stores in the file account for 35.86 percent of revenue. Those doors need a higher availability target in the peak months.

### Treat channel as a fulfillment difference

Units per order do not differ by channel in the file, and mean revenue per order is almost identical. The channel difference that matters for inventory is the stock point. In-store demand has to be in the store before the shopper arrives. Online demand can be held in a fulfillment location, but it still has to be available in the peak weeks. The forecast of units can be shared across channels. The positioning of stock cannot.

### Judge discounts by revenue, and do not assume a unit lift

The order file does not support a production increase justified by a planned discount. Units do not rise with the discount, and revenue falls. A discount can still be used to clear goods that would otherwise remain after the peak, especially before January. That clearance decision should be costed as a markdown. It should not be entered in the demand forecast as extra units. A firm with its own ledger should re-estimate the unit equation and the revenue equation before changing price policy. If its own data show a real unit lift, the production plan can respond to that lift. The present file does not show one.

### Hold seasonal stock deliberately, and size the buffer to the peak

Seasonal inventory is justified when capacity cannot follow the December peak. The firm should decide, from its own overtime and holding costs, how much of the peak to build ahead and how much to cover with flexible capacity. The buffer around that plan should be larger in November and December than in January and February. A single safety-stock quantity for every month will be wrong in both directions. The forecast band is a guide to uncertainty. It is not itself a safety-stock formula, because the band is an industry band in dollars and the firm’s stock is held in units.

### Keep one demand number for the planning meeting

Sales, production, and inventory should work from the same monthly baseline, the same mix table, and the same discount reading. A forecast that lives only in a spreadsheet, while the factory follows last year’s shipments, will not change the stockout or the markdown. The tables in this report are arranged so that they can be replaced, month by month, with the firm’s own figures.

## Implications for Theory and Practice

The findings sit comfortably with the literature reviewed in Chapter 3, and they also qualify it. Fisher’s distinction between stable and unstable demand is visible in the industry series in a particular way. Aggregate clothing sales are unstable within the year and quite regular across years. The seasonal index barely changes from 2023 to 2025. That regularity is what makes a seasonal baseline useful, even though fashion demand is often described as unpredictable. The unpredictability emphasized by Nenni and by Christopher, Lowson, and Peck remains real at the style level. The present results say that the aggregate calendar is a separate object, and that it can be forecast.

The discount result is consistent with the caution in the promotion literature. Blattberg, Briesch, and Fox warned that a sales response to a promotion is not the same as new consumption. In the order file the caution is stronger. There is no detectable unit response at all, and the revenue response is negative. Practice should not treat a markdown as evidence of demand. Theory should continue to separate clearance pricing from volume pricing.

The forecast result supports the textbook advice to beat a seasonal naive benchmark on a holdout. Holt-Winters followed the shape of the year and still lost to SARIMA by a wide margin on this series. A method that looks seasonal is not automatically the best seasonal method. The short-window check also supports a practical distinction. Thirty-six months are enough to measure the season. They are not enough, on this series, to match a model estimated on ten years. Firms with short ledgers should still measure their season, and they should borrow the industry shape when their own history is too short to estimate a stable seasonal model.

For practice, the implication is a planning sequence rather than a single number. Measure the season. Forecast the next months and keep the range. Read mix by the unit that matches the constraint. Test the discount before calling it demand. Revise when the next month arrives. That sequence is available to a manufacturer whether or not it adopts the specific SARIMA order used here.

## Limitations

The industry series is retail sales in current dollars. It is not factory output, and it is not unit demand. Inflation and price mix can move the series even when units do not. The advance values for recent months can be revised. The forecast inherits those limits.

The order file is synthetic. Its category, region, channel, and discount patterns are properties of a practice dataset. They demonstrate a method. They do not estimate the behavior of shoppers in a real market. The file also lacks cost, margin, style, size, and inventory. Profit and stockouts cannot be measured in it.

The discount analysis is observational. Even on a real ledger, a regression of this form would show association. A price experiment would be needed for a causal estimate.

The forecasting grid was small, and the holdout was 11 months. A different holdout year could rank the methods differently. The holdout used here is the most recent year available, which is the relevant test for a forecast made at the end of 2026.

The study does not include the manufacturer’s lead times or costs. The recommendations state the direction of the planning response. They do not compute an optimal production quantity.

## Suggestions for Further Work

A firm-level study should repeat the order analysis on a real ledger with style, size, cost, and inventory. The same hypotheses can be retained. A unit series, if the Census or a trade source publishes one, should be set beside the dollar series so that price and quantity can be separated. A longer forecast study should roll the holdout forward year by year, so that the ranking of methods is not tied to 2026 alone. Style-level forecasting should be added only after the aggregate baseline is in place, because the literature is clear that style demand is the harder problem and that a short history per style needs a different method.

## Conclusion

Garment manufacturers face seasonal and uneven demand. This study measured that demand in 36 months of U.S. clothing-store sales and read mix, price, and discount in 24 months of apparel and footwear orders. The industry series rises gradually and swings sharply within the year. December is the peak. January is the trough. A seasonal ARIMA model forecast the following year with a mean absolute percentage error of 1.26 percent, well below a seasonal naive benchmark. In the order file, revenue rankings differ from unit rankings, regional and channel totals need to be read beside store type and order counts, and discounts reduce revenue without a detectable rise in units.

The planning conclusion follows from those results. Production and inventory should be timed to the season, forecast with a method that has been checked on months it did not see, and corrected for mix before goods are allocated to regions, stores, and channels. A discount should be treated as a price decision, and as a possible clearance decision, until the firm’s own orders show that it adds units. Used in that way, a sales record of 24 to 36 months is long enough to change the production plan. Used as an annual total alone, it is not.
