# E-Commerce Sales Performance Analytics

**Project:** ECA-BRD-001 | **Role:** Junior Data Analyst | **Period:** 2024–2025 | **Tool:** Microsoft Excel desktop

## Objective
Provide a reliable single-page management dashboard for orders, net sales, units, discounts, average order value, monthly trends and performance by state, region, category and product. This is a simulated classroom business case; the supplied seven-sheet extract and references are the authorized data, not a live company's production extract.

## Reference results
| Metric | Value |
|---|---:|
| Verified net sales | INR 91,281,537.50 |
| Valid orders | 1,497 |
| Units sold | 6,626 |
| Average order value | INR 60,976.31 |
| Discount amount | INR 8,559,362.50 |
| Potential net sales held outside results | INR 194,515.00 |

1,550 raw rows minus 50 exact duplicates and 3 held geography conflicts = 1,497 eligible transactions. All 84 supplied field confirmations were matched. No unsupported correction was made. Metrics are provisional pending disposition of held orders and human approval.

## Repository layout
- data/raw/ — preserved original workbook
- data/processed/ — eligible cleaned transactions, with derived metrics
- docs/ — issued BRD, dictionary, completed audit, correction and exception logs, reconciliation, metric contract, Excel SOP, requirement traceability and business report
- deliverables/ — final interactive Excel workbook and dashboard screenshot
- workflow/ — copy/paste GitHub issues, project board, project control, UAT checklist and change log
- verification/ — reproducible independent reference calculations and filter-test evidence
- .github/ — issue and pull request templates

## Use the workbook
Open the Dashboard tab in Microsoft Excel desktop. Choose values in the four yellow dropdowns, select All in each to reset. An inconsistent combination (e.g. East + Goa) returns zero orders and net sales with n.a. AOV. Analysis shows filter-driven summaries and dynamic ranks; Clean_Sales contains the named CleanSales Excel table. The dashboard uses SUMIFS and native charts; the native PivotTable/slicer classroom exercise is provided in the Excel SOP, not prebuilt. The three open rows are excluded consistently across all measures.

## Optional independent verification (instructor)
Python is NOT required for the student Excel workflow. The verification script reads the raw workbook, regenerates CSVs and JSON, and checks reconciliation; it does not rewrite the Excel dashboard.

    python -m pip install -r verification/requirements.txt
    python verification/reproduce.py

If the source changes, repeat approved cleaning, refresh Excel and rerun checks.

## Submission
Submit the actual repository URL, PR URL, final workbook, screenshot, audit and validation evidence, and management report. Obtain actual review comments and approval or rework decision. Do not upload confidential company data to a public repository.

## Deliverable naming note
The issued issue-register PDF is retained as a historical template. In this reference package, the cleaned dataset is Clean_Sales.csv and the Clean_Sales worksheet; the row-level log and validation evidence are CSVs and are also grouped in the completed Data_Quality_Audit workbook.
