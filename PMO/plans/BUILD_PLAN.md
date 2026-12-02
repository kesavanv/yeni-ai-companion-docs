# Build plan: Pilot release

Scope as confirmed by Mayilz on 2026-12-02 after talking with Kesavan: **Pilot = every book pilot requirement in `Docs/living/REQUIREMENTS.md` + every requirement on the UC1 swimlane (journey v8) + every item marked Phase 1 in the RTM register (v19).** Release names: pre-pilot (done), **Pilot** (this plan, the immediate release), **MVP** (UC2, later, not planned here). RTM and UC1 still say "Phase 1"; Mayilz will rename them to "Pilot" in another thread. This plan uses "Pilot" and notes "Phase 1" where it quotes the RTM. `REQUIREMENTS.md` is not edited (Kesavan owns it).

No estimates or dates yet: run `/pmo-plan wbs` and `estimate` after the questions at the end are answered.

## Answer first

- **Forecast date: none yet.** The scope grew a lot, and I will not guess a date.
- **The Pilot is far larger than the book pilot I planned on 2026-12-02.** The RTM counts 35 Phase 1 business needs and 136 Phase 1 requirements (the `REQUIREMENTS.md` pilot items plus 49 new `REQ-` items). Of the new items, 39 are "Not in design", 2 are "Designed, not built", 7 are "Partly built" and 1 is "Planned". Slices 0 to 6 took about 12 days at one developer, but that was a design already written and code only. About a third of this scope has no design at all.
- **Three parts are different in kind from anything built so far**, and each needs a specialist before it is built:
  - **Money:** booking and paid consultations (REQ-020, REQ-021, REQ-060, E8 to E11). Needs legal and finance advice on taking payment and sharing fees (DEP-008). Advice not yet taken; I have not verified the rules.
  - **People other than the user:** the author dashboard and the accountability partner (REQ-016, 017, 018, 033, 053, REQ-032). The partner is a contact who has not signed up, so consent and DPDP handling for them need legal review. REQ-032 changes database protection so one user's data can be seen by another role, which touches the erase and RLS gates.
  - **Profile data:** Big Five traits (REQ-010), importing memory from another AI tool (REQ-008) and a completeness score (REQ-009) sit beside the never-remember gate (SAF-14). Each needs a clinician or privacy view first.
- **Biggest three risks to the date:** (1) scope that is still moving: most new requirements are "In review" or "Draft", so there is no approved baseline (RSK-010); (2) the external reviews and permissions, all unstarted (RSK-001, RSK-002); (3) one developer for all of it (RSK-006).
- **Decisions needed before an estimate** are listed at the end.
- **If the date must hold:** cut scope and never the gates. Cut first: paid consultations in the app (E10, E11: take booking requests and settle payment outside the app for the Pilot), several tracks (REQ-001, 002, 034; Q-070 already leans to one routine), Big Five and memory import (REQ-008, 010), the harder-step and surroundings features (REQ-044, 047), FR-34. Not cut: SAF-04, PRV-05, SAF-14, review gate 4, knowledge gate 6.

## Pre-pilot (done) and a mismatch

Mayilz and Kesavan say the pre-pilot is complete. `SLICES.md` and `HANDOFF.md` (2026-12-01) say stage 2 has not started, and ACT-008 and ACT-009 are open; REQ-038 (dev pre-pilot test app) is "Partly built" in the RTM. I treat it as closed for this plan (ASSUMED) and propose closing or dropping those actions and updating `SLICES.md`.

## Phases

Order: P0 gets an approved baseline and designs, then the build follows the existing slice order (9, host and channel, 10) with the new UC1 areas placed where they depend on it.

### P0: Scope baseline and design

| Field | Content |
| --- | --- |
| Goal | One approved Pilot scope, with a design for everything marked "Not in design" |
| Scope | Approve or drop the 49 `REQ-` items and BRD-038 to BRD-044 (most are "In review"); close Q-062, 068, 070, 071, 072, 073; specs for the new areas; Kesavan adds the Pilot items to `REQUIREMENTS.md` himself so the build authority matches |
| Exit gate | Every Pilot requirement has a state of Approved or Dropped; each new area has a design the owner has read; the legal and clinical asks in `DEP-` rows are sent |
| Owner | Mayilz (decisions), Kesavan (designs, `REQUIREMENTS.md`), me (plan updates) |
| Dependencies | None external; the sent asks start the external clocks |
| Estimate | TBC |

### P1: Knowledge and routine library (slice 9 plus UC1 phase A)

