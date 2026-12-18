CENTER SALES TRENDS AND DEMAND FORECASTING
CENTER IN APPAREL RETAIL

CENTER

CENTER A Project Report
CENTER Submitted in Partial Fulfillment of the Requirements
CENTER for the Project Work

CENTER

CENTER [Student Name]
CENTER [Enrollment Number]
CENTER [Program Name]
CENTER [University Name]

CENTER

CENTER December 2026

PAGEBREAK
# Certificate

This is to certify that the project work titled *Sales Trends and Demand Forecasting in Apparel Retail* submitted by [Student Name], enrollment number [Enrollment Number], is a bonafide record of work carried out under my supervision. The work has not been submitted elsewhere for the award of any degree or diploma.

The project guide confirms that the student has completed the analysis, interpretation, and writing of this report. The guide's signature and seal are required before the report is uploaded.

CENTER

NOINDENT Signature of the Project Guide: ______________________________

NOINDENT Name: [Guide Name]

NOINDENT Designation: [Designation]

NOINDENT Qualification: Post Graduate, with a minimum of 10 years of work experience

NOINDENT Organization: [Organization]

NOINDENT Date: ______________________________

PAGEBREAK
# Declaration

I, [Student Name], enrollment number [Enrollment Number], hereby declare that the project work titled *Sales Trends and Demand Forecasting in Apparel Retail* is my original work. It has not been submitted, in whole or in part, for any other degree, diploma, or academic award.

The industry figures in this report are taken from the published U.S. Census Bureau series on clothing and clothing accessory store sales. The product, region, channel, price, and discount analysis uses the Stratum retail sales practice file, which its publisher describes as synthetic data and not the record of a real company. I have stated that distinction throughout the report. I have not presented the synthetic file as the confidential ledger of a garment manufacturer.

CENTER

NOINDENT Signature of the Student: ______________________________

NOINDENT Name: [Student Name]

NOINDENT Date: ______________________________

PAGEBREAK
# Acknowledgement

I thank [Guide Name] for guidance on the scope of the study, the statement of hypotheses, and the interpretation of the forecast results. I thank the faculty of [Program Name] at [University Name] for the project framework within which this work was prepared.

I acknowledge the U.S. Census Bureau and the Federal Reserve Bank of St. Louis for publishing the monthly clothing-store sales series used for the trend and forecast analysis. I also acknowledge Stratum for releasing the retail sales practice file and the accompanying store table under a public-domain license. Any error in the calculations or in the interpretation remains my own.

NOINDENT [Student Name]

PAGEBREAK
# Abstract

Garment manufacturers face seasonal and uneven demand. Without a data-driven view of which products, regions, and channels drive sales, they risk overstocking slow items and running short of fast ones. This study analyzes 36 months of U.S. clothing-store sales, from January 2023 through December 2025, and 24 months of order-level records covering apparel and footwear, from January 2023 through December 2024. The industry series is the Census Bureau measure of clothing and clothing accessory store sales, not seasonally adjusted, published as FRED series RSCCASN. The order file is the Stratum retail sales practice dataset, joined to its store table so that region, channel, category, list price, and discount can be read together. The order file is synthetic. It is used as a worked example of how a manufacturer should read a sales ledger, and it is not treated as the books of a named firm.

The study has four aims. It describes the trend and the seasonal shape of clothing demand. It tests whether month, region, channel, category, price, and discount are associated with sales. It compares a seasonal naive forecast, two Holt-Winters models, and a seasonal ARIMA model on a holdout of January through November 2026. It then turns the results into production and inventory guidance.

Monthly clothing-store sales averaged 24,087.1 million dollars over the 36 months. Annual sales rose from 282,050 million dollars in 2023 to 285,191 million in 2024 and 299,896 million in 2025. December sales were 57.0 percent above the average month, and January sales were 26.4 percent below it. Calendar month explained 97.5 percent of the variation in the 36-month window. A SARIMA(0, 1, 1)(1, 1, 1)12 model, estimated through December 2025, forecast January through November 2026 with a mean absolute percentage error of 1.26 percent. The seasonal naive forecast had an error of 4.88 percent.

In the order file, 8,913 apparel and footwear orders produced 17,185 units and 887,723.89 dollars of net revenue. Footwear contributed 53.28 percent of revenue from 38.18 percent of orders. In-store orders contributed 60.80 percent of revenue, but units per order did not differ by channel. Region totals differed, yet order revenue did not differ significantly across regions. Discount was not associated with units sold. A 30 percent discount was associated with about 24.70 percent lower revenue per order than a full-price order. The planning implication is direct. Capacity and finished stock should be built for November and December, January and February should be planned as trough months, and deep discounts should be judged by the revenue they give away, not by an assumed lift in units.

Keywords: apparel demand, seasonality, discount, sales channel, demand forecasting, inventory planning

PAGEBREAK
# Contents

NOINDENT Certificate

NOINDENT Declaration

NOINDENT Acknowledgement

NOINDENT Abstract

NOINDENT Chapter 1. Introduction

NOINDENT Chapter 2. Industry Setting and Data Profile

NOINDENT Chapter 3. Review of Literature

NOINDENT Chapter 4. Research Methodology

NOINDENT Chapter 5. Data Analysis and Interpretation

NOINDENT Chapter 6. Findings, Recommendations, and Conclusion

NOINDENT References

NOINDENT Appendix A. Monthly Industry Sales, 2023–2025

NOINDENT Appendix B. Holdout Forecasts, January–November 2026

NOINDENT Appendix C. Planning Forecast, December 2026–November 2027

NOINDENT Appendix D. Store Ranking in the Order File

PAGEBREAK
# List of Tables

NOINDENT Table 1. Annual and January–November Clothing-Store Sales

NOINDENT Table 2. Seasonal Index of Clothing-Store Sales, 2023–2025

NOINDENT Table 3. Forecast Accuracy on the 2026 Holdout

NOINDENT Table 4. Garment Orders by Category

NOINDENT Table 5. Garment Orders by Region

NOINDENT Table 6. Garment Orders by Channel

