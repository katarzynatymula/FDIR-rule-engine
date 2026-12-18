# FDIR Rule Engine — Complete GitHub Setup and Sprint 0 Handbook

> **Status:** Working project plan, not yet validated against the official FDIR assignment specification.  
> **Proposed implementation:** Python, CSV telemetry, JSON rules, pytest, Matplotlib, and optionally Streamlit.  
> **Team:** Student A (repository/project owner) and Student B (teammate).

## How to use this handbook

Replace these placeholders before running commands:

| Placeholder | Meaning |
|---|---|
| `LOGIN_A` | Student A's exact GitHub username; repository and Project owner |
| `LOGIN_B` | Student B's exact GitHub username |
| `REPO` | Repository name, e.g. `fdir-rule-engine` |
| `PROJECT_NUMBER` | Number shown in the GitHub Project URL |
| `TEAM_TITLE` | Course/team title required by your instructor, e.g. `T01 FDIR Rule Engine` |
| `GROUP_DAY` | Tuesday or Friday, for the Sprint iteration start date |

**Important:** Your course guide says Student B must use `--owner LOGIN_A` in `gh project` commands because Student A owns the Project. Both students need the GitHub CLI `project` scope. Check it with `gh auth status`; if missing, run `gh auth refresh -s project`.

The guide says the Sprint iteration starts on `2026-12-01` for Tuesday groups or `2026-12-04` for Friday groups, with a one-week duration. It gives Sprint 0 deadlines of `2026-12-07 23:59` for Tuesday groups and `2026-12-10 23:59` for Friday groups. Check your course page/instructor if you are completing this after the listed deadline.

---

# PART A — Create the repository from zero

## A1. Decide the repository settings

Recommended starting values:

- **Repository name:** `fdir-rule-engine` (or the exact name your team chooses)
- **Description:** `A Python-based spacecraft FDIR rule engine and telemetry fault simulation project.`
- **Owner:** Student A
- **Visibility:** Private unless your course requires a public repository
- **README:** Yes
- **.gitignore:** Python
- **License:** Only add one if your course/team wants one

Do not put passwords, API keys, personal information, or private credentials in the repository.

## A2. Create the repository in the browser

1. Sign in to GitHub using Student A's account.
2. Click the `+` menu in the upper-right corner.
3. Choose **New repository**.
4. Enter the repository name and description above.
5. Choose Private or Public according to the course requirements.
6. Tick **Add a README file**.
7. For `.gitignore`, choose **Python** if offered.
8. Click **Create repository**.

## A3. Or create it with GitHub CLI

Install GitHub CLI (`gh`) and Git if they are not installed. Sign in as Student A:

```bash
gh auth login
gh auth status
```

Create and clone the repository:

```bash
gh repo create fdir-rule-engine \
  --private \
  --add-readme \
  --gitignore Python \
  --description "A Python-based spacecraft FDIR rule engine and telemetry fault simulation project." \
  --clone
```

If the course requires a public repository, replace `--private` with `--public`. If you already created the repository in the browser, do not run the create command again; clone the existing repository instead:

```bash
gh repo clone LOGIN_A/REPO
cd REPO
```

## A4. Give Student B access to the repository

Project access and repository access are separate. Student B needs repository write access to create/edit issues and contribute code.

Browser:
1. Open the repository.
2. Go to **Settings → Collaborators** (or **Collaborators and teams**).
3. Click **Add people**.
4. Invite `LOGIN_B`.
5. Give the permission required for normal team development (usually **Write**).
6. Accept the invitation from Student B's account.

Also invite the instructor to the repository if the course requires them to inspect the repository itself. The course guide separately asks you to invite `lesiwik` to the Project with Read access; that does not necessarily grant repository access.

## A5. Add a starter README

Open `README.md` in GitHub and click the pencil icon, or edit it locally. Suggested initial content:

```markdown
# FDIR Rule Engine

A spacecraft Fault Detection, Isolation, and Recovery (FDIR) rule-engine
project developed as part of the [course/team name].

## Project objective

The proposed application processes spacecraft telemetry, evaluates configurable
fault-detection rules, identifies suspected faulty subsystems, and simulates
predefined recovery actions.

## Current status

Sprint 0 planning. The scope and implementation details will be checked against
the official project specification.

## Proposed technology

- Python
- Pandas and NumPy
- Matplotlib
- pytest
- JSON rule configuration
- CSV telemetry datasets
- Streamlit (optional user interface)

## Team

- Student A: @LOGIN_A
- Student B: @LOGIN_B

## How to run

Instructions will be added when the first working skeleton is implemented.

## Project board

[Link to the GitHub Project]
```

Replace the placeholders. Do not claim features are implemented before they work.

---

# PART B — Create and configure the GitHub Project

## B1. Create the Project (Student A)

### Browser method

