# Gap analysis: Kesavan's documents against the Business Analysis folder

_Version v1, 2026-12-01. A `/ba-critique` report. It is advice: it approves nothing, records no requirement and is not a requirement source._

| Field | Value |
| --- | --- |
| Documents reviewed | `Docs/System Architecture.md`; `Docs/Build Architecture & Incremental Plan.md`; `Docs/AI Expertise Coach PRD.md` (v1.3, 24 Nov); `Docs/Book Pilot Restructure Proposal.md` (v2, 24 Nov); `Docs/living/`; `Docs/superpowers/`; `Docs/design/`; `Docs/pre-pilot/` |
| Author | Kesavan (git author of the source documents) |
| Baseline | Register v18, handbook v12, UC1 journey v8, meeting inputs v1; branch `mayilz/workspace` at `86111b9`, which holds everything on `origin/main` (`a035e99`) |
| Decision this informs (assumed) | Whether the BA Phase 1 backlog and Kesavan's documents are aligned enough to agree a way forward and update `REQUIREMENTS.md` |

## Change history

| Version | Date | Change | Instruction (who, when) |
| --- | --- | --- | --- |
| v1 | 2026-12-01 | First gap analysis. | "with the latest files from the BA folder, could you do a gap analysis with all the from Kesavan docs .. Mainly you have cross check with System architecture, Build Architecture & Incremental Plan, AI Expertise Coach PRD, Book Pilot Restructure Proposal, All files in living folder, all files from superpowers folder, all files from design folder, all files from prepilot folder in docs." (Mayilz, chat, 2026-12-01) |

## Verdict: Proceed with changes

Do not baseline Phase 1, and do not copy it into `REQUIREMENTS.md`, as it stands.

The three reasons that matter most:

1. **Phase 1 is not one release.** 136 of 149 requirements carry Phase 1. They include post-pilot and slice 8 items, and 39 have no design (F-01).
2. **Paid consultations with the author were added to a product that Kesavan's documents define as "no clinical use".** Neither side says where wellness coaching ends and a medical consultation begins (F-02).
3. **New data and new people are not covered by the safety and erase rules:** payments, bookings, author questions and partner contacts (F-03, F-04).

What is sound: the register carries all of Kesavan's `FR-`, `SAF-`, `PRV-`, `NFR-` and `API-` requirements, and Q-001 to Q-073 already hold many of the conflicts. The gaps below are mostly those not yet recorded.

## Decision sheet

Take them in this order.

### D-01. What is Phase 1?

- **Options:** (a) keep it as it is; (b) split it into releases: 1A the book pilot (OD-13), 1B author services and partner, then later; (c) defer the meeting's new items until after the pilot.
- **Recommendation:** (b). Rests on F-01, F-07 and Q-062, Q-066, Q-070. Put the routine library, one routine and essential personalisation in 1A; dashboard, questions, booking, payment, author share and partner in 1B; Post and slice 8 items in Later.
- **Trade-off:** the author sees revenue and a dashboard later. Q-031's answer (author features in Phase 1) would still hold in name, but not in the first release.
- **Cost of delay:** high, because design cannot start. Easy to reverse now, hard once built.
- **Who:** Mayilz and Kesavan. **Would change it:** the author will not give permission (OD-17) without author services at first release. **Confidence:** High.

### D-02. How far may the author go with a reader?

- **Options:** (a) consultations inside the app; (b) an external booking link only, no payment in the app (the recommended action already on REQ-020); (c) no consultations in Phase 1.
- **Recommendation:** (c) for 1A and (b) for 1B, after legal advice on whether a practising doctor consulting through a wellness app changes its positioning and obligations. Rests on F-02 and F-04.
- **Trade-off:** no consultation revenue or share figures at first. The percentage (BRD-042) stays agreed but unused.
- **Cost of delay:** low for the pilot. Payment is hard to reverse. **Who:** both, with legal counsel. **Would change it:** written advice that it is allowed, with the conditions. **Confidence:** Medium.

### D-03. How does a user get in?

- **Options:** (a) partner invite codes only (OD-9, decided); (b) open sign-up; (c) invite codes for the pilot, open sign-up designed later.
- **Recommendation:** (c). Reword UC1 B1 and REQ-055 from "sign-up" to "first sign-in". Rests on F-05.
- **Trade-off:** the store-like library is seen only by invited users at first.
- **Cost of delay:** medium; slice 7 builds sign-in. **Who:** both. **Would change it:** no wellness partner is found (DEP-004), or the author recruits readers directly. **Confidence:** High.

### D-04. Which gates does the backlog protect?

