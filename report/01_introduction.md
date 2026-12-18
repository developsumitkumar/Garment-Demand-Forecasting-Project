PAGEBREAK
# Chapter 1. Introduction

## Background of the Study

A garment manufacturer does not sell only to the final shopper. It sells into a chain of wholesalers, retailers, brand owners, and online platforms, and each of those buyers places orders against an expectation of demand. When that expectation is wrong, the error lands on the factory floor and in the warehouse. Cloth is cut, trims are purchased, and capacity is reserved weeks or months before the selling season. If the forecast is high, finished goods sit unsold and are later marked down. If the forecast is low, the manufacturer misses the weeks in which the customer is actually willing to buy. Both errors are costly, and in apparel they are made more costly by the calendar. Demand is not spread evenly across the year. A production plan that treats every month as an average month will overbuild the trough and underbuild the peak.

The commercial problem is therefore not only "how much will we sell next year." It is also "which months, which product groups, which regions, and which channels will carry that demand," and "what happens to units and revenue when price is cut." A manufacturer that knows only an annual total still has to decide how much to make for December and how much to hold back for January. A manufacturer that sees a rise in units during a promotion still has to ask whether the promotion added volume or merely gave away price. These are planning questions, and they can be answered only with a record of sales over enough months to show both the trend and the season.

Fashion demand is widely described as hard to forecast because styles are short-lived, assortments are wide, and shoppers often decide at the point of purchase (Nenni, Giustiniano, & Pirolo, 2013). That description is accurate at the level of a single style. It does not remove the need to forecast. Even when a particular color or size is uncertain, the aggregate seasonal pattern of clothing sales can be stable enough to guide capacity, fabric booking, and finished-goods targets. The practical task is to separate the part of demand that repeats from the part that does not, and to measure whether price actions change the quantity sold or only the revenue collected.

This study takes that practical task as its subject. It uses 36 months of published clothing-store sales to describe the industry demand that garment manufacturers ultimately serve, and it uses 24 months of order records to show how product category, region, channel, price, and discount appear in a sales ledger. The industry series is real. The order file is a published synthetic practice dataset, and the report says so wherever those orders are discussed. The combination is deliberate. A public industry series can support a genuine forecast. A ledger with product, region, channel, and discount fields can show the method a manufacturer should apply to its own orders. The two sources answer different parts of the same planning problem.

## Statement of the Problem

Garment manufacturers face seasonal and uneven demand. Without a data-driven view of which products, regions, and channels drive sales, they risk overstocking slow items and running short of fast ones. This study analyzes 36 months of clothing-store sales from the U.S. Census Bureau, together with 24 months of apparel and footwear orders from the Stratum retail sales file, to find sales trends and the effect of pricing and discounts, and to forecast future demand so production and inventory decisions can be better planned.

The problem has an operational core. Overstocking ties up cash in cloth, labor, and finished goods, and it usually ends in a markdown that recovers only part of the cost. A stockout during a peak month loses the sale and, in a seasonal category, may lose the season. The manufacturer cannot correct either error after the goods have already been made if the lead time is longer than the remaining selling window. Planning therefore has to happen before the season, on the basis of evidence rather than on the basis of the previous year's total alone.

A second part of the problem is mix. Two categories can contribute very different shares of units and revenue. A region can look large because it contains more stores, or because each store sells more. A channel can look large because it takes more orders, even when the typical order is the same size. A discount can raise units, leave units unchanged, or reduce revenue without adding units. Each of those patterns implies a different production and pricing response. The study is designed to tell them apart.

## Need for the Study

Apparel planning still often rests on last year's sales plus a judgmental uplift. That method fails in three common situations. It fails when the year-to-year change is modest but the within-year swing is large, because an annual uplift does not tell the factory how to split the year. It fails when a promotion is credited with volume that would have sold anyway, because the next season then repeats a discount that reduced revenue. It fails when a region or a channel is treated as a demand difference, when the real difference is the number of doors or the number of orders.

The need for the study is therefore both descriptive and decisional. Descriptively, the study needs a clean picture of 36 months of clothing demand: the level, the growth, the peak, and the trough. Decisionally, the study needs a forecast that can be checked against months that were not used to build it, and a reading of price and discount that does not confuse a lower selling price with a higher quantity. Manufacturers, merchandisers, and production planners are the intended users. The same evidence is useful to a student of operations and marketing, because it joins a demand pattern to a planning choice.

## Objectives of the Study

The study is organized around six objectives.

The first objective is to describe the level and the trend of U.S. clothing and clothing accessory store sales over the 36 months from January 2023 through December 2025.

The second objective is to measure the seasonal pattern of those sales and to identify the peak months and the trough months that a production calendar must respect.

The third objective is to examine, in 24 months of apparel and footwear orders, how sales are distributed across product category, region, store type, and sales channel.

The fourth objective is to test whether list price and discount are associated with units sold and with net revenue, after allowing for category, channel, region, and month.

The fifth objective is to forecast clothing-store sales and to compare the accuracy of a seasonal naive forecast, Holt-Winters exponential smoothing, and a seasonal ARIMA model on a holdout period that was not used to estimate the models.

