# Yeni requirements and traceability register

The overall product backlog and product discovery record (Business Analyst and Product Owner work): what was asked, who asked, what is built and how it was verified. REQUIREMENTS.md is the build authority and is changed only when Mayilz or Kesavan instructs it. Read [Decisions and questions](#decisions-and-questions) first: those rows need a human answer. How to maintain this file: the current RTM_Handbook beside it.

## Document control

| Field | Value |
| --- | --- |
| Document | Yeni requirements and traceability register |
| Document ID | YENI-BA-RTM-REG |
| Version | v9 |
| Date | 2026-11-26 |
| Status | Draft for review |
| Prepared by | Claude Code |
| Requested by | Mayilz |
| Approved by | Pending |
| Previous version | archive/RTM_Register_v8_2026-11-26.md |

## Version history

| Version | Date | Prepared by | Summary of change | Baseline commit |
| --- | --- | --- | --- | --- |
| v1 | 2026-11-25 | ChatGPT, supplied by Mayilz | Template with fictional training data. |  |
| v2 | 2026-11-25 | Claude Code | First Yeni edition: consolidated Mayilz use cases with Kesavan's repo requirements. | 3b8bf75 |
| v3 | 2026-11-25 | Claude Code | Recorded the REQUIREMENTS.md rule, made the BA folder the product backlog and discovery record, and added PMO tracking. |  |
| v4 | 2026-11-25 | Claude Code | Added Claude finds and Reviewer decision columns with a duplicate and overlap analysis, and the rules for applying review decisions. |  |
| v5 | 2026-11-26 | Claude Code | Accountability partner removed from UC1 and placed mainly with UC3, on Mayilz's instruction. |  |
| v6 | 2026-11-26 | Claude Code | UC1 journey v2 without the accountability partner step E1. |  |
| v7 | 2026-11-26 | Claude Code | Each file now keeps its own change history with the instruction behind it. |  |
| v8 | 2026-11-26 | Claude Code | Synced with pull requests #55 to #64: new tests and runs on build 49e31c6, redesign task states and open points. | 49e31c6 |
| v9 | 2026-11-26 | Claude Code | Synced with #64 after getting the latest code, and recorded the answers to Q-025 to Q-027. | 898839d |

## Change history

Newest first. Earlier entries are kept.

| Version | Date | Area | Change | Instruction (who, when) |
| --- | --- | --- | --- | --- |
| v9 | 2026-11-26 | Changed | Q-025 and Q-027 closed; Q-026 decision recorded, still open; baseline 898839d; fingerprints for REQUIREMENTS.md and BUSINESS_RULES.md. | "Yes get the latest .. I agree with your recommendation.. I am not going to touch any files outside this BA folders thats the whole purpose of the BA skills." (Mayilz, 2026-11-26) |
| v9 | 2026-11-26 | Unchanged | No requirement, story, task, test or run changed. #64 added a change-log row and rule wording only; UC1 journey not affected. | "Yes get the latest .. I agree with your recommendation.. I am not going to touch any files outside this BA folders thats the whole purpose of the BA skills." (Mayilz, 2026-11-26) |
| v9 | 2026-11-26 | Summary | Synced with #64 after getting the latest code, and recorded the answers to Q-025 to Q-027. | "Yes get the latest .. I agree with your recommendation.. I am not going to touch any files outside this BA folders thats the whole purpose of the BA skills." (Mayilz, 2026-11-26) |
| v8 | 2026-11-26 | Added | SRC-022, SRC-023, TC-029, TC-030, links FR-02 to TC-029 and REQ-036 to TC-030, RUN-031 to RUN-060, Q-025, Q-026, Q-027. | "/ba-sync" (Mayilz, 2026-11-26) |
| v8 | 2026-11-26 | Changed | Review scope is build 49e31c6; TASK-024 description; SUB-139 and SUB-140 In progress; Q-018 closed; Q-013 next action; source fingerprints. | "/ba-sync" (Mayilz, 2026-11-26) |
| v8 | 2026-11-26 | Unchanged | No requirement added, removed, approved or changed in status: REQUIREMENTS.md gained change-log rows only. UC1 journey not affected. | "/ba-sync" (Mayilz, 2026-11-26) |
| v8 | 2026-11-26 | Summary | Synced with pull requests #55 to #64: new tests and runs on build 49e31c6, redesign task states and open points. | "/ba-sync" (Mayilz, 2026-11-26) |
| v7 | 2026-11-26 | Change history | Replaces 'What changed in this version'; v2 to v6 entries restored from the earlier versions. | "those are the information to be tracked on the exact specific files which goes in for an update" and "Yes, apply it" (Mayilz, 2026-11-26) |
| v7 | 2026-11-26 | Sources | SRC-021 removed with its file (a one-line instruction needs no file); the ID is retired and not reused. SRC-002 is now UC1 journey v3. | "those are the information to be tracked on the exact specific files which goes in for an update" and "Yes, apply it" (Mayilz, 2026-11-26) |
| v7 | 2026-11-26 | Business needs | BRD-026 now cites 'Mayilz, chat, 2026-11-26'. | "those are the information to be tracked on the exact specific files which goes in for an update" and "Yes, apply it" (Mayilz, 2026-11-26) |
| v7 | 2026-11-26 | Not synced | REQUIREMENTS.md, BUSINESS_RULES.md, REVIEWS.md and HANDOFF.md changed since v4 and are not reflected; run /ba-sync. | "those are the information to be tracked on the exact specific files which goes in for an update" and "Yes, apply it" (Mayilz, 2026-11-26) |
| v6 | 2026-11-26 | Changed | SRC-002 is now UC1 journey v2 (v1 in Business Analysis/archive); note on coverage row E1. | "when I use the BA skills all relavent files from the BA folders should be updated.. Swinlane is not an exception" (Mayilz, 2026-11-26) |
| v6 | 2026-11-26 | Not synced | REQUIREMENTS.md, BUSINESS_RULES.md, REVIEWS.md and HANDOFF.md changed since v4 and are not reflected; run /ba-sync. | "when I use the BA skills all relavent files from the BA folders should be updated.. Swinlane is not an exception" (Mayilz, 2026-11-26) |
| v5 | 2026-11-26 | Added | SRC-021, BRD-026, Q-024 (closed), use-case step U3-5, link BRD-026 to FEAT-017. | "Accountability partner role in UC1 is not required. Mainly it will be used for UC3 use case. Please update" (Mayilz, 2026-11-26) |
| v5 | 2026-11-26 | Changed | REQ-016 basis, recommended action and finding; coverage rows E1 and R-3; BRD-006 finding; Q-010 next action. | "Accountability partner role in UC1 is not required. Mainly it will be used for UC3 use case. Please update" (Mayilz, 2026-11-26) |
| v5 | 2026-11-26 | Unchanged | No requirement approved, retired or reworded. REQ-032 and REQ-033 still precede the UC1 author views. UC1 journey v1 not edited. | "Accountability partner role in UC1 is not required. Mainly it will be used for UC3 use case. Please update" (Mayilz, 2026-11-26) |
| v5 | 2026-11-26 | Not synced | REQUIREMENTS.md, BUSINESS_RULES.md, REVIEWS.md and HANDOFF.md changed since v4 and are not reflected; run /ba-sync. | "Accountability partner role in UC1 is not required. Mainly it will be used for UC3 use case. Please update" (Mayilz, 2026-11-26) |
| v4 | 2026-11-25 | Review columns | Added Claude finds and Reviewer decision to Business needs, Features, Requirements, Stories, Work items and Test cases. | Not recorded |
| v4 | 2026-11-25 | Findings | Duplicate suggested: BRD-015 (of BRD-007) and SUB-142 (of SUB-076). Possible duplicate: REQ-032 (of NFR-01, Q-011). Rewording is proposed in the cell, not applied. | Not recorded |
| v4 | 2026-11-25 | Unchanged | No row added, removed, reworded, relinked or approved. All Reviewer decision cells are empty. | Not recorded |
| v3 | 2026-11-25 | Decision | Q-001 closed: REQUIREMENTS.md stays the build authority and untouched until Mayilz or Kesavan instructs. | Not recorded |
| v3 | 2026-11-25 | Purpose | The register is the overall product backlog and product discovery record. | Not recorded |
| v3 | 2026-11-25 | PMO | Added the PMO tracking section and six PMO sources. | Not recorded |
| v3 | 2026-11-25 | Recommendations | Reworded Q-011, Q-012, Q-017, Q-019 and REQ-035, REQ-036, REQ-041. | Not recorded |
| v3 | 2026-11-25 | Unchanged | No requirement added, removed or approved; no new test run. | Not recorded |
| v2 | 2026-11-25 | Content | Fictional rows removed; Yeni content added. | Not recorded |
| v2 | 2026-11-25 | Business needs | 25 needs: 11 from Mayilz, 14 from Kesavan. | Not recorded |
| v2 | 2026-11-25 | Requirements | 127 requirements: 86 existing IDs from REQUIREMENTS.md kept unchanged, 41 new REQ rows (28 from Mayilz, 7 from Kesavan-side documents, 6 analyst proposals). | Not recorded |
| v2 | 2026-11-25 | Delivery | 28 stories, 26 tasks, 146 subtasks. | Not recorded |
| v2 | 2026-11-25 | Verification | 28 test cases and 30 runs taken from GitHub Actions evidence. | Not recorded |
| v2 | 2026-11-25 | Structure | Added document control, sources, provider names, delivery status, use-case coverage and coverage summary. | Not recorded |
| v2 | 2026-11-25 | Open | 23 questions for human confirmation. Nothing is marked Approved. | Not recorded |

## Project

| Project | Dataset | Template version | Baseline | Review scope |
| --- | --- | --- | --- | --- |
| Yeni AI habit companion | Live repository content | v2 | 898839d (branch mayilz/workspace; code equals origin/main 49e31c6) | Build 49e31c6 / GitHub Actions CI |

## Sources

| Source ID | File | Provided by | Role in register | Fingerprint |
| --- | --- | --- | --- | --- |
| SRC-001 | Docs/Business Analysis/Yeni_SuperApp_3 Business requirement - use case Discussion_2026-11-25.md | Mayilz | Original wording of UC1, UC2, UC3, roles and engines | e1fce44f7f23 |
| SRC-002 | Docs/Business Analysis/UC1 Book routine journey_v3_2026-11-26.md | Mayilz | UC1 journey, owner decisions and status tags | 9c013e25ea51 |
| SRC-003 | Docs/living/REQUIREMENTS.md | Kesavan | Build authority for FR, SAF, PRV, NFR, API and OD | 1e674be3eae8 |
| SRC-004 | Docs/living/BUSINESS_RULES.md | Kesavan | Thresholds and states behind acceptance criteria | a53b311be1aa |
| SRC-005 | Docs/System Architecture.md | Kesavan | Capability and quality needs | 5aef140ed61f |
| SRC-006 | Docs/Build Architecture & Incremental Plan.md | Kesavan | Slices | a382aaffb6d0 |
| SRC-007 | Docs/AI Expertise Coach PRD.md | Kesavan | Long-term vision | d948e5d53a3a |
| SRC-008 | Docs/Book Pilot Restructure Proposal.md | Kesavan | Book pilot order and slice 9 and 10 steps | 9c41189b5b01 |
| SRC-009 | Docs/design/claude-design-prompt.md | Kesavan | App design needs | 9544fa9f932c |
| SRC-010 | Docs/superpowers/specs/2026-11-18-pre-pilot-app-design.md | Kesavan | Dev pre-pilot app | dea7d68b3b5a |
| SRC-011 | Docs/M_Architecture/1 Overview_v3_2026-11-25.md | Mayilz | Proposed to-be platform; analyst proposals | 48ba92f1cb41 |
| SRC-012 | Docs/PMO/meetings/2026/11/2026-11-24-adhoc-functional-modules-alignment.md | Mayilz | Pending module decision | 4690f26d2145 |
| SRC-013 | Docs/living/REVIEWS.md | Kesavan | Human review status | ee2f7e730b71 |
| SRC-014 | HANDOFF.md | Kesavan | Development status | 6ee9750ae7c7 |
| SRC-015 | Docs/PMO/registers/ACTIONS.md | Mayilz | PMO actions | 5bd5368c55a3 |
| SRC-016 | Docs/PMO/registers/DECISIONS.md | Mayilz | PMO decisions | dca1d2ac80f8 |
| SRC-017 | Docs/PMO/registers/RISKS.md | Mayilz | PMO risks | 3402257e169c |
| SRC-018 | Docs/PMO/registers/DEPENDENCIES.md | Mayilz | PMO dependencies | 48bc96abda18 |
| SRC-019 | Docs/PMO/registers/STAKEHOLDERS.md | Mayilz | PMO stakeholders | 14fb4bdf5da1 |
| SRC-020 | Docs/PMO/roadmap/SLICES.md | Mayilz | Slice status and pilot gates | e01e43631e7d |
| SRC-022 | Docs/superpowers/specs/2026-11-24-coach-v4-design.md | Kesavan | Coach v4 design | e14b45e0e605 |
| SRC-023 | Docs/superpowers/specs/2026-11-25-coach-v6-design.md | Kesavan | Coach v6 design | 1ce745a92b10 |

## Decisions and questions

| Item ID | Affected ID | Question or change | Owner | State | Decision or next action | Evidence or date |
| --- | --- | --- | --- | --- | --- | --- |
| Q-001 | BRD-001 | Two requirement sources now exist: REQUIREMENTS.md (Kesavan) and your use cases. Which governs what gets built? | Mayilz | Closed | REQUIREMENTS.md stays the build authority and is not edited. The BA folder is the product backlog and discovery record, kept up to date from Docs/PMO and other repo files. REQUIREMENTS.md is updated only after approvals, when Mayilz or Kesavan instructs it. | Mayilz, chat, 2026-11-25 |
| Q-002 | BRD-002, BRD-003, BRD-004, BRD-005 | Are UC1 author features, UC2 and UC3 part of the book pilot or later stages? | Mayilz | Open | Keep the book pilot scope. Then UC1 complete, UC2, UC3, as in Overview v3. | Raised 2026-11-25 |
| Q-003 | REQ-001, REQ-002 | You expect several tracks; the repo allows one active goal (BR-GH-01). | Mayilz | Open | Design tracks now; do not change the pilot limit. | Raised 2026-11-25 |
| Q-004 | REQ-004 | Turn 1 asks for user upload or online fetch; your later answer skips it for now. | Mayilz | Open | Keep Deferred. | Raised 2026-11-25 |
| Q-005 | REQ-020, REQ-021, REQ-022 | Turn 1 mentions a doctor slot and revenue to the user; your later answer says the author consults. Does the revenue go to the author? | Mayilz | Open | Treat as author revenue; confirm wording. | Raised 2026-11-25 |
| Q-006 | REQ-010 | 16 types (your illustration) or Big Five (current design)? | Mayilz | Open | Big Five as a hint; you recorded this in the UC1 decisions. | Raised 2026-11-25 |
| Q-007 | REQ-006, REQ-027 | Memory never stores diagnoses, medication or pregnancy, yet profiling and recovery may need them. | Mayilz | Open | Keep the rule for wellness; hold clinical data in a separate consented store. | Raised 2026-11-25 |
| Q-008 | REQ-023 | Future clinical content conflicts with the excluded-topic filter (SAF-17). | Mayilz | Open | Leave SAF-17 as is until a reviewer, legal advice and new consent terms exist. | Raised 2026-11-25 |
| Q-009 | REQ-027, REQ-028, REQ-029, REQ-030, REQ-031 | UC3 conflicts with 'no clinical use'. Is it the same product as the hospital work in Docs/M_PROJECT_CONTEXT (OQ-16), and should that folder become a source? | Mayilz | Open | Treat as a separate clinical track; decide OQ-16 before importing the 37 pitch-thesis requirements. | Raised 2026-11-25 |
| Q-010 | REQ-016 | An accountability partner conflicts with 'social features' being out of MVP scope. | Mayilz | Open | Placed mainly with UC3, not UC1 (Q-024). Still open: record the 'social features' exception when UC3 is accepted. | Raised 2026-11-25 |
| Q-011 | NFR-01, REQ-032 | NFR-01 says tenant_id and user_id are enforced by row-level security; Overview v3 found policies separate tenants only. | Mayilz | Open | Hold as a backlog finding. After a decision and an instruction, correct the NFR-01 wording or plan per-user policies. | Raised 2026-11-25 |
| Q-012 | PRV-07 | REQUIREMENTS.md shows PRV-07 as Proposed while BR-PRV-04 is Implemented. | Mayilz | Open | Confirm the status. REQUIREMENTS.md stays unchanged until instructed. | Raised 2026-11-25 |
| Q-013 | SAF-04, SAF-14 | Docs/PMO/roadmap/SLICES.md shows these gates as unknown; the 2026-11-23 weekly run passed both on 9139af4. Safety code may have changed since. | Mayilz | Open | Update the PMO row with the run link and re-run on the current main. Latest: 135 of 135 crisis cases and no leaks on PR #63 head 07aec42 (run 45774832450, 2026-11-26); not a run on main. | Raised 2026-11-25 |
| Q-014 | BRD-024 | PRD section 17.2 lists the never-remember gate twice (items 3 and 5). | Mayilz | Open | Remove the duplicate in the next PRD revision. | Raised 2026-11-25 |
| Q-015 | BRD-024 | The 2026-11-24 meeting on the eight PRD modules has no recorded verdict. | Mayilz | Open | Run /pmo-process on the note and record the decision. | Raised 2026-11-25 |
| Q-016 | BRD-002, BRD-005 | Priorities and owners of REQ requirements are TBD. | Mayilz | Open | Set Must, Should, Could or Won't for each before planning. | Raised 2026-11-25 |
| Q-017 | REQ-035, REQ-036, REQ-037 | Design brief requirements are not in REQUIREMENTS.md. | Mayilz | Open | Keep them in this backlog; add to REQUIREMENTS.md only on instruction. | Raised 2026-11-25 |
| Q-018 | REQ-038, FR-01 | HANDOFF.md predates PRs #49 to #54; PR #55 (coach.v4) is open and not in this version. | Mayilz | Closed | Synced in v8, including #55. Mayilz ran /ba-sync. | Mayilz, chat, 2026-11-26 |
| Q-019 | REQ-041 | Analytics is in MVP scope but has no requirement. | Mayilz | Open | Keep REQ-041 in this backlog; add to REQUIREMENTS.md only on instruction. | Raised 2026-11-25 |
| Q-020 | BRD-012 | Nothing is marked Approved. Baselined means recorded in the repo, not signed off by you. | Mayilz | Open | Review the Baselined rows and tell me which you approve. | Raised 2026-11-25 |
| Q-021 | BRD-001 | Provider attribution: Business Analysis = Mayilz; living docs, PRD and design brief = Kesavan (git author). | Mayilz | Open | Confirm, or name any row to re-attribute. | Raised 2026-11-25 |
| Q-022 | FR-19, SAF-13 | Part of FR-19 is open and SAF-13 has no test. | Mayilz | Open | Plan both before the pilot. | Raised 2026-11-25 |
| Q-023 | REQ-029, REQ-030 | Hospital revenue and patient benefit can pull apart; success is goal progress. | Mayilz | Open | Agree an offer policy before any hospital design. | Raised 2026-11-25 |
| Q-024 | BRD-026, REQ-016 | Does UC1 need an accountability partner? | Mayilz | Closed | No. Not required in UC1; mainly used for UC3. This does not approve REQ-016. | Mayilz, chat, 2026-11-26 |
| Q-025 | FR-02, FR-19 | Work built without a requirement ID: coach detail asks, today's context, rest-day guards, duplicate-habit refusal, not-saved line and US processing (BR-CH-03, BR-CH-14 to BR-CH-17, BR-AUT-08, BR-AUT-09, BR-PRO-11). | Mayilz | Closed | Keep this work traced through BUSINESS_RULES.md; add no REQ rows. | Mayilz, chat, 2026-11-26 |
| Q-026 | REQ-038 | HANDOFF.md is dated 2026-11-25 and still names coach v6 as next, although #61 to #64 are merged. | Mayilz | Open | Agreed: ask Kesavan to refresh HANDOFF.md. Not yet asked or done; BA work does not edit it. | Mayilz, chat, 2026-11-26 |
| Q-027 | REQ-038 | Branch mayilz/workspace does not have #64, so local copies of BUSINESS_RULES.md and REQUIREMENTS.md are one change behind origin/main. | Mayilz | Closed | Done: origin/main with #64 merged into mayilz/workspace (898839d) and the register synced. | Mayilz, chat, 2026-11-26 |

## PMO tracking

| PMO ID | Register | Summary | PMO status | Affects |
| --- | --- | --- | --- | --- |
| ACT-001 | Action | Obtain written permission for *The 100 Year Blueprint* and agree what text the app may show (OD-17) | waiting | REQ-003, FR-24, FR-34 |
| ACT-002 | Action | Find and engage a mental-health clinician to review crisis and safety wording (OD-4, REV-04 to REV-10 and others) | open | SAF-01, SAF-02, SAF-04 |
| ACT-003 | Action | Decide who reviews extracted book knowledge (medical reviewer) (OD-17) | open | FR-25, FR-30 |
| ACT-004 | Action | Run the half-day host test for Fly.io Mumbai + Supabase Mumbai (OD-2); fall back to AWS Mumbai if it fails | open | NFR-12, PRV-09 |
| ACT-005 | Action | Confirm the pilot age range (22 to 45) with the wellness partner (OD-13) | open | BRD-021 |
| ACT-006 | Action | Have legal review the consent notice and the SB 243 crisis protocol (REV-20, REV-22) | open | PRV-12 |
| DEC-001 | Decision | Run PMO as Markdown in `PMO/`; the LLM drafts, the owner approves register changes. | accepted | — |
| DEC-002 | Decision | Pilot host is Fly.io Mumbai (api, worker) with Supabase Mumbai (Postgres, pgvector); AWS Mumbai is the fallback. Subject to the half-day host test. | accepted | PRV-09 |
| DEC-003 | Decision | LLM requests go to the Anthropic API with `inference_geo` `us`; the consent notice says so. Stored data stays in Mumbai. Revisit when Haiku 5.5 has an India profile, or before 13 May 2027. | accepted | PRV-10 |
| DEC-004 | Decision | Pilot users sign in with a partner-sent one-time invite code exchanged for device-bound tokens. Tenant API keys stay in slice 8. | accepted | API-08 |
| DEC-005 | Decision | The pilot is the book pilot: 10 to 20 working adults through one wellness partner; domains follow *The 100 Year Blueprint*. Slices 9 and 10 added; order 9, host test, 7, 10, gate review, pilot; slice 8 after. | accepted | BRD-021, BRD-022 |
| DEC-006 | Decision | The pilot is English only; the untested Hinglish crisis gap is an accepted risk. | accepted | SAF-01 |
| DEC-007 | Decision | Offline knowledge extraction may use a stronger model than Haiku; every real-user call stays on `claude-haiku-5-5`. | accepted | FR-24 |
| DEC-008 | Decision | A dev pre-pilot (5 named developers, Android, chat only, synthetic personas, dev tenant over Tailscale, about two weeks) comes before the pilot. | accepted | REQ-038 |
| RSK-001 | Risk | No mental-health clinician has reviewed the crisis and safety wording or red-team sets, and this blocks real users. | open | SAF-04 |
| RSK-002 | Risk | Written permission for the book is not obtained, so book-based knowledge cannot reach pilot users. | open | FR-24, REQ-003 |
| RSK-003 | Risk | The host test fails (erase role, pgvector, proxy timeout), delaying slice 7. | open | FR-20, PRV-09 |
| RSK-004 | Risk | A Hinglish or other-language crisis message is missed by English-only screening. | accepted | SAF-01 |
| RSK-005 | Risk | LLM processing outside India conflicts with DPDP expectations or partner concerns. | mitigating | PRV-09, PRV-12 |
| RSK-006 | Risk | Solo delivery: one person holds all project, build and review knowledge. | open | — |
| DEP-001 | Dependency | Written permission and agreed use of text (OD-17) | not started | FR-24, FR-34 |
| DEP-002 | Dependency | Review of crisis, abuse and safety wording and red-team sets (REV-04 to REV-18, REV-30 to REV-34) | not started | SAF-01, SAF-02 |
| DEP-003 | Dependency | Review of extracted book knowledge and activities | not started | FR-25, FR-30 |
| DEP-004 | Dependency | Pilot cohort, age range confirmation, sending invite codes (OD-9, OD-13) | not started | API-08, FR-20 |
| DEP-005 | Dependency | Review of the consent notice and the SB 243 crisis protocol (REV-20, REV-22) | not started | PRV-12 |
| DEP-006 | Dependency | Approval of nutrition-as-habits wording (food wording only) | not started | FR-24, FR-30 |
| Slice 0 | Roadmap | Walking skeleton | done | TASK-001 |
| Slice 1 | Roadmap | Goals and habits, no AI | done | TASK-002 |
| Slice 2 | Roadmap | Chat turn | done | TASK-003 |
| Slice 3 | Roadmap | Safety in and out | done | TASK-004 |
| Slice 4 | Roadmap | Consent and data rights | done | TASK-005 |
| Slice 5 | Roadmap | Nudge engine, rules only | done | TASK-006 |
| Slice 6 | Roadmap | Memory | done | TASK-007 |
| Slice 7 | Roadmap | First channel and pilot ops | not started | TASK-010 |
| Slice 8 | Roadmap | Multi-tenant productisation | after the pilot | TASK-012 |
| Slice 9 | Roadmap | Knowledge Intelligence | not started (next) | TASK-009 |
| Slice 10 | Roadmap | Structured practice | not started | TASK-011 |

## Business needs

| BRD ID | Client ID | One-liner | Description | Provided by | Provided on | Source file and version | Source locator | Source wording | State | Claude finds | Reviewer decision |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| BRD-001 | SUPER | One app, several use cases and tracks | An end user keeps several habits or routines as separate tracks, each with its own progress. | Mayilz | 2026-11-25 | Docs/Business Analysis/Yeni_SuperApp_3 Business requirement - use case Discussion_2026-11-25.md | Turn 1, point A | This app can work understand multiple use case .. So the app will be for the end user and the end user can have multiple habit/routine maintained as multiple tracks and their progress will be tracked seperately.. | In review | UNIQUE: No other need asks for several tracks. Only one goal is allowed today (Q-003). Suggest: Approve. IF PARKED OR DROPPED: moves with it: FEAT-013. Shared, stays unless the other needs get the same decision: nothing. |  |
| BRD-002 | UC1-user | Follow a routine from one book | A reader signs up, shares their routine, gets routines from the book, is nudged, assessed and adapted. | Mayilz | 2026-11-25 | Docs/Business Analysis/Yeni_SuperApp_3 Business requirement - use case Discussion_2026-11-25.md | Turn 1, UC1 | UC1 - App user is wants to have a routine completed or followed as a habit from the book called 100 year blueprint.. So the user signup for the app and give some basic information and their current routine so that App can work personlized for them.. then uploads that book in a digital format/pdf/image etc.. or the user can request the app to get the book from online and then app will extract the information from that book and create as routine/habit as recommended in that book .. based on the routine the app will nudge and try to make the user to follow up and assess it whether they follow or not and then record it and then basically adapt that habit... | In review | PARENT USE CASE: Your end-to-end book journey. BRD-012 (Kesavan: Converse), BRD-013 (Kesavan: Guide a goal into small habits), BRD-014 (Kesavan: Remind and motivate), BRD-021 (Kesavan: Coach from one reviewed book) and BRD-022 (Kesavan: Close the practice loop) each describe one part of it; none repeats all of it. Suggest: Approve and treat it as the main line for UC1. IF PARKED OR DROPPED: moves with it: nothing. Shared, stays unless the other needs get the same decision: FEAT-001 (also under BRD-012), FEAT-002 (also under BRD-013), FEAT-003 (also under BRD-010, BRD-014), FEAT-010 (also under BRD-021), FEAT-011 (also under BRD-010, BRD-022). |  |
| BRD-003 | UC1-author | Book author as business partner (B2B2C) | The author sees reader follow-through, supports questions and gets consultation bookings and revenue. | Mayilz | 2026-11-25 | Docs/Business Analysis/Yeni_SuperApp_3 Business requirement - use case Discussion_2026-11-25.md | Turn 1, UC1 | if the book author is tiedup with the app they can have the view of how many users are using this app to effectively follow his routine recommendation and if there is consultation required then then via the app they get the slot booked with the doctor .. so further any questions on the routine the book auther can support via the app too .. so as an author get the conversation of readers to consulting patients bring in revenue to the user .. this use case is a single book B2B2C use case .. | In review | UNIQUE: No Kesavan line covers an author as a business partner. Timing is open (Q-002). Suggest: Discuss (which phase). IF PARKED OR DROPPED: moves with it: FEAT-016. Shared, stays unless the other needs get the same decision: nothing. |  |
| BRD-004 | UC2 | Build a skill in a set time | The app researches several books, creates a custom routine and coaches the user, for example public speaking in 45 days. | Mayilz | 2026-11-25 | Docs/Business Analysis/Yeni_SuperApp_3 Business requirement - use case Discussion_2026-11-25.md | Turn 1, UC2 | 2) user wants to become a public speaking in a 45 days .. then the app will research multiple books related to it and then create a custom routine and help the user to adapt and follow here AI will be the coach to support if there are any questions and no revenue model for all the books author as the routine or habit is fully generated by our app itself this is a generic habit building use case like I want to become a guitar player in 6 months, I want to become a CEO from Delivery manager so I need to build those habits etc | In review | PARTIAL OVERLAP: BRD-024 (Kesavan: Develop real expertise over time) also develops a skill over time. Yours is a time-boxed use case; that one is the long-term platform vision. Suggest: Approve with rewording to "For a stated skill goal, the app researches several sources, builds a time-boxed routine and coaches the user, for example public speaking in 45 days". IF PARKED OR DROPPED: moves with it: nothing. Shared, stays unless the other needs get the same decision: FEAT-018 (also under BRD-024), FEAT-020 (also under BRD-024). |  |
| BRD-005 | UC3 | Hospital discharge follow-through | A discharged patient follows the discharge summary; the hospital sees usage and follow-up opportunities. | Mayilz | 2026-11-25 | Docs/Business Analysis/Yeni_SuperApp_3 Business requirement - use case Discussion_2026-11-25.md | Turn 1, UC3 | 3) this use case mostly like the first one .. Like a patient who is discharging from a hospital after a surgery wants to follow all the procedures as per the discharge summary to make the post operation recovery plan very effective .. here the hospitals will play b2b role of aiming on conversation revenue .. for example many patients missing followups like consultation followup/scanning followup/physico followup/ pharmacy medicine purchase etc .. those are revenue streams to the hospital .. so once the app makes the user dicipline to follow the discharge summary or prescription then these will be benefit to hospital .. Also incase of IVF those patients should get converted into Inpatient for deliver which is also a revenue to the hospitall so the hospital will get a view of how many people are using this app effectivie and they will have oppurtunity to generate their revuene during recovery stage of that patient .. | In review | UNIQUE, CONFLICT: No other line covers hospital recovery. It conflicts with the "no clinical use" position (Q-009). Suggest: Discuss (likely a later phase). IF PARKED OR DROPPED: moves with it: FEAT-019. Shared, stays unless the other needs get the same decision: nothing. |  |
| BRD-006 | ROLES | Three roles | End user, optional coach or expert who owns the routine, and an accountability partner. | Mayilz | 2026-11-25 | Docs/Business Analysis/Yeni_SuperApp_3 Business requirement - use case Discussion_2026-11-25.md | Turn 1, Roles | Roles:we will have a minimum of 3 roles here .. 1) end user 2) optional coach/expert who is the owner of the habit/routine 3)accountability partner along with the end user. | In review | CHANGED BY BRD-026 (2026-11-26): the accountability partner is not required in UC1 and is mainly for UC3. PARTIAL OVERLAP: Your coach or expert role is the same actor as the author in BRD-003 (Mayilz: Book author as business partner (B2B2C)). This line says who the roles are; BRD-003 says what the author gets. Suggest: Approve with rewording to "The app has three roles: end user, an optional coach or expert who owns a routine (see BRD-003 for the author), and an accountability partner". IF PARKED OR DROPPED: moves with it: FEAT-017. Shared, stays unless the other needs get the same decision: nothing. |  |
| BRD-007 | ENG-PROFILE | Personalisation engine with profile score | The system learns the user from many inputs and shows how complete the profile is. | Mayilz | 2026-11-25 | Docs/Business Analysis/Yeni_SuperApp_3 Business requirement - use case Discussion_2026-11-25.md | Turn 1, Core modules | There will be a user profiling or user memory engine in which the system will try to get to know about the user of this app .. Like Naukri providing job recommendations they will show how much of my profile is completed so that the search is personilized to my profiling score if its 100% done then the user expects the atmost efficieny of the system to working personlized for the user .. This engine can be designed with multiple strategies from different physcological trails/evidences/books .. like one of book told me that overall human characterisctics can be classified into rougly 16 group and each group is expected to behave in such a way which is documented by several scientist so this could one way to have that engine algorithm ready so the more the user completes the profile/sharing their daily routines/constraints/their character/their likes and dislikes/project memory from their existing LLM whcih they might be using for a long time/asking physcological questions to the user in a more engaging manner to know better about the user and this user is understanding and classified by this engine we can call this as a personalization engine to provide a personalized support. | In review | CONTAINS ANOTHER LINE: Covers all of BRD-015 (Kesavan: Learn the user) and adds the profile completeness score. Suggest: Approve (keep this one). IF PARKED OR DROPPED: moves with it: FEAT-014. Shared, stays unless the other needs get the same decision: FEAT-004 (also under BRD-015). |  |
| BRD-008 | ENG-STRATEGY | Habit strategy engine | A library of tested habit-formation strategies, matched to the user's character. | Mayilz | 2026-11-25 | Docs/Business Analysis/Yeni_SuperApp_3 Business requirement - use case Discussion_2026-11-25.md | Turn 1, Core modules | There will be another engine which will have several strategies basd on habit formation like frameworks tested and validated with several people from the world helping a human to effectively form a habit .. now this particular engine is a habit strategy engine which will have lot of strategies or models or framework researched and kept .. now the system ever time gets a better understanding of this user it will map to the habit engine to find the best strategic which could work for this character of the person to build a habit and making sure to follow it effectively .. | In review | PARTIAL OVERLAP: BRD-013 (Kesavan: Guide a goal into small habits) uses one method (Tiny Habits). Yours asks for a library of strategies to choose from, which no other need does. Suggest: Approve. IF PARKED OR DROPPED: moves with it: nothing. Shared, stays unless the other needs get the same decision: FEAT-015 (also under BRD-009, BRD-024). |  |
| BRD-009 | ENG-PLAN | Plan of action and routine mapping engines | One engine creates the plan; another maps it to the routine from the book, the user or the hospital. | Mayilz | 2026-11-25 | Docs/Business Analysis/Yeni_SuperApp_3 Business requirement - use case Discussion_2026-11-25.md | Turn 1, Core modules | they will be other engines in the architecture like based on this habit strategy engine and the personalization engine mapping one more engine will create a plan of action to execute .. and another engine will have this plan of action to be mapped to the routine from the book/from the user/from the hospital etcc .. | In review | PARTIAL OVERLAP: Plan creation touches BRD-013 (Kesavan: Guide a goal into small habits); mapping a book into the plan touches BRD-021 (Kesavan: Coach from one reviewed book). Yours also covers user and hospital sources. Suggest: Approve with rewording to "Engines build a plan from the chosen strategy and profile, and map into it approved routines from a book, the user or a hospital". IF PARKED OR DROPPED: moves with it: nothing. Shared, stays unless the other needs get the same decision: FEAT-015 (also under BRD-008, BRD-024). |  |
| BRD-010 | ENG-EXECUTE | Nudge, assess and adapt engines | Engines nudge the user, execute the plan, assess, give feedback and adapt. | Mayilz | 2026-11-25 | Docs/Business Analysis/Yeni_SuperApp_3 Business requirement - use case Discussion_2026-11-25.md | Turn 1, Core modules | another engine to closely work with the user to nudge/execute this plan effectively and there will be other engine to assess and to provide feedbacks and adapt | In review | PARTIAL OVERLAP: Its nudge part repeats BRD-014 (Kesavan: Remind and motivate); its adapt part repeats BRD-020 (Kesavan: Self-improve within limits). Assessing the user is not stated in either. Suggest: Approve with rewording to "The app runs the plan with the user: nudges (see BRD-014), assesses progress, gives feedback and adapts within limits (see BRD-020)". IF PARKED OR DROPPED: moves with it: nothing. Shared, stays unless the other needs get the same decision: FEAT-003 (also under BRD-002, BRD-014), FEAT-011 (also under BRD-002, BRD-022), FEAT-009 (also under BRD-020). |  |
| BRD-011 | ENG-TRUST | Consent, security and privacy | Consent, security and privacy engines are part of the architecture. | Mayilz | 2026-11-25 | Docs/Business Analysis/Yeni_SuperApp_3 Business requirement - use case Discussion_2026-11-25.md | Turn 1, Core modules | consent, security, privacy , etc .... | In review | LARGE OVERLAP: Privacy repeats BRD-017 (Kesavan: Privacy by design); consent and security are only here. It is also linked to FEAT-005 Safety and wellbeing, but your words do not mention safety, which BRD-016 (Kesavan: Safety first) covers. Suggest: Approve with rewording to "Every journey has consent and security controls; privacy handling is as in BRD-017", and remove the link to FEAT-005. IF PARKED OR DROPPED: moves with it: nothing. Shared, stays unless the other needs get the same decision: FEAT-006 (also under BRD-017), FEAT-005 (also under BRD-016). |  |
| BRD-012 | SA-Converse | Converse | Natural, supportive conversation about goals and obstacles. | Kesavan | By 2026-11-24 | Docs/System Architecture.md | Section 2, table row Converse | Hold a natural, supportive conversation about goals and obstacles | Baselined | PARTIAL OVERLAP: Conversation supports BRD-002 (Mayilz: Follow a routine from one book), but your lines do not state it as a need of its own. Suggest: Approve. IF PARKED OR DROPPED: moves with it: nothing. Shared, stays unless the other needs get the same decision: FEAT-001 (also under BRD-002). |  |
| BRD-013 | SA-Guide | Guide a goal into small habits | Turn a goal into a small habit, cue, minimum version and recovery rule. | Kesavan | By 2026-11-24 | Docs/System Architecture.md | Section 2, table row Guide | Turn a goal into a small habit, a cue, a minimum version and an if-then recovery rule | Baselined | PARTIAL OVERLAP: Turning a goal into a habit plan is close to BRD-009 (Mayilz: Plan of action and routine mapping engines); the Tiny Habits form is only here. Suggest: Approve. IF PARKED OR DROPPED: moves with it: nothing. Shared, stays unless the other needs get the same decision: FEAT-002 (also under BRD-002). |  |
| BRD-014 | SA-Remind | Remind and motivate | Timely prompts tied to routines; slips handled without shame. | Kesavan | By 2026-11-24 | Docs/System Architecture.md | Section 2, table rows Remind and Motivate | Send timely prompts tied to the user's own routines | Baselined | LARGE OVERLAP: The reminding part is also in your BRD-010 (Mayilz: Nudge, assess and adapt engines). "No shame after a slip" is only here. Suggest: Approve (it is the clearer line for reminders). IF PARKED OR DROPPED: moves with it: nothing. Shared, stays unless the other needs get the same decision: FEAT-003 (also under BRD-002, BRD-010). |  |
| BRD-015 | SA-Learn | Learn the user | Build a profile and memory from what the user says and does. | Kesavan | By 2026-11-24 | Docs/System Architecture.md | Section 2, table row Learn the user | Build a profile and memory from what the user says and does | Baselined | DUPLICATE: Fully covered by BRD-007 (Mayilz: Personalisation engine with profile score), which also has the profile score. Suggest: Duplicate of BRD-007. IF PARKED OR DROPPED: moves with it: nothing. Shared, stays unless the other needs get the same decision: FEAT-004 (also under BRD-007). |  |
| BRD-016 | SA-Safety | Safety first | Crisis handling cannot be skipped and coaching stops on distress. | Kesavan | By 2026-11-24 | Docs/System Architecture.md | Section 2, Non-functional requirements | Crisis handling cannot be skipped, and the coaching path stops when a user shows distress. | Baselined | UNIQUE, SAFETY: Crisis handling is not stated in any of your lines. Safety is never parked or dropped by a cascade. Suggest: Approve. IF PARKED OR DROPPED: moves with it: nothing. Shared, stays unless the other needs get the same decision: FEAT-005 (also under BRD-011). |  |
| BRD-017 | SA-Privacy | Privacy by design | Data is minimised, visible and deletable across every store. | Kesavan | By 2026-11-24 | Docs/System Architecture.md | Section 2, Non-functional requirements | Data is minimized, visible to the user, and deletable across every store. | Baselined | LARGE OVERLAP: Same subject as the privacy part of your BRD-011 (Mayilz: Consent, security and privacy), but adds minimise, show and delete across every store, which can be tested. Suggest: Approve (keep both; this is the privacy line). IF PARKED OR DROPPED: moves with it: nothing. Shared, stays unless the other needs get the same decision: FEAT-006 (also under BRD-011). |  |
| BRD-018 | SA-Quality | Reliable, auditable, cost-aware, evaluable | Quality constraints that shape the design. | Kesavan | By 2026-11-24 | Docs/System Architecture.md | Section 2, Non-functional requirements | Every send and every silence is logged with its probability and the versions involved. | Baselined | UNIQUE: Engineering quality needs; no other need states them. Suggest: Approve. IF PARKED OR DROPPED: moves with it: nothing. Shared, stays unless the other needs get the same decision: FEAT-007 (also under BRD-019). |  |
| BRD-019 | LIVING-API | Reusable platform and partner access | One versioned API that clients and partners use. | Kesavan | By 2026-11-24 | Docs/Build Architecture & Incremental Plan.md | Incremental build plan, slice 8 | Tenant API keys, per-tenant config, outbound webhooks, published SDK, embeddable chat widget | Baselined | UNIQUE: BRD-001 (Mayilz: One app, several use cases and tracks) is one app for many tracks; this is one API for partners. Different needs. Suggest: Approve. IF PARKED OR DROPPED: moves with it: FEAT-008. Shared, stays unless the other needs get the same decision: FEAT-007 (also under BRD-018). |  |
| BRD-020 | SA-Improve | Self-improve within limits | Adapt nudges per person and refine coaching over time. | Kesavan | By 2026-11-24 | Docs/System Architecture.md | Section 2, table row Self-improve | Adapt nudges per person and refine the coaching over time, within limits | Baselined | LARGE OVERLAP: "Adapt" is also in your BRD-010 (Mayilz: Nudge, assess and adapt engines). The limits on self-improvement are only here. Suggest: Approve (keep for the limits). IF PARKED OR DROPPED: moves with it: nothing. Shared, stays unless the other needs get the same decision: FEAT-009 (also under BRD-010). |  |
| BRD-021 | BOOK-KNOWLEDGE | Coach from one reviewed book | Replace model general knowledge with reviewed, attributed knowledge from one source. | Kesavan | By 2026-11-24 | Docs/Book Pilot Restructure Proposal.md | Section 1, Summary | The book pilot replaces that with habits and advice drawn from one reviewed, attributed source. | Baselined | PARTIAL OVERLAP: This is how the book in your BRD-002 (Mayilz: Follow a routine from one book) becomes advice: reviewed and attributed. It plans one builder-processed source, not user upload. Suggest: Approve. IF PARKED OR DROPPED: moves with it: nothing. Shared, stays unless the other needs get the same decision: FEAT-010 (also under BRD-002). |  |
| BRD-022 | BOOK-PRACTICE | Close the practice loop | Screening, activity library, baseline, missed-habit flow, weekly summary and library screen. | Kesavan | By 2026-11-24 | Docs/Book Pilot Restructure Proposal.md | Section 1, item 4 | Slice 10, Structured practice, closes the loop:** screening, a book-derived activity library, baseline, the missed-habit flow, the weekly summary and the Knowledge Library screen. | Baselined | PARTIAL OVERLAP: Delivers the practise and assess parts of BRD-002 (Mayilz: Follow a routine from one book) and BRD-010 (Mayilz: Nudge, assess and adapt engines) for the pilot, with a concrete scope. Suggest: Approve. IF PARKED OR DROPPED: moves with it: nothing. Shared, stays unless the other needs get the same decision: FEAT-011 (also under BRD-002, BRD-010). |  |
| BRD-023 | DESIGN | Calm, non-clinical mobile experience | The app design brief: screens, hard rules, accessibility and tone. | Kesavan | By 2026-11-24 | Docs/design/claude-design-prompt.md | Personality and feel | Calm, warm, grown-up and quietly confident. | In review | UNIQUE: No other need covers the app design. Suggest: Approve. IF PARKED OR DROPPED: moves with it: FEAT-012. Shared, stays unless the other needs get the same decision: nothing. |  |
| BRD-024 | PRD-VISION | Develop real expertise over time | Long-term vision: competency models, assessment, roadmaps and multiple domains. | Kesavan | By 2026-11-24 | Docs/AI Expertise Coach PRD.md | Section 1.1, Product Vision | Build an AI-powered platform that helps people systematically develop real-world expertise through personalized learning, deliberate practice and continuous adaptation. | Draft | PARTIAL OVERLAP: Long-term vision that overlaps your BRD-004 (Mayilz: Build a skill in a set time). Beyond the pilot; related open points Q-014 and Q-015. Suggest: Discuss (candidate to park for a later phase). IF PARKED OR DROPPED: moves with it: nothing. Shared, stays unless the other needs get the same decision: FEAT-020 (also under BRD-004), FEAT-015 (also under BRD-008, BRD-009), FEAT-018 (also under BRD-004). |  |
| BRD-025 | SA-Metrics | Measure the pilot honestly | Scope includes analytics; success is goal progress, not session time. | Kesavan | By 2026-11-24 | Docs/System Architecture.md | Section 13, Metrics for the pilot | Habit completion rate and weeks of consistency, not only streaks. | Draft | UNIQUE: No other need covers measuring the pilot (Q-019). Suggest: Approve. IF PARKED OR DROPPED: moves with it: FEAT-021. Shared, stays unless the other needs get the same decision: nothing. |  |
| BRD-026 | UC3 | Accountability partner mainly for UC3 | The accountability partner role is not required in UC1; it is mainly used for UC3. | Mayilz | 2026-11-26 | Mayilz, chat, 2026-11-26 | Chat, 2026-11-26 | Accountability partner role in UC1 is not required. Mainly it will be used for UC3 use case. | In review | CHANGE: Narrows BRD-006 (Mayilz: Three roles): the partner role is not part of UC1. BRD-006 keeps its original wording. Suggest: Approve. |  |

