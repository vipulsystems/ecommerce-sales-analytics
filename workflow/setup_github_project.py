#!/usr/bin/env python3
"""Provision the real GitHub Projects V2 delivery board for this repository.

Dry-run is the default. Use --apply after authenticating GitHub CLI. The script
never requests a token, never closes issues, and does not assign or fabricate work.
It reuses existing issues, milestones, labels, fields, views and matching projects.
"""
import argparse
import json
import shutil
import subprocess
import sys

OWNER = "vipulsystems"
REPO = "ecommerce-sales-analytics"
FULL = f"{OWNER}/{REPO}"
BASE = f"repos/{FULL}"
TITLE = "E-Commerce Sales Analytics | Delivery Board"

# task ID, existing issue number, phase, priority, direct prerequisite issue numbers
TASKS = [
    ("TASK-01", 1, 1, "P1", []),
    ("TASK-02", 3, 1, "P1", [1]),
    ("TASK-03", 4, 1, "P1", [3]),
    ("TASK-04", 2, 2, "P1", [4]),
    ("DQ-01", 12, 2, "P1", [4]),
    ("TASK-05", 5, 2, "P2", [2]),
    ("TASK-06", 7, 3, "P1", [5]),
    ("TASK-07", 6, 3, "P2", [7]),
    ("TASK-08", 10, 4, "P1", [6]),
    ("TASK-09", 9, 4, "P1", [10]),
    ("TASK-10", 8, 4, "P2", [9]),
    ("TASK-11", 11, 5, "P2", [8]),
    ("TASK-12", 13, 5, "P1", [11, 12]),
]
PHASES = {
    1: ("Day 1 - Kickoff and Audit", "Repository, requirements and source audit.", "1D76DB"),
    2: ("Day 2 - Data Preparation", "Cleaning, exception disposition and transformation.", "0E8A16"),
    3: ("Day 3 - Analysis", "KPI calculation, exploration and evidence.", "5319E7"),
    4: ("Day 4 - Dashboard and UAT", "Dashboard, testing and business findings.", "B60205"),
    5: ("Day 5 - Handover", "Documentation, review, approval and handover.", "FBCA04"),
}
STATUSES = [
    ("Backlog", "GRAY", "Not yet ready for execution"),
    ("Ready", "BLUE", "Dependencies checked; ready to pick up"),
    ("In Progress", "YELLOW", "Analyst actively working"),
    ("In Review", "PURPLE", "Evidence or pull request awaiting review"),
    ("Blocked", "RED", "Cannot proceed until an obstacle is resolved"),
    ("Done", "GREEN", "Acceptance criteria met and reviewed"),
]
PRIORITIES = [
    ("P1", "RED", "High priority: required for delivery or quality gate"),
    ("P2", "YELLOW", "Medium priority: supporting analytical deliverable"),
]
PHASE_OPTIONS = [
    (v[0], c, v[1])
    for v, c in zip(PHASES.values(), ("BLUE", "GREEN", "PURPLE", "ORANGE", "GRAY"))
]

class SetupError(RuntimeError):
    pass

def gh(*args, payload=None):
    cmd = ["gh", *args]
    result = subprocess.run(
        cmd, input=(json.dumps(payload) if payload is not None else None),
        capture_output=True, text=True, encoding="utf-8", errors="replace"
    )
    if result.returncode != 0:
        # Never print command input or any authentication credential.
        raise SetupError(result.stderr.strip() or f"GitHub CLI exited {result.returncode}")
    raw = result.stdout.strip()
    if not raw:
        return None
    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        return raw

def rest(path, method="GET", payload=None):
    args = ["api", "--hostname", "github.com", "-X", method, path]
    if payload is not None:
        args += ["--input", "-"]
    return gh(*args, payload=payload)