NOINDENT Table 7. Units and Revenue by Discount

NOINDENT Table 8. Hypothesis Tests

NOINDENT Table 9. Planning Forecast for Clothing-Store Sales

PAGEBREAK
# List of Figures

NOINDENT Figure 1. U.S. Clothing-Store Sales, January 2023 to December 2025

NOINDENT Figure 2. Seasonal Index of Clothing-Store Sales, 2023–2025

NOINDENT Figure 3. Holdout Forecasts Against Actual Sales, 2026

NOINDENT Figure 4. Planning Forecast, December 2026 to November 2027

NOINDENT Figure 5. Garment Revenue by Region, 2023–2024

NOINDENT Figure 6. Units and Revenue per Order by Discount

NOINDENT Figure 7. Concentration of Garment Revenue Across 20 Stores

NOINDENT Figure 8. Garment Revenue by Category and Channel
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
PAGEBREAK
# Chapter 2. Industry Setting and Data Profile

## The Demand Problem Facing Garment Manufacturers

Garment manufacturing sits upstream of a retail market whose timing is set by weather, holidays, school calendars, and fashion seasons. The manufacturer experiences that market as a stream of orders. Those orders bunch before peak selling months and thin out after them. A factory that runs at a flat rate through the year will finish the peak short of goods and will finish the trough with goods that have to be stored or discounted. The mismatch is structural. It is not removed by working harder in the peak week, because cutting, sewing, and finishing take time, and because fabric often has to be booked earlier still.

The product itself adds difficulty. Apparel is sold in styles, colors, and sizes. A forecast that is right for the category can still be wrong for a size. Nenni, Giustiniano, and Pirolo (2013) summarize the features that make fashion forecasting difficult: short life cycles, short selling seasons, long replenishment lead times, impulse purchase, volatile demand, and a large number of stock keeping units. Their review is a warning against false precision at the style level. It is also a reason to forecast at more than one level. Aggregate monthly demand can be planned for capacity and for fabric. Style and size demand can be planned with a shorter horizon and with a reserve of undyed or unfinished goods where the process allows it. This study works at the aggregate and category levels, which are the levels at which a 24-month or 36-month record is most informative.

Fisher (1997) drew a related distinction between functional products, whose demand is stable, and innovative products, whose demand is hard to predict. Basic garments that repeat every season sit closer to the functional end. Fashion items sit closer to the innovative end. A manufacturer usually makes both. The planning system has to carry a seasonal baseline for the repeating items and a more cautious, shorter commitment for the fashion items. The seasonal baseline is what a 36-month sales record can establish. The present study estimates that baseline for clothing retail as a whole, and it shows how a ledger can be cut by category, region, and channel before a style-level plan is attempted.

## Why Retail Sales Matter to the Manufacturer

A manufacturer may not observe the shopper's purchase directly. It observes orders from customers, and those customers observe retail sales. When retail clothing sales rise in November and December, replenishment orders and seasonal bookings rise with them, often earlier. When retail sales fall in January, unsold goods remain in the channel and the next orders are delayed or reduced. The Census series used in this study is therefore not a substitute for a factory's order book. It is the market outcome that the order book is trying to anticipate.

The series also has a property that a single firm's ledger may lack. It covers the clothing store sector, so it shows the seasonal shape of the market rather than the seasonal shape of one brand's promotions. A brand can create a private peak with a campaign. The market peak is harder to move. A manufacturer that sells to many brands needs the market shape, because its capacity is shared across customers whose peaks often coincide. December is the clearest case. If many customers need goods before the same holiday weeks, the factory cannot serve all of them by promising the same late capacity to each.

## The 36-Month Industry Series

The industry analysis uses Advance Retail Sales: Clothing and Clothing Accessory Stores, not seasonally adjusted, published by the U.S. Census Bureau and distributed by the Federal Reserve Bank of St. Louis as FRED series RSCCASN. The unit is millions of dollars. The series begins in January 1992. The study window is January 2023 through December 2025. That window contains 36 monthly observations, which meets the requirement that the study analyze 24 to 36 months of sales data.

The not-seasonally-adjusted series is the correct series for this problem. A seasonally adjusted series is built to remove the repeating monthly pattern so that the underlying trend can be seen. The planning problem in this study is precisely that repeating pattern. Using the adjusted series would hide the December peak and the January trough that production and inventory decisions have to follow. The adjusted series is useful for judging whether the market is growing. It is the wrong series for deciding how to split a year's production across months. The report therefore uses the unadjusted series for the trend, the seasonal index, and the forecast, and it reads growth from annual totals of that same unadjusted series.

The series is an advance estimate in its most recent months and is later revised. The values used here are the values published in the FRED extract downloaded on December 18, 2026, which runs through November 2026. November 2026 is the last month available for checking a forecast. December 2026 is the first month of the planning forecast. Because the values are in current dollars, a change in the series combines a change in quantity and a change in price. The study does not deflate the series. It treats the dollar sales figure as the planning quantity that a revenue forecast would use, and it states the limitation that unit demand is not separately observed.

Over the study window the monthly values range from 17,405 million dollars in January 2024 to 39,105 million dollars in December 2025. The mean month is 24,087.1 million dollars. The coefficient of variation is 20.48 percent. That spread is the quantitative form of the problem statement. Demand is uneven enough that an average month is a poor description of either January or December.

## The 24-Month Order File

The product, region, channel, price, and discount analysis uses the Stratum retail sales file and the store table published with it (Stratum, 2026). The publisher describes the file as synthetic data released for statistics practice, under a CC0 public-domain license, and states that no real people or companies are represented. The file contains 18,818 orders dated from January 1, 2023, through December 28, 2024. Each order records an order identifier, a store identifier, a date, a product category, a channel, units, a list price, a discount, and net revenue. The store table records the store name, region, city, store type, floor area, and opening year.