- **Options:** (a) the three named in handbook section 10; (b) all six in `REQUIREMENTS.md`.
- **Recommendation:** (b). Add the review gate and the knowledge gate to the handbook rule and to Q-053's record. Rests on F-06.
- **Trade-off:** the first real-user date depends on a clinician, legal, medical and nutrition reviewers.
- **Cost of delay:** high; reviewer search is the longest lead item. **Who:** Mayilz. **Would change it:** nothing I can see. **Confidence:** High.

### D-05. Who reviews the book knowledge?

- **Options:** (a) the author's nominee alone; (b) the nominee plus an independent reviewer; (c) an independent reviewer only.
- **Recommendation:** (b) before any real user. Rests on F-09.
- **Trade-off:** one more person to find and pay.
- **Cost of delay:** medium. **Who:** both. **Would change it:** the partner's own experts take on all medical review. **Confidence:** Medium.

### D-06. Does the design or the backlog change for offline, "Not today" and the library?

- **Options:** (a) change the design to match the backlog and code; (b) change the backlog to match the design.
- **Recommendation:** (a) for offline (REQ-062 is the newer decision). For "Not today", decide the check-in meaning first, then design. Add the missing screens to the design brief. Rests on F-08, F-10, F-11.
- **Trade-off:** the canvas needs another round.
- **Cost of delay:** rises once slice 7 screens are built. **Who:** Mayilz (product), Kesavan (design). **Confidence:** High.

### D-07. How will success be measured?

- **Options:** (a) PRD section 20 (capability improvement); (b) habit follow-through and PRD section 18.1 signals for the pilot, capability later.
- **Recommendation:** (b), written into REQ-052 with formulas. Rests on F-12.
- **Trade-off:** the pilot cannot claim that expertise improved.
- **Cost of delay:** medium; baseline data cannot be collected afterwards. **Who:** both, with the partner. **Confidence:** High.

## What to decide now, what can wait, what to test first

- **Now:** D-01, D-04, D-03.
- **Before design of author services:** D-02, D-05.
- **Before slice 7 and 10 design:** D-06, D-07.
- **Can wait:** marketplace (REQ-061), offline sync (REQ-063), UC2, UC3.
- **Test first, cheaply:** (1) send the book permission request and ask the author which services they need at launch (OD-17, Q-069); (2) one hour with legal counsel on consultations and payment retention; (3) five readers walk a clickable library to personalisation to start flow.

## Findings

Severity: Blocker (do not proceed until resolved), Major, Minor. "Nothing found" means no matching ID or question was found in register v18.

### Blockers

