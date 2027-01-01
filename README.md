<div align="center">

# E-Commerce Sales Analytics

**Sales Performance & Business Intelligence | Microsoft Excel**

A complete analytics case study that turns an inconsistent transaction dataset into a validated, interactive management dashboard — supported by business requirements, a traceable data-quality process and evidence-based recommendations.

![Microsoft Excel](https://img.shields.io/badge/Microsoft_Excel-217346?style=flat-square&logo=microsoftexcel&logoColor=white)
![Domain](https://img.shields.io/badge/Domain-E--Commerce-24478B?style=flat-square)
![Reporting period](https://img.shields.io/badge/Period-2024--2025-56677D?style=flat-square)
![Review status](https://img.shields.io/badge/Status-Provisional_Review-B7791F?style=flat-square)

[Dashboard](#dashboard) · [Business Findings](#business-findings) · [Data Quality](#data-quality--validation) · [Documentation](#project-documentation) · [Getting Started](#getting-started)

</div>

## Dashboard

![E-Commerce Sales Performance Dashboard](deliverables/Dashboard_Preview.png)

<p align="center">
  <a href="deliverables/Ecommerce_Sales_Final.xlsx"><strong>Open Excel Dashboard</strong></a> &nbsp; | &nbsp;
  <a href="docs/Final_Project_Report.pdf"><strong>Read Management Report</strong></a>
</p>

### Performance at a glance

| Net sales | Valid orders | Units sold | Average order value |
|:---:|:---:|:---:|:---:|
| **₹9.13 Cr** | **1,497** | **6,626** | **₹60,976.31** |

**Total discounts:** ₹85.59 lakh &nbsp; | &nbsp; **Reporting period:** January 2024 – December 2025

Figures represent the verified eligible records in the supplied simulated dataset, with all dashboard filters set to **All**.

## Business context

Sales management needs a consistent view of transaction performance across reporting periods, regions, states, product categories and individual products. The source contains duplicate transactions, incomplete values, inconsistent formatting and conflicting geographic information. Reporting directly from the raw data could produce misleading results.

**Objective:** Develop a single-page Excel dashboard that allows management to explore sales performance, monitor commercial KPIs and identify opportunities for deeper business investigation.

### Business questions

- How did net sales and order activity change between 2024 and 2025?
- Which regions and states contributed the most revenue?
- Which product categories and individual products lead sales performance?
- What is the total discount amount, and how does it vary across selected segments?
- Can management independently explore these metrics by year, region, state and category?

The complete scope, KPI definitions and acceptance criteria are recorded in the [Business Requirement Document](docs/BRD.pdf).

## Business findings

| Finding | Evidence | Business implication |
|---|---|---|
| **Sales growth** | 2025 net sales reached ₹4.93 Cr, up **17.2%** from ₹4.20 Cr in 2024. | Review the factors behind the year-on-year growth. |
| **Regional contribution** | West delivered **₹2.80 Cr**, approximately 30.7% of eligible net sales. | Examine product mix and sales performance across regions. |
| **Leading state** | Gujarat generated **₹77.46 lakh** in net sales. | Investigate the state's sales drivers before prioritizing expansion. |
| **Category leader** | Electronics contributed **₹4.01 Cr**, approximately 43.9% of eligible net sales. | Review pricing, discount and volume patterns within the category. |
| **Leading product** | Gaming Laptop generated **₹76.87 lakh**, the highest eligible product revenue. | Investigate availability, demand and product-level performance. |

These findings are descriptive, not causal. Profitability cannot be established because product costs and operating expenses are not supplied. See the [management report](docs/Final_Project_Report.pdf) for additional findings and limitations.

## Data quality & validation

The original input is retained unchanged. Every material correction must be traceable to a cleaning rule or supplied reference evidence.

| Audit observation | Result |
|---|---:|
| Raw transaction rows | 1,550 |
| Exact duplicate rows excluded | 50 |
| Missing source cells | 80 |
| Noncanonical nonblank cells | 328 |
| Confirmed reference values matched | 84 |
| Unresolved geography records held | 3 |
| **Verified eligible transactions** | **1,497** |

> **Reconciliation:** 1,550 raw rows = 50 exact duplicates + 3 held exceptions + 1,497 eligible transactions.

The three unresolved geography conflicts have not been assigned invented locations. They remain in the exception register, with potential net sales of **₹1,94,515**, excluded from the reported KPIs until a documented disposition is available.

The independent verification run passed **11 data controls and 9 dashboard calculation-engine filter scenarios**. Microsoft Excel desktop UAT, actual repository review and formal business sign-off remain pending.

[Completed data audit](docs/Data_Quality_Audit.xlsx) · [Cleaning evidence](docs/Cleaning_Log.csv) · [Exception register](docs/Exceptions_Register.csv) · [Validation results](docs/Data_Validation_Results.csv) · [Verification summary](verification/verification_summary.md)

## Analytics workflow

```mermaid
flowchart TD
    A["Business requirements & KPI definitions"] --> B["Project planning & task breakdown"]
    B --> C["Source profiling & data audit"]
    C --> D["Cleaning & transformation"]
    D --> E["Data validation & reconciliation"]
    E --> F["Exploratory analysis"]
    F --> G["Interactive Excel dashboard"]
    G --> H["Testing & business findings"]
    H --> I["Documentation & handover"]
    I --> J["Reviewer acceptance"]
    classDef stage fill:#edf3fa,stroke:#24478b,color:#243447;
    class A,B,C,D,E,F,G,H,I,J stage;
```

### Calculation methodology

| KPI | Definition |
|---|---|
| Gross sales | Quantity × Unit Price, rounded per transaction |
| Discount amount | Gross Sales × Discount Percentage / 100 |
| Net sales | Gross Sales − Discount Amount (before tax) |
| Valid orders | Count of unique eligible order identifiers |
| Units sold | Sum of eligible quantities |
| Average order value | Net Sales / Valid Orders; n.a. when no orders match |

The dashboard uses Excel Tables, formula-driven summaries, four data-validation dropdowns and native charts. Results use consistent filter conditions across all headline KPIs and charts. The [metric specification](docs/KPI_And_Transformation_Spec.md) describes the detailed transformation rules and rounding conventions.

## Project documentation

| Phase | Deliverable | Purpose |
|---|---|---|
| Initiation | [BRD](docs/BRD.pdf) | Business objective, requirements and acceptance criteria |
| Data understanding | [Data Dictionary](docs/Data_Dictionary.xlsx) | Field definitions, expected types and business rules |
| Audit | [Data Quality Review](docs/Data_Quality_Review.pdf) | Source profiling and quality observations |
| Preparation | [Cleaning Log](docs/Cleaning_Log.csv) | Original and revised values, evidence and applied rules |
| Exceptions | [Exception Register](docs/Exceptions_Register.csv) | Unresolved records and required disposition |
| Validation | [Validation Results](docs/Data_Validation_Results.csv) | Executed independent checks |
| Testing | [UAT Checklist](workflow/UAT_Checklist.md) | Dashboard and stakeholder acceptance tests |
| Delivery | [Final Project Report](docs/Final_Project_Report.pdf) | Results, recommendations and review status |

## Repository structure

```text
ecommerce-sales-analytics/
├── .github/            # Issue and pull request templates
├── data/
│   ├── raw/            # Unmodified source workbook
│   └── processed/      # Prepared, eligible transaction data
├── docs/               # Requirements, audit, logs and reports
├── deliverables/       # Interactive Excel dashboard and preview
├── verification/       # Independent checks and reproducibility
├── workflow/            # Tasks, planning, UAT and change log
├── .gitignore
└── README.md
```

Project execution is tracked through [13 live GitHub issues](https://github.com/vipulsystems/ecommerce-sales-analytics/issues), including the 12 work packages and a separate data-quality exception issue. The [issue register](workflow/GitHub_Issues.md), [project board template](workflow/Project_Board.csv), [project control plan](workflow/Project_Control.md) and [change log](workflow/CHANGELOG.md) provide the planning baseline. Analyst assignments, desktop UAT, pull request review and formal business acceptance remain pending.

**GitHub Projects:** [Live Delivery Board](https://github.com/users/vipulsystems/projects/4) · [Delivery milestones](https://github.com/vipulsystems/ecommerce-sales-analytics/milestones) · [Issue labels](https://github.com/vipulsystems/ecommerce-sales-analytics/labels). The board contains all 13 issues, with phase milestones, P1/P2 priorities, and a six-stage Kanban workflow (Backlog, Ready, In progress, In review, Blocked, Done). The [setup guide](workflow/GITHUB_PROJECT_SETUP.md) and [provisioning script](workflow/setup_github_project.py) are retained for reference; do not rerun provisioning for the existing board.

## Getting started

1. Download or clone this repository.
2. Open [Ecommerce_Sales_Final.xlsx](deliverables/Ecommerce_Sales_Final.xlsx) in Microsoft Excel desktop.
3. Navigate to the **Dashboard** worksheet.
4. Select a year, region, state or category using the yellow dropdowns.
5. Set all four dropdowns to **All** to restore the overall results.

The **Analysis** worksheet contains filter-driven summaries, while **Clean_Sales** contains the verified reporting population. The [Excel execution guide](docs/Excel_Execution_SOP.md) explains the full process and includes a separate PivotTable/slicer exercise. Native PivotTables are not prebuilt in the delivered reference dashboard.

### Independent verification (optional)

Python is not required to use the Excel workbook. For independent reproduction of source profiling, cleaning evidence and calculated reference results, run the following from the repository root:

```bash
python -m pip install -r verification/requirements.txt
python verification/reproduce.py
```

The script regenerates supporting CSV and JSON evidence; it does not rebuild the Excel dashboard. If the source or a cleaning decision changes, refresh the prepared workbook and repeat the validation process.

## Project status & limitations

- This is a simulated e-commerce business case, not a live corporate production extract.
- Reported metrics exclude three unresolved geographic records; approval of their disposition is pending.
- No profit, inventory, returns, forecasts or customer lifetime value are claimed because the necessary source facts are unavailable.
- Calculation-engine verification has been completed. Native Excel desktop UAT, actual pull request review and formal sign-off are separate outstanding steps.

---

<sub>Microsoft Excel · Data Quality · Business Analysis · Dashboard Development · Reproducible Reporting</sub>
