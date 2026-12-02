# Requirements and traceability register

Template v1.0. All records below are fictional training data. For a new project, clear every data row, retain the headings and column headers, then enter the project and review scope. See RTM_Handbook.md for update and export instructions.

## Project

| Project | Dataset | Template version | Baseline | Review scope |
| --- | --- | --- | --- | --- |
| Service portal training example | Fictional example | 1.0 | Demo B1 | Build 12 / QA |

## Business needs

| BRD ID | Client ID | One-liner | Description | Source file and version | Source locator | Source wording | State |
| --- | --- | --- | --- | --- | --- | --- | --- |
| BRD-001 | B7 | Track a submitted request | A customer needs confirmation that their request was recorded. | Fictional client brief v1 | p. 2, table 1, row B7 | Give the customer a reference number when a request is submitted. | Confirmed |

## Features

| Feature ID | One-liner | Description | Owner |
| --- | --- | --- | --- |
| FEAT-001 | Submission receipt | Provide confirmation at the end of request submission. | Portal lead |

## Requirements

| Requirement ID | Type | One-liner | Description | Acceptance criterion | Basis | Priority | Owner | State |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| REQ-001 | Functional | Display the saved reference | After a successful save, show the reference assigned to that request. | Displayed reference equals the stored reference for the submitted request. | Client-derived | Must | Portal lead | Approved |
| REQ-002 | Nonfunctional | Set a receipt response target | Define how quickly a customer should see the reference. | TBD – agree measurement boundaries, load and percentile target. | Analyst proposal | TBD | Product owner | Draft |

## Stories

| Story ID | Title | Description | Acceptance criteria | State |
| --- | --- | --- | --- | --- |
| US-001 | See my request reference | As a customer, I want to see my reference after submission so I can quote it when following up. | A saved request shows its reference. An unsuccessful save shows no success receipt. | In progress |

## Work items

| Work ID | Kind | Parent work ID | Title | Description | Owner | State |
| --- | --- | --- | --- | --- | --- | --- |
| TASK-001 | Task |  | Build the receipt | Implement the response and receipt screen. | Portal team | In progress |
| SUB-001 | Subtask | TASK-001 | Return the reference | Include the persisted reference in the success response. | API team | Done |
| SUB-002 | Subtask | TASK-001 | Render the receipt | Display the returned reference after success. | Web team | In progress |

## Test cases

| Test ID | Title | Description | Preconditions and data | Steps | Expected outcome |
| --- | --- | --- | --- | --- | --- |
| TC-001 | Successful submission | Check the receipt against the saved request. | QA user and valid request A | 1. Submit A. 2. Read the receipt. 3. Compare with saved A. | Receipt reference equals saved A reference. |
| TC-002 | Repeat with another request | Check that a second receipt uses its own reference. | Same QA session and two valid requests A and B | 1. Submit A. 2. Submit B. 3. Compare B receipt with saved B. | Second receipt displays B reference. |

## Trace links

| From ID | Relationship | To ID |
| --- | --- | --- |
| BRD-001 | groups_into | FEAT-001 |
| FEAT-001 | specifies | REQ-001 |
| FEAT-001 | specifies | REQ-002 |
| REQ-001 | delivered_by | US-001 |
| US-001 | implemented_by | TASK-001 |
| REQ-001 | verified_by | TC-001 |
| REQ-001 | verified_by | TC-002 |

## Test runs

| Run ID | Test ID | Executed at UTC | Build | Environment | Actual outcome | Result | Evidence ref | Defect ref |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RUN-001 | TC-001 | 2026-11-20T09:00Z | 11 | QA | Displayed A-101 matched saved A-101. | Pass | Demo log 1 |  |
| RUN-002 | TC-002 | 2026-11-20T09:10Z | 11 | QA | Second receipt showed A-101 in place of B-102. | Fail | Demo log 2 | Demo issue 8 |
| RUN-003 | TC-002 | 2026-11-21T10:00Z | 12 | QA | Second receipt showed saved B-202. | Pass | Demo log 3 | Demo issue 8 |

## Decisions and questions

| Item ID | Affected ID | Question or change | Owner | State | Decision or next action | Evidence or date |
| --- | --- | --- | --- | --- | --- | --- |
| Q-001 | REQ-002 | What receipt response target should apply? | Product owner | Open | Agree target and test conditions with client. |  |

## Traceability matrix

| BRD ID | Feature ID | Requirement ID | Requirement summary | Story IDs | Task IDs | Subtask IDs | Test ID | Test description | Expected outcome | In-scope run | Result in scope | Gap or follow-up |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| BRD-001 | FEAT-001 | REQ-001 | Display the saved reference | US-001 | TASK-001 | SUB-001, SUB-002 | TC-001 | Check the receipt against the saved request. | Receipt reference equals saved A reference. |  | Not run | Last pass was on build 11. Rerun for build 12. |
| BRD-001 | FEAT-001 | REQ-001 | Display the saved reference | US-001 | TASK-001 | SUB-001, SUB-002 | TC-002 | Check that a second receipt uses its own reference. | Second receipt displays B reference. | RUN-003 | Pass |  |
| BRD-001 | FEAT-001 | REQ-002 | Set a receipt response target |  |  |  |  |  |  |  | No test | Q-001 pending. No story or test yet. |
