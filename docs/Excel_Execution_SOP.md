# Excel execution SOP - junior analyst
**No Python required.** Keep the original workbook unchanged. Work on a copy. Excel 365 desktop is recommended; use English function names.

## Day 1 - kickoff, documentation and audit (TASK-01/02/03)
1. Read BRD requirements BR-01–BR-08 and AC-01–AC-05. Clarify grain, KPI definitions, period, authority for geography and exclusions.
2. Create repository and Project board. Add BRD, raw input and README. Commit. Start profiling issue.
3. Copy Raw_Sales to Staging in working workbook. Add Source_Row to preserve the original Excel row number. Ctrl+T; name table Staging. Do not sort before assigning Source_Row.
4. Profile with =ROWS(Staging[Order_ID]), =COUNTBLANK(Staging[Order_Date]), =COUNTA(UNIQUE(FILTER(Staging[Sales_Rep],Staging[Sales_Rep]<>""))). Filter blanks, inspect distinct lists and mixed types. Profile all 13 fields, use all six reference sheets where applicable.
5. Exact duplicates: Data > Remove Duplicates on a separate copy, select all 13 original source columns, NOT Source_Row. Retain first and log deleted source rows. Independently check normalized ID collisions (COUNTIF). Never delete conflicting records without review.
6. Complete and review data audit before cleaning.

## Day 2 - cleaning and transformation (TASK-04/05)
Make helper columns. Compare old/new and retain raw row/ID. Record material field changes before replacing.
- ID: =UPPER(TRIM(CLEAN(SUBSTITUTE(A2,CHAR(160)," ")))).
- Names: =TRIM(CLEAN(SUBSTITUTE(SUBSTITUTE(D2,CHAR(160)," "),CHAR(9)," "))). NBSP (CHAR(160)) is why ordinary TRIM can leave visually identical values. Match rep against approved Sales employees using exact lookup. Do not invent names.
- Date: preserve valid serial dates; use Text to Columns Date DMY on DD/MM/YYYY strings and explicit parsing for ISO/DD-MMM-YYYY. Reject impossible dates (e.g. 31/02/2025), do not let DATE silently roll them into March. Use Order_Review for invalid/missing dates.
- Quantity: remove "pcs"/"units" using SUBSTITUTE then VALUE. Reject zeros, negatives and nonintegers. Price: remove INR/rupee symbol and commas before VALUE; N/A is not zero. Discount: remove % in text, multiply raw fractions by 100, leave points as points; test 0–100.
- For confirmed correction, create a key in Order_Review = normalized Order_ID & "|" & Field_Confirmed, name table Review. Use exact lookup e.g. =XLOOKUP(CleanID&"|Quantity",Review[Key],Review[Confirmed_Number],"Not confirmed",0). For dates use Confirmed_Date, for names Confirmed_Text. Do not match order alone.
- Category: XLOOKUP Product from Product_Master. Build explicit city alias table; match State_Code and names using Location_Master. Compare city/state/region, apply corroboration rule in KPI spec. Record uncertain conflicts as exceptions.
- For every material change document original row, order ID, field, before, after, rule, evidence. For unresolved rows record reason and commercial exposure, where calculable.
- Create Clean_Sales Excel table containing only verified eligible rows, then add formulas from KPI spec.
- Reconcile: raw rows = exact duplicate removals + eligible rows + held rows. Check unique IDs, blanks, ranges, valid dates and master mappings. Exception dispositions require lead approval.

## Day 3 - analysis (TASK-06/07)
Select CleanSales table > Insert > PivotTable. Build:
1. Year/Year_Month in Rows, Sum of Net_Sales in Values.
2. Region, State each in Rows, Sum of Net_Sales.
3. Category, Product each in Rows, Sum of Net_Sales.
4. KPI pivot: Sum Net_Sales; Count Order_ID; Sum Quantity; Sum Discount_Amount. AOV = sum net / count orders, not average of grouped averages.
Sort state/product descending; optionally Value Filters > Top 10 > change to Top 5 by Sum of Net_Sales. Use separate KPI pivot without top-N restriction. Reconcile all totals before ranking.

## Day 4 - dashboard and UAT (TASK-08/09/10)
- Build a landscape dashboard with five KPI cards, monthly trend, region/category comparisons and state/product rankings. Use consistent currency and duration.
- For pivot dashboard: copy the first pivot so all use the same cache; Insert Slicer for Year, Region, State, Category. Slicer > Report Connections tick relevant pivots. Use Clear Filter to reset; GETPIVOTDATA can connect cards. Test no-match and reset.
- Reference solution: four validated dropdowns, Included helper, SUMIFS, rankings and native editable charts. This is a formula implementation, not native PivotTables.
- Optional geographic filled map: select state summary + Country = India; Insert > Maps > Filled Map if edition and online mapping support it. Check geography. State bar chart is the reliable fallback.
- Execute Filter_Test_Expected cases; record actual results. Check normal zoom and landscape Print Preview. Capture screenshot.
- Draft business findings with evidence, practical recommendations and limitations. No profit or causal claims from sales alone.

## Day 5 - handover (TASK-11/12)
Complete README, audit and cleaning docs, validation report, final report and screenshot. Open actual GitHub PR, request review, apply feedback. Record approval or rework only after review. Do not falsely mark checks or approval complete.
