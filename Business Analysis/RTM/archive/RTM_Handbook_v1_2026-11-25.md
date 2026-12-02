# Requirements gathering and traceability handbook
Version 1.0 · Companion to RTM_Register.md

Maintain the register in GitHub. Each level answers a different question. The BRD captures what the client asked for, the feature groups related needs, the requirement states an observable obligation, the story explains who benefits, the task assigns work, and the test records how the team checks the result.

## Start a project

Copy the register to the project repository. Its populated rows demonstrate the workflow using fictional documents, people, approvals and runs. Clear all data rows together and retain the table headers and separator lines. Replace the introductory training note with the real project name. In Project, enter the dataset name, template version, project baseline and review scope. Define scope as a specific release/build and environment so readers know which test results apply. Use distinct baselines or Git tags for successive agreed snapshots.

## Maintain the six stages

| Stage | What to enter | How to review it |
| --- | --- | --- |
| 1. Capture client BRD inputs | Assign a stable BRD ID to each distinct client need. Keep the original client ID, a one-line summary, fuller description, file/version, precise locator and source wording. For a PDF use page and row, for Word use heading and table row, and for an image use filename and labelled region. | Check each entry against the original. Mark uncertain image text as unreadable, open a question and request a clearer source. Preserve conflicting versions with their locators. |
| 2. Group needs into features | Give each coherent capability a feature ID, name, description and accountable owner if known. Add a groups_into link from each supporting BRD. | A feature can serve several BRDs and a BRD can contribute to several features. Check that grouping preserves every distinct need. |
| 3. Specify requirements | Give each independently verifiable obligation a REQ ID, one-liner, description, type and observable acceptance criterion. Link its feature. Record its basis, priority, owner and review state. | Consider functional behaviour, technical constraints, security, privacy, integration, data, accessibility, performance, reliability and operations when relevant. Ask for missing thresholds, operating conditions and exceptions. Mark proposed additions as analyst proposals until reviewed. |
| 4. Write stories | Record story ID, short title, actor, intended outcome, reason and acceptance criteria. Link every requirement the story helps deliver. | Include relevant success and failure paths. If a criterion adds a new obligation, raise it for scope review and trace it once accepted. In the example, the unsuccessful-save behaviour needs this review before it can be claimed as covered. |
| 5. Break down implementation | Add a task ID, title and description for each unit of work. Link a story to its task. Give each subtask its own ID and parent task ID. Add owner and state where known. | Split work when it can be assigned or checked independently. Preserve technical enablers even when they have no end-user screen. |
| 6. Verify and trace | Write test cases with ID, description, prerequisites, steps and expected outcome. Link requirements directly to cases. Append a run with build, environment, time, observed outcome, evidence and result after execution. | Review the matrix in both directions. Starting with a client need, locate its tests and outcomes. Starting with a failed test, locate all affected requirements and client needs. |

## Editing rules for the LLM

1. Read the handbook, current register and supplied source changes. Identify their versions. If a referenced attachment is unavailable, record the locator and the open question. Never reconstruct a client quote from a summary.
2. Match incoming content by client ID, source locator and meaning before allocating IDs. Keep existing IDs across renames, sorting and releases. Use the next unused number for each prefix. Compare with the latest repository revision before merging concurrent edits.
3. The Trace links table holds one directed relationship per row. Use the exact relationship names shown in the example. Both endpoints must exist and have the matching type. Use the Parent work ID column for the task/subtask relationship. Add one row per mapping when a record has multiple parents. Never infer a test-to-task assignment from a shared requirement.
4. Keep unconfirmed requirements in Draft or In review. Use Approved only with a recorded human decision or supplied approval reference in Decisions and questions. Record the affected ID, decision maker, what changed, and date or evidence. Mark withdrawn items Retired and retain their IDs and history. For cross-cutting technical work, document a justified missing story or task as an exception.
5. Use Pass, Fail or Blocked for a recorded execution. Keep each rerun as a new RUN ID. A blocked run states the obstacle. A failure records the observed discrepancy and any known defect reference. Leave evidence-dependent fields blank until supplied. Distinguish verified observations from planned tests.
6. When a source or acceptance criterion changes, follow the links downstream and identify affected stories, tasks, tests and prior runs. Record the change and any pending retest in Decisions and questions. Preserve old test definitions with Git history and identify the baseline used by each execution through its build or evidence. If the meaning of a test changes materially, assign a new test ID and document the replacement.
7. Use one record per line. Keep IDs as text, use ISO dates, and avoid literal vertical bars and embedded newlines in table cells. Use the HTML entity &#124; for a literal bar in Markdown and decode it during export. Reserve comma-separated IDs for the derived matrix display.