The study keeps only apparel and footwear. Those two categories are the garment lines in the file. After that restriction the file contains 8,913 orders, 17,185 units, and 887,723.89 dollars of net revenue. The window is 24 months, which is the lower bound of the period named in the problem statement. The fields match the decision problem more closely than the Census series can. Census sales cannot be split by product, region, channel, or discount. The order file can. The cost of that detail is that the file is not a real firm's ledger. Every result drawn from it is labeled as a result for this file.

Net revenue in the file equals units multiplied by list price multiplied by one minus the discount, apart from rounding to the nearest cent. The largest absolute difference between recorded revenue and that formula is 0.03 dollars. The discount takes only four values: 0, 0.10, 0.20, and 0.30. Channel takes two values: in-store and online. Region, after the join to the store table, takes four values: Northeast, South, Midwest, and West. Store type takes three values: flagship, standard, and outlet. There are 20 stores. Two are flagships, nine are standard stores, and nine are outlets. Both flagships are in the Northeast.

## What Each Source Can and Cannot Answer

The two sources are complementary, and the report does not pool them into one regression. The Census series answers the questions about industry trend, seasonality, and the forecast of future dollar demand. The order file answers the questions about category, region, channel, price, and discount. A manufacturer reading this report should take the seasonal shape and the forecast method from the industry analysis, and should take the ledger method from the order analysis. The numerical discount result should be re-estimated on the manufacturer's own orders before a price policy is changed.

The order file has no cost field. A fall in revenue can be judged directly. A fall in profit cannot, because margin is not observed. The file also has no inventory field, so a stockout cannot be distinguished from a genuine absence of demand. Those limits are accepted. The analysis stays inside the fields that exist, and the recommendations that depend on cost or on stockouts are stated as planning rules rather than as estimated effects.

## Profile of the Planning Decision

The decision this study is meant to support has a sequence. First, establish the seasonal shape of demand, so that annual capacity is not spread evenly. Second, forecast the next 12 months, so that fabric and labor can be booked against a number and a range. Third, read the mix, so that category, region, and channel targets follow the sales record rather than an assumption that every door and every channel behaves alike. Fourth, test the discount, so that a volume plan is not built on a price cut that does not add units. Chapter 5 follows that sequence. The literature in Chapter 3 explains why each step has been treated as necessary in earlier work on fashion supply chains.
PAGEBREAK
# Chapter 3. Review of Literature

## Purpose and Organization of the Review

A literature review for this study has to do more than list forecasting techniques. The planning problem joins four bodies of work. The first describes why apparel demand is uneven and hard to predict. The second describes how supply chains have been redesigned to live with that uncertainty. The third describes what price promotions do to quantity and to revenue. The fourth describes how a seasonal series should be forecast and how the forecast should be judged. The review follows that order and ends with the gap that the present study addresses.

The review uses published books and journal articles. It does not treat a forecasting package, a consulting brochure, or an undocumented dataset note as literature. Where a source reports a method rather than a numerical result that can be reused, the review takes the method and leaves the number. The aim is to establish what a garment manufacturer is entitled to expect from a sales record, and what the record cannot be asked to prove.

## Demand Uncertainty in Apparel

Fisher (1997) argued that the right supply chain depends on the demand pattern of the product. Functional products have stable demand, long life cycles, and low margins, and they reward an efficient chain that keeps cost down. Innovative products have unpredictable demand, short life cycles, and a high cost of being wrong, and they reward a responsive chain that can react after early sales are observed. Apparel contains both kinds of product. A basic shirt that sells every season is closer to a functional product. A fashion style whose life is one season is closer to an innovative product. The manufacturer who applies one planning rule to both will either carry too much of the fashion item or respond too slowly on the basic item.

Fisher, Hammond, Obermeyer, and Raman (1994) developed the same idea as accurate response. When demand is uncertain, a firm can reduce the cost of uncertainty by committing later, after it has seen early sales, and by keeping some capacity flexible. The argument is especially relevant to seasonal apparel, because the selling window is short and a late correction is often impossible once the season has opened. Accurate response does not remove the need for a baseline forecast. It changes what the baseline is for. The baseline sets the capacity and the fabric that must be committed early. The flexible portion is reserved for the part of demand that early sales will reveal. A study of 36 months of sales is useful for the baseline. It is not a substitute for the in-season correction.

Nenni, Giustiniano, and Pirolo (2013) reviewed forecasting in the fashion industry and organized the difficulty around product and demand features. Fashion products have short life cycles and short selling seasons. Replenishment lead times are often long relative to those seasons. Demand is volatile, impulse purchases are common, and the assortment contains many stock keeping units, each with a small volume. They also noted that aggregate demand can be more predictable than the split of that demand across styles. That distinction matters for the present study. The Census series is an aggregate. It can support a monthly baseline. The order file used here is still above the style level, because it records category rather than style and size. The literature therefore supports a two-level reading: use the aggregate series for the seasonal baseline, and do not pretend that a category total has solved the size-level problem.

Christopher, Lowson, and Peck (2004) described the fashion market as short cycle, high volatility, low predictability, and high impulse purchasing. They argued that traditional forecast-driven chains, which buy and make against a long-range forecast, are poorly matched to that market. The alternative they discussed is an agile chain that uses market information quickly. Their diagnosis supports the problem statement of this study. Seasonal and uneven demand is not a minor disturbance around a stable mean. It is a defining feature of the market the manufacturer serves. A data-driven view is needed because the mean hides the feature that causes the stockout and the markdown.

Bruce, Daly, and Towers (2004) examined whether textile and clothing supply chains should be lean or agile. Lean practice suits stable demand and a pursuit of cost. Agile practice suits volatile demand and a pursuit of availability. They found that clothing firms often need both, applied to different parts of the range. The implication for forecasting is practical. A lean plan for a basic item can rest on a seasonal forecast and a replenishment rule. An agile plan for a fashion item needs a shorter commitment and a faster read of sales. The present study estimates the seasonal pattern that the lean portion of the plan requires, and it does not claim that the same forecast is enough for a fashion item with no sales history.