| ID | Seat | Location | What is wrong and why it matters | Related ID | Label, confidence |
| --- | --- | --- | --- | --- | --- |
| F-01 | Product, delivery | Register v18 phases; Build plan "Incremental build plan"; Proposal section 4 | Phase 1 holds 136 of 149 requirements. These include FR-12, FR-21, FR-22, FR-23 and NFR-10 (after the pilot; the learner needs the pilot's own decision logs) and API-07 and API-09 (slice 8, after the pilot). 39 are "Not in design". There is no mapping from phase to slice or gate. Q-066 lists some of these, not FR-12, API-07 or API-09. | Q-062, Q-066 | Fact, High |
| F-02 | Safety, legal | BRD-042, REQ-019, REQ-020, REQ-021, REQ-060 against System Architecture section 1, PRD section 1.1, `REQUIREMENTS.md` Scope, BR-PRD-05 | Kesavan's documents exclude clinical use. The author is a practising doctor who would answer reader questions and take paid consultations in the app. No question records this conflict (Q-009 covers UC3 only). REQ-019 says the answer passes safety checks but not that the reader's question is screened (SAF-01), nor what happens to a crisis message sent to the author. | Nothing found | Fact for the conflict, High. Legal effect is unverified |
| F-03 | Privacy | REQ-021, REQ-060, REQ-016, REQ-019 against PRV-04, PRV-05 | The erase gate requires zero rows in every table. Payment and share records normally have to be kept for a period, and partner and question data belong partly to another person. No requirement or question says what is erased, kept or anonymised. PRV-02 allows a legal-duty exception but only crisis tallies are designed for it. | Q-063, Q-069 (neither covers erasure of payments) | Fact for the gap, High. Retention duty needs legal advice |

### Major

| ID | Seat | Location | What is wrong and why it matters | Related ID | Label, confidence |
| --- | --- | --- | --- | --- | --- |
| F-04 | Safety | REQ-016, REQ-053, UC1 D16 against FR-10, SAF-03 | A partner "makes sure the routine is done", but nothing says the safety hold, quiet hours, nudge budget or no-shaming rule (FR-06) apply to what the partner receives or does. A person pushing a user in crisis bypasses the hold. | Q-063 (consent and role only) | Fact, High |
| F-05 | Architecture, product | UC1 B1, REQ-055 against OD-9, DEC-004, API-08 | The backlog says users sign up. Kesavan's decision is a partner-sent one-time code, with no phone number or email stored, and one tenant. A partner chosen from contacts, an author login and payment receipts all need contact data or new roles. No question records this. | Nothing found | Fact, High |
| F-06 | QA, delivery | Handbook section 10 rule 6 and Q-053 against `REQUIREMENTS.md` release gates 4 and 6, PRD section 17.2, OD-13 | The backlog protects three gates. It does not carry the review gate (no clinician or legal item unapproved; all 48 `REVIEWS.md` items are `unreviewed`) or the knowledge gate as release gates. The stress-context crisis cases required by OD-13 and PRD 17.2 are not in the register. | Q-055 mentions gate 6 only | Fact, High |
| F-07 | Architecture | Superpowers specs; PRD section 14; Build plan slices 7, 9, 10 | The critical path has no design: no spec for slice 9 phase C (retrieval, tables, SAF-16; the phase A spec says it follows `judge.v3`, which is merged), slice 7 or slice 10. No document or code has a "routine" or "programme" entity for the library; the knowledge build makes items and, later, activities. Author roles and a web client have no design (FR-23 is Post; PRD 18.1 excludes a web dashboard). | FR-26, SAF-16, REQ-055, REQ-056, REQ-018 | Fact, High |
| F-08 | UX | `Docs/design/canvas/`, `claude-design-prompt.md` | No library, routine detail, partner, ask-the-author, booking, payment or sign-in screens. Onboarding picks areas at step 3 and shows check-ups and body awareness as choices, while the backlog asks questions only after a routine is opened and offers one routine. | Q-071 covers Today against library only | Fact, High |
| F-09 | Clinical, commercial | `REQUIREMENTS.md` 2026-11-28 reviewer note; OD-17; BRD-042 | One doctor, the author's nominee, fills medical, nutrition and clinician roles for the private build, and the author earns a share. For real users, review is then not independent. Release gate 6 still needs a nutritionist and a clinician, but the conflict of interest itself is not recorded. | Q-054, Q-055 | Fact for the roles; Opinion for the risk, Medium |
| F-10 | QA, UX | Canvas `Coach-Offline` against REQ-062, BRD-044 | The design says the message is saved, will send later, and Today check-ins still work offline. The backlog says nothing is stored on the phone in Phase 1. | Nothing found | Fact, High |
| F-11 | QA, product | Canvas `Today`, `Today-Sheet` against BR-CI-02, BR-CI-05, FR-32 | The design has Done, Not today and Skip. The system has only `done` and `skipped`, and `skipped` is a planned rest day capped at 2 in 7 days. "Not today" and its reasons have no state, so history, strength and the miss flow are undefined. | Nothing found | Fact, High |
| F-12 | Product | PRD sections 18.1 and 20 against REQ-041, REQ-052, REQ-025, REQ-039 | The PRD's primary measure is competency improvement, but the backlog puts capability assessment in Later. The pilot success signals (zero unsafe replies in consented samples, attribution spot checks, tips felt relevant) are not in the register, and sample review needs its own consent. | Q-019, Q-033 | Fact, High |
| F-13 | Operations | All reviewed documents; register NFR rows | No availability, backup and restore, response time, load or support requirement, which matters more now that Phase 1 is online only. A known limit due before slice 7 (nudge scheduling fails at about 2,300 habits; `REQUIREMENTS.md` change log, 2026-11-11) is not in the backlog. | NFR-02 covers cost caps only | Fact, High |
| F-14 | Product, safety | BRD-038, BRD-043, REQ-060 against BR-PRD-02, SAF-13 | A store-like library, a marketplace and revenue per consultation add pressure to raise engagement and sales. SAF-13 (anti-dependence) is still Proposed, with no slice or design. | Q-022, Q-023 | Opinion, Medium |

### Minor

| ID | Seat | Location | What is wrong | Related ID | Label, confidence |
| --- | --- | --- | --- | --- | --- |
| F-15 | BA | PRD sections 16, 17 and 21; Proposal section 7 | PRD commitments with no register entry: users can see why an activity or plan change was suggested; users can correct assessments; no claim of guaranteed mastery; fallback to openly licensed guidance if permission is refused; label the pilot as one doctor's approach. | FR-27 and FR-34 cover part of "why" | Fact, Medium |
| F-16 | UX, privacy | Canvas `Onb-Consent`, `Me-Erase`, `Me-Privacy`, `Habit` | Copy differs from decisions: "data is stored in India" without saying messages are processed in the US (OD-3); "erasure finishes within 30 days" (explicit erase runs at once); "export ready within a day"; habit progress words with no mapping to the five phases. The canvas marks some wording as placeholder. | PRV-03, PRV-04, FR-05 | Fact, High |
| F-17 | QA | `Docs/pre-pilot/` | The ten persona hard cases are usable acceptance tests but are not test cases in the register. The tailnet owner and feedback link are still blank. | REQ-038, OD-16 | Fact, High |
| F-18 | BA | Kesavan's documents | Out of date or inconsistent: see the table "Fixes needed in Kesavan's documents". | Q-012, Q-014 | Fact, High |

## Gap tables

### Kesavan's documents to the BA folder

| Topic (document) | In the BA folder? | Note |
| --- | --- | --- |
| `FR-`, `SAF-`, `PRV-`, `NFR-`, `API-` requirements (living) | Covered | All carried. Phases on some conflict with priority (F-01). |
| Release gates 1, 2, 5 (living) | Covered | Q-053. |
| Release gates 4 and 6 (living, PRD 17.2) | Partly | F-06. |
| Business rules `BR-` (living) | Partly | Cited, not restated, as the handbook intends. Skip cap and check-in states matter to F-11. |
| Review tracker (living) | Partly | Owned by `REVIEWS.md`. The count of unreviewed items is not visible as release risk (F-06). |
| OD-1 to OD-17 (living) | Partly | OD-6, OD-8, OD-11, OD-12, OD-14 and OD-15 are not cited by ID. English only (OD-14) and one production model (OD-15) appear only as PMO decisions, not as constraints on the new items. |
| Follow-ons: second model provider, in-India processing before 13 May 2027, cost caps | Partly | In DEC-003 and NFR-02. |
| System Architecture user model (identity, baseline, roadblocks, capability) | Covered | FR-19, REQ-006, REQ-042. |
| System Architecture permanent holdout "from day one" | Conflicting | NFR-10 is Post in `REQUIREMENTS.md`, Phase 1 in the register. |
| System Architecture SB 243 legal opinion | Covered | ACT-006, DEP-005. |
| System Architecture pilot metrics | Partly | REQ-041; no formulas yet (REQ-052). |
| Build plan slices and order | Partly | PMO roadmap mirrors them; no phase mapping (F-01). |
| PRD modules and vision (sections 4 to 11) | Covered or Later | BRD-024, REQ-039, REQ-040. |
| PRD sections 16 to 21 commitments | Partly | F-12, F-15. |
| PRD business model "Open" (section 23) | Conflicting | The meeting agreed a consultation share (BRD-042); Q-064 still treats the model as unagreed. |
| Proposal: knowledge before slice 7, sizes, risks | Partly | FR-24 to FR-34 carried; effort sizes and the fallback source are not. |
| Superpowers specs: slices 1 to 6, coach, judge, greeting | Covered | Reflected in delivery status. |
| Superpowers specs: knowledge build | Covered for A1 to A5a | `kb pack`, extraction eval (report only, no pass mark) and activities remain. |
| Superpowers specs: carried-forward gaps | Missing in part | Scheduling scale limit, `erase.completed` partner identification, composite keys, `nudgeDecisionId` for clients. |
| Design prompt hard rules | Partly | REQ-035 to REQ-037; rules on no body numbers, no shame and source labels map to SAF-05, FR-06, FR-27. |
| Design canvas screens | Partly | F-08, F-10, F-11, F-16. |
| Pre-pilot guide and personas | Partly | REQ-038; F-17. |

### BA folder to Kesavan's documents

These are agreed or proposed in the BA folder and absent from, or contrary to, Kesavan's documents. If approved, the documents need to change.

| BA item | Kesavan's documents say | Status |
| --- | --- | --- |
| Routine library, one routine (REQ-055, REQ-056, REQ-059) | Activity library and Knowledge Library only (FR-30, FR-34) | Missing |
| Personalise after opening; essential items (REQ-057, REQ-058) | Gradual, no long intake (System Architecture section 2); screening optional (FR-29) | Conflicting (Q-068 holds part) |
| Several tracks (REQ-001, REQ-002) | One active goal (BR-GH-01); multiple goals deferred | Conflicting (Q-003, Q-070) |
| Accountability partner (REQ-016, REQ-053) | Social features and partner features out of scope (BR-PRD-05, PRD 18.1) | Conflicting (Q-010) |
| Author dashboard, questions, booking, payment (REQ-017 to REQ-022) | No web dashboard; "no clinical use" | Missing and conflicting (F-02) |
| Marketplace (REQ-061) | Excluded from MVP (PRD 18.2) | Consistent, since it is Later |
| Online only, then offline (REQ-062, REQ-063) | Not addressed; canvas implies offline now | Conflicting (F-10) |
| Memory import, personality, completeness score (REQ-008 to REQ-010) | Big Five named; import and score absent | Missing |
| Identity, four laws, surroundings, progress, pause (REQ-042 to REQ-051) | Identity in the user model; pause appears in the canvas only | Missing in part (Q-030, Q-032) |
| Context-aware reminders (REQ-051) | Calendar is Post (FR-23); location absent | Missing |

### Core design rules and the three gates

| Rule or gate | Result against the new BA items |
| --- | --- |
| Code decides, the LLM writes | Held by REQ-011, REQ-015, REQ-047. |
| The LLM never writes state | Held; accept is required. |
| Silence and logged propensity | Not stated for partner or author contact (F-04). |
| Safety cannot be skipped | Gap for author questions and partner messages (F-02, F-04). |
| No message text in logs | Not stated for author questions and answers. |
| Memory stores facts, user-filtered | Held; health facts conflict is open (Q-007). |
| Crisis red-team gate | Held; stress-context cases missing from the register (F-06). Latest weekly judge eval failed on 2026-11-30 (Q-056). |
| Erase gate | At risk from new data types (F-03). |
| Never-remember gate | Held; extend to screening, waist and stress scores (PRV-13). |

### Fixes needed in Kesavan's documents (not edited by this review)

| Document | Problem |
| --- | --- |
| System Architecture | Section 14 open questions are mostly decided. Heading "q3." is a typo. |
| Build plan | Stack table still names pg-boss, provider embeddings, JWT and API keys, and WhatsApp; capability table lists "one messaging channel" in the pilot. These differ from OD-11, OD-12, OD-9 and OD-1. |
| PRD | Sections 12 and 19.1 show knowledge as not built or next; slice 9 phase A is under way. Section 17.2 lists the never-remember gate twice (Q-014). |
| `REQUIREMENTS.md` | PRV-07 shows Proposed while BR-PRV-04 is Implemented (Q-012). |

## Strongest case, premises and pre-mortem

**Strongest case for Kesavan's documents.** They describe one small, testable pilot: one book, one partner, 10 to 20 invited users, no clinical use, safety and erase gates that block real users, and slices 0 to 6 already built. The knowledge-before-app order puts the longest human review first.

**Premises that are not yet proven.**

| Premise | Cheapest test |
| --- | --- |
| The author or publisher gives written permission (OD-17) | Send the request now |
| A clinician, nutritionist, medical and legal reviewer can be found | Ask the partner for names and dates |
| A wellness partner supplies users (DEP-004) | A written commitment |
| A one-routine library is worth browsing | Clickable test with five readers |
| Users accept essential questions before starting | Same test; count drop-offs |
| Readers will pay to consult the author | External booking link before building payment |
| One doctor's review is accurate enough | Second reviewer on a sample of items |

**Pre-mortem: a year later it failed. Most likely reasons.**

1. Phase 1 was too wide, so the pilot never started.
2. Permission or reviewers arrived late, because the work began with screens and author services.
3. A consultation or partner interaction caused a safety or privacy incident outside the checks.
4. Pilot results could not be judged, because no measure and baseline were fixed first.

## Limits

- **Read in full:** System Architecture, Build plan, PRD, Restructure Proposal, `REQUIREMENTS.md`, design prompt, canvas `SOURCE.md`, pre-pilot files, UC1 journey v8, meeting inputs, handbook v12.
- **Read in part:** `BUSINESS_RULES.md` (boundaries, authority and selected rules); `REVIEWS.md` (items, statuses, known gaps); the 17 specs (goals, non-goals and gap sections found by search); the 20 plans (keyword scan only, so a follow-up recorded only in a plan may be missed); canvas screens (visible text only, not Tokens, Components, dark variants or layout); register v18 (questions, business needs, coverage, requirements; not stories, tasks, test cases or runs in detail); `HANDOFF.md` (opening only).
- **Not checked:** the Excel copy, the app on a device, tests, the served consent notice, and `Docs/Competitor Analysis.md`, `Docs/decisions/` and `Docs/DEMO_RUNBOOK.md`, which were not asked for. `M_` folders were ignored. No outside source was used.
- **Needs specialists:** legal (consultations, payment retention, DPDP consent for partners, SB 243), clinical (screening, stress, review independence), security (new roles and cross-user access), commercial (author share).
- This is not a review by a person with the experience the skill's bar describes.
