# GitHub issues - copy each section into a separate issue

## TASK-01: Project Initialization & Repository Setup

Suggested label: Project Setup | Priority: High
## Objective
Initialize the project repository and establish an organized folder structure.
## Tasks
- [ ] Create the GitHub repository
- [ ] Initialize README.md
- [ ] Clone the repository locally
- [ ] Create project folders
- [ ] Add the original raw dataset
- [ ] Add the Business Requirements Document (BRD)
- [ ] Commit and push the initial project files
## Acceptance Criteria
Repository contains the required files and a clear folder structure.

---

## TASK-02: Business Requirement Review

Suggested label: Requirements | Priority: High
## Objective
Understand the business requirements and confirm the project scope.
## Tasks
- [ ] Review the BRD
- [ ] Understand the business objectives
- [ ] Identify the reporting requirements
- [ ] Confirm KPI definitions and business rules
- [ ] Confirm in-scope and out-of-scope work
- [ ] Record and clarify outstanding questions
## Acceptance Criteria
Requirements, scope and expected deliverables are confirmed.

---

## TASK-03: Data Understanding & Profiling

Suggested label: Data Analysis | Priority: High
## Objective
Inspect the raw dataset before making any changes.
## Tasks
- [ ] Understand the dataset structure and reference sheets
- [ ] Review column names and data types
- [ ] Identify missing values
- [ ] Identify duplicate order IDs
- [ ] Inspect inconsistent text values
- [ ] Detect invalid numeric values
- [ ] Record identified data quality issues
## Deliverable
Data_Quality_Audit.xlsx
## Acceptance Criteria
Issues are documented and the original raw dataset remains unchanged.

---

## TASK-04: Data Cleaning

Suggested label: Data Cleaning | Priority: High
## Objective
Resolve identified quality issues and prepare reliable transaction data.
## Tasks
- [ ] Handle missing values using available evidence
- [ ] Resolve confirmed duplicate records
- [ ] Remove unwanted spaces and characters
- [ ] Standardize customer and employee names
- [ ] Standardize city, state and region values
- [ ] Verify inconsistent product categories
- [ ] Standardize date formats and numeric values
- [ ] Maintain a log of material corrections
## Deliverable
Clean_Sales (final workbook / processed CSV), Cleaning_Log.csv
## Acceptance Criteria
Critical defects are resolved and corrections are documented.

---

## TASK-05: Data Transformation

Suggested label: Data Transformation | Priority: High
## Objective
Prepare the cleaned dataset for analysis and reporting.
## Tasks
- [ ] Extract year and month from order dates
- [ ] Calculate gross sales
- [ ] Calculate discount amount
- [ ] Calculate net sales excluding tax
- [ ] Create required derived fields
- [ ] Apply consistent data types
- [ ] Convert the prepared data into an Excel Table
## Acceptance Criteria
Prepared data contains the required reporting fields and calculations.

---

## TASK-06: KPI Calculation

Suggested label: Business Metrics | Priority: High
## Objective
Calculate the business performance indicators defined in the BRD.
## Tasks
- [ ] Calculate total net sales
- [ ] Calculate the number of valid unique orders
- [ ] Calculate total units sold
- [ ] Calculate average order value
- [ ] Calculate total discount amount
- [ ] Reconcile the measures with transaction data
## Acceptance Criteria
All KPI values follow the agreed business definitions and reconcile.

---

## TASK-07: Exploratory Data Analysis

Suggested label: EDA | Priority: High
## Objective
Identify sales patterns and business performance using Excel PivotTables.
## Tasks
- [ ] Analyze monthly and yearly net sales trends
- [ ] Compare sales performance across regions
- [ ] Analyze state-wise sales
- [ ] Compare product category contributions
- [ ] Identify top-performing products
- [ ] Analyze discount patterns
- [ ] Record preliminary observations
## Acceptance Criteria
Analysis answers the reporting questions specified in the BRD.

---

## TASK-08: Interactive Dashboard Development

Suggested label: Dashboard | Priority: High
## Objective
Build a single-page interactive Excel dashboard for management.
## Tasks
- [ ] Design the dashboard layout
- [ ] Create the required KPI cards
- [ ] Create the monthly sales trend chart
- [ ] Add region and state analysis
- [ ] Add category and product analysis
- [ ] Add year, region, state and category filters
- [ ] Connect filters to relevant PivotTables
- [ ] Apply readable formatting and check interactivity
## Acceptance Criteria
Dashboard is readable, interactive and meets the agreed requirements.

---

## TASK-09: Testing & Validation

Suggested label: Quality Assurance | Priority: High
## Objective
Verify the accuracy and functionality of the Excel solution.
## Tasks
- [ ] Reconcile headline KPIs with the prepared data
- [ ] Verify PivotTable and chart calculations
- [ ] Test individual dashboard filters
- [ ] Test combined filter selections
- [ ] Test filter reset and empty results
- [ ] Check formulas for errors
- [ ] Verify one-page landscape layout
- [ ] Document test outcomes and fix defects
## Deliverable
Validation_Report.xlsx
## Acceptance Criteria
All critical tests pass and any remaining limitations are documented.

---

## TASK-10: Business Insights & Recommendations

Suggested label: Business Insights | Priority: Medium
## Objective
Convert analytical findings into useful business recommendations.
## Tasks
- [ ] Identify significant sales trends
- [ ] Identify high-performing markets
- [ ] Identify underperforming segments
- [ ] Review product and category contributions
- [ ] Document at least three evidence-based findings
- [ ] Provide actionable recommendations
- [ ] Record limitations and assumptions
## Acceptance Criteria
Findings are supported by data and recommendations address the objective.

---

## TASK-11: Project Documentation

Suggested label: Documentation | Priority: Medium
## Objective
Prepare the documents required to review and maintain the project.
## Tasks
- [ ] Update README.md
- [ ] Document business objectives and data sources
- [ ] Finalize the data dictionary
- [ ] Finalize the data cleaning log
- [ ] Document KPI definitions and test results
- [ ] Add the dashboard screenshot
- [ ] Record findings and recommendations
- [ ] Organize final repository files
## Acceptance Criteria
Another analyst can understand, review and reproduce the project.

---

## TASK-12: Final Project Review & Handover

Suggested label: Delivery | Priority: High
## Objective
Submit the completed analytics solution for review and final approval.
## Tasks
- [ ] Verify all required deliverables
- [ ] Commit and push final changes
- [ ] Open a pull request for review
- [ ] Request project lead feedback
- [ ] Address review comments
- [ ] Merge approved changes
- [ ] Present the dashboard and findings
- [ ] Obtain final project approval
## Acceptance Criteria
Project lead confirms the agreed requirements have been satisfied.