Abernathy, Dunlop, Hammond, and Weil (1999) documented the shift toward lean retailing in apparel, in which retailers replenish on the basis of point-of-sale information rather than on the basis of a seasonal order placed far in advance. That shift moves information upstream. The manufacturer who once received one large seasonal order now receives a sequence of replenishment signals. The quality of those signals depends on the quality of the retail sales record. A manufacturer that can read seasonality, channel, and price in that record is better placed to smooth its own production than a manufacturer that sees only the purchase order after the retailer has already reacted.

## Supply Chain Response, Quick Response, and Fast Fashion

The literature on fashion supply chains is, in large part, a literature on time. Christopher (2016) defined agility as the ability to respond quickly to changes in demand, and distinguished it from leanness, which is the removal of waste under stable conditions. In apparel, the two aims conflict when a cost-saving batch is also a slow batch. A large batch lowers unit cost and raises the chance that the goods arrive after the peak or in the wrong mix. The seasonal forecast is one way to reduce that conflict. If the peak is known to fall in November and December, the batch can be timed to the peak without pretending that demand is flat.

Cachon and Swinney (2011) analyzed the value of fast fashion as a combination of quick response and enhanced design. Quick response lets the retailer match supply to demand after observing early sales. Enhanced design raises the chance that the consumer will buy at the regular price rather than wait for a markdown. Their model is a retail model, but the manufacturer's position is implied. A retailer that can reorder quickly will place smaller initial orders and larger replenishment orders. The manufacturer then faces a demand signal that arrives later and in smaller pieces. A monthly forecast of the market remains useful for capacity, while the allocation of that capacity across customers becomes an in-season task.

Caro and Gallien (2010) studied inventory distribution in a fast-fashion retail network, using the operating problem of allocating scarce stock across stores. Their work shows that even after goods have been made, the sales record has to be read at the store level, because stores do not sell at the same rate. The present study cannot reproduce a store-allocation model. It can show, in the order file, whether revenue is spread evenly across stores or concentrated in a few doors. Concentration matters to a manufacturer because a replenishment plan that ships the same quantity to every door will overstock the slow doors and starve the fast ones.

Barnes and Lea-Greenwood (2006) described fast fashion as a consumer-driven strategy of shorter cycles and more frequent assortment changes. Bhardwaj and Fairhurst (2010) reviewed the same shift and linked it to a more demanding consumer and to competition on speed as well as on price. Tokatli (2008) examined global sourcing in clothing and used the fast-fashion case to show how a retailer can combine distant sourcing of basic items with quicker response on fashion items. Across these accounts, the common operational fact is that the selling calendar has become tighter. A forecast that is late, or a forecast that ignores the season, is more expensive than it was when seasons were fewer and lead times were accepted as long.

Lee, Padmanabhan, and Whang (1997) explained the bullwhip effect: order variation grows as one moves upstream from the retailer to the manufacturer and the supplier. The causes they identified include demand signal processing, order batching, price variation, and shortage gaming. Apparel is exposed to all four. A retailer that updates its forecast from recent sales can amplify a seasonal upturn into a larger order. A retailer that batches orders creates spikes the factory sees as demand. A promotion creates a temporary sales lift that the factory may misread as a change in underlying demand. A shortage in a peak month can cause customers to order more than they need. The present study's attention to seasonality and to discounts is, in part, an attention to two of those causes. A manufacturer that knows the seasonal shape is less likely to treat a December rise as a permanent shift. A manufacturer that knows whether a discount added units is less likely to treat a promotional week as a new demand level.

Lee (2002) argued that supply chain strategy should be aligned with both demand uncertainty and supply uncertainty. Apparel demand uncertainty is high for fashion items and lower for basics. Supply uncertainty is high when fabric or capacity is constrained in the peak. The alignment Lee described implies that a single safety-stock rule is not enough. Peak months need capacity and finished stock. Trough months need a plan for the goods that will not sell at full price. The seasonal index estimated in this study is a simple input to that alignment.

Croxton, Lambert, García-Dastugue, and Rogers (2002) treated demand management as a business process that links the firm to its customers, rather than as a forecasting calculation alone. Forecasting is one activity inside that process. The others include synchronizing demand with supply, reducing variability, and handling exceptions. Their framework is a useful check on a purely statistical study. A low forecast error is valuable only if the production plan uses it. The recommendations in Chapter 6 are written in that spirit. They convert the seasonal index and the forecast into scheduling and inventory actions, and they do not stop at the accuracy statistic.

Mentzer and Moon (2005) made a similar point from the sales-forecasting side. Forecasts fail in organizations when the number is produced and then ignored, or when sales, marketing, and operations each keep a different number. A garment manufacturer planning a season needs one demand view that production, inventory, and commercial teams can share. The tables in this study are built to be that kind of shared view: a monthly baseline, a mix by category, region, and channel, and a separate reading of discount.

## Price, Discount, and the Interpretation of a Promotion

A discount is often introduced as a demand tool. The literature on promotions is more cautious. Blattberg, Briesch, and Fox (1995) reviewed how promotions work and concluded that temporary price reductions do increase sales, but that a large part of the increase can come from brand switching, from purchase acceleration, and from store switching, rather than from a lasting expansion of consumption. For a manufacturer, the distinction is important. If a retail discount pulls next month's purchase into this month, the factory sees a spike and then a hole. If the discount mainly switches the shopper from one brand to another, the category total may barely move while one supplier gains and another loses. If the discount does not raise units at all, the firm has given away price.

Gupta (1988) decomposed the sales effect of a promotion into purchase timing, brand choice, and quantity. The decomposition is a warning against reading a promotional week as a pure quantity effect. A rise in units in the promotion week can be a shift in timing. The present study cannot decompose timing, because the order file does not identify repeat customers. It can still ask the prior question: in this record, are discounted orders larger in units than full-price orders? If they are not, the timing decomposition is not even needed to reject a volume story. The revenue question remains, because a discount reduces the amount collected on each unit whether or not units rise.