def rest_list(path, params=""):
    items, page = [], 1
    while True:
        part = rest(f"{path}?{params + '&' if params else ''}per_page=100&page={page}")
        if not isinstance(part, list):
            raise SetupError(f"Expected list at {path}")
        items.extend(part)
        if len(part) < 100:
            return items
        page += 1

def gql(query, **variables):
    out = gh("api", "--hostname", "github.com", "-X", "POST", "graphql", "--input", "-",
             payload={"query": query, "variables": variables})
    if not isinstance(out, dict) or out.get("errors"):
        raise SetupError(f"GraphQL error: {out.get('errors') if isinstance(out, dict) else out}")
    return out["data"]

def mutate(name, typename, data, selection):
    query = f"mutation($input:{typename}!){{ {name}(input:$input){{ {selection} }} }}"
    return gql(query, input=data)[name]

def option(name, color, description, option_id=None):
    out = {"name": name, "color": color, "description": description}
    if option_id:
        out["id"] = option_id
    return out

def read_project(project_id):
    return gql("""
        query($id:ID!){node(id:$id){... on ProjectV2{
          id number title url public shortDescription readme
          repositories(first:100){nodes{id} pageInfo{hasNextPage}}
          fields(first:100){nodes{
            ... on ProjectV2Field{id name dataType}
            ... on ProjectV2SingleSelectField{id name dataType options{id name color description}}
            ... on ProjectV2IterationField{id name dataType}
          } pageInfo{hasNextPage}}
          views(first:100){nodes{id number name layout} pageInfo{hasNextPage}}
        }}}
    """, id=project_id)["node"]

def find_project():
    cursor, candidates = None, []
    owner_id = repo_id = None
    while True:
        data = gql("""
            query($owner:String!,$repo:String!,$after:String){
              user(login:$owner){id projectsV2(first:100,after:$after){
                nodes{id number title url closed} pageInfo{hasNextPage endCursor}
              }}
              repository(owner:$owner,name:$repo){id}
            }
        """, owner=OWNER, repo=REPO, after=cursor)
        owner_id, repo_id = data["user"]["id"], data["repository"]["id"]
        projects = data["user"]["projectsV2"]
        candidates.extend(p for p in projects["nodes"] if p["title"] == TITLE)
        if not projects["pageInfo"]["hasNextPage"]:
            break
        cursor = projects["pageInfo"]["endCursor"]
    if len(candidates) > 1:
        raise SetupError("Multiple projects have the same title. Resolve ambiguity first.")
    if candidates and candidates[0]["closed"]:
        raise SetupError("A matching project exists but is closed. Reopen it manually if intended.")
    if candidates:
        project = read_project(candidates[0]["id"])
        links = project["repositories"]
        if all(x["id"] != repo_id for x in links["nodes"]):
            if links["pageInfo"]["hasNextPage"]:
                raise SetupError("Repository list exceeds 100; verify existing links manually.")
            mutate("linkProjectV2ToRepository", "LinkProjectV2ToRepositoryInput",
                   {"projectId": project["id"], "repositoryId": repo_id},
                   "projectV2{id}")
        print(f"[reuse] {project['url']}", flush=True)
        return project["id"], False
    created = mutate("createProjectV2", "CreateProjectV2Input",
                     {"ownerId": owner_id, "repositoryId": repo_id, "title": TITLE},
                     "projectV2{id number url}")["projectV2"]
    print(f"[created] {created['url']}", flush=True)
    return created["id"], True

