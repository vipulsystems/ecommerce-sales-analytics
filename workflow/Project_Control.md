# Project control and delivery plan
**Project:** ECA-BRD-001 | **Review owner:** Vipul Sir | **Type:** Individual junior analyst training case

Roles: Project Lead confirms scope, business rules and exception disposition. Junior Analyst audits, cleans, analyzes, tests, documents and submits PR. Business Reviewer evaluates usefulness (simulated role).

| Day | Outcome | Review gate |
|---|---|---|
| 1 | BRD acknowledged, repo initialized, audit | Scope and quality risks |
| 2 | Eligible dataset, correction log | Exception decisions and row reconciliation |
| 3 | KPI and analysis | Independent totals |
| 4 | Dashboard and insights | Filter UAT, visual/print check |
| 5 | PR, report, handover | Review feedback and acceptance |

## Git and GitHub
Create private or public repository only as appropriate; classroom files are simulated. Make one branch per logical work package. Binary Excel cannot meaningfully line-diff; commit CSV/log evidence alongside spreadsheets.

    git clone <your-repository-url>
    cd <repository-folder>
    git switch -c feature/data-audit
    git add README.md docs/ data/raw/
    git commit -m "docs: baseline requirements and source audit"
    git push -u origin feature/data-audit

Create PR, link actual issue #, and request review. After reviewed merge: git switch main, git pull, create the next branch.
Board statuses: Backlog, Ready, In progress, In review, Blocked, Done. Use [Delivery Board](https://github.com/users/vipulsystems/projects/4) for live work; Project_Board.csv is a planning baseline. The 13 live issues are grouped across five milestones. Assign actual owner and dates at kickoff. Do not fabricate GitHub actions or approval.
Change control: document requested change, affected BR/AC, impact, authorization, linked issue. Never silently change revenue definition or source corrections. Escalate unresolved exceptions.
