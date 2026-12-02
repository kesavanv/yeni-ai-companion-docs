# What is different between Kesavan's documents and the Business Analysis folder

_Version v2, 2026-12-01. This is a discussion paper to take to Kesavan. It is advice only. It does not approve anything and it does not change any requirement._

## Change history

| Version | Date | What changed | Instruction (who, when) |
| --- | --- | --- | --- |
| v2 | 2026-12-01 | Rewritten in plain language and organised file by file, with the actual statement from each side. One new difference found about the consent screens (number 6.6). The findings of version 1 are all still open. | "I tried to read your report on gap analysis its a bit complex for me to understand .. I was assuming like each of kesvan files that I have mentioned what is different to the information in BA folder files .." (Mayilz, chat, 2026-12-01) |
| v1 | 2026-12-01 | First gap analysis. Kept unchanged: [version 1](Review_Kesavan_documents_gap_analysis_v1_2026-12-01.md). | "could you do a gap analysis with all the from Kesavan docs" (Mayilz, chat, 2026-12-01) |

## How to read this paper

Each part below covers one of Kesavan's documents or folders. Inside each part, every difference is written the same way:

- **Kesavan's document says:** the statement from that document. Words inside quotation marks are copied exactly.
- **Our BA folder says:** the matching statement from our files.
- **What this means:** why the two do not fit together.
- **To agree with Kesavan:** the question to ask, and what I suggest.

Each difference has one of three labels:

| Label | Meaning |
| --- | --- |
| **Opposite** | The two sides say things that cannot both be true. One of them has to change. |
| **Missing in Kesavan's document** | We have recorded something that the document does not talk about at all. |
| **Missing in our BA folder** | The document promises something that we have not recorded. |

"Our BA folder" means the requirements register (version 18), the book routine journey called UC1 (version 8) and the notes of the 30 November team meeting. IDs such as REQ-055 are only there so that you can find the line in the register. You do not need them to understand the point.

## The short answer

**The documents are not completely different.** All of Kesavan's own requirements are already copied into our register. The habit coach, safety, privacy, memory and nudges match.

**The differences are almost all about the new things we added**, mainly from your use case discussion and the 30 November meeting: the routine library, the book author's services, the accountability partner, several habit tracks, and working without internet.

| Topic | Kesavan's documents | Our BA folder |
| --- | --- | --- |
| First screen after joining | Today's habits | A library of routines, like an app store |
| Questions about the user | Learned slowly, health questions can be skipped | Some questions must be answered before starting |
| Number of goals | One active goal | Several tracks |
| Book author | Gives permission and may review the content | Business partner with a dashboard, questions, paid consultations and a share of the fee |
| Medical side | No clinical use | The author, who is a doctor, takes consultations |
| Accountability partner | Social and partner features are left out | Needed in the first phase |
| How a user joins | A one-time invite code from a wellness partner | The user signs up |
| First release | A small test with 10 to 20 people on one book | 136 of 149 requirements are marked Phase 1 |

## Part 1. System Architecture

File: `Docs/System Architecture.md`

**1.1 Social features and clinical use — Opposite**

- **Kesavan's document says:** "Out of scope for the MVP: wearables, voice, social features and any clinical use."
- **Our BA folder says:** an accountability partner, chosen from the user's contacts, is part of the first phase (REQ-016, REQ-053). The author, a practising doctor, answers questions and takes paid consultations (REQ-019, REQ-020).
- **What this means:** the partner is a social feature. A doctor's consultation may count as clinical use. Both are ruled out by this document.
- **To agree with Kesavan:** do we change this rule, or move these items to a later release? I suggest a later release, and legal advice before any consultation.

**1.2 How the app learns about the user — Opposite**

- **Kesavan's document says:** information "is collected gradually during normal conversation, not through a long intake form."
- **Our BA folder says:** questions start when the user opens a routine, and a minimum set must be completed before the routine can start (REQ-057, REQ-058).
- **What this means:** we are adding a required form that the design tried to avoid.
- **To agree with Kesavan:** which few questions are truly required? I suggest keeping the list very short. This is already open question Q-068.