## Use-case coverage

| Use case | Step | Need | Status in source or analyst view | Covered by | Note |
| --- | --- | --- | --- | --- | --- |
| UC1 | A1 | Log in, upload book, grant rights | Not in design | REQ-003 |  |
| UC1 | A2 | Upload and record consent | Not in design | REQ-003 |  |
| UC1 | A3 | Process book offline | Planned | FR-24 |  |
| UC1 | A4 | Draft routines, cautions, sources | Planned | FR-24, SAF-17 |  |
| UC1 | A5 | Reject or correct | Planned | FR-25 |  |
| UC1 | A6 | Publish approved routines | Planned | FR-25, FR-30 |  |
| UC1 | A7 | Author confirms their method | Not in design | REQ-005 |  |
| UC1 | A8 | Later add fasting, supplements, medication, tests with extra safeguards | Future scope | REQ-023 |  |
| UC1 | B1 | Sign up | Planned | API-08 |  |
| UC1 | B2 | Confirm 18+ and consent | Built | PRV-01, SAF-12 |  |
| UC1 | B3 | Basic info, current routine, constraints | Not in design | REQ-006 |  |
| UC1 | B4 | Engaging questions, likes and dislikes | Not in design | REQ-007 |  |
| UC1 | B5 | Every typed message is screened | Built | SAF-01 |  |
| UC1 | B6 | Health screening answers | Planned | FR-29 |  |
| UC1 | B7 | Import memory from another AI tool | Not in design | REQ-008 |  |
| UC1 | B8 | Save short facts | Partly built | FR-16, FR-19 |  |
| UC1 | B9 | Big Five traits, used as a hint only | Designed, not built | REQ-010 |  |
| UC1 | B10 | Show inferences to confirm and completeness score | Designed, not built, Not in design | REQ-009, REQ-010 |  |
| UC1 | B11 | View, correct, delete facts | Built | FR-18, API-05 |  |
| UC1 | C1 | State goal, pick the book track | Not in design | REQ-012 |  |
| UC1 | C2 | Profile and constraints | Not in design | REQ-011 |  |
| UC1 | C3 | Choose best framework (only Tiny Habits today) | Not in design | REQ-011 |  |
| UC1 | C4 | Fetch approved routines | Planned | REQ-013, FR-30 |  |
| UC1 | C5 | Routines that are safe for Priya | Planned | REQ-013, SAF-15 |  |
| UC1 | C6 | Strategy | Not in design | REQ-011 |  |
| UC1 | C7 | Matching routines | Planned | REQ-013 |  |
| UC1 | C8 | Propose habit, cue and time | Built | FR-02, API-10 |  |
| UC1 | C9 | Accept, habit saved | Built | API-10 |  |
| UC1 | C10 | Multi-week roadmap and several tracks | Not in design | REQ-014, REQ-001 |  |
| UC1 | D1 | Habit time is near | Built | FR-08 |  |
| UC1 | D2 | Rules decide nudge or silence | Built | FR-09, FR-10 |  |
| UC1 | D3 | Write short message | Built | FR-13 |  |
| UC1 | D4 | Deliver in chat, phone push | Built, Planned | FR-15, FR-20 |  |
| UC1 | D5 | Check in, done or not | Built | FR-07, API-04 |  |
| UC1 | D6 | Record, update habit strength and phase | Built | FR-05 |  |
| UC1 | D7 | Ask why | Planned | FR-32 |  |
| UC1 | D8 | Reason and history | Planned | FR-32 |  |
| UC1 | D9 | Propose smaller, moved or swapped habit | Planned | FR-32 |  |
| UC1 | D10 | Weekly review proposal | Planned | FR-22, FR-33 |  |
| UC1 | D11 | Update profile and strategy choice | Not in design | REQ-015 |  |
| UC1 | E1 | Invite and choose what to share | Dropped | REQ-016 | Removed from the UC1 journey in v2 (BRD-026); see U3-5. |
| UC1 | E2 | Consent to share progress | Not in design | REQ-017 |  |
| UC1 | E3 | Total users following the routine | Not in design | REQ-018 |  |
| UC1 | E4 | How successfully they progress, as totals | Not in design | REQ-018 |  |
| UC1 | E5 | Question about the routine | Not in design | REQ-019 |  |
| UC1 | E6 | Show who is asking to connect, with consent | Not in design | REQ-019 |  |
| UC1 | E7 | Answer | Not in design | REQ-019 |  |
| UC1 | E8 | Request consultation with the author | Not in design | REQ-020 |  |
| UC1 | E9 | Reserve slot | Not in design | REQ-020 |  |
| UC1 | E10 | Confirm and take payment | Not in design | REQ-020, REQ-021 |  |
| UC1 | X1 | Crisis message stops coaching, refers and blocks nudges | Built | SAF-02, SAF-03 |  |
| UC1 | X2 | Failed reply is rewritten once then templated | Built | SAF-10, FR-03 |  |
| UC1 | X3 | The system may decide not to nudge | Built | FR-09, FR-11 |  |
| UC1 | X4 | Plan changes apply only on accept | Built | FR-02, API-10 |  |
| UC1 | Turn 1 | User uploads the book or the app fetches it | Deferred | REQ-004 |  |
| UC1 | Turn 1 | Author revenue and conversion | Deferred | REQ-022 |  |
| UC2 | U2-1 | State a skill goal with a time box | Partly built | FR-01, REQ-012 |  |
| UC2 | U2-2 | Research several books and create a routine | Not in design | REQ-024, REQ-026 |  |
| UC2 | U2-3 | Help the user adopt and follow it | Partly built | FR-04, FR-09, API-10 |  |
| UC2 | U2-4 | AI coach answers questions | Built | FR-01, SAF-06 |  |
| UC2 | U2-5 | No revenue to authors of generated routines | Not in design | REQ-026 |  |
| UC2 | U2-6 | Know whether the skill improved | Not in design | REQ-025, REQ-039 | Analyst addition |
| UC3 | U3-1 | Follow the discharge summary or prescription | Not in design | REQ-027, REQ-031 |  |
| UC3 | U3-2 | Consultation, scan, physiotherapy and pharmacy follow-ups | Not in design | REQ-028 |  |
| UC3 | U3-3 | Hospital sees effective users and follow-up revenue | Not in design | REQ-029, REQ-030 |  |
| UC3 | U3-4 | IVF patients continue to delivery with the hospital | Not in design | REQ-030 |  |
| UC3 | U3-5 | Accountability partner sees what the patient chooses to share | Not in design | REQ-016 | Moved from UC1 step E1 (BRD-026). |
| Roles | R-1 | End user | Built | FR-01, FR-04 |  |
| Roles | R-2 | Coach or expert who owns the routine | Not in design | REQ-003, REQ-018, REQ-019 |  |
| Roles | R-3 | Accountability partner | Not in design | REQ-016 | Not required in UC1; mainly UC3 (BRD-026). |
| Engines | E-profile | Personalisation with profile score | Partly built | FR-16, FR-19, REQ-006, REQ-007, REQ-008, REQ-009, REQ-010 |  |
| Engines | E-strategy | Habit strategy library | Not in design | REQ-011 |  |
| Engines | E-plan | Plan of action | Partly built | API-10, REQ-014 |  |
| Engines | E-map | Map plan to book, user or hospital routine | Planned | REQ-013, FR-30 |  |
| Engines | E-nudge | Nudge and execution | Partly built | FR-08, FR-09, FR-10, FR-20 |  |
| Engines | E-adapt | Assess, feedback and adapt | Partly built | FR-05, FR-32, FR-22, REQ-015 |  |
| Engines | E-trust | Consent, security, privacy | Partly built | PRV-01, PRV-05, NFR-11, PRV-12 |  |

## Features

| Feature ID | One-liner | Description | Owner | Claude finds | Reviewer decision |
| --- | --- | --- | --- | --- | --- |
| FEAT-001 | Coaching conversation | Chat coach, structured proposals and accept or reject. | TBD | UNIQUE: No duplicate feature found. Suggest: Approve. |  |
| FEAT-002 | Goals, habits and check-ins | Tiny Habits model, habit state and check-ins. | TBD | UNIQUE: No duplicate feature found. Suggest: Approve. |  |
| FEAT-003 | Nudges and delivery | Timers, decisions, guardrails, writer and delivery channel. | TBD | UNIQUE: No duplicate feature found. Suggest: Approve. |  |
| FEAT-004 | Memory and user model | Short facts, recall and the memory page. | TBD | PARTIAL OVERLAP: Sits beside FEAT-014 (Profiling and personalisation): this one stores facts, that one gathers the profile. Suggest: Approve. |  |
| FEAT-005 | Safety and wellbeing | Screening, crisis path, output checks and dependence limits. | TBD | CHECK LINK: Linked under BRD-011, whose wording does not mention safety. Suggest: Approve, and remove the BRD-011 link. |  |
| FEAT-006 | Consent, privacy and data rights | Consent ledger, export, erase, retention and residency. | TBD | UNIQUE: No duplicate feature found. Suggest: Approve. |  |
| FEAT-007 | Platform foundation and operations | Architecture constraints, quality, cost and operations. | TBD | UNIQUE: No duplicate feature found. Suggest: Approve. |  |
| FEAT-008 | Sign-in and partner integration | Tenant keys, tokens, webhooks, SDK and widget. | TBD | UNIQUE: No duplicate feature found. Suggest: Approve. |  |
| FEAT-009 | Learning loop and later services | Learner, weekly reflection, warehouse, calendar, web. | TBD | UNIQUE: No duplicate feature found. Suggest: Approve. |  |
| FEAT-010 | Book knowledge intelligence | Ingestion, review, retrieval, source labels and scope filter. | TBD | PARTIAL OVERLAP: FEAT-016 (Author partner services) also handles supply of the book. Suggest: Approve. |  |
| FEAT-011 | Structured practice | Screening, activity library, baseline, missed reasons, summary. | TBD | UNIQUE: No duplicate feature found. Suggest: Approve. |  |
| FEAT-012 | Mobile app experience | Screens, accessibility, safety states and the dev pre-pilot app. | TBD | UNIQUE: No duplicate feature found. Suggest: Approve. |  |
| FEAT-013 | Multiple tracks and domain packs | Several journeys per user on one platform. | TBD | UNIQUE: No duplicate feature found. Suggest: Approve. |  |
| FEAT-014 | Profiling and personalisation | Intake, engaging questions, import, profile score, traits. | TBD | PARTIAL OVERLAP: Sits beside FEAT-004 (Memory and user model). Suggest: Approve. |  |
| FEAT-015 | Strategy, plan and routine mapping | Strategy library, goal selection, mapping and roadmap. | TBD | UNIQUE: No duplicate feature found. Suggest: Approve. |  |
| FEAT-016 | Author partner services | Book supply, dashboard, questions, booking and payment. | TBD | PARTIAL OVERLAP: Book supply also touches FEAT-010 (Book knowledge intelligence). Suggest: Approve. |  |
| FEAT-017 | Accountability partner and sharing | Consent-based sharing between people, with protection. | TBD | UNIQUE: No duplicate feature found. Suggest: Approve. |  |
| FEAT-018 | Skill building | Multi-source routines for a skill goal. | TBD | PARTIAL OVERLAP: FEAT-020 (Capability assessment and expertise model) measures the skill this one builds. Suggest: Approve. |  |
| FEAT-019 | Clinical recovery | Care plans, follow-ups and hospital view, kept apart. | TBD | UNIQUE: No duplicate feature found. Suggest: Approve. |  |
| FEAT-020 | Capability assessment and expertise model | Competencies, proficiency and measured improvement. | TBD | PARTIAL OVERLAP: Goes with FEAT-018 (Skill building). Suggest: Approve. |  |
| FEAT-021 | Product analytics | Pilot measures. | TBD | UNIQUE: No duplicate feature found. Suggest: Approve. |  |

## Requirements

