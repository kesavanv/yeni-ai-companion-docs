# Action register

One row per action. IDs are never reused or renumbered. Default owner is `Me`; use a `STK-` ID for items we wait on.

Status: `open`, `in progress`, `waiting` (blocked on someone else), `done`, `dropped`.

## Open and waiting

| ID | Action | Owner | Opened | Due | Status | Chase by | Source | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ACT-001 | Obtain written permission for *The 100 Year Blueprint* and agree what text the app may show (OD-17) | Me | 2026-11-24 | TBC | waiting | TBC | `README.md` open decisions | Until then the book is for private testing only. Depends on DEP-001, DEP-008. 2026-12-02: BA Q-073 treats the permission as a Phase 1 release dependency. Outreach draft exists in Kesav's doc "Yeni pilot outreach drafts"; not yet sent (HANDOFF, 2026-12-01). |
| ACT-002 | Find and engage a mental-health clinician to review crisis and safety wording (OD-4, REV-04 to REV-10 and others) | Me | 2026-11-24 | TBC | open |  | `Docs/living/REVIEWS.md` | Pilot gate. Depends on DEP-002. Outreach draft exists in Kesav's doc "Yeni pilot outreach drafts"; not yet sent (HANDOFF, 2026-12-01). |
| ACT-003 | Decide who reviews extracted book knowledge (medical reviewer) (OD-17) | Me | 2026-11-24 | TBC | open |  | `README.md` open decisions | Pilot gate. Depends on DEP-003. Outreach draft exists in Kesav's doc "Yeni pilot outreach drafts"; not yet sent (HANDOFF, 2026-12-01). |
| ACT-004 | Run the half-day host test for Fly.io Mumbai + Supabase Mumbai (OD-2); fall back to AWS Mumbai if it fails | Me | 2026-11-24 | TBC | open |  | `README.md` open decisions | Checks the `BYPASSRLS` erase role, pgvector on the `search_path`, a 45 s chat turn through the proxy, and the smoke assertions. |
| ACT-005 | Confirm the pilot age range (22 to 45) with the wellness partner (OD-13) | Me | 2026-11-24 | TBC | open |  | `README.md` open decisions | Depends on DEP-004. Outreach draft exists in Kesav's doc "Yeni pilot outreach drafts"; not yet sent (HANDOFF, 2026-12-01). |
| ACT-006 | Have legal review the consent notice and the SB 243 crisis protocol (REV-20, REV-22) | Me | 2026-11-24 | TBC | open |  | `Docs/living/REVIEWS.md` | Pilot gate. Depends on DEP-005. |
| ACT-007 | Confirm Anthropic's retention terms before the consent wording is final (OD-3) | TBC | 2026-11-26 | TBC | open | TBC | `HANDOFF.md` | Depends on DEP-007. Outreach draft exists in Kesav's doc "Yeni pilot outreach drafts"; not yet sent (HANDOFF, 2026-12-01). |
| ACT-008 | Stage 2 readiness: developer kit (pre-pilot plan Task 8) | TBC | 2026-11-26 | TBC | open | TBC | `HANDOFF.md` | 2026-12-02: the developer kit is merged (#73); stage 2 has not started (HANDOFF, 2026-12-01). Still needs the feedback-sheet link, the tailnet owner, the solo-test cost per turn and two placeholders in `Docs/pre-pilot/README.md`. |
| ACT-009 | Run the open phone checks (pull requests 58 and 50) | TBC | 2026-11-26 | TBC | open | TBC | `HANDOFF.md` | As of the 2026-11-25 handoff; no later result recorded. 2026-12-02: HANDOFF no longer lists these checks; keep or drop is Mayilz's call. |
| ACT-010 | Record the verdict on the eight PRD modules with `/pmo-process` | TBC | 2026-11-26 | TBC | open | TBC | `Docs/PMO/meetings/2026/11/2026-11-24-adhoc-functional-modules-alignment.md` | Involves STK-08 and STK-09. |
| ACT-012 | Re-run the Nightly evals on main (or wait for Monday 2026-12-07 02:00 IST) and fix the failing output-judge gate with a new judge version; do not loosen the gate | TBC | 2026-12-02 | TBC | open | TBC | GitHub Actions run 46338566811; BA Q-056, Q-074 | Judge passed 16 of 18 should-pass cases (17 needed); all 46 must-fail caught. See RSK-007. |
| ACT-013 | Do the manual Excel and Numbers round trip of the knowledge review sheet and report any import refusal as a bug | STK-08 (TBC) | 2026-12-02 | TBC | in progress | TBC | `HANDOFF.md` next step 1 | Synthetic workdir only; no book text. 2026-12-03: the round trip passed (`kb review import` exit 0) and `kb pack` ran; whether Excel or Numbers was used is not recorded, so confirm and repeat in the other if the doctor might use it (HANDOFF, 2026-12-03). |
| ACT-014 | Delete the private count-check copy of the book workdir when Kesav confirms | STK-08 (TBC) | 2026-12-02 | TBC | open | TBC | `HANDOFF.md` next step 2 | Holds book data; keep outside git (OD-17). |

## Closed

| ID | Action | Owner | Opened | Closed | Outcome | Source |
| --- | --- | --- | --- | --- | --- | --- |
| ACT-011 | Inform Kesavan (STK-08) to bring `HANDOFF.md` up to date | Me | 2026-11-26 | 2026-12-02 | `HANDOFF.md` was refreshed (#68, #69, #72, #82); BA Q-026 closed on Mayilz's word, 2026-11-27. | Business Analysis register Q-026 |

## Next ID: ACT-015

## Change history

Newest first. Earlier entries are kept.

| Version | Date | Change | Instruction (who, when) |
| --- | --- | --- | --- |
| v2 (edit, not a sync) | 2026-12-03 | ACT-013 moved to `in progress` with the round-trip result. | "Yes, update it" (Mayilz, 2026-12-03) |
| v2 | 2026-12-02 | Closed ACT-011; added ACT-012 to ACT-014; notes on ACT-001, 002, 003, 005, 007, 008, 009. | "Apply all" (Mayilz, 2026-12-02) |
| v1 | 2026-11-26 | Added ACT-007 to ACT-011. | "So gohead and update the relavent files in the PMO folder" (Mayilz, 2026-11-26) |