## Rebuild the matrix after every edit

Start at each BRD and follow every feature and requirement path. For each distinct BRD–feature–requirement path, create one row per directly linked test. Collect the linked story IDs, their task IDs, and those tasks’ subtasks as distinct sorted lists. The lists describe delivery work for the requirement. The test on that row verifies the requirement. Copy test descriptions and expected outcomes from Test cases.

Keep incomplete paths visible. Emit one row with empty downstream cells wherever a BRD lacks a feature, a feature lacks a requirement, or a requirement lacks a test. Show orphan records separately in Decisions and questions with their IDs and missing parent. List missing delivery work in Gap or follow-up. Preserve valid partial paths during early discovery.

For each test, filter runs to the exact build and environment in Project. Use the most recent matching execution time. If timestamps tie, flag the ambiguity for review. Show No test when a requirement has no case and Not run when a linked case has no matching execution. Preserve Fail and Blocked exactly. Never carry a pass into a newer build automatically. Check open change decisions for invalidated results and flag Retest needed if a run predates the applicable change.

**Worked review.** Filter the example matrix to REQ-001. It has two tests on build 12. TC-002 passed after a build 11 failure. TC-001 still needs a build 12 run. The requirement has partial verification in this scope. REQ-002 remains a draft with an open target and no test. Count unique requirement IDs for coverage reporting because several matrix rows may describe the same requirement.

## Excel export and review

Use one worksheet per level-two register heading, in source order. Preserve header names, column order, row order, blank cells, IDs and dates. Format text cells as literal text, freeze the header row, enable filters and wrap descriptions. Excel is a dated review snapshot. Apply accepted reviewer feedback to the Markdown records using their stable IDs and regenerate the matrix and workbook. The supplied workbook demonstrates the export of the included register.

**Reusable instruction to give an LLM**

> Read RTM_Handbook.md and RTM_Register.md. Apply the attached changes to the register using existing IDs and source locators. Retain unresolved gaps, approval history and earlier test runs. Rebuild the Traceability matrix using the current review scope. Report changed IDs, affected tests and unresolved decisions. If I request Excel, generate an .xlsx from the updated Markdown with one filtered worksheet per table and compare every exported header and data cell with the source. For an export-only request, leave the Markdown untouched.

Before handoff, check duplicate IDs, duplicate links, dangling endpoints, missing parents and untested requirements. Trace one representative path in each direction. Check that every matrix result agrees with its in-scope run and that a failed or unexecuted test is still visible where applicable. For export, compare sheet names, headers, record counts and cell values with the register.

## Research basis

NASA’s Software Engineering Handbook describes recording the source or parent of a requirement and maintaining bidirectional traceability. This template applies those ideas through stable IDs, source locators, explicit links and reverse lookup. The task hierarchy, Git workflow and scoped run history are design choices for this template. [NASA SWE-052, Bidirectional Traceability](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695427/SWE-052%2B-%2BBidirectional%2BTraceability)

NASA’s guidance on test traceability links software requirements to the procedures used to verify them. The register implements this as a direct requirement-to-case link, so coverage remains reviewable while implementation tasks change. [NASA SWE-072, Test Procedures and Software Requirements](https://swehb.nasa.gov/spaces/SWEHBVB/pages/32604549/SWE-072%2B-%2BBidirectional%2BTraceability%2BBetween%2BSoftware%2BTest%2BProcedures%2Band%2BSoftware%2BRequirements)
