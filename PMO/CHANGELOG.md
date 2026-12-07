# PMO change register

One row per `/pmo-sync` run that changed the PMO folder. Previous copies of changed files are in `archive/`.

## Versions

| Version | Date | Baseline commit | Files changed | Added IDs | Changed IDs | Closed IDs | Instruction |
| --- | --- | --- | --- | --- | --- | --- | --- |
| v3 | 2026-12-07 | 05e8d50 | ACTIONS, DECISIONS, RISKS, DEPENDENCIES, STAKEHOLDERS, SLICES, README | ACT-015, DEC-019 to DEC-022, RSK-011 | ACT-001, 002, 003, 005, 007, 008; DEC-018; RSK-001, 009; DEP-002, 003; STK-08; slice 9, gate checklist | ACT-012, 013, 014; RSK-007 | "Apply all" (Mayilz, 2026-12-07) |
| v2 | 2026-12-02 | 1825280 | ACTIONS, DECISIONS, RISKS, DEPENDENCIES, STAKEHOLDERS, SLICES | ACT-012 to ACT-014, DEC-014 to DEC-018, RSK-007 to RSK-010, DEP-008 | ACT-001, 002, 003, 005, 007, 008, 009; DEC-013; RSK-001; DEP-002, 003, 007; STK-04, 05, 08; slice 9, gate checklist | ACT-011 | "Apply all" (Mayilz, 2026-12-02) |
| v1 | 2026-11-26 | 898839d | ACTIONS, DECISIONS, RISKS, DEPENDENCIES, STAKEHOLDERS, SLICES, README | ACT-007 to ACT-011, DEC-009 to DEC-013, DEP-007, STK-08, STK-09 | RSK-005, DEP-002 | none | "So gohead and update the relavent files in the PMO folder" (Mayilz, 2026-11-26) |

v1 was the first sync, compared from commit `665e050`. Not read in full, a limit Mayilz accepted: the superpowers specs and plans, `Docs/System Architecture.md`, the build plan, the PRD and the book pilot proposal.

v3 limits: the new specs and plans, the `DEMO_RUNBOOK.md` changes and the full `BUSINESS_RULES.md` diff were not read in full. The Excel round trip and the private-copy deletion rest on `HANDOFF.md` alone.

## Open conflicts

| Raised | Sources that disagree | What differs | To settle |
| --- | --- | --- | --- |
| 2026-11-26 | `REQUIREMENTS.md` and `BUSINESS_RULES.md` (Business Analysis Q-012) | PRV-07 shows Proposed; BR-PRV-04 is Implemented. | Mayilz to reconfirm |
| 2026-11-26 | RSK-006 and the 2026-11-24 meeting note | The risk says one person holds all knowledge; the note lists two founding members and an advisor. | Mayilz |
| 2026-12-02 | `REQUIREMENTS.md` OD-17 and `HANDOFF.md` key decisions (2026-11-28) | OD-17 bars book text from anyone but the builder; the review sheet with verbatim anchors goes to the author's nominee doctor (RSK-008, BA Q-054). 2026-12-07: HANDOFF (2026-12-05) lists sending the medical sheet to the author's doctor as a next step. | Mayilz and Kesav, with a legal view |
| 2026-12-07 | `plans/BUILD_PLAN.md` and `INPUTS.md` (2026-12-02) against `HANDOFF.md` (2026-12-05) and `roadmap/SLICES.md` | The plan records the pre-pilot as complete; the handoff says the stage 2 run is still to come. | Mayilz and Kesav |
| 2026-12-02 | PMO roadmap and BA register (Q-062) | The roadmap says "pilot"; BA says Phase 1, not yet defined as the same thing. | Mayilz |

## Sources

| Source | Fingerprint (`git hash-object`) |
| --- | --- |
| `README.md` | bd0795e82e060c6b83789336d53304ef28c8ea78 |
| `HANDOFF.md` | c054c467c4dbf03cf6232880ae2ebd3a903ce3ae |
| `.claude/CLAUDE.md` | b221326d14b39baeb5429e5a5b9b56554ae6a26a |
| `Docs/living/REQUIREMENTS.md` | fdf2fefeba2f7b1fe5b9406f18f4168a12e6b2db |
| `Docs/living/BUSINESS_RULES.md` | 111fd486111d65cb0f2a4cbb44e4e9b3b61e90bf |
| `Docs/living/REVIEWS.md` | feb25f25723ade42347fa982c87906efe917b8e5 |
| `Docs/Business Analysis/README.md` | 0ff92edb8b237c827797883334a6fa0d284bf8fa |
| `Docs/Business Analysis/RTM/RTM_Register_v19_2026-12-02.md` | 65b2f1bdf075e580aaaff00b2a577b0de161fa7a |
| `Docs/Business Analysis/Team meeting inputs 2026-11-30_v1_2026-12-01.md` | 642db5d1ba5abadc56ae3b1c6ca05ff3a685dd7a |
| `Docs/PMO/meetings/2026/11/2026-11-24-adhoc-functional-modules-alignment.md` | 1ecd349e4ac56ce01288ba9d2499d54d855cf553 |
| `Docs/PMO/meetings/2026/12/2026-12-02-daily-scrum.md` | 8a14f00764b602c2026f4a7b6209d1ff74b93813 |
| `Docs/PMO/meetings/2026/12/2026-12-03-daily-scrum.md` | 34eee0c44fbe6a9b8f6125f91175ae804b9fc750 |
| `Docs/PMO/meetings/2026/12/2026-12-04-daily-scrum.md` | 5d7d682c39e0a27a5d6dde2a701374ee56a821f8 |
| `Docs/PMO/plans/BUILD_PLAN.md` | 2ad159318a084448e9b1d31a8a1a4e9d84bf1850 |
| `Docs/PMO/plans/INPUTS.md` | 7126ab78737d1011d57b501456b0bdc656f02251 |
