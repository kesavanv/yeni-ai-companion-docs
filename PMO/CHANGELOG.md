# PMO change register

One row per `/pmo-sync` run that changed the PMO folder. Previous copies of changed files are in `archive/`.

## Versions

| Version | Date | Baseline commit | Files changed | Added IDs | Changed IDs | Closed IDs | Instruction |
| --- | --- | --- | --- | --- | --- | --- | --- |
| v2 | 2026-12-02 | 1825280 | ACTIONS, DECISIONS, RISKS, DEPENDENCIES, STAKEHOLDERS, SLICES | ACT-012 to ACT-014, DEC-014 to DEC-018, RSK-007 to RSK-010, DEP-008 | ACT-001, 002, 003, 005, 007, 008, 009; DEC-013; RSK-001; DEP-002, 003, 007; STK-04, 05, 08; slice 9, gate checklist | ACT-011 | "Apply all" (Mayilz, 2026-12-02) |
| v1 | 2026-11-26 | 898839d | ACTIONS, DECISIONS, RISKS, DEPENDENCIES, STAKEHOLDERS, SLICES, README | ACT-007 to ACT-011, DEC-009 to DEC-013, DEP-007, STK-08, STK-09 | RSK-005, DEP-002 | none | "So gohead and update the relavent files in the PMO folder" (Mayilz, 2026-11-26) |

v1 was the first sync, compared from commit `665e050`. Not read in full, a limit Mayilz accepted: the superpowers specs and plans, `Docs/System Architecture.md`, the build plan, the PRD and the book pilot proposal.

## Open conflicts

| Raised | Sources that disagree | What differs | To settle |
| --- | --- | --- | --- |
| 2026-11-26 | `REQUIREMENTS.md` and `BUSINESS_RULES.md` (Business Analysis Q-012) | PRV-07 shows Proposed; BR-PRV-04 is Implemented. | Mayilz to reconfirm |
| 2026-11-26 | RSK-006 and the 2026-11-24 meeting note | The risk says one person holds all knowledge; the note lists two founding members and an advisor. | Mayilz |
| 2026-12-02 | `HANDOFF.md` (one track at a time, 2026-11-26) and the merged work | The rule parks slice 9 at A1; A2 to A5b have merged since and stage 2 has not started. Recorded as DEC-018 `proposed`. | Mayilz to confirm (Kesav, STK-08) |
| 2026-12-02 | `REQUIREMENTS.md` OD-17 and `HANDOFF.md` key decisions (2026-11-28) | OD-17 bars book text from anyone but the builder; the review sheet with verbatim anchors goes to the author's nominee doctor (RSK-008, BA Q-054). | Mayilz and Kesav, with a legal view |
| 2026-12-02 | PMO roadmap and BA register (Q-062) | The roadmap says "pilot"; BA says Phase 1, not yet defined as the same thing. | Mayilz |

## Sources

| Source | Fingerprint (`git hash-object`) |
| --- | --- |
| `README.md` | 761c971f9d61243512fbcc907e438f556658f1cd |
| `HANDOFF.md` | 86d9913a375fc6eda777c6bd3cca54bd8320bbaf |
| `.claude/CLAUDE.md` | c889564bf945a26aceaa8ba154a90a32befdc1fa |
| `Docs/living/REQUIREMENTS.md` | 01192bacab6cda10fcf5ebf47d1f8e39cd8359f7 |
| `Docs/living/BUSINESS_RULES.md` | 44c3f0cf27213d7c0f5d681ce2edf22454459ac3 |
| `Docs/living/REVIEWS.md` | 4745f88274a6b0a14ffca2645f616795a683b6f5 |
| `Docs/Business Analysis/README.md` | 0ff92edb8b237c827797883334a6fa0d284bf8fa |
| `Docs/Business Analysis/RTM/RTM_Register_v19_2026-12-02.md` | 65b2f1bdf075e580aaaff00b2a577b0de161fa7a |
| `Docs/Business Analysis/Team meeting inputs 2026-11-30_v1_2026-12-01.md` | 642db5d1ba5abadc56ae3b1c6ca05ff3a685dd7a |
| `Docs/PMO/meetings/2026/11/2026-11-24-adhoc-functional-modules-alignment.md` | 1ecd349e4ac56ce01288ba9d2499d54d855cf553 |
