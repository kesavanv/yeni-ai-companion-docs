# Reusable prompts for the requirements register

In Claude Code in this repository, use the skills; no prompt is needed. In any other chat tool, attach the current handbook and register with your input and paste a prompt.

## Document control

| Field | Value |
| --- | --- |
| Document | Reusable prompts for the requirements register |
| Document ID | YENI-BA-RTM-PRM |
| Version | v4 |
| Date | 2026-11-27 |
| Status | Draft for review |
| Prepared by | Claude Code |
| Requested by | Mayilz |
| Approved by | Pending |
| Previous version | archive/RTM_Prompts_v3_2026-11-26.md |

## Version history

| Version | Date | Prepared by | Summary of change |
| --- | --- | --- | --- |
| v1 | 2026-11-25 | ChatGPT, supplied by Mayilz | Prompt A (new or changed requirement) and Prompt B (testing). |
| v2 | 2026-11-25 | Claude Code | Added skills, repo sync and review prompts, attribution and versioning rules. |
| v3 | 2026-11-26 | Claude Code | Each file now keeps its own change history with the instruction behind it. |
| v4 | 2026-11-27 | Claude Code | Added the /ba-critique skill: critical analysis of a document against the BA folder. |

## Change history

Newest first. Earlier entries are kept.

| Version | Date | Area | Change | Instruction (who, when) |
| --- | --- | --- | --- | --- |
| v4 | 2026-11-27 | Summary | Added the /ba-critique skill: critical analysis of a document against the BA folder. | "Yes, add it" (adding ba-critique to the handbook; Mayilz, chat, 2026-11-27) |
| v3 | 2026-11-26 | Prompts | The version rule now asks for a kept change history with the instruction. | "those are the information to be tracked on the exact specific files which goes in for an update" and "Yes, apply it" (Mayilz, 2026-11-26) |
| v2 | 2026-11-25 | Skills | `/ba-intake`, `/ba-sync` and `/ba-test` replace pasting in Claude Code. | Not recorded |
| v2 | 2026-11-25 | Prompts | Added C (sync with the repository) and D (review the register). | Not recorded |
| v2 | 2026-11-25 | Every prompt | Requires a new version, provider name and a change summary. | Not recorded |

## In Claude Code

| You want to | Type |
| --- | --- |
| Add or change a requirement (sentence, image, PDF, Word, Excel, slides, Markdown) | `/ba-intake` then your sentence or the file path, and who gave it |
| Bring the BA documents up to date with the whole repository | `/ba-sync` |
| Record testing or retesting | `/ba-test` then your tester note, report or screenshot |
| Critique a document and show gaps, decisions and recommendations | `/ba-critique` then the document path and the decision it should inform |

## Common instruction (add to every prompt below)

> Follow the attached handbook. Make a new version of each document you change, with the version and date in the file name and inside the document, a version history row and new Change history rows by ID, newest first, quoting the instruction behind them; keep all earlier rows. Archive the old version unedited. Keep existing IDs. Record who provided each input. Do not invent facts, approvals, priorities, owners or test results. Keep unclear items with a recommended action for my confirmation, and ask me only what changes scope, acceptance or attribution. If you cannot edit the repository or run the script, return the complete updated Markdown and say which checks you could not run.

## Prompt A: new or changed requirement

> Act as a senior business analyst. Apply the input below and its attachments to the register down to task and subtask level. Preserve the original wording with its locator. Decide for each item whether it is new, a clarification, a change, a duplicate or a conflict. Update needs, features, requirements with observable acceptance criteria, stories, tasks, subtasks, links and open questions. Preserve tests and runs and flag the ones the change affects. Return changed IDs, the delivery breakdown and the decisions needed.
>
> Provided by: [name or role] on [date]
> My input: [sentence or files]

## Prompt B: testing and retesting

> Act as a QA lead and business analyst. Match each observation to its test case and requirement. Add one run per distinct execution with time in UTC, build, environment, observed outcome, result, evidence and defect reference. Never overwrite an earlier run. If build, environment, time or mapping is missing, record the observation as an open question. Keep the review scope unless I ask to change it. Return new run IDs, affected requirements, failures, blockers and missing information.
>
> My test update: [note, report, screenshot or spreadsheet]

Example: "On build 1.8.4 in UAT, I reran TC-014 on 24 Nov 2026 at 3:20 pm IST. Expected the second request's reference; it showed the first again. Fail. Screenshot receipt-B.png, defect BUG-42."

## Prompt C: sync with the repository

> Compare every source listed in the register, the living documents, the Business Analysis inputs, the plans, recent merged and open pull requests and the latest CI runs with the register. Report drift first. Then update statuses, requirements, work items and test runs from evidence only, and list anything built that has no requirement and any requirement marked built that has no test.

## Prompt D: review the register

> Review the register as a critical analyst. Find vague or untestable criteria, duplicates, conflicts, missing failure paths, missing non-functional needs, orphan or untraced items, stale statuses and unsupported claims. Do not edit. Give findings ordered by impact with a recommended action for each.
