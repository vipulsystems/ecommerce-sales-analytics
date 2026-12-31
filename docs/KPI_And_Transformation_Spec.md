# KPI and transformation specification
**ECA-BRD-001 | 2024–2025 | INR**

Grain: one valid unique Order_ID per eligible transaction. Net sales exclude tax. No profit KPI because costs are not supplied.

| Derived field | Excel formula in CleanSales table | Meaning |
|---|---|---|
| Gross_Sales | =ROUND([@Quantity]*[@Unit_Price],2) | Quantity times unit price |
| Discount_Amount | =ROUND([@Gross_Sales]*[@[Discount_%]]/100,2) | Discount in percentage points |
| Net_Sales | =[@Gross_Sales]-[@Discount_Amount] | After discount, before tax |
| Tax_Rate | =XLOOKUP([@Category],Tax_Table[Category],Tax_Table[Tax_Rate],"Unmapped",0) | Sample tax reference; create named reference table first |
| Tax_Amount | =ROUND([@Net_Sales]*[@Tax_Rate],2) | Sample tax |
| Invoice_Total | =[@Net_Sales]+[@Tax_Amount] | Includes sample tax, not revenue |
| Year | =YEAR([@Order_Date]) | Calendar year |
| Month | =MONTH([@Order_Date]) | Month number |
| Year_Month | =TEXT([@Order_Date],"yyyy-mm") | Chronological group key |

In reference workbook Tax_Rate is a verified imported reference value. Tax is a sample, not a statutory claim. Included flag is 1 only when all dashboard filters match; All is unrestricted. Orders = count included IDs, AOV = net / orders, n.a. if zero. Round gross and discount per transaction to paise. Do not average group averages.

Discount_% stores percentage points (10 = 10%, raw fraction 0.10 normalized to 10; text 10% normalized to 10). Do NOT apply percentage formatting directly to percentage points. Tax_Rate stores fractions (0.18 = 18%).

## Data cleaning decision register
- R01: exact raw repeats only. Keep first source row; conflicting duplicate IDs require review.
- R02: trim/uppercase IDs, normalize NBSP and whitespace.
- R03: use Order_Review keyed by normalized order ID AND field; log evidence.
- R04: deterministic parsing of DD/MM/YYYY, ISO, DD-MMM-YYYY, pcs/units, INR/rupee text, fractions and percent text. Do not infer N/A, dash, negative or impossible values without review.
- R05: approved Product_Master maps product to category including blanks/typos.
- R06: normalize rep and match approved Sales employees, customer whitespace only; confirmed blanks from Order_Review.
- R07: normalize aliases: Bangalore, Madras, Cochin, Bombay, Calcutta, Panjim, Ahemdabad, Bhubaneshwar. City/state agreement identifies master region; city+region uniquely corroborating a city corrects state; state+region uniquely corroborating state recovers city only in this case's one-city-per-state master. If conflicting city and state share the raw region, hold for data-owner review. This case-specific policy is not a general rule for India.
