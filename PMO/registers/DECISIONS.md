# Decision log

Project and delivery decisions. The authoritative text of a product decision lives where it changes something: `Docs/living/REQUIREMENTS.md`, `Docs/living/BUSINESS_RULES.md`, `README.md` open decisions, or `Docs/decisions/`. This log records who decided what, when, why, and where it is enforced. Never renumber.

Status: `proposed`, `accepted`, `superseded`, `reversed`.

| ID | Date | Decision | Why | Decided by | Status | Linked doc or OD | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DEC-001 | 2026-11-24 | Run PMO as Markdown in `PMO/`; the LLM drafts, the owner approves register changes. | Keep project management in the repo with the code, auditable in git. | Me | accepted | `Docs/PMO/README.md` | PMO setup |
| DEC-002 | 2026-11-24 | Pilot host is Fly.io Mumbai (api, worker) with Supabase Mumbai (Postgres, pgvector); AWS Mumbai is the fallback. Subject to the half-day host test. | India data residency (DPDP). | Me | accepted | OD-2 | `README.md` open decisions |
| DEC-003 | 2026-11-24 | LLM requests go to the Anthropic API with `inference_geo` `us`; the consent notice says so. Stored data stays in Mumbai. Revisit when Haiku 5.5 has an India profile, or before 13 May 2027. | Processing location trade-off. | Me | accepted | OD-3 | `README.md` open decisions |
| DEC-004 | 2026-11-24 | Pilot users sign in with a partner-sent one-time invite code exchanged for device-bound tokens. Tenant API keys stay in slice 8. | Simple onboarding through one partner. | Me | accepted | OD-9 | `README.md` open decisions |
| DEC-005 | 2026-11-24 | The pilot is the book pilot: 10 to 20 working adults through one wellness partner; domains follow *The 100 Year Blueprint*. Slices 9 and 10 added; order 9, host test, 7, 10, gate review, pilot; slice 8 after. | Book pilot restructure. | Me | accepted | OD-13 (revised) | `Docs/Book Pilot Restructure Proposal.md` |
| DEC-006 | 2026-11-24 | The pilot is English only; the untested Hinglish crisis gap is an accepted risk. | Recruit users comfortable in English; wording is English only. | Me | accepted | OD-14, REV-21 | `README.md` open decisions |
| DEC-007 | 2026-11-24 | Offline knowledge extraction may use a stronger model than Haiku; every real-user call stays on `claude-haiku-5-5`. | Extraction touches no user data. | Me | accepted | OD-15 note | `README.md` open decisions |
| DEC-008 | 2026-11-18 | A dev pre-pilot (5 named developers, Android, chat only, synthetic personas, dev tenant over Tailscale, about two weeks) comes before the pilot. | De-risk before real users. | Me | accepted | OD-16 | `README.md` open decisions |
| DEC-009 | 2026-11-18 | `claude-haiku-5-5` is the only Anthropic model used in production; others only in dev experiments on synthetic data. | One model for every real-user call. | TBC | accepted | OD-15 | `README.md` open decisions |
| DEC-010 | TBC | The slice 7 channel is a React Native app built with Expo, Android first, then iOS. | TBC | TBC | accepted | OD-1 | `README.md` open decisions |
| DEC-011 | 2026-11-18 | Real-model evals run weekly and on safety changes; nightly again shortly before real users start. | TBC | TBC | accepted | `.github/workflows/nightly-evals.yml` | Pull request 38 |
| DEC-012 | 2026-11-25 | `Docs/living/REQUIREMENTS.md` stays the build authority; `Docs/Business Analysis/` is the product backlog and discovery record. | Edit requirements only after approval and an instruction. | Mayilz | accepted | `Docs/Business Analysis/README.md` | Business Analysis register Q-001 |
| DEC-013 | 2026-11-26 | No accountability partner in UC1; it is mainly for UC3. | Not required for the UC1 journey. Superseded by DEC-016. | Mayilz | superseded | UC1 journey in `Docs/Business Analysis/` | Business Analysis register Q-024 |
| DEC-014 | 2026-12-01 | Phase 1 shape from the 2026-11-30 team meeting: a routine library is the landing screen; one routine from the book, holding several habits (at most 3 active); the user can browse but cannot start until the essentials are done; the author's share comes from consultations only and the routine is free; offline storage and sync is Phase 2. | Team meeting inputs and Mayilz's answers. REQUIREMENTS.md not changed. | Mayilz | accepted | BA REQ-056 to REQ-063 | BA register Q-067; `Docs/Business Analysis/Team meeting inputs 2026-11-30_v1_2026-12-01.md` |
| DEC-015 | 2026-11-29 | The safety gates (crisis routing, erase, never-remember) cannot move to a later phase; they stay in the first phase that reaches real users. | Release gates are not negotiable. | Mayilz | accepted | Pilot gate checklist | BA register Q-053 |
| DEC-016 | 2026-12-01 | The accountability partner applies to all use cases including UC1. | Mayilz's reviewer wording for BRD-006. Replaces DEC-013. | Mayilz | accepted | BA BRD-006, REQ-016, REQ-053 | BA register Q-057 |
| DEC-017 | 2026-11-28 | For the private build, the author's nominee, a doctor, fills the medical, nutritionist and clinician review roles. Release gate 6, OD-4 and OD-13 still need the partner's nutritionist and a mental-health clinician before real users. | Lets the knowledge review loop run before partners are in place. | Kesav (STK-08) | accepted | FR-25, BR-KNW-15; see RSK-008 | `HANDOFF.md` key decisions; REQUIREMENTS.md change log 2026-11-28 |
| DEC-018 | 2026-11-26 | One track at a time: finish the pre-pilot steps first and park the slice 9 knowledge build. | Focus. | Kesav (STK-08) | superseded | `HANDOFF.md` 2026-11-26 | Commit b9532ba. Status `proposed`: the knowledge build has since merged A2 to A5b and the current HANDOFF does not repeat the rule; Mayilz to confirm. Superseded by DEC-019 (2026-12-05). |
| DEC-019 | 2026-12-05 | Order after slice 9 phase A: outside requests first, then phase C (book in chat), then the pre-pilot stage 2 run. | Outside requests take longest. | Kesav (STK-08) | accepted | DEC-005, ACT-008 | `HANDOFF.md` key decisions. Replaces DEC-018. |
| DEC-020 | 2026-12-05 | Only real knowledge packs get a `REVIEWS.md` row; synthetic packs never do. | TBC | Kesav (STK-08) | accepted | `Docs/living/REVIEWS.md` | `HANDOFF.md` key decisions |
| DEC-021 | 2026-12-04 | Habit activities (slice 9 A6): at most 2 drafts per approved item; only the medical role picks items; none for preventive health; the pack holds every approved activity and the app's final set is picked in slice 10. | TBC | TBC | accepted | FR-30, BR-KNW-18, BR-KNW-19 | `Docs/superpowers/specs/2026-12-04-kb-activities-a6-design.md`; `HANDOFF.md` |
| DEC-022 | 2026-12-02 | The Pilot is the next release, as one release with the whole scope: the book pilot items in `REQUIREMENTS.md`, the UC1 journey and the items marked Phase 1 in the RTM. MVP (UC2) is later. | Agreed by Mayilz after talking with Kesavan. | Mayilz | accepted | `Docs/PMO/plans/BUILD_PLAN.md` | `Docs/PMO/plans/INPUTS.md`; `Docs/PMO/meetings/2026/12/2026-12-03-daily-scrum.md` |

## Next ID: DEC-023

## Change history

Newest first. Earlier entries are kept.

| Version | Date | Change | Instruction (who, when) |
| --- | --- | --- | --- |
| v3 | 2026-12-07 | Added DEC-019 to DEC-022; DEC-018 superseded by DEC-019. | "Apply all" (Mayilz, 2026-12-07) |
| v2 | 2026-12-02 | Added DEC-014 to DEC-018; DEC-013 superseded by DEC-016. | "Apply all" (Mayilz, 2026-12-02) |
| v1 | 2026-11-26 | Added DEC-009 to DEC-013. | "So gohead and update the relavent files in the PMO folder" (Mayilz, 2026-11-26) |