| Field | Content |
| --- | --- |
| Goal | The one book routine is extracted, reviewed, and shown in a routine library with chapter and item references |
| Scope in | FR-24, FR-25, FR-26, FR-27 (slice 9 part), FR-28, SAF-16, SAF-17; A6 `kb activities`; REQ-003, REQ-005, REQ-059 (author supplies or consents to the book, confirms the method, consents to the listing); REQ-013 (map routines into the plan); REQ-055, REQ-056 (library is the landing screen; one routine of several habits) |
| Scope out | Book upload or online fetch (REQ-004) and later health content (A8, REQ-023): Later |
| Exit gate | CI green; a reply labelled as the book's recommendation with chapter and item (CLI demo); SAF-16 test; no out-of-scope survivors in `kb eval extract`; the loader refuses packs that are not fully approved (RSK-009); routine not listed to real users before written permission (Q-073) |
| Dependencies | DEP-001, DEP-003, DEP-008. Fallback: openly licensed guidance through the same pipeline (OD-17) |
| Risks | RSK-002, RSK-008, RSK-009 |

### P2: Host, sign-in and mobile app (slice 7 plus UC1 B1, B2, B12, B13)

| Field | Content |
| --- | --- |
| Goal | A real invited user on a real Android phone uses the app from the Mumbai host, online only |
| Scope in | FR-20; API-08 (end-user token part); PRV-06, 09, 10, 11, 12; NFR-02 (fallback provider, cost caps), NFR-08, 09, 11; PRV-07 verified; REQ-035, 036, 037 (app screens, accessibility, safety screens); REQ-062 (online only); REQ-054 (expert role per use case, as design allows) |
| Entry | Host test first (ACT-004) |
| Exit gate | Host test passes or AWS Mumbai runs the same checks; crisis, erase and never-remember re-run on the deployed build; kill switch demo; breach runbook; DPIA and notice reviewed by legal |
| Dependencies | DEP-004, DEP-005, DEP-007. Fallback: AWS Mumbai |
| Risks | RSK-003, RSK-005 |

### P3: Personalisation, strategy and structured practice (slice 10 plus UC1 phases B and C)

| Field | Content |
| --- | --- |
| Goal | A user opens the routine, answers the essential questions, is screened, gets a plan matched to them, and sees a weekly summary |
| Scope in | REQ-006, 007, 009, 042, 057, 058 (intake, questions, completeness, identity, personalisation starts on opening, essential items before starting); REQ-011, 012, 014, 015, 043 (strategy, track selection, multi-week roadmap, update from outcomes, four-laws check); FR-27 (slice 10 part), FR-29 to FR-34, SAF-15, PRV-13 |
| Needs a specialist first | REQ-008 (memory import), REQ-010 (Big Five hint): privacy and clinical view on the never-remember gate; I would hold both until then |
| Exit gate | Screening answers reach neither memory nor the LLM (PRV-13) and are covered by erase, export and never-remember cases; planner rejects contraindicated activities (SAF-15); weekly summary passes output validation with template fallback; CLI and app demo of intake, screening, plan, smaller habit after a miss, weekly summary |
| Dependencies | DEP-002, DEP-003, DEP-006 |
| Risks | RSK-001, RSK-008 |

### P4: Daily loop, adaptation and progress (UC1 phase D)

| Field | Content |
| --- | --- |
| Goal | The daily loop adapts to the user and shows progress without shame |
| Scope in | REQ-045, 046, 047, 048, 049, 050, 051 (feedback, "did it suit you", harder step, milestones, fading support, pause and resume, context-aware reminders); REQ-040 (progress dashboard and roadmap view); REQ-044 (surroundings); REQ-041, 052 (Pilot measures, behaviour-change measures); SAF-13 (anti-dependence); FR-22 (weekly reflection, UC1 D10) |
| Conflicts to settle | FR-21, FR-23 and NFR-10 are `Post` in `REQUIREMENTS.md` but "Phase 1" in the RTM (flow-down from BRD-010 and BRD-018); FR-22 matches UC1 D10. Not placed until you decide (below) |
| Exit gate | 14 to 30 day simulation shows adaptation without a guardrail breach; reflection only proposes (nothing applies unconfirmed); measures defined and recorded before real users (Q-033) |
| Risks | RSK-010 |

### P5: Roles, author services and tracks (UC1 phase E)