Jedidi, Mela, and Gupta (1999) examined the long-run profit effect of advertising and promotion and showed that a short-run sales response is not the same as a long-run gain. Pauwels, Hanssens, and Siddarth (2002) studied the long-term effects of price promotions on category incidence, brand choice, and purchase quantity, and found that the permanent effects are often small relative to the immediate effects. Both papers support a planning rule that this study can test only in part: judge a discount by the revenue and the margin it leaves, and do not assume that a promotional unit is a newly created unit. The order file allows the revenue test directly, because net revenue is recorded. It does not allow a margin test, because cost is absent.

Grewal, Ailawadi, Gauri, Hall, Kopalle, and Robertson (2011) reviewed innovations in retail pricing and promotions and noted that retailers now have more ways to target a price cut, including channel-specific and customer-specific offers. The managerial temptation is to treat every targeted cut as a demand instrument. The evidence standard should be the same as for a storewide markdown. Units, revenue, and, where cost is known, margin should be compared with a full-price baseline, and the comparison should control for the fact that discounted goods may differ in category or season from full-price goods. The regression in this study follows that standard inside the limits of the file. It includes category, channel, region, list price, and month, so that a discount coefficient is not merely a restatement of which goods happened to be marked down.

Kotler and Keller (2016) place price among the instruments of the marketing mix and treat discounts as a way to adjust the offer to a segment or a moment. That managerial description is not in conflict with the promotion literature. It does require a measurement step. A discount that is meant to clear seasonal stock is a different decision from a discount that is meant to raise unit sales. The first can be rational even when units do not rise, if the alternative is to carry the stock into a trough month. The second is rational only if units rise by enough to offset the price cut. The analysis therefore reports both the unit result and the revenue result, and the recommendations distinguish clearance from volume building.

## Forecasting Methods for a Seasonal Series

A clothing sales series has a level, a possible trend, and a season. The forecasting literature offers methods that represent those components explicitly. Holt (2004) set out exponential smoothing for series with trend and season, using weights that decline as observations become older. Winters (1960) extended the approach to seasonal series. The Holt-Winters method remains a standard benchmark because it is transparent. The level, the trend, and the seasonal factor can each be inspected. An additive seasonal form assumes that the December peak is a roughly constant number of units or dollars above the average. A multiplicative form assumes that the peak is a roughly constant percentage above the average. Both forms are estimated in this study, and the choice between them is made by an information criterion on the estimation sample.

Box, Jenkins, Reinsel, and Ljung (2015) provided the ARIMA framework, in which a series is differenced to remove trend and season, and the remaining dependence is modeled with autoregressive and moving-average terms. A seasonal ARIMA model, written SARIMA, adds seasonal differences and seasonal autoregressive and moving-average terms at the seasonal period, which is 12 for monthly data. The attraction of the model for clothing sales is that a seasonal difference compares each month with the same month a year earlier, which is exactly the comparison a planner makes when asking whether this December is above last December. The cost is that the model needs enough years to estimate the seasonal terms. A 36-month window is short for that purpose. The present study therefore estimates the forecasting models on 10 years of history, while keeping the 36-month window as the period whose trend and season are described.

Hyndman and Athanasopoulos (2021) recommend that a forecasting study begin with a benchmark that is hard to beat by accident. For a strongly seasonal monthly series, the natural benchmark is the seasonal naive forecast: next January is forecast as last January, next December as last December. A more elaborate model is worth using in operations only if it improves on that benchmark out of sample. The present study adopts that rule. The seasonal naive forecast is reported beside Holt-Winters and SARIMA, and the planning forecast is taken from the method with the lowest holdout error.

Makridakis, Spiliotis, and Assimakopoulos (2020), reporting the M4 forecasting competition, found that combinations and relatively simple statistical methods remained competitive across a large collection of series, and that accuracy on a holdout is the relevant test. The lesson for a student project is methodological. A model should not be declared best because it fits the history closely. It should be declared best because it predicts months it was not allowed to see. The holdout in this study is January through November 2026. Those months were excluded from model selection and from estimation.

Hyndman and Koehler (2006) reviewed measures of forecast accuracy and warned that percentage errors can be unstable when the actual value is near zero, and that different measures can rank methods differently. Clothing-store sales in this series are far from zero, so a percentage error is usable. The study still reports three measures: mean absolute error, root mean squared error, and mean absolute percentage error. Mean absolute error is in the units of the series, millions of dollars. Root mean squared error penalizes large misses more heavily. Mean absolute percentage error is the measure a planner can read without knowing the level of the series. The hypothesis on forecast accuracy is stated in terms of the percentage error, and the other two measures are reported so that the ranking can be checked.

Armstrong (2001) collected principles of forecasting that apply beyond any one model: use methods that fit the features of the series, avoid unnecessary complexity, and evaluate against a holdout. Fildes, Goodwin, Lawrence, and Nikolopoulos (2009) studied judgmental adjustment of statistical forecasts in supply chain planning and found that adjustments can help or harm, depending on whether the manager has information the model lacks. The implication for this study is modest. The planning forecast is a statistical baseline. A manufacturer may adjust it for a known event, such as a large customer order or a plant shutdown. The adjustment should be recorded, so that later the firm can see whether judgment improved the baseline or merely added noise.

Syntetos, Babai, Boylan, Kolassa, and Nikolopoulos (2016) reviewed supply chain forecasting and described a gap between theory and practice. Practice often relies on simple rules and on judgment, while theory offers models that practice does not adopt. They argued that the gap narrows when the method is matched to the decision and when accuracy is reported in terms the planner understands. The present study tries to stay on the practical side of that gap. The seasonal index is reported as a percentage of the average month. The forecast is reported as a point and a range. The discount result is reported as units and dollars per order, not only as a regression coefficient.

Thomassey (2010) treated sales forecasting as a key success factor in the clothing supply chain and discussed the specific obstacles of short series, many items, and exogenous effects such as weather and promotions. Au, Choi, and Yu (2008) studied fashion retail forecasting with evolutionary neural networks, an approach aimed at nonlinear patterns. Choi, Hui, and Yu (2014) collected intelligent forecasting methods for fashion. These contributions show that the field has moved toward flexible models. They do not remove the case for a seasonal statistical baseline. A flexible model is hard to audit, and a manufacturer that cannot explain a forecast to a production meeting will not use it. The present study stays with methods whose errors can be shown month by month. If a firm later has style-level data and exogenous variables, a more flexible model can be tested against the same holdout rule.