def ensure_select(pid, name, desired, new_project=False):
    fields = read_project(pid)["fields"]
    if fields["pageInfo"]["hasNextPage"]:
        raise SetupError("Project has more than 100 fields; cannot safely check duplicates.")
    found = next((f for f in fields["nodes"] if f.get("name") == name), None)
    if not found:
        return mutate("createProjectV2Field","CreateProjectV2FieldInput",
                      {"projectId": pid, "name": name, "dataType": "SINGLE_SELECT",
                       "singleSelectOptions": [option(*x) for x in desired]},
                      "projectV2Field{... on ProjectV2SingleSelectField{id name options{id name}}}")["projectV2Field"]
    if found.get("dataType") != "SINGLE_SELECT":
        raise SetupError(f"Existing field {name} is not a single-select field.")
    existing = {x["name"]: x for x in found["options"]}
    if all(n in existing for n, _, _ in desired):
        return found
    # Preserve all existing options and identities. For a newly-created project,
    # reuse the default Todo ID for Backlog (there are no existing work items).
    amended = []
    for n, color, desc in desired:
        old = existing.get(n)
        if not old and new_project and name == "Status" and n == "Backlog":
            old = existing.get("Todo") or existing.get("To Do")
        amended.append(option(n, old["color"] if old else color,
                              old["description"] if old and old["description"] is not None else desc,
                              old["id"] if old else None))
    used_ids = {x.get("id") for x in amended}
    amended.extend(option(x["name"], x["color"], x["description"] or "", x["id"])
                   for x in found["options"] if x["id"] not in used_ids)
    mutate("updateProjectV2Field","UpdateProjectV2FieldInput",
           {"fieldId": found["id"], "singleSelectOptions": amended}, "projectV2Field{... on ProjectV2SingleSelectField{id}}")
    return next(f for f in read_project(pid)["fields"]["nodes"] if f.get("name") == name)

def ensure_milestones():
    current = {x["title"]: x for x in rest_list(f"{BASE}/milestones", "state=all")}
    numbers = {}
    for phase,(title,description,_) in PHASES.items():
        m = current.get(title)
        if not m:
            m = rest(f"{BASE}/milestones", "POST", {"title":title,"description":description,"state":"open"})
            print(f"[created milestone] {title}", flush=True)
        numbers[phase] = m["number"]
    return numbers

def ensure_labels():
    wanted = {f"phase: {v[0].split(' - ',1)[1].lower()}":(v[2],v[1]) for v in PHASES.values()}
    wanted.update({
        "priority: high": ("B60205","P1 - required for delivery"),
        "priority: medium": ("D4C5F9","P2 - supporting work"),
        "data-quality exception": ("B60205","Requires evidence and documented disposition"),
        "review required": ("5319E7","Requires reviewer acceptance"),
    })
    current = {x["name"].lower() for x in rest_list(f"{BASE}/labels")}
    for name,(color,desc) in wanted.items():
        if name.lower() not in current:
            rest(f"{BASE}/labels","POST",{"name":name,"color":color,"description":desc})
    return wanted

def load_items(pid):
    after, out = None, {}
    while True:
        data = gql("""
          query($id:ID!,$after:String){
            node(id:$id){... on ProjectV2{items(first:100,after:$after){
              nodes{id isArchived content{... on Issue{id number repository{nameWithOwner}}}
                fieldValues(first:100){nodes{... on ProjectV2ItemFieldSingleSelectValue{name field{... on ProjectV2SingleSelectField{id name}}}}}
              }
              pageInfo{hasNextPage endCursor}
            }}}
          }
        """, id=pid, after=after)["node"]["items"]
        for item in data["nodes"]:
            c = item.get("content") or {}
            if c.get("repository",{}).get("nameWithOwner","").lower() == FULL.lower():
                out[c["number"]] = item
        if not data["pageInfo"]["hasNextPage"]:
            return out
        after = data["pageInfo"]["endCursor"]

def set_select(pid, item_id, field, value):
    value_id = next(o["id"] for o in field["options"] if o["name"] == value)
    mutate("updateProjectV2ItemFieldValue", "UpdateProjectV2ItemFieldValueInput",
           {"projectId":pid,"itemId":item_id,"fieldId":field["id"],
            "value":{"singleSelectOptionId":value_id}}, "projectV2Item{id}")