1. Open the repository.
2. Click **Projects** (or create a Project from the owner's Projects page).
3. Choose **New project**.
4. Select a Table layout.
5. Name it using the course's required format, for example `T01 FDIR Rule Engine`.
6. Create it.

### GitHub CLI method

First check authentication:

```bash
gh auth status
gh auth refresh -s project
```

Create the Project:

```bash
gh project create --owner @me --title "TEAM_TITLE"
```

Find its number:

```bash
gh project list --owner @me
```

Save the number as `PROJECT_NUMBER`. Open the Project URL and note the number at the end.

Add a description and README:

```bash
gh project edit PROJECT_NUMBER --owner @me \
  --description "Team project board for REPO" \
  --readme "Sprint 0 planning in progress."
```

Link it to the repository (use Student A's username, not `@me`):

```bash
gh project link PROJECT_NUMBER --owner LOGIN_A --repo LOGIN_A/REPO
```

## B2. Give project access (Student A, browser)

1. Open the Project.
2. Click the top-right `...` menu and choose **Settings**.
3. Select **Manage access**.
4. Invite `LOGIN_B` with **Admin** role.
5. Invite `lesiwik` with **Read** role.

Again, Project access and repository access are separate permissions.

## B3. Create milestones (repository)

The course guide requires these two milestones. Its instruction says not to create custom pre-MVP milestones such as `v0.1` yet; decide those together during Sprint 0.

Student B can run these after receiving repository write access:

```bash
gh api repos/LOGIN_A/REPO/milestones \
  -f title="MVP" \
  -f description="Complete MVP: all agreed MVP acceptance criteria and README." \
  -f due_on="2027-01-11T12:00:00Z"

gh api repos/LOGIN_A/REPO/milestones \
  -f title="v1.0" \
  -f description="Fix cross-team review issues, prepare release v1.0.0, and produce the final video." \
  -f due_on="2027-02-01T12:00:00Z"
```

If a milestone already exists, do not create a duplicate. Check first:

```bash
gh api repos/LOGIN_A/REPO/milestones --jq '.[] | "\(.number) \(.title)"'
```

## B4. Create labels

The course guide specifically asks for custom `tooling` and `visualization` labels:

```bash
gh label create tooling --color 5319E7 \
  --description "Tests, CI, hooks, and project setup"

gh label create visualization --color 0E8A16 \
  --description "Plots and their data"
```

Use the existing GitHub `enhancement` label for feature/slice issues. If it does not exist, create it:

```bash
gh label create enhancement --color A2EEEF \
  --description "New feature or improvement"
```

Optional additional labels can help organize the FDIR work, but they are not required by the supplied course guide:

```bash
gh label create telemetry --color 1D76DB --description "Telemetry input and processing"
gh label create fdir-core --color D93F0B --description "Fault detection, isolation, and recovery"
gh label create simulation --color C5DEF5 --description "Simulated spacecraft and fault scenarios"
```

If a label already exists, GitHub may report an error; check `gh label list` rather than creating duplicates.

## B5. Configure Status, Priority, Estimate, and Sprint

### Add the `In review` status option (browser)

1. Open Project **Settings → Status**.
2. Click **+ Add option**.
3. Add `In review`.
4. Move it between `In Progress` and `Done`.
5. Save.

### Create Priority and Estimate (CLI)

```bash
gh project field-create PROJECT_NUMBER --owner @me \
  --name "Priority" \
  --data-type SINGLE_SELECT \
  --single-select-options "High, Medium, Low"

gh project field-create PROJECT_NUMBER --owner @me \
  --name "Estimate" \
  --data-type NUMBER
```

### Create Sprint iteration field (browser)

1. Open the Project table.
2. Click the `+` at the right end of the column headers.
3. Choose **+ Add field → Create a project field**.
4. Name it `Sprint`.
5. Choose **Iteration**.
6. Set the start date to the course group's Meeting 4 date:
   - Tuesday group: `2026-12-01`
   - Friday group: `2026-12-04`
7. Set duration to **1 week**.
8. Save.

Verify fields:

```bash
gh project field-list PROJECT_NUMBER --owner LOGIN_A
```

You should see Priority, Estimate, and Sprint. Status is the built-in field with the added In review option.

## B6. Configure workflows (Student A, browser)

Open **Workflows** at the top-right of the Project and configure:

| Workflow | Setting |
|---|---|
| Item added to project | Issues only → Status: Todo → turn on |
| Item reopened | Status: Todo → turn on |
| Item closed | Status: Done → ensure on |
| Pull request merged | Status: Done → ensure on |
| Pull request linked to issue | Status: In review → turn on if available |
| Auto-add to project | Select `LOGIN_A/REPO`, filter to issues → turn on |

## B7. Create the four required views (Student B, browser)

Use **+ New view**. Double-click each view name to rename it. Save from the view dropdown whenever a blue dot indicates unsaved changes.

### View 1 — Backlog (Table)

- Columns: Title, Assignees, Status, Sprint, Priority, Estimate, Labels, Milestone
- Group by: Sprint
- Sort by: Priority
- Filter: `is:open`
- Field sum: Estimate

### View 2 — Current sprint (Board)

- Layout: Board
- Column by: Status
- Filter: `sprint:@current`
- Card fields: Assignees, Priority, Estimate, Linked pull requests
- Field sum: Estimate
- Optional: column limit of 2 on In Progress

### View 3 — My work (Table)

- Filter: `assignee:@me is:open`
- Sort by: Sprint, then Priority

### View 4 — Roadmap (Roadmap)

- Date field: Sprint
- Group by: Milestone
- Zoom level: Month

## B8. Add existing open issues to the Project

Do this after the Project is linked and the repository has issues. Student B can run:

```bash
for url in $(gh issue list --state open --json url --jq '.[].url'); do
  gh project item-add PROJECT_NUMBER --owner LOGIN_A --url "$url"
done
```

If the Project's auto-add workflow is enabled, new repository issues should be added automatically. Still verify the existing issues are present.

---

# PART C — Understand the product before creating the backlog

## C1. What does FDIR mean?

FDIR stands for:

- **Fault Detection:** Notice that telemetry or system behaviour is abnormal.
- **Fault Isolation:** Determine which component or subsystem is likely associated with the fault.
- **Fault Recovery:** Select or simulate an action intended to return the system to a safe/acceptable state.

A rule engine evaluates defined conditions against telemetry. Example: if battery temperature exceeds a configured limit, create a fault event. That is a simplified educational example, not a flight-qualified spacecraft protection system.

## C2. Proposed user workflow

1. User loads a telemetry CSV file or selects a simulated scenario.
2. The program validates and processes the telemetry.
3. The rule engine evaluates configured rules.
4. The detector creates fault events when rules trigger.
5. The isolator reports the suspected subsystem based on defined evidence/mappings.
6. The recovery manager selects a predefined simulated response.
7. The event logger records what happened.
8. The dashboard displays telemetry, faults, isolation results, and recovery history.

## C3. Proposed telemetry fields

Start small. Agree on the exact schema before generating datasets.

| Field | Example | Unit / meaning |
|---|---:|---|
| timestamp | `2026-12-01T10:00:00Z` | UTC time |
| battery_voltage | `28.5` | V |
| battery_temperature | `25.0` | °C |
| battery_current | `2.5` | A |
| solar_panel_power | `120.0` | W |
| reaction_wheel_speed | `2500` | RPM |
| comms_link_status | `1` | 1 = available, 0 = unavailable |

These are proposed educational telemetry fields. Their normal ranges, warning limits, critical limits, and physical relationships must be researched and documented. Do not present illustrative thresholds as universal spacecraft limits.

## C4. Proposed repository structure

Create files as they become needed; do not create empty modules just to match a diagram.

```text
fdir-rule-engine/
├── data/
│   ├── normal_telemetry.csv
│   └── scenarios/
│       ├── overheating.csv
│       ├── low_voltage.csv
│       └── sensor_failure.csv
├── config/
│   └── rules.json
├── src/
│   ├── telemetry.py
│   ├── rule_engine.py
│   ├── fault_detector.py
│   ├── fault_isolator.py
│   ├── recovery_manager.py
│   ├── event_logger.py
│   └── main.py
├── tests/
│   ├── test_telemetry.py
│   ├── test_rules.py
│   ├── test_detection.py
│   ├── test_isolation.py
│   └── test_recovery.py
├── visualization/
│   └── dashboard.py
├── README.md
└── requirements.txt
```

Proposed responsibilities:

| Module | Responsibility |
|---|---|
| `telemetry.py` | Load, validate, and expose telemetry measurements |
| `rule_engine.py` | Load and evaluate rules against measurements |
| `fault_detector.py` | Turn triggered conditions into fault events and manage fault state |
| `fault_isolator.py` | Map evidence/fault patterns to suspected components or subsystems |
| `recovery_manager.py` | Select and simulate predefined recovery actions |
| `event_logger.py` | Record timestamped telemetry, fault, isolation, and recovery events |
| `main.py` | Connect the components and run the end-to-end workflow |
| `dashboard.py` | Visualize telemetry, faults, and simulation history |

---

# PART D — Create the backlog: 10 parent issues

## Rules for every parent issue

Each parent issue is a **vertical slice**: a user-visible capability that carries work through the relevant input, logic, output, visualization (where relevant), and tests. The parent issue body must state what the user gets and list clear acceptance criteria.

For every parent issue:
- Create it in the repository using **Issues → New issue**.
- Add the `enhancement` label.
- Add it to the Project.
- Give it a Priority.
- Create its child tasks using the GitHub **Sub-issues → Create sub-issue** feature.
- Do not merely type a list of sub-issues in the parent description. Each child must be its own GitHub issue linked to the parent.

The parent issue is the user-facing slice. The sub-issues are smaller implementation tasks, normally 1–4 hours each. Aim to split any task larger than 6 hours.

## Parent issue 1

### Title

`Walking skeleton: Load and visualize satellite telemetry`

### Labels

`enhancement`, `telemetry`, `visualization`

### Priority

High

### Parent issue body

```markdown
## Description

Implement the first end-to-end capability of the Satellite FDIR Rule Engine.
The user should be able to load a telemetry CSV file, inspect the measurements,
and visualize battery temperature over time.

This walking skeleton establishes the data path that later FDIR features will use.

## User Story

As a user, I want to load spacecraft telemetry from a CSV file and visualize
a measurement so that I can inspect the satellite's behaviour.

## Acceptance Criteria

- [ ] The application loads a valid telemetry CSV file.
- [ ] The agreed timestamp and battery-temperature columns are read correctly.
- [ ] The application displays or reports the loaded measurements.
- [ ] The application plots battery temperature against time.
- [ ] Missing files, missing columns, and invalid values produce understandable errors.
- [ ] Automated tests cover the main successful and failure cases.
- [ ] The feature can be demonstrated from the documented run instructions.

## Technical Notes

- Use Python.
- Use Pandas for CSV input and Matplotlib for the initial plot.
- Agree on the CSV schema before implementing the loader.
- Keep the implementation simple; this slice does not yet implement full FDIR.

## Definition of Done

- All acceptance criteria pass.
- Automated tests pass.
- Changes are submitted through a pull request linked to this issue.
- README usage instructions are updated.
```

### Sub-issues to create

1. `Define telemetry CSV schema`
2. `Create a small normal telemetry dataset`
3. `Implement telemetry CSV loading`
4. `Validate telemetry files and measurements`
5. `Display loaded telemetry and plot battery temperature`
6. `Write tests and integrate the telemetry walking skeleton`

---

## Parent issue 2

### Title

`Telemetry monitoring: Visualize spacecraft measurements over time`

### Labels

`enhancement`, `visualization`, `telemetry`

### Priority

High

### Parent issue body

```markdown
## Description

Extend telemetry monitoring so the user can inspect multiple spacecraft
measurements over time, rather than only the initial battery-temperature plot.

## User Story

As a user, I want to select telemetry parameters and view their time-series
plots so that I can monitor changes in spacecraft measurements.

## Acceptance Criteria

- [ ] The user can select from the supported telemetry parameters.
- [ ] The application plots the selected parameter against timestamp.
- [ ] The plot displays parameter name and unit.
- [ ] Missing or non-numeric samples are handled without crashing.
- [ ] The user can distinguish the selected parameter and its plotted values.
- [ ] Automated tests verify data selection and plotting inputs.

## Technical Notes

- Reuse the telemetry data model from the walking skeleton.
- Keep plotting logic separate from telemetry loading.
- Do not claim live spacecraft monitoring; this project uses recorded or simulated data.

## Definition of Done

- Acceptance criteria pass.
- Tests pass.
- Pull request is linked to this issue and reviewed.
- Documentation explains how to view the plots.
```

### Sub-issues

1. `Organize telemetry measurements as time series`
2. `Add plotting for battery voltage`
3. `Add plotting for battery temperature and other agreed parameters`
4. `Implement telemetry parameter selection`
5. `Handle missing samples and plot labels/units`
6. `Test and integrate telemetry visualization`

---

## Parent issue 3

### Title

`FDIR core: Implement a configurable rule engine`

### Labels

`enhancement`, `fdir-core`

### Priority

High

### Parent issue body

```markdown
## Description

Implement a rule engine that evaluates configurable conditions against
spacecraft telemetry measurements. Rules should be stored separately from
the Python implementation so thresholds and conditions can be changed
without rewriting the engine.

## User Story

As a developer or operator, I want to define telemetry fault rules so that
the application can evaluate measurements consistently.

## Acceptance Criteria

- [ ] A documented rule format is defined.
- [ ] The engine can load valid rules from a configuration file.
- [ ] The engine supports the agreed comparison operators (at minimum >, <, >=, <=, ==).
- [ ] A rule can identify the telemetry parameter, condition, threshold, and severity.
- [ ] The engine evaluates a measurement and reports whether a rule triggered.
- [ ] Invalid rules are rejected with understandable errors.
- [ ] Automated tests cover true, false, boundary, and invalid-rule cases.

## Technical Notes

- Use JSON for the initial rule configuration.
- Keep rule evaluation independent from the dashboard.
- Document the meaning and source of every threshold used in demonstration rules.

## Definition of Done

- Acceptance criteria pass.
- Tests pass.
- Pull request is linked and reviewed.
- Example rules and configuration documentation are included.
```

### Sub-issues

1. `Design and document the JSON rule schema`
2. `Implement rule configuration loading and validation`
3. `Implement comparison operators`
4. `Implement single-rule evaluation`
5. `Implement evaluation of multiple rules`
6. `Add rule-engine tests and example configuration`

---

## Parent issue 4

### Title

`Fault detection: Generate and manage fault alerts`

### Labels

`enhancement`, `fdir-core`

### Priority

High

### Parent issue body

```markdown
## Description

Connect the rule engine to telemetry processing so that triggered rules
produce structured fault events. Track fault severity and state, and avoid
creating a new duplicate alert for every sample while the same fault remains active.

## User Story

As a user, I want the application to detect abnormal telemetry and show
fault alerts so that I can recognize potential spacecraft problems.

## Acceptance Criteria

- [ ] The detector evaluates incoming/recorded telemetry using the rule engine.
- [ ] A triggered rule produces a structured fault event.
- [ ] Each fault event includes an identifier, timestamp, rule reference, and severity.
- [ ] The application distinguishes normal measurements from triggered faults.
- [ ] Repeated samples for an already-active fault do not create uncontrolled duplicate alerts.
- [ ] The fault can be marked cleared when its clearing condition is met, if such a condition is defined.
- [ ] Tests cover triggering, non-triggering, repeated, and cleared fault states.

## Technical Notes

- Keep detection separate from the rule evaluator.
- Define fault states explicitly, for example active and cleared.
- Use documented demonstration thresholds, not assumed universal spacecraft limits.

## Definition of Done

- Acceptance criteria pass.
- Tests pass.
- Pull request is linked and reviewed.
- Fault-state behaviour is documented.
```

### Sub-issues

1. `Define the fault event data structure`
2. `Connect telemetry processing to the rule engine`
3. `Generate fault events when rules trigger`
4. `Implement severity and fault-state tracking`
5. `Handle repeated and cleared fault conditions`
6. `Test and integrate fault detection`

---

## Parent issue 5

### Title

`Fault isolation: Identify suspected faulty subsystems`

### Labels

`enhancement`, `fdir-core`

### Priority

High

### Parent issue body

```markdown
## Description

Implement an initial fault-isolation component that uses detected fault
identifiers and related telemetry evidence to report the suspected subsystem.

The first version may use explicit, documented mappings and simple logic.
It must not claim certainty about a physical root cause when the evidence
only supports a suspected subsystem.

## User Story

As a user, I want to see which subsystem is associated with a detected fault
so that I can understand where the problem may be located.

## Acceptance Criteria

- [ ] A documented mapping connects supported fault types/rules to suspected subsystems.
- [ ] The isolator accepts a fault event and any required telemetry evidence.
- [ ] The result identifies a suspected subsystem or reports that it is unknown.
- [ ] The result records which rule/evidence led to the isolation result.
- [ ] The application does not report unsupported certainty or invented confidence values.
- [ ] Tests cover known mappings, conflicting evidence, and unknown faults.

## Technical Notes

- Begin with deterministic rule-to-subsystem mappings.
- Add multi-sensor reasoning only when its logic is documented and testable.
- Distinguish fault detection from fault isolation in the code and documentation.

## Definition of Done

- Acceptance criteria pass.
- Tests pass.
- Pull request is linked and reviewed.
- Isolation assumptions and limitations are documented.
```

### Sub-issues

1. `Define supported subsystems and fault-to-subsystem mappings`
2. `Design the isolation result structure`
3. `Implement deterministic fault isolation`
4. `Include related telemetry evidence in isolation results`
5. `Handle unknown or conflicting isolation cases`
6. `Test and integrate fault isolation`

---

## Parent issue 6

### Title

`Recovery: Simulate predefined fault responses and safe mode`

### Labels

`enhancement`, `fdir-core`, `simulation`

### Priority

High

### Parent issue body

```markdown
## Description

Implement a recovery manager that selects a predefined simulated response
for supported fault events. The application should record the selected
action and its simulated result. No real spacecraft commands are sent.

## User Story

As a user, I want the simulator to select and execute a predefined recovery
procedure so that I can observe how the system responds to a fault.

## Acceptance Criteria

- [ ] Supported fault types are mapped to documented recovery actions.
- [ ] The recovery manager receives a fault event and selects the configured action.
- [ ] The application records when a recovery action starts and finishes.
- [ ] A simulated safe-mode state can be activated for an agreed scenario.
- [ ] Unsupported faults produce a safe, explicit no-action result.
- [ ] The same active fault does not trigger uncontrolled repeated recovery actions.
- [ ] Tests cover supported, unsupported, and repeated recovery requests.

## Technical Notes

- Recovery actions modify only the simulator's internal state.
- Do not implement real hardware commands.
- Document the purpose and limitations of each simulated action.

## Definition of Done

- Acceptance criteria pass.
- Tests pass.
- Pull request is linked and reviewed.
- Recovery behaviour is documented.
```

### Sub-issues

1. `Define recovery action data structure`
2. `Map supported faults to simulated recovery actions`
3. `Implement recovery manager selection logic`
4. `Implement simulated safe-mode state`
5. `Record recovery action outcomes`
6. `Test and integrate recovery procedures`

---

## Parent issue 7

### Title

`Event logging: Record telemetry, faults, isolation, and recovery history`

### Labels

`enhancement`, `tooling`

### Priority

High

### Parent issue body

```markdown
## Description

Implement a consistent event logger that records important events produced
by the telemetry and FDIR components. The user should be able to inspect
a chronological history of the simulation.

## User Story

As a user, I want to review a chronological event history so that I can
understand what happened before, during, and after a fault.

## Acceptance Criteria

- [ ] Events have timestamps and event types.
- [ ] Telemetry, fault, isolation, and recovery events can be recorded.
- [ ] Events are stored in chronological order or can be displayed that way.
- [ ] Event details identify the relevant fault/rule/action where applicable.
- [ ] The user can inspect the event history.
- [ ] Logging failures are handled without silently corrupting the simulation.
- [ ] Tests cover event creation, ordering, and retrieval.

## Technical Notes

- Define a common event structure.
- Start with a simple local file or in-memory history; choose persistence based on project requirements.
- Avoid storing secrets or unnecessary personal data.

## Definition of Done

- Acceptance criteria pass.
- Tests pass.
- Pull request is linked and reviewed.
- Event format is documented.
```

### Sub-issues

1. `Define a common event log schema`
2. `Implement event recording`
3. `Record telemetry and fault events`
4. `Record isolation and recovery events`
5. `Display or retrieve chronological event history`
6. `Test and integrate event logging`

---

## Parent issue 8

### Title

`Fault simulation: Introduce predefined spacecraft fault scenarios`

### Labels

`enhancement`, `simulation`, `telemetry`

### Priority

Medium

### Parent issue body

```markdown
## Description

Allow the user to select predefined fault scenarios that alter or provide
telemetry representing a simulated spacecraft problem. The resulting data
should pass through the same telemetry and FDIR pipeline as normal data.

## User Story

As a user, I want to select a simulated fault scenario so that I can test
whether the FDIR system detects and responds to known abnormal conditions.

## Acceptance Criteria

- [ ] At least three documented scenarios are available.
- [ ] Initial scenarios include battery overheating, low battery voltage,
      and a sensor failure or invalid sensor reading.
- [ ] The user can select a scenario.
- [ ] Scenario data follows the agreed telemetry schema.
- [ ] The selected scenario can be processed by the normal FDIR pipeline.
- [ ] Tests verify the expected detection result for each scenario.
- [ ] Scenario assumptions and expected outcomes are documented.

## Technical Notes

- Use deterministic, reproducible scenarios for automated tests.
- Clearly label all generated data as simulated.
- Do not present simulated values as real spacecraft telemetry.

## Definition of Done

- Acceptance criteria pass.
- Tests pass.
- Pull request is linked and reviewed.
- Scenario instructions are documented.
```

### Sub-issues

1. `Define fault scenario format and expected outcomes`
2. `Create battery overheating scenario`
3. `Create low battery voltage scenario`
4. `Create sensor failure scenario`
5. `Implement scenario selection/loading`
6. `Test scenario-to-FDIR end-to-end behaviour`

---

## Parent issue 9

### Title

`Rule configuration: Let users inspect and modify detection rules`

### Labels

`enhancement`

### Priority

Medium

### Parent issue body

```markdown
## Description

Provide a user-accessible way to inspect and modify the FDIR rules used by
the engine. The initial implementation may use a validated JSON configuration
file or a simple interface, depending on the agreed project scope.

## User Story

As a user, I want to inspect and change supported rule parameters so that
I can configure fault detection without editing the rule-engine source code.

## Acceptance Criteria

- [ ] The user can inspect the configured rules.
- [ ] The user can modify supported rule parameters such as thresholds.
- [ ] Invalid configurations are rejected with understandable messages.
- [ ] The engine uses the updated valid configuration.
- [ ] The original configuration can be restored or reloaded.
- [ ] Tests cover valid edits, invalid edits, and reload behaviour.

## Technical Notes

- Keep configuration separate from evaluation logic.
- Validate types, operators, required fields, and permitted values.
- Do not allow arbitrary executable code in rule configuration.

## Definition of Done

- Acceptance criteria pass.
- Tests pass.
- Pull request is linked and reviewed.
- Configuration instructions are documented.
```

### Sub-issues

1. `Define editable rule configuration fields`
2. `Implement rule configuration inspection`
3. `Implement validated threshold/rule editing`
4. `Implement configuration reload`
5. `Handle invalid configuration and restore defaults`
6. `Test and integrate rule configuration`

---

## Parent issue 10

### Title

`Integrated dashboard: Present FDIR status and historical analysis`

### Labels

`enhancement`, `visualization`

### Priority

Medium

### Parent issue body

```markdown
## Description

Integrate the telemetry plots and FDIR outputs into one user-facing dashboard.
The user should be able to inspect telemetry, active faults, isolation results,
recovery actions, and historical events in one place.

## User Story

As a user, I want one dashboard for telemetry and FDIR results so that I can
understand the overall state and history of a simulation.

## Acceptance Criteria

- [ ] The dashboard displays selected telemetry measurements and plots.
- [ ] The dashboard displays active or recently detected faults.
- [ ] The dashboard displays isolation results and suspected subsystems.
- [ ] The dashboard displays recovery actions and their outcomes.
- [ ] The dashboard displays chronological event history.
- [ ] Historical summaries are based on recorded simulation data.
- [ ] The dashboard handles an empty dataset or no-fault state gracefully.
- [ ] An end-to-end test or documented manual test verifies the integrated workflow.

## Technical Notes

- Keep dashboard code separate from core FDIR logic.
- Streamlit is a proposed option, not a course requirement unless specified.
- The dashboard should call the same tested components used by the command-line workflow.

## Definition of Done

- Acceptance criteria pass.
- Tests pass.
- Pull request is linked and reviewed.
- README explains how to launch the dashboard.
```

### Sub-issues

1. `Choose and document dashboard layout`
2. `Integrate telemetry plots`
3. `Display active faults and severity`
4. `Display isolation and recovery results`
5. `Display event history and historical summaries`
6. `Perform end-to-end integration tests and document dashboard usage`

---

# PART E — What to put inside each sub-issue

The course guide explicitly says each sub-issue body must include test and PR criteria. Use this template and customize the task-specific acceptance criteria.

## Reusable sub-issue body template

```markdown
## Description

[Explain the small implementation task and why it is needed.]

## Acceptance Criteria

- [ ] [Specific result that must be produced.]
- [ ] [Relevant edge case or error behaviour is handled.]
- [ ] [The task integrates with the agreed project interface/schema.]

## Testing Requirements

- [ ] Add or update automated tests for the task.
- [ ] Test the normal/successful case.
- [ ] Test relevant invalid, boundary, or failure cases.
- [ ] Ensure the relevant test suite passes.

## Pull Request Requirements

- [ ] Submit the work through a pull request.
- [ ] Link this issue in the pull request (for example, `Closes #ISSUE_NUMBER` when appropriate).
- [ ] Include a clear summary of the change.
- [ ] Ensure tests pass.
- [ ] Request review from the teammate and address feedback.
```

### Example: sub-issue `Implement telemetry CSV loading`

```markdown
## Description

Implement a Python function that reads a telemetry CSV file using the
agreed project schema and makes its measurements available to the rest
of the application.

## Acceptance Criteria

- [ ] The function accepts a CSV file path.
- [ ] It reads the agreed timestamp and telemetry columns.
- [ ] It returns data in the agreed internal representation.
- [ ] A missing file produces an understandable error.
- [ ] Missing required columns are reported clearly.

## Testing Requirements

- [ ] Test loading a valid CSV file.
- [ ] Test a nonexistent file.
- [ ] Test a file missing a required column.
- [ ] Ensure the telemetry tests pass.

## Pull Request Requirements

- [ ] Submit a pull request linked to this issue.
- [ ] Include tests with the implementation.
- [ ] Ensure automated tests pass.
- [ ] Request teammate review and address feedback.
```

**Do not put all child-task text only in the parent issue.** Create each child as a separate issue through the parent's **Sub-issues → Create sub-issue** section, then paste that child's body into its own issue.

---

# PART F — Assignments, estimates, priority, sprint, and milestone

## F1. Parent issue versus sub-issue estimates

Avoid double-counting.

- Parent issue: describes the complete vertical slice.
- Child issues: contain the small tasks and their individual hour estimates.
- For workload balancing, use the child-task estimates as the actual work breakdown. If you also enter a parent estimate, do not sum parent and child estimates together.

## F2. Assignment approach

The course guide says work should be cross-functional: both students should carry slices end-to-end rather than one person doing all calculations and the other doing all plots.

A starting allocation for the first slice could be:

| Sub-issue | Owner | Estimate |
|---|---|---:|
| Define telemetry CSV schema | Student A | 2 h |
| Create normal telemetry dataset | Student B | 2 h |
| Implement CSV loading | Student A | 3 h |
| Validate telemetry | Student B | 3 h |
| Display measurements and plot | Student A | 3 h |
| Tests and integration | Student B | 2 h |

This is only an example. Discuss each task and adjust the assignments and estimates together. Both students should contribute to implementation, testing, and integration over the project.

## F3. Priority

Use the course guide's definitions:

- **High:** MVP essentials.
- **Medium:** Helpful features.
- **Low:** Extensions.

Suggested initial priority:

| Slice | Priority |
|---|---|
| 1. Telemetry input/walking skeleton | High |
| 2. Telemetry monitoring/visualization | High |
| 3. Rule engine | High |
| 4. Fault detection | High |
| 5. Fault isolation | High |
| 6. Recovery simulation | High |
| 7. Event logging | High |
| 8. Fault scenario simulator | Medium |
| 9. Rule configuration interface | Medium |
| 10. Integrated dashboard/historical analysis | Medium |

Revisit this after reading the official assignment specification. If the professor requires a feature for the MVP, it must be High even if it is currently listed Medium.

## F4. Milestones

The course guide requires:
- `MVP`, due `2027-01-11T12:00:00Z`
- `v1.0`, due `2027-02-01T12:00:00Z`

It says not to create optional pre-MVP milestones until the team has discussed them. If you later agree to use `v0.1` for the walking skeleton or `v0.2` for a later increment, create them only after that decision.

A milestone is a release/checkpoint grouping. A Sprint is a time-boxed iteration. They are not the same thing.

---

# PART G — Sprint 0 and Sprint 1 planning

## G1. Decide sprint length together

The course guide gives examples:
- One-week sprints during active teaching weeks.
- Two-week sprints over winter break.

Choose a duration that gives you a working increment at the end and enough time to finish at least one slice.

Record the actual decision in the Project README. Do not copy the example below unless it is what you agree on.

Example CLI command:

```bash
gh project edit PROJECT_NUMBER --owner LOGIN_A \
  --readme "Sprint duration: [TEAM DECISION]. Milestones: MVP and v1.0. Optional pre-MVP milestones: [TEAM DECISION]."
```

## G2. Proposed Sprint 1 goal

Use this only if it matches your final chosen Sprint 1 scope:

> By the end of Sprint 1, a user can load a valid simulated spacecraft telemetry CSV, inspect the measurements, visualize battery temperature over time, and see a basic threshold condition evaluated.

This is a realistic walking-skeleton-style target. It does not claim that full FDIR, isolation, and recovery are complete.

## G3. Put the Sprint 1 goal in the milestone description

List milestone numbers:

```bash
gh api repos/LOGIN_A/REPO/milestones --jq '.[] | "\(.number) \(.title)"'
```

Update the appropriate milestone after deciding the goal and target release:

```bash
gh api -X PATCH repos/LOGIN_A/REPO/milestones/MILESTONE_NUMBER \
  -f description="Sprint 1 goal: By the end of Sprint 1, a user can load simulated spacecraft telemetry, inspect measurements, visualize battery temperature, and evaluate a basic threshold condition."
```

## G4. Select Sprint 1 issues

- Start with the walking skeleton.
- Choose only the parent slice(s) and child tasks that the team can realistically complete.
- Set Sprint 1 on each selected slice issue and its selected sub-issues.
- Set the appropriate milestone on each selected slice issue and its sub-issues.
- Assign every Sprint 1 issue to Student A or Student B.
- Enter an hour estimate for every Sprint 1 issue.
- Make sure the selected work is small enough to finish.

## G5. Balance the work

In the Backlog view:
1. Group by **Assignees**.
2. Enable **Field sum: Estimate**.
3. Compare each student's total.
4. Check that the work is cross-functional.
5. If either student is overloaded, move work back to No Sprint or split a task into smaller tasks.

---

# PART H — Final verification checklist

## Repository

- [ ] Repository exists under Student A's account.
- [ ] Correct name and description.
- [ ] README exists.
- [ ] Student B has repository write access.
- [ ] Instructor repository access has been handled if required.

## Project

- [ ] Project exists and is linked to the repository.
- [ ] Student B has Project Admin access.
- [ ] `lesiwik` has Project Read access.
- [ ] Status includes In review between In Progress and Done.
- [ ] Priority field exists with High, Medium, Low.
- [ ] Estimate field exists as Number.
- [ ] Sprint field exists as Iteration with the course date/duration.
- [ ] Required workflows are enabled.
- [ ] Backlog, Current sprint, My work, and Roadmap views are saved.

## Backlog

- [ ] Each agreed vertical slice has a separate parent issue.
- [ ] Each parent issue says what the user gets.
- [ ] Each parent issue has clear acceptance criteria.
- [ ] Each parent has actual linked GitHub sub-issues.
- [ ] Each sub-issue is approximately 1–4 hours where practical.
- [ ] Each sub-issue body has testing requirements.
- [ ] Each sub-issue body has PR requirements.
- [ ] Priorities are set.
- [ ] The walking skeleton is at the top of the backlog.

## Sprint 1

- [ ] Sprint duration is decided and documented.
- [ ] Optional pre-MVP milestones are decided (or explicitly not used).
- [ ] Sprint 1 goal is written in the target milestone description.
- [ ] Sprint 1 starts with the walking skeleton.
- [ ] Every Sprint 1 issue has an assignee and estimate.
- [ ] Sprint 1 hours are roughly balanced.

---

# PART I — Important technical and scope cautions

1. **Get the official assignment specification.** This proposed backlog is a starting design, not proof that all course requirements are covered.
2. **Do not invent spacecraft limits.** Any example threshold (for example, a battery temperature above 45°C) is illustrative until supported by a documented source or by your assignment's supplied data.
3. **Use clearly labelled simulated data.** Do not describe generated CSV files as real spacecraft telemetry.
4. **Do not claim root-cause certainty.** A simple rule mapping can identify a suspected subsystem, not necessarily the true physical cause.
5. **Keep recovery simulated.** Do not send real commands to spacecraft hardware.
6. **Build the core before the dashboard.** A tested telemetry/rule/detection pipeline is more important than a polished interface.
7. **Don't create every empty code file at the beginning.** Add modules when the corresponding slice is implemented.
8. **Use pull requests.** Even with two students, review each other's work and link PRs to issues.

## Useful official documentation

- GitHub CLI: https://cli.github.com/manual/
- GitHub Projects: https://docs.github.com/en/issues/planning-and-tracking-with-projects
- GitHub Issues: https://docs.github.com/en/issues/tracking-your-work-with-issues
- Python: https://docs.python.org/3/
- Pandas: https://pandas.pydata.org/docs/
- Matplotlib: https://matplotlib.org/stable/
- pytest: https://docs.pytest.org/
- Streamlit: https://docs.streamlit.io/

---

# Immediate next actions

1. Confirm Student A's and Student B's exact GitHub usernames.
2. Confirm the repository name and whether the course requires public or private visibility.
3. Create the repository under Student A.
4. Invite Student B to the repository.
5. Create and link the Project.
6. Configure milestones, labels, fields, workflows, and views.
7. Obtain/read the official FDIR project specification before treating the ten proposed slices as final.
8. Create the parent issues and then their linked sub-issues.


## Child issue bodies for parent: 1 — Walking skeleton: Load and visualize satellite telemetry

Create each of the following as a **separate GitHub sub-issue** using the parent's Sub-issues section. Use the title exactly as shown, then paste the generated body.

### Sub-issue title: Define telemetry CSV schema

```markdown
## Description
Agree on required columns, timestamp format, units, and missing-value conventions for the initial dataset.

## Acceptance Criteria
- [ ] A schema document lists each column, type, unit, and meaning.
- [ ] A small example row conforms to the schema.
- [ ] The schema is reviewed by both teammates.

## Testing Requirements
- [ ] Check the example row against the schema.
- [ ] Check that required columns and units are unambiguous.
- [ ] Ensure the relevant automated test suite passes.

## Pull Request Requirements
- [ ] Submit the implementation through a pull request.
- [ ] Link this issue in the pull request (for example, `Closes #ISSUE_NUMBER` when appropriate).
- [ ] Summarize the change and any relevant design decisions.
- [ ] Ensure tests pass and request teammate review.
- [ ] Address review feedback before merging.
```

### Sub-issue title: Create a small normal telemetry dataset

```markdown
## Description
Create a clearly labelled simulated CSV dataset representing normal spacecraft measurements.

## Acceptance Criteria
- [ ] The CSV follows the agreed schema.
- [ ] Timestamps are ordered and parseable.
- [ ] Values are explicitly labelled as simulated and have documented illustrative ranges.

## Testing Requirements
- [ ] Load the file using a CSV reader.
- [ ] Check row count, required columns, and timestamp parsing.
- [ ] Ensure the relevant automated test suite passes.

## Pull Request Requirements
- [ ] Submit the implementation through a pull request.
- [ ] Link this issue in the pull request (for example, `Closes #ISSUE_NUMBER` when appropriate).
- [ ] Summarize the change and any relevant design decisions.
- [ ] Ensure tests pass and request teammate review.
- [ ] Address review feedback before merging.
```

### Sub-issue title: Implement telemetry CSV loading

```markdown
## Description
Implement a Python function that loads a CSV file using the agreed schema.

## Acceptance Criteria
- [ ] The function accepts a file path.
- [ ] Valid data is returned in the agreed representation.
- [ ] Missing file and malformed CSV errors are understandable.

## Testing Requirements
- [ ] Test valid file, missing file, and malformed file.
- [ ] Run telemetry tests.
- [ ] Ensure the relevant automated test suite passes.

## Pull Request Requirements
- [ ] Submit the implementation through a pull request.
- [ ] Link this issue in the pull request (for example, `Closes #ISSUE_NUMBER` when appropriate).
- [ ] Summarize the change and any relevant design decisions.
- [ ] Ensure tests pass and request teammate review.
- [ ] Address review feedback before merging.
```

### Sub-issue title: Validate telemetry files and measurements

```markdown
## Description
Validate required columns, timestamp values, and numeric measurement fields.

## Acceptance Criteria
- [ ] Missing required columns are reported.
- [ ] Invalid timestamps and non-numeric values are handled explicitly.
- [ ] The validation behaviour is documented.

## Testing Requirements
- [ ] Test missing columns, invalid timestamps, and invalid numeric values.
- [ ] Run telemetry tests.
- [ ] Ensure the relevant automated test suite passes.

## Pull Request Requirements
- [ ] Submit the implementation through a pull request.
- [ ] Link this issue in the pull request (for example, `Closes #ISSUE_NUMBER` when appropriate).
- [ ] Summarize the change and any relevant design decisions.
- [ ] Ensure tests pass and request teammate review.
- [ ] Address review feedback before merging.
```

### Sub-issue title: Display loaded telemetry and plot battery temperature

```markdown
## Description
Display a useful preview of loaded measurements and create a battery-temperature-versus-time plot.

## Acceptance Criteria
- [ ] The preview shows the expected columns and values.
- [ ] The plot uses timestamp on the x-axis and temperature with units on the y-axis.
- [ ] Empty or invalid data does not crash the program.

## Testing Requirements
- [ ] Test the data passed to plotting.
- [ ] Perform a manual run with the sample CSV.
- [ ] Ensure the relevant automated test suite passes.

## Pull Request Requirements
- [ ] Submit the implementation through a pull request.
- [ ] Link this issue in the pull request (for example, `Closes #ISSUE_NUMBER` when appropriate).
- [ ] Summarize the change and any relevant design decisions.
- [ ] Ensure tests pass and request teammate review.
- [ ] Address review feedback before merging.
```

### Sub-issue title: Write tests and integrate the telemetry walking skeleton

```markdown
## Description
Connect loading, validation, display, and plotting into one documented end-to-end workflow.

## Acceptance Criteria
- [ ] The end-to-end workflow runs using the sample CSV.
- [ ] Automated tests cover the key success and failure cases.
- [ ] README explains how to run the walking skeleton.

## Testing Requirements
- [ ] Run the full relevant test suite.
- [ ] Perform a clean end-to-end run from documented instructions.
- [ ] Ensure the relevant automated test suite passes.

## Pull Request Requirements
- [ ] Submit the implementation through a pull request.
- [ ] Link this issue in the pull request (for example, `Closes #ISSUE_NUMBER` when appropriate).
- [ ] Summarize the change and any relevant design decisions.
- [ ] Ensure tests pass and request teammate review.
- [ ] Address review feedback before merging.
```


## Child issue bodies for parent: 2 — Telemetry monitoring: Visualize spacecraft measurements over time

Create each of the following as a **separate GitHub sub-issue** using the parent's Sub-issues section. Use the title exactly as shown, then paste the generated body.

### Sub-issue title: Organize telemetry measurements as time series

```markdown
## Description
Provide a consistent way to select and retrieve a telemetry parameter with its timestamps.

## Acceptance Criteria
- [ ] A parameter can be selected by its agreed name.
- [ ] Values remain aligned with timestamps.
- [ ] Unknown parameters are handled clearly.

## Testing Requirements
- [ ] Test known and unknown parameters.
- [ ] Test timestamp/value alignment.
- [ ] Ensure the relevant automated test suite passes.

## Pull Request Requirements
- [ ] Submit the implementation through a pull request.
- [ ] Link this issue in the pull request (for example, `Closes #ISSUE_NUMBER` when appropriate).
- [ ] Summarize the change and any relevant design decisions.
- [ ] Ensure tests pass and request teammate review.
- [ ] Address review feedback before merging.
```

### Sub-issue title: Add plotting for battery voltage

```markdown
## Description
Add a time-series plot for battery voltage using the existing telemetry data.

## Acceptance Criteria
- [ ] Voltage is plotted against timestamp.
- [ ] Axis labels include the parameter and unit.
- [ ] Empty data is handled.

## Testing Requirements
- [ ] Test selected voltage data.
- [ ] Manually inspect a plot from sample data.
- [ ] Ensure the relevant automated test suite passes.

## Pull Request Requirements
- [ ] Submit the implementation through a pull request.
- [ ] Link this issue in the pull request (for example, `Closes #ISSUE_NUMBER` when appropriate).
- [ ] Summarize the change and any relevant design decisions.
- [ ] Ensure tests pass and request teammate review.
- [ ] Address review feedback before merging.
```

### Sub-issue title: Add plotting for battery temperature and other agreed parameters

```markdown
## Description
Extend plotting to the other telemetry parameters agreed for the project.

## Acceptance Criteria
- [ ] Each supported parameter can be plotted.
- [ ] Units and labels are correct for each parameter.
- [ ] Unsupported parameters produce a clear message.

## Testing Requirements
- [ ] Test each supported parameter.
- [ ] Check labels and units.
- [ ] Ensure the relevant automated test suite passes.

## Pull Request Requirements
- [ ] Submit the implementation through a pull request.
- [ ] Link this issue in the pull request (for example, `Closes #ISSUE_NUMBER` when appropriate).
- [ ] Summarize the change and any relevant design decisions.
- [ ] Ensure tests pass and request teammate review.
- [ ] Address review feedback before merging.
```

### Sub-issue title: Implement telemetry parameter selection

```markdown
## Description
Allow the user to choose which telemetry parameter to inspect.

## Acceptance Criteria
- [ ] The selected parameter is used in the displayed plot.
- [ ] The available parameter list comes from the agreed schema.
- [ ] Invalid selections are handled.

## Testing Requirements
- [ ] Test valid and invalid selections.
- [ ] Manually verify parameter switching.
- [ ] Ensure the relevant automated test suite passes.

## Pull Request Requirements
- [ ] Submit the implementation through a pull request.
- [ ] Link this issue in the pull request (for example, `Closes #ISSUE_NUMBER` when appropriate).
- [ ] Summarize the change and any relevant design decisions.
- [ ] Ensure tests pass and request teammate review.
- [ ] Address review feedback before merging.
```

### Sub-issue title: Handle missing samples and plot labels/units

```markdown
## Description
Make plots readable and robust when samples are missing or values are unavailable.

## Acceptance Criteria
- [ ] Missing samples do not crash plotting.
- [ ] Plot labels, units, and title identify the selected parameter.
- [ ] The treatment of missing samples is documented.

## Testing Requirements
- [ ] Test data containing missing samples.
- [ ] Inspect plot output.
- [ ] Ensure the relevant automated test suite passes.

## Pull Request Requirements
- [ ] Submit the implementation through a pull request.
- [ ] Link this issue in the pull request (for example, `Closes #ISSUE_NUMBER` when appropriate).
- [ ] Summarize the change and any relevant design decisions.
- [ ] Ensure tests pass and request teammate review.
- [ ] Address review feedback before merging.
```

### Sub-issue title: Test and integrate telemetry visualization

```markdown
## Description
Integrate parameter selection and plots with the telemetry workflow.

## Acceptance Criteria
- [ ] The user can load data, select a parameter, and view its plot.
- [ ] Tests cover parameter selection and data preparation.
- [ ] Usage instructions are updated.

## Testing Requirements
- [ ] Run visualization tests.
- [ ] Perform an end-to-end manual check.
- [ ] Ensure the relevant automated test suite passes.

## Pull Request Requirements
- [ ] Submit the implementation through a pull request.
- [ ] Link this issue in the pull request (for example, `Closes #ISSUE_NUMBER` when appropriate).
- [ ] Summarize the change and any relevant design decisions.
- [ ] Ensure tests pass and request teammate review.
- [ ] Address review feedback before merging.
```


## Child issue bodies for parent: 3 — FDIR core: Implement a configurable rule engine

Create each of the following as a **separate GitHub sub-issue** using the parent's Sub-issues section. Use the title exactly as shown, then paste the generated body.

### Sub-issue title: Design and document the JSON rule schema

```markdown
## Description
Define the fields required to describe a rule, including ID, parameter, operator, threshold, severity, and subsystem association where applicable.

## Acceptance Criteria
- [ ] The schema is documented with an example.
- [ ] Required and optional fields are identified.
- [ ] Field types and allowed operators are specified.

## Testing Requirements
- [ ] Validate the example against the documented schema.
- [ ] Review schema with both teammates.
- [ ] Ensure the relevant automated test suite passes.

## Pull Request Requirements
- [ ] Submit the implementation through a pull request.
- [ ] Link this issue in the pull request (for example, `Closes #ISSUE_NUMBER` when appropriate).
- [ ] Summarize the change and any relevant design decisions.
- [ ] Ensure tests pass and request teammate review.
- [ ] Address review feedback before merging.
```

### Sub-issue title: Implement rule configuration loading and validation

```markdown
## Description
Load rules from JSON and reject malformed or incomplete configurations.

## Acceptance Criteria
- [ ] Valid configuration loads successfully.
- [ ] Missing fields and invalid types produce clear errors.
- [ ] Invalid operators are rejected.

## Testing Requirements
- [ ] Test valid JSON, malformed JSON, missing fields, and invalid types.
- [ ] Run rule-engine tests.
- [ ] Ensure the relevant automated test suite passes.

## Pull Request Requirements
- [ ] Submit the implementation through a pull request.
- [ ] Link this issue in the pull request (for example, `Closes #ISSUE_NUMBER` when appropriate).
- [ ] Summarize the change and any relevant design decisions.
- [ ] Ensure tests pass and request teammate review.
- [ ] Address review feedback before merging.
```

### Sub-issue title: Implement comparison operators

```markdown
## Description
Implement the comparison operations required by the rule format.

## Acceptance Criteria
- [ ] At minimum >, <, >=, <=, and == behave as documented.
- [ ] Unsupported operators are rejected.
- [ ] Boundary behaviour is consistent.

## Testing Requirements
- [ ] Test true, false, and equality-boundary cases for each operator.
- [ ] Run rule-engine tests.
- [ ] Ensure the relevant automated test suite passes.

## Pull Request Requirements
- [ ] Submit the implementation through a pull request.
- [ ] Link this issue in the pull request (for example, `Closes #ISSUE_NUMBER` when appropriate).
- [ ] Summarize the change and any relevant design decisions.
- [ ] Ensure tests pass and request teammate review.
- [ ] Address review feedback before merging.
```

### Sub-issue title: Implement single-rule evaluation

```markdown
## Description
Evaluate one configured rule against a telemetry measurement.

## Acceptance Criteria
- [ ] The result indicates whether the rule triggered.
- [ ] Missing parameters and invalid values are handled explicitly.
- [ ] The result identifies the rule.

## Testing Requirements
- [ ] Test triggering and non-triggering values.
- [ ] Test missing parameter and invalid measurement.
- [ ] Ensure the relevant automated test suite passes.

## Pull Request Requirements
- [ ] Submit the implementation through a pull request.
- [ ] Link this issue in the pull request (for example, `Closes #ISSUE_NUMBER` when appropriate).
- [ ] Summarize the change and any relevant design decisions.
- [ ] Ensure tests pass and request teammate review.
- [ ] Address review feedback before merging.
```

### Sub-issue title: Implement evaluation of multiple rules

```markdown
## Description
Evaluate a collection of rules against a telemetry sample.

## Acceptance Criteria
- [ ] All enabled valid rules are evaluated.
- [ ] Results identify each triggered rule.
- [ ] One invalid rule does not silently produce a false result.

## Testing Requirements
- [ ] Test multiple triggered and non-triggered rules.
- [ ] Test rule ordering and invalid configuration handling.
- [ ] Ensure the relevant automated test suite passes.

## Pull Request Requirements
- [ ] Submit the implementation through a pull request.
- [ ] Link this issue in the pull request (for example, `Closes #ISSUE_NUMBER` when appropriate).
- [ ] Summarize the change and any relevant design decisions.
- [ ] Ensure tests pass and request teammate review.
- [ ] Address review feedback before merging.
```

### Sub-issue title: Add rule-engine tests and example configuration

```markdown
## Description
Provide a documented example rules file and comprehensive tests for the rule engine.

## Acceptance Criteria
- [ ] Example configuration loads successfully.
- [ ] Tests cover operators, boundaries, and invalid rules.
- [ ] README or configuration documentation explains how to run the examples.

## Testing Requirements
- [ ] Run the full rule-engine test suite.
- [ ] Verify example configuration manually.
- [ ] Ensure the relevant automated test suite passes.

## Pull Request Requirements
- [ ] Submit the implementation through a pull request.
- [ ] Link this issue in the pull request (for example, `Closes #ISSUE_NUMBER` when appropriate).
- [ ] Summarize the change and any relevant design decisions.
- [ ] Ensure tests pass and request teammate review.
- [ ] Address review feedback before merging.
```


## Child issue bodies for parent: 4 — Fault detection: Generate and manage fault alerts

Create each of the following as a **separate GitHub sub-issue** using the parent's Sub-issues section. Use the title exactly as shown, then paste the generated body.

### Sub-issue title: Define the fault event data structure

```markdown
## Description
Define a structured representation for a detected fault.

## Acceptance Criteria
- [ ] Fault event includes an ID, timestamp, rule reference, and severity.
- [ ] Fault state is represented consistently.
- [ ] The structure is documented.

## Testing Requirements
- [ ] Test creation and required fields.
- [ ] Test serialization if used.
- [ ] Ensure the relevant automated test suite passes.

## Pull Request Requirements
- [ ] Submit the implementation through a pull request.
- [ ] Link this issue in the pull request (for example, `Closes #ISSUE_NUMBER` when appropriate).
- [ ] Summarize the change and any relevant design decisions.
- [ ] Ensure tests pass and request teammate review.
- [ ] Address review feedback before merging.
```

### Sub-issue title: Connect telemetry processing to the rule engine

```markdown
## Description
Pass validated telemetry samples to the rule engine as part of the processing workflow.

## Acceptance Criteria
- [ ] Telemetry samples reach the evaluator in the agreed format.
- [ ] Invalid samples are handled before evaluation.
- [ ] The integration is independent of the dashboard.

## Testing Requirements
- [ ] Test normal sample flow.
- [ ] Test invalid sample handling.
- [ ] Ensure the relevant automated test suite passes.

## Pull Request Requirements
- [ ] Submit the implementation through a pull request.
- [ ] Link this issue in the pull request (for example, `Closes #ISSUE_NUMBER` when appropriate).
- [ ] Summarize the change and any relevant design decisions.
- [ ] Ensure tests pass and request teammate review.
- [ ] Address review feedback before merging.
```

### Sub-issue title: Generate fault events when rules trigger

```markdown
## Description
Convert triggered rule results into structured fault events.

## Acceptance Criteria
- [ ] Triggered rules create fault events.
- [ ] Non-triggered rules do not create fault events.
- [ ] Fault events retain rule and timestamp information.

## Testing Requirements
- [ ] Test triggered and non-triggered rules.
- [ ] Test event fields.
- [ ] Ensure the relevant automated test suite passes.

## Pull Request Requirements
- [ ] Submit the implementation through a pull request.
- [ ] Link this issue in the pull request (for example, `Closes #ISSUE_NUMBER` when appropriate).
- [ ] Summarize the change and any relevant design decisions.
- [ ] Ensure tests pass and request teammate review.
- [ ] Address review feedback before merging.
```

### Sub-issue title: Implement severity and fault-state tracking

```markdown
## Description
Track severity and whether a fault is active or cleared.

## Acceptance Criteria
- [ ] Severity comes from the rule configuration.
- [ ] Fault state transitions are defined.
- [ ] Unknown severity values are rejected or handled explicitly.

## Testing Requirements
- [ ] Test severity assignment and state transitions.
- [ ] Test invalid severity.
- [ ] Ensure the relevant automated test suite passes.

## Pull Request Requirements
- [ ] Submit the implementation through a pull request.
- [ ] Link this issue in the pull request (for example, `Closes #ISSUE_NUMBER` when appropriate).
- [ ] Summarize the change and any relevant design decisions.
- [ ] Ensure tests pass and request teammate review.
- [ ] Address review feedback before merging.
```

### Sub-issue title: Handle repeated and cleared fault conditions

```markdown
## Description
Avoid duplicate active alerts for repeated samples and support clearing when a defined clearing condition is met.

## Acceptance Criteria
- [ ] Repeated samples do not create uncontrolled duplicate active faults.
- [ ] A documented clearing condition can clear a fault.
- [ ] The event history preserves the relevant transitions.

## Testing Requirements
- [ ] Test repeated trigger, continued active state, and clearing.
- [ ] Test a new trigger after clearing.
- [ ] Ensure the relevant automated test suite passes.

## Pull Request Requirements
- [ ] Submit the implementation through a pull request.
- [ ] Link this issue in the pull request (for example, `Closes #ISSUE_NUMBER` when appropriate).
- [ ] Summarize the change and any relevant design decisions.
- [ ] Ensure tests pass and request teammate review.
- [ ] Address review feedback before merging.
```

### Sub-issue title: Test and integrate fault detection

```markdown
## Description
Connect the detector to telemetry and rules and verify the full detection path.

## Acceptance Criteria
- [ ] A sample fault scenario produces the expected fault event.
- [ ] Normal telemetry does not produce that fault.
- [ ] Tests cover the detection pipeline.

## Testing Requirements
- [ ] Run detector and integration tests.
- [ ] Perform an end-to-end scenario check.
- [ ] Ensure the relevant automated test suite passes.

## Pull Request Requirements
- [ ] Submit the implementation through a pull request.
- [ ] Link this issue in the pull request (for example, `Closes #ISSUE_NUMBER` when appropriate).
- [ ] Summarize the change and any relevant design decisions.
- [ ] Ensure tests pass and request teammate review.
- [ ] Address review feedback before merging.
```


## Child issue bodies for parent: 5 — Fault isolation: Identify suspected faulty subsystems

Create each of the following as a **separate GitHub sub-issue** using the parent's Sub-issues section. Use the title exactly as shown, then paste the generated body.

### Sub-issue title: Define supported subsystems and fault-to-subsystem mappings

```markdown
## Description
List the subsystems in scope and document which supported fault rules are associated with each.

## Acceptance Criteria
- [ ] Subsystem names are consistent across the project.
- [ ] Each supported mapping has a documented rationale.
- [ ] Unmapped faults are explicitly allowed.

## Testing Requirements
- [ ] Review mappings against the supported rules.
- [ ] Test mapping lookup data.
- [ ] Ensure the relevant automated test suite passes.

## Pull Request Requirements
- [ ] Submit the implementation through a pull request.
- [ ] Link this issue in the pull request (for example, `Closes #ISSUE_NUMBER` when appropriate).
- [ ] Summarize the change and any relevant design decisions.
- [ ] Ensure tests pass and request teammate review.
- [ ] Address review feedback before merging.
```

### Sub-issue title: Design the isolation result structure

```markdown
## Description
Define the fields returned by the isolator.

## Acceptance Criteria
- [ ] Result identifies the input fault.
- [ ] Result contains suspected subsystem or unknown.
- [ ] Result records the evidence or mapping used.

## Testing Requirements
- [ ] Test result creation for known and unknown subsystem.
- [ ] Review result fields.
- [ ] Ensure the relevant automated test suite passes.

## Pull Request Requirements
- [ ] Submit the implementation through a pull request.
- [ ] Link this issue in the pull request (for example, `Closes #ISSUE_NUMBER` when appropriate).
- [ ] Summarize the change and any relevant design decisions.
- [ ] Ensure tests pass and request teammate review.
- [ ] Address review feedback before merging.
```

### Sub-issue title: Implement deterministic fault isolation

```markdown
## Description
Use documented mappings to identify the subsystem associated with a detected fault.

## Acceptance Criteria
- [ ] Known fault types return the mapped subsystem.
- [ ] Unknown fault types return an unknown result.
- [ ] The implementation does not claim unsupported root-cause certainty.

## Testing Requirements
- [ ] Test known mappings and unknown fault types.
- [ ] Run isolation tests.
- [ ] Ensure the relevant automated test suite passes.

## Pull Request Requirements
- [ ] Submit the implementation through a pull request.
- [ ] Link this issue in the pull request (for example, `Closes #ISSUE_NUMBER` when appropriate).
- [ ] Summarize the change and any relevant design decisions.
- [ ] Ensure tests pass and request teammate review.
- [ ] Address review feedback before merging.
```

### Sub-issue title: Include related telemetry evidence in isolation results

```markdown
## Description
Attach relevant telemetry measurements to the isolation result when available.

## Acceptance Criteria
- [ ] Result identifies relevant measurements and values.
- [ ] Missing evidence is represented clearly.
- [ ] Evidence does not change the result without documented logic.

## Testing Requirements
- [ ] Test present and missing evidence.
- [ ] Check result references the correct telemetry sample.
- [ ] Ensure the relevant automated test suite passes.

## Pull Request Requirements
- [ ] Submit the implementation through a pull request.
- [ ] Link this issue in the pull request (for example, `Closes #ISSUE_NUMBER` when appropriate).
- [ ] Summarize the change and any relevant design decisions.
- [ ] Ensure tests pass and request teammate review.
- [ ] Address review feedback before merging.
```

### Sub-issue title: Handle unknown or conflicting isolation cases

```markdown
## Description
Define behaviour when mappings are missing or evidence is inconsistent.

## Acceptance Criteria
- [ ] Unknown cases are reported explicitly.
- [ ] Conflicting evidence does not produce fabricated certainty.
- [ ] Limitations are documented.

## Testing Requirements
- [ ] Test unknown and conflicting cases.
- [ ] Review messages/results.
- [ ] Ensure the relevant automated test suite passes.

## Pull Request Requirements
- [ ] Submit the implementation through a pull request.
- [ ] Link this issue in the pull request (for example, `Closes #ISSUE_NUMBER` when appropriate).
- [ ] Summarize the change and any relevant design decisions.
- [ ] Ensure tests pass and request teammate review.
- [ ] Address review feedback before merging.
```

### Sub-issue title: Test and integrate fault isolation

```markdown
## Description
Connect fault events to the isolator and verify the result is available to later components.

## Acceptance Criteria
- [ ] Detected faults produce an isolation result where possible.
- [ ] Unknown cases remain safe and explicit.
- [ ] Integration tests pass.

## Testing Requirements
- [ ] Run isolation and integration tests.
- [ ] Perform a sample fault scenario.
- [ ] Ensure the relevant automated test suite passes.

## Pull Request Requirements
- [ ] Submit the implementation through a pull request.
- [ ] Link this issue in the pull request (for example, `Closes #ISSUE_NUMBER` when appropriate).
- [ ] Summarize the change and any relevant design decisions.
- [ ] Ensure tests pass and request teammate review.
- [ ] Address review feedback before merging.
```


## Child issue bodies for parent: 6 — Recovery: Simulate predefined fault responses and safe mode

Create each of the following as a **separate GitHub sub-issue** using the parent's Sub-issues section. Use the title exactly as shown, then paste the generated body.

### Sub-issue title: Define recovery action data structure

```markdown
## Description
Define how a simulated recovery action is represented.

## Acceptance Criteria
- [ ] Action has an ID, description, supported fault, and expected simulated effect.
- [ ] Action fields are documented.
- [ ] No real hardware command is represented as executable.

## Testing Requirements
- [ ] Test action creation and required fields.
- [ ] Review action definitions.
- [ ] Ensure the relevant automated test suite passes.

## Pull Request Requirements
- [ ] Submit the implementation through a pull request.
- [ ] Link this issue in the pull request (for example, `Closes #ISSUE_NUMBER` when appropriate).
- [ ] Summarize the change and any relevant design decisions.
- [ ] Ensure tests pass and request teammate review.
- [ ] Address review feedback before merging.
```

### Sub-issue title: Map supported faults to simulated recovery actions

```markdown
## Description
Create documented mappings from supported fault types to recovery procedures.

## Acceptance Criteria
- [ ] Each supported mapping has a rationale.
- [ ] Unsupported faults have no-action behaviour.
- [ ] Mappings are configurable or clearly separated from execution logic.

## Testing Requirements
- [ ] Test known and unsupported fault mappings.
- [ ] Review mappings.
- [ ] Ensure the relevant automated test suite passes.

## Pull Request Requirements
- [ ] Submit the implementation through a pull request.
- [ ] Link this issue in the pull request (for example, `Closes #ISSUE_NUMBER` when appropriate).
- [ ] Summarize the change and any relevant design decisions.
- [ ] Ensure tests pass and request teammate review.
- [ ] Address review feedback before merging.
```

### Sub-issue title: Implement recovery manager selection logic

```markdown
## Description
Select the configured recovery action for an incoming fault event.

## Acceptance Criteria
- [ ] Correct action is selected for supported fault.
- [ ] Unsupported fault returns explicit no-action result.
- [ ] Repeated requests are handled safely.

## Testing Requirements
- [ ] Test supported, unsupported, and repeated requests.
- [ ] Run recovery tests.
- [ ] Ensure the relevant automated test suite passes.

## Pull Request Requirements
- [ ] Submit the implementation through a pull request.
- [ ] Link this issue in the pull request (for example, `Closes #ISSUE_NUMBER` when appropriate).
- [ ] Summarize the change and any relevant design decisions.
- [ ] Ensure tests pass and request teammate review.
- [ ] Address review feedback before merging.
```

### Sub-issue title: Implement simulated safe-mode state

```markdown
## Description
Represent safe mode as an internal simulator state and implement the agreed state transition.

## Acceptance Criteria
- [ ] Safe mode can be activated by the configured simulated action.
- [ ] The state is visible to the application.
- [ ] No real spacecraft command is sent.

## Testing Requirements
- [ ] Test activation and state reporting.
- [ ] Test repeated activation.
- [ ] Ensure the relevant automated test suite passes.

## Pull Request Requirements
- [ ] Submit the implementation through a pull request.
- [ ] Link this issue in the pull request (for example, `Closes #ISSUE_NUMBER` when appropriate).
- [ ] Summarize the change and any relevant design decisions.
- [ ] Ensure tests pass and request teammate review.
- [ ] Address review feedback before merging.
```

### Sub-issue title: Record recovery action outcomes

```markdown
## Description
Record action start, completion, and simulated outcome.

## Acceptance Criteria
- [ ] Recovery result includes action and timestamps.
- [ ] Success/failure or not-applicable status is explicit.
- [ ] Result can be passed to event logging.

## Testing Requirements
- [ ] Test successful and no-action outcomes.
- [ ] Test timestamps and result fields.
- [ ] Ensure the relevant automated test suite passes.

## Pull Request Requirements
- [ ] Submit the implementation through a pull request.
- [ ] Link this issue in the pull request (for example, `Closes #ISSUE_NUMBER` when appropriate).
- [ ] Summarize the change and any relevant design decisions.
- [ ] Ensure tests pass and request teammate review.
- [ ] Address review feedback before merging.
```

### Sub-issue title: Test and integrate recovery procedures

```markdown
## Description
Connect fault detection/isolation outputs to recovery selection and verify the simulated response.

## Acceptance Criteria
- [ ] Supported scenario selects expected action.
- [ ] Unsupported scenario remains safe.
- [ ] Tests verify end-to-end recovery behaviour.

## Testing Requirements
- [ ] Run recovery and integration tests.
- [ ] Perform documented scenario demonstration.
- [ ] Ensure the relevant automated test suite passes.

## Pull Request Requirements
- [ ] Submit the implementation through a pull request.
- [ ] Link this issue in the pull request (for example, `Closes #ISSUE_NUMBER` when appropriate).
- [ ] Summarize the change and any relevant design decisions.
- [ ] Ensure tests pass and request teammate review.
- [ ] Address review feedback before merging.
```


## Child issue bodies for parent: 7 — Event logging: Record telemetry, faults, isolation, and recovery history

Create each of the following as a **separate GitHub sub-issue** using the parent's Sub-issues section. Use the title exactly as shown, then paste the generated body.

### Sub-issue title: Define a common event log schema

```markdown
## Description
Define a consistent structure for timestamped events from all components.

## Acceptance Criteria
- [ ] Event has timestamp, type, and relevant details.
- [ ] Fault/rule/action identifiers are included where applicable.
- [ ] Schema is documented.

## Testing Requirements
- [ ] Test required fields and event types.
- [ ] Review schema with teammates.
- [ ] Ensure the relevant automated test suite passes.

## Pull Request Requirements
- [ ] Submit the implementation through a pull request.
- [ ] Link this issue in the pull request (for example, `Closes #ISSUE_NUMBER` when appropriate).
- [ ] Summarize the change and any relevant design decisions.
- [ ] Ensure tests pass and request teammate review.
- [ ] Address review feedback before merging.
```

### Sub-issue title: Implement event recording

```markdown
## Description
Implement a reusable logger that records events in the selected local format.

## Acceptance Criteria
- [ ] Logger accepts a valid event.
- [ ] Events can be retrieved later in the selected format.
- [ ] Write failures are reported clearly.

## Testing Requirements
- [ ] Test recording and retrieval.
- [ ] Test invalid event and write failure handling.
- [ ] Ensure the relevant automated test suite passes.

## Pull Request Requirements
- [ ] Submit the implementation through a pull request.
- [ ] Link this issue in the pull request (for example, `Closes #ISSUE_NUMBER` when appropriate).
- [ ] Summarize the change and any relevant design decisions.
- [ ] Ensure tests pass and request teammate review.
- [ ] Address review feedback before merging.
```

### Sub-issue title: Record telemetry and fault events

```markdown
## Description
Connect telemetry processing and fault detection to the event logger.

## Acceptance Criteria
- [ ] Relevant telemetry/fault events are recorded.
- [ ] Timestamps and identifiers are preserved.
- [ ] Logging does not change detection results.

## Testing Requirements
- [ ] Test telemetry and fault event records.
- [ ] Run integration tests.
- [ ] Ensure the relevant automated test suite passes.

## Pull Request Requirements
- [ ] Submit the implementation through a pull request.
- [ ] Link this issue in the pull request (for example, `Closes #ISSUE_NUMBER` when appropriate).
- [ ] Summarize the change and any relevant design decisions.
- [ ] Ensure tests pass and request teammate review.
- [ ] Address review feedback before merging.
```

### Sub-issue title: Record isolation and recovery events

```markdown
## Description
Record isolation outcomes and simulated recovery actions.

## Acceptance Criteria
- [ ] Isolation and recovery events are recorded.
- [ ] Events link to the related fault where possible.
- [ ] Outcomes are represented accurately.

## Testing Requirements
- [ ] Test isolation/recovery event records.
- [ ] Check fault linkage.
- [ ] Ensure the relevant automated test suite passes.

## Pull Request Requirements
- [ ] Submit the implementation through a pull request.
- [ ] Link this issue in the pull request (for example, `Closes #ISSUE_NUMBER` when appropriate).
- [ ] Summarize the change and any relevant design decisions.
- [ ] Ensure tests pass and request teammate review.
- [ ] Address review feedback before merging.
```

### Sub-issue title: Display or retrieve chronological event history

```markdown
## Description
Provide a way to inspect events in chronological order.

## Acceptance Criteria
- [ ] Events can be retrieved in time order.
- [ ] Empty history is handled.
- [ ] Event type and details are understandable.

## Testing Requirements
- [ ] Test chronological ordering and empty history.
- [ ] Manually inspect example history.
- [ ] Ensure the relevant automated test suite passes.

## Pull Request Requirements
- [ ] Submit the implementation through a pull request.
- [ ] Link this issue in the pull request (for example, `Closes #ISSUE_NUMBER` when appropriate).
- [ ] Summarize the change and any relevant design decisions.
- [ ] Ensure tests pass and request teammate review.
- [ ] Address review feedback before merging.
```

### Sub-issue title: Test and integrate event logging

```markdown
## Description
Verify that one simulated fault produces a coherent event history across the FDIR pipeline.

## Acceptance Criteria
- [ ] Expected event types appear in the history.
- [ ] Ordering and identifiers are correct.
- [ ] Logging tests pass.

## Testing Requirements
- [ ] Run logger and integration tests.
- [ ] Perform end-to-end scenario.
- [ ] Ensure the relevant automated test suite passes.

## Pull Request Requirements
- [ ] Submit the implementation through a pull request.
- [ ] Link this issue in the pull request (for example, `Closes #ISSUE_NUMBER` when appropriate).
- [ ] Summarize the change and any relevant design decisions.
- [ ] Ensure tests pass and request teammate review.
- [ ] Address review feedback before merging.
```


## Child issue bodies for parent: 8 — Fault simulation: Introduce predefined spacecraft fault scenarios

Create each of the following as a **separate GitHub sub-issue** using the parent's Sub-issues section. Use the title exactly as shown, then paste the generated body.

### Sub-issue title: Define fault scenario format and expected outcomes

```markdown
## Description
Define how a scenario identifies its telemetry input, fault type, and expected FDIR result.

## Acceptance Criteria
- [ ] Scenario format is documented.
- [ ] Each scenario has an expected outcome.
- [ ] Scenarios are reproducible and labelled simulated.

## Testing Requirements
- [ ] Validate example scenario definitions.
- [ ] Review expected outcomes.
- [ ] Ensure the relevant automated test suite passes.

## Pull Request Requirements
- [ ] Submit the implementation through a pull request.
- [ ] Link this issue in the pull request (for example, `Closes #ISSUE_NUMBER` when appropriate).
- [ ] Summarize the change and any relevant design decisions.
- [ ] Ensure tests pass and request teammate review.
- [ ] Address review feedback before merging.
```

### Sub-issue title: Create battery overheating scenario

```markdown
## Description
Create a deterministic simulated telemetry dataset representing battery temperature above the project's documented demonstration threshold.

## Acceptance Criteria
- [ ] Dataset follows telemetry schema.
- [ ] Threshold is documented as illustrative or source-supported.
- [ ] Expected detection result is written down.

## Testing Requirements
- [ ] Load dataset and evaluate expected rule.
- [ ] Check reproducibility.
- [ ] Ensure the relevant automated test suite passes.

## Pull Request Requirements
- [ ] Submit the implementation through a pull request.
- [ ] Link this issue in the pull request (for example, `Closes #ISSUE_NUMBER` when appropriate).
- [ ] Summarize the change and any relevant design decisions.
- [ ] Ensure tests pass and request teammate review.
- [ ] Address review feedback before merging.
```

### Sub-issue title: Create low battery voltage scenario

```markdown
## Description
Create a deterministic simulated dataset representing a low-voltage condition.

## Acceptance Criteria
- [ ] Dataset follows telemetry schema.
- [ ] Demonstration threshold and assumptions are documented.
- [ ] Expected detection result is defined.

## Testing Requirements
- [ ] Load dataset and evaluate expected rule.
- [ ] Check reproducibility.
- [ ] Ensure the relevant automated test suite passes.

## Pull Request Requirements
- [ ] Submit the implementation through a pull request.
- [ ] Link this issue in the pull request (for example, `Closes #ISSUE_NUMBER` when appropriate).
- [ ] Summarize the change and any relevant design decisions.
- [ ] Ensure tests pass and request teammate review.
- [ ] Address review feedback before merging.
```

### Sub-issue title: Create sensor failure scenario

```markdown
## Description
Create a deterministic scenario representing an agreed sensor failure, such as missing, invalid, or stuck readings.

## Acceptance Criteria
- [ ] Scenario type is documented.
- [ ] Dataset follows the agreed invalid/missing-data conventions.
- [ ] Expected system behaviour is defined.

## Testing Requirements
- [ ] Test scenario parsing and expected validation/detection behaviour.
- [ ] Check reproducibility.
- [ ] Ensure the relevant automated test suite passes.

## Pull Request Requirements
- [ ] Submit the implementation through a pull request.
- [ ] Link this issue in the pull request (for example, `Closes #ISSUE_NUMBER` when appropriate).
- [ ] Summarize the change and any relevant design decisions.
- [ ] Ensure tests pass and request teammate review.
- [ ] Address review feedback before merging.
```

### Sub-issue title: Implement scenario selection/loading

```markdown
## Description
Allow the user or test runner to select and load a predefined scenario.

## Acceptance Criteria
- [ ] Available scenarios can be listed or selected.
- [ ] Selected scenario loads through the normal telemetry interface.
- [ ] Unknown scenario is handled clearly.

## Testing Requirements
- [ ] Test each known scenario and an unknown name.
- [ ] Run scenario-loading tests.
- [ ] Ensure the relevant automated test suite passes.

## Pull Request Requirements
- [ ] Submit the implementation through a pull request.
- [ ] Link this issue in the pull request (for example, `Closes #ISSUE_NUMBER` when appropriate).
- [ ] Summarize the change and any relevant design decisions.
- [ ] Ensure tests pass and request teammate review.
- [ ] Address review feedback before merging.
```

### Sub-issue title: Test scenario-to-FDIR end-to-end behaviour

```markdown
## Description
Run selected scenarios through telemetry, rules, detection, isolation, recovery, and logging where implemented.

## Acceptance Criteria
- [ ] Each scenario produces its documented expected outcome.
- [ ] Normal data remains a useful control case.
- [ ] Scenario tests are repeatable.

## Testing Requirements
- [ ] Run all scenario integration tests.
- [ ] Document any unsupported downstream component.
- [ ] Ensure the relevant automated test suite passes.

## Pull Request Requirements
- [ ] Submit the implementation through a pull request.
- [ ] Link this issue in the pull request (for example, `Closes #ISSUE_NUMBER` when appropriate).
- [ ] Summarize the change and any relevant design decisions.
- [ ] Ensure tests pass and request teammate review.
- [ ] Address review feedback before merging.
```


## Child issue bodies for parent: 9 — Rule configuration: Let users inspect and modify detection rules

Create each of the following as a **separate GitHub sub-issue** using the parent's Sub-issues section. Use the title exactly as shown, then paste the generated body.

### Sub-issue title: Define editable rule configuration fields

```markdown
## Description
Identify which rule fields users may inspect or edit and which must remain fixed.

## Acceptance Criteria
- [ ] Editable fields are documented.
- [ ] Required fields and constraints are specified.
- [ ] Unsafe arbitrary code is not allowed.

## Testing Requirements
- [ ] Review field list against rule schema.
- [ ] Test validation constraints.
- [ ] Ensure the relevant automated test suite passes.

## Pull Request Requirements
- [ ] Submit the implementation through a pull request.
- [ ] Link this issue in the pull request (for example, `Closes #ISSUE_NUMBER` when appropriate).
- [ ] Summarize the change and any relevant design decisions.
- [ ] Ensure tests pass and request teammate review.
- [ ] Address review feedback before merging.
```

### Sub-issue title: Implement rule configuration inspection

```markdown
## Description
Provide a way to list and inspect currently loaded rules.

## Acceptance Criteria
- [ ] All configured rules can be inspected.
- [ ] Rule ID, parameter, operator, threshold, and severity are visible.
- [ ] Empty configuration is handled.

## Testing Requirements
- [ ] Test populated and empty configuration.
- [ ] Check displayed fields.
- [ ] Ensure the relevant automated test suite passes.

## Pull Request Requirements
- [ ] Submit the implementation through a pull request.
- [ ] Link this issue in the pull request (for example, `Closes #ISSUE_NUMBER` when appropriate).
- [ ] Summarize the change and any relevant design decisions.
- [ ] Ensure tests pass and request teammate review.
- [ ] Address review feedback before merging.
```

### Sub-issue title: Implement validated threshold/rule editing

```markdown
## Description
Allow supported rule values to be changed and validate the changes before use.

## Acceptance Criteria
- [ ] Valid threshold edits are accepted.
- [ ] Invalid type/operator/required fields are rejected.
- [ ] The active engine uses the accepted configuration.

## Testing Requirements
- [ ] Test valid and invalid edits.
- [ ] Verify updated rule evaluation.
- [ ] Ensure the relevant automated test suite passes.

## Pull Request Requirements
- [ ] Submit the implementation through a pull request.
- [ ] Link this issue in the pull request (for example, `Closes #ISSUE_NUMBER` when appropriate).
- [ ] Summarize the change and any relevant design decisions.
- [ ] Ensure tests pass and request teammate review.
- [ ] Address review feedback before merging.
```

### Sub-issue title: Implement configuration reload

```markdown
## Description
Reload a saved valid configuration without restarting the whole application where feasible.

## Acceptance Criteria
- [ ] Reloaded rules replace or update the active configuration predictably.
- [ ] Reload errors do not silently corrupt active rules.
- [ ] Behaviour is documented.

## Testing Requirements
- [ ] Test successful reload and invalid reload.
- [ ] Check active configuration after reload.
- [ ] Ensure the relevant automated test suite passes.

## Pull Request Requirements
- [ ] Submit the implementation through a pull request.
- [ ] Link this issue in the pull request (for example, `Closes #ISSUE_NUMBER` when appropriate).
- [ ] Summarize the change and any relevant design decisions.
- [ ] Ensure tests pass and request teammate review.
- [ ] Address review feedback before merging.
```

### Sub-issue title: Handle invalid configuration and restore defaults

```markdown
## Description
Provide clear errors and a documented way to return to the agreed default rule set.

## Acceptance Criteria
- [ ] Invalid configuration is reported.
- [ ] A default configuration can be restored or reloaded.
- [ ] No arbitrary code is executed from configuration.

## Testing Requirements
- [ ] Test invalid configuration and restore behaviour.
- [ ] Run rule tests.
- [ ] Ensure the relevant automated test suite passes.

## Pull Request Requirements
- [ ] Submit the implementation through a pull request.
- [ ] Link this issue in the pull request (for example, `Closes #ISSUE_NUMBER` when appropriate).
- [ ] Summarize the change and any relevant design decisions.
- [ ] Ensure tests pass and request teammate review.
- [ ] Address review feedback before merging.
```

### Sub-issue title: Test and integrate rule configuration

```markdown
## Description
Verify edited rules are used by the rule engine and produce expected detection results.

## Acceptance Criteria
- [ ] User changes affect evaluation as documented.
- [ ] Invalid changes are rejected.
- [ ] Tests cover configuration-to-evaluation flow.

## Testing Requirements
- [ ] Run configuration and integration tests.
- [ ] Perform a manual rule-edit demonstration.
- [ ] Ensure the relevant automated test suite passes.

## Pull Request Requirements
- [ ] Submit the implementation through a pull request.
- [ ] Link this issue in the pull request (for example, `Closes #ISSUE_NUMBER` when appropriate).
- [ ] Summarize the change and any relevant design decisions.
- [ ] Ensure tests pass and request teammate review.
- [ ] Address review feedback before merging.
```


## Child issue bodies for parent: 10 — Integrated dashboard: Present FDIR status and historical analysis

Create each of the following as a **separate GitHub sub-issue** using the parent's Sub-issues section. Use the title exactly as shown, then paste the generated body.

### Sub-issue title: Choose and document dashboard layout

```markdown
## Description
Plan the dashboard sections and user workflow before implementing the interface.

## Acceptance Criteria
- [ ] Layout includes telemetry, faults, isolation, recovery, and event history.
- [ ] Empty/no-fault state is considered.
- [ ] Chosen UI technology is documented.

## Testing Requirements
- [ ] Review layout against parent acceptance criteria.
- [ ] Get teammate agreement.
- [ ] Ensure the relevant automated test suite passes.

## Pull Request Requirements
- [ ] Submit the implementation through a pull request.
- [ ] Link this issue in the pull request (for example, `Closes #ISSUE_NUMBER` when appropriate).
- [ ] Summarize the change and any relevant design decisions.
- [ ] Ensure tests pass and request teammate review.
- [ ] Address review feedback before merging.
```

### Sub-issue title: Integrate telemetry plots

```markdown
## Description
Display existing telemetry plots in the dashboard using the core telemetry components.

## Acceptance Criteria
- [ ] Dashboard can display selected telemetry plots.
- [ ] Plot labels and units are retained.
- [ ] No duplicated telemetry-processing logic is introduced.

## Testing Requirements
- [ ] Test dashboard data preparation.
- [ ] Manually launch and inspect plots.
- [ ] Ensure the relevant automated test suite passes.

## Pull Request Requirements
- [ ] Submit the implementation through a pull request.
- [ ] Link this issue in the pull request (for example, `Closes #ISSUE_NUMBER` when appropriate).
- [ ] Summarize the change and any relevant design decisions.
- [ ] Ensure tests pass and request teammate review.
- [ ] Address review feedback before merging.
```

### Sub-issue title: Display active faults and severity

```markdown
## Description
Show active/recent fault events and their severity in the dashboard.

## Acceptance Criteria
- [ ] Fault ID, time, and severity are visible.
- [ ] No-fault state is clear.
- [ ] Display updates from the FDIR results.

## Testing Requirements
- [ ] Test with fault and no-fault data.
- [ ] Check displayed fields.
- [ ] Ensure the relevant automated test suite passes.

## Pull Request Requirements
- [ ] Submit the implementation through a pull request.
- [ ] Link this issue in the pull request (for example, `Closes #ISSUE_NUMBER` when appropriate).
- [ ] Summarize the change and any relevant design decisions.
- [ ] Ensure tests pass and request teammate review.
- [ ] Address review feedback before merging.
```

### Sub-issue title: Display isolation and recovery results

```markdown
## Description
Show suspected subsystem and simulated recovery outcome for each relevant fault.

## Acceptance Criteria
- [ ] Isolation result is visible.
- [ ] Recovery action and outcome are visible.
- [ ] Unknown/no-action states are represented honestly.

## Testing Requirements
- [ ] Test known and unknown isolation/recovery cases.
- [ ] Manually inspect dashboard.
- [ ] Ensure the relevant automated test suite passes.

## Pull Request Requirements
- [ ] Submit the implementation through a pull request.
- [ ] Link this issue in the pull request (for example, `Closes #ISSUE_NUMBER` when appropriate).
- [ ] Summarize the change and any relevant design decisions.
- [ ] Ensure tests pass and request teammate review.
- [ ] Address review feedback before merging.
```

### Sub-issue title: Display event history and historical summaries

```markdown
## Description
Show chronological event history and summaries derived from recorded simulation data.

## Acceptance Criteria
- [ ] Events are displayed in chronological order.
- [ ] Summary values are derived from actual recorded data.
- [ ] Empty history is handled.

## Testing Requirements
- [ ] Test ordering and summary calculations.
- [ ] Check empty and populated history.
- [ ] Ensure the relevant automated test suite passes.

## Pull Request Requirements
- [ ] Submit the implementation through a pull request.
- [ ] Link this issue in the pull request (for example, `Closes #ISSUE_NUMBER` when appropriate).
- [ ] Summarize the change and any relevant design decisions.
- [ ] Ensure tests pass and request teammate review.
- [ ] Address review feedback before merging.
```

### Sub-issue title: Perform end-to-end integration tests and document dashboard usage

```markdown
## Description
Verify the dashboard presents a complete supported simulation workflow and document how to launch it.

## Acceptance Criteria
- [ ] Documented launch command works.
- [ ] A sample scenario can be demonstrated.
- [ ] Tests or a documented manual test cover the integrated workflow.
- [ ] README is updated.

## Testing Requirements
- [ ] Run full test suite.
- [ ] Perform clean end-to-end demonstration.
- [ ] Ensure the relevant automated test suite passes.

## Pull Request Requirements
- [ ] Submit the implementation through a pull request.
- [ ] Link this issue in the pull request (for example, `Closes #ISSUE_NUMBER` when appropriate).
- [ ] Summarize the change and any relevant design decisions.
- [ ] Ensure tests pass and request teammate review.
- [ ] Address review feedback before merging.
```