## Stationarity, Seasonality Tests, and Residual Checks

A forecasting model is easier to trust when the series has been examined before the model is fit. Dickey and Fuller (1979) provided a test of the null hypothesis that a series has a unit root, which is a form of nonstationarity. A seasonal clothing series can fail to look stationary in levels because the mean of December is not the mean of January, and because the level of the market can drift. A seasonal difference is the usual first response. The present study reports the Dickey-Fuller result on the level series and on the seasonally differenced series, so that the differencing used in the SARIMA model is not an unexamined default.

Akaike (1974) proposed an information criterion that balances fit against the number of parameters. The criterion is used here to choose the SARIMA order and to compare the additive and multiplicative Holt-Winters forms on the estimation sample. It is not used as the final accuracy measure. A model can have a favorable criterion on the history and still forecast the holdout poorly. The holdout remains the decision test.

Ljung and Box (1978) provided a test of whether residual autocorrelation remains after a model is fit. If the residuals still contain a seasonal pattern, the model has left demand structure unused, and the forecast interval will be too confident. The study reports the Ljung-Box result for the selected SARIMA model. A clean residual result does not prove that the future will follow the past. It does show that the model has absorbed the dependence that the test can see.

## Inventory and the Cost of Being Wrong

Silver, Pyke, and Thomas (2017) treat inventory as a buffer against uncertainty in demand and in supply. The buffer has to be larger when demand is more variable, when the lead time is longer, and when the cost of a stockout is high. Seasonal apparel raises all three concerns in the peak and relaxes them in the trough. A safety stock sized on the average month will be too small in December and too large in January. The seasonal index is a way to scale the expected demand before the buffer is added. The forecast range is a way to see how wide the uncertainty is at each horizon.

Chopra and Meindl (2016) distinguish cycle inventory, safety inventory, and seasonal inventory. Seasonal inventory is built when capacity cannot rise and fall with demand, or when building ahead is cheaper than chasing the peak. Garment manufacturing often faces that choice. Sewing capacity cannot be doubled for six weeks in November without cost. The firm either builds ahead, uses overtime and subcontracting, or accepts lost sales. A 12-month forecast with a seasonal peak is the input to that choice. The present study does not have the firm's cost of overtime or the cost of holding stock, so it cannot compute the optimal build-ahead quantity. It can show the months in which the build-ahead decision arises, and the size of the peak relative to the average month.

## Research Gap

The literature establishes four points that the present study takes as settled enough to use. Apparel demand is seasonal and uneven. A supply chain that ignores that pattern will mismatch production and sales. A discount should be measured by units and by revenue, not assumed to create volume. A forecast should be judged against a seasonal benchmark on a holdout.

The gap is not the absence of a forecasting method. The gap, for the planning problem stated at the start of this report, is the absence of a single worked analysis that joins the industry seasonal baseline to a ledger reading of category, region, channel, price, and discount, and that then states the production and inventory implications in operational language. Many fashion forecasting papers work at the style level with proprietary data that a student cannot recheck. Many retail promotion papers work at the brand level and do not translate the result into a factory calendar. Many textbook treatments show a seasonal index without carrying it through to a holdout forecast and a planning range.

This study addresses that gap with public inputs and with a reproducible calculation. The industry series can be downloaded and the seasonal index can be recomputed. The order file can be downloaded and the discount comparison can be recomputed. The synthetic nature of the order file is a limit, and it is also a reason the method is written out in full. A manufacturer can replace the synthetic orders with its own orders and repeat the same tests. The industry forecast can be repeated when the next Census month is published. The contribution of the study is that join: trend, season, mix, discount, forecast, and the planning actions that follow from each.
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
PAGEBREAK
# References

REF Abernathy, F. H., Dunlop, J. T., Hammond, J. H., & Weil, D. (1999). *A stitch in time: Lean retailing and the transformation of manufacturing—Lessons from the apparel and textile industries*. New York, NY: Oxford University Press.

REF Akaike, H. (1974). A new look at the statistical model identification. *IEEE Transactions on Automatic Control, 19*(6), 716–723.

REF Armstrong, J. S. (Ed.). (2001). *Principles of forecasting: A handbook for researchers and practitioners*. Boston, MA: Kluwer Academic.

REF Au, K. F., Choi, T. M., & Yu, Y. (2008). Fashion retail forecasting by evolutionary neural networks. *International Journal of Production Economics, 114*(2), 615–630.

REF Barnes, L., & Lea-Greenwood, G. (2006). Fast fashioning the supply chain: Shaping the research agenda. *Journal of Fashion Marketing and Management, 10*(3), 259–271.

REF Bhardwaj, V., & Fairhurst, A. (2010). Fast fashion: Response to changes in the fashion industry. *The International Review of Retail, Distribution and Consumer Research, 20*(1), 165–173.

REF Blattberg, R. C., Briesch, R., & Fox, E. J. (1995). How promotions work. *Marketing Science, 14*(3), G122–G132.

REF Box, G. E. P., Jenkins, G. M., Reinsel, G. C., & Ljung, G. M. (2015). *Time series analysis: Forecasting and control* (5th ed.). Hoboken, NJ: Wiley.

REF Bruce, M., Daly, L., & Towers, N. (2004). Lean or agile: A solution for supply chain management in the textiles and clothing industry? *International Journal of Operations & Production Management, 24*(2), 151–170.

REF Cachon, G. P., & Swinney, R. (2011). The value of fast fashion: Quick response, enhanced design, and strategic consumer behavior. *Management Science, 57*(4), 778–795.

REF Caro, F., & Gallien, J. (2010). Inventory management of a fast-fashion retail network. *Operations Research, 58*(2), 257–273.

REF Choi, T. M., Hui, C. L., & Yu, Y. (Eds.). (2014). *Intelligent fashion forecasting systems: Models and applications*. Heidelberg, Germany: Springer.