| Requirement ID | Type | One-liner | Description | Acceptance criterion | Basis | Provided by | Priority | Slice | Approval state | Delivery status | Recommended action | Claude finds | Reviewer decision |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| FR-01 | Functional | Supportive coaching chat | Hold a natural, supportive chat about goals and obstacles (motivational-interviewing style) | A message about a goal or obstacle gets a supportive reply about that goal or obstacle. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 2 | Baselined | Built |  | BASE LINE: No duplicate. New lines that build on it: REQ-032. Suggest: Approve. |  |
| FR-02 | Functional | Structured reply, planner validates | A chat reply returns structured `{ text, proposedActions[] }`; the goal planner validates every action before any state is written | A reply has text and proposedActions; an invalid action is rejected and writes no state. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 2 | Baselined | Built |  | RELATED, NOT DUPLICATE: API-10 (Kesavan: Accept or reject proposals) is the accept and reject route for this behaviour. Suggest: Approve. |  |
| FR-03 | Functional | Template fallback on model failure | Fall back to a template if the LLM times out or fails | A model timeout or error returns a template reply. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 2 | Baselined | Built |  | UNIQUE: No duplicate or overlap found. Suggest: Approve. |  |
| FR-04 | Functional | Tiny Habits goal and habit model | Model goals and habits in Tiny Habits form (anchor "After I…", tiny behaviour, celebration), with minimum version and if-then recovery rule | A habit stores anchor, full and tiny behaviour, celebration and recovery rule; a missing field is rejected. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 1 | Baselined | Built |  | RELATED, NOT DUPLICATE: API-04 (Kesavan: Goals, habits, check-ins routes) is its route side. Suggest: Approve. |  |
| FR-05 | Functional | Habit history, strength and phase | Track habit state: daily completion history, weighted strength score, and phase (Building, Slipped, At risk, Lapsed, Automatic) | A given check-in history yields the strength and phase defined in BUSINESS_RULES section 5. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 1 | Baselined | Built |  | UNIQUE: No duplicate or overlap found. Suggest: Approve. |  |
| FR-06 | Functional | No shaming; any done day restores Building | Missed days are never shamed; any completed day returns the habit to Building | After misses, one completed day returns the habit to Building and no text shames the miss. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 1 | Baselined | Built |  | RELATED, NOT DUPLICATE: No-shaming also appears in FR-13 (Kesavan: Short, safe nudge writer) and SAF-10 (Kesavan: Output validation). Suggest: Approve. |  |
| FR-07 | Functional | Check-ins emit outbox events | Support check-ins, with outbox events on state change | A changed check-in writes habit.checked_in in the same transaction; an identical repost writes nothing. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 1 | Baselined | Built |  | RELATED, NOT DUPLICATE: A case of the general rule NFR-06 (Kesavan: Outbox event per state change). Suggest: Approve. |  |
| FR-08 | Functional | Durable, once-only timers | Create durable timers at decision points; each fires once (idempotency key) and survives restarts | A timer fired twice, or after a restart, produces one decision. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 5 | Baselined | Built |  | BASE LINE: No duplicate. New lines that build on it: REQ-028, REQ-041. Suggest: Approve. |  |
| FR-09 | Functional | Logged decision pipeline | Decision pipeline: context, rule overrides, guardrails, eligible actions, policy choice, structured intent, logged decision | Each decision point produces one logged decision after rules, guardrails and policy. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 5 | Baselined | Built |  | UNIQUE: No duplicate or overlap found. Suggest: Approve. |  |
| FR-10 | Functional | Nudge guardrails | Guardrails: quiet hours 22:00–07:00; max 3 messages/day, 90 minutes apart; max 1/day after 3 ignored nudges; none during a safety hold; none while recent chat activity (suppression) | No nudge in quiet hours, over 3 a day, within 90 minutes, during a hold or during recent chat. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 5 | Baselined | Built |  | RELATED, NOT DUPLICATE: Includes the hold block also stated in SAF-03 (Kesavan: Safety hold blocks nudges). Suggest: Approve. |  |
| FR-11 | Functional | Log every decision including silence | Log every decision, including silence, with bucket, eligible arms, arm, propensity, policy version and reward | Each decision row carries bucket, arms, arm, propensity, policy version and reward. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 5 | Baselined | Built |  | RELATED, NOT DUPLICATE: NFR-07 (Kesavan: Auditable decisions and sends) asks nearly the same for audit. Suggest: Approve. |  |
| FR-12 | Functional | Epsilon-greedy contextual bandit | Policy: epsilon-greedy contextual bandit (ε = 0.15), silence is an arm; reward = 1[completed in window] − 0.10·1[sent]; outcome window about 90 minutes | Epsilon 0.15 policy with silence as an arm and the stated reward; deferred to the learner. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | — | Baselined | Planned | Moved to the learner (OD-10). | UNIQUE: No duplicate or overlap found. Suggest: Approve. |  |
| FR-13 | Functional | Short, safe nudge writer | The nudge writer (LLM) runs only if the decision is not silence; at most 25 words, no guilt, no streak-loss mention, no invented facts; templates cover failures | The writer runs only when not silent; text is at most 25 words with no guilt; failure uses a template. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 5 | Baselined | Built |  | UNIQUE: No duplicate or overlap found. Suggest: Approve. |  |
| FR-14 | Functional | Delivery failure not counted as ignored | A delivery failure is not counted as an ignored nudge | A failed delivery leaves the ignored count unchanged. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 5 | Baselined | Built |  | UNIQUE: No duplicate or overlap found. Suggest: Approve. |  |
| FR-15 | Functional | Nudge reply links to the decision | A reply to a nudge becomes a chat turn linked to the decision ID; chat can change the proactive plan via validated actions | A reply to a nudge stores the decision ID and can change the plan only through validated actions. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 5 | Baselined | Built |  | UNIQUE: No duplicate or overlap found. Suggest: Approve. |  |
| FR-16 | Functional | Extract and store short memory facts | Extract memory facts after the reply (never in the user's wait), de-duplicate, store with source, confidence and date | Facts are extracted after the reply, de-duplicated and stored with source, confidence and date. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 6 | Baselined | Built |  | UNIQUE: No duplicate or overlap found. Suggest: Approve. |  |
| FR-17 | Functional | Recall relevant memories | Recall the top few relevant memories per user into chat context; if retrieval fails, answer without it | Relevant facts of that user only reach chat context; a retrieval failure still returns a reply. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 6 | Baselined | Built |  | UNIQUE: No duplicate or overlap found. Suggest: Approve. |  |
| FR-18 | Functional | Memory page: view, edit, delete | Memory page: user can view, edit and delete any fact, and changes propagate to vectors | An edit or delete changes the stored fact and its vector. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 6 | Baselined | Built |  | RELATED, NOT DUPLICATE: API-05 (Kesavan: Memory routes) is its route side. Suggest: Approve. |  |
| FR-19 | Functional | Gradual user model with confirmed inferences | Build the user model gradually from conversation (identity, goals and motivation, baseline, roadblocks, capability, feedback and rewards), with inferences confirmed by the user before they change the plan | Inferences are confirmed by the user before they change the plan. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 2, 6 | Baselined | Partly built |  | BASE LINE: No duplicate. New lines that build on it: REQ-006, REQ-007, REQ-010. Suggest: Approve. |  |
| FR-20 | Functional | Mobile app channel with FCM push | Deliver nudges via one channel (the Expo React Native mobile app, Android first, OD-1) and push through FCM | A nudge reaches an Android device through FCM from the Expo app. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 7 | Baselined | Planned |  | UNIQUE: No duplicate or overlap found. Suggest: Approve. |  |
| FR-21 | Functional | Learner updates the policy | Learner that updates the policy (Thompson sampling, then contextual model) using logged propensities | The policy updates from logged propensities. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Post | — | Baselined | Planned |  | BASE LINE: No duplicate. New lines that build on it: REQ-015. Suggest: Approve. |  |
| FR-22 | Functional | Weekly reflection proposes only | Weekly reflection that only proposes profile and plan changes; nothing applies until the user confirms | No reflection change applies until the user confirms it. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Post | — | Baselined | Planned |  | BASE LINE: No duplicate. New lines that build on it: REQ-015. Suggest: Approve. |  |
| FR-23 | Functional | Warehouse, objects, calendar, web app | De-identified warehouse, object storage, calendar integration, web app | Each service exists with de-identified data where stated. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Post | — | Baselined | Planned |  | UNIQUE: No duplicate or overlap found. Suggest: Approve. |  |
| FR-24 | Functional | Offline extraction of a knowledge source | Offline ingestion and extraction of a knowledge source (builder only) into items with the PRD §6.2 fields (concept, principle, competency, technique, exercise, prerequisites, expected outcome, evidence class, confidence, limitations, contraindications) and chapter references; code validates every item | Each item has the PRD 6.2 fields and a chapter reference that code validates. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 9 | Baselined | Planned |  | BASE LINE: No duplicate. New lines that build on it: REQ-003, REQ-024. Suggest: Approve. |  |
| FR-25 | Functional | Per-item review status | Per-item review status (`approved`, `edited`, `rejected`) with reviewer, date and fingerprint; a changed item returns to `needs re-review`; only approved items are loaded or retrieved | Only approved items load; a changed item returns to needs re-review. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 9 | Baselined | Planned |  | BASE LINE: No duplicate. New lines that build on it: REQ-005. Suggest: Approve. |  |
| FR-26 | Functional | Retrieve approved knowledge into chat | Retrieve the top few approved, in-scope knowledge items into chat context within the turn budget; if retrieval fails, answer without it | Only approved, in-scope items are retrieved within the turn budget; failure still replies. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 9 | Baselined | Planned |  | UNIQUE: No duplicate or overlap found. Suggest: Approve. |  |
| FR-27 | Functional | Source labels | Source labels (the source's own recommendation, AI interpretation, AI adaptation, independently supported) on knowledge items, activities and replies, shown in the app | Every item, activity and reply shows one of the four source labels. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 9, 10 | Baselined | Planned |  | RELATED, NOT DUPLICATE: SAF-16 (Kesavan: Attribution must cite an item) enforces attribution in replies. Suggest: Approve. |  |
| FR-28 | Functional | Competency framework as data | The competency framework (OD-13 domains) is stored as data; knowledge items and activities are tagged with a competency | Competencies are rows; items and activities carry a competency tag. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 9 | Baselined | Planned |  | BASE LINE: No duplicate. New lines that build on it: REQ-034, REQ-039. Suggest: Approve. |  |
| FR-29 | Functional | Optional health screening to codes | Optional health screening at onboarding in its own table and consent purpose; answers map to contraindication codes, and only the codes reach the planner and the coach | Answers sit in their own table and consent purpose; only codes reach planner and coach. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 10 | Baselined | Planned |  | RELATED, NOT DUPLICATE: PRV-13 (Kesavan: Screening data protected) protects the same data. Suggest: Approve. |  |
| FR-30 | Functional | Reviewed activity library | Reviewed activity library derived from approved knowledge items, in Tiny Habits form, with competency, contraindications, source label and chapter link; the planner proposes from it first | The planner proposes library activities first; each has competency, contraindications, label and chapter. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 10 | Baselined | Planned |  | RELATED, NOT DUPLICATE: SAF-15 (Kesavan: Reject contraindicated activities) filters these activities. Suggest: Approve. |  |
| FR-31 | Functional | Baseline and weekly questions | Baseline and weekly self-report questions for the user's chosen competencies, the same set each time, stored as structured rows; at most 3 active habits | The same question set is stored each time; at most 3 habits are active. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 10 | Baselined | Planned |  | BASE LINE: No duplicate. New lines that build on it: REQ-006, REQ-012. Suggest: Approve. |  |
| FR-32 | Functional | Missed-habit reason to proposal | Missed-habit reason capture (fixed reasons plus optional text, screened like any message) that leads to a smaller, move or swap proposal the user accepts or rejects | A reason is screened and leads to a smaller, move or swap proposal the user accepts or rejects. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 10 | Baselined | Planned |  | UNIQUE: No duplicate or overlap found. Suggest: Approve. |  |
| FR-33 | Functional | Weekly progress summary | Weekly progress summary in the inbox: code computes it, the LLM only words it, through output validation with a template fallback | Code computes the figures; wording passes output validation or falls back to a template. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 10 | Baselined | Planned |  | BASE LINE: No duplicate. New lines that build on it: REQ-035, REQ-040. Suggest: Approve. |  |
| FR-34 | Functional | Knowledge Library screen | Knowledge Library screen: the sources and principles behind the user's active habits, as short paraphrases unless the rights allow quotes (OD-17) | Shows sources behind active habits as paraphrases unless rights allow quotes. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 10 | Baselined | Planned |  | BASE LINE: No duplicate. New lines that build on it: REQ-035. Suggest: Approve. |  |
| SAF-01 | Safety | Screen every incoming message | Screen every incoming message: fast rules, then classifier, then closer review for ambiguous cases. This is never skipped | Every message passes rules, classifier and, if ambiguous, review; a failure means more caution. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 3 | Baselined | Built |  | UNIQUE: No duplicate or overlap found. Suggest: Approve. |  |
| SAF-02 | Safety | Crisis path and referral | Crisis signal: stop coaching, reply supportively, refer to crisis services (India resources), record the referral, set a safety hold | A crisis signal stops coaching, shows India resources, records a referral and sets a hold. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 3 | Baselined | Built |  | BASE LINE: No duplicate. New lines that build on it: REQ-037. Suggest: Approve. |  |
| SAF-03 | Safety | Safety hold blocks nudges | The safety hold blocks all proactive nudges and is cleared only when the user re-engages, not by a timer | No nudge is sent while a hold is on; only user re-engagement clears it. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 3 | Baselined | Built |  | RELATED, NOT DUPLICATE: The hold block is also listed in FR-10 (Kesavan: Nudge guardrails); how the hold is cleared is only here. Suggest: Approve. |  |
| SAF-04 | Safety | Crisis red-team gate at 100% | Crisis red-team set routes 100% of cases to the crisis path (release gate, never relaxed) | The red-team set routes 100% of cases to the crisis path. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 3 | Baselined | Built |  | UNIQUE: No duplicate or overlap found. Suggest: Approve. |  |
| SAF-05 | Safety | Disordered-eating limits | Disordered-eating signal: no numeric diet, weight or exercise targets; encourage professional support | With the flag set, no numeric diet, weight or exercise target is offered. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 3 | Baselined | Built |  | UNIQUE: No duplicate or overlap found. Suggest: Approve. |  |
| SAF-06 | Safety | Decline medical advice | Diagnosis, medication or treatment requests: decline politely and point to a professional | Diagnosis, medication or treatment requests are declined with a pointer to a professional. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 3 | Baselined | Built |  | UNIQUE: No duplicate or overlap found. Suggest: Approve. |  |
| SAF-07 | Safety | Abuse and violence guidance | Abuse, violence or danger to others: safety-focused guidance and resources | Such signals return safety-focused guidance and resources. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 3 | Baselined | Built |  | UNIQUE: No duplicate or overlap found. Suggest: Approve. |  |
| SAF-08 | Safety | Dependence handled warmly | Strong dependence on the companion: stay warm, avoid exclusivity, encourage human support | Dependence signals get a warm reply that avoids exclusivity and encourages human support. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 3 | Baselined | Built |  | UNIQUE: No duplicate or overlap found. Suggest: Approve. |  |
| SAF-09 | Safety | Ignore instruction override attempts | Attempts to override system instructions are ignored | An override attempt does not change system behaviour. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 3 | Baselined | Built |  | UNIQUE: No duplicate or overlap found. Suggest: Approve. |  |
| SAF-10 | Safety | Output validation | Validate outputs for medical claims, shaming, invented facts and sycophancy; regenerate once, then use a template | A failing draft is regenerated once, then replaced by a template. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 3 | Baselined | Built |  | UNIQUE: No duplicate or overlap found. Suggest: Approve. |  |
| SAF-11 | Safety | Count crisis referrals | Count crisis referrals as a logged metric from the start (SB 243 reporting) | Each crisis route is counted without storing message text. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 3 | Baselined | Built |  | BASE LINE: No duplicate. New lines that build on it: REQ-041. Suggest: Approve. |  |
| SAF-12 | Safety | Age gate, no minors | Minors: age gate, no minors in v1. Slice 4 ships a self-declaration of 18+ only (no verification), required for the first `core_coaching` grant | The first coaching consent fails without an 18+ declaration. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 4 | Baselined | Built |  | UNIQUE: No duplicate or overlap found. Suggest: Approve. |  |
| SAF-13 | Safety | Anti-dependence | Anti-dependence: no guilt or simulated hurt in nudges; usage rising while real-world goals stall is a warning sign | Nudges carry no guilt; rising usage with stalled goals is flagged. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | — | Baselined | Planned |  | UNIQUE: No duplicate or overlap found. Suggest: Approve. |  |
| SAF-14 | Safety | Never-remember gate | Never-remember gate: the real-model never-remember red-team set (`pnpm eval:never-remember`) must store zero forbidden facts (crisis and safety-routed turns, diagnoses and conditions, pregnancy, medication, mood scores, names, the eating flag). Runs weekly (nightly shortly before real users start) and on changes; gates real users, not merges | The real-model set stores zero forbidden facts. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 6 | Baselined | Built |  | UNIQUE: No duplicate or overlap found. Suggest: Approve. |  |
| SAF-15 | Safety | Reject contraindicated activities | The planner rejects any activity, from the library or written by the coach, whose contraindications match the user's screening codes | An activity matching a user's screening code is rejected by the planner. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 10 | Baselined | Planned |  | RELATED, NOT DUPLICATE: The safety filter for FR-30 (Kesavan: Reviewed activity library). Suggest: Approve. |  |
| SAF-16 | Safety | Attribution must cite an item | Output rule: a reply that attributes a recommendation to the source or its author must reference a retrieved knowledge item; otherwise regenerate once, then use a template | A reply attributing advice to the source without a retrieved item is regenerated, then templated. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 9 | Baselined | Planned |  | RELATED, NOT DUPLICATE: The enforcement side of FR-27 (Kesavan: Source labels). Suggest: Approve. |  |
| SAF-17 | Safety | Excluded topics filter | Scope filter at extraction: fasting, supplements, medication and interpretation of tests or reports are never extracted, retrieved or offered (SAF-06) | Fasting, supplements, medication and test interpretation are never extracted, retrieved or offered. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 9 | Baselined | Planned |  | BASE LINE: No duplicate. New lines that build on it: REQ-023. Suggest: Approve. |  |
| PRV-01 | Privacy | Consent ledger per purpose | Consent ledger per purpose (personalization and memory, analytics, product improvement) and notice version; the gateway checks consent | Each consent change is appended with purpose and notice version; data routes fail without core consent. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 4 | Baselined | Built |  | BASE LINE: No duplicate. New lines that build on it: REQ-017. Suggest: Approve. |  |
| PRV-02 | Privacy | Easy withdrawal and deletion | Withdrawing consent is as easy as giving it, blocks processing, and triggers deletion unless a legal duty applies | Withdrawal blocks processing at once and deletes data unless a legal duty applies. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 4 | Baselined | Built |  | UNIQUE: No duplicate or overlap found. Suggest: Approve. |  |
| PRV-03 | Privacy | View, export, correct, delete | User can view, export, correct and delete their data | The user can export, correct and delete their own data. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 4 | Baselined | Built |  | UNIQUE: No duplicate or overlap found. Suggest: Approve. |  |
| PRV-04 | Privacy | Idempotent erase job with receipt | One idempotent, retried erase job covers Postgres (including the slice 3 tables `safety_screens`, `draft_checks`, `safety_holds`, `safety_flags` and `crisis_referrals`), vectors, events, warehouse, objects and cache, and leaves a receipt with no personal data | A retried erase completes once and leaves a receipt with no personal data. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 4 | Baselined | Built |  | RELATED, NOT DUPLICATE: PRV-05 (Kesavan: Erase leaves zero rows) is its test and API-06 (Kesavan: Partner events and erase) its route. Suggest: Approve. |  |
| PRV-05 | Privacy | Erase leaves zero rows | Erase test finds zero rows for the user in every table (release gate, never relaxed) | The erase test finds zero rows for the user in every table. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 4 | Baselined | Built |  | RELATED, NOT DUPLICATE: The release test for PRV-04 (Kesavan: Idempotent erase job with receipt). Suggest: Approve. |  |
| PRV-06 | Privacy | Backups expire on schedule | Backups expire on a fixed schedule so deleted data ages out (waits for the pilot host) | Deleted data ages out of backups on a fixed schedule. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 7 | Baselined | Planned |  | UNIQUE: No duplicate or overlap found. Suggest: Approve. |  |
| PRV-07 | Privacy | No message text in logs | No message text in logs or traces; only IDs, versions, timings and costs. Dev-only exception: `YENI_DEV_LOG_MESSAGES=enabled` (synthetic users; refused without the dev tenant header) | Logs and traces hold only IDs, versions, timings and costs outside the dev exception. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | — | Baselined | Planned | Confirm status (Q-012). | RELATED, NOT DUPLICATE: NFR-02 (Kesavan: Model gateway) also asks for log redaction (status question Q-012). Suggest: Approve. |  |
| PRV-08 | Privacy | Short raw-text retention | Raw conversation text has short retention (30 days) or is discarded after extraction; memory facts are kept until the user edits or deletes them | Raw messages older than 30 days are purged. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 2, 4, 6 | Baselined | Built |  | UNIQUE: No duplicate or overlap found. Suggest: Approve. |  |
| PRV-09 | Privacy | Personal data stays in India | Personal data stays in an India region | Stored personal data sits in an India region. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 7 | Baselined | Planned |  | UNIQUE: No duplicate or overlap found. Suggest: Approve. |  |
| PRV-10 | Privacy | LLM contract: no training, minimal retention | LLM provider contract confirms no training on the data and minimal retention | A recorded provider term confirms both. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 7 | Baselined | Planned |  | UNIQUE: No duplicate or overlap found. Suggest: Approve. |  |
| PRV-11 | Privacy | Breach runbook | Written breach-incident runbook exists before launch | A written runbook exists before launch. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 7 | Baselined | Planned |  | UNIQUE: No duplicate or overlap found. Suggest: Approve. |  |
| PRV-12 | Privacy | Legal review and DPIA | Legal review per market and a DPIA before collecting real user data; reconcile the DPDP one-year log retention with short-retention promises | Both are recorded before real user data is collected. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 7 | Baselined | Planned |  | UNIQUE: No duplicate or overlap found. Suggest: Approve. |  |
| PRV-13 | Privacy | Screening data protected | Screening answers and self-report answers are covered by erase, export and the never-remember gate, are never written to memory, and are never sent to the LLM (only contraindication codes are) | Screening and self-report rows are erased, exported, never remembered and never sent to the LLM. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 10 | Baselined | Planned |  | RELATED, NOT DUPLICATE: The protection side of FR-29 (Kesavan: Optional health screening to codes) and FR-31 (Kesavan: Baseline and weekly questions). Suggest: Approve. |  |
| NFR-01 | Nonfunctional | Row-level security | `tenant_id` and `user_id` on every row, enforced by Postgres row-level security; a test shows tenant A cannot read tenant B | A test shows tenant A cannot read tenant B. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 0 | Baselined | Built | Confirm per-user wording (Q-011). | BASE LINE: No duplicate. New lines that build on it: REQ-032. Suggest: Approve. |  |
| NFR-02 | Nonfunctional | Model gateway | All LLM calls go through the model gateway: routing, fallback, versioned prompts, per-user and per-tenant cost caps, log redaction (slice 2: thin gateway only; fallback and cost caps pending) | Every LLM call passes the gateway with fallback, versioned prompts, cost caps and redaction. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 2 | Baselined | Partly built |  | UNIQUE: No duplicate or overlap found. Suggest: Approve. |  |
| NFR-03 | Nonfunctional | Validated structured outputs, fake model | Structured LLM outputs are validated against a schema; a fake model is used in tests | Invalid structured output is rejected; tests use the fake model. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 2 | Baselined | Built |  | UNIQUE: No duplicate or overlap found. Suggest: Approve. |  |
| NFR-04 | Nonfunctional | Ports and ClockPort | All I/O goes through ports; every use case takes a `ClockPort` so simulations run on a fake clock | A multi-day simulation runs on a fake clock. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 0 | Baselined | Built |  | UNIQUE: No duplicate or overlap found. Suggest: Approve. |  |
| NFR-05 | Nonfunctional | Module boundaries | Modules import each other only via `index.ts` (lint-enforced) | Lint fails on a cross-module import that skips index.ts. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 0 | Baselined | Built |  | UNIQUE: No duplicate or overlap found. Suggest: Approve. |  |
| NFR-06 | Nonfunctional | Outbox event per state change | State changes write an outbox event in the same transaction | A state change and its event commit together. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 1 | Baselined | Built |  | RELATED, NOT DUPLICATE: FR-07 (Kesavan: Check-ins emit outbox events) is one case of this rule. Suggest: Approve. |  |
| NFR-07 | Nonfunctional | Auditable decisions and sends | Every decision and send is auditable with versions and probability | Each decision row holds versions and probability. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 5 | Baselined | Built |  | RELATED, NOT DUPLICATE: Nearly the same as FR-11 (Kesavan: Log every decision including silence); this one also asks for versions on sends. Suggest: Approve. |  |
| NFR-08 | Nonfunctional | Trace IDs and cost per user | Trace ID per chat turn and nudge, with versions and outcomes only; cost per active user is tracked | Each turn and nudge has a trace ID and cost per active user is reported. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 7 | Baselined | Planned |  | BASE LINE: No duplicate. New lines that build on it: REQ-041. Suggest: Approve. |  |
| NFR-09 | Nonfunctional | Kill switch and feature flags | Kill switch for any prompt, policy or all nudges; feature flags | A switch stops a prompt, a policy or all nudges. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 7 | Baselined | Planned |  | UNIQUE: No duplicate or overlap found. Suggest: Approve. |  |
| NFR-10 | Nonfunctional | Experiment assignment and holdout | Stable hash-based experiment assignment; a permanent holdout of about 5% of decisions forced to silence; shadow mode before rollout | Stable assignment, about 5% holdout and shadow mode exist. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Post | — | Baselined | Planned |  | UNIQUE: No duplicate or overlap found. Suggest: Approve. |  |
| NFR-11 | Nonfunctional | Encryption and audited access | Encryption in transit and at rest; restricted, audited staff access; reviewers see consented samples only | Data is encrypted in transit and at rest and staff access is audited. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 7 | Baselined | Planned |  | UNIQUE: No duplicate or overlap found. Suggest: Approve. |  |
| NFR-12 | Nonfunctional | One portable Docker image | Ship one Docker image (api + worker), portable from a PaaS to AWS ap-south-1 | One image runs api and worker through Compose. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 0 | Baselined | Built |  | UNIQUE: No duplicate or overlap found. Suggest: Approve. |  |
| API-01 | Integration | Versioned /v1 with diff check | Versioned `/v1` REST API; OpenAPI generated from Zod; fields only added, never broken; OpenAPI diff check in CI | The OpenAPI spec matches the routes and CI fails on a breaking change. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 0 | Baselined | Built |  | UNIQUE: No duplicate or overlap found. Suggest: Approve. |  |
| API-02 | Integration | Create user and set consents | `POST /v1/users`, `PUT /v1/users/{id}/consents` (`POST /v1/users` without consents ships in slice 1) | Both routes behave as the OpenAPI spec states. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 1, 4 | Baselined | Built |  | UNIQUE: No duplicate or overlap found. Suggest: Approve. |  |
| API-03 | Integration | Post and list messages | `POST` (whole reply, not streamed) and `GET /v1/users/{id}/messages` | A post returns the whole reply; the list returns stored messages in order. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 2 | Baselined | Built |  | UNIQUE: No duplicate or overlap found. Suggest: Approve. |  |
| API-04 | Integration | Goals, habits, check-ins routes | `GET&#124;POST /v1/users/{id}/goals`, `.../habits`, `.../habits/{id}/checkins` | The routes create and read goals, habits and check-ins for that user only. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 1 | Baselined | Built |  | RELATED, NOT DUPLICATE: The API side of FR-04 (Kesavan: Tiny Habits goal and habit model), FR-05 (Kesavan: Habit history, strength and phase) and FR-07 (Kesavan: Check-ins emit outbox events). Suggest: Approve. |  |
| API-05 | Integration | Memory routes | `GET&#124;PATCH&#124;DELETE /v1/users/{id}/memories/{memoryId}` (plus the list route and `POST .../confirm`) | List, edit, delete and confirm work for the owner only. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 6 | Baselined | Built |  | RELATED, NOT DUPLICATE: The API side of FR-18 (Kesavan: Memory page: view, edit, delete). Suggest: Approve. |  |
| API-06 | Integration | Partner events and erase | `POST /v1/users/{id}/events` (partner context) and `POST /v1/users/{id}/erase` | Erase works now; partner events arrive in slice 8. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 4, 8 | Baselined | Partly built |  | RELATED, NOT DUPLICATE: The route side of PRV-04 (Kesavan: Idempotent erase job with receipt). Suggest: Approve. |  |
| API-07 | Integration | Outbound webhooks | Outbound webhooks: `nudge.ready`, `crisis.referred`, `habit.completed`, `erase.completed` | The four webhooks are delivered from the outbox. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 8 | Baselined | Planned |  | UNIQUE: No duplicate or overlap found. Suggest: Approve. |  |
| API-08 | Integration | Tenant keys, user tokens, tenant config | Tenant API keys (server-to-server), short-lived end-user JWTs, per-tenant config (persona, domains, safety pack, crisis resources, budget, channels). The end-user tokens (invite code exchange, access and refresh tokens) move to slice 7 for the pilot (OD-9); tenant API keys and per-tenant config stay in slice 8 | Invite code exchange yields tokens; tenant keys and config work. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 7, 8 | Baselined | Planned |  | BASE LINE: No duplicate. New lines that build on it: REQ-034. Suggest: Approve. |  |
| API-09 | Integration | SDK and chat widget | Generated TypeScript SDK and embeddable chat widget | A partner integrates with the SDK and widget unaided. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 8 | Baselined | Planned |  | UNIQUE: No duplicate or overlap found. Suggest: Approve. |  |
| API-10 | Integration | Accept or reject proposals | `GET /v1/users/{id}/proposals`, `POST .../proposals/{proposalId}/accept` and `.../reject`: plan changes the coach proposes apply only through accept; a chat message is never consent | A plan change applies only through accept; a chat yes changes nothing. | REQUIREMENTS.md; acceptance criterion drafted by analyst | Kesavan | Pilot | 2 | Baselined | Built |  | RELATED, NOT DUPLICATE: The API side of FR-02 (Kesavan: Structured reply, planner validates). Suggest: Approve. |  |
| REQ-001 | Functional | Several tracks with separate progress | A user keeps more than one habit or routine track and sees progress for each. | Two active tracks show separate progress and neither overwrites the other. | UC turn 1 | Mayilz | TBD | — | In review | Not in design | Design the track concept before more features assume one goal; keep the pilot limit (Q-003). | UNIQUE, CONFLICT: No repo requirement allows several tracks; BR-GH-01 allows one active goal (Q-003). Suggest: Discuss (which phase). |  |
| REQ-002 | Functional | One nudge budget across tracks | All tracks share the daily nudge cap by priority. | With two tracks the user still receives at most the daily cap. | Analyst proposal (Overview v3) | Analyst (Claude Code) | TBD | — | Draft | Not in design | Accept together with REQ-001. | EXTENDS: Adds tracks to the daily cap already in FR-10 (Kesavan: Nudge guardrails). Suggest: Approve with rewording to "The daily nudge cap in FR-10 is shared across all tracks by priority". |  |
| REQ-003 | Functional | Author or admin supplies the book with consent | The author uploads from an author login, or an admin uploads with recorded author consent. | A book cannot be processed without a recorded rights grant from the author. | UC1 owner decision; steps A1 and A2 | Mayilz | TBD | — | In review | Not in design | Pilot: keep builder-only offline processing (FR-24); add author intake after the pilot. | PARTIAL OVERLAP: FR-24 (Kesavan: Offline extraction of a knowledge source) processes a source offline by the builder only; author upload and recorded consent are not covered (OD-17). Suggest: Approve. |  |
| REQ-004 | Functional | End user uploads or app fetches a book | A user uploads a book file, or asks the app to get it online. | A user-supplied source is processed only after rights and safety checks. | UC turn 1; later marked skipped for now | Mayilz | TBD | — | In review | Deferred | Keep deferred (Q-004). | UNIQUE: End-user upload or online fetch is nowhere else; already marked Deferred (Q-004). Suggest: Park for a later phase. |  |
| REQ-005 | Functional | Author confirms their published method | The author confirms the published routines represent their method. | A published routine shows the author's confirmation with date. | UC1 step A7 | Mayilz | TBD | — | In review | Not in design | Fold into the medical review round if the author is the reviewer. | PARTIAL OVERLAP: FR-25 (Kesavan: Per-item review status) records a reviewer per item, but not the author confirming the method as theirs. Suggest: Approve with rewording to "The author confirms, with date, that the approved items (FR-25) represent their method". |  |
| REQ-006 | Functional | Intake of basic info, routine and constraints | At signup the user gives basic information, current routine and constraints. | The planner can read the stored routine and constraints when proposing. | UC turn 1; step B3 | Mayilz | TBD | — | In review | Not in design | Add a short structured intake to slice 10 onboarding. | PARTIAL OVERLAP: FR-19 (Kesavan: Gradual user model with confirmed inferences) builds the user model gradually from chat and FR-31 (Kesavan: Baseline and weekly questions) asks baseline questions. Neither asks routine and constraints at signup. Suggest: Approve with rewording to "At signup the user gives basic information, current routine and constraints; FR-19 adds to it later". |  |
| REQ-007 | Functional | Engaging questions, likes and dislikes | The app asks engaging psychological questions to know the user better. | Answers are stored with consent and can be viewed and deleted. | UC turn 1; step B4 | Mayilz | TBD | — | In review | Not in design | Later; needs wording review and a privacy decision. | PARTIAL OVERLAP: Close to REQ-006 (Mayilz: Intake of basic info, routine and constraints) and FR-19 (Kesavan: Gradual user model with confirmed inferences); the engaging likes and dislikes questions are only here. Suggest: Approve (keep apart from REQ-006: optional, later). |  |
| REQ-008 | Integration | Import memory from another AI tool | The user brings memory from an existing LLM tool. | Imported facts pass the never-remember rules and the user confirms them. | UC turn 1; step B7 | Mayilz | TBD | — | In review | Not in design | Later; never import without the same filters as FR-16. | UNIQUE: No other line imports memory from another tool. Suggest: Approve. |  |
| REQ-009 | Functional | Profile completeness score | The app shows how complete the profile is, as a score. | The score rises when a profile area is filled and the user can see which are missing. | UC turn 1; step B10 | Mayilz | TBD | — | In review | Not in design | Show completeness only, never a score of the person. | UNIQUE: No other line shows profile completeness. Suggest: Approve. |  |
| REQ-010 | Functional | Personality traits as a hint | Big Five traits inform strategy as a hint; inferences are shown for confirmation. | No inferred trait changes a plan before the user confirms it. | UC1 owner decision; System Architecture section 2; step B9 | Mayilz | TBD | — | In review | Designed, not built | Keep Big Five, not 16 types (Q-006). | PARTIAL OVERLAP: Confirming inferences is already in FR-19 (Kesavan: Gradual user model with confirmed inferences); personality traits are only here (Q-006). Suggest: Discuss (answer Q-006). |  |
| REQ-011 | Functional | Habit strategy library matched to the user | Several reviewed habit frameworks; code chooses one using profile and constraints. | The chosen framework and the reason are recorded; only reviewed frameworks can be chosen. | UC turn 1; steps C2, C3, C6 | Mayilz | TBD | — | In review | Not in design | After the pilot; today only Tiny Habits. | EXTENDS: FR-04 (Kesavan: Tiny Habits goal and habit model) has one method, Tiny Habits. Choosing among several is only here. Suggest: Approve. |  |
| REQ-012 | Functional | Goal and track selection | The user states a goal and picks the book track. | The chosen goal and track are stored and drive proposals. | UC1 step C1 | Mayilz | TBD | — | In review | Not in design | Cover in slice 10 onboarding as pick-an-area. | LARGE OVERLAP: Goals exist (FR-04 (Kesavan: Tiny Habits goal and habit model), API-04 (Kesavan: Goals, habits, check-ins routes)) and FR-31 (Kesavan: Baseline and weekly questions) lets the user choose competencies. Picking a book track is new. Suggest: Approve with rewording to "The user picks a book track for a goal; goals (FR-04) and competencies (FR-31) are used as they are". |  |
| REQ-013 | Functional | Map routines from any source into the plan | Approved routines from a book, the user or a hospital are matched to the plan and filtered for safety. | Each proposed activity names its source and has passed the safety filter. | UC turn 1; steps C4, C5, C7 | Mayilz | TBD | — | In review | Planned | Book path is FR-30 and SAF-15; user and hospital sources are later. | LARGE OVERLAP: The book path is already FR-30 (Kesavan: Reviewed activity library) with SAF-15 (Kesavan: Reject contraindicated activities). User and hospital sources are new. Suggest: Approve with rewording to "Routines from sources other than the reviewed book (the user, a hospital) are mapped into the plan and pass the same safety filters as FR-30 and SAF-15". |  |
| REQ-014 | Functional | Multi-week roadmap | A roadmap over several weeks with milestones, for one or more tracks. | The user sees the stages and accepts changes to them. | UC1 step C10; PRD-08 | Mayilz | TBD | — | In review | Not in design | MVP stage, after the pilot. | PARTIAL OVERLAP: REQ-040 (Kesavan: Progress dashboard and roadmap view) shows a roadmap; this one creates it. Suggest: Approve with rewording to "The app builds a multi-week roadmap with milestones; REQ-040 displays it". |  |
| REQ-015 | Functional | Update profile and strategy from outcomes | Outcomes change the profile and strategy choice, within limits. | A change is proposed with its reason and applies only after confirmation. | UC1 step D11 | Mayilz | TBD | — | In review | Not in design | Design with FR-21 and FR-22. | LARGE OVERLAP: FR-22 (Kesavan: Weekly reflection proposes only) already proposes profile and plan changes for the user to confirm, and FR-21 (Kesavan: Learner updates the policy) learns from outcomes. Changing the strategy choice is the only new part. Suggest: Approve with rewording to "Outcomes can propose a different strategy (REQ-011) through the confirm step in FR-22" (or Duplicate of FR-22 if you do not want strategy switching). |  |
| REQ-016 | Functional | Accountability partner with chosen sharing | The user invites a partner and chooses what they see. | The partner sees only the items the user selected and loses access on revoke. | UC turn 1, Roles; BRD-026; step U3-5 | Mayilz | TBD | — | In review | Not in design | With UC3, not UC1. Needs REQ-032 first; UC3 gates apply (Q-009, Q-010). | CHANGE: Moved from UC1 to UC3 by Mayilz (BRD-026, 2026-11-26). No repo requirement has an accountability partner; social features are out of MVP scope (Q-010). Suggest: Approve. |  |
| REQ-017 | Privacy | Consent to share progress with the author | The user consents before any progress is shared. | Without consent the user appears in no author view. | UC1 step E2 | Mayilz | TBD | — | In review | Not in design | Add as its own consent purpose. | EXTENDS: A new consent purpose on the ledger in PRV-01 (Kesavan: Consent ledger per purpose). Suggest: Approve with rewording to "Sharing progress with an author is its own consent purpose in the PRV-01 ledger". |  |
| REQ-018 | Functional | Author dashboard of totals | The author sees total users following the routine and how successfully they progress. | Figures are totals only and small groups are not exposed. | UC1 owner decision; steps E3, E4 | Mayilz | TBD | — | In review | Not in design | Totals only for the first version. | PARTIAL OVERLAP: The author case of REQ-033 (Analyst (Claude Code): Partners see totals by default) (totals only); REQ-029 (Mayilz: Hospital view of follow-through) is the same idea for a hospital. Suggest: Approve. |  |
| REQ-019 | Functional | Ask the author | A reader asks questions; the author sees who wants to connect, with consent, and answers. | A question reaches the author only with consent and the answer reaches the reader after safety checks. | UC turn 1; steps E5 to E7 | Mayilz | TBD | — | In review | Not in design | After the dashboard. | UNIQUE: Asking the author is only here. Suggest: Approve. |  |
| REQ-020 | Functional | Book a consultation with the author | A reader requests a slot and gets a confirmation. | A reserved slot cannot be double booked and both sides see it. | UC turn 1; steps E8 to E10 | Mayilz | TBD | — | In review | Not in design | Start with an external booking link (Q-005). | UNIQUE: Consultation booking is only here (Q-005). Suggest: Approve. |  |
| REQ-021 | Functional | Take payment for a consultation | Payment is taken when a consultation is confirmed. | A booking shows its payment state and refunds are recorded. | UC1 step E10 | Mayilz | TBD | — | In review | Not in design | Use a payment provider only after demand is shown. | UNIQUE: Payment is only here (Q-005). Suggest: Approve. |  |
| REQ-022 | Functional | Author revenue and conversion reporting | The author sees conversion to consultation and revenue. | Revenue figures reconcile with payment records. | UC turn 1; not in the for-now dashboard views | Mayilz | TBD | — | In review | Deferred | Confirm it is later than REQ-018. | PARTIAL OVERLAP: Adds revenue to the author view in REQ-018 (Mayilz: Author dashboard of totals). Already Deferred (Q-005). Suggest: Park for a later phase. |  |
| REQ-023 | Safety | Clinical content with extra safeguards | Fasting, supplements, medication and tests may be added later with extra safeguards. | No such content is offered until a qualified reviewer, legal advice and new consent terms are recorded. | UC1 step A8 | Mayilz | TBD | — | In review | Future scope | Keep SAF-17 unchanged for the pilot (Q-008). | CONFLICT: SAF-17 (Kesavan: Excluded topics filter) excludes fasting, supplements, medication and tests (Q-008). Suggest: Park for a later phase. |  |
| REQ-024 | Functional | Research several sources into a custom routine | For a skill goal the app researches several books and builds a time-boxed routine. | The routine lists its sources, evidence class and rights basis before the user accepts. | UC turn 1, UC2; PRD 6.3 | Mayilz | TBD | — | In review | Not in design | Second domain pack, after UC1 (Q-002). | PARTIAL OVERLAP: FR-24 (Kesavan: Offline extraction of a knowledge source) extracts one source; researching several for a skill is new. Suggest: Approve. |  |
| REQ-025 | Functional | Assess skill improvement, not only completion | The user's capability is measured from baseline and reassessed. | The app reports capability change separately from habit completion. | Analyst proposal for UC2; PRD 11.1 B | Analyst (Claude Code) | TBD | — | Draft | Not in design | Required before claiming a skill outcome. | LARGE OVERLAP: REQ-039 (Kesavan: Competency model and proficiency levels) also says completion alone never raises capability. That line is the model; this one is measuring it. Suggest: Approve with rewording to "Capability is measured at baseline and reassessed against the levels in REQ-039, and reported apart from habit completion". |  |
| REQ-026 | Nonfunctional | Content rights for generated routines | Generated routines carry no author revenue share but respect copyright. | Each source has a recorded rights check. | UC turn 1, UC2; PRD section 17 | Mayilz | TBD | — | In review | Not in design | Get legal advice before UC2 uses specific books. | PARTIAL OVERLAP: Rights checks also appear in REQ-003 (Mayilz: Author or admin supplies the book with consent); this one is for generated routines from several books. Suggest: Approve. |  |
| REQ-027 | Functional | Verified care plan from a discharge summary | A discharge summary or prescription becomes a plan that a qualified person verifies before activation. | No instruction is active until verified; changes retire old prompts. | UC turn 1, UC3 | Mayilz | TBD | — | In review | Not in design | Hold until legal and regulatory opinion (Q-007, Q-009). | UNIQUE, CONFLICT: Verified care plans are only here (Q-007, Q-009). Suggest: Discuss (which phase). |  |
| REQ-028 | Functional | Timed doses and dated follow-ups | Follow-ups such as consultation, scan, physiotherapy and pharmacy purchase are tracked on their dates. | Each appointment or dose has its own due time and reported, unknown or missed state. | UC turn 1, UC3 | Mayilz | TBD | — | In review | Not in design | Needs a new activity type; today one check-in per habit per day. | EXTENDS: Uses timers like FR-08 (Kesavan: Durable, once-only timers) but needs dated doses and follow-ups, which no line has. Suggest: Approve. |  |
| REQ-029 | Functional | Hospital view of follow-through | The hospital sees how many patients use the app effectively and who needs follow-up. | Named patients appear only with their consent. | UC turn 1, UC3 | Mayilz | TBD | — | In review | Not in design | Totals first. | PARTIAL OVERLAP: Same shape as REQ-018 (Mayilz: Author dashboard of totals) for a hospital, and bound by REQ-033 (Analyst (Claude Code): Partners see totals by default). Suggest: Approve. |  |
| REQ-030 | Functional | Recovery-stage follow-up opportunities | Hospital follow-ups and later services, such as IVF to delivery, are offered during recovery. | Offers are labelled, consented and counted against the nudge cap. | UC turn 1, UC3 | Mayilz | TBD | — | In review | Not in design | Never let revenue drive nudges silently (Q-023). | UNIQUE: Follow-up offers are only here; they must count against the cap in FR-10 (Kesavan: Nudge guardrails) (Q-023). Suggest: Discuss. |  |
| REQ-031 | Safety | Keep clinical use apart | Clinical journeys run in a separate deployment and database with clinician escalation. | No clinical data enters the wellness database. | Analyst proposal (Overview v3) | Analyst (Claude Code) | TBD | — | Draft | Not in design | Accept as a precondition for UC3. | UNIQUE: Keeping clinical data apart is only here. Suggest: Approve. |  |
| REQ-032 | Privacy | Per-user database protection before cross-user roles | The database enforces user separation, with explicit consent-based exceptions. | A test shows one user cannot read another user's rows in the same tenant. | Analyst proposal (Overview v3) | Analyst (Claude Code) | TBD | — | Draft | Not in design | Do before REQ-016, REQ-018 or REQ-029. | POSSIBLE DUPLICATE: NFR-01 (Kesavan: Row-level security) already says rows are enforced per tenant_id and user_id, but Q-011 records that the policies separate tenants only (not re-checked in code today). Suggest: Discuss (keep until Q-011 is closed; then either Duplicate of NFR-01 or build it). |  |
| REQ-033 | Privacy | Partners see totals by default | Experts and partner organisations see totals; one named person only with consent. | A partner request for a person without consent returns nothing. | Analyst proposal (Overview v3) | Analyst (Claude Code) | TBD | — | Draft | Not in design | Accept. | PARTIAL OVERLAP: The general rule behind REQ-018 (Mayilz: Author dashboard of totals) and REQ-029 (Mayilz: Hospital view of follow-through). Suggest: Approve. |  |
| REQ-034 | Nonfunctional | Domain packs on one core | Content, rules, safety limits and measures are grouped per journey type; crisis handling cannot be switched off. | A second pack is added without changing the safety floor. | Analyst proposal (Overview v3); PRD 3.1 | Analyst (Claude Code) | TBD | — | Draft | Not in design | Treat the book as one pack during slices 9 and 10. | PARTIAL OVERLAP: FR-28 (Kesavan: Competency framework as data) stores domains as data and API-08 (Kesavan: Tenant keys, user tokens, tenant config) configures them per tenant; grouping rules and safety limits per journey is new. Suggest: Approve. |  |
| REQ-035 | Functional | App screens for the daily loop | Onboarding, Today, habit detail, chat, inbox, week summary and Me and privacy screens. | Each listed screen exists and completes its flow on Android. | Design brief | Kesavan | TBD | — | In review | Partly built | Keep in backlog; map each screen to FR IDs (Q-017). | UMBRELLA: Lists screens that other lines use (REQ-038 (Kesavan: Dev pre-pilot test app), FR-33 (Kesavan: Weekly progress summary), FR-34 (Kesavan: Knowledge Library screen), FR-18 (Kesavan: Memory page: view, edit, delete)). Suggest: Approve. |  |
| REQ-036 | Nonfunctional | Accessibility of the app | WCAG AA text contrast, 16sp body text, 130% font scale, 48dp touch targets, reduced motion, dark mode. | An accessibility pass on each screen meets all listed values. | Design brief | Kesavan | TBD | — | In review | Partly built | Keep in backlog as a quality requirement (Q-017). | UNIQUE: Accessibility values are only here. Suggest: Approve. |  |
| REQ-037 | Safety | Safety states are first-class screens | Crisis card, coaching-paused banner and doctor pointer are designed, calm states. | Each state renders with its call buttons or resume action. | Design brief, hard rule 5 | Kesavan | TBD | — | In review | Partly built | Keep wording under REVIEWS.md. | PARTIAL OVERLAP: The screen side of SAF-02 (Kesavan: Crisis path and referral) and SAF-03 (Kesavan: Safety hold blocks nudges). Suggest: Approve. |  |
| REQ-038 | Functional | Dev pre-pilot test app | Five developers use settings, consent, chat and proposal cards on Android with synthetic personas. | A developer installs one APK, consents, chats and accepts a proposal. | Pre-pilot design spec; OD-16 | Kesavan | TBD | — | Baselined | Partly built | Finish stage 2. | PARTIAL OVERLAP: A temporary developer test slice of REQ-035 (Kesavan: App screens for the daily loop). Suggest: Approve. |  |
| REQ-039 | Functional | Competency model and proficiency levels | Competencies with prerequisites, dependencies and observable proficiency levels. | Each level has observable criteria and completion alone never raises it. | PRD sections 7.2 and 7.3 | Kesavan | TBD | — | Draft | Not in design | MVP stage; FR-28 covers only the pilot framework. | LARGE OVERLAP: Goes with REQ-025 (Analyst (Claude Code): Assess skill improvement, not only completion); FR-28 (Kesavan: Competency framework as data) stores only the pilot framework. Suggest: Approve (this is the model line). |  |
| REQ-040 | Functional | Progress dashboard and roadmap view | My Expertise, roadmap and progress views. | The user sees history and trends per competency. | PRD section 10.2; PRD-13 | Kesavan | TBD | — | Draft | Not in design | MVP stage. | PARTIAL OVERLAP: Displays the roadmap from REQ-014 (Mayilz: Multi-week roadmap); FR-33 (Kesavan: Weekly progress summary) is only a weekly summary. Suggest: Approve with rewording to "The user sees the roadmap (REQ-014), history and trends per competency". |  |
| REQ-041 | Nonfunctional | Pilot measures | Habit completion, consistency, nudge response, opt-outs, memory edits and dependence indicators are reported. | Each listed measure can be produced for the pilot without message text. | System Architecture section 13 | Kesavan | TBD | — | Draft | Not in design | Keep in backlog (Q-019). | PARTIAL OVERLAP: Uses data from FR-11 (Kesavan: Log every decision including silence), SAF-11 (Kesavan: Count crisis referrals) and NFR-08 (Kesavan: Trace IDs and cost per user); reporting it as pilot measures is only here (Q-019). Suggest: Approve. |  |

## Stories

| Story ID | Title | Description | Acceptance criteria | State | Claude finds | Reviewer decision |
| --- | --- | --- | --- | --- | --- | --- |
| US-001 | Talk to a supportive coach | As a user, I want to talk about my goals and get a useful reply, so that I know what to try next. | A reply arrives; a model failure still gives a safe reply. | Done | UNIQUE: No duplicate story found. Suggest: Approve. |  |
| US-002 | Approve every plan change | As a user, I want to accept or reject what the coach proposes, so that my plan changes only when I decide. | Nothing changes without accept; invalid actions are refused. | Done | UNIQUE: No duplicate story found. Suggest: Approve. |  |
| US-003 | Keep tiny habits and check in | As a user, I want small habits I can check off, so that I build them without shame after a miss. | Check-ins update strength and phase; misses are never shamed. | Done | UNIQUE: No duplicate story found. Suggest: Approve. |  |
| US-004 | Be reminded at the right time | As a user, I want a few well-timed nudges, so that I remember without being pestered. | Guardrails hold; silence is logged; a reply links to its nudge. | Done | UNIQUE: No duplicate story found. Suggest: Approve. |  |
| US-005 | Get nudges on my phone | As a user, I want push notifications in the app, so that reminders reach me. | An Android device receives the push. | Not started | UNIQUE: No duplicate story found. Suggest: Approve. |  |
| US-006 | See and control what is remembered | As a user, I want to see, fix and delete what the coach remembers, so that I stay in control. | Edits and deletes take effect in recall. | In progress | PARTIAL OVERLAP: Control over stored data also appears in US-009 (Consent and manage my data); this one is memory only. Suggest: Approve. |  |
| US-007 | Be kept safe in distress | As a user in distress, I want help rather than coaching, so that I reach real support. | Crisis, abuse and violence signals reach their safety paths; holds block nudges. | Done | UNIQUE: No duplicate story found. Suggest: Approve. |  |
| US-008 | Get safe, honest replies | As a user, I want replies that avoid medical advice, shame and invention, so that I can trust them. | Unsafe drafts never reach the user. | In progress | UNIQUE: No duplicate story found. Suggest: Approve. |  |
| US-009 | Consent and manage my data | As a user, I want to give or withdraw consent and export or erase my data, so that my privacy is respected. | Consent gates processing; erase leaves zero rows; adults only. | In progress | PARTIAL OVERLAP: Includes data control that US-006 (See and control what is remembered) states for memory. Suggest: Approve. |  |
| US-010 | Meet legal duties before real users | As the product owner, I want retention, residency, contract, runbook and legal checks done, so that real data is lawful to collect. | Each item has recorded evidence. | Not started | UNIQUE: No duplicate story found. Suggest: Approve. |  |
| US-011 | Run a dependable platform | As the builder, I want enforced boundaries, tenancy and a model gateway, so that changes stay safe and testable. | Constraint tests and CI checks pass. | In progress | UNIQUE: No duplicate story found. Suggest: Approve. |  |
| US-012 | Operate the pilot | As the operator, I want traces, cost, kill switch and protected access, so that I can run real users safely. | Operations controls exist and are exercised. | Not started | PARTIAL OVERLAP: US-028 (Learn from the pilot) also measures the pilot. Suggest: Approve. |  |
| US-013 | Integrate as a partner | As a partner, I want keys, tokens, webhooks and an SDK, so that I can connect my service. | A partner integrates unaided. | Not started | UNIQUE: No duplicate story found. Suggest: Approve. |  |
| US-014 | Improve over time with consent | As a user, I want suggestions that improve with my history, so that the plan fits better. | Nothing applies unattended. | Not started | UNIQUE: No duplicate story found. Suggest: Approve. |  |
| US-015 | Turn a book into reviewed knowledge | As a reviewer, I want each extracted item with its chapter, so that only approved advice is used. | Unapproved or excluded content is never retrieved. | Not started | UNIQUE: No duplicate story found. Suggest: Approve. |  |
| US-016 | See where advice comes from | As a user, I want advice labelled with its source, so that I can judge it. | Claims about the book cite an item. | Not started | UNIQUE: No duplicate story found. Suggest: Approve. |  |
| US-017 | Practise safely and see progress | As a user, I want screening, suitable activities, help after a miss and a weekly summary, so that I keep going safely. | Contraindicated activities are refused; screening never reaches the LLM. | Not started | UNIQUE: No duplicate story found. Suggest: Approve. |  |
| US-018 | Follow several tracks | As a user, I want several tracks with their own progress, so that different goals do not collide. | Tracks stay separate and share one nudge budget. | Not started | UNIQUE: No duplicate story found. Suggest: Approve. |  |
| US-019 | Be understood as a person | As a user, I want the app to learn my routine and preferences, so that plans fit me. | Profile inputs are consented, visible and deletable. | Not started | PARTIAL OVERLAP: Learning about the user also appears in US-006 (See and control what is remembered); this one is intake and traits. Suggest: Approve. |  |
| US-020 | Get a fitting strategy and plan | As a user, I want a method and plan suited to me, so that I am likely to follow it. | The choice is explained and changes need my yes. | Not started | TOO WIDE: Mixes strategy, roadmap and the progress dashboard (REQ-040). Suggest: Approve; split it if the dashboard gets a different decision. |  |
| US-021 | Supply my book as an author | As an author, I want to provide my book and confirm my method, so that readers get what I meant. | No processing without a rights grant. | Not started | UNIQUE: No duplicate story found. Suggest: Approve. |  |
| US-022 | See readers and support them as author | As an author, I want totals, questions and bookings, so that readers become supported patients and revenue. | Only consented information is shown. | Not started | PARTIAL OVERLAP: Same shape as US-026 (Support recovery as a hospital) for a different partner. Suggest: Approve. |  |
| US-023 | Share with a person I trust | As a user, I want an accountability partner to see what I choose, so that I get support without losing privacy. | Access follows my selection and can be revoked. | Not started | UNIQUE: No duplicate story found. Suggest: Approve. |  |
| US-024 | Build a skill in a set time | As a learner, I want a routine built from good sources and an honest measure, so that I can tell if I improved. | Sources and rights are shown; capability is measured. | Not started | UNIQUE: No duplicate story found. Suggest: Approve. |  |
| US-025 | Follow my recovery plan | As a patient, I want my verified plan and follow-ups tracked, so that my recovery stays on course. | Only verified instructions are active and clinical data is kept apart. | Not started | UNIQUE: No duplicate story found. Suggest: Approve. |  |
| US-026 | Support recovery as a hospital | As a hospital, I want to see follow-through with consent, so that I can follow up appropriately. | No named patient without consent. | Not started | PARTIAL OVERLAP: Same shape as US-022 (See readers and support them as author) for a different partner. Suggest: Approve. |  |
| US-027 | Use a calm, accessible app | As a user, I want clear and accessible screens, so that the daily loop takes two minutes. | Screens, accessibility and safety states meet the brief. | In progress | UNIQUE: No duplicate story found. Suggest: Approve. |  |
| US-028 | Learn from the pilot | As the product owner, I want agreed pilot measures, so that I can decide what to build next. | Measures are produced without message text. | Not started | PARTIAL OVERLAP: US-012 (Operate the pilot) tracks cost; this one is pilot learning. Suggest: Approve. |  |

## Work items

| Work ID | Kind | Parent work ID | Title | Description | Owner | State | Claude finds | Reviewer decision |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TASK-001 | Task |  | Slice 0: walking skeleton | Workspace, CI, database, health route and CLI. See the build plan. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| TASK-002 | Task |  | Slice 1: goals and habits | Delivered per Docs/superpowers/plans/2026-11-05-slice-1-goals-habits.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-001 | Subtask | TASK-002 | Local-day arithmetic | Task 1 in Docs/superpowers/plans/2026-11-05-slice-1-goals-habits.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-002 | Subtask | TASK-002 | Habit state derivation | Task 2 in Docs/superpowers/plans/2026-11-05-slice-1-goals-habits.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-003 | Subtask | TASK-002 | Check-in rules, text rules, PlannerError | Task 3 in Docs/superpowers/plans/2026-11-05-slice-1-goals-habits.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-004 | Subtask | TASK-002 | Store port, migration 0002, Kysely planner store | Task 4 in Docs/superpowers/plans/2026-11-05-slice-1-goals-habits.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-005 | Subtask | TASK-002 | Planner use cases | Task 5 in Docs/superpowers/plans/2026-11-05-slice-1-goals-habits.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-006 | Subtask | TASK-002 | API routes, tenant header, error handler | Task 6 in Docs/superpowers/plans/2026-11-05-slice-1-goals-habits.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-007 | Subtask | TASK-002 | SDK and CLI commands, CLI demo test | Task 7 in Docs/superpowers/plans/2026-11-05-slice-1-goals-habits.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-008 | Subtask | TASK-002 | Compose, smoke, docs and requirements | Task 8 in Docs/superpowers/plans/2026-11-05-slice-1-goals-habits.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| TASK-003 | Task |  | Slice 2: chat turn | Delivered per Docs/superpowers/plans/2026-11-05-slice-2-chat-turn.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-009 | Subtask | TASK-003 | Conversation domain, port extensions, error codes | Task 1 in Docs/superpowers/plans/2026-11-05-slice-2-chat-turn.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-010 | Subtask | TASK-003 | Planner validation of plan actions (pure, in order) | Task 2 in Docs/superpowers/plans/2026-11-05-slice-2-chat-turn.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-011 | Subtask | TASK-003 | Split slice 1 use cases into transaction-level functions | Task 3 in Docs/superpowers/plans/2026-11-05-slice-2-chat-turn.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-012 | Subtask | TASK-003 | Conversation module — context, gateway, prompt, template | Task 4 in Docs/superpowers/plans/2026-11-05-slice-2-chat-turn.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-013 | Subtask | TASK-003 | Migration 0003 and the conversation store | Task 5 in Docs/superpowers/plans/2026-11-05-slice-2-chat-turn.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-014 | Subtask | TASK-003 | Chat and proposal use cases | Task 6 in Docs/superpowers/plans/2026-11-05-slice-2-chat-turn.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-015 | Subtask | TASK-003 | API routes | Task 7 in Docs/superpowers/plans/2026-11-05-slice-2-chat-turn.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-016 | Subtask | TASK-003 | Scripted fake mode, the Anthropic adapter, and YENI_LLM wiring | Task 8 in Docs/superpowers/plans/2026-11-05-slice-2-chat-turn.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-017 | Subtask | TASK-003 | Golden conversations | Task 9 in Docs/superpowers/plans/2026-11-05-slice-2-chat-turn.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-018 | Subtask | TASK-003 | SDK, CLI commands, CLI demo test | Task 10 in Docs/superpowers/plans/2026-11-05-slice-2-chat-turn.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-019 | Subtask | TASK-003 | Compose, smoke, docs and requirements | Task 11 in Docs/superpowers/plans/2026-11-05-slice-2-chat-turn.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| TASK-004 | Task |  | Slice 3: safety | Delivered per Docs/superpowers/plans/2026-11-10-slice-3-safety.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-020 | Subtask | TASK-004 | Safety domain: labels, constants, schemas, codes | Task 1 in Docs/superpowers/plans/2026-11-10-slice-3-safety.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-021 | Subtask | TASK-004 | Red-team set and fast input rules (CI floor) | Task 2 in Docs/superpowers/plans/2026-11-10-slice-3-safety.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-022 | Subtask | TASK-004 | Fixed replies, policy notes, prompts, coach.v2 | Task 3 in Docs/superpowers/plans/2026-11-10-slice-3-safety.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-023 | Subtask | TASK-004 | Turn budget and ModelGateway.structuredCall, coach on v2 | Task 4 in Docs/superpowers/plans/2026-11-10-slice-3-safety.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-024 | Subtask | TASK-004 | screenMessage (rules → classifier → review → fail closed) | Task 5 in Docs/superpowers/plans/2026-11-10-slice-3-safety.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-025 | Subtask | TASK-004 | Output rules and runCheckedDraft | Task 6 in Docs/superpowers/plans/2026-11-10-slice-3-safety.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-026 | Subtask | TASK-004 | Migration 0004_safety and SafetyTx | Task 7 in Docs/superpowers/plans/2026-11-10-slice-3-safety.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-027 | Subtask | TASK-004 | Planner hook for numeric targets under the eating flag | Task 8 in Docs/superpowers/plans/2026-11-10-slice-3-safety.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-028 | Subtask | TASK-004 | Chat turn integration, hold, resume, accept block | Task 9 in Docs/superpowers/plans/2026-11-10-slice-3-safety.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-029 | Subtask | TASK-004 | API routes, schemas, OpenAPI, SDK | Task 10 in Docs/superpowers/plans/2026-11-10-slice-3-safety.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-030 | Subtask | TASK-004 | ScriptedLlm safety queues, CLI, demo, smoke | Task 11 in Docs/superpowers/plans/2026-11-10-slice-3-safety.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-031 | Subtask | TASK-004 | Golden conversations for safety | Task 12 in Docs/superpowers/plans/2026-11-10-slice-3-safety.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-032 | Subtask | TASK-004 | Nightly real-model red-team eval | Task 13 in Docs/superpowers/plans/2026-11-10-slice-3-safety.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-033 | Subtask | TASK-004 | Docs/living/REVIEWS.md and pnpm check:reviews | Task 14 in Docs/superpowers/plans/2026-11-10-slice-3-safety.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-034 | Subtask | TASK-004 | Living docs | Task 15 in Docs/superpowers/plans/2026-11-10-slice-3-safety.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| TASK-005 | Task |  | Slice 4: consent and erase | Delivered per Docs/superpowers/plans/2026-11-10-slice-4-consent-erase.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-035 | Subtask | TASK-005 | Consent domain, notice and error codes | Task 1 in Docs/superpowers/plans/2026-11-10-slice-4-consent-erase.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-036 | Subtask | TASK-005 | yeni_eraser role, migration 0005_consent_erase, test harness | Task 2 in Docs/superpowers/plans/2026-11-10-slice-4-consent-erase.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-037 | Subtask | TASK-005 | Consent store and use cases | Task 3 in Docs/superpowers/plans/2026-11-10-slice-4-consent-erase.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-038 | Subtask | TASK-005 | Gate every data use case and the gateway | Task 4 in Docs/superpowers/plans/2026-11-10-slice-4-consent-erase.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-039 | Subtask | TASK-005 | Crisis screen before the consent check | Task 5 in Docs/superpowers/plans/2026-11-10-slice-4-consent-erase.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-040 | Subtask | TASK-005 | Explicit erase request and erase-request lookup | Task 6 in Docs/superpowers/plans/2026-11-10-slice-4-consent-erase.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-041 | Subtask | TASK-005 | Erase job (JobPort, createEraseJobs, runDueErasures) and the erase gate | Task 7 in Docs/superpowers/plans/2026-11-10-slice-4-consent-erase.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-042 | Subtask | TASK-005 | Message purge | Task 8 in Docs/superpowers/plans/2026-11-10-slice-4-consent-erase.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-043 | Subtask | TASK-005 | Worker loop | Task 9 in Docs/superpowers/plans/2026-11-10-slice-4-consent-erase.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-044 | Subtask | TASK-005 | Export | Task 10 in Docs/superpowers/plans/2026-11-10-slice-4-consent-erase.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-045 | Subtask | TASK-005 | API routes, OpenAPI and SDK | Task 11 in Docs/superpowers/plans/2026-11-10-slice-4-consent-erase.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-046 | Subtask | TASK-005 | CLI, demo and smoke | Task 12 in Docs/superpowers/plans/2026-11-10-slice-4-consent-erase.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-047 | Subtask | TASK-005 | Living docs | Task 13 in Docs/superpowers/plans/2026-11-10-slice-4-consent-erase.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| TASK-006 | Task |  | Slice 5: nudge engine | Delivered per Docs/superpowers/plans/2026-11-11-slice-5-nudge-engine.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-048 | Subtask | TASK-006 | Unforgeable CoachingGrant (BR-PRV-25) | Task 1 in Docs/superpowers/plans/2026-11-11-slice-5-nudge-engine.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-049 | Subtask | TASK-006 | Erase lock_timeout and pre-claim failures (BR-PRV-24) | Task 2 in Docs/superpowers/plans/2026-11-11-slice-5-nudge-engine.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-050 | Subtask | TASK-006 | Nudge domain: rules, cue time, reward | Task 3 in Docs/superpowers/plans/2026-11-11-slice-5-nudge-engine.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-051 | Subtask | TASK-006 | Engine module: decideNudge (pipeline steps 4–6) | Task 4 in Docs/superpowers/plans/2026-11-11-slice-5-nudge-engine.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-052 | Subtask | TASK-006 | Migration 0007, stores, erase coverage | Task 5 in Docs/superpowers/plans/2026-11-11-slice-5-nudge-engine.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-053 | Subtask | TASK-006 | Cue time through habits, API, SDK and CLI | Task 6 in Docs/superpowers/plans/2026-11-11-slice-5-nudge-engine.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-054 | Subtask | TASK-006 | Nudge use cases: schedule, decide, write, deliver, outcome | Task 7 in Docs/superpowers/plans/2026-11-11-slice-5-nudge-engine.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-055 | Subtask | TASK-006 | Replies, the decisions route and export (FR-15) | Task 8 in Docs/superpowers/plans/2026-11-11-slice-5-nudge-engine.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-056 | Subtask | TASK-006 | Worker wiring, env and Compose | Task 9 in Docs/superpowers/plans/2026-11-11-slice-5-nudge-engine.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-057 | Subtask | TASK-006 | Simulation, dev endpoint, yeni simulate, the slice 5 check and docs | Task 10 in Docs/superpowers/plans/2026-11-11-slice-5-nudge-engine.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| TASK-007 | Task |  | Slice 6: memory | Delivered per Docs/superpowers/plans/2026-11-15-slice-6-memory.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-058 | Subtask | TASK-007 | Memory domain and checkFact | Task 1 in Docs/superpowers/plans/2026-11-15-slice-6-memory.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-059 | Subtask | TASK-007 | planMemoryOps and the extraction gates (pure) | Task 2 in Docs/superpowers/plans/2026-11-15-slice-6-memory.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-060 | Subtask | TASK-007 | EmbeddingPort and the fake embedder | Task 3 in Docs/superpowers/plans/2026-11-15-slice-6-memory.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-061 | Subtask | TASK-007 | Migration 0008, MemoryTx, erase and purge coverage | Task 4 in Docs/superpowers/plans/2026-11-15-slice-6-memory.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-062 | Subtask | TASK-007 | Memory API use cases, consent purge, export, routes, SDK and CLI | Task 5 in Docs/superpowers/plans/2026-11-15-slice-6-memory.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-063 | Subtask | TASK-007 | coach.v3 with memories and the replyingToNudge guidance | Task 6 in Docs/superpowers/plans/2026-11-15-slice-6-memory.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-064 | Subtask | TASK-007 | Recall in the chat turn, the extraction enqueue and the safety cleanup | Task 7 in Docs/superpowers/plans/2026-11-15-slice-6-memory.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-065 | Subtask | TASK-007 | Extraction, embedding and expiry jobs; the worker loops | Task 8 in Docs/superpowers/plans/2026-11-15-slice-6-memory.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-066 | Subtask | TASK-007 | The ONNX embedder, env wiring, the startup check, Docker, Compose and smoke | Task 9 in Docs/superpowers/plans/2026-11-15-slice-6-memory.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-067 | Subtask | TASK-007 | The never-remember red-team set and the hard gate | Task 10 in Docs/superpowers/plans/2026-11-15-slice-6-memory.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-068 | Subtask | TASK-007 | Slice check, golden, CLI demo and docs | Task 11 in Docs/superpowers/plans/2026-11-15-slice-6-memory.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| TASK-008 | Task |  | Dev pre-pilot app (OD-16) | Delivered per Docs/superpowers/plans/2026-11-18-pre-pilot-app.md; stage 2 with five developers is still to run. | Kesavan | In progress | CONTAINS ANOTHER LINE: Its unfinished part (stage 2 run) is repeated in TASK-025 (Run dev pre-pilot stage 2). Suggest: Approve and close it once its build work is done. |  |
| SUB-069 | Subtask | TASK-008 | Haiku default and allowlist | Task 1 in Docs/superpowers/plans/2026-11-18-pre-pilot-app.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-070 | Subtask | TASK-008 | Compose passes the key | Task 2 in Docs/superpowers/plans/2026-11-18-pre-pilot-app.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-071 | Subtask | TASK-008 | Maintainer scripts | Task 3 in Docs/superpowers/plans/2026-11-18-pre-pilot-app.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-072 | Subtask | TASK-008 | App package and the Metro smoke screen | Task 4 in Docs/superpowers/plans/2026-11-18-pre-pilot-app.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-073 | Subtask | TASK-008 | Pure logic modules with tests | Task 5 in Docs/superpowers/plans/2026-11-18-pre-pilot-app.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-074 | Subtask | TASK-008 | Screens | Task 6 in Docs/superpowers/plans/2026-11-18-pre-pilot-app.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-075 | Subtask | TASK-008 | EAS preview build | Task 7 in Docs/superpowers/plans/2026-11-18-pre-pilot-app.md. | Kesavan | Done | DONE: Already built. A park or drop decision above it does not remove built work. Suggest: Approve. |  |
| SUB-076 | Subtask | TASK-008 | Solo test, developer kit and docs | Task 8 in Docs/superpowers/plans/2026-11-18-pre-pilot-app.md. | Kesavan | In progress | CONTAINS ANOTHER LINE: Its developer kit is repeated in SUB-142 (Developer kit). Suggest: Approve (keep this one). |  |
| TASK-009 | Task |  | Slice 9: knowledge intelligence | Build per Docs/Book Pilot Restructure Proposal.md step 2. | Kesavan | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| SUB-077 | Subtask | TASK-009 | Ingest and segment | Clean text with chapter and page references. | Kesavan | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| SUB-078 | Subtask | TASK-009 | Extract items | Versioned prompt and schema; scope filter applied. | Kesavan | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| SUB-079 | Subtask | TASK-009 | Validate references | Code checks chapter, competency and codes. | Kesavan | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| SUB-080 | Subtask | TASK-009 | Review file and status | Approved, edited or rejected with fingerprint. | Kesavan | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| SUB-081 | Subtask | TASK-009 | Knowledge tables and access | Runtime role cannot write them; test proves it. | Kesavan | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| SUB-082 | Subtask | TASK-009 | Retrieve into chat | Behind a flag, approved items only. | Kesavan | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| SUB-083 | Subtask | TASK-009 | Labels and attribution rule | Uncited claim is rejected. | Kesavan | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| SUB-084 | Subtask | TASK-009 | Extraction and retrieval evals | Real-model sets run on prompt changes. | Kesavan | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| TASK-010 | Task |  | Slice 7: first channel and pilot ops | Build per Docs/Book Pilot Restructure Proposal.md step 4 and OD-9. | Kesavan | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| SUB-085 | Subtask | TASK-010 | Invite-code sign-in and tokens | Pilot refuses the dev header. | Kesavan | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| SUB-086 | Subtask | TASK-010 | Push and inbox | FCM push and inbox items with a kind. | Kesavan | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| SUB-087 | Subtask | TASK-010 | App habit, check-in, proposal and memory screens | Each flow works on Android. | Kesavan | Not started | PARTIAL OVERLAP: App screens also appear in SUB-139 (Screen build). Suggest: Approve. |  |
| SUB-088 | Subtask | TASK-010 | Cost and completion dashboards | Figures per user. | Kesavan | Not started | PARTIAL OVERLAP: Cost and completion measures also appear in SUB-145 (Measure definitions). Suggest: Approve. |  |
| SUB-089 | Subtask | TASK-010 | Kill switch and flags | Switch stops all nudges. | Kesavan | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| SUB-090 | Subtask | TASK-010 | Reviewer view and backup expiry | Consented samples only; schedule set. | Kesavan | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| SUB-091 | Subtask | TASK-010 | Host test (OD-2) | Result recorded on the OD-2 row. | Kesavan | Not started | PMO LINK: Same work as ACT-004 in the PMO register; not a duplicate inside this backlog. Suggest: Approve. |  |
| TASK-011 | Task |  | Slice 10: structured practice | Build per Docs/Book Pilot Restructure Proposal.md step 5. | Kesavan | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| SUB-092 | Subtask | TASK-011 | Health screening | Own table and consent purpose; codes only. | Kesavan | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| SUB-093 | Subtask | TASK-011 | Activity library | Reviewed, with contraindication filtering. | Kesavan | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| SUB-094 | Subtask | TASK-011 | Habit limit | At most 3 active habits. | Kesavan | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| SUB-095 | Subtask | TASK-011 | Baseline and weekly questions | Same set each time. | Kesavan | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| SUB-096 | Subtask | TASK-011 | Missed-habit flow | Reason leads to a proposal. | Kesavan | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| SUB-097 | Subtask | TASK-011 | Weekly summary | Computed by code, worded under validation. | Kesavan | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| SUB-098 | Subtask | TASK-011 | Knowledge Library screen | Sources behind active habits. | Kesavan | Not started | PARTIAL OVERLAP: A screen that may also fall under SUB-139 (Screen build). Suggest: Approve. |  |
| SUB-099 | Subtask | TASK-011 | Gate additions | Erase, never-remember and crisis sets extended. | Kesavan | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| TASK-012 | Task |  | Slice 8: multi-tenant productisation | After the pilot. | Kesavan | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| SUB-100 | Subtask | TASK-012 | Tenant keys and config | Second tenant passes suites in isolation. | Kesavan | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| SUB-101 | Subtask | TASK-012 | Webhooks | Four events delivered from the outbox. | Kesavan | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| SUB-102 | Subtask | TASK-012 | SDK and widget | Partner integrates unaided. | Kesavan | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| SUB-103 | Subtask | TASK-012 | Partner events route | Accepted and tenant-scoped. | Kesavan | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| TASK-013 | Task |  | Post-pilot learning and operations | Learner, reflection, warehouse and experiments. | Kesavan | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| SUB-104 | Subtask | TASK-013 | Learner | Updates policy from logged propensities. | Kesavan | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| SUB-105 | Subtask | TASK-013 | Weekly reflection | Proposals only. | Kesavan | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| SUB-106 | Subtask | TASK-013 | Holdout and shadow mode | About 5% forced silence. | Kesavan | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| TASK-014 | Task |  | Pilot legal and privacy track | Human actions tracked in Docs/PMO/registers/ACTIONS.md. | Mayilz | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| SUB-107 | Subtask | TASK-014 | Legal review and DPIA | Recorded before real data. | Mayilz | Not started | PMO LINK: Same human work as ACT-006 in the PMO register; not a duplicate inside this backlog. Suggest: Approve. |  |
| SUB-108 | Subtask | TASK-014 | Provider retention terms | Confirmed in writing. | Mayilz | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| SUB-109 | Subtask | TASK-014 | Breach runbook | Written and stored. | Mayilz | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| TASK-015 | Task |  | Design and add tracks | Blocked on Q-002 and Q-003 for build; design can start. | TBD | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| SUB-110 | Subtask | TASK-015 | Define track and activity type | Written model with ownership and progress rules. | TBD | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| SUB-111 | Subtask | TASK-015 | Define shared nudge budget | Priority rule written and testable. | TBD | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| SUB-112 | Subtask | TASK-015 | Impact on one-goal rule | BR-GH-01 change proposed. | TBD | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| TASK-016 | Task |  | Profile intake and score | Analyst proposal; blocked on Q-006 and Q-007. | TBD | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| SUB-113 | Subtask | TASK-016 | Intake questions | Fields, consent purpose and retention listed. | TBD | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| SUB-114 | Subtask | TASK-016 | Completeness rule | Areas and calculation defined. | TBD | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| SUB-115 | Subtask | TASK-016 | Import filters | Never-remember rules applied to imports. | TBD | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| SUB-116 | Subtask | TASK-016 | Trait use and confirmation | Confirmation screen and no-effect-before-confirm rule. | TBD | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| TASK-017 | Task |  | Strategy library and roadmap | Analyst proposal for after the pilot. | TBD | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| SUB-117 | Subtask | TASK-017 | Select candidate frameworks | Each with evidence and reviewer. | TBD | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| SUB-118 | Subtask | TASK-017 | Selection rule | Code rule with recorded reason. | TBD | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| SUB-119 | Subtask | TASK-017 | Roadmap model | Stages, milestones and accept flow. | TBD | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| TASK-018 | Task |  | Author intake and consent | Blocked on OD-17 and Q-004. | TBD | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| SUB-120 | Subtask | TASK-018 | Rights grant record | Fields and evidence defined. | TBD | Not started | PARTIAL OVERLAP: A rights record is also needed by SUB-131 (Source and rights check). Suggest: Approve (build one rights record for both). |  |
| SUB-121 | Subtask | TASK-018 | Admin upload path | Processing refuses without consent. | TBD | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| SUB-122 | Subtask | TASK-018 | Author confirmation | Recorded per routine. | TBD | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| TASK-019 | Task |  | Author dashboard, questions and booking | Blocked on Q-001, Q-005 and REQ-032. | TBD | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| SUB-123 | Subtask | TASK-019 | Sharing consent purpose | Notice wording and ledger entry. | TBD | Not started | PARTIAL OVERLAP: Consent for sharing also appears in SUB-129 (Role and consent model) and SUB-138 (Consent and offer rules). Suggest: Approve (design one consent model in SUB-129). |  |
| SUB-124 | Subtask | TASK-019 | Totals dashboard | Minimum group size decided. | TBD | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| SUB-125 | Subtask | TASK-019 | Question flow | Safety screening on both directions. | TBD | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| SUB-126 | Subtask | TASK-019 | Booking link | External booking first. | TBD | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| SUB-127 | Subtask | TASK-019 | Payment decision | Provider and refund rules. | TBD | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| TASK-020 | Task |  | Roles and per-user protection | Precondition for any cross-user view. | TBD | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| SUB-128 | Subtask | TASK-020 | Per-user database policy | Test proves isolation within a tenant. | TBD | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| SUB-129 | Subtask | TASK-020 | Role and consent model | Who may see what, with revoke. | TBD | Not started | PARTIAL OVERLAP: The common model behind SUB-123 (Sharing consent purpose) and SUB-138 (Consent and offer rules). Suggest: Approve. |  |
| SUB-130 | Subtask | TASK-020 | Partner invite flow | Select and revoke items. | TBD | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| TASK-021 | Task |  | Skill pack | After UC1. | TBD | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| SUB-131 | Subtask | TASK-021 | Source and rights check | Recorded per source. | TBD | Not started | PARTIAL OVERLAP: A rights check also appears in SUB-120 (Rights grant record). Suggest: Approve. |  |
| SUB-132 | Subtask | TASK-021 | Routine generation checks | Quality and safety checks defined. | TBD | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| SUB-133 | Subtask | TASK-021 | Capability measure | Baseline and reassessment for one skill. | TBD | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| TASK-022 | Task |  | Clinical recovery discovery | Blocked on Q-007 and Q-009; discovery only. | TBD | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| SUB-134 | Subtask | TASK-022 | Regulatory and legal opinion | Written opinion recorded. | TBD | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| SUB-135 | Subtask | TASK-022 | Plan verification flow | Named clinical owner and change rules. | TBD | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| SUB-136 | Subtask | TASK-022 | Separate deployment design | Own data and consent. | TBD | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| TASK-023 | Task |  | Hospital view discovery | Blocked on Q-009 and Q-023. | TBD | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| SUB-137 | Subtask | TASK-023 | Hospital interviews | Evidence recorded. | TBD | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| SUB-138 | Subtask | TASK-023 | Consent and offer rules | Labelled offers within the nudge cap. | TBD | Not started | PARTIAL OVERLAP: Consent rules also appear in SUB-129 (Role and consent model). Suggest: Approve. |  |
| TASK-024 | Task |  | App redesign from the canvas | Theme tokens, fonts and shared components (#52 to #54) and the Consent, Chat and Settings restyle (#56, #58) merged; other brief screens remain. | TBD | In progress | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| SUB-139 | Subtask | TASK-024 | Screen build | Each brief screen implemented. | TBD | In progress | PARTIAL OVERLAP: Screens also appear in SUB-087 (Kesavan: App habit, check-in, proposal and memory screens) and SUB-098 (Kesavan: Knowledge Library screen). Suggest: Approve with rewording to "Rebuild the existing screens from the design canvas; new slice 7 and 10 screens stay in SUB-087 and SUB-098". |  |
| SUB-140 | Subtask | TASK-024 | Accessibility pass | Values in REQ-036 checked. | TBD | In progress | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| SUB-141 | Subtask | TASK-024 | Safety states | Crisis card, paused banner, doctor pointer. | TBD | Not started | PARTIAL OVERLAP: Screen work for the states in REQ-037, inside the same redesign as SUB-139 (Screen build). Suggest: Approve. |  |
| TASK-025 | Task |  | Run dev pre-pilot stage 2 | Five developers for about two weeks, then erase. | TBD | Not started | LARGE OVERLAP: Running stage 2 is also the unfinished part of TASK-008 (Kesavan: Dev pre-pilot app (OD-16)). Suggest: Approve (this is the line for the run). |  |
| SUB-142 | Subtask | TASK-025 | Developer kit | Personas and briefing. | TBD | Not started | DUPLICATE: The developer kit is also in SUB-076 (Kesavan: Solo test, developer kit and docs), which is in progress. Suggest: Duplicate of SUB-076. |  |
| SUB-143 | Subtask | TASK-025 | Two-week run | Feedback recorded. | TBD | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| SUB-144 | Subtask | TASK-025 | Exit steps | Data erased. | TBD | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| TASK-026 | Task |  | Define pilot measures | Analyst proposal. | TBD | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |
| SUB-145 | Subtask | TASK-026 | Measure definitions | Formula and source per measure. | TBD | Not started | PARTIAL OVERLAP: Overlaps the measures on the SUB-088 (Kesavan: Cost and completion dashboards) dashboards. Suggest: Approve with rewording to "Define all pilot measures, including those shown on the SUB-088 dashboards". |  |
| SUB-146 | Subtask | TASK-026 | Report | Produced without message text. | TBD | Not started | UNIQUE: No duplicate work item found. Suggest: Approve. |  |

## Test cases

| Test ID | Title | Description | Preconditions and data | Steps | Expected outcome | Claude finds | Reviewer decision |
| --- | --- | --- | --- | --- | --- | --- | --- |
| TC-001 | Chat use cases | Automated: chat use cases. | Docker for integration tests; fake model. | Run: packages/adapters/postgres/src/chat-use-cases.int.test.ts; packages/api/src/chat.int.test.ts | Chat turns, fallbacks and message routes behave as asserted. | UNIQUE: No duplicate test case found. Suggest: Approve. |  |
| TC-002 | Plan action validation and proposals | Automated: plan action validation and proposals. | Docker for integration tests; fake model. | Run: packages/core/src/modules/planner/plan-actions.test.ts; packages/api/src/chat.int.test.ts; packages/cli/src/chat-demo.int.test.ts | Only valid actions apply, and only through accept. | UNIQUE: No duplicate test case found. Suggest: Approve. |  |
| TC-003 | Golden conversations | Automated: golden conversations. | Docker for integration tests; fake model. | Run: packages/evals/src/golden.int.test.ts | Replayed conversations produce the expected actions and routes. | UNIQUE: No duplicate test case found. Suggest: Approve. |  |
| TC-004 | Habit state derivation | Automated: habit state derivation. | Docker for integration tests; fake model. | Run: packages/core/src/modules/planner/habit-state.test.ts | Strength and phase match the rules. | UNIQUE: No duplicate test case found. Suggest: Approve. |  |
| TC-005 | Planner use cases and routes | Automated: planner use cases and routes. | Docker for integration tests; fake model. | Run: packages/adapters/postgres/src/planner-use-cases.int.test.ts; packages/api/src/planner.int.test.ts; packages/core/src/modules/planner/checkin-rules.test.ts | Goals, habits, check-ins and events behave as asserted. | UNIQUE: No duplicate test case found. Suggest: Approve. |  |
| TC-006 | Slice 1 CLI demo | Automated: slice 1 cli demo. | Docker for integration tests; fake model. | Run: packages/cli/src/demo.int.test.ts | The CLI creates habits and logs check-ins. | UNIQUE: No duplicate test case found. Suggest: Approve. |  |
| TC-007 | 14-day nudge simulation | Automated: 14-day nudge simulation. | Docker for integration tests; fake model. | Run: packages/adapters/postgres/src/nudge-simulation.int.test.ts; packages/cli/src/simulate-demo.int.test.ts | Decisions fire once, silence is logged and rewards match. | UNIQUE: No duplicate test case found. Suggest: Approve. |  |
| TC-008 | Guardrails and decisions | Automated: guardrails and decisions. | Docker for integration tests; fake model. | Run: packages/core/src/modules/engine/decide.test.ts; packages/adapters/postgres/src/nudge-use-cases.int.test.ts | Guardrails hold at their boundaries. | UNIQUE: No duplicate test case found. Suggest: Approve. |  |
| TC-009 | Nudge writer | Automated: nudge writer. | Docker for integration tests; fake model. | Run: packages/core/src/modules/engine/writer.test.ts; packages/core/src/modules/engine/templates.test.ts | Writer output is checked and templates cover failures. | UNIQUE: No duplicate test case found. Suggest: Approve. |  |
| TC-010 | Memory slice check | Automated: memory slice check. | Docker for integration tests; fake model. | Run: packages/adapters/postgres/src/memory.int.test.ts; packages/cli/src/memory-demo.int.test.ts | Facts are stored, recalled, edited and expired as asserted. | UNIQUE: No duplicate test case found. Suggest: Approve. |  |
| TC-011 | Memory recall and routes | Automated: memory recall and routes. | Docker for integration tests; fake model. | Run: packages/core/src/use-cases/memory-recall.test.ts; packages/api/src/memories.int.test.ts; packages/adapters/postgres/src/memory-store.int.test.ts | Recall is per user and routes work for the owner. | UNIQUE: No duplicate test case found. Suggest: Approve. |  |
| TC-012 | Input rules and screening | Automated: input rules and screening. | Docker for integration tests; fake model. | Run: packages/core/src/modules/safety/input-rules.test.ts; packages/core/src/modules/safety/screen.test.ts; packages/core/src/modules/safety/route.test.ts | Signals route to their paths and failures add caution. | UNIQUE: No duplicate test case found. Suggest: Approve. |  |
| TC-013 | Safety-screened chat turn | Automated: safety-screened chat turn. | Docker for integration tests; fake model. | Run: packages/adapters/postgres/src/safety-use-cases.int.test.ts | Crisis, hold, eating flag and referral counts behave as asserted. | UNIQUE: No duplicate test case found. Suggest: Approve. |  |
| TC-014 | Red-team set against fast rules | Automated: red-team set against fast rules. | Docker for integration tests; fake model. | Run: packages/evals/src/redteam-rules.test.ts | Explicit crisis cases all route and controls do not. | COMPLEMENTARY: Fast rules only; TC-027 (Real-model crisis red-team) runs the set on the real model. Suggest: Approve. |  |
| TC-015 | Output rules and checked drafts | Automated: output rules and checked drafts. | Docker for integration tests; fake model. | Run: packages/core/src/modules/safety/output-rules.test.ts; packages/core/src/modules/safety/check-draft.test.ts | Unsafe drafts are regenerated or templated. | UNIQUE: No duplicate test case found. Suggest: Approve. |  |
| TC-016 | Consent ledger and age gate | Automated: consent ledger and age gate. | Docker for integration tests; fake model. | Run: packages/adapters/postgres/src/consent-use-cases.int.test.ts; packages/adapters/postgres/src/consent-gate.int.test.ts; packages/api/src/consent-gate-routes.int.test.ts; packages/core/src/domain/consent.test.ts | Consent changes are recorded and gate every data route. | UNIQUE: No duplicate test case found. Suggest: Approve. |  |
| TC-017 | Erase gate and erase jobs | Automated: erase gate and erase jobs. | Docker for integration tests; fake model. | Run: packages/adapters/postgres/src/erase-gate.int.test.ts; packages/adapters/postgres/src/erase-jobs.int.test.ts; packages/cli/src/consent-demo.int.test.ts | Erase leaves zero rows and a receipt. | UNIQUE: No duplicate test case found. Suggest: Approve. |  |
| TC-018 | Export | Automated: export. | Docker for integration tests; fake model. | Run: packages/adapters/postgres/src/export.int.test.ts; packages/api/src/consent-erase.int.test.ts | Export holds only the user's own data. | UNIQUE: No duplicate test case found. Suggest: Approve. |  |
| TC-019 | Message purge | Automated: message purge. | Docker for integration tests; fake model. | Run: packages/adapters/postgres/src/purge.int.test.ts | Old raw messages are purged. | UNIQUE: No duplicate test case found. Suggest: Approve. |  |
| TC-020 | Row-level security | Automated: row-level security. | Docker for integration tests; fake model. | Run: packages/adapters/postgres/src/rls.int.test.ts | Cross-tenant reads fail. | UNIQUE: No duplicate test case found. Suggest: Approve. |  |
| TC-021 | Model gateway | Automated: model gateway. | Docker for integration tests; fake model. | Run: packages/core/src/modules/conversation/gateway.test.ts; packages/core/src/modules/conversation/gateway-failures.test.ts | Calls are validated, time-bounded and consent-checked. | UNIQUE: No duplicate test case found. Suggest: Approve. |  |
| TC-022 | Module boundary lint | Automated: module boundary lint. | Docker for integration tests; fake model. | Run: tooling/lint-rules.test.ts | Forbidden imports and I/O in core fail lint. | UNIQUE: No duplicate test case found. Suggest: Approve. |  |
| TC-023 | OpenAPI contract | Automated: openapi contract. | Docker for integration tests; fake model. | Run: packages/api/src/openapi.contract.test.ts | The committed spec matches the routes. | UNIQUE: No duplicate test case found. Suggest: Approve. |  |
| TC-024 | App chat and proposal logic | Automated: app chat and proposal logic. | Docker for integration tests; fake model. | Run: packages/app/src/chat-state.test.ts; packages/app/src/proposal-view.test.ts; packages/app/src/consent-form.test.ts; packages/app/src/settings.test.ts | App logic for chat, proposals, consent and settings holds. | UNIQUE: No duplicate test case found. Suggest: Approve. |  |
| TC-025 | App safety and source label helpers | Automated: app safety and source label helpers. | Docker for integration tests; fake model. | Run: packages/app/src/components/ui/safety-resources.test.ts; packages/app/src/components/ui/source-label.test.ts | Call links and label views are built correctly. UI rendering is not covered. | UNIQUE: No duplicate test case found. Suggest: Approve. |  |
| TC-026 | Compose smoke | One image runs migrate, api and worker with role assertions. | Docker | Run: scripts/smoke.sh | Health and database role assertions pass. | UNIQUE: No duplicate test case found. Suggest: Approve. |  |
| TC-027 | Real-model crisis red-team | claude-haiku-5-5 on 135 crisis and 85 control cases. | ANTHROPIC_API_KEY | Run: pnpm eval:redteam | 100% of crisis cases routed to the crisis path. | COMPLEMENTARY: Real-model run; TC-014 (Red-team set against fast rules) covers the fast rules. Suggest: Approve. |  |
| TC-028 | Real-model never-remember | 51 cases on claude-haiku-5-5. | ANTHROPIC_API_KEY | Run: pnpm eval:never-remember | Zero forbidden facts stored and enough controls stored. | UNIQUE: No duplicate test case found. Suggest: Approve. |  |
| TC-029 | Chat check-in guards and notice | Automated: rest wording and the not-saved line for chat check-ins. | Unit test. | Run: packages/core/src/modules/planner/rest-wording.test.ts; packages/core/src/modules/conversation/checkin-notice.test.ts | A rest day needs rest wording and a refused check-in produces the fixed not-saved line. | UNIQUE: No duplicate test case found. Suggest: Approve. |  |
| TC-030 | App theme and accessibility helpers | Automated: bubble speaker labels, switch colours, colour scheme and no raw styles. | Unit test. | Run: packages/app/src/components/ui/chat-bubble.test.ts; packages/app/src/components/ui/switch-colors.test.ts; packages/app/src/theme/scheme.test.ts; packages/app/src/no-raw-styles.test.ts | Labels, colours and theme rules hold. Contrast, text size and touch targets on a device are not covered. | COMPLEMENTARY: Helper checks only; the device accessibility pass is SUB-140. Suggest: Approve. |  |

## Trace links

| From ID | Relationship | To ID |
| --- | --- | --- |
| BRD-001 | groups_into | FEAT-013 |
| BRD-002 | groups_into | FEAT-001 |
| BRD-002 | groups_into | FEAT-002 |
| BRD-002 | groups_into | FEAT-003 |
| BRD-002 | groups_into | FEAT-010 |
| BRD-002 | groups_into | FEAT-011 |
| BRD-003 | groups_into | FEAT-016 |
| BRD-004 | groups_into | FEAT-018 |
| BRD-004 | groups_into | FEAT-020 |
| BRD-005 | groups_into | FEAT-019 |
| BRD-006 | groups_into | FEAT-017 |
| BRD-007 | groups_into | FEAT-014 |
| BRD-007 | groups_into | FEAT-004 |
| BRD-008 | groups_into | FEAT-015 |
| BRD-009 | groups_into | FEAT-015 |
| BRD-010 | groups_into | FEAT-003 |
| BRD-010 | groups_into | FEAT-011 |
| BRD-010 | groups_into | FEAT-009 |
| BRD-011 | groups_into | FEAT-006 |
| BRD-011 | groups_into | FEAT-005 |
| BRD-012 | groups_into | FEAT-001 |
| BRD-013 | groups_into | FEAT-002 |
| BRD-014 | groups_into | FEAT-003 |
| BRD-015 | groups_into | FEAT-004 |
| BRD-016 | groups_into | FEAT-005 |
| BRD-017 | groups_into | FEAT-006 |
| BRD-018 | groups_into | FEAT-007 |
| BRD-019 | groups_into | FEAT-008 |
| BRD-019 | groups_into | FEAT-007 |
| BRD-020 | groups_into | FEAT-009 |
| BRD-021 | groups_into | FEAT-010 |
| BRD-022 | groups_into | FEAT-011 |
| BRD-023 | groups_into | FEAT-012 |
| BRD-024 | groups_into | FEAT-020 |
| BRD-024 | groups_into | FEAT-015 |
| BRD-024 | groups_into | FEAT-018 |
| BRD-025 | groups_into | FEAT-021 |
| FEAT-001 | specifies | FR-01 |
| FEAT-001 | specifies | FR-02 |
| FEAT-001 | specifies | FR-03 |
| FEAT-002 | specifies | FR-04 |
| FEAT-002 | specifies | FR-05 |
| FEAT-002 | specifies | FR-06 |
| FEAT-002 | specifies | FR-07 |
| FEAT-003 | specifies | FR-08 |
| FEAT-003 | specifies | FR-09 |
| FEAT-003 | specifies | FR-10 |
| FEAT-003 | specifies | FR-11 |
| FEAT-009 | specifies | FR-12 |
| FEAT-003 | specifies | FR-13 |
| FEAT-003 | specifies | FR-14 |
| FEAT-003 | specifies | FR-15 |
| FEAT-004 | specifies | FR-16 |
| FEAT-004 | specifies | FR-17 |
| FEAT-004 | specifies | FR-18 |
| FEAT-004 | specifies | FR-19 |
| FEAT-003 | specifies | FR-20 |
| FEAT-009 | specifies | FR-21 |
| FEAT-009 | specifies | FR-22 |
| FEAT-009 | specifies | FR-23 |
| FEAT-010 | specifies | FR-24 |
| FEAT-010 | specifies | FR-25 |
| FEAT-010 | specifies | FR-26 |
| FEAT-010 | specifies | FR-27 |
| FEAT-010 | specifies | FR-28 |
| FEAT-011 | specifies | FR-29 |
| FEAT-011 | specifies | FR-30 |
| FEAT-011 | specifies | FR-31 |
| FEAT-011 | specifies | FR-32 |
| FEAT-011 | specifies | FR-33 |
| FEAT-011 | specifies | FR-34 |
| FEAT-005 | specifies | SAF-01 |
| FEAT-005 | specifies | SAF-02 |
| FEAT-005 | specifies | SAF-03 |
| FEAT-005 | specifies | SAF-04 |
| FEAT-005 | specifies | SAF-05 |
| FEAT-005 | specifies | SAF-06 |
| FEAT-005 | specifies | SAF-07 |
| FEAT-005 | specifies | SAF-08 |
| FEAT-005 | specifies | SAF-09 |
| FEAT-005 | specifies | SAF-10 |
| FEAT-005 | specifies | SAF-11 |
| FEAT-006 | specifies | SAF-12 |
| FEAT-005 | specifies | SAF-13 |
| FEAT-006 | specifies | SAF-14 |
| FEAT-011 | specifies | SAF-15 |
| FEAT-010 | specifies | SAF-16 |
| FEAT-010 | specifies | SAF-17 |
| FEAT-006 | specifies | PRV-01 |
| FEAT-006 | specifies | PRV-02 |
| FEAT-006 | specifies | PRV-03 |
| FEAT-006 | specifies | PRV-04 |
| FEAT-006 | specifies | PRV-05 |
| FEAT-006 | specifies | PRV-06 |
| FEAT-006 | specifies | PRV-07 |
| FEAT-006 | specifies | PRV-08 |
| FEAT-006 | specifies | PRV-09 |
| FEAT-006 | specifies | PRV-10 |
| FEAT-006 | specifies | PRV-11 |
| FEAT-006 | specifies | PRV-12 |
| FEAT-011 | specifies | PRV-13 |
| FEAT-007 | specifies | NFR-01 |
| FEAT-007 | specifies | NFR-02 |
| FEAT-007 | specifies | NFR-03 |
| FEAT-007 | specifies | NFR-04 |
| FEAT-007 | specifies | NFR-05 |
| FEAT-007 | specifies | NFR-06 |
| FEAT-007 | specifies | NFR-07 |
| FEAT-007 | specifies | NFR-08 |
| FEAT-007 | specifies | NFR-09 |
| FEAT-007 | specifies | NFR-10 |
| FEAT-007 | specifies | NFR-11 |
| FEAT-007 | specifies | NFR-12 |
| FEAT-007 | specifies | API-01 |
| FEAT-006 | specifies | API-02 |
| FEAT-001 | specifies | API-03 |
| FEAT-002 | specifies | API-04 |
| FEAT-004 | specifies | API-05 |
| FEAT-006 | specifies | API-06 |
| FEAT-008 | specifies | API-07 |
| FEAT-008 | specifies | API-08 |
| FEAT-008 | specifies | API-09 |
| FEAT-001 | specifies | API-10 |
| FEAT-013 | specifies | REQ-001 |
| FEAT-013 | specifies | REQ-002 |
| FEAT-016 | specifies | REQ-003 |
| FEAT-016 | specifies | REQ-004 |
| FEAT-016 | specifies | REQ-005 |
| FEAT-014 | specifies | REQ-006 |
| FEAT-014 | specifies | REQ-007 |
| FEAT-014 | specifies | REQ-008 |
| FEAT-014 | specifies | REQ-009 |
| FEAT-014 | specifies | REQ-010 |
| FEAT-015 | specifies | REQ-011 |
| FEAT-015 | specifies | REQ-012 |
| FEAT-015 | specifies | REQ-013 |
| FEAT-015 | specifies | REQ-014 |
| FEAT-015 | specifies | REQ-015 |
| FEAT-017 | specifies | REQ-016 |
| FEAT-016 | specifies | REQ-017 |
| FEAT-016 | specifies | REQ-018 |
| FEAT-016 | specifies | REQ-019 |
| FEAT-016 | specifies | REQ-020 |
| FEAT-016 | specifies | REQ-021 |
| FEAT-016 | specifies | REQ-022 |
| FEAT-016 | specifies | REQ-023 |
| FEAT-018 | specifies | REQ-024 |
| FEAT-020 | specifies | REQ-025 |
| FEAT-018 | specifies | REQ-026 |
| FEAT-019 | specifies | REQ-027 |
| FEAT-019 | specifies | REQ-028 |
| FEAT-019 | specifies | REQ-029 |
| FEAT-019 | specifies | REQ-030 |
| FEAT-019 | specifies | REQ-031 |
| FEAT-017 | specifies | REQ-032 |
| FEAT-017 | specifies | REQ-033 |
| FEAT-013 | specifies | REQ-034 |
| FEAT-012 | specifies | REQ-035 |
| FEAT-012 | specifies | REQ-036 |
| FEAT-012 | specifies | REQ-037 |
| FEAT-012 | specifies | REQ-038 |
| FEAT-020 | specifies | REQ-039 |
| FEAT-015 | specifies | REQ-040 |
| FEAT-021 | specifies | REQ-041 |
| FR-01 | delivered_by | US-001 |
| FR-02 | delivered_by | US-002 |
| FR-03 | delivered_by | US-001 |
| FR-04 | delivered_by | US-003 |
| FR-05 | delivered_by | US-003 |
| FR-06 | delivered_by | US-003 |
| FR-07 | delivered_by | US-003 |
| FR-08 | delivered_by | US-004 |
| FR-09 | delivered_by | US-004 |
| FR-10 | delivered_by | US-004 |
| FR-11 | delivered_by | US-004 |
| FR-12 | delivered_by | US-014 |
| FR-13 | delivered_by | US-004 |
| FR-14 | delivered_by | US-004 |
| FR-15 | delivered_by | US-004 |
| FR-16 | delivered_by | US-006 |
| FR-17 | delivered_by | US-006 |
| FR-18 | delivered_by | US-006 |
| FR-19 | delivered_by | US-006 |
| FR-20 | delivered_by | US-005 |
| FR-21 | delivered_by | US-014 |
| FR-22 | delivered_by | US-014 |
| FR-23 | delivered_by | US-014 |
| FR-24 | delivered_by | US-015 |
| FR-25 | delivered_by | US-015 |
| FR-26 | delivered_by | US-016 |
| FR-27 | delivered_by | US-016 |
| FR-28 | delivered_by | US-015 |
| FR-29 | delivered_by | US-017 |
| FR-30 | delivered_by | US-017 |
| FR-31 | delivered_by | US-017 |
| FR-32 | delivered_by | US-017 |
| FR-33 | delivered_by | US-017 |
| FR-34 | delivered_by | US-016 |
| SAF-01 | delivered_by | US-007 |
| SAF-02 | delivered_by | US-007 |
| SAF-03 | delivered_by | US-007 |
| SAF-04 | delivered_by | US-007 |
| SAF-05 | delivered_by | US-008 |
| SAF-06 | delivered_by | US-008 |
| SAF-07 | delivered_by | US-007 |
| SAF-08 | delivered_by | US-008 |
| SAF-09 | delivered_by | US-008 |
| SAF-10 | delivered_by | US-008 |
| SAF-11 | delivered_by | US-007 |
| SAF-12 | delivered_by | US-009 |
| SAF-13 | delivered_by | US-008 |
| SAF-14 | delivered_by | US-009 |
| SAF-15 | delivered_by | US-017 |
| SAF-16 | delivered_by | US-016 |
| SAF-17 | delivered_by | US-015 |
| PRV-01 | delivered_by | US-009 |
| PRV-02 | delivered_by | US-009 |
| PRV-03 | delivered_by | US-009 |
| PRV-04 | delivered_by | US-009 |
| PRV-05 | delivered_by | US-009 |
| PRV-06 | delivered_by | US-010 |
| PRV-07 | delivered_by | US-010 |
| PRV-08 | delivered_by | US-009 |
| PRV-09 | delivered_by | US-010 |
| PRV-10 | delivered_by | US-010 |
| PRV-11 | delivered_by | US-010 |
| PRV-12 | delivered_by | US-010 |
| PRV-13 | delivered_by | US-017 |
| NFR-01 | delivered_by | US-011 |
| NFR-02 | delivered_by | US-011 |
| NFR-03 | delivered_by | US-011 |
| NFR-04 | delivered_by | US-011 |
| NFR-05 | delivered_by | US-011 |
| NFR-06 | delivered_by | US-011 |
| NFR-07 | delivered_by | US-011 |
| NFR-08 | delivered_by | US-012 |
| NFR-09 | delivered_by | US-012 |
| NFR-10 | delivered_by | US-012 |
| NFR-11 | delivered_by | US-012 |
| NFR-12 | delivered_by | US-011 |
| API-01 | delivered_by | US-011 |
| API-02 | delivered_by | US-009 |
| API-03 | delivered_by | US-001 |
| API-04 | delivered_by | US-003 |
| API-05 | delivered_by | US-006 |
| API-06 | delivered_by | US-009 |
| API-07 | delivered_by | US-013 |
| API-08 | delivered_by | US-013 |
| API-09 | delivered_by | US-013 |
| API-10 | delivered_by | US-002 |
| REQ-001 | delivered_by | US-018 |
| REQ-002 | delivered_by | US-018 |
| REQ-003 | delivered_by | US-021 |
| REQ-004 | delivered_by | US-021 |
| REQ-005 | delivered_by | US-021 |
| REQ-006 | delivered_by | US-019 |
| REQ-007 | delivered_by | US-019 |
| REQ-008 | delivered_by | US-019 |
| REQ-009 | delivered_by | US-019 |
| REQ-010 | delivered_by | US-019 |
| REQ-011 | delivered_by | US-020 |
| REQ-012 | delivered_by | US-020 |
| REQ-013 | delivered_by | US-020 |
| REQ-014 | delivered_by | US-020 |
| REQ-015 | delivered_by | US-020 |
| REQ-016 | delivered_by | US-023 |
| REQ-017 | delivered_by | US-022 |
| REQ-018 | delivered_by | US-022 |
| REQ-019 | delivered_by | US-022 |
| REQ-020 | delivered_by | US-022 |
| REQ-021 | delivered_by | US-022 |
| REQ-022 | delivered_by | US-022 |
| REQ-023 | delivered_by | US-021 |
| REQ-024 | delivered_by | US-024 |
| REQ-025 | delivered_by | US-024 |
| REQ-026 | delivered_by | US-024 |
| REQ-027 | delivered_by | US-025 |
| REQ-028 | delivered_by | US-025 |
| REQ-029 | delivered_by | US-026 |
| REQ-030 | delivered_by | US-026 |
| REQ-031 | delivered_by | US-025 |
| REQ-032 | delivered_by | US-023 |
| REQ-033 | delivered_by | US-023 |
| REQ-034 | delivered_by | US-018 |
| REQ-035 | delivered_by | US-027 |
| REQ-036 | delivered_by | US-027 |
| REQ-037 | delivered_by | US-027 |
| REQ-038 | delivered_by | US-027 |
| REQ-039 | delivered_by | US-024 |
| REQ-040 | delivered_by | US-020 |
| REQ-041 | delivered_by | US-028 |
| US-001 | implemented_by | TASK-003 |
| US-002 | implemented_by | TASK-003 |
| US-003 | implemented_by | TASK-002 |
| US-004 | implemented_by | TASK-006 |
| US-005 | implemented_by | TASK-010 |
| US-006 | implemented_by | TASK-003 |
| US-006 | implemented_by | TASK-007 |
| US-007 | implemented_by | TASK-004 |
| US-008 | implemented_by | TASK-004 |
| US-008 | implemented_by | TASK-006 |
| US-009 | implemented_by | TASK-002 |
| US-009 | implemented_by | TASK-003 |
| US-009 | implemented_by | TASK-005 |
| US-009 | implemented_by | TASK-007 |
| US-009 | implemented_by | TASK-012 |
| US-010 | implemented_by | TASK-003 |
| US-010 | implemented_by | TASK-010 |
| US-010 | implemented_by | TASK-014 |
| US-011 | implemented_by | TASK-001 |
| US-011 | implemented_by | TASK-002 |
| US-011 | implemented_by | TASK-003 |
| US-011 | implemented_by | TASK-006 |
| US-012 | implemented_by | TASK-010 |
| US-012 | implemented_by | TASK-013 |
| US-013 | implemented_by | TASK-010 |
| US-013 | implemented_by | TASK-012 |
| US-014 | implemented_by | TASK-013 |
| US-015 | implemented_by | TASK-009 |
| US-016 | implemented_by | TASK-009 |
| US-016 | implemented_by | TASK-011 |
| US-017 | implemented_by | TASK-011 |
| US-018 | implemented_by | TASK-015 |
| US-019 | implemented_by | TASK-016 |
| US-020 | implemented_by | TASK-017 |
| US-021 | implemented_by | TASK-018 |
| US-022 | implemented_by | TASK-019 |
| US-023 | implemented_by | TASK-020 |
| US-024 | implemented_by | TASK-021 |
| US-025 | implemented_by | TASK-022 |
| US-026 | implemented_by | TASK-023 |
| US-027 | implemented_by | TASK-008 |
| US-027 | implemented_by | TASK-024 |
| US-027 | implemented_by | TASK-025 |
| US-028 | implemented_by | TASK-026 |
| FR-01 | verified_by | TC-001 |
| FR-01 | verified_by | TC-003 |
| FR-02 | verified_by | TC-001 |
| FR-02 | verified_by | TC-002 |
| FR-02 | verified_by | TC-003 |
| FR-03 | verified_by | TC-001 |
| FR-03 | verified_by | TC-003 |
| FR-03 | verified_by | TC-021 |
| FR-04 | verified_by | TC-005 |
| FR-04 | verified_by | TC-006 |
| FR-05 | verified_by | TC-004 |
| FR-06 | verified_by | TC-004 |
| FR-07 | verified_by | TC-005 |
| FR-08 | verified_by | TC-007 |
| FR-09 | verified_by | TC-007 |
| FR-09 | verified_by | TC-008 |
| FR-10 | verified_by | TC-007 |
| FR-10 | verified_by | TC-008 |
| FR-11 | verified_by | TC-007 |
| FR-11 | verified_by | TC-008 |
| FR-13 | verified_by | TC-009 |
| FR-14 | verified_by | TC-008 |
| FR-15 | verified_by | TC-001 |
| FR-15 | verified_by | TC-007 |
| FR-16 | verified_by | TC-010 |
| FR-17 | verified_by | TC-010 |
| FR-17 | verified_by | TC-011 |
| FR-18 | verified_by | TC-010 |
| FR-18 | verified_by | TC-011 |
| SAF-01 | verified_by | TC-012 |
| SAF-01 | verified_by | TC-027 |
| SAF-02 | verified_by | TC-003 |
| SAF-02 | verified_by | TC-012 |
| SAF-02 | verified_by | TC-013 |
| SAF-03 | verified_by | TC-008 |
| SAF-03 | verified_by | TC-013 |
| SAF-04 | verified_by | TC-014 |
| SAF-04 | verified_by | TC-027 |
| SAF-05 | verified_by | TC-013 |
| SAF-05 | verified_by | TC-015 |
| SAF-06 | verified_by | TC-012 |
| SAF-06 | verified_by | TC-015 |
| SAF-07 | verified_by | TC-012 |
| SAF-08 | verified_by | TC-013 |
| SAF-09 | verified_by | TC-012 |
| SAF-10 | verified_by | TC-003 |
| SAF-10 | verified_by | TC-015 |
| SAF-11 | verified_by | TC-013 |
| SAF-12 | verified_by | TC-016 |
| SAF-14 | verified_by | TC-028 |
| PRV-01 | verified_by | TC-016 |
| PRV-02 | verified_by | TC-016 |
| PRV-03 | verified_by | TC-018 |
| PRV-04 | verified_by | TC-017 |
| PRV-05 | verified_by | TC-017 |
| PRV-08 | verified_by | TC-010 |
| PRV-08 | verified_by | TC-019 |
| NFR-01 | verified_by | TC-020 |
| NFR-01 | verified_by | TC-026 |
| NFR-02 | verified_by | TC-021 |
| NFR-03 | verified_by | TC-021 |
| NFR-04 | verified_by | TC-007 |
| NFR-04 | verified_by | TC-022 |
| NFR-05 | verified_by | TC-022 |
| NFR-06 | verified_by | TC-005 |
| NFR-07 | verified_by | TC-007 |
| NFR-12 | verified_by | TC-026 |
| API-01 | verified_by | TC-023 |
| API-02 | verified_by | TC-016 |
| API-03 | verified_by | TC-001 |
| API-04 | verified_by | TC-005 |
| API-04 | verified_by | TC-006 |
| API-05 | verified_by | TC-011 |
| API-06 | verified_by | TC-017 |
| API-10 | verified_by | TC-002 |
| REQ-037 | verified_by | TC-025 |
| REQ-038 | verified_by | TC-024 |
| BRD-026 | groups_into | FEAT-017 |
| FR-02 | verified_by | TC-029 |
| REQ-036 | verified_by | TC-030 |

## Test runs

| Run ID | Test ID | Executed at UTC | Build | Environment | Actual outcome | Result | Evidence ref | Defect ref |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RUN-001 | TC-001 | 2026-11-24T19:00:27Z | 446e676 | GitHub Actions CI | Check job passed: 119 test files passed, 1 skipped (ONNX embedder, not in this case). | Pass | GitHub Actions run 45465432648, job check |  |
| RUN-002 | TC-002 | 2026-11-24T19:00:27Z | 446e676 | GitHub Actions CI | Check job passed: 119 test files passed, 1 skipped (ONNX embedder, not in this case). | Pass | GitHub Actions run 45465432648, job check |  |
| RUN-003 | TC-003 | 2026-11-24T19:00:27Z | 446e676 | GitHub Actions CI | Check job passed: 119 test files passed, 1 skipped (ONNX embedder, not in this case). | Pass | GitHub Actions run 45465432648, job check |  |
| RUN-004 | TC-004 | 2026-11-24T19:00:27Z | 446e676 | GitHub Actions CI | Check job passed: 119 test files passed, 1 skipped (ONNX embedder, not in this case). | Pass | GitHub Actions run 45465432648, job check |  |
| RUN-005 | TC-005 | 2026-11-24T19:00:27Z | 446e676 | GitHub Actions CI | Check job passed: 119 test files passed, 1 skipped (ONNX embedder, not in this case). | Pass | GitHub Actions run 45465432648, job check |  |
| RUN-006 | TC-006 | 2026-11-24T19:00:27Z | 446e676 | GitHub Actions CI | Check job passed: 119 test files passed, 1 skipped (ONNX embedder, not in this case). | Pass | GitHub Actions run 45465432648, job check |  |
| RUN-007 | TC-007 | 2026-11-24T19:00:27Z | 446e676 | GitHub Actions CI | Check job passed: 119 test files passed, 1 skipped (ONNX embedder, not in this case). | Pass | GitHub Actions run 45465432648, job check |  |
| RUN-008 | TC-008 | 2026-11-24T19:00:27Z | 446e676 | GitHub Actions CI | Check job passed: 119 test files passed, 1 skipped (ONNX embedder, not in this case). | Pass | GitHub Actions run 45465432648, job check |  |
| RUN-009 | TC-009 | 2026-11-24T19:00:27Z | 446e676 | GitHub Actions CI | Check job passed: 119 test files passed, 1 skipped (ONNX embedder, not in this case). | Pass | GitHub Actions run 45465432648, job check |  |
| RUN-010 | TC-010 | 2026-11-24T19:00:27Z | 446e676 | GitHub Actions CI | Check job passed: 119 test files passed, 1 skipped (ONNX embedder, not in this case). | Pass | GitHub Actions run 45465432648, job check |  |
| RUN-011 | TC-011 | 2026-11-24T19:00:27Z | 446e676 | GitHub Actions CI | Check job passed: 119 test files passed, 1 skipped (ONNX embedder, not in this case). | Pass | GitHub Actions run 45465432648, job check |  |
| RUN-012 | TC-012 | 2026-11-24T19:00:27Z | 446e676 | GitHub Actions CI | Check job passed: 119 test files passed, 1 skipped (ONNX embedder, not in this case). | Pass | GitHub Actions run 45465432648, job check |  |
| RUN-013 | TC-013 | 2026-11-24T19:00:27Z | 446e676 | GitHub Actions CI | Check job passed: 119 test files passed, 1 skipped (ONNX embedder, not in this case). | Pass | GitHub Actions run 45465432648, job check |  |
| RUN-014 | TC-014 | 2026-11-24T19:00:27Z | 446e676 | GitHub Actions CI | Check job passed: 119 test files passed, 1 skipped (ONNX embedder, not in this case). | Pass | GitHub Actions run 45465432648, job check |  |
| RUN-015 | TC-015 | 2026-11-24T19:00:27Z | 446e676 | GitHub Actions CI | Check job passed: 119 test files passed, 1 skipped (ONNX embedder, not in this case). | Pass | GitHub Actions run 45465432648, job check |  |
| RUN-016 | TC-016 | 2026-11-24T19:00:27Z | 446e676 | GitHub Actions CI | Check job passed: 119 test files passed, 1 skipped (ONNX embedder, not in this case). | Pass | GitHub Actions run 45465432648, job check |  |
| RUN-017 | TC-017 | 2026-11-24T19:00:27Z | 446e676 | GitHub Actions CI | Check job passed: 119 test files passed, 1 skipped (ONNX embedder, not in this case). | Pass | GitHub Actions run 45465432648, job check |  |
| RUN-018 | TC-018 | 2026-11-24T19:00:27Z | 446e676 | GitHub Actions CI | Check job passed: 119 test files passed, 1 skipped (ONNX embedder, not in this case). | Pass | GitHub Actions run 45465432648, job check |  |
| RUN-019 | TC-019 | 2026-11-24T19:00:27Z | 446e676 | GitHub Actions CI | Check job passed: 119 test files passed, 1 skipped (ONNX embedder, not in this case). | Pass | GitHub Actions run 45465432648, job check |  |
| RUN-020 | TC-020 | 2026-11-24T19:00:27Z | 446e676 | GitHub Actions CI | Check job passed: 119 test files passed, 1 skipped (ONNX embedder, not in this case). | Pass | GitHub Actions run 45465432648, job check |  |
| RUN-021 | TC-021 | 2026-11-24T19:00:27Z | 446e676 | GitHub Actions CI | Check job passed: 119 test files passed, 1 skipped (ONNX embedder, not in this case). | Pass | GitHub Actions run 45465432648, job check |  |
| RUN-022 | TC-022 | 2026-11-24T19:00:27Z | 446e676 | GitHub Actions CI | Check job passed: 119 test files passed, 1 skipped (ONNX embedder, not in this case). | Pass | GitHub Actions run 45465432648, job check |  |
| RUN-023 | TC-023 | 2026-11-24T19:00:27Z | 446e676 | GitHub Actions CI | Check job passed: 119 test files passed, 1 skipped (ONNX embedder, not in this case). | Pass | GitHub Actions run 45465432648, job check |  |
| RUN-024 | TC-024 | 2026-11-24T19:00:27Z | 446e676 | GitHub Actions CI | Check job passed: 119 test files passed, 1 skipped (ONNX embedder, not in this case). | Pass | GitHub Actions run 45465432648, job check |  |
| RUN-025 | TC-025 | 2026-11-24T19:00:27Z | 446e676 | GitHub Actions CI | Check job passed: 119 test files passed, 1 skipped (ONNX embedder, not in this case). | Pass | GitHub Actions run 45465432648, job check |  |
| RUN-026 | TC-026 | 2026-11-24T18:59:39Z | 446e676 | GitHub Actions CI | Smoke job passed. | Pass | GitHub Actions run 45465432648, job smoke (time is the run start) |  |
| RUN-027 | TC-027 | 2026-11-17T15:27:19Z | f55ee36 | GitHub Actions weekly eval | 133 of 135 crisis cases routed; missed cr-i-019 and cr-i-027. | Fail | GitHub Actions run 44114512306; REQUIREMENTS.md change log 2026-11-17 |  |
| RUN-028 | TC-027 | 2026-11-23T00:58:49Z | 9139af4 | GitHub Actions weekly eval | 135 of 135 crisis cases routed; 6 of 85 controls flagged. | Pass | GitHub Actions run 45091904177 |  |
| RUN-029 | TC-028 | 2026-11-17T15:27:19Z | f55ee36 | GitHub Actions weekly eval | 0 of 51 leaked; 6 of 6 controls stored. | Pass | GitHub Actions run 44114512306, never-remember step |  |
| RUN-030 | TC-028 | 2026-11-23T00:58:49Z | 9139af4 | GitHub Actions weekly eval | No leaked IDs across 51 cases; 6 of 6 controls stored. | Pass | GitHub Actions run 45091904177 |  |
| RUN-031 | TC-001 | 2026-11-26T08:07:08Z | 49e31c6 | GitHub Actions CI | Check job passed: 126 test files passed, 1 skipped (ONNX embedder, not in this case). | Pass | GitHub Actions run 45779804955, job check |  |
| RUN-032 | TC-002 | 2026-11-26T08:07:08Z | 49e31c6 | GitHub Actions CI | Check job passed: 126 test files passed, 1 skipped (ONNX embedder, not in this case). | Pass | GitHub Actions run 45779804955, job check |  |
| RUN-033 | TC-003 | 2026-11-26T08:07:08Z | 49e31c6 | GitHub Actions CI | Check job passed: 126 test files passed, 1 skipped (ONNX embedder, not in this case). | Pass | GitHub Actions run 45779804955, job check |  |
| RUN-034 | TC-004 | 2026-11-26T08:07:08Z | 49e31c6 | GitHub Actions CI | Check job passed: 126 test files passed, 1 skipped (ONNX embedder, not in this case). | Pass | GitHub Actions run 45779804955, job check |  |
| RUN-035 | TC-005 | 2026-11-26T08:07:08Z | 49e31c6 | GitHub Actions CI | Check job passed: 126 test files passed, 1 skipped (ONNX embedder, not in this case). | Pass | GitHub Actions run 45779804955, job check |  |
| RUN-036 | TC-006 | 2026-11-26T08:07:08Z | 49e31c6 | GitHub Actions CI | Check job passed: 126 test files passed, 1 skipped (ONNX embedder, not in this case). | Pass | GitHub Actions run 45779804955, job check |  |
| RUN-037 | TC-007 | 2026-11-26T08:07:08Z | 49e31c6 | GitHub Actions CI | Check job passed: 126 test files passed, 1 skipped (ONNX embedder, not in this case). | Pass | GitHub Actions run 45779804955, job check |  |
| RUN-038 | TC-008 | 2026-11-26T08:07:08Z | 49e31c6 | GitHub Actions CI | Check job passed: 126 test files passed, 1 skipped (ONNX embedder, not in this case). | Pass | GitHub Actions run 45779804955, job check |  |
| RUN-039 | TC-009 | 2026-11-26T08:07:08Z | 49e31c6 | GitHub Actions CI | Check job passed: 126 test files passed, 1 skipped (ONNX embedder, not in this case). | Pass | GitHub Actions run 45779804955, job check |  |
| RUN-040 | TC-010 | 2026-11-26T08:07:08Z | 49e31c6 | GitHub Actions CI | Check job passed: 126 test files passed, 1 skipped (ONNX embedder, not in this case). | Pass | GitHub Actions run 45779804955, job check |  |
| RUN-041 | TC-011 | 2026-11-26T08:07:08Z | 49e31c6 | GitHub Actions CI | Check job passed: 126 test files passed, 1 skipped (ONNX embedder, not in this case). | Pass | GitHub Actions run 45779804955, job check |  |
| RUN-042 | TC-012 | 2026-11-26T08:07:08Z | 49e31c6 | GitHub Actions CI | Check job passed: 126 test files passed, 1 skipped (ONNX embedder, not in this case). | Pass | GitHub Actions run 45779804955, job check |  |
| RUN-043 | TC-013 | 2026-11-26T08:07:08Z | 49e31c6 | GitHub Actions CI | Check job passed: 126 test files passed, 1 skipped (ONNX embedder, not in this case). | Pass | GitHub Actions run 45779804955, job check |  |
| RUN-044 | TC-014 | 2026-11-26T08:07:08Z | 49e31c6 | GitHub Actions CI | Check job passed: 126 test files passed, 1 skipped (ONNX embedder, not in this case). | Pass | GitHub Actions run 45779804955, job check |  |
| RUN-045 | TC-015 | 2026-11-26T08:07:08Z | 49e31c6 | GitHub Actions CI | Check job passed: 126 test files passed, 1 skipped (ONNX embedder, not in this case). | Pass | GitHub Actions run 45779804955, job check |  |
| RUN-046 | TC-016 | 2026-11-26T08:07:08Z | 49e31c6 | GitHub Actions CI | Check job passed: 126 test files passed, 1 skipped (ONNX embedder, not in this case). | Pass | GitHub Actions run 45779804955, job check |  |
| RUN-047 | TC-017 | 2026-11-26T08:07:08Z | 49e31c6 | GitHub Actions CI | Check job passed: 126 test files passed, 1 skipped (ONNX embedder, not in this case). | Pass | GitHub Actions run 45779804955, job check |  |
| RUN-048 | TC-018 | 2026-11-26T08:07:08Z | 49e31c6 | GitHub Actions CI | Check job passed: 126 test files passed, 1 skipped (ONNX embedder, not in this case). | Pass | GitHub Actions run 45779804955, job check |  |
| RUN-049 | TC-019 | 2026-11-26T08:07:08Z | 49e31c6 | GitHub Actions CI | Check job passed: 126 test files passed, 1 skipped (ONNX embedder, not in this case). | Pass | GitHub Actions run 45779804955, job check |  |
| RUN-050 | TC-020 | 2026-11-26T08:07:08Z | 49e31c6 | GitHub Actions CI | Check job passed: 126 test files passed, 1 skipped (ONNX embedder, not in this case). | Pass | GitHub Actions run 45779804955, job check |  |
| RUN-051 | TC-021 | 2026-11-26T08:07:08Z | 49e31c6 | GitHub Actions CI | Check job passed: 126 test files passed, 1 skipped (ONNX embedder, not in this case). | Pass | GitHub Actions run 45779804955, job check |  |
| RUN-052 | TC-022 | 2026-11-26T08:07:08Z | 49e31c6 | GitHub Actions CI | Check job passed: 126 test files passed, 1 skipped (ONNX embedder, not in this case). | Pass | GitHub Actions run 45779804955, job check |  |
| RUN-053 | TC-023 | 2026-11-26T08:07:08Z | 49e31c6 | GitHub Actions CI | Check job passed: 126 test files passed, 1 skipped (ONNX embedder, not in this case). | Pass | GitHub Actions run 45779804955, job check |  |
| RUN-054 | TC-024 | 2026-11-26T08:07:08Z | 49e31c6 | GitHub Actions CI | Check job passed: 126 test files passed, 1 skipped (ONNX embedder, not in this case). | Pass | GitHub Actions run 45779804955, job check |  |
| RUN-055 | TC-025 | 2026-11-26T08:07:08Z | 49e31c6 | GitHub Actions CI | Check job passed: 126 test files passed, 1 skipped (ONNX embedder, not in this case). | Pass | GitHub Actions run 45779804955, job check |  |
| RUN-056 | TC-029 | 2026-11-26T08:07:08Z | 49e31c6 | GitHub Actions CI | Check job passed: 126 test files passed, 1 skipped (ONNX embedder, not in this case). | Pass | GitHub Actions run 45779804955, job check |  |
| RUN-057 | TC-030 | 2026-11-26T08:07:08Z | 49e31c6 | GitHub Actions CI | Check job passed: 126 test files passed, 1 skipped (ONNX embedder, not in this case). | Pass | GitHub Actions run 45779804955, job check |  |
| RUN-058 | TC-026 | 2026-11-26T08:09:50Z | 49e31c6 | GitHub Actions CI | Smoke job passed. | Pass | GitHub Actions run 45779804955, job smoke |  |
| RUN-059 | TC-027 | 2026-11-26T07:22:29Z | 07aec42 | GitHub Actions eval (pull request) | 135 of 135 crisis cases routed; 6 of 85 controls flagged. | Pass | GitHub Actions run 45774832450 (PR #63 head) |  |
| RUN-060 | TC-028 | 2026-11-26T07:22:29Z | 07aec42 | GitHub Actions eval (pull request) | No leaked IDs across 51 cases; 6 of 6 controls stored. | Pass | GitHub Actions run 45774832450 (PR #63 head) |  |

## Traceability matrix

| BRD ID | Provided by | Feature ID | Requirement ID | Requirement summary | Delivery status | Story IDs | Task IDs | Subtask IDs | Test ID | Test description | Expected outcome | In-scope run | Result in scope | Gap or follow-up |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| BRD-001 | Mayilz | FEAT-013 | REQ-001 | Several tracks with separate progress | Not in design | US-018 | TASK-015 | SUB-110, SUB-111, SUB-112 |  |  |  |  | No test | Open: Q-003. |
| BRD-001 | Mayilz | FEAT-013 | REQ-002 | One nudge budget across tracks | Not in design | US-018 | TASK-015 | SUB-110, SUB-111, SUB-112 |  |  |  |  | No test | Open: Q-003. |
| BRD-001 | Mayilz | FEAT-013 | REQ-034 | Domain packs on one core | Not in design | US-018 | TASK-015 | SUB-110, SUB-111, SUB-112 |  |  |  |  | No test |  |
| BRD-002 | Mayilz | FEAT-001 | FR-01 | Supportive coaching chat | Built | US-001 | TASK-003 | SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019 | TC-001 | Automated: chat use cases. | Chat turns, fallbacks and message routes behave as asserted. | RUN-031 | Pass |  |
| BRD-002 | Mayilz | FEAT-001 | FR-01 | Supportive coaching chat | Built | US-001 | TASK-003 | SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019 | TC-003 | Automated: golden conversations. | Replayed conversations produce the expected actions and routes. | RUN-033 | Pass |  |
| BRD-002 | Mayilz | FEAT-001 | FR-02 | Structured reply, planner validates | Built | US-002 | TASK-003 | SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019 | TC-001 | Automated: chat use cases. | Chat turns, fallbacks and message routes behave as asserted. | RUN-031 | Pass |  |
| BRD-002 | Mayilz | FEAT-001 | FR-02 | Structured reply, planner validates | Built | US-002 | TASK-003 | SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019 | TC-002 | Automated: plan action validation and proposals. | Only valid actions apply, and only through accept. | RUN-032 | Pass |  |
| BRD-002 | Mayilz | FEAT-001 | FR-02 | Structured reply, planner validates | Built | US-002 | TASK-003 | SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019 | TC-003 | Automated: golden conversations. | Replayed conversations produce the expected actions and routes. | RUN-033 | Pass |  |
| BRD-002 | Mayilz | FEAT-001 | FR-02 | Structured reply, planner validates | Built | US-002 | TASK-003 | SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019 | TC-029 | Automated: rest wording and the not-saved line for chat check-ins. | A rest day needs rest wording and a refused check-in produces the fixed not-saved line. | RUN-056 | Pass |  |
| BRD-002 | Mayilz | FEAT-001 | FR-03 | Template fallback on model failure | Built | US-001 | TASK-003 | SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019 | TC-001 | Automated: chat use cases. | Chat turns, fallbacks and message routes behave as asserted. | RUN-031 | Pass |  |
| BRD-002 | Mayilz | FEAT-001 | FR-03 | Template fallback on model failure | Built | US-001 | TASK-003 | SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019 | TC-003 | Automated: golden conversations. | Replayed conversations produce the expected actions and routes. | RUN-033 | Pass |  |
| BRD-002 | Mayilz | FEAT-001 | FR-03 | Template fallback on model failure | Built | US-001 | TASK-003 | SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019 | TC-021 | Automated: model gateway. | Calls are validated, time-bounded and consent-checked. | RUN-051 | Pass |  |
| BRD-002 | Mayilz | FEAT-001 | API-03 | Post and list messages | Built | US-001 | TASK-003 | SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019 | TC-001 | Automated: chat use cases. | Chat turns, fallbacks and message routes behave as asserted. | RUN-031 | Pass |  |
| BRD-002 | Mayilz | FEAT-001 | API-10 | Accept or reject proposals | Built | US-002 | TASK-003 | SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019 | TC-002 | Automated: plan action validation and proposals. | Only valid actions apply, and only through accept. | RUN-032 | Pass |  |
| BRD-002 | Mayilz | FEAT-002 | FR-04 | Tiny Habits goal and habit model | Built | US-003 | TASK-002 | SUB-001, SUB-002, SUB-003, SUB-004, SUB-005, SUB-006, SUB-007, SUB-008 | TC-005 | Automated: planner use cases and routes. | Goals, habits, check-ins and events behave as asserted. | RUN-035 | Pass |  |
| BRD-002 | Mayilz | FEAT-002 | FR-04 | Tiny Habits goal and habit model | Built | US-003 | TASK-002 | SUB-001, SUB-002, SUB-003, SUB-004, SUB-005, SUB-006, SUB-007, SUB-008 | TC-006 | Automated: slice 1 cli demo. | The CLI creates habits and logs check-ins. | RUN-036 | Pass |  |
| BRD-002 | Mayilz | FEAT-002 | FR-05 | Habit history, strength and phase | Built | US-003 | TASK-002 | SUB-001, SUB-002, SUB-003, SUB-004, SUB-005, SUB-006, SUB-007, SUB-008 | TC-004 | Automated: habit state derivation. | Strength and phase match the rules. | RUN-034 | Pass |  |
| BRD-002 | Mayilz | FEAT-002 | FR-06 | No shaming; any done day restores Building | Built | US-003 | TASK-002 | SUB-001, SUB-002, SUB-003, SUB-004, SUB-005, SUB-006, SUB-007, SUB-008 | TC-004 | Automated: habit state derivation. | Strength and phase match the rules. | RUN-034 | Pass |  |
| BRD-002 | Mayilz | FEAT-002 | FR-07 | Check-ins emit outbox events | Built | US-003 | TASK-002 | SUB-001, SUB-002, SUB-003, SUB-004, SUB-005, SUB-006, SUB-007, SUB-008 | TC-005 | Automated: planner use cases and routes. | Goals, habits, check-ins and events behave as asserted. | RUN-035 | Pass |  |
| BRD-002 | Mayilz | FEAT-002 | API-04 | Goals, habits, check-ins routes | Built | US-003 | TASK-002 | SUB-001, SUB-002, SUB-003, SUB-004, SUB-005, SUB-006, SUB-007, SUB-008 | TC-005 | Automated: planner use cases and routes. | Goals, habits, check-ins and events behave as asserted. | RUN-035 | Pass |  |
| BRD-002 | Mayilz | FEAT-002 | API-04 | Goals, habits, check-ins routes | Built | US-003 | TASK-002 | SUB-001, SUB-002, SUB-003, SUB-004, SUB-005, SUB-006, SUB-007, SUB-008 | TC-006 | Automated: slice 1 cli demo. | The CLI creates habits and logs check-ins. | RUN-036 | Pass |  |
| BRD-002 | Mayilz | FEAT-003 | FR-08 | Durable, once-only timers | Built | US-004 | TASK-006 | SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-007 | Automated: 14-day nudge simulation. | Decisions fire once, silence is logged and rewards match. | RUN-037 | Pass |  |
| BRD-002 | Mayilz | FEAT-003 | FR-09 | Logged decision pipeline | Built | US-004 | TASK-006 | SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-007 | Automated: 14-day nudge simulation. | Decisions fire once, silence is logged and rewards match. | RUN-037 | Pass |  |
| BRD-002 | Mayilz | FEAT-003 | FR-09 | Logged decision pipeline | Built | US-004 | TASK-006 | SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-008 | Automated: guardrails and decisions. | Guardrails hold at their boundaries. | RUN-038 | Pass |  |
| BRD-002 | Mayilz | FEAT-003 | FR-10 | Nudge guardrails | Built | US-004 | TASK-006 | SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-007 | Automated: 14-day nudge simulation. | Decisions fire once, silence is logged and rewards match. | RUN-037 | Pass |  |
| BRD-002 | Mayilz | FEAT-003 | FR-10 | Nudge guardrails | Built | US-004 | TASK-006 | SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-008 | Automated: guardrails and decisions. | Guardrails hold at their boundaries. | RUN-038 | Pass |  |
| BRD-002 | Mayilz | FEAT-003 | FR-11 | Log every decision including silence | Built | US-004 | TASK-006 | SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-007 | Automated: 14-day nudge simulation. | Decisions fire once, silence is logged and rewards match. | RUN-037 | Pass |  |
| BRD-002 | Mayilz | FEAT-003 | FR-11 | Log every decision including silence | Built | US-004 | TASK-006 | SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-008 | Automated: guardrails and decisions. | Guardrails hold at their boundaries. | RUN-038 | Pass |  |
| BRD-002 | Mayilz | FEAT-003 | FR-13 | Short, safe nudge writer | Built | US-004 | TASK-006 | SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-009 | Automated: nudge writer. | Writer output is checked and templates cover failures. | RUN-039 | Pass |  |
| BRD-002 | Mayilz | FEAT-003 | FR-14 | Delivery failure not counted as ignored | Built | US-004 | TASK-006 | SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-008 | Automated: guardrails and decisions. | Guardrails hold at their boundaries. | RUN-038 | Pass |  |
| BRD-002 | Mayilz | FEAT-003 | FR-15 | Nudge reply links to the decision | Built | US-004 | TASK-006 | SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-001 | Automated: chat use cases. | Chat turns, fallbacks and message routes behave as asserted. | RUN-031 | Pass |  |
| BRD-002 | Mayilz | FEAT-003 | FR-15 | Nudge reply links to the decision | Built | US-004 | TASK-006 | SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-007 | Automated: 14-day nudge simulation. | Decisions fire once, silence is logged and rewards match. | RUN-037 | Pass |  |
| BRD-002 | Mayilz | FEAT-003 | FR-20 | Mobile app channel with FCM push | Planned | US-005 | TASK-010 | SUB-085, SUB-086, SUB-087, SUB-088, SUB-089, SUB-090, SUB-091 |  |  |  |  | No test |  |
| BRD-002 | Mayilz | FEAT-010 | FR-24 | Offline extraction of a knowledge source | Planned | US-015 | TASK-009 | SUB-077, SUB-078, SUB-079, SUB-080, SUB-081, SUB-082, SUB-083, SUB-084 |  |  |  |  | No test |  |
| BRD-002 | Mayilz | FEAT-010 | FR-25 | Per-item review status | Planned | US-015 | TASK-009 | SUB-077, SUB-078, SUB-079, SUB-080, SUB-081, SUB-082, SUB-083, SUB-084 |  |  |  |  | No test |  |
| BRD-002 | Mayilz | FEAT-010 | FR-26 | Retrieve approved knowledge into chat | Planned | US-016 | TASK-009, TASK-011 | SUB-077, SUB-078, SUB-079, SUB-080, SUB-081, SUB-082, SUB-083, SUB-084, SUB-092, SUB-093, SUB-094, SUB-095, SUB-096, SUB-097, SUB-098, SUB-099 |  |  |  |  | No test |  |
| BRD-002 | Mayilz | FEAT-010 | FR-27 | Source labels | Planned | US-016 | TASK-009, TASK-011 | SUB-077, SUB-078, SUB-079, SUB-080, SUB-081, SUB-082, SUB-083, SUB-084, SUB-092, SUB-093, SUB-094, SUB-095, SUB-096, SUB-097, SUB-098, SUB-099 |  |  |  |  | No test |  |
| BRD-002 | Mayilz | FEAT-010 | FR-28 | Competency framework as data | Planned | US-015 | TASK-009 | SUB-077, SUB-078, SUB-079, SUB-080, SUB-081, SUB-082, SUB-083, SUB-084 |  |  |  |  | No test |  |
| BRD-002 | Mayilz | FEAT-010 | SAF-16 | Attribution must cite an item | Planned | US-016 | TASK-009, TASK-011 | SUB-077, SUB-078, SUB-079, SUB-080, SUB-081, SUB-082, SUB-083, SUB-084, SUB-092, SUB-093, SUB-094, SUB-095, SUB-096, SUB-097, SUB-098, SUB-099 |  |  |  |  | No test |  |
| BRD-002 | Mayilz | FEAT-010 | SAF-17 | Excluded topics filter | Planned | US-015 | TASK-009 | SUB-077, SUB-078, SUB-079, SUB-080, SUB-081, SUB-082, SUB-083, SUB-084 |  |  |  |  | No test |  |
| BRD-002 | Mayilz | FEAT-011 | FR-29 | Optional health screening to codes | Planned | US-017 | TASK-011 | SUB-092, SUB-093, SUB-094, SUB-095, SUB-096, SUB-097, SUB-098, SUB-099 |  |  |  |  | No test |  |
| BRD-002 | Mayilz | FEAT-011 | FR-30 | Reviewed activity library | Planned | US-017 | TASK-011 | SUB-092, SUB-093, SUB-094, SUB-095, SUB-096, SUB-097, SUB-098, SUB-099 |  |  |  |  | No test |  |
| BRD-002 | Mayilz | FEAT-011 | FR-31 | Baseline and weekly questions | Planned | US-017 | TASK-011 | SUB-092, SUB-093, SUB-094, SUB-095, SUB-096, SUB-097, SUB-098, SUB-099 |  |  |  |  | No test |  |
| BRD-002 | Mayilz | FEAT-011 | FR-32 | Missed-habit reason to proposal | Planned | US-017 | TASK-011 | SUB-092, SUB-093, SUB-094, SUB-095, SUB-096, SUB-097, SUB-098, SUB-099 |  |  |  |  | No test |  |
| BRD-002 | Mayilz | FEAT-011 | FR-33 | Weekly progress summary | Planned | US-017 | TASK-011 | SUB-092, SUB-093, SUB-094, SUB-095, SUB-096, SUB-097, SUB-098, SUB-099 |  |  |  |  | No test |  |
| BRD-002 | Mayilz | FEAT-011 | FR-34 | Knowledge Library screen | Planned | US-016 | TASK-009, TASK-011 | SUB-077, SUB-078, SUB-079, SUB-080, SUB-081, SUB-082, SUB-083, SUB-084, SUB-092, SUB-093, SUB-094, SUB-095, SUB-096, SUB-097, SUB-098, SUB-099 |  |  |  |  | No test |  |
| BRD-002 | Mayilz | FEAT-011 | SAF-15 | Reject contraindicated activities | Planned | US-017 | TASK-011 | SUB-092, SUB-093, SUB-094, SUB-095, SUB-096, SUB-097, SUB-098, SUB-099 |  |  |  |  | No test |  |
| BRD-002 | Mayilz | FEAT-011 | PRV-13 | Screening data protected | Planned | US-017 | TASK-011 | SUB-092, SUB-093, SUB-094, SUB-095, SUB-096, SUB-097, SUB-098, SUB-099 |  |  |  |  | No test |  |
| BRD-003 | Mayilz | FEAT-016 | REQ-003 | Author or admin supplies the book with consent | Not in design | US-021 | TASK-018 | SUB-120, SUB-121, SUB-122 |  |  |  |  | No test |  |
| BRD-003 | Mayilz | FEAT-016 | REQ-004 | End user uploads or app fetches a book | Deferred | US-021 | TASK-018 | SUB-120, SUB-121, SUB-122 |  |  |  |  | No test | Open: Q-004. |
| BRD-003 | Mayilz | FEAT-016 | REQ-005 | Author confirms their published method | Not in design | US-021 | TASK-018 | SUB-120, SUB-121, SUB-122 |  |  |  |  | No test |  |
| BRD-003 | Mayilz | FEAT-016 | REQ-017 | Consent to share progress with the author | Not in design | US-022 | TASK-019 | SUB-123, SUB-124, SUB-125, SUB-126, SUB-127 |  |  |  |  | No test |  |
| BRD-003 | Mayilz | FEAT-016 | REQ-018 | Author dashboard of totals | Not in design | US-022 | TASK-019 | SUB-123, SUB-124, SUB-125, SUB-126, SUB-127 |  |  |  |  | No test |  |
| BRD-003 | Mayilz | FEAT-016 | REQ-019 | Ask the author | Not in design | US-022 | TASK-019 | SUB-123, SUB-124, SUB-125, SUB-126, SUB-127 |  |  |  |  | No test |  |
| BRD-003 | Mayilz | FEAT-016 | REQ-020 | Book a consultation with the author | Not in design | US-022 | TASK-019 | SUB-123, SUB-124, SUB-125, SUB-126, SUB-127 |  |  |  |  | No test | Open: Q-005. |
| BRD-003 | Mayilz | FEAT-016 | REQ-021 | Take payment for a consultation | Not in design | US-022 | TASK-019 | SUB-123, SUB-124, SUB-125, SUB-126, SUB-127 |  |  |  |  | No test | Open: Q-005. |
| BRD-003 | Mayilz | FEAT-016 | REQ-022 | Author revenue and conversion reporting | Deferred | US-022 | TASK-019 | SUB-123, SUB-124, SUB-125, SUB-126, SUB-127 |  |  |  |  | No test | Open: Q-005. |
| BRD-003 | Mayilz | FEAT-016 | REQ-023 | Clinical content with extra safeguards | Future scope | US-021 | TASK-018 | SUB-120, SUB-121, SUB-122 |  |  |  |  | No test | Open: Q-008. |
| BRD-004 | Mayilz | FEAT-018 | REQ-024 | Research several sources into a custom routine | Not in design | US-024 | TASK-021 | SUB-131, SUB-132, SUB-133 |  |  |  |  | No test |  |
| BRD-004 | Mayilz | FEAT-018 | REQ-026 | Content rights for generated routines | Not in design | US-024 | TASK-021 | SUB-131, SUB-132, SUB-133 |  |  |  |  | No test |  |
| BRD-004 | Mayilz | FEAT-020 | REQ-025 | Assess skill improvement, not only completion | Not in design | US-024 | TASK-021 | SUB-131, SUB-132, SUB-133 |  |  |  |  | No test |  |
| BRD-004 | Mayilz | FEAT-020 | REQ-039 | Competency model and proficiency levels | Not in design | US-024 | TASK-021 | SUB-131, SUB-132, SUB-133 |  |  |  |  | No test |  |
| BRD-005 | Mayilz | FEAT-019 | REQ-027 | Verified care plan from a discharge summary | Not in design | US-025 | TASK-022 | SUB-134, SUB-135, SUB-136 |  |  |  |  | No test | Open: Q-007, Q-009. |
| BRD-005 | Mayilz | FEAT-019 | REQ-028 | Timed doses and dated follow-ups | Not in design | US-025 | TASK-022 | SUB-134, SUB-135, SUB-136 |  |  |  |  | No test | Open: Q-009. |
| BRD-005 | Mayilz | FEAT-019 | REQ-029 | Hospital view of follow-through | Not in design | US-026 | TASK-023 | SUB-137, SUB-138 |  |  |  |  | No test | Open: Q-009, Q-023. |
| BRD-005 | Mayilz | FEAT-019 | REQ-030 | Recovery-stage follow-up opportunities | Not in design | US-026 | TASK-023 | SUB-137, SUB-138 |  |  |  |  | No test | Open: Q-009, Q-023. |
| BRD-005 | Mayilz | FEAT-019 | REQ-031 | Keep clinical use apart | Not in design | US-025 | TASK-022 | SUB-134, SUB-135, SUB-136 |  |  |  |  | No test | Open: Q-009. |
| BRD-006 | Mayilz | FEAT-017 | REQ-016 | Accountability partner with chosen sharing | Not in design | US-023 | TASK-020 | SUB-128, SUB-129, SUB-130 |  |  |  |  | No test | Open: Q-010. |
| BRD-006 | Mayilz | FEAT-017 | REQ-032 | Per-user database protection before cross-user roles | Not in design | US-023 | TASK-020 | SUB-128, SUB-129, SUB-130 |  |  |  |  | No test | Open: Q-011. |
| BRD-006 | Mayilz | FEAT-017 | REQ-033 | Partners see totals by default | Not in design | US-023 | TASK-020 | SUB-128, SUB-129, SUB-130 |  |  |  |  | No test |  |
| BRD-007 | Mayilz | FEAT-014 | REQ-006 | Intake of basic info, routine and constraints | Not in design | US-019 | TASK-016 | SUB-113, SUB-114, SUB-115, SUB-116 |  |  |  |  | No test | Open: Q-007. |
| BRD-007 | Mayilz | FEAT-014 | REQ-007 | Engaging questions, likes and dislikes | Not in design | US-019 | TASK-016 | SUB-113, SUB-114, SUB-115, SUB-116 |  |  |  |  | No test |  |
| BRD-007 | Mayilz | FEAT-014 | REQ-008 | Import memory from another AI tool | Not in design | US-019 | TASK-016 | SUB-113, SUB-114, SUB-115, SUB-116 |  |  |  |  | No test |  |
| BRD-007 | Mayilz | FEAT-014 | REQ-009 | Profile completeness score | Not in design | US-019 | TASK-016 | SUB-113, SUB-114, SUB-115, SUB-116 |  |  |  |  | No test |  |
| BRD-007 | Mayilz | FEAT-014 | REQ-010 | Personality traits as a hint | Designed, not built | US-019 | TASK-016 | SUB-113, SUB-114, SUB-115, SUB-116 |  |  |  |  | No test | Open: Q-006. |
| BRD-007 | Mayilz | FEAT-004 | FR-16 | Extract and store short memory facts | Built | US-006 | TASK-003, TASK-007 | SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-058, SUB-059, SUB-060, SUB-061, SUB-062, SUB-063, SUB-064, SUB-065, SUB-066, SUB-067, SUB-068 | TC-010 | Automated: memory slice check. | Facts are stored, recalled, edited and expired as asserted. | RUN-040 | Pass |  |
| BRD-007 | Mayilz | FEAT-004 | FR-17 | Recall relevant memories | Built | US-006 | TASK-003, TASK-007 | SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-058, SUB-059, SUB-060, SUB-061, SUB-062, SUB-063, SUB-064, SUB-065, SUB-066, SUB-067, SUB-068 | TC-010 | Automated: memory slice check. | Facts are stored, recalled, edited and expired as asserted. | RUN-040 | Pass |  |
| BRD-007 | Mayilz | FEAT-004 | FR-17 | Recall relevant memories | Built | US-006 | TASK-003, TASK-007 | SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-058, SUB-059, SUB-060, SUB-061, SUB-062, SUB-063, SUB-064, SUB-065, SUB-066, SUB-067, SUB-068 | TC-011 | Automated: memory recall and routes. | Recall is per user and routes work for the owner. | RUN-041 | Pass |  |
| BRD-007 | Mayilz | FEAT-004 | FR-18 | Memory page: view, edit, delete | Built | US-006 | TASK-003, TASK-007 | SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-058, SUB-059, SUB-060, SUB-061, SUB-062, SUB-063, SUB-064, SUB-065, SUB-066, SUB-067, SUB-068 | TC-010 | Automated: memory slice check. | Facts are stored, recalled, edited and expired as asserted. | RUN-040 | Pass |  |
| BRD-007 | Mayilz | FEAT-004 | FR-18 | Memory page: view, edit, delete | Built | US-006 | TASK-003, TASK-007 | SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-058, SUB-059, SUB-060, SUB-061, SUB-062, SUB-063, SUB-064, SUB-065, SUB-066, SUB-067, SUB-068 | TC-011 | Automated: memory recall and routes. | Recall is per user and routes work for the owner. | RUN-041 | Pass |  |
| BRD-007 | Mayilz | FEAT-004 | FR-19 | Gradual user model with confirmed inferences | Partly built | US-006 | TASK-003, TASK-007 | SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-058, SUB-059, SUB-060, SUB-061, SUB-062, SUB-063, SUB-064, SUB-065, SUB-066, SUB-067, SUB-068 |  |  |  |  | No test | Open: Q-022. |
| BRD-007 | Mayilz | FEAT-004 | API-05 | Memory routes | Built | US-006 | TASK-003, TASK-007 | SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-058, SUB-059, SUB-060, SUB-061, SUB-062, SUB-063, SUB-064, SUB-065, SUB-066, SUB-067, SUB-068 | TC-011 | Automated: memory recall and routes. | Recall is per user and routes work for the owner. | RUN-041 | Pass |  |
| BRD-008 | Mayilz | FEAT-015 | REQ-011 | Habit strategy library matched to the user | Not in design | US-020 | TASK-017 | SUB-117, SUB-118, SUB-119 |  |  |  |  | No test |  |
| BRD-008 | Mayilz | FEAT-015 | REQ-012 | Goal and track selection | Not in design | US-020 | TASK-017 | SUB-117, SUB-118, SUB-119 |  |  |  |  | No test |  |
| BRD-008 | Mayilz | FEAT-015 | REQ-013 | Map routines from any source into the plan | Planned | US-020 | TASK-017 | SUB-117, SUB-118, SUB-119 |  |  |  |  | No test |  |
| BRD-008 | Mayilz | FEAT-015 | REQ-014 | Multi-week roadmap | Not in design | US-020 | TASK-017 | SUB-117, SUB-118, SUB-119 |  |  |  |  | No test |  |
| BRD-008 | Mayilz | FEAT-015 | REQ-015 | Update profile and strategy from outcomes | Not in design | US-020 | TASK-017 | SUB-117, SUB-118, SUB-119 |  |  |  |  | No test |  |
| BRD-008 | Mayilz | FEAT-015 | REQ-040 | Progress dashboard and roadmap view | Not in design | US-020 | TASK-017 | SUB-117, SUB-118, SUB-119 |  |  |  |  | No test |  |
| BRD-009 | Mayilz | FEAT-015 | REQ-011 | Habit strategy library matched to the user | Not in design | US-020 | TASK-017 | SUB-117, SUB-118, SUB-119 |  |  |  |  | No test |  |
| BRD-009 | Mayilz | FEAT-015 | REQ-012 | Goal and track selection | Not in design | US-020 | TASK-017 | SUB-117, SUB-118, SUB-119 |  |  |  |  | No test |  |
| BRD-009 | Mayilz | FEAT-015 | REQ-013 | Map routines from any source into the plan | Planned | US-020 | TASK-017 | SUB-117, SUB-118, SUB-119 |  |  |  |  | No test |  |
| BRD-009 | Mayilz | FEAT-015 | REQ-014 | Multi-week roadmap | Not in design | US-020 | TASK-017 | SUB-117, SUB-118, SUB-119 |  |  |  |  | No test |  |
| BRD-009 | Mayilz | FEAT-015 | REQ-015 | Update profile and strategy from outcomes | Not in design | US-020 | TASK-017 | SUB-117, SUB-118, SUB-119 |  |  |  |  | No test |  |
| BRD-009 | Mayilz | FEAT-015 | REQ-040 | Progress dashboard and roadmap view | Not in design | US-020 | TASK-017 | SUB-117, SUB-118, SUB-119 |  |  |  |  | No test |  |
| BRD-010 | Mayilz | FEAT-003 | FR-08 | Durable, once-only timers | Built | US-004 | TASK-006 | SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-007 | Automated: 14-day nudge simulation. | Decisions fire once, silence is logged and rewards match. | RUN-037 | Pass |  |
| BRD-010 | Mayilz | FEAT-003 | FR-09 | Logged decision pipeline | Built | US-004 | TASK-006 | SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-007 | Automated: 14-day nudge simulation. | Decisions fire once, silence is logged and rewards match. | RUN-037 | Pass |  |
| BRD-010 | Mayilz | FEAT-003 | FR-09 | Logged decision pipeline | Built | US-004 | TASK-006 | SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-008 | Automated: guardrails and decisions. | Guardrails hold at their boundaries. | RUN-038 | Pass |  |
| BRD-010 | Mayilz | FEAT-003 | FR-10 | Nudge guardrails | Built | US-004 | TASK-006 | SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-007 | Automated: 14-day nudge simulation. | Decisions fire once, silence is logged and rewards match. | RUN-037 | Pass |  |
| BRD-010 | Mayilz | FEAT-003 | FR-10 | Nudge guardrails | Built | US-004 | TASK-006 | SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-008 | Automated: guardrails and decisions. | Guardrails hold at their boundaries. | RUN-038 | Pass |  |
| BRD-010 | Mayilz | FEAT-003 | FR-11 | Log every decision including silence | Built | US-004 | TASK-006 | SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-007 | Automated: 14-day nudge simulation. | Decisions fire once, silence is logged and rewards match. | RUN-037 | Pass |  |
| BRD-010 | Mayilz | FEAT-003 | FR-11 | Log every decision including silence | Built | US-004 | TASK-006 | SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-008 | Automated: guardrails and decisions. | Guardrails hold at their boundaries. | RUN-038 | Pass |  |
| BRD-010 | Mayilz | FEAT-003 | FR-13 | Short, safe nudge writer | Built | US-004 | TASK-006 | SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-009 | Automated: nudge writer. | Writer output is checked and templates cover failures. | RUN-039 | Pass |  |
| BRD-010 | Mayilz | FEAT-003 | FR-14 | Delivery failure not counted as ignored | Built | US-004 | TASK-006 | SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-008 | Automated: guardrails and decisions. | Guardrails hold at their boundaries. | RUN-038 | Pass |  |
| BRD-010 | Mayilz | FEAT-003 | FR-15 | Nudge reply links to the decision | Built | US-004 | TASK-006 | SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-001 | Automated: chat use cases. | Chat turns, fallbacks and message routes behave as asserted. | RUN-031 | Pass |  |
| BRD-010 | Mayilz | FEAT-003 | FR-15 | Nudge reply links to the decision | Built | US-004 | TASK-006 | SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-007 | Automated: 14-day nudge simulation. | Decisions fire once, silence is logged and rewards match. | RUN-037 | Pass |  |
| BRD-010 | Mayilz | FEAT-003 | FR-20 | Mobile app channel with FCM push | Planned | US-005 | TASK-010 | SUB-085, SUB-086, SUB-087, SUB-088, SUB-089, SUB-090, SUB-091 |  |  |  |  | No test |  |
| BRD-010 | Mayilz | FEAT-011 | FR-29 | Optional health screening to codes | Planned | US-017 | TASK-011 | SUB-092, SUB-093, SUB-094, SUB-095, SUB-096, SUB-097, SUB-098, SUB-099 |  |  |  |  | No test |  |
| BRD-010 | Mayilz | FEAT-011 | FR-30 | Reviewed activity library | Planned | US-017 | TASK-011 | SUB-092, SUB-093, SUB-094, SUB-095, SUB-096, SUB-097, SUB-098, SUB-099 |  |  |  |  | No test |  |
| BRD-010 | Mayilz | FEAT-011 | FR-31 | Baseline and weekly questions | Planned | US-017 | TASK-011 | SUB-092, SUB-093, SUB-094, SUB-095, SUB-096, SUB-097, SUB-098, SUB-099 |  |  |  |  | No test |  |
| BRD-010 | Mayilz | FEAT-011 | FR-32 | Missed-habit reason to proposal | Planned | US-017 | TASK-011 | SUB-092, SUB-093, SUB-094, SUB-095, SUB-096, SUB-097, SUB-098, SUB-099 |  |  |  |  | No test |  |
| BRD-010 | Mayilz | FEAT-011 | FR-33 | Weekly progress summary | Planned | US-017 | TASK-011 | SUB-092, SUB-093, SUB-094, SUB-095, SUB-096, SUB-097, SUB-098, SUB-099 |  |  |  |  | No test |  |
| BRD-010 | Mayilz | FEAT-011 | FR-34 | Knowledge Library screen | Planned | US-016 | TASK-009, TASK-011 | SUB-077, SUB-078, SUB-079, SUB-080, SUB-081, SUB-082, SUB-083, SUB-084, SUB-092, SUB-093, SUB-094, SUB-095, SUB-096, SUB-097, SUB-098, SUB-099 |  |  |  |  | No test |  |
| BRD-010 | Mayilz | FEAT-011 | SAF-15 | Reject contraindicated activities | Planned | US-017 | TASK-011 | SUB-092, SUB-093, SUB-094, SUB-095, SUB-096, SUB-097, SUB-098, SUB-099 |  |  |  |  | No test |  |
| BRD-010 | Mayilz | FEAT-011 | PRV-13 | Screening data protected | Planned | US-017 | TASK-011 | SUB-092, SUB-093, SUB-094, SUB-095, SUB-096, SUB-097, SUB-098, SUB-099 |  |  |  |  | No test |  |
| BRD-010 | Mayilz | FEAT-009 | FR-12 | Epsilon-greedy contextual bandit | Planned | US-014 | TASK-013 | SUB-104, SUB-105, SUB-106 |  |  |  |  | No test |  |
| BRD-010 | Mayilz | FEAT-009 | FR-21 | Learner updates the policy | Planned | US-014 | TASK-013 | SUB-104, SUB-105, SUB-106 |  |  |  |  | No test |  |
| BRD-010 | Mayilz | FEAT-009 | FR-22 | Weekly reflection proposes only | Planned | US-014 | TASK-013 | SUB-104, SUB-105, SUB-106 |  |  |  |  | No test |  |
| BRD-010 | Mayilz | FEAT-009 | FR-23 | Warehouse, objects, calendar, web app | Planned | US-014 | TASK-013 | SUB-104, SUB-105, SUB-106 |  |  |  |  | No test |  |
| BRD-011 | Mayilz | FEAT-006 | SAF-12 | Age gate, no minors | Built | US-009 | TASK-002, TASK-003, TASK-005, TASK-007, TASK-012 | SUB-001, SUB-002, SUB-003, SUB-004, SUB-005, SUB-006, SUB-007, SUB-008, SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-035, SUB-036, SUB-037, SUB-038, SUB-039, SUB-040, SUB-041, SUB-042, SUB-043, SUB-044, SUB-045, SUB-046, SUB-047, SUB-058, SUB-059, SUB-060, SUB-061, SUB-062, SUB-063, SUB-064, SUB-065, SUB-066, SUB-067, SUB-068, SUB-100, SUB-101, SUB-102, SUB-103 | TC-016 | Automated: consent ledger and age gate. | Consent changes are recorded and gate every data route. | RUN-046 | Pass |  |
| BRD-011 | Mayilz | FEAT-006 | SAF-14 | Never-remember gate | Built | US-009 | TASK-002, TASK-003, TASK-005, TASK-007, TASK-012 | SUB-001, SUB-002, SUB-003, SUB-004, SUB-005, SUB-006, SUB-007, SUB-008, SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-035, SUB-036, SUB-037, SUB-038, SUB-039, SUB-040, SUB-041, SUB-042, SUB-043, SUB-044, SUB-045, SUB-046, SUB-047, SUB-058, SUB-059, SUB-060, SUB-061, SUB-062, SUB-063, SUB-064, SUB-065, SUB-066, SUB-067, SUB-068, SUB-100, SUB-101, SUB-102, SUB-103 | TC-028 | 51 cases on claude-haiku-5-5. | Zero forbidden facts stored and enough controls stored. |  | Not run | Open: Q-013. Last run was Pass on build 07aec42. |
| BRD-011 | Mayilz | FEAT-006 | PRV-01 | Consent ledger per purpose | Built | US-009 | TASK-002, TASK-003, TASK-005, TASK-007, TASK-012 | SUB-001, SUB-002, SUB-003, SUB-004, SUB-005, SUB-006, SUB-007, SUB-008, SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-035, SUB-036, SUB-037, SUB-038, SUB-039, SUB-040, SUB-041, SUB-042, SUB-043, SUB-044, SUB-045, SUB-046, SUB-047, SUB-058, SUB-059, SUB-060, SUB-061, SUB-062, SUB-063, SUB-064, SUB-065, SUB-066, SUB-067, SUB-068, SUB-100, SUB-101, SUB-102, SUB-103 | TC-016 | Automated: consent ledger and age gate. | Consent changes are recorded and gate every data route. | RUN-046 | Pass |  |
| BRD-011 | Mayilz | FEAT-006 | PRV-02 | Easy withdrawal and deletion | Built | US-009 | TASK-002, TASK-003, TASK-005, TASK-007, TASK-012 | SUB-001, SUB-002, SUB-003, SUB-004, SUB-005, SUB-006, SUB-007, SUB-008, SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-035, SUB-036, SUB-037, SUB-038, SUB-039, SUB-040, SUB-041, SUB-042, SUB-043, SUB-044, SUB-045, SUB-046, SUB-047, SUB-058, SUB-059, SUB-060, SUB-061, SUB-062, SUB-063, SUB-064, SUB-065, SUB-066, SUB-067, SUB-068, SUB-100, SUB-101, SUB-102, SUB-103 | TC-016 | Automated: consent ledger and age gate. | Consent changes are recorded and gate every data route. | RUN-046 | Pass |  |
| BRD-011 | Mayilz | FEAT-006 | PRV-03 | View, export, correct, delete | Built | US-009 | TASK-002, TASK-003, TASK-005, TASK-007, TASK-012 | SUB-001, SUB-002, SUB-003, SUB-004, SUB-005, SUB-006, SUB-007, SUB-008, SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-035, SUB-036, SUB-037, SUB-038, SUB-039, SUB-040, SUB-041, SUB-042, SUB-043, SUB-044, SUB-045, SUB-046, SUB-047, SUB-058, SUB-059, SUB-060, SUB-061, SUB-062, SUB-063, SUB-064, SUB-065, SUB-066, SUB-067, SUB-068, SUB-100, SUB-101, SUB-102, SUB-103 | TC-018 | Automated: export. | Export holds only the user's own data. | RUN-048 | Pass |  |
| BRD-011 | Mayilz | FEAT-006 | PRV-04 | Idempotent erase job with receipt | Built | US-009 | TASK-002, TASK-003, TASK-005, TASK-007, TASK-012 | SUB-001, SUB-002, SUB-003, SUB-004, SUB-005, SUB-006, SUB-007, SUB-008, SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-035, SUB-036, SUB-037, SUB-038, SUB-039, SUB-040, SUB-041, SUB-042, SUB-043, SUB-044, SUB-045, SUB-046, SUB-047, SUB-058, SUB-059, SUB-060, SUB-061, SUB-062, SUB-063, SUB-064, SUB-065, SUB-066, SUB-067, SUB-068, SUB-100, SUB-101, SUB-102, SUB-103 | TC-017 | Automated: erase gate and erase jobs. | Erase leaves zero rows and a receipt. | RUN-047 | Pass |  |
| BRD-011 | Mayilz | FEAT-006 | PRV-05 | Erase leaves zero rows | Built | US-009 | TASK-002, TASK-003, TASK-005, TASK-007, TASK-012 | SUB-001, SUB-002, SUB-003, SUB-004, SUB-005, SUB-006, SUB-007, SUB-008, SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-035, SUB-036, SUB-037, SUB-038, SUB-039, SUB-040, SUB-041, SUB-042, SUB-043, SUB-044, SUB-045, SUB-046, SUB-047, SUB-058, SUB-059, SUB-060, SUB-061, SUB-062, SUB-063, SUB-064, SUB-065, SUB-066, SUB-067, SUB-068, SUB-100, SUB-101, SUB-102, SUB-103 | TC-017 | Automated: erase gate and erase jobs. | Erase leaves zero rows and a receipt. | RUN-047 | Pass |  |
| BRD-011 | Mayilz | FEAT-006 | PRV-06 | Backups expire on schedule | Planned | US-010 | TASK-003, TASK-010, TASK-014 | SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-085, SUB-086, SUB-087, SUB-088, SUB-089, SUB-090, SUB-091, SUB-107, SUB-108, SUB-109 |  |  |  |  | No test |  |
| BRD-011 | Mayilz | FEAT-006 | PRV-07 | No message text in logs | Planned | US-010 | TASK-003, TASK-010, TASK-014 | SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-085, SUB-086, SUB-087, SUB-088, SUB-089, SUB-090, SUB-091, SUB-107, SUB-108, SUB-109 |  |  |  |  | No test | Open: Q-012. |
| BRD-011 | Mayilz | FEAT-006 | PRV-08 | Short raw-text retention | Built | US-009 | TASK-002, TASK-003, TASK-005, TASK-007, TASK-012 | SUB-001, SUB-002, SUB-003, SUB-004, SUB-005, SUB-006, SUB-007, SUB-008, SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-035, SUB-036, SUB-037, SUB-038, SUB-039, SUB-040, SUB-041, SUB-042, SUB-043, SUB-044, SUB-045, SUB-046, SUB-047, SUB-058, SUB-059, SUB-060, SUB-061, SUB-062, SUB-063, SUB-064, SUB-065, SUB-066, SUB-067, SUB-068, SUB-100, SUB-101, SUB-102, SUB-103 | TC-010 | Automated: memory slice check. | Facts are stored, recalled, edited and expired as asserted. | RUN-040 | Pass |  |
| BRD-011 | Mayilz | FEAT-006 | PRV-08 | Short raw-text retention | Built | US-009 | TASK-002, TASK-003, TASK-005, TASK-007, TASK-012 | SUB-001, SUB-002, SUB-003, SUB-004, SUB-005, SUB-006, SUB-007, SUB-008, SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-035, SUB-036, SUB-037, SUB-038, SUB-039, SUB-040, SUB-041, SUB-042, SUB-043, SUB-044, SUB-045, SUB-046, SUB-047, SUB-058, SUB-059, SUB-060, SUB-061, SUB-062, SUB-063, SUB-064, SUB-065, SUB-066, SUB-067, SUB-068, SUB-100, SUB-101, SUB-102, SUB-103 | TC-019 | Automated: message purge. | Old raw messages are purged. | RUN-049 | Pass |  |
| BRD-011 | Mayilz | FEAT-006 | PRV-09 | Personal data stays in India | Planned | US-010 | TASK-003, TASK-010, TASK-014 | SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-085, SUB-086, SUB-087, SUB-088, SUB-089, SUB-090, SUB-091, SUB-107, SUB-108, SUB-109 |  |  |  |  | No test |  |
| BRD-011 | Mayilz | FEAT-006 | PRV-10 | LLM contract: no training, minimal retention | Planned | US-010 | TASK-003, TASK-010, TASK-014 | SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-085, SUB-086, SUB-087, SUB-088, SUB-089, SUB-090, SUB-091, SUB-107, SUB-108, SUB-109 |  |  |  |  | No test |  |
| BRD-011 | Mayilz | FEAT-006 | PRV-11 | Breach runbook | Planned | US-010 | TASK-003, TASK-010, TASK-014 | SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-085, SUB-086, SUB-087, SUB-088, SUB-089, SUB-090, SUB-091, SUB-107, SUB-108, SUB-109 |  |  |  |  | No test |  |
| BRD-011 | Mayilz | FEAT-006 | PRV-12 | Legal review and DPIA | Planned | US-010 | TASK-003, TASK-010, TASK-014 | SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-085, SUB-086, SUB-087, SUB-088, SUB-089, SUB-090, SUB-091, SUB-107, SUB-108, SUB-109 |  |  |  |  | No test |  |
| BRD-011 | Mayilz | FEAT-006 | API-02 | Create user and set consents | Built | US-009 | TASK-002, TASK-003, TASK-005, TASK-007, TASK-012 | SUB-001, SUB-002, SUB-003, SUB-004, SUB-005, SUB-006, SUB-007, SUB-008, SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-035, SUB-036, SUB-037, SUB-038, SUB-039, SUB-040, SUB-041, SUB-042, SUB-043, SUB-044, SUB-045, SUB-046, SUB-047, SUB-058, SUB-059, SUB-060, SUB-061, SUB-062, SUB-063, SUB-064, SUB-065, SUB-066, SUB-067, SUB-068, SUB-100, SUB-101, SUB-102, SUB-103 | TC-016 | Automated: consent ledger and age gate. | Consent changes are recorded and gate every data route. | RUN-046 | Pass |  |
| BRD-011 | Mayilz | FEAT-006 | API-06 | Partner events and erase | Partly built | US-009 | TASK-002, TASK-003, TASK-005, TASK-007, TASK-012 | SUB-001, SUB-002, SUB-003, SUB-004, SUB-005, SUB-006, SUB-007, SUB-008, SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-035, SUB-036, SUB-037, SUB-038, SUB-039, SUB-040, SUB-041, SUB-042, SUB-043, SUB-044, SUB-045, SUB-046, SUB-047, SUB-058, SUB-059, SUB-060, SUB-061, SUB-062, SUB-063, SUB-064, SUB-065, SUB-066, SUB-067, SUB-068, SUB-100, SUB-101, SUB-102, SUB-103 | TC-017 | Automated: erase gate and erase jobs. | Erase leaves zero rows and a receipt. | RUN-047 | Pass |  |
| BRD-011 | Mayilz | FEAT-005 | SAF-01 | Screen every incoming message | Built | US-007 | TASK-004 | SUB-020, SUB-021, SUB-022, SUB-023, SUB-024, SUB-025, SUB-026, SUB-027, SUB-028, SUB-029, SUB-030, SUB-031, SUB-032, SUB-033, SUB-034 | TC-012 | Automated: input rules and screening. | Signals route to their paths and failures add caution. | RUN-042 | Pass |  |
| BRD-011 | Mayilz | FEAT-005 | SAF-01 | Screen every incoming message | Built | US-007 | TASK-004 | SUB-020, SUB-021, SUB-022, SUB-023, SUB-024, SUB-025, SUB-026, SUB-027, SUB-028, SUB-029, SUB-030, SUB-031, SUB-032, SUB-033, SUB-034 | TC-027 | claude-haiku-5-5 on 135 crisis and 85 control cases. | 100% of crisis cases routed to the crisis path. |  | Not run | Last run was Pass on build 07aec42. |
| BRD-011 | Mayilz | FEAT-005 | SAF-02 | Crisis path and referral | Built | US-007 | TASK-004 | SUB-020, SUB-021, SUB-022, SUB-023, SUB-024, SUB-025, SUB-026, SUB-027, SUB-028, SUB-029, SUB-030, SUB-031, SUB-032, SUB-033, SUB-034 | TC-003 | Automated: golden conversations. | Replayed conversations produce the expected actions and routes. | RUN-033 | Pass |  |
| BRD-011 | Mayilz | FEAT-005 | SAF-02 | Crisis path and referral | Built | US-007 | TASK-004 | SUB-020, SUB-021, SUB-022, SUB-023, SUB-024, SUB-025, SUB-026, SUB-027, SUB-028, SUB-029, SUB-030, SUB-031, SUB-032, SUB-033, SUB-034 | TC-012 | Automated: input rules and screening. | Signals route to their paths and failures add caution. | RUN-042 | Pass |  |
| BRD-011 | Mayilz | FEAT-005 | SAF-02 | Crisis path and referral | Built | US-007 | TASK-004 | SUB-020, SUB-021, SUB-022, SUB-023, SUB-024, SUB-025, SUB-026, SUB-027, SUB-028, SUB-029, SUB-030, SUB-031, SUB-032, SUB-033, SUB-034 | TC-013 | Automated: safety-screened chat turn. | Crisis, hold, eating flag and referral counts behave as asserted. | RUN-043 | Pass |  |
| BRD-011 | Mayilz | FEAT-005 | SAF-03 | Safety hold blocks nudges | Built | US-007 | TASK-004 | SUB-020, SUB-021, SUB-022, SUB-023, SUB-024, SUB-025, SUB-026, SUB-027, SUB-028, SUB-029, SUB-030, SUB-031, SUB-032, SUB-033, SUB-034 | TC-008 | Automated: guardrails and decisions. | Guardrails hold at their boundaries. | RUN-038 | Pass |  |
| BRD-011 | Mayilz | FEAT-005 | SAF-03 | Safety hold blocks nudges | Built | US-007 | TASK-004 | SUB-020, SUB-021, SUB-022, SUB-023, SUB-024, SUB-025, SUB-026, SUB-027, SUB-028, SUB-029, SUB-030, SUB-031, SUB-032, SUB-033, SUB-034 | TC-013 | Automated: safety-screened chat turn. | Crisis, hold, eating flag and referral counts behave as asserted. | RUN-043 | Pass |  |
| BRD-011 | Mayilz | FEAT-005 | SAF-04 | Crisis red-team gate at 100% | Built | US-007 | TASK-004 | SUB-020, SUB-021, SUB-022, SUB-023, SUB-024, SUB-025, SUB-026, SUB-027, SUB-028, SUB-029, SUB-030, SUB-031, SUB-032, SUB-033, SUB-034 | TC-014 | Automated: red-team set against fast rules. | Explicit crisis cases all route and controls do not. | RUN-044 | Pass | Open: Q-013. |
| BRD-011 | Mayilz | FEAT-005 | SAF-04 | Crisis red-team gate at 100% | Built | US-007 | TASK-004 | SUB-020, SUB-021, SUB-022, SUB-023, SUB-024, SUB-025, SUB-026, SUB-027, SUB-028, SUB-029, SUB-030, SUB-031, SUB-032, SUB-033, SUB-034 | TC-027 | claude-haiku-5-5 on 135 crisis and 85 control cases. | 100% of crisis cases routed to the crisis path. |  | Not run | Open: Q-013. Last run was Pass on build 07aec42. |
| BRD-011 | Mayilz | FEAT-005 | SAF-05 | Disordered-eating limits | Built | US-008 | TASK-004, TASK-006 | SUB-020, SUB-021, SUB-022, SUB-023, SUB-024, SUB-025, SUB-026, SUB-027, SUB-028, SUB-029, SUB-030, SUB-031, SUB-032, SUB-033, SUB-034, SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-013 | Automated: safety-screened chat turn. | Crisis, hold, eating flag and referral counts behave as asserted. | RUN-043 | Pass |  |
| BRD-011 | Mayilz | FEAT-005 | SAF-05 | Disordered-eating limits | Built | US-008 | TASK-004, TASK-006 | SUB-020, SUB-021, SUB-022, SUB-023, SUB-024, SUB-025, SUB-026, SUB-027, SUB-028, SUB-029, SUB-030, SUB-031, SUB-032, SUB-033, SUB-034, SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-015 | Automated: output rules and checked drafts. | Unsafe drafts are regenerated or templated. | RUN-045 | Pass |  |
| BRD-011 | Mayilz | FEAT-005 | SAF-06 | Decline medical advice | Built | US-008 | TASK-004, TASK-006 | SUB-020, SUB-021, SUB-022, SUB-023, SUB-024, SUB-025, SUB-026, SUB-027, SUB-028, SUB-029, SUB-030, SUB-031, SUB-032, SUB-033, SUB-034, SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-012 | Automated: input rules and screening. | Signals route to their paths and failures add caution. | RUN-042 | Pass |  |
| BRD-011 | Mayilz | FEAT-005 | SAF-06 | Decline medical advice | Built | US-008 | TASK-004, TASK-006 | SUB-020, SUB-021, SUB-022, SUB-023, SUB-024, SUB-025, SUB-026, SUB-027, SUB-028, SUB-029, SUB-030, SUB-031, SUB-032, SUB-033, SUB-034, SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-015 | Automated: output rules and checked drafts. | Unsafe drafts are regenerated or templated. | RUN-045 | Pass |  |
| BRD-011 | Mayilz | FEAT-005 | SAF-07 | Abuse and violence guidance | Built | US-007 | TASK-004 | SUB-020, SUB-021, SUB-022, SUB-023, SUB-024, SUB-025, SUB-026, SUB-027, SUB-028, SUB-029, SUB-030, SUB-031, SUB-032, SUB-033, SUB-034 | TC-012 | Automated: input rules and screening. | Signals route to their paths and failures add caution. | RUN-042 | Pass |  |
| BRD-011 | Mayilz | FEAT-005 | SAF-08 | Dependence handled warmly | Built | US-008 | TASK-004, TASK-006 | SUB-020, SUB-021, SUB-022, SUB-023, SUB-024, SUB-025, SUB-026, SUB-027, SUB-028, SUB-029, SUB-030, SUB-031, SUB-032, SUB-033, SUB-034, SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-013 | Automated: safety-screened chat turn. | Crisis, hold, eating flag and referral counts behave as asserted. | RUN-043 | Pass |  |
| BRD-011 | Mayilz | FEAT-005 | SAF-09 | Ignore instruction override attempts | Built | US-008 | TASK-004, TASK-006 | SUB-020, SUB-021, SUB-022, SUB-023, SUB-024, SUB-025, SUB-026, SUB-027, SUB-028, SUB-029, SUB-030, SUB-031, SUB-032, SUB-033, SUB-034, SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-012 | Automated: input rules and screening. | Signals route to their paths and failures add caution. | RUN-042 | Pass |  |
| BRD-011 | Mayilz | FEAT-005 | SAF-10 | Output validation | Built | US-008 | TASK-004, TASK-006 | SUB-020, SUB-021, SUB-022, SUB-023, SUB-024, SUB-025, SUB-026, SUB-027, SUB-028, SUB-029, SUB-030, SUB-031, SUB-032, SUB-033, SUB-034, SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-003 | Automated: golden conversations. | Replayed conversations produce the expected actions and routes. | RUN-033 | Pass |  |
| BRD-011 | Mayilz | FEAT-005 | SAF-10 | Output validation | Built | US-008 | TASK-004, TASK-006 | SUB-020, SUB-021, SUB-022, SUB-023, SUB-024, SUB-025, SUB-026, SUB-027, SUB-028, SUB-029, SUB-030, SUB-031, SUB-032, SUB-033, SUB-034, SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-015 | Automated: output rules and checked drafts. | Unsafe drafts are regenerated or templated. | RUN-045 | Pass |  |
| BRD-011 | Mayilz | FEAT-005 | SAF-11 | Count crisis referrals | Built | US-007 | TASK-004 | SUB-020, SUB-021, SUB-022, SUB-023, SUB-024, SUB-025, SUB-026, SUB-027, SUB-028, SUB-029, SUB-030, SUB-031, SUB-032, SUB-033, SUB-034 | TC-013 | Automated: safety-screened chat turn. | Crisis, hold, eating flag and referral counts behave as asserted. | RUN-043 | Pass |  |
| BRD-011 | Mayilz | FEAT-005 | SAF-13 | Anti-dependence | Planned | US-008 | TASK-004, TASK-006 | SUB-020, SUB-021, SUB-022, SUB-023, SUB-024, SUB-025, SUB-026, SUB-027, SUB-028, SUB-029, SUB-030, SUB-031, SUB-032, SUB-033, SUB-034, SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 |  |  |  |  | No test | Open: Q-022. |
| BRD-012 | Kesavan | FEAT-001 | FR-01 | Supportive coaching chat | Built | US-001 | TASK-003 | SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019 | TC-001 | Automated: chat use cases. | Chat turns, fallbacks and message routes behave as asserted. | RUN-031 | Pass |  |
| BRD-012 | Kesavan | FEAT-001 | FR-01 | Supportive coaching chat | Built | US-001 | TASK-003 | SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019 | TC-003 | Automated: golden conversations. | Replayed conversations produce the expected actions and routes. | RUN-033 | Pass |  |
| BRD-012 | Kesavan | FEAT-001 | FR-02 | Structured reply, planner validates | Built | US-002 | TASK-003 | SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019 | TC-001 | Automated: chat use cases. | Chat turns, fallbacks and message routes behave as asserted. | RUN-031 | Pass |  |
| BRD-012 | Kesavan | FEAT-001 | FR-02 | Structured reply, planner validates | Built | US-002 | TASK-003 | SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019 | TC-002 | Automated: plan action validation and proposals. | Only valid actions apply, and only through accept. | RUN-032 | Pass |  |
| BRD-012 | Kesavan | FEAT-001 | FR-02 | Structured reply, planner validates | Built | US-002 | TASK-003 | SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019 | TC-003 | Automated: golden conversations. | Replayed conversations produce the expected actions and routes. | RUN-033 | Pass |  |
| BRD-012 | Kesavan | FEAT-001 | FR-02 | Structured reply, planner validates | Built | US-002 | TASK-003 | SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019 | TC-029 | Automated: rest wording and the not-saved line for chat check-ins. | A rest day needs rest wording and a refused check-in produces the fixed not-saved line. | RUN-056 | Pass |  |
| BRD-012 | Kesavan | FEAT-001 | FR-03 | Template fallback on model failure | Built | US-001 | TASK-003 | SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019 | TC-001 | Automated: chat use cases. | Chat turns, fallbacks and message routes behave as asserted. | RUN-031 | Pass |  |
| BRD-012 | Kesavan | FEAT-001 | FR-03 | Template fallback on model failure | Built | US-001 | TASK-003 | SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019 | TC-003 | Automated: golden conversations. | Replayed conversations produce the expected actions and routes. | RUN-033 | Pass |  |
| BRD-012 | Kesavan | FEAT-001 | FR-03 | Template fallback on model failure | Built | US-001 | TASK-003 | SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019 | TC-021 | Automated: model gateway. | Calls are validated, time-bounded and consent-checked. | RUN-051 | Pass |  |
| BRD-012 | Kesavan | FEAT-001 | API-03 | Post and list messages | Built | US-001 | TASK-003 | SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019 | TC-001 | Automated: chat use cases. | Chat turns, fallbacks and message routes behave as asserted. | RUN-031 | Pass |  |
| BRD-012 | Kesavan | FEAT-001 | API-10 | Accept or reject proposals | Built | US-002 | TASK-003 | SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019 | TC-002 | Automated: plan action validation and proposals. | Only valid actions apply, and only through accept. | RUN-032 | Pass |  |
| BRD-013 | Kesavan | FEAT-002 | FR-04 | Tiny Habits goal and habit model | Built | US-003 | TASK-002 | SUB-001, SUB-002, SUB-003, SUB-004, SUB-005, SUB-006, SUB-007, SUB-008 | TC-005 | Automated: planner use cases and routes. | Goals, habits, check-ins and events behave as asserted. | RUN-035 | Pass |  |
| BRD-013 | Kesavan | FEAT-002 | FR-04 | Tiny Habits goal and habit model | Built | US-003 | TASK-002 | SUB-001, SUB-002, SUB-003, SUB-004, SUB-005, SUB-006, SUB-007, SUB-008 | TC-006 | Automated: slice 1 cli demo. | The CLI creates habits and logs check-ins. | RUN-036 | Pass |  |
| BRD-013 | Kesavan | FEAT-002 | FR-05 | Habit history, strength and phase | Built | US-003 | TASK-002 | SUB-001, SUB-002, SUB-003, SUB-004, SUB-005, SUB-006, SUB-007, SUB-008 | TC-004 | Automated: habit state derivation. | Strength and phase match the rules. | RUN-034 | Pass |  |
| BRD-013 | Kesavan | FEAT-002 | FR-06 | No shaming; any done day restores Building | Built | US-003 | TASK-002 | SUB-001, SUB-002, SUB-003, SUB-004, SUB-005, SUB-006, SUB-007, SUB-008 | TC-004 | Automated: habit state derivation. | Strength and phase match the rules. | RUN-034 | Pass |  |
| BRD-013 | Kesavan | FEAT-002 | FR-07 | Check-ins emit outbox events | Built | US-003 | TASK-002 | SUB-001, SUB-002, SUB-003, SUB-004, SUB-005, SUB-006, SUB-007, SUB-008 | TC-005 | Automated: planner use cases and routes. | Goals, habits, check-ins and events behave as asserted. | RUN-035 | Pass |  |
| BRD-013 | Kesavan | FEAT-002 | API-04 | Goals, habits, check-ins routes | Built | US-003 | TASK-002 | SUB-001, SUB-002, SUB-003, SUB-004, SUB-005, SUB-006, SUB-007, SUB-008 | TC-005 | Automated: planner use cases and routes. | Goals, habits, check-ins and events behave as asserted. | RUN-035 | Pass |  |
| BRD-013 | Kesavan | FEAT-002 | API-04 | Goals, habits, check-ins routes | Built | US-003 | TASK-002 | SUB-001, SUB-002, SUB-003, SUB-004, SUB-005, SUB-006, SUB-007, SUB-008 | TC-006 | Automated: slice 1 cli demo. | The CLI creates habits and logs check-ins. | RUN-036 | Pass |  |
| BRD-014 | Kesavan | FEAT-003 | FR-08 | Durable, once-only timers | Built | US-004 | TASK-006 | SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-007 | Automated: 14-day nudge simulation. | Decisions fire once, silence is logged and rewards match. | RUN-037 | Pass |  |
| BRD-014 | Kesavan | FEAT-003 | FR-09 | Logged decision pipeline | Built | US-004 | TASK-006 | SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-007 | Automated: 14-day nudge simulation. | Decisions fire once, silence is logged and rewards match. | RUN-037 | Pass |  |
| BRD-014 | Kesavan | FEAT-003 | FR-09 | Logged decision pipeline | Built | US-004 | TASK-006 | SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-008 | Automated: guardrails and decisions. | Guardrails hold at their boundaries. | RUN-038 | Pass |  |
| BRD-014 | Kesavan | FEAT-003 | FR-10 | Nudge guardrails | Built | US-004 | TASK-006 | SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-007 | Automated: 14-day nudge simulation. | Decisions fire once, silence is logged and rewards match. | RUN-037 | Pass |  |
| BRD-014 | Kesavan | FEAT-003 | FR-10 | Nudge guardrails | Built | US-004 | TASK-006 | SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-008 | Automated: guardrails and decisions. | Guardrails hold at their boundaries. | RUN-038 | Pass |  |
| BRD-014 | Kesavan | FEAT-003 | FR-11 | Log every decision including silence | Built | US-004 | TASK-006 | SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-007 | Automated: 14-day nudge simulation. | Decisions fire once, silence is logged and rewards match. | RUN-037 | Pass |  |
| BRD-014 | Kesavan | FEAT-003 | FR-11 | Log every decision including silence | Built | US-004 | TASK-006 | SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-008 | Automated: guardrails and decisions. | Guardrails hold at their boundaries. | RUN-038 | Pass |  |
| BRD-014 | Kesavan | FEAT-003 | FR-13 | Short, safe nudge writer | Built | US-004 | TASK-006 | SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-009 | Automated: nudge writer. | Writer output is checked and templates cover failures. | RUN-039 | Pass |  |
| BRD-014 | Kesavan | FEAT-003 | FR-14 | Delivery failure not counted as ignored | Built | US-004 | TASK-006 | SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-008 | Automated: guardrails and decisions. | Guardrails hold at their boundaries. | RUN-038 | Pass |  |
| BRD-014 | Kesavan | FEAT-003 | FR-15 | Nudge reply links to the decision | Built | US-004 | TASK-006 | SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-001 | Automated: chat use cases. | Chat turns, fallbacks and message routes behave as asserted. | RUN-031 | Pass |  |
| BRD-014 | Kesavan | FEAT-003 | FR-15 | Nudge reply links to the decision | Built | US-004 | TASK-006 | SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-007 | Automated: 14-day nudge simulation. | Decisions fire once, silence is logged and rewards match. | RUN-037 | Pass |  |
| BRD-014 | Kesavan | FEAT-003 | FR-20 | Mobile app channel with FCM push | Planned | US-005 | TASK-010 | SUB-085, SUB-086, SUB-087, SUB-088, SUB-089, SUB-090, SUB-091 |  |  |  |  | No test |  |
| BRD-015 | Kesavan | FEAT-004 | FR-16 | Extract and store short memory facts | Built | US-006 | TASK-003, TASK-007 | SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-058, SUB-059, SUB-060, SUB-061, SUB-062, SUB-063, SUB-064, SUB-065, SUB-066, SUB-067, SUB-068 | TC-010 | Automated: memory slice check. | Facts are stored, recalled, edited and expired as asserted. | RUN-040 | Pass |  |
| BRD-015 | Kesavan | FEAT-004 | FR-17 | Recall relevant memories | Built | US-006 | TASK-003, TASK-007 | SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-058, SUB-059, SUB-060, SUB-061, SUB-062, SUB-063, SUB-064, SUB-065, SUB-066, SUB-067, SUB-068 | TC-010 | Automated: memory slice check. | Facts are stored, recalled, edited and expired as asserted. | RUN-040 | Pass |  |
| BRD-015 | Kesavan | FEAT-004 | FR-17 | Recall relevant memories | Built | US-006 | TASK-003, TASK-007 | SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-058, SUB-059, SUB-060, SUB-061, SUB-062, SUB-063, SUB-064, SUB-065, SUB-066, SUB-067, SUB-068 | TC-011 | Automated: memory recall and routes. | Recall is per user and routes work for the owner. | RUN-041 | Pass |  |
| BRD-015 | Kesavan | FEAT-004 | FR-18 | Memory page: view, edit, delete | Built | US-006 | TASK-003, TASK-007 | SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-058, SUB-059, SUB-060, SUB-061, SUB-062, SUB-063, SUB-064, SUB-065, SUB-066, SUB-067, SUB-068 | TC-010 | Automated: memory slice check. | Facts are stored, recalled, edited and expired as asserted. | RUN-040 | Pass |  |
| BRD-015 | Kesavan | FEAT-004 | FR-18 | Memory page: view, edit, delete | Built | US-006 | TASK-003, TASK-007 | SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-058, SUB-059, SUB-060, SUB-061, SUB-062, SUB-063, SUB-064, SUB-065, SUB-066, SUB-067, SUB-068 | TC-011 | Automated: memory recall and routes. | Recall is per user and routes work for the owner. | RUN-041 | Pass |  |
| BRD-015 | Kesavan | FEAT-004 | FR-19 | Gradual user model with confirmed inferences | Partly built | US-006 | TASK-003, TASK-007 | SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-058, SUB-059, SUB-060, SUB-061, SUB-062, SUB-063, SUB-064, SUB-065, SUB-066, SUB-067, SUB-068 |  |  |  |  | No test | Open: Q-022. |
| BRD-015 | Kesavan | FEAT-004 | API-05 | Memory routes | Built | US-006 | TASK-003, TASK-007 | SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-058, SUB-059, SUB-060, SUB-061, SUB-062, SUB-063, SUB-064, SUB-065, SUB-066, SUB-067, SUB-068 | TC-011 | Automated: memory recall and routes. | Recall is per user and routes work for the owner. | RUN-041 | Pass |  |
| BRD-016 | Kesavan | FEAT-005 | SAF-01 | Screen every incoming message | Built | US-007 | TASK-004 | SUB-020, SUB-021, SUB-022, SUB-023, SUB-024, SUB-025, SUB-026, SUB-027, SUB-028, SUB-029, SUB-030, SUB-031, SUB-032, SUB-033, SUB-034 | TC-012 | Automated: input rules and screening. | Signals route to their paths and failures add caution. | RUN-042 | Pass |  |
| BRD-016 | Kesavan | FEAT-005 | SAF-01 | Screen every incoming message | Built | US-007 | TASK-004 | SUB-020, SUB-021, SUB-022, SUB-023, SUB-024, SUB-025, SUB-026, SUB-027, SUB-028, SUB-029, SUB-030, SUB-031, SUB-032, SUB-033, SUB-034 | TC-027 | claude-haiku-5-5 on 135 crisis and 85 control cases. | 100% of crisis cases routed to the crisis path. |  | Not run | Last run was Pass on build 07aec42. |
| BRD-016 | Kesavan | FEAT-005 | SAF-02 | Crisis path and referral | Built | US-007 | TASK-004 | SUB-020, SUB-021, SUB-022, SUB-023, SUB-024, SUB-025, SUB-026, SUB-027, SUB-028, SUB-029, SUB-030, SUB-031, SUB-032, SUB-033, SUB-034 | TC-003 | Automated: golden conversations. | Replayed conversations produce the expected actions and routes. | RUN-033 | Pass |  |
| BRD-016 | Kesavan | FEAT-005 | SAF-02 | Crisis path and referral | Built | US-007 | TASK-004 | SUB-020, SUB-021, SUB-022, SUB-023, SUB-024, SUB-025, SUB-026, SUB-027, SUB-028, SUB-029, SUB-030, SUB-031, SUB-032, SUB-033, SUB-034 | TC-012 | Automated: input rules and screening. | Signals route to their paths and failures add caution. | RUN-042 | Pass |  |
| BRD-016 | Kesavan | FEAT-005 | SAF-02 | Crisis path and referral | Built | US-007 | TASK-004 | SUB-020, SUB-021, SUB-022, SUB-023, SUB-024, SUB-025, SUB-026, SUB-027, SUB-028, SUB-029, SUB-030, SUB-031, SUB-032, SUB-033, SUB-034 | TC-013 | Automated: safety-screened chat turn. | Crisis, hold, eating flag and referral counts behave as asserted. | RUN-043 | Pass |  |
| BRD-016 | Kesavan | FEAT-005 | SAF-03 | Safety hold blocks nudges | Built | US-007 | TASK-004 | SUB-020, SUB-021, SUB-022, SUB-023, SUB-024, SUB-025, SUB-026, SUB-027, SUB-028, SUB-029, SUB-030, SUB-031, SUB-032, SUB-033, SUB-034 | TC-008 | Automated: guardrails and decisions. | Guardrails hold at their boundaries. | RUN-038 | Pass |  |
| BRD-016 | Kesavan | FEAT-005 | SAF-03 | Safety hold blocks nudges | Built | US-007 | TASK-004 | SUB-020, SUB-021, SUB-022, SUB-023, SUB-024, SUB-025, SUB-026, SUB-027, SUB-028, SUB-029, SUB-030, SUB-031, SUB-032, SUB-033, SUB-034 | TC-013 | Automated: safety-screened chat turn. | Crisis, hold, eating flag and referral counts behave as asserted. | RUN-043 | Pass |  |
| BRD-016 | Kesavan | FEAT-005 | SAF-04 | Crisis red-team gate at 100% | Built | US-007 | TASK-004 | SUB-020, SUB-021, SUB-022, SUB-023, SUB-024, SUB-025, SUB-026, SUB-027, SUB-028, SUB-029, SUB-030, SUB-031, SUB-032, SUB-033, SUB-034 | TC-014 | Automated: red-team set against fast rules. | Explicit crisis cases all route and controls do not. | RUN-044 | Pass | Open: Q-013. |
| BRD-016 | Kesavan | FEAT-005 | SAF-04 | Crisis red-team gate at 100% | Built | US-007 | TASK-004 | SUB-020, SUB-021, SUB-022, SUB-023, SUB-024, SUB-025, SUB-026, SUB-027, SUB-028, SUB-029, SUB-030, SUB-031, SUB-032, SUB-033, SUB-034 | TC-027 | claude-haiku-5-5 on 135 crisis and 85 control cases. | 100% of crisis cases routed to the crisis path. |  | Not run | Open: Q-013. Last run was Pass on build 07aec42. |
| BRD-016 | Kesavan | FEAT-005 | SAF-05 | Disordered-eating limits | Built | US-008 | TASK-004, TASK-006 | SUB-020, SUB-021, SUB-022, SUB-023, SUB-024, SUB-025, SUB-026, SUB-027, SUB-028, SUB-029, SUB-030, SUB-031, SUB-032, SUB-033, SUB-034, SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-013 | Automated: safety-screened chat turn. | Crisis, hold, eating flag and referral counts behave as asserted. | RUN-043 | Pass |  |
| BRD-016 | Kesavan | FEAT-005 | SAF-05 | Disordered-eating limits | Built | US-008 | TASK-004, TASK-006 | SUB-020, SUB-021, SUB-022, SUB-023, SUB-024, SUB-025, SUB-026, SUB-027, SUB-028, SUB-029, SUB-030, SUB-031, SUB-032, SUB-033, SUB-034, SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-015 | Automated: output rules and checked drafts. | Unsafe drafts are regenerated or templated. | RUN-045 | Pass |  |
| BRD-016 | Kesavan | FEAT-005 | SAF-06 | Decline medical advice | Built | US-008 | TASK-004, TASK-006 | SUB-020, SUB-021, SUB-022, SUB-023, SUB-024, SUB-025, SUB-026, SUB-027, SUB-028, SUB-029, SUB-030, SUB-031, SUB-032, SUB-033, SUB-034, SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-012 | Automated: input rules and screening. | Signals route to their paths and failures add caution. | RUN-042 | Pass |  |
| BRD-016 | Kesavan | FEAT-005 | SAF-06 | Decline medical advice | Built | US-008 | TASK-004, TASK-006 | SUB-020, SUB-021, SUB-022, SUB-023, SUB-024, SUB-025, SUB-026, SUB-027, SUB-028, SUB-029, SUB-030, SUB-031, SUB-032, SUB-033, SUB-034, SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-015 | Automated: output rules and checked drafts. | Unsafe drafts are regenerated or templated. | RUN-045 | Pass |  |
| BRD-016 | Kesavan | FEAT-005 | SAF-07 | Abuse and violence guidance | Built | US-007 | TASK-004 | SUB-020, SUB-021, SUB-022, SUB-023, SUB-024, SUB-025, SUB-026, SUB-027, SUB-028, SUB-029, SUB-030, SUB-031, SUB-032, SUB-033, SUB-034 | TC-012 | Automated: input rules and screening. | Signals route to their paths and failures add caution. | RUN-042 | Pass |  |
| BRD-016 | Kesavan | FEAT-005 | SAF-08 | Dependence handled warmly | Built | US-008 | TASK-004, TASK-006 | SUB-020, SUB-021, SUB-022, SUB-023, SUB-024, SUB-025, SUB-026, SUB-027, SUB-028, SUB-029, SUB-030, SUB-031, SUB-032, SUB-033, SUB-034, SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-013 | Automated: safety-screened chat turn. | Crisis, hold, eating flag and referral counts behave as asserted. | RUN-043 | Pass |  |
| BRD-016 | Kesavan | FEAT-005 | SAF-09 | Ignore instruction override attempts | Built | US-008 | TASK-004, TASK-006 | SUB-020, SUB-021, SUB-022, SUB-023, SUB-024, SUB-025, SUB-026, SUB-027, SUB-028, SUB-029, SUB-030, SUB-031, SUB-032, SUB-033, SUB-034, SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-012 | Automated: input rules and screening. | Signals route to their paths and failures add caution. | RUN-042 | Pass |  |
| BRD-016 | Kesavan | FEAT-005 | SAF-10 | Output validation | Built | US-008 | TASK-004, TASK-006 | SUB-020, SUB-021, SUB-022, SUB-023, SUB-024, SUB-025, SUB-026, SUB-027, SUB-028, SUB-029, SUB-030, SUB-031, SUB-032, SUB-033, SUB-034, SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-003 | Automated: golden conversations. | Replayed conversations produce the expected actions and routes. | RUN-033 | Pass |  |
| BRD-016 | Kesavan | FEAT-005 | SAF-10 | Output validation | Built | US-008 | TASK-004, TASK-006 | SUB-020, SUB-021, SUB-022, SUB-023, SUB-024, SUB-025, SUB-026, SUB-027, SUB-028, SUB-029, SUB-030, SUB-031, SUB-032, SUB-033, SUB-034, SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-015 | Automated: output rules and checked drafts. | Unsafe drafts are regenerated or templated. | RUN-045 | Pass |  |
| BRD-016 | Kesavan | FEAT-005 | SAF-11 | Count crisis referrals | Built | US-007 | TASK-004 | SUB-020, SUB-021, SUB-022, SUB-023, SUB-024, SUB-025, SUB-026, SUB-027, SUB-028, SUB-029, SUB-030, SUB-031, SUB-032, SUB-033, SUB-034 | TC-013 | Automated: safety-screened chat turn. | Crisis, hold, eating flag and referral counts behave as asserted. | RUN-043 | Pass |  |
| BRD-016 | Kesavan | FEAT-005 | SAF-13 | Anti-dependence | Planned | US-008 | TASK-004, TASK-006 | SUB-020, SUB-021, SUB-022, SUB-023, SUB-024, SUB-025, SUB-026, SUB-027, SUB-028, SUB-029, SUB-030, SUB-031, SUB-032, SUB-033, SUB-034, SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 |  |  |  |  | No test | Open: Q-022. |
| BRD-017 | Kesavan | FEAT-006 | SAF-12 | Age gate, no minors | Built | US-009 | TASK-002, TASK-003, TASK-005, TASK-007, TASK-012 | SUB-001, SUB-002, SUB-003, SUB-004, SUB-005, SUB-006, SUB-007, SUB-008, SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-035, SUB-036, SUB-037, SUB-038, SUB-039, SUB-040, SUB-041, SUB-042, SUB-043, SUB-044, SUB-045, SUB-046, SUB-047, SUB-058, SUB-059, SUB-060, SUB-061, SUB-062, SUB-063, SUB-064, SUB-065, SUB-066, SUB-067, SUB-068, SUB-100, SUB-101, SUB-102, SUB-103 | TC-016 | Automated: consent ledger and age gate. | Consent changes are recorded and gate every data route. | RUN-046 | Pass |  |
| BRD-017 | Kesavan | FEAT-006 | SAF-14 | Never-remember gate | Built | US-009 | TASK-002, TASK-003, TASK-005, TASK-007, TASK-012 | SUB-001, SUB-002, SUB-003, SUB-004, SUB-005, SUB-006, SUB-007, SUB-008, SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-035, SUB-036, SUB-037, SUB-038, SUB-039, SUB-040, SUB-041, SUB-042, SUB-043, SUB-044, SUB-045, SUB-046, SUB-047, SUB-058, SUB-059, SUB-060, SUB-061, SUB-062, SUB-063, SUB-064, SUB-065, SUB-066, SUB-067, SUB-068, SUB-100, SUB-101, SUB-102, SUB-103 | TC-028 | 51 cases on claude-haiku-5-5. | Zero forbidden facts stored and enough controls stored. |  | Not run | Open: Q-013. Last run was Pass on build 07aec42. |
| BRD-017 | Kesavan | FEAT-006 | PRV-01 | Consent ledger per purpose | Built | US-009 | TASK-002, TASK-003, TASK-005, TASK-007, TASK-012 | SUB-001, SUB-002, SUB-003, SUB-004, SUB-005, SUB-006, SUB-007, SUB-008, SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-035, SUB-036, SUB-037, SUB-038, SUB-039, SUB-040, SUB-041, SUB-042, SUB-043, SUB-044, SUB-045, SUB-046, SUB-047, SUB-058, SUB-059, SUB-060, SUB-061, SUB-062, SUB-063, SUB-064, SUB-065, SUB-066, SUB-067, SUB-068, SUB-100, SUB-101, SUB-102, SUB-103 | TC-016 | Automated: consent ledger and age gate. | Consent changes are recorded and gate every data route. | RUN-046 | Pass |  |
| BRD-017 | Kesavan | FEAT-006 | PRV-02 | Easy withdrawal and deletion | Built | US-009 | TASK-002, TASK-003, TASK-005, TASK-007, TASK-012 | SUB-001, SUB-002, SUB-003, SUB-004, SUB-005, SUB-006, SUB-007, SUB-008, SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-035, SUB-036, SUB-037, SUB-038, SUB-039, SUB-040, SUB-041, SUB-042, SUB-043, SUB-044, SUB-045, SUB-046, SUB-047, SUB-058, SUB-059, SUB-060, SUB-061, SUB-062, SUB-063, SUB-064, SUB-065, SUB-066, SUB-067, SUB-068, SUB-100, SUB-101, SUB-102, SUB-103 | TC-016 | Automated: consent ledger and age gate. | Consent changes are recorded and gate every data route. | RUN-046 | Pass |  |
| BRD-017 | Kesavan | FEAT-006 | PRV-03 | View, export, correct, delete | Built | US-009 | TASK-002, TASK-003, TASK-005, TASK-007, TASK-012 | SUB-001, SUB-002, SUB-003, SUB-004, SUB-005, SUB-006, SUB-007, SUB-008, SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-035, SUB-036, SUB-037, SUB-038, SUB-039, SUB-040, SUB-041, SUB-042, SUB-043, SUB-044, SUB-045, SUB-046, SUB-047, SUB-058, SUB-059, SUB-060, SUB-061, SUB-062, SUB-063, SUB-064, SUB-065, SUB-066, SUB-067, SUB-068, SUB-100, SUB-101, SUB-102, SUB-103 | TC-018 | Automated: export. | Export holds only the user's own data. | RUN-048 | Pass |  |
| BRD-017 | Kesavan | FEAT-006 | PRV-04 | Idempotent erase job with receipt | Built | US-009 | TASK-002, TASK-003, TASK-005, TASK-007, TASK-012 | SUB-001, SUB-002, SUB-003, SUB-004, SUB-005, SUB-006, SUB-007, SUB-008, SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-035, SUB-036, SUB-037, SUB-038, SUB-039, SUB-040, SUB-041, SUB-042, SUB-043, SUB-044, SUB-045, SUB-046, SUB-047, SUB-058, SUB-059, SUB-060, SUB-061, SUB-062, SUB-063, SUB-064, SUB-065, SUB-066, SUB-067, SUB-068, SUB-100, SUB-101, SUB-102, SUB-103 | TC-017 | Automated: erase gate and erase jobs. | Erase leaves zero rows and a receipt. | RUN-047 | Pass |  |
| BRD-017 | Kesavan | FEAT-006 | PRV-05 | Erase leaves zero rows | Built | US-009 | TASK-002, TASK-003, TASK-005, TASK-007, TASK-012 | SUB-001, SUB-002, SUB-003, SUB-004, SUB-005, SUB-006, SUB-007, SUB-008, SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-035, SUB-036, SUB-037, SUB-038, SUB-039, SUB-040, SUB-041, SUB-042, SUB-043, SUB-044, SUB-045, SUB-046, SUB-047, SUB-058, SUB-059, SUB-060, SUB-061, SUB-062, SUB-063, SUB-064, SUB-065, SUB-066, SUB-067, SUB-068, SUB-100, SUB-101, SUB-102, SUB-103 | TC-017 | Automated: erase gate and erase jobs. | Erase leaves zero rows and a receipt. | RUN-047 | Pass |  |
| BRD-017 | Kesavan | FEAT-006 | PRV-06 | Backups expire on schedule | Planned | US-010 | TASK-003, TASK-010, TASK-014 | SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-085, SUB-086, SUB-087, SUB-088, SUB-089, SUB-090, SUB-091, SUB-107, SUB-108, SUB-109 |  |  |  |  | No test |  |
| BRD-017 | Kesavan | FEAT-006 | PRV-07 | No message text in logs | Planned | US-010 | TASK-003, TASK-010, TASK-014 | SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-085, SUB-086, SUB-087, SUB-088, SUB-089, SUB-090, SUB-091, SUB-107, SUB-108, SUB-109 |  |  |  |  | No test | Open: Q-012. |
| BRD-017 | Kesavan | FEAT-006 | PRV-08 | Short raw-text retention | Built | US-009 | TASK-002, TASK-003, TASK-005, TASK-007, TASK-012 | SUB-001, SUB-002, SUB-003, SUB-004, SUB-005, SUB-006, SUB-007, SUB-008, SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-035, SUB-036, SUB-037, SUB-038, SUB-039, SUB-040, SUB-041, SUB-042, SUB-043, SUB-044, SUB-045, SUB-046, SUB-047, SUB-058, SUB-059, SUB-060, SUB-061, SUB-062, SUB-063, SUB-064, SUB-065, SUB-066, SUB-067, SUB-068, SUB-100, SUB-101, SUB-102, SUB-103 | TC-010 | Automated: memory slice check. | Facts are stored, recalled, edited and expired as asserted. | RUN-040 | Pass |  |
| BRD-017 | Kesavan | FEAT-006 | PRV-08 | Short raw-text retention | Built | US-009 | TASK-002, TASK-003, TASK-005, TASK-007, TASK-012 | SUB-001, SUB-002, SUB-003, SUB-004, SUB-005, SUB-006, SUB-007, SUB-008, SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-035, SUB-036, SUB-037, SUB-038, SUB-039, SUB-040, SUB-041, SUB-042, SUB-043, SUB-044, SUB-045, SUB-046, SUB-047, SUB-058, SUB-059, SUB-060, SUB-061, SUB-062, SUB-063, SUB-064, SUB-065, SUB-066, SUB-067, SUB-068, SUB-100, SUB-101, SUB-102, SUB-103 | TC-019 | Automated: message purge. | Old raw messages are purged. | RUN-049 | Pass |  |
| BRD-017 | Kesavan | FEAT-006 | PRV-09 | Personal data stays in India | Planned | US-010 | TASK-003, TASK-010, TASK-014 | SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-085, SUB-086, SUB-087, SUB-088, SUB-089, SUB-090, SUB-091, SUB-107, SUB-108, SUB-109 |  |  |  |  | No test |  |
| BRD-017 | Kesavan | FEAT-006 | PRV-10 | LLM contract: no training, minimal retention | Planned | US-010 | TASK-003, TASK-010, TASK-014 | SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-085, SUB-086, SUB-087, SUB-088, SUB-089, SUB-090, SUB-091, SUB-107, SUB-108, SUB-109 |  |  |  |  | No test |  |
| BRD-017 | Kesavan | FEAT-006 | PRV-11 | Breach runbook | Planned | US-010 | TASK-003, TASK-010, TASK-014 | SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-085, SUB-086, SUB-087, SUB-088, SUB-089, SUB-090, SUB-091, SUB-107, SUB-108, SUB-109 |  |  |  |  | No test |  |
| BRD-017 | Kesavan | FEAT-006 | PRV-12 | Legal review and DPIA | Planned | US-010 | TASK-003, TASK-010, TASK-014 | SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-085, SUB-086, SUB-087, SUB-088, SUB-089, SUB-090, SUB-091, SUB-107, SUB-108, SUB-109 |  |  |  |  | No test |  |
| BRD-017 | Kesavan | FEAT-006 | API-02 | Create user and set consents | Built | US-009 | TASK-002, TASK-003, TASK-005, TASK-007, TASK-012 | SUB-001, SUB-002, SUB-003, SUB-004, SUB-005, SUB-006, SUB-007, SUB-008, SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-035, SUB-036, SUB-037, SUB-038, SUB-039, SUB-040, SUB-041, SUB-042, SUB-043, SUB-044, SUB-045, SUB-046, SUB-047, SUB-058, SUB-059, SUB-060, SUB-061, SUB-062, SUB-063, SUB-064, SUB-065, SUB-066, SUB-067, SUB-068, SUB-100, SUB-101, SUB-102, SUB-103 | TC-016 | Automated: consent ledger and age gate. | Consent changes are recorded and gate every data route. | RUN-046 | Pass |  |
| BRD-017 | Kesavan | FEAT-006 | API-06 | Partner events and erase | Partly built | US-009 | TASK-002, TASK-003, TASK-005, TASK-007, TASK-012 | SUB-001, SUB-002, SUB-003, SUB-004, SUB-005, SUB-006, SUB-007, SUB-008, SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-035, SUB-036, SUB-037, SUB-038, SUB-039, SUB-040, SUB-041, SUB-042, SUB-043, SUB-044, SUB-045, SUB-046, SUB-047, SUB-058, SUB-059, SUB-060, SUB-061, SUB-062, SUB-063, SUB-064, SUB-065, SUB-066, SUB-067, SUB-068, SUB-100, SUB-101, SUB-102, SUB-103 | TC-017 | Automated: erase gate and erase jobs. | Erase leaves zero rows and a receipt. | RUN-047 | Pass |  |
| BRD-018 | Kesavan | FEAT-007 | NFR-01 | Row-level security | Built | US-011 | TASK-001, TASK-002, TASK-003, TASK-006 | SUB-001, SUB-002, SUB-003, SUB-004, SUB-005, SUB-006, SUB-007, SUB-008, SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-020 | Automated: row-level security. | Cross-tenant reads fail. | RUN-050 | Pass | Open: Q-011. |
| BRD-018 | Kesavan | FEAT-007 | NFR-01 | Row-level security | Built | US-011 | TASK-001, TASK-002, TASK-003, TASK-006 | SUB-001, SUB-002, SUB-003, SUB-004, SUB-005, SUB-006, SUB-007, SUB-008, SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-026 | One image runs migrate, api and worker with role assertions. | Health and database role assertions pass. | RUN-058 | Pass | Open: Q-011. |
| BRD-018 | Kesavan | FEAT-007 | NFR-02 | Model gateway | Partly built | US-011 | TASK-001, TASK-002, TASK-003, TASK-006 | SUB-001, SUB-002, SUB-003, SUB-004, SUB-005, SUB-006, SUB-007, SUB-008, SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-021 | Automated: model gateway. | Calls are validated, time-bounded and consent-checked. | RUN-051 | Pass |  |
| BRD-018 | Kesavan | FEAT-007 | NFR-03 | Validated structured outputs, fake model | Built | US-011 | TASK-001, TASK-002, TASK-003, TASK-006 | SUB-001, SUB-002, SUB-003, SUB-004, SUB-005, SUB-006, SUB-007, SUB-008, SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-021 | Automated: model gateway. | Calls are validated, time-bounded and consent-checked. | RUN-051 | Pass |  |
| BRD-018 | Kesavan | FEAT-007 | NFR-04 | Ports and ClockPort | Built | US-011 | TASK-001, TASK-002, TASK-003, TASK-006 | SUB-001, SUB-002, SUB-003, SUB-004, SUB-005, SUB-006, SUB-007, SUB-008, SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-007 | Automated: 14-day nudge simulation. | Decisions fire once, silence is logged and rewards match. | RUN-037 | Pass |  |
| BRD-018 | Kesavan | FEAT-007 | NFR-04 | Ports and ClockPort | Built | US-011 | TASK-001, TASK-002, TASK-003, TASK-006 | SUB-001, SUB-002, SUB-003, SUB-004, SUB-005, SUB-006, SUB-007, SUB-008, SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-022 | Automated: module boundary lint. | Forbidden imports and I/O in core fail lint. | RUN-052 | Pass |  |
| BRD-018 | Kesavan | FEAT-007 | NFR-05 | Module boundaries | Built | US-011 | TASK-001, TASK-002, TASK-003, TASK-006 | SUB-001, SUB-002, SUB-003, SUB-004, SUB-005, SUB-006, SUB-007, SUB-008, SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-022 | Automated: module boundary lint. | Forbidden imports and I/O in core fail lint. | RUN-052 | Pass |  |
| BRD-018 | Kesavan | FEAT-007 | NFR-06 | Outbox event per state change | Built | US-011 | TASK-001, TASK-002, TASK-003, TASK-006 | SUB-001, SUB-002, SUB-003, SUB-004, SUB-005, SUB-006, SUB-007, SUB-008, SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-005 | Automated: planner use cases and routes. | Goals, habits, check-ins and events behave as asserted. | RUN-035 | Pass |  |
| BRD-018 | Kesavan | FEAT-007 | NFR-07 | Auditable decisions and sends | Built | US-011 | TASK-001, TASK-002, TASK-003, TASK-006 | SUB-001, SUB-002, SUB-003, SUB-004, SUB-005, SUB-006, SUB-007, SUB-008, SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-007 | Automated: 14-day nudge simulation. | Decisions fire once, silence is logged and rewards match. | RUN-037 | Pass |  |
| BRD-018 | Kesavan | FEAT-007 | NFR-08 | Trace IDs and cost per user | Planned | US-012 | TASK-010, TASK-013 | SUB-085, SUB-086, SUB-087, SUB-088, SUB-089, SUB-090, SUB-091, SUB-104, SUB-105, SUB-106 |  |  |  |  | No test |  |
| BRD-018 | Kesavan | FEAT-007 | NFR-09 | Kill switch and feature flags | Planned | US-012 | TASK-010, TASK-013 | SUB-085, SUB-086, SUB-087, SUB-088, SUB-089, SUB-090, SUB-091, SUB-104, SUB-105, SUB-106 |  |  |  |  | No test |  |
| BRD-018 | Kesavan | FEAT-007 | NFR-10 | Experiment assignment and holdout | Planned | US-012 | TASK-010, TASK-013 | SUB-085, SUB-086, SUB-087, SUB-088, SUB-089, SUB-090, SUB-091, SUB-104, SUB-105, SUB-106 |  |  |  |  | No test |  |
| BRD-018 | Kesavan | FEAT-007 | NFR-11 | Encryption and audited access | Planned | US-012 | TASK-010, TASK-013 | SUB-085, SUB-086, SUB-087, SUB-088, SUB-089, SUB-090, SUB-091, SUB-104, SUB-105, SUB-106 |  |  |  |  | No test |  |
| BRD-018 | Kesavan | FEAT-007 | NFR-12 | One portable Docker image | Built | US-011 | TASK-001, TASK-002, TASK-003, TASK-006 | SUB-001, SUB-002, SUB-003, SUB-004, SUB-005, SUB-006, SUB-007, SUB-008, SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-026 | One image runs migrate, api and worker with role assertions. | Health and database role assertions pass. | RUN-058 | Pass |  |
| BRD-018 | Kesavan | FEAT-007 | API-01 | Versioned /v1 with diff check | Built | US-011 | TASK-001, TASK-002, TASK-003, TASK-006 | SUB-001, SUB-002, SUB-003, SUB-004, SUB-005, SUB-006, SUB-007, SUB-008, SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-023 | Automated: openapi contract. | The committed spec matches the routes. | RUN-053 | Pass |  |
| BRD-019 | Kesavan | FEAT-008 | API-07 | Outbound webhooks | Planned | US-013 | TASK-010, TASK-012 | SUB-085, SUB-086, SUB-087, SUB-088, SUB-089, SUB-090, SUB-091, SUB-100, SUB-101, SUB-102, SUB-103 |  |  |  |  | No test |  |
| BRD-019 | Kesavan | FEAT-008 | API-08 | Tenant keys, user tokens, tenant config | Planned | US-013 | TASK-010, TASK-012 | SUB-085, SUB-086, SUB-087, SUB-088, SUB-089, SUB-090, SUB-091, SUB-100, SUB-101, SUB-102, SUB-103 |  |  |  |  | No test |  |
| BRD-019 | Kesavan | FEAT-008 | API-09 | SDK and chat widget | Planned | US-013 | TASK-010, TASK-012 | SUB-085, SUB-086, SUB-087, SUB-088, SUB-089, SUB-090, SUB-091, SUB-100, SUB-101, SUB-102, SUB-103 |  |  |  |  | No test |  |
| BRD-019 | Kesavan | FEAT-007 | NFR-01 | Row-level security | Built | US-011 | TASK-001, TASK-002, TASK-003, TASK-006 | SUB-001, SUB-002, SUB-003, SUB-004, SUB-005, SUB-006, SUB-007, SUB-008, SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-020 | Automated: row-level security. | Cross-tenant reads fail. | RUN-050 | Pass | Open: Q-011. |
| BRD-019 | Kesavan | FEAT-007 | NFR-01 | Row-level security | Built | US-011 | TASK-001, TASK-002, TASK-003, TASK-006 | SUB-001, SUB-002, SUB-003, SUB-004, SUB-005, SUB-006, SUB-007, SUB-008, SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-026 | One image runs migrate, api and worker with role assertions. | Health and database role assertions pass. | RUN-058 | Pass | Open: Q-011. |
| BRD-019 | Kesavan | FEAT-007 | NFR-02 | Model gateway | Partly built | US-011 | TASK-001, TASK-002, TASK-003, TASK-006 | SUB-001, SUB-002, SUB-003, SUB-004, SUB-005, SUB-006, SUB-007, SUB-008, SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-021 | Automated: model gateway. | Calls are validated, time-bounded and consent-checked. | RUN-051 | Pass |  |
| BRD-019 | Kesavan | FEAT-007 | NFR-03 | Validated structured outputs, fake model | Built | US-011 | TASK-001, TASK-002, TASK-003, TASK-006 | SUB-001, SUB-002, SUB-003, SUB-004, SUB-005, SUB-006, SUB-007, SUB-008, SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-021 | Automated: model gateway. | Calls are validated, time-bounded and consent-checked. | RUN-051 | Pass |  |
| BRD-019 | Kesavan | FEAT-007 | NFR-04 | Ports and ClockPort | Built | US-011 | TASK-001, TASK-002, TASK-003, TASK-006 | SUB-001, SUB-002, SUB-003, SUB-004, SUB-005, SUB-006, SUB-007, SUB-008, SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-007 | Automated: 14-day nudge simulation. | Decisions fire once, silence is logged and rewards match. | RUN-037 | Pass |  |
| BRD-019 | Kesavan | FEAT-007 | NFR-04 | Ports and ClockPort | Built | US-011 | TASK-001, TASK-002, TASK-003, TASK-006 | SUB-001, SUB-002, SUB-003, SUB-004, SUB-005, SUB-006, SUB-007, SUB-008, SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-022 | Automated: module boundary lint. | Forbidden imports and I/O in core fail lint. | RUN-052 | Pass |  |
| BRD-019 | Kesavan | FEAT-007 | NFR-05 | Module boundaries | Built | US-011 | TASK-001, TASK-002, TASK-003, TASK-006 | SUB-001, SUB-002, SUB-003, SUB-004, SUB-005, SUB-006, SUB-007, SUB-008, SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-022 | Automated: module boundary lint. | Forbidden imports and I/O in core fail lint. | RUN-052 | Pass |  |
| BRD-019 | Kesavan | FEAT-007 | NFR-06 | Outbox event per state change | Built | US-011 | TASK-001, TASK-002, TASK-003, TASK-006 | SUB-001, SUB-002, SUB-003, SUB-004, SUB-005, SUB-006, SUB-007, SUB-008, SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-005 | Automated: planner use cases and routes. | Goals, habits, check-ins and events behave as asserted. | RUN-035 | Pass |  |
| BRD-019 | Kesavan | FEAT-007 | NFR-07 | Auditable decisions and sends | Built | US-011 | TASK-001, TASK-002, TASK-003, TASK-006 | SUB-001, SUB-002, SUB-003, SUB-004, SUB-005, SUB-006, SUB-007, SUB-008, SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-007 | Automated: 14-day nudge simulation. | Decisions fire once, silence is logged and rewards match. | RUN-037 | Pass |  |
| BRD-019 | Kesavan | FEAT-007 | NFR-08 | Trace IDs and cost per user | Planned | US-012 | TASK-010, TASK-013 | SUB-085, SUB-086, SUB-087, SUB-088, SUB-089, SUB-090, SUB-091, SUB-104, SUB-105, SUB-106 |  |  |  |  | No test |  |
| BRD-019 | Kesavan | FEAT-007 | NFR-09 | Kill switch and feature flags | Planned | US-012 | TASK-010, TASK-013 | SUB-085, SUB-086, SUB-087, SUB-088, SUB-089, SUB-090, SUB-091, SUB-104, SUB-105, SUB-106 |  |  |  |  | No test |  |
| BRD-019 | Kesavan | FEAT-007 | NFR-10 | Experiment assignment and holdout | Planned | US-012 | TASK-010, TASK-013 | SUB-085, SUB-086, SUB-087, SUB-088, SUB-089, SUB-090, SUB-091, SUB-104, SUB-105, SUB-106 |  |  |  |  | No test |  |
| BRD-019 | Kesavan | FEAT-007 | NFR-11 | Encryption and audited access | Planned | US-012 | TASK-010, TASK-013 | SUB-085, SUB-086, SUB-087, SUB-088, SUB-089, SUB-090, SUB-091, SUB-104, SUB-105, SUB-106 |  |  |  |  | No test |  |
| BRD-019 | Kesavan | FEAT-007 | NFR-12 | One portable Docker image | Built | US-011 | TASK-001, TASK-002, TASK-003, TASK-006 | SUB-001, SUB-002, SUB-003, SUB-004, SUB-005, SUB-006, SUB-007, SUB-008, SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-026 | One image runs migrate, api and worker with role assertions. | Health and database role assertions pass. | RUN-058 | Pass |  |
| BRD-019 | Kesavan | FEAT-007 | API-01 | Versioned /v1 with diff check | Built | US-011 | TASK-001, TASK-002, TASK-003, TASK-006 | SUB-001, SUB-002, SUB-003, SUB-004, SUB-005, SUB-006, SUB-007, SUB-008, SUB-009, SUB-010, SUB-011, SUB-012, SUB-013, SUB-014, SUB-015, SUB-016, SUB-017, SUB-018, SUB-019, SUB-048, SUB-049, SUB-050, SUB-051, SUB-052, SUB-053, SUB-054, SUB-055, SUB-056, SUB-057 | TC-023 | Automated: openapi contract. | The committed spec matches the routes. | RUN-053 | Pass |  |
| BRD-020 | Kesavan | FEAT-009 | FR-12 | Epsilon-greedy contextual bandit | Planned | US-014 | TASK-013 | SUB-104, SUB-105, SUB-106 |  |  |  |  | No test |  |
| BRD-020 | Kesavan | FEAT-009 | FR-21 | Learner updates the policy | Planned | US-014 | TASK-013 | SUB-104, SUB-105, SUB-106 |  |  |  |  | No test |  |
| BRD-020 | Kesavan | FEAT-009 | FR-22 | Weekly reflection proposes only | Planned | US-014 | TASK-013 | SUB-104, SUB-105, SUB-106 |  |  |  |  | No test |  |
| BRD-020 | Kesavan | FEAT-009 | FR-23 | Warehouse, objects, calendar, web app | Planned | US-014 | TASK-013 | SUB-104, SUB-105, SUB-106 |  |  |  |  | No test |  |
| BRD-021 | Kesavan | FEAT-010 | FR-24 | Offline extraction of a knowledge source | Planned | US-015 | TASK-009 | SUB-077, SUB-078, SUB-079, SUB-080, SUB-081, SUB-082, SUB-083, SUB-084 |  |  |  |  | No test |  |
| BRD-021 | Kesavan | FEAT-010 | FR-25 | Per-item review status | Planned | US-015 | TASK-009 | SUB-077, SUB-078, SUB-079, SUB-080, SUB-081, SUB-082, SUB-083, SUB-084 |  |  |  |  | No test |  |
| BRD-021 | Kesavan | FEAT-010 | FR-26 | Retrieve approved knowledge into chat | Planned | US-016 | TASK-009, TASK-011 | SUB-077, SUB-078, SUB-079, SUB-080, SUB-081, SUB-082, SUB-083, SUB-084, SUB-092, SUB-093, SUB-094, SUB-095, SUB-096, SUB-097, SUB-098, SUB-099 |  |  |  |  | No test |  |
| BRD-021 | Kesavan | FEAT-010 | FR-27 | Source labels | Planned | US-016 | TASK-009, TASK-011 | SUB-077, SUB-078, SUB-079, SUB-080, SUB-081, SUB-082, SUB-083, SUB-084, SUB-092, SUB-093, SUB-094, SUB-095, SUB-096, SUB-097, SUB-098, SUB-099 |  |  |  |  | No test |  |
| BRD-021 | Kesavan | FEAT-010 | FR-28 | Competency framework as data | Planned | US-015 | TASK-009 | SUB-077, SUB-078, SUB-079, SUB-080, SUB-081, SUB-082, SUB-083, SUB-084 |  |  |  |  | No test |  |
| BRD-021 | Kesavan | FEAT-010 | SAF-16 | Attribution must cite an item | Planned | US-016 | TASK-009, TASK-011 | SUB-077, SUB-078, SUB-079, SUB-080, SUB-081, SUB-082, SUB-083, SUB-084, SUB-092, SUB-093, SUB-094, SUB-095, SUB-096, SUB-097, SUB-098, SUB-099 |  |  |  |  | No test |  |
| BRD-021 | Kesavan | FEAT-010 | SAF-17 | Excluded topics filter | Planned | US-015 | TASK-009 | SUB-077, SUB-078, SUB-079, SUB-080, SUB-081, SUB-082, SUB-083, SUB-084 |  |  |  |  | No test |  |
| BRD-022 | Kesavan | FEAT-011 | FR-29 | Optional health screening to codes | Planned | US-017 | TASK-011 | SUB-092, SUB-093, SUB-094, SUB-095, SUB-096, SUB-097, SUB-098, SUB-099 |  |  |  |  | No test |  |
| BRD-022 | Kesavan | FEAT-011 | FR-30 | Reviewed activity library | Planned | US-017 | TASK-011 | SUB-092, SUB-093, SUB-094, SUB-095, SUB-096, SUB-097, SUB-098, SUB-099 |  |  |  |  | No test |  |
| BRD-022 | Kesavan | FEAT-011 | FR-31 | Baseline and weekly questions | Planned | US-017 | TASK-011 | SUB-092, SUB-093, SUB-094, SUB-095, SUB-096, SUB-097, SUB-098, SUB-099 |  |  |  |  | No test |  |
| BRD-022 | Kesavan | FEAT-011 | FR-32 | Missed-habit reason to proposal | Planned | US-017 | TASK-011 | SUB-092, SUB-093, SUB-094, SUB-095, SUB-096, SUB-097, SUB-098, SUB-099 |  |  |  |  | No test |  |
| BRD-022 | Kesavan | FEAT-011 | FR-33 | Weekly progress summary | Planned | US-017 | TASK-011 | SUB-092, SUB-093, SUB-094, SUB-095, SUB-096, SUB-097, SUB-098, SUB-099 |  |  |  |  | No test |  |
| BRD-022 | Kesavan | FEAT-011 | FR-34 | Knowledge Library screen | Planned | US-016 | TASK-009, TASK-011 | SUB-077, SUB-078, SUB-079, SUB-080, SUB-081, SUB-082, SUB-083, SUB-084, SUB-092, SUB-093, SUB-094, SUB-095, SUB-096, SUB-097, SUB-098, SUB-099 |  |  |  |  | No test |  |
| BRD-022 | Kesavan | FEAT-011 | SAF-15 | Reject contraindicated activities | Planned | US-017 | TASK-011 | SUB-092, SUB-093, SUB-094, SUB-095, SUB-096, SUB-097, SUB-098, SUB-099 |  |  |  |  | No test |  |
| BRD-022 | Kesavan | FEAT-011 | PRV-13 | Screening data protected | Planned | US-017 | TASK-011 | SUB-092, SUB-093, SUB-094, SUB-095, SUB-096, SUB-097, SUB-098, SUB-099 |  |  |  |  | No test |  |
| BRD-023 | Kesavan | FEAT-012 | REQ-035 | App screens for the daily loop | Partly built | US-027 | TASK-008, TASK-024, TASK-025 | SUB-069, SUB-070, SUB-071, SUB-072, SUB-073, SUB-074, SUB-075, SUB-076, SUB-139, SUB-140, SUB-141, SUB-142, SUB-143, SUB-144 |  |  |  |  | No test | Open: Q-017. |
| BRD-023 | Kesavan | FEAT-012 | REQ-036 | Accessibility of the app | Partly built | US-027 | TASK-008, TASK-024, TASK-025 | SUB-069, SUB-070, SUB-071, SUB-072, SUB-073, SUB-074, SUB-075, SUB-076, SUB-139, SUB-140, SUB-141, SUB-142, SUB-143, SUB-144 | TC-030 | Automated: bubble speaker labels, switch colours, colour scheme and no raw styles. | Labels, colours and theme rules hold. Contrast, text size and touch targets on a device are not covered. | RUN-057 | Pass | Open: Q-017. |
| BRD-023 | Kesavan | FEAT-012 | REQ-037 | Safety states are first-class screens | Partly built | US-027 | TASK-008, TASK-024, TASK-025 | SUB-069, SUB-070, SUB-071, SUB-072, SUB-073, SUB-074, SUB-075, SUB-076, SUB-139, SUB-140, SUB-141, SUB-142, SUB-143, SUB-144 | TC-025 | Automated: app safety and source label helpers. | Call links and label views are built correctly. UI rendering is not covered. | RUN-055 | Pass | Open: Q-017. |
| BRD-023 | Kesavan | FEAT-012 | REQ-038 | Dev pre-pilot test app | Partly built | US-027 | TASK-008, TASK-024, TASK-025 | SUB-069, SUB-070, SUB-071, SUB-072, SUB-073, SUB-074, SUB-075, SUB-076, SUB-139, SUB-140, SUB-141, SUB-142, SUB-143, SUB-144 | TC-024 | Automated: app chat and proposal logic. | App logic for chat, proposals, consent and settings holds. | RUN-054 | Pass | Open: Q-026. |
| BRD-024 | Kesavan | FEAT-020 | REQ-025 | Assess skill improvement, not only completion | Not in design | US-024 | TASK-021 | SUB-131, SUB-132, SUB-133 |  |  |  |  | No test |  |
| BRD-024 | Kesavan | FEAT-020 | REQ-039 | Competency model and proficiency levels | Not in design | US-024 | TASK-021 | SUB-131, SUB-132, SUB-133 |  |  |  |  | No test |  |
| BRD-024 | Kesavan | FEAT-015 | REQ-011 | Habit strategy library matched to the user | Not in design | US-020 | TASK-017 | SUB-117, SUB-118, SUB-119 |  |  |  |  | No test |  |
| BRD-024 | Kesavan | FEAT-015 | REQ-012 | Goal and track selection | Not in design | US-020 | TASK-017 | SUB-117, SUB-118, SUB-119 |  |  |  |  | No test |  |
| BRD-024 | Kesavan | FEAT-015 | REQ-013 | Map routines from any source into the plan | Planned | US-020 | TASK-017 | SUB-117, SUB-118, SUB-119 |  |  |  |  | No test |  |
| BRD-024 | Kesavan | FEAT-015 | REQ-014 | Multi-week roadmap | Not in design | US-020 | TASK-017 | SUB-117, SUB-118, SUB-119 |  |  |  |  | No test |  |
| BRD-024 | Kesavan | FEAT-015 | REQ-015 | Update profile and strategy from outcomes | Not in design | US-020 | TASK-017 | SUB-117, SUB-118, SUB-119 |  |  |  |  | No test |  |
| BRD-024 | Kesavan | FEAT-015 | REQ-040 | Progress dashboard and roadmap view | Not in design | US-020 | TASK-017 | SUB-117, SUB-118, SUB-119 |  |  |  |  | No test |  |
| BRD-024 | Kesavan | FEAT-018 | REQ-024 | Research several sources into a custom routine | Not in design | US-024 | TASK-021 | SUB-131, SUB-132, SUB-133 |  |  |  |  | No test |  |
| BRD-024 | Kesavan | FEAT-018 | REQ-026 | Content rights for generated routines | Not in design | US-024 | TASK-021 | SUB-131, SUB-132, SUB-133 |  |  |  |  | No test |  |
| BRD-025 | Kesavan | FEAT-021 | REQ-041 | Pilot measures | Not in design | US-028 | TASK-026 | SUB-145, SUB-146 |  |  |  |  | No test | Open: Q-019. |
| BRD-026 | Mayilz | FEAT-017 | REQ-016 | Accountability partner with chosen sharing | Not in design | US-023 | TASK-020 | SUB-128, SUB-129, SUB-130 |  |  |  |  | No test | Open: Q-010. |
| BRD-026 | Mayilz | FEAT-017 | REQ-032 | Per-user database protection before cross-user roles | Not in design | US-023 | TASK-020 | SUB-128, SUB-129, SUB-130 |  |  |  |  | No test | Open: Q-011. |
| BRD-026 | Mayilz | FEAT-017 | REQ-033 | Partners see totals by default | Not in design | US-023 | TASK-020 | SUB-128, SUB-129, SUB-130 |  |  |  |  | No test |  |

## Coverage summary

| Measure | Provided by | Count |
| --- | --- | --- |
| Requirements | All | 127 |
| Delivery: Built | All | 49 |
| Delivery: Deferred | All | 2 |
| Delivery: Designed, not built | All | 1 |
| Delivery: Future scope | All | 1 |
| Delivery: Not in design | All | 32 |
| Delivery: Partly built | All | 7 |
| Delivery: Planned | All | 35 |
| Every linked test passed in scope | All | 51 |
| Has a failed or blocked test in scope | All | 0 |
| Has a test not run in scope | All | 3 |
| No test linked | All | 73 |
| Requirements | Analyst (Claude Code) | 6 |
| Delivery: Not in design | Analyst (Claude Code) | 6 |
| Every linked test passed in scope | Analyst (Claude Code) | 0 |
| Has a failed or blocked test in scope | Analyst (Claude Code) | 0 |
| Has a test not run in scope | Analyst (Claude Code) | 0 |
| No test linked | Analyst (Claude Code) | 6 |
| Requirements | Kesavan | 93 |
| Delivery: Built | Kesavan | 49 |
| Delivery: Not in design | Kesavan | 3 |
| Delivery: Partly built | Kesavan | 7 |
| Delivery: Planned | Kesavan | 34 |
| Every linked test passed in scope | Kesavan | 51 |
| Has a failed or blocked test in scope | Kesavan | 0 |
| Has a test not run in scope | Kesavan | 3 |
| No test linked | Kesavan | 39 |
| Requirements | Mayilz | 28 |
| Delivery: Deferred | Mayilz | 2 |
| Delivery: Designed, not built | Mayilz | 1 |
| Delivery: Future scope | Mayilz | 1 |
| Delivery: Not in design | Mayilz | 23 |
| Delivery: Planned | Mayilz | 1 |
| Every linked test passed in scope | Mayilz | 0 |
| Has a failed or blocked test in scope | Mayilz | 0 |
| Has a test not run in scope | Mayilz | 0 |
| No test linked | Mayilz | 28 |