**1.3 More than one goal at a time — Opposite**

- **Kesavan's document says:** "multiple simultaneous goals" are put off to later.
- **Our BA folder says:** a user keeps several habits or routines as separate tracks, in Phase 1 (REQ-001).
- **To agree with Kesavan:** I suggest several tracks move to Phase 2, because Phase 1 has only one routine anyway (Q-070).

**1.4 Things we have that this document does not mention — Missing in Kesavan's document**

The routine library, the author dashboard, booking, payment, the marketplace of routines and offline use are not in this document.

**1.5 Old text in this document**

Its list of open questions (section 14) is mostly decided now. One heading reads "q3." by mistake.

## Part 2. Build Architecture and Incremental Plan

File: `Docs/Build Architecture & Incremental Plan.md`

**2.1 No build step for our new items — Missing in Kesavan's document**

- **Kesavan's document says:** the product is built in 11 numbered steps, called slices (0 to 10).
- **Our BA folder says:** the routine library, essential questions, partner, author dashboard, questions, booking and payment are in Phase 1.
- **What this means:** none of these appears in any of the 11 steps. Nobody has planned when they are built.
- **To agree with Kesavan:** which step does each new item belong to, or do we need new steps?

**2.2 Our "Phase 1" includes work planned for much later — Opposite**

- **Kesavan's document says:** the learning engine and weekly review come "after the pilot". The tools for partner companies are slice 8, also after the pilot.
- **Our BA folder says:** these are marked Phase 1 (for example FR-12, FR-21, FR-22, API-07, API-09).
- **What this means:** the learning engine needs data from the pilot, so it cannot be part of the pilot. The Phase 1 label was copied down from broader business needs.
- **To agree:** I suggest we correct this on our side: mark these as Later.

**2.3 Old text in this document**

The technology table still names tools that were later replaced, for example a different job queue, a bought-in service for text matching, and WhatsApp as a channel. The decisions made afterwards say otherwise. Kesavan should update the table so that new readers are not misled.

## Part 3. AI Expertise Coach PRD (product requirements document)

File: `Docs/AI Expertise Coach PRD.md`

**3.1 What the first test includes — Opposite**

- **Kesavan's document says:** the book pilot leaves out "multiple sources, user uploads, full roadmap and milestones, web dashboard, health-app data and wearables, partner and organization features, languages other than English."
- **Our BA folder says:** the author sees a dashboard of reader progress (REQ-018) and the accountability partner is included (REQ-016), both in Phase 1.
- **What this means:** two items we marked Phase 1 are named as left out.
- **To agree with Kesavan:** is our "Phase 1" the same thing as his "book pilot"? This is open question Q-062 and it is the most important one to settle.

**3.2 No clinical use — Opposite**

- **Kesavan's document says:** "wellness coaching, not treatment. No clinical use."
- **Our BA folder says:** the author takes paid consultations and gets a share of the fee (REQ-020, REQ-021, REQ-060).
- **What this means:** nobody has written down where wellness advice ends and a doctor's consultation starts. We also have not recorded this as an open question.
- **To agree:** I suggest no consultations in the first release, and legal advice before adding them.

**3.3 How success is measured — Opposite**

- **Kesavan's document says:** the main measure is the share of users who show measurable improvement in at least one skill area.
- **Our BA folder says:** measuring skill improvement is marked Later (REQ-025, REQ-039).
- **What this means:** the main measure cannot be reported in the first release.
- **To agree:** use habit follow-through for the pilot and add skill measurement later. The starting measurements must be decided before the pilot, because they cannot be collected afterwards.

**3.4 Signs of a successful pilot — Missing in our BA folder**

