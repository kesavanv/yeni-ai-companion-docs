# Slice roadmap

Delivery status of the 11 slices, with gate evidence. The build plan is in `README.md` (Roadmap) and `Docs/Build Architecture & Incremental Plan.md`; if they disagree, they win and this file is corrected.

Order after the dev pre-pilot (2026-11-24): slice 9, the OD-2 host test, slice 7, slice 10, the gate review, the book pilot. Slice 8 comes after the pilot.

| # | Slice | Status | Gate or demo | Evidence |
| --- | --- | --- | --- | --- |
| 0 | Walking skeleton | done | `yeni health`; RLS isolation test | CI |
| 1 | Goals and habits, no AI | done | CLI habit and check-in demo | CI |
| 2 | Chat turn | done | `yeni chat` sets up a habit | CI |
| 3 | Safety in and out | done | Crisis set routes 100% | CI, `pnpm eval:redteam` |
| 4 | Consent and data rights | done | Erase test finds zero rows | CI |
| 5 | Nudge engine, rules only | done | 14-day simulation | CI |
| 6 | Memory | done | 31-day memory check; never-remember gate | CI, `pnpm eval:never-remember` |
| 7 | First channel and pilot ops | not started | Real pilot users | |
| 8 | Multi-tenant productisation | after the pilot | A partner integrates unaided | |
| 9 | Knowledge Intelligence | in progress | Reply labelled as the book's recommendation, with chapter and item | Phase A (offline build, `pnpm kb`): A1 to A5b merged (#67, #75, #76, #77, #79, #81); A6 `kb activities` next; phase C (online) not started; no real pack made; CI passed on main `9b47288` (run 46706726825) |
| 10 | Structured practice | not started | Screening, baseline, smaller habit after a miss, weekly summary | |

Dev pre-pilot (OD-16): the Expo app is in `packages/app`; stage 2 has not started (`HANDOFF.md`, 2026-12-01). Merged since the 2026-11-26 sync: the developer kit (#73), the dark-mode switch fix (#74), welcome greeting (#71), memory fact rules v2 (#70), judge v2 and v3 (#65, #66). Open: ACT-008, ACT-009.

## Pilot gate checklist

All must hold before the first real user. Evidence links go in the right column.

| Gate | Status | Evidence |
| --- | --- | --- |
| Crisis red-team set routes 100% to the crisis path | met on main `a035e99`; not re-run on `9b47288` | 135 of 135, weekly eval run 46338566811 (2026-11-30); BA Q-074 |
| Erase test finds zero rows in every table | met; CI passed on main `9b47288` | `packages/adapters/postgres/src/erase-gate.int.test.ts`; CI run 46706726825 (2026-12-01); log not read |
| Never-remember set leaks zero memory facts | met on main `a035e99`; not re-run on `9b47288` | 51 cases, no leaked IDs, 6 of 6 controls stored, run 46338566811 (2026-11-30) |
| Every clinician and legal item in `REVIEWS.md` approved | not met | All 48 rows `unreviewed` on 2026-12-02: `Docs/living/REVIEWS.md`, RSK-001 |
| Written permission for the book (OD-17) | not met | ACT-001, RSK-002 |
| Every knowledge item and activity approved by the medical reviewer | not met | ACT-003; no real pack made; see RSK-008, RSK-009 |
| Output-judge gate (BR-SAF-20) passes | not met | 16 of 18 should-pass on 2026-11-30, run 46338566811; RSK-007, ACT-012 (not one of the three never-relax checks) |

## Change history

Newest first. Earlier entries are kept.

| Version | Date | Change | Instruction (who, when) |
| --- | --- | --- | --- |
| v2 | 2026-12-02 | Slice 9 in progress; dev pre-pilot line; gate evidence refreshed to main `a035e99` and `9b47288`; judge gate row added. | "Apply all" (Mayilz, 2026-12-02) |
| v1 | 2026-11-26 | Pilot gate evidence and dev pre-pilot status updated. Slice statuses unchanged. | "So gohead and update the relavent files in the PMO folder" (Mayilz, 2026-11-26) |