def ensure_views(pid):
    project = read_project(pid)
    existing = {v["name"]:v for v in project["views"]["nodes"]}
    visible_names = ["Title","Status","Priority","Phase","Assignees","Milestone","Labels","Linked pull requests"]
    ids = [next((f["id"] for f in project["fields"]["nodes"] if f.get("name") == n),None) for n in visible_names]
    config = {"visibleFieldIds":[x for x in ids if x]}
    wanted = [("Delivery Kanban","BOARD_LAYOUT",None),
              ("Master Work Register","TABLE_LAYOUT",None),
              ("High Priority","TABLE_LAYOUT","priority:P1"),
              ("Review Queue","TABLE_LAYOUT",'status:"In Review"')]
    for title,layout,filter_text in wanted:
        view = existing.get(title)
        if not view:
            view = mutate("createProjectV2View","CreateProjectV2ViewInput",
                          {"projectId":pid,"name":title,"layout":layout,"configuration":config},
                          "projectV2View{id name layout number}")["projectV2View"]
            if filter_text:
                mutate("updateProjectV2View","UpdateProjectV2ViewInput",
                       {"viewId":view["id"],"filter":filter_text},"projectV2View{id}")
            print(f"[created view] {title} ({layout})", flush=True)
        else:
            print(f"[kept view] {title}", flush=True)

def read_issues():
    # Validate the actual issue titles before making any changes.
    issues = {}
    for task,n,*_ in TASKS:
        obj = rest(f"{BASE}/issues/{n}")
        if "pull_request" in obj or not obj["title"].startswith(task + ":"):
            raise SetupError(f"#{n} does not match {task}; no project changes made.")
        issues[n] = obj
    return issues