The sixth objective is to translate the trend, the seasonal pattern, the mix findings, the discount findings, and the forecast into recommendations for production scheduling and inventory planning.

## Research Questions

The objectives can be restated as questions that the analysis is required to answer.

What was the path of clothing-store sales from January 2023 through December 2025, and how large was the change from the first year to the third?

How uneven is demand across the calendar year, and which months sit far enough above or below the average to change a production plan?

In the order file, which category, which regions, and which channel account for the larger share of units and revenue, and do those shares reflect a difference in the typical order or only a difference in the number of orders?

Is a higher discount associated with more units, with less revenue, with both, or with neither?

Which forecasting method comes closest to actual clothing-store sales in the months held out of estimation, and what planning range does that method imply for the next 12 months?

## Hypotheses

The study states each hypothesis in null and alternative form. Tests are conducted at the 5 percent level unless a result is reported as a confidence interval or as a forecast error. A failure to reject a null hypothesis is treated as a finding, not as a gap to be explained away.

### Hypothesis 1. Seasonality of industry sales

Null hypothesis H01. Calendar month is not associated with the level of monthly clothing and clothing accessory store sales in the 36-month study window.

Alternative hypothesis H11. Calendar month is associated with the level of monthly clothing and clothing accessory store sales in the 36-month study window.

### Hypothesis 2. Regional difference in order revenue

Null hypothesis H02. The distribution of order revenue does not differ across the four regions in the order file.

Alternative hypothesis H12. The distribution of order revenue differs across the four regions in the order file.

### Hypothesis 3. Channel difference in units per order

Null hypothesis H03. Units per order do not differ between the in-store channel and the online channel.

Alternative hypothesis H13. Units per order differ between the in-store channel and the online channel.

### Hypothesis 4. Discount and units sold

Null hypothesis H04. Discount is not associated with units sold, after category, channel, region, list price, and month are taken into account.

Alternative hypothesis H14. Discount is associated with units sold, after category, channel, region, list price, and month are taken into account.

### Hypothesis 5. Discount and order revenue

Null hypothesis H05. Discount is not associated with net revenue per order, after category, channel, region, list price, and month are taken into account.

Alternative hypothesis H15. Discount is associated with net revenue per order, after category, channel, region, list price, and month are taken into account.

### Hypothesis 6. Forecast accuracy

Null hypothesis H06. The mean absolute percentage error of the selected seasonal forecasting model, on the January to November 2026 holdout, is not lower than the error of the seasonal naive forecast.

Alternative hypothesis H16. The mean absolute percentage error of the selected seasonal forecasting model, on the January to November 2026 holdout, is lower than the error of the seasonal naive forecast.

Hypothesis 6 is judged by a direct comparison of forecast errors on a fixed holdout. It is a planning comparison rather than a classical sampling test, because each model produces one error for the holdout window. The comparison is still stated as a hypothesis so that the decision rule is visible before the errors are read.

## Scope of the Study

The industry scope is U.S. retail sales of clothing and clothing accessory stores. The series is monthly, not seasonally adjusted, and measured in millions of current dollars. The descriptive window is January 2023 through December 2025, which is 36 months. Models are estimated on a longer history, January 2016 through December 2025, so that a seasonal model has enough cycles to be identified. Accuracy is scored on January through November 2026. The planning forecast covers December 2026 through November 2027.

The order-level scope is apparel and footwear orders in the Stratum retail sales file, from January 1, 2023, through December 28, 2024. Other categories in that file, namely accessories, home, and electronics, are excluded because the problem concerns garment demand. The file contains 20 stores, four regions, two channels, list price, discount, units, and net revenue. It does not contain cost, margin, style, size, or fabric. Those missing fields limit what the order analysis can say about profit and about style-level stockouts.

The study does not estimate a factory's cost of overtime, the lead time of a particular mill, or the markdown recovery rate of a particular brand. Those quantities belong to a firm's own planning system. The study supplies the demand evidence that such a system needs: the seasonal shape, a checked forecast, and a method for reading mix, price, and discount.

## Limitations in Brief

Three limitations should be kept in view from the start. First, the Census series records retail sales, not factory shipments. Retail sales are the demand signal that eventually reaches the manufacturer, but the timing of orders placed on a factory can lead or lag the month of the retail sale. Second, the series is in current dollars. Part of a rise in sales can reflect price rather than units. Third, the order file is synthetic. Associations found in it illustrate a method and a pattern inside that file. They are not estimates of the price elasticity of a real garment brand. Chapter 4 and Chapter 6 return to these limits in more detail.

## Organization of the Report

Chapter 2 describes the apparel demand setting and the two data sources, including the fields used and the fields that are absent. Chapter 3 reviews the literature on fashion demand, supply chain response, price promotion, and forecasting method. Chapter 4 sets out the research design, the preparation of the data, and the statistical and forecasting techniques. Chapter 5 presents the analysis: the industry trend, the seasonal index, the hypothesis tests, the forecast comparison, and the planning forecast. Chapter 6 states the findings against the objectives, draws recommendations for production and inventory, and closes with the implications, the limitations, and the conclusion. The appendices hold the monthly series and the forecast tables that support the chapter tables.