REF Chopra, S., & Meindl, P. (2016). *Supply chain management: Strategy, planning, and operation* (6th ed.). Boston, MA: Pearson.

REF Christopher, M. (2016). *Logistics and supply chain management* (5th ed.). Harlow, England: Pearson.

REF Christopher, M., Lowson, R., & Peck, H. (2004). Creating agile supply chains in the fashion industry. *International Journal of Retail & Distribution Management, 32*(8), 367–376.

REF Croxton, K. L., Lambert, D. M., García-Dastugue, S. J., & Rogers, D. S. (2002). The demand management process. *The International Journal of Logistics Management, 13*(2), 51–66.

REF Dickey, D. A., & Fuller, W. A. (1979). Distribution of the estimators for autoregressive time series with a unit root. *Journal of the American Statistical Association, 74*(366), 427–431.

REF Fildes, R., Goodwin, P., Lawrence, M., & Nikolopoulos, K. (2009). Effective forecasting and judgmental adjustments: An empirical evaluation and strategies for improvement in supply-chain planning. *International Journal of Forecasting, 25*(1), 3–23.

REF Fisher, M. L. (1997). What is the right supply chain for your product? *Harvard Business Review, 75*(2), 105–116.

REF Fisher, M. L., Hammond, J. H., Obermeyer, W. R., & Raman, A. (1994). Making supply meet demand in an uncertain world. *Harvard Business Review, 72*(3), 83–93.

REF Grewal, D., Ailawadi, K. L., Gauri, D., Hall, K., Kopalle, P., & Robertson, J. R. (2011). Innovations in retail pricing and promotions. *Journal of Retailing, 87*(Suppl. 1), S43–S52.

REF Gupta, S. (1988). Impact of sales promotions on when, what, and how much to buy. *Journal of Marketing Research, 25*(4), 342–355.

REF Holt, C. C. (2004). Forecasting seasonals and trends by exponentially weighted moving averages. *International Journal of Forecasting, 20*(1), 5–10.

REF Hyndman, R. J., & Athanasopoulos, G. (2021). *Forecasting: Principles and practice* (3rd ed.). Melbourne, Australia: OTexts.

REF Hyndman, R. J., & Koehler, A. B. (2006). Another look at measures of forecast accuracy. *International Journal of Forecasting, 22*(4), 679–688.

REF Jedidi, K., Mela, C. F., & Gupta, S. (1999). Managing advertising and promotion for long-run profitability. *Marketing Science, 18*(1), 1–22.

REF Kotler, P., & Keller, K. L. (2016). *Marketing management* (15th ed.). Boston, MA: Pearson.

REF Lee, H. L. (2002). Aligning supply chain strategies with product uncertainties. *California Management Review, 44*(3), 105–119.

REF Lee, H. L., Padmanabhan, V., & Whang, S. (1997). Information distortion in a supply chain: The bullwhip effect. *Management Science, 43*(4), 546–558.

REF Ljung, G. M., & Box, G. E. P. (1978). On a measure of lack of fit in time series models. *Biometrika, 65*(2), 297–303.

REF Makridakis, S., Spiliotis, E., & Assimakopoulos, V. (2020). The M4 competition: 100,000 time series and 61 forecasting methods. *International Journal of Forecasting, 36*(1), 54–74.

REF Mentzer, J. T., & Moon, M. A. (2005). *Sales forecasting management: A demand management approach*. Thousand Oaks, CA: Sage.

REF Nenni, M. E., Giustiniano, L., & Pirolo, L. (2013). Demand forecasting in the fashion industry: A review. *International Journal of Engineering Business Management, 5*, 1–6.

REF Pauwels, K., Hanssens, D. M., & Siddarth, S. (2002). The long-term effects of price promotions on category incidence, brand choice, and purchase quantity. *Journal of Marketing Research, 39*(4), 421–439.

REF Silver, E. A., Pyke, D. F., & Thomas, D. J. (2017). *Inventory and production management in supply chains* (4th ed.). Boca Raton, FL: CRC Press.

REF Stratum. (2026). *Retail sales dataset* [Data set]. Retrieved from https://stratumstats.com/datasets/retail-sales/

REF Syntetos, A. A., Babai, M. Z., Boylan, J. E., Kolassa, S., & Nikolopoulos, K. (2016). Supply chain forecasting: Theory, practice, their gap and the future. *European Journal of Operational Research, 252*(1), 1–26.

REF Thomassey, S. (2010). Sales forecasts in clothing industry: The key success factor of the supply chain management. *International Journal of Production Economics, 128*(2), 470–483.

REF Tokatli, N. (2008). Global sourcing: Insights from the global clothing industry—The case of Zara, a fast fashion retailer. *Journal of Economic Geography, 8*(1), 21–38.

REF U.S. Census Bureau. (2026). *Advance retail sales: Clothing and clothing accessory stores* (RSCCASN) [Data set]. Federal Reserve Bank of St. Louis. Retrieved from https://fred.stlouisfed.org/series/RSCCASN

REF Winters, P. R. (1960). Forecasting sales by exponentially weighted moving averages. *Management Science, 6*(3), 324–342.

PAGEBREAK
# Appendix A. Monthly Industry Sales, 2023–2025

NOINDENT Sales are millions of current dollars, not seasonally adjusted. Source: U.S. Census Bureau, FRED series RSCCASN.

| Month | Sales |
| --- | --- |
| 2023-01 | 17,604 |
| 2023-02 | 18,965 |
| 2023-03 | 22,550 |
| 2023-04 | 22,340 |
| 2023-05 | 23,966 |
| 2023-06 | 22,397 |
| 2023-07 | 22,924 |
| 2023-08 | 24,500 |
| 2023-09 | 21,445 |
| 2023-10 | 21,990 |
| 2023-11 | 26,116 |
| 2023-12 | 37,253 |
| 2024-01 | 17,405 |
| 2024-02 | 19,902 |
| 2024-03 | 22,718 |
| 2024-04 | 21,804 |
| 2024-05 | 24,934 |
| 2024-06 | 22,850 |
| 2024-07 | 23,110 |
| 2024-08 | 24,671 |
| 2024-09 | 20,888 |
| 2024-10 | 22,871 |
| 2024-11 | 26,942 |
| 2024-12 | 37,096 |
| 2025-01 | 18,203 |
| 2025-02 | 19,221 |
| 2025-03 | 23,360 |
| 2025-04 | 23,179 |
| 2025-05 | 26,171 |
| 2025-06 | 23,399 |
| 2025-07 | 25,024 |
| 2025-08 | 26,435 |
| 2025-09 | 22,369 |
| 2025-10 | 24,528 |
| 2025-11 | 28,902 |
| 2025-12 | 39,105 |