The document lists signals such as: no unsafe replies reach users in a review of conversation samples (with the user's consent), spot checks that tips are correctly credited to the book, and users saying the tips are relevant. We have not recorded these.

**3.5 Promises to the user — Missing in our BA folder**

- Users can see why an activity was suggested and why the plan changed.
- Users can correct the app's assessment of them.
- The app never promises guaranteed expertise.
- If the book permission is refused, public health guidance is used instead.
- The pilot is clearly labelled as one doctor's approach.

I suggest we add these to our register.

**3.6 How the business earns money — Opposite**

- **Kesavan's document says:** the business model is "Open", meaning not yet decided.
- **Our BA folder says:** the meeting agreed that the author gets a percentage of consultations (REQ-060).
- **To agree:** Kesavan should confirm this and the document should record it.

**3.7 Old text**

Some status lines still say the book processing is "Not built" although part of it now is. One release check is listed twice.

## Part 4. Book Pilot Restructure Proposal

File: `Docs/Book Pilot Restructure Proposal.md`

**4.1 What the book becomes — Missing in Kesavan's document**

- **Kesavan's document says:** the book is turned into knowledge items, and then into 20 to 40 small habits called an activity library.
- **Our BA folder says:** the library shows one "routine", which is a programme of several habits (REQ-055, REQ-056).
- **What this means:** the idea of a "routine" that groups habits does not exist in the proposal or in the code.
- **To agree with Kesavan:** how are habits grouped into a routine, and who approves the grouping?

**4.2 Author services — Missing in Kesavan's document**

The proposal treats the author mainly as the person who gives permission and may review the content. It says nothing about a dashboard, reader questions, consultations or revenue share.

**4.3 Who reviews the book content — a risk to discuss**

- **Kesavan's documents say:** for the private build, the author's nominee, a doctor, fills the medical, nutrition and mental-health review roles. Before real users, a nutritionist and a mental-health specialist are still required.
- **Our BA folder says:** the author earns a share of consultation fees.
- **What this means:** the reviewer chosen by the author may not be fully independent. This risk is not written down anywhere.
- **To agree:** add at least one reviewer who is not connected to the author.

**4.4 Order of work — no difference**

The order (book knowledge first, then the app, then structured practice) is reflected in our register.

## Part 5. The "living" folder

Folder: `Docs/living/`. These three files are the official, up-to-date rules.

### 5A. REQUIREMENTS.md

**5A.1 Release checks — Missing in our BA folder**

- **Kesavan's document says:** there are six checks before release. Number 4 is that every safety wording is approved by a clinician or lawyer. Number 6 is that the book permission is in writing and the content is medically approved.
- **Our BA folder says:** our rule protects only three checks from being moved to a later phase: crisis handling, complete deletion of user data, and never remembering sensitive facts.
- **What this means:** checks 4 and 6 could be overlooked in planning.
- **To agree:** protect all six. This is a change on our side.

**5A.2 How a user joins — Opposite**

- **Kesavan's document says:** the user gets a one-time invite code from the wellness partner, and "No phone number or email is stored".
- **Our BA folder says:** "Once user signup and land on the main screen" (meeting notes). The partner is chosen from the user's contacts.
- **What this means:** open sign-up, contact lists, author logins and payment receipts all need personal details that this decision avoids.
- **To agree:** invite codes for the pilot, and design open sign-up later.

**5A.3 Deleting a user's data — Missing in both**

- **Kesavan's document says:** when a user is erased, no record of them may remain in any table.
- **Our BA folder says:** we will take payments and record the author's share.
- **What this means:** payment records usually have to be kept for some years. Neither side says how that fits with complete deletion. A lawyer needs to confirm this.

**5A.4 Safety for the new people involved — Missing in both**

If a user writes something worrying in a question to the author, nothing says it will be safety-checked. If a user is in crisis, nothing says the accountability partner must stop pushing them. These rules need to be written before either feature is built.

**5A.5 One small mismatch inside the document**

The rule "no message text in logs" shows as only proposed here, while the business rules file shows it as already built (open question Q-012).

### 5B. BUSINESS_RULES.md

**5B.1 One goal only — Opposite**

- **The document says:** "A user has at most one active goal." The code enforces this today.
- **Our BA folder says:** several tracks (REQ-001).

**5B.2 Social features and clinical use — Opposite**

- **The document says:** "Out of scope for MVP: wearables, voice, social features, clinical use."
- **Our BA folder says:** accountability partner and doctor consultations (see 1.1).

**5B.3 Check-ins** are explained under the design folder, number 6.3, because the design is where the problem shows.

### 5C. REVIEWS.md

**5C.1 Nothing has been reviewed yet — Missing in our BA folder**

All 48 safety items in this file are marked "unreviewed". No real user can join until the required ones are approved. Our BA folder does not show this as a risk to the release date. Finding a clinician is likely to take the longest.

## Part 6. The design folder

Folder: `Docs/design/`. It holds the instructions given to the design tool and the screens it produced.

**6.1 Screens that do not exist — Missing in Kesavan's design**

None of these screens is in the design:

| Screen we need | Where we recorded it |
| --- | --- |
| Routine library | REQ-055 |
| Details of one routine | REQ-057 |
| Sign-in or sign-up | UC1 step B1 |
| Inviting an accountability partner, and what the partner sees | REQ-016, REQ-053 |
| Asking the author a question | REQ-019 |
| Booking and paying for a consultation | REQ-020, REQ-021 |
| Author dashboard | REQ-018 |

- **To agree with Kesavan:** add the screens needed for the first release to the design instructions and run the design again.

**6.2 The order of the first steps — Opposite**

- **The design says:** welcome, consent, "Pick what to work on" (sleep, movement and other areas), your day, health check, a few questions, then your first plan.
- **Our BA folder says:** after consent the user sees the library, opens a routine, and only then is asked questions (REQ-057).
- **What this means:** the design asks the user to choose areas. We ask the user to choose a routine.

**6.3 The "Not today" button — Opposite**

- **The design says:** each habit has "Done, Not today, Skip".
- **The system today** records only "done" or "skipped". "Skipped" means a planned rest day, and at most two are allowed in seven days.
- **What this means:** the system has nowhere to store "Not today". The app would not know whether the user missed the habit.
- **To agree:** what should "Not today" mean? Decide this before the screen is built.

**6.4 Working without internet — Opposite**

- **The design says:** "Your message is saved. It will send when you’re back online." and that check-ins still work.
- **Our BA folder says:** in Phase 1 there is no offline mode and nothing is stored on the phone (REQ-062).
- **To agree:** change the design screen, because the meeting decision is newer.

**6.5 Privacy wording — Opposite**

- **The design says:** "Your data is stored in India."
- **Kesavan's own decision says:** data is stored in India, but chat messages are processed in the United States, and the user must be told.
- The erase screen also says deletion finishes "within 30 days", while the system deletes at once when the user asks.
- **To agree:** correct the wording before any real user sees it.

**6.6 An extra consent choice — Opposite (new in this version)**

- **The design says:** there are four choices, one of which is "Pilot follow-up": "The wellness partner may invite you to a short interview."
- **Kesavan's decision says:** the four consent purposes are coaching, memory, analytics and product improvement. Interview follow-up is not one of them. Analytics and product improvement are two separate consents in the decision, but the screen has only one choice, "Help improve Yeni", for both.
- **To agree:** which list is correct? New consents may also be needed for sharing with a partner or the author.

**6.7 Pausing and adding habits — Missing in Kesavan's requirements**

The design lets a user pause coaching and says "You can add a third habit later". We recorded pausing a habit (REQ-050). Kesavan's requirements have no pause feature, so the design promises something that has no requirement on his side.

## Part 7. The superpowers folder

Folder: `Docs/superpowers/`. It holds the detailed designs ("specs", 17 files) and the step-by-step build plans (20 files).

**7.1 The detailed designs cover what is already built — mostly no difference**

| Files | Compared with our BA folder |
| --- | --- |
| Slice 1 (goals and habits) | **Opposite on one point:** it lists "Multiple active goals" as not included. |
| Slice 2 (chat) | **Opposite on one point:** it requires exactly one active goal. |
| Slice 3 (safety) | Matches. It encourages "an accountability partner" in conversation, but designs no partner feature. |
| Slices 4, 5 and 6 (consent and deletion, nudges, memory) | Match what we recorded as built. |
| Test app, coach versions, reply checker, welcome message | Match. They do not touch our new items. |
| Book knowledge designs (5 files) | Match for the part being built. The review sheet goes to "the author's nominee". |

**7.2 No design for our new items — Missing in Kesavan's documents**

I searched all 37 files. No design or plan covers the routine library, the accountability partner feature, the author dashboard, consultations, payment or offline use.

**7.3 Designs not yet written for work already planned**

There is no detailed design yet for the live use of book knowledge in chat, for putting the app in real users' hands (slice 7), or for screening and weekly summaries (slice 10).

**7.4 Known limits noted by Kesavan that we have not recorded — Missing in our BA folder**

- The reminder scheduler would fail at roughly 2,300 habits and must be fixed before real users (this note is in REQUIREMENTS.md).
- When a partner company's user is erased, there is no agreed way to tell that company which user it was.

## Part 8. The pre-pilot folder

Folder: `Docs/pre-pilot/`. It explains the small trial by five developers.

**8.1 The trial does not test our new items — expected, not a problem**

- **Kesavan's document says:** "You only chat with the coach; the app has no other screens yet." and "There are no reminders or push notifications in this build."
- **What this means:** the library, partner and author features cannot be tried in this trial. Please do not expect feedback on them.

**8.2 Test situations — Missing in our BA folder**

The five made-up users each have two difficult situations, ten in total. They are good acceptance tests and we have not recorded them as test cases.

**8.3 Blanks to fill**

The developer guide still has empty places for the test network owner and the feedback sheet link.

## What to discuss with Kesavan, in order

| No. | Question to ask | My suggestion | See |
| --- | --- | --- | --- |
| 1 | Is our Phase 1 the same as your book pilot? | No. Make the book pilot the first release, and put author services in a second release. | 3.1, 2.2 |
| 2 | Do we allow doctor consultations in a "no clinical use" product? | Not in the first release. Take legal advice first. | 1.1, 3.2 |
| 3 | How do users join, by invite code or open sign-up? | Invite code for the pilot. | 5A.2 |
| 4 | What is a "routine" and how does it relate to habits? | Agree this before any library screen is designed. | 4.1 |
| 5 | Which design screens need to be added or corrected? | Add the library and routine screens first; fix offline and privacy wording. | Part 6 |
| 6 | What does "Not today" mean? | Decide before building the screen. | 6.3 |
| 7 | Do we agree on all six release checks? | Yes. | 5A.1 |
| 8 | Who reviews the book content independently? | Add one reviewer not connected to the author. | 4.3 |
| 9 | What happens to payment records and partner data when a user is erased, and how are they safety-checked? | Write these rules before building. | 5A.3, 5A.4 |
| 10 | How will we measure pilot success? | Habit follow-through now, skill improvement later. | 3.3, 3.4 |

**Fixes we can make ourselves, without Kesavan:** correct the Phase 1 labels (2.2), add the missing promises and success signals (3.4, 3.5), protect all six release checks (5A.1) and record the trial situations as tests (8.2). Each needs your go-ahead, using `/ba-intake`.

## What I did not check

- I read the five main documents, the requirements file, the design instructions and the trial documents in full.
- I read only parts of the business rules and review files, and searched the specs and plans by topic. A difference worded in an unexpected way could have been missed.
- For the design screens I read the visible text, not the layout or colours.
- I did not run the app or any test, and did not open the Excel copy.
- The points about consultations, payment records and privacy need a lawyer. The points about health screening and content review need a clinician.
