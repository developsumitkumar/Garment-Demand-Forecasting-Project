# Sales Trends and Demand Forecasting in Apparel Retail

Project documents for the garment-demand study described in the project instructions. The report title is seven words.

## What was analyzed

- **Industry demand, 36 months.** U.S. Census Bureau clothing and clothing accessory store sales, not seasonally adjusted, January 2023 through December 2025 (FRED series RSCCASN). Forecasts are checked on January through November 2026 and then extended through November 2027.
- **Product, region, channel, price, and discount, 24 months.** Stratum retail sales practice file, January 2023 through December 2024, restricted to apparel and footwear and joined to the store table. The publisher describes this file as synthetic data. The report says so throughout. It is not the ledger of a real manufacturer.

## Documents

| File | Purpose |
| --- | --- |
| `output/Project_Report.docx` | Full project report |
| `output/Extended_Abstract.docx` | Extended abstract |
| `output/Viva_Preparation.docx` | Five preparation answers. Official viva questions are released after upload. |
| `output/Guide_Resume_Template.docx` | Blank guide resume for the real guide to complete |
| `output/Project_Report.pdf` | PDF copy of the report |

## Before submission

1. Replace every bracketed placeholder: student name, enrollment number, program, university, and guide name.
2. Have the project guide sign the certificate. Sign the student declaration yourself. Do not submit unsigned certificate pages.
3. Replace the guide-resume template with the guide’s own resume. The guide must be a post graduate with at least 10 years of work experience.
4. Run the plagiarism check required by the university and attach that report. This folder does not contain a plagiarism certificate.
5. Answer the five official viva questions after they are released. The preparation document is study material for that step.
6. Keep the uploaded project file within the stated size limit.

## Reproduce the numbers

```bash
.venv/bin/python analysis.py
```

The script reads `data/` and writes `output/results.json` and the figures used in the report.