| Field | Content |
| --- | --- |
| Goal | The author sees totals and answers questions, the user can bring in an accountability partner, and consultations can be booked |
| Scope in | REQ-016, 033, 053, REQ-032 (accountability partner and per-user protection across roles); REQ-017, 018, 019 (author consent, dashboard of totals, ask the author); REQ-020, 021, 060 (booking, payment, author share); REQ-001, 002, 034 (several tracks and domain packs; Q-070 asks whether Phase 1 needs them) |
| Not in the Pilot | REQ-022 (revenue and conversion reporting, marked Deferred); UC2 marketplace (MVP) |
| Needs a specialist first | Payment and fee sharing (legal and finance); contact consent for the partner (legal); what the author may see (consent notice v2, REV-20) |
| Exit gate | Erase gate extended to the new tables and still zero rows; an author or partner cannot read another user's rows (RLS test per role); consent withdrawal stops sharing and is shown to the user; a booking and payment test in the provider's test mode |
| Dependencies | DEP-008 plus new rows: payment provider, legal for partner consent |
| Risks | RSK-010 and new ones below |

### P6: Gate review and launch

| Field | Content |
| --- | --- |
| Goal | All release gates have evidence and the partner's 10 to 20 users start |
| Scope in | Gates 1 to 6; `REVIEWS.md` has no `clinician` or `legal` row other than `approved`; judge gate passing (RSK-007); invite codes sent through the partner; rollback and first-week monitoring |
| Exit gate | One-page gate review signed by Mayilz, with eval run IDs on the release build, the erase result and the approved review rows |
| Dependencies | DEP-001 to DEP-006 `received`, plus the new ones |

## Not being done in the Pilot

MVP and UC2 (marketplace, the app's own routines), book upload or fetch (REQ-004), later health content (A8, REQ-023), offline recording and sync (REQ-062 is online only, Phase 2), revenue and conversion reporting (REQ-022), slice 8 (tenant keys, webhooks, widget), minors, iOS, Hindi or Hinglish (OD-14).

## Proposed register changes (not applied; for approval)

| Register | Proposal |
| --- | --- |
| RSK | New: legal and finance risk for payments and fee share; partner and author data sharing under DPDP; profile features (Big Five, memory import) against the never-remember gate; scope with no approved baseline (extend RSK-010); `REQUIREMENTS.md` and the RTM disagree on what the Pilot is (until Kesavan updates it) |
| DEP | New: payment provider; legal advice on partner consent and author data sharing; finance and legal on the author's share (extends DEP-008) |
| DEC | New: release names (pre-pilot, Pilot, MVP) and the Pilot scope rule of 2026-12-02 |
| ACT | Close or drop ACT-008 and ACT-009 if pre-pilot is closed; new: Mayilz to rename Phase 1 to Pilot in the RTM and UC1 (in progress in another thread) |
| SLICES.md | Add the release names and the Pilot scope line; fix the pre-pilot status |

## Plan checks (this draft)

| # | Check | Result |
| --- | --- | --- |
| 1 to 4, 7 | Capacity, WBS, buffer, test order | Not run: no WBS or estimate yet |
| 2 | Critical path | Draft: P0 designs and approvals, then P1, P2, P3, P4, P5 in a single developer's order; the external reviews run beside and probably set the date |
| 5 | Gates in the phase that needs them | Pass |
| 6 | External dependencies have owner, date, fallback | Fail: owners and fallbacks given, dates TBC; three new dependencies not yet in the register |
| 8 | Forecast confidence and announce date | Fail: none yet |
| 9 | Scope IDs exist | Pass for `REQUIREMENTS.md` and RTM v19. UC1 steps are mapped through their `REQ-` items; D16, B6, B7 and A8 step IDs are covered by REQ-053, FR-29, REQ-008 and REQ-023 |
| 10 | Unknowns marked | Pass |

## Change history

Newest first. Earlier entries are kept.

| Version | Date | Change | Instruction (who, when) |
| --- | --- | --- | --- |
| v2 | 2026-12-02 | Scope widened to the Pilot: `REQUIREMENTS.md` book pilot + UC1 journey v8 + RTM v19 Phase 1. Six phases; release names; conflicts and register proposals. v1 is in `archive/BUILD_PLAN_v1_2026-12-02.md`. | "Pilot phase is the targetted immediate release.. The requirement for it is all the book pilot requirement from Requirements.md + Requirement from UC1 swimlane diagram + all the items marked as Phase 1 in RTM. Dont update anything in requirements.md file." (Mayilz, 2026-12-02) |
| v1 | 2026-12-02 | First version: four phases from `REQUIREMENTS.md`. | "/pmo-plan based on the requirements.md file in living document" (Mayilz, 2026-12-02) |
