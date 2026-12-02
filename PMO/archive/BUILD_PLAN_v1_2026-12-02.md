# Build plan

Phases to the book pilot, taken from `Docs/living/REQUIREMENTS.md` (read 2026-12-02), the order in `Docs/PMO/roadmap/SLICES.md` and the inputs in `INPUTS.md`. Draft for the owner. No estimates or dates yet: run `/pmo-plan estimate` next.

## Answer first

- **Forecast date: none yet.** There are no three-point estimates, and the tester's start, the target date and the calendar are missing (`INPUTS.md`). I will not invent a date.
- **The longest lead time is outside the code, and none of it has started.** Every external dependency is `not started` (DEP-001 to DEP-008), all 48 review rows are `unreviewed`, and the outreach drafts are unsent (ACT-001, 002, 003, 005, 007). The code in this plan is days to weeks of work. Waiting on a clinician, a lawyer or the author is likely weeks to months. The first real user will wait on those, not on the developer.
- **Biggest three risks to the date:** RSK-001 (no clinician review), RSK-002 (no written permission for the book) and RSK-003 (host test fails). Next: RSK-007 (output-judge gate fails) and RSK-006 (one person holds everything).
- **Decisions needed:** (1) target date or "earliest honest date"; (2) whether a first release may go without book content (below); (3) who owns the requirements with no slice (below). Deadline for 1 and 2: before the `estimate` run.
- **If the date must hold:** cut scope, never gates. Recommended order of cuts: FR-34 Knowledge Library screen, FR-33 weekly summary wording by the LLM (keep the template), the nutrition domain (waits for DEP-006), the second competency set in FR-31. Not cut: SAF-04, PRV-05, SAF-14, review gate 4, knowledge gate 6.

### Option for the owner: one release or two

| Option | What it means | Trade-off |
| --- | --- | --- |
| A. One release (current order, OD-13) | Slice 9, host test, slice 7, slice 10, gate review, book pilot | Everything waits on OD-17 and the medical reviewer. Slice 10 is built on approved book items. |
| B. Two releases (recommended) | Release 1 after P2: slices 0 to 6 plus the app and host, no book content, to the partner's 10 to 20 users once review gate 4 passes. Release 2 after P3 and gate 6: book knowledge and structured practice. | Needs the clinician and legal reviews earlier, but they are needed anyway. Gives real users and real data months sooner, and the book blocker stops holding the whole product. Changes the "book pilot" framing in OD-13, so the owner decides. |

Recommendation: B, because the book's rights (RSK-002) and the doctor's review (RSK-009) are the two least controllable items, and a coach that already works should not wait on them. Next step: Mayilz to say yes or no; if yes, add a `DEC-` row and a change-log row in `REQUIREMENTS.md`.

## Phases

### P1: Knowledge intelligence (slice 9)

