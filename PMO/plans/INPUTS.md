# Plan inputs

What the delivery plan is built on. Status: `GIVEN` (the owner said it), `ASSUMED` (my working value, confirm or correct), `TBC` (unknown, blocks a date). Scope comes from `Docs/living/REQUIREMENTS.md` (read 2026-12-02); this file does not copy requirement text.

## Inputs

| Input | Given | Value | Status |
| --- | --- | --- | --- |
| Scope per phase | Yes | Pilot release = book pilot items in `REQUIREMENTS.md` + UC1 swimlane (journey v8) + every item marked Phase 1 in RTM v19. MVP (UC2) is later and not planned. Slice 8 stays out. Conflicts (FR-21, FR-23, NFR-10 are `Post` there, Phase 1 in the RTM) are open. See `BUILD_PLAN.md` v2. | GIVEN (2026-12-02, after Mayilz and Kesavan) |
| Release names | Yes | Pre-pilot (done per Mayilz and Kesavan; `SLICES.md` and `HANDOFF.md` disagree), Pilot, MVP. RTM and UC1 will be renamed from "Phase 1" to "Pilot" in another thread. | GIVEN (2026-12-02) |
| Team: roles and productive hours | Yes | One senior developer with Claude Code, 6 focused hours a day; one manual tester with Claude, 6 hours a day (template note, 2026-11-29). Names and whether the tester is already on board: not stated. | GIVEN (2026-11-29, reconfirm); tester start TBC |
| Owner and approver | Yes | Mayilz owns the plan and approves register changes; Kesavan (STK-08) is the developer on the HANDOFF track. | ASSUMED from the registers |
| Sprint length | Yes | 5 working days | GIVEN (2026-11-29) |
| Start date | No | Thursday 2026-12-03, so the first sprint is a short one (3 days) or starts Monday 2026-12-07 | ASSUMED |
| Target go-live and who it is announced to | No | None given. The pilot is the book pilot with 10 to 20 working adults through one wellness partner (OD-13). | TBC |
| Buffer policy | Yes | Buffer so the announced go-live holds (2026-11-29). Method proposed in `PLAN_TEMPLATES.md`: task contingency of one spread on the critical path plus a project buffer; announce the P80 date. | GIVEN (principle); sizes ASSUMED |
| Focus factor | No | 0.8 of the productive hours (meetings, review, interruptions) | ASSUMED |
| Working calendar and holidays | No | Monday to Friday; no holidays, leave or partner dates entered. India public holidays and the owner's leave are missing. | TBC |
| Hard constraints | Partly | DPDP: personal data in an India region (PRV-09); the DPDP Rules' 13 May 2027 obligations (RSK-005). Budget: not stated. | GIVEN (law); budget TBC |
| Gates that cannot move | Yes | Crisis red-team 100%, erase finds zero rows, never-remember leaks zero (CLAUDE.md); review gate 4 and knowledge gate 6 (`REQUIREMENTS.md`). | GIVEN |
| External dependencies | Yes | DEP-001 rights owner, DEP-002 clinician, DEP-003 medical reviewer, DEP-004 wellness partner, DEP-005 legal, DEP-006 nutritionist, DEP-007 Anthropic retention, DEP-008 author consent. None has a date. Every row is `not started`. | GIVEN; dates TBC |
| Definition of done | Yes | A slice is done when its automated check passes in CI and a CLI demo shows the behaviour (release gate 3). A phase is done when its exit gate in `BUILD_PLAN.md` has evidence. | GIVEN |
| Delivery speed so far | Evidence | From `git log` on main: slices 0 to 2 in 2 days (5 to 6 Nov), slice 3 on 10 Nov, slices 4 and 5 on 11 Nov, slice 6 on 16 Nov. Slice 9 phase A: A1 to A5b in 6 days (26 Nov to 1 Dec). Those slices were code only, with no outside party. | Fact |

## Open questions for the owner

1. Is there a target date for the first real user, or should the plan work out the earliest honest date?
2. Is the manual tester on board now, and from what date? Is there a named person?
3. Any leave, holidays or partner dates between now and the first quarter of 2027?
4. ~~Should the pilot wait for the book?~~ Answered 2026-12-02: the Pilot is one release with the whole scope (the routine from the book is its content).

## Not checked

Budget, partner contract terms, and legal or clinical timelines are unknown and outside the repository.

## Change history

Newest first. Earlier entries are kept.

| Version | Date | Change | Instruction (who, when) |
| --- | --- | --- | --- |
| v2 | 2026-12-02 | Scope row and release names updated to the Pilot definition; question 4 answered. v1 is in `archive/INPUTS_v1_2026-12-02.md`. | "Pilot phase is the targetted immediate release.. The requirement for it is all the book pilot requirement from Requirements.md + Requirement from UC1 swimlane diagram + all the items marked as Phase 1 in RTM." (Mayilz, 2026-12-02) |
| v1 | 2026-12-02 | First version, from `REQUIREMENTS.md`, `SLICES.md`, the registers and `git log`. | "/pmo-plan based on the requirements.md file in living document" (Mayilz, 2026-12-02) |
