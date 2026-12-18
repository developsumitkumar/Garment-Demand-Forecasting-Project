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
