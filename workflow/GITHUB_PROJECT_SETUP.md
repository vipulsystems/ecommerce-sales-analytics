# GitHub Projects — Delivery Setup

The repository already has **13 live issues**. The project provisioning script connects those existing issues to GitHub Projects V2; it does not create duplicate issues or imply that the supplied training case has been reviewed or approved.

## One-time installation and authentication (Windows)

Install GitHub CLI if it is not already available:

```powershell
winget install --id GitHub.cli --exact
```

Open a fresh PowerShell or Git Bash terminal. Authenticate as `vipulsystems` through the official device/browser flow, and grant the GitHub Projects scope:

```powershell
gh auth login --hostname github.com --web
gh auth refresh -h github.com -s project
gh auth status
```

Do not paste credentials or personal access tokens into files, Git, or chat.

## Provision the live project

From the local repository root, pull the latest changes and inspect the plan before applying it.

```powershell
git pull
python workflow/setup_github_project.py
python workflow/setup_github_project.py --apply
```

If this is a new local checkout, clone the repository first. Use `--public` with `--apply` only if you deliberately want to make the Projects board publicly visible. The script otherwise preserves GitHub's visibility setting and does not alter repository access.

The output prints the actual project URL and verifies how many of the 13 intended issues are present. It requires the GitHub CLI to have repository access and the `project` scope. No extra Python packages are required.

## Delivery control

| Status | Entry criterion |
| --- | --- |
| Backlog | Work is identified; prerequisite work may still be outstanding. |
| Ready | The prerequisites and acceptance criteria are understood. |
| In Progress | An assigned analyst has started the work. |
| In Review | Evidence, checklist, or pull request is ready for review. |
| Blocked | An obstacle prevents progress; add a comment explaining the blocker. |
| Done | Evidence is reviewed and the acceptance criteria are satisfied. |

The board provisions five milestones, P1/P2 priority, phase labels, project fields, a native delivery Kanban, master work register, P1 view, review queue, and native issue dependencies when supported by the authenticated API. If the view API is unavailable, create the views in the project UI using the layout menu.

| Milestone | Exit condition |
| --- | --- |
| Day 1 - Kickoff and Audit | Requirements understood; raw source profiled; audit reviewed. |
| Day 2 - Data Preparation | Cleaning and reconciliation pass; exceptions documented. |
| Day 3 - Analysis | KPI and EDA evidence agree with eligible source data. |
| Day 4 - Dashboard and UAT | Interactions, filter cases and management findings reviewed. |
| Day 5 - Handover | Report, documentation, actual review and handover completed. |

Dates and owners are intentionally not invented. Assign actual students or contributors and choose due dates at kickoff.

### Instructor demonstration

1. Open the project URL printed by the script. Select **Delivery Kanban**.
2. Assign a real analyst to a Ready issue; move it to In Progress.
3. Create a feature branch and commit the task evidence with the issue reference.
4. Link the pull request and move the issue into In Review.
5. Review the acceptance criteria. Approve and close only when the evidence is satisfactory.
6. Keep the unresolved geography issue open and document a genuine disposition before final handover.

### Change control and safe reruns

Run the same script again to reuse the matching project and existing issues, labels, fields and milestones. It leaves existing item status, priority, phase, assignees and closed/open state unchanged. It does not delete, close, or merge anything. Review any warnings; if a native dependency request is unavailable, the issue-body dependency links remain usable. The setup script was syntax checked and dry-run tested; the live authenticated GraphQL/REST operations must be verified in your account after execution.

Official reference: [GitHub CLI Projects](https://cli.github.com/manual/gh_project) and [GitHub Projects GraphQL reference](https://docs.github.com/en/graphql/reference/projects).