| Field | Content |
| --- | --- |
| Phase and goal | A chat reply that states the book's recommendation is labelled and points to a chapter and an approved item; the offline build produces a reviewed pack |
| User and outcome measure | Pilot user: advice traceable to a source. Measured by the slice demo and SAF-16 test |
| Scope in | FR-24, FR-25, FR-26, FR-27 (slice 9 part), FR-28, SAF-16, SAF-17. Remaining build: A6 `kb activities`, the manual spreadsheet round trip (ACT-013), the first real pack and its review, then phase C (online loader and retrieval, spec still to write) |
| Scope out | FR-29 to FR-34 (slice 10), the author dashboard, booking and payment, other sources |
| Entry condition | A5b merged (done, #81). Private builder testing only until OD-17 (book text reaches nobody else) |
| Exit gate | CI green; reply labelled as the book's recommendation with chapter and item in a CLI demo; SAF-16 output-rule test; `kb eval extract` has no out-of-scope survivors; loader refuses a pack that is not fully approved (RSK-009). Human gate 6 stays open until OD-17 and the reviewers (outside this phase) |
| Dependencies | Internal: judge gate fix (RSK-007), since phase C adds an output rule. External: DEP-001 (rights), DEP-003 (medical reviewer). Fallback: openly licensed public health guidance through the same pipeline (OD-17) |
| Risks | RSK-002, RSK-008, RSK-009 |
| Estimate and window | TBC (`estimate`) |

### P2: Pilot host and first channel (slice 7)

| Field | Content |
| --- | --- |
| Phase and goal | A real invited user on a real Android phone gets nudges and chat from the production host in Mumbai |
| User and outcome measure | Pilot user and the partner. Measured by an invite code exchanged on a device, a push delivered, and the cost per active user tracked (NFR-08) |
| Scope in | FR-20; API-08 (end-user token part: invite code, device-bound access and refresh tokens; the server refuses to start with the dev header, OD-9); PRV-06, PRV-09, PRV-10, PRV-11, PRV-12; NFR-02 (fallback provider and per-tenant cost caps, still open); NFR-08, NFR-09, NFR-11; PRV-07 verified on the host |
| Scope out | Tenant API keys, per-tenant config (slice 8), webhooks API-07, SDK widget API-09 |
| Entry condition | ACT-004 host test run first, as the first task of the phase |
| Exit gate | Host test passes (erase role, pgvector, 45 s turn, smoke) or AWS Mumbai fallback runs the same checks; crisis red-team, erase gate and never-remember re-run against the deployed build; kill switch demo (NFR-09); breach runbook exists (PRV-11); DPIA and legal review of the notice done (PRV-12, REV-20, REV-22) |
| Dependencies | DEP-004 (partner, invite codes), DEP-005 (legal), DEP-007 (Anthropic retention). Fallbacks: AWS Mumbai (RSK-003); for DEP-007 keep the consent wording unfinished and block the release |
| Risks | RSK-003, RSK-005, RSK-006 |
| Estimate and window | TBC |

### P3: Structured practice (slice 10)

| Field | Content |
| --- | --- |
| Phase and goal | A user is screened, gets a reviewed habit from the activity library, reports weekly, gets a smaller habit after a miss, and sees a weekly summary |
| User and outcome measure | Pilot user: goal progress, not engagement. Measured by the baseline and weekly self-report rows (FR-31) and the slice demo |
| Scope in | FR-27 (slice 10 part), FR-29, FR-30, FR-31, FR-32, FR-33, FR-34, SAF-15, PRV-13 |
| Scope out | Calorie or weight numbers, fasting, supplements, medication, test interpretation (SAF-17); the learner (FR-21) |
| Entry condition | P1 exit gate met (an approved pack to derive activities from); P2 done or running in parallel by the tester (owner's call) |
| Exit gate | Screening answers never reach memory or the LLM and are covered by erase, export and never-remember (PRV-13, with new never-remember cases); planner rejects a contraindicated activity (SAF-15 test); weekly summary passes output validation with template fallback (FR-33); demo: screening, baseline, smaller habit after a miss, weekly summary |
| Dependencies | DEP-003 (medical reviewer for activities, REV-47, REV-48), DEP-002 (clinician for every stress activity), DEP-006 (nutritionist; nutrition domain only). Fallback: ship without the nutrition domain; stress activities held until the clinician has reviewed |
| Risks | RSK-001, RSK-008, RSK-010 |
| Estimate and window | TBC |

### P4: Gate review and launch

| Field | Content |
| --- | --- |
| Phase and goal | All release gates have evidence and 10 to 20 partner users start |
| User and outcome measure | Partner and users. Measured by users onboarded, crisis referrals logged (SAF-11) and goal progress |
| Scope in | Release gates 1 to 6 checked in one review; REVIEWS.md: no `clinician` or `legal` row other than `approved`; judge gate passing (RSK-007; not one of the three never-relax checks); invite codes sent through the partner (DEP-004); rollback plan; first-week monitoring |
| Entry condition | P1 to P3 exit gates met (or, under option B, the release 1 gates) |
| Exit gate | A one-page gate review signed off by the owner, with run IDs for the weekly crisis, never-remember and judge evals on the release build, the erase gate result, and the list of approved review rows |
| Dependencies | DEP-001 to DEP-006, all `received` |
| Risks | RSK-001, RSK-002, RSK-007 |
| Estimate and window | TBC |

## Pilot requirements with no phase

These are `Pilot` priority and not `Done` but belong to no slice, so nobody has scheduled them. Owner to decide where each goes; I have not placed them.

| ID | Gap | Suggested home |
| --- | --- | --- |
| FR-19 | The user model beyond plan confirmation and memory facts (identity, baseline, roadblocks, capability) is open | Partly met by FR-31 baseline in P3; confirm that closes it |
| SAF-13 | Anti-dependence: usage rising while real goals stall is a warning sign | P3, using the weekly self-report data (ASSUMED) |
| PRV-07 | No message text in logs; marked Proposed although a dev exception is built | Verify and close in P2 |

## What is not being done

Slice 8 (tenant keys, webhooks, widget), the bandit and learner (FR-12, FR-21), weekly reflection (FR-22), warehouse and calendar (FR-23), experiment holdout (NFR-10), Hindi or Hinglish (OD-14), minors, iOS (OD-1), and the Phase 1 items raised in the Business Analysis folder (author dashboard, booking, payment: RSK-010, DEP-008). Those are not in `REQUIREMENTS.md` scope for the pilot.

## Plan checks (this draft)

| # | Check | Result |
| --- | --- | --- |
| 1 | Load at or below capacity | Not run: no estimates yet |
| 2 | Critical path named | Draft: P1 build, then P2, then P3, then P4; the external reviews (DEP-001 to DEP-006) run alongside and decide the date. Confirm after `estimate` |
| 3 | Tasks have owner, estimate range, dependency, done test | Not run: no WBS yet |
| 4 | Buffer visible, method stated | Not run: method stated in `INPUTS.md` only |
| 5 | Gates sit in the phase that needs them | Pass |
| 6 | External dependency has owner, date, fallback | Fail: owners and fallbacks given, dates TBC |
| 7 | Test work follows dev work | Not run: no WBS yet |
| 8 | Forecast confidence and announce date | Fail: none yet |
| 9 | Scope IDs exist in `REQUIREMENTS.md` | Pass (every ID above was read from it) |
| 10 | Unknowns marked | Pass |

## Next steps

| Step | Owner | When |
| --- | --- | --- |
| Answer the four questions in `INPUTS.md` | Mayilz | Before `estimate` |
| Send the unsent outreach drafts (ACT-001, 002, 003, 005, 007); they cost no developer time and have the longest lead | Mayilz | This week (recommendation) |
| Run `/pmo-plan wbs`, then `estimate` and `roadmap` | Me, on approval | After the answers |

## Change history

Newest first. Earlier entries are kept.

| Version | Date | Change | Instruction (who, when) |
| --- | --- | --- | --- |
| v1 | 2026-12-02 | First version: four phases from `REQUIREMENTS.md`, options A and B, requirements with no phase. | "/pmo-plan based on the requirements.md file in living document" (Mayilz, 2026-12-02) |