def plan():
    print(TITLE)
    print(f"Target: {FULL} (13 existing issues; no new issue creation)")
    print("Milestones: 5 | Views: 4 | Custom status: 6 | Priorities: 2")
    for task,n,phase,priority,dependencies in TASKS:
        print(f"  #{n:>2} {task:<7} {priority} | {PHASES[phase][0]} | blocked by {dependencies or '-'}")
    print("No due dates, assignees, issue closures, or approval records are invented.")
    print("Dry-run only. To write to GitHub use --apply after gh authentication.")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply",action="store_true",help="Make the described changes in GitHub.")
    parser.add_argument("--public",action="store_true",help="Publish the newly created project; otherwise preserve GitHub visibility.")
    parser.add_argument("--skip-dependencies",action="store_true",help="Skip native dependency API writes.")
    args = parser.parse_args()
    if not args.apply:
        plan()
        return
    if not shutil.which("gh"):
        raise SetupError("Install GitHub CLI first: https://cli.github.com/")
    user = rest("user")
    if user["login"].lower() != OWNER.lower():
        raise SetupError(f"Authenticated as {user['login']}; expected {OWNER}. Switch accounts before running.")
    issues = read_issues()
    pid, fresh = find_project()
    if fresh:
        metadata = {"projectId":pid,
                    "shortDescription":"Excel analytics delivery: requirements, data quality, KPI analysis, dashboard, UAT and handover.",
                    "readme":"# Delivery control\nUse the Kanban board to manage real analyst work. Move a task to Done only when its checklist, evidence and reviewer acceptance are complete. Held geography exceptions and desktop UAT remain genuine review gates. See the linked repository for BRD, evidence and workflow documentation."}
        if args.public:
            metadata["public"] = True
        mutate("updateProjectV2","UpdateProjectV2Input",metadata,"projectV2{id url public}")
    elif args.public:
        # Explicit flag also supports publishing an existing matching project.
        mutate("updateProjectV2","UpdateProjectV2Input",{"projectId":pid,"public":True},"projectV2{id public}")
    status = ensure_select(pid,"Status",STATUSES,fresh)
    priority = ensure_select(pid,"Priority",PRIORITIES)
    phase_field = ensure_select(pid,"Phase",PHASE_OPTIONS)
    milestones = ensure_milestones()
    ensure_labels()
    items = load_items(pid)
    warnings = []
    for task,n,phase,p,depends in TASKS:
        issue = issues[n]
        if not issue.get("milestone"):
            rest(f"{BASE}/issues/{n}","PATCH",{"milestone":milestones[phase]})
        phase_label = f"phase: {PHASES[phase][0].split(' - ',1)[1].lower()}"
        new_labels = [phase_label,"priority: high" if p == "P1" else "priority: medium"]
        if task == "DQ-01":
            new_labels += ["data-quality exception","review required"]
        if task in ("TASK-09","TASK-12"):
            new_labels.append("review required")
        rest(f"{BASE}/issues/{n}/labels","POST",{"labels":new_labels})
        item = items.get(n)
        if item and item.get("isArchived"):
            warnings.append(f"#{n} is archived; preserved without changing project fields.")
            continue
        if not item:
            item_id = mutate("addProjectV2ItemById","AddProjectV2ItemByIdInput",
                             {"projectId":pid,"contentId":issue["node_id"]},"item{id}")["item"]["id"]
            set_select(pid,item_id,status,"Done" if issue["state"] == "closed" else ("Ready" if not depends else "Backlog"))
            set_select(pid,item_id,priority,p)
            set_select(pid,item_id,phase_field,PHASES[phase][0])
        else:
            item_id = item["id"]
            current = {v["field"]["name"]:v["name"] for v in item["fieldValues"]["nodes"] if v.get("field")}
            # Do not reset user-managed statuses, priority or phase on rerun.
            if not current.get("Status"):
                set_select(pid,item_id,status,"Done" if issue["state"] == "closed" else ("Ready" if not depends else "Backlog"))
            if not current.get("Priority"):
                set_select(pid,item_id,priority,p)
            if not current.get("Phase"):
                set_select(pid,item_id,phase_field,PHASES[phase][0])
        print(f"[linked] #{n} {task} | {p} | {PHASES[phase][0]}", flush=True)
    if not args.skip_dependencies:
        for task,n,phase,p,dependencies in TASKS:
            if not dependencies:
                continue
            try:
                existing = {v["id"] for v in rest_list(f"{BASE}/issues/{n}/dependencies/blocked_by")}
                for prerequisite in dependencies:
                    iid = issues[prerequisite]["id"]
                    if iid not in existing:
                        rest(f"{BASE}/issues/{n}/dependencies/blocked_by","POST",{"issue_id":iid})
            except SetupError as exc:
                warnings.append(f"Native dependency #{n}: {exc}. Issue body links remain available.")
    try:
        ensure_views(pid)
    except SetupError as exc:
        warnings.append(f"Views could not be completely configured: {exc}. Use the project view menu to create a Board grouped by Status.")
    project = read_project(pid)
    actual = load_items(pid)
    missing = [n for _,n,*_ in TASKS if n not in actual]
    layouts = ", ".join(f"{v['name']} ({v['layout']})" for v in project["views"]["nodes"])
    print("\nPROJECT:",project["url"])
    print("VISIBILITY:", "public" if project["public"] else "private")
    print(f"VERIFIED ITEMS: {len(TASKS)-len(missing)}/{len(TASKS)}")
    print("VIEWS:",layouts)
    if missing:
        warnings.append(f"Missing project items: {missing}")
    if warnings:
        print("\nATTENTION:")
        for warning in warnings:
            print("-",warning)
        sys.exit(2)
    print("Provisioning finished. Review milestones, filters and status values in GitHub.")

if __name__ == "__main__":
    try:
        main()
    except SetupError as exc:
        print(f"\nSETUP STOPPED: {exc}",file=sys.stderr)
        print("If authorization is missing, use gh auth login --hostname github.com --web and gh auth refresh -h github.com -s project, then rerun.",file=sys.stderr)
        sys.exit(1)
