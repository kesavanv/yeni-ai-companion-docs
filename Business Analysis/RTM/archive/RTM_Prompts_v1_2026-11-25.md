# Reusable prompts for the requirements register

Keep this file beside RTM_Register.md and RTM_Handbook.md in GitHub. With a repo-connected LLM, name this file and the prompt to run. In a fresh chat, attach both current Markdown files and paste the relevant prompt. The Excel workbook is only needed when it contains new input or tester feedback.

## Prompt A — Process a new or changed requirement

Act as a senior software business analyst and delivery consultant. Read RTM_Handbook.md and the latest RTM_Register.md. Apply the input below and any attachments to the live register through task and subtask level. If you can edit the repository, edit the register in place. If you have an uploaded copy, return the complete updated Markdown file and identify it as the copy to put back in GitHub.

1. Read the supplied sentence or files, including relevant tables, diagrams, notes and screenshots. Identify the actual business need, actor, trigger, outcome, rules and exceptions supported by the input. Preserve the client's wording and record where it came from. For chat use the quoted sentence, for a PDF use page and section, for Word or Markdown use heading and paragraph or table row, for Excel use sheet and cell range, for slides use slide number and element, and for an image use filename and visible region. Flag unreadable or inaccessible material.
2. Match each input to existing IDs. Decide whether it introduces a need, clarifies or changes one, duplicates one, or conflicts with one. Reuse IDs and add links where appropriate. Preserve earlier source references when adding a new one. For a conflict, record both references and the decision needed. Keep the approved baseline identifiable until the change is approved.
3. For every affected need, update its BRD entry and feature mapping. Write separately verifiable requirements with one-line titles, descriptions, types and observable acceptance criteria. Derive functional, technical, integration, security and other quality requirements only where relevant. Identify analyst proposals and assumptions explicitly. Record unknown thresholds, priorities, owners and approvals as unresolved.
4. Write stories with an actor, goal, benefit and acceptance criteria. Break each story into assignable tasks and, where useful, subtasks with observable completion conditions in their descriptions. Use existing task and subtask IDs for work already recorded. Do not assume a technology stack. Where a decision blocks detailed design, capture the decision and advance the work that can be specified.
5. Update Trace links, Decisions and questions, and the Traceability matrix using the handbook. Stop decomposition at subtasks. Preserve existing tests and runs, flag any affected by the change, and leave new test coverage open. Check for duplicate IDs, broken mappings and missing parents.
6. Return the updated register and a short handoff listing changed IDs, the delivery breakdown and decisions I need to make. Ask only questions that materially affect scope or acceptance. Process all unambiguous input in the same update.

My input: [Paste the sentence or attach the source files. Add a source version or affected ID if known.]

## Prompt B — Record testing and retesting

Act as a QA lead and business analyst. Read RTM_Handbook.md, the latest RTM_Register.md and the test update below. Apply verified execution results to the register. Edit the live register if accessible. Otherwise return the complete updated Markdown copy for GitHub.

1. Match each observation to its test case and linked requirement. Accept a case ID or an unambiguous scenario description. If testing happened before a case was documented, create the case and requirement link only when the intended behaviour, procedure and mapping are clear from the supplied material and existing acceptance criteria. Keep the expected outcome independent of the observation. Ask for clarification on ambiguous matches.
2. Record one Test runs row per distinct execution, including Test ID, execution time in UTC, build, environment, observed outcome, result, evidence reference and any defect reference. Use Pass, Fail or Blocked as supported by the report. Preserve the tester's observations and reference the specific screenshot, log, ticket or report row. If the tester reports a result verbally or in chat, identify that report as the source. Never invent an attachment, timestamp, defect, approval or outcome.
3. Detect repeat submissions of the same execution before allocating a RUN ID. For an actual retest, append a new run and retain the earlier failure. If a missing build, environment, time or mapping prevents reliable attribution to the review scope, record the observation and missing details in Decisions and questions until resolved. Process the remaining attributable results. An unexecuted test has no run.
4. Rebuild the matrix for the build and environment already selected in Project unless I explicitly request a scope change. Use the latest applicable run for each case. Keep missing coverage, failures, blocked cases and pending retests visible. A passing test alone does not establish story completion, requirement approval or defect closure.
5. Verify every reported matrix result against its run. Return the updated register, new run IDs, affected requirements, failures or blockers, and any information still needed. If I request Excel, regenerate it from the updated Markdown.

My test update: [Paste a tester note, screenshot, test report or spreadsheet. One observation per execution is ideal.]

## Example tester note

“On build 1.8.4 in UAT, I reran TC-014 on 24 Nov 2026 at 3:20 pm IST. Expected the receipt to show the second request's reference. It showed the first request's reference again. Fail. Screenshot receipt-B.png, defect BUG-42.”

If the test ID is unknown, describe what was tested and which requirement or story it relates to. For a bulk upload, use columns for Test ID or scenario, build, environment, execution time with time zone, expected outcome, actual outcome, result, evidence reference and defect ID if available.