PAGEBREAK
# Appendix B. Holdout Forecasts, January–November 2026

NOINDENT Values are millions of current dollars. Each model other than the seasonal naive forecast was estimated on January 2016 through December 2025.

| Month | Actual | Naive | HW additive | HW multiplicative | SARIMA |
| --- | --- | --- | --- | --- | --- |
| 2026-01 | 19,222 | 18,203 | 21,090.1 | 18,577.2 | 19,717.5 |
| 2026-02 | 20,874 | 19,221 | 22,782.0 | 20,809.5 | 21,519.3 |
| 2026-03 | 24,984 | 23,360 | 25,198.3 | 24,000.3 | 24,983.6 |
| 2026-04 | 24,191 | 23,179 | 23,451.1 | 23,005.7 | 24,427.2 |
| 2026-05 | 27,373 | 26,171 | 25,853.1 | 25,218.7 | 27,170.5 |
| 2026-06 | 24,586 | 23,399 | 25,356.1 | 23,630.9 | 25,033.9 |
| 2026-07 | 26,161 | 25,024 | 26,665.3 | 24,336.5 | 25,770.7 |
| 2026-08 | 27,309 | 26,435 | 28,082.8 | 25,840.0 | 27,224.7 |
| 2026-09 | 23,571 | 22,369 | 25,597.1 | 22,609.3 | 23,580.6 |
| 2026-10 | 25,718 | 24,528 | 27,171.0 | 24,105.4 | 25,340.9 |
| 2026-11 | 29,878 | 28,902 | 30,944.5 | 28,199.8 | 29,464.6 |

PAGEBREAK
# Appendix C. Planning Forecast, December 2026–November 2027

NOINDENT Values are millions of current dollars. The point forecast and the 80 percent band are from SARIMA(0, 1, 1)(1, 1, 1)12, refit through November 2026.

| Month | Point | Low 80% | High 80% |
| --- | --- | --- | --- |
| 2026-12 | 40,157.2 | 37,493.1 | 42,821.4 |
| 2027-01 | 20,832.5 | 16,248.5 | 25,416.5 |
| 2027-02 | 22,314.9 | 16,404.8 | 28,225.0 |
| 2027-03 | 26,219.8 | 19,230.9 | 33,208.6 |
| 2027-04 | 25,716.8 | 17,794.6 | 33,638.9 |
| 2027-05 | 28,683.4 | 19,927.0 | 37,439.9 |
| 2027-06 | 26,122.8 | 16,604.8 | 35,640.7 |
| 2027-07 | 27,433.8 | 17,211.0 | 37,656.7 |
| 2027-08 | 28,773.9 | 17,891.7 | 39,656.1 |
| 2027-09 | 24,957.4 | 13,453.6 | 36,461.3 |
| 2027-10 | 26,976.6 | 14,883.1 | 39,070.1 |
| 2027-11 | 31,197.0 | 18,541.2 | 43,852.7 |

PAGEBREAK
# Appendix D. Store Ranking in the Order File

NOINDENT Revenue is garment revenue in dollars for 2023–2024. Store names are labels in the synthetic file and do not identify real stores. Source: Stratum retail sales file joined to the store table.

| Store | Name | Region | Type | Revenue | Share | Cumulative |
| --- | --- | --- | --- | --- | --- | --- |
| S011 | Newark Flagship | Northeast | Flagship | 83,374.39 | 9.39% | 9.39% |
| S010 | Boston Flagship | Northeast | Flagship | 83,331.68 | 9.39% | 18.78% |
| S006 | Columbus Standard | Midwest | Standard | 50,978.61 | 5.74% | 24.52% |
| S017 | Atlanta Standard | South | Standard | 50,364.81 | 5.67% | 30.20% |
| S015 | Austin Standard | South | Standard | 50,332.03 | 5.67% | 35.86% |
| S008 | Minneapolis Standard | Midwest | Standard | 49,622.46 | 5.59% | 41.45% |
| S004 | Phoenix Standard | West | Standard | 48,235.30 | 5.43% | 46.89% |
| S019 | Tampa Standard | South | Standard | 47,447.45 | 5.34% | 52.23% |
| S014 | Pittsburgh Standard | Northeast | Standard | 46,665.63 | 5.26% | 57.49% |
| S002 | Portland Standard | West | Standard | 45,964.09 | 5.18% | 62.67% |
| S005 | Chicago Standard | Midwest | Standard | 43,498.79 | 4.90% | 67.57% |
| S003 | San Jose Outlet | West | Outlet | 36,209.17 | 4.08% | 71.65% |
| S001 | Seattle Outlet | West | Outlet | 34,191.36 | 3.85% | 75.50% |
| S018 | Nashville Outlet | South | Outlet | 33,362.13 | 3.76% | 79.26% |
| S007 | Minneapolis Outlet | Midwest | Outlet | 32,787.54 | 3.69% | 82.95% |
| S013 | Pittsburgh Outlet | Northeast | Outlet | 32,528.84 | 3.66% | 86.61% |
| S009 | Boston Outlet | Northeast | Outlet | 31,132.52 | 3.51% | 90.12% |
| S016 | Austin Outlet | South | Outlet | 29,806.15 | 3.36% | 93.48% |
| S020 | Tampa Outlet | South | Outlet | 29,341.57 | 3.31% | 96.78% |
| S012 | Newark Outlet | Northeast | Outlet | 28,549.37 | 3.22% | 100.00% |
