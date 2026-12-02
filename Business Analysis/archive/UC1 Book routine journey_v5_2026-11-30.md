# UC1: Book routine journey

_Version v5, 2026-11-30._

## Change history

Newest first. Earlier entries are kept.

### Changes in v5

| Area | Change | Instruction (who, when) |
| --- | --- | --- |
| Phase A | A3, A4 and A5 move from Planned [L] to Partly built [P]: the builder-only knowledge build is merged up to review export and import (#75 to #79). No step added or removed. | "/ba-sync" (Mayilz, chat, 2026-11-30) |
| Open points | Added point 10: sending the review sheet to the author's nominee before written permission (Q-054). | "/ba-sync" (Mayilz, chat, 2026-11-30) |

### Changes in v4

| Area | Change | Instruction (who, when) |
| --- | --- | --- |
| Phase B | B3 and B4 widened: time, surroundings, obstacles and motivations. Source: Kesavan's "My thoughts on our Solution". | "Some of the information from the mythoughts file may be relevant to overall product implementation like security/architecture/environment etc .. which is mainly to be updated in the RTM register document and not in the swimlane may be" and "Yes. Agreed go ahead and do /ba-intake" (Mayilz, 2026-11-27) |
| Phase C | C3 and C8 reworded; new steps C11 (why and identity) and C12 (surroundings). Source: Kesavan's "My thoughts on our Solution". | "Some of the information from the mythoughts file may be relevant to overall product implementation like security/architecture/environment etc .. which is mainly to be updated in the RTM register document and not in the swimlane may be" and "Yes. Agreed go ahead and do /ba-intake" (Mayilz, 2026-11-27) |
| Phase D | D9 adds a harder step when stable; D10 adds identity progress; new steps D12 to D15. Source: Kesavan's "My thoughts on our Solution". | "Some of the information from the mythoughts file may be relevant to overall product implementation like security/architecture/environment etc .. which is mainly to be updated in the RTM register document and not in the swimlane may be" and "Yes. Agreed go ahead and do /ba-intake" (Mayilz, 2026-11-27) |
| Status and open points | Added the status of these additions and open points 6 to 9. Phases A and E are unchanged. Source: Kesavan's "My thoughts on our Solution". | "Some of the information from the mythoughts file may be relevant to overall product implementation like security/architecture/environment etc .. which is mainly to be updated in the RTM register document and not in the swimlane may be" and "Yes. Agreed go ahead and do /ba-intake" (Mayilz, 2026-11-27) |

### Changes in v3

| Area | Change | Instruction (who, when) |
| --- | --- | --- |
| Change history | Moved to the top, with the instruction behind each version. It replaces the log at the bottom. | "those are the information to be tracked on the exact specific files which goes in for an update" and "Yes, apply it" (Mayilz, 2026-11-26) |

### Changes in v2

| Area | Change | Instruction (who, when) |
| --- | --- | --- |
| Phase E | Removed the accountability partner and step E1. E2 to E10 keep their numbers. | "Accountability partner role in UC1 is not required. Mainly it will be used for UC3 use case. Please update" (Mayilz, 2026-11-26) |
| Decisions from the discussion | Added the accountability partner row. | "Accountability partner role in UC1 is not required. Mainly it will be used for UC3 use case. Please update" (Mayilz, 2026-11-26) |
| This file | The swimlane was brought in line with the register. | "when I use the BA skills all relavent files from the BA folders should be updated.. Swinlane is not an exception" (Mayilz, 2026-11-26) |

### Changes in v1

| Area | Change | Instruction (who, when) |
| --- | --- | --- |
| Whole document | First version: five phases, with the owner's answers on book supply, consultations, Big Five, author views and future scope. | Not recorded |

Naming: `<title>_v<N>_<YYYY-MM-DD>.md`. Bump N and the date when the file is rewritten, and keep the previous version.

> **Status of this document:** a product discussion of the overall idea, not the pilot scope. It has had no technical design, legal or regulatory review, and it changes no requirement. `Docs/living/REQUIREMENTS.md` still governs what gets built. Statuses come from the design documents and merged code, not from running the app.

Source of the use case: [use case discussion](Yeni_SuperApp_3%20Business%20requirement%20-%20use%20case%20Discussion_2026-11-25.md).

## The use case in short

A user signs up and shares basic information and their current routine. Routines from an author's book (*The 100 Year Blueprint*) are proposed to them. The app nudges, checks follow-through and adapts. The author sees how readers are doing, answers their questions and offers paid consultations.

## Status tags

| Tag | Meaning |
| --- | --- |
| [B] | Built |
| [P] | Partly built |
| [L] | Planned |
| [D] | In the design documents, not built |
| [N] | Not in the current design |
| [F] | Future scope beyond the pilot |

**Priya (app)** is the user acting in the phone app. Every other lane is a person or a backend engine.

## Decisions from the discussion

| Topic | Decision |
| --- | --- |
| Who supplies the book | The author from an author login, or a product admin with the author's consent |
| User uploads or fetches a book | Skipped for now |
| Who gives consultations | The book author |
| Personality method | Big Five traits, as in the current design; the 16-type model was only an illustration |
| What the author sees, for now | Total users following the routine, how successfully they progress, and who has questions and wants to connect |
| Content outside pilot rules | Allowed in the overall idea and planned for the future |
| Accountability partner | Not required in UC1; mainly used for UC3 (2026-11-26) |
| What goes in this journey | What a person does or experiences in UC1. Rules, quality needs, measures and other use cases are in the register (2026-11-27) |
| Kesavan's additions | Proposed, not approved; open points 6 to 9 are with Kesavan (2026-11-27) |

## Phase A: Book becomes approved routines

```mermaid
sequenceDiagram
    participant AU as Author
    participant AD as Product admin
    participant IN as Book intake
    participant EX as Extraction engine
    participant RV as Expert reviewer
    participant LB as Routine library
    alt Author uploads
        AU->>IN: A1 Log in, upload book, grant rights [N]
    else Admin uploads for author
        AU->>AD: A1 Send book and written consent [N]
        AD->>IN: A2 Upload and record consent [N]
    end
    IN->>EX: A3 Process book offline [P]
    EX->>RV: A4 Draft routines, cautions, sources [P]
    RV-->>EX: A5 Reject or correct [P]
    RV->>LB: A6 Publish approved routines [L]
    LB-->>AU: A7 Author confirms their method [N]
    RV->>LB: A8 Later add fasting, supplements, medication, tests with extra safeguards [F]
```

## Phase B: Signup and personalisation

```mermaid
sequenceDiagram
    participant P as Priya (app)
    participant AC as Sign-in and consent
    participant SF as Safety
    participant PE as Personalisation engine
    participant PM as Profile and memory
    P->>AC: B1 Sign up [L]
    P->>AC: B2 Confirm 18+ and consent [B]
    P->>PE: B3 Basic info, current routine, time, surroundings, obstacles [N]
    PE->>P: B4 Engaging questions, motivations, likes and dislikes [N]
    P->>SF: B5 Every typed message is screened [B]
    P->>PE: B6 Health screening answers [L]
    P->>PE: B7 Import memory from another AI tool [N]
    PE->>PM: B8 Save short facts [P]
    PE->>PE: B9 Big Five traits, used as a hint only [D]
    PE-->>P: B10 Show inferences to confirm [D] and completeness score [N]
    P->>PM: B11 View, correct, delete facts [B]
```

## Phase C: Strategy and plan

```mermaid
sequenceDiagram
    participant P as Priya (app)
    participant PE as Personalisation engine
    participant HS as Habit strategy engine
    participant RM as Routine mapping
    participant LB as Routine library
    participant PL as Plan engine
    P->>PL: C1 State goal, pick the book track [N]
    P->>PL: C11 Say why, and who she wants to become (optional) [P]
    PE->>HS: C2 Profile and constraints [N]
    HS->>HS: C3 Choose habit method: Tiny Habits today, four laws proposed [N]
    RM->>LB: C4 Fetch approved routines [L]
    LB-->>RM: C5 Routines that are safe for Priya [L]
    HS->>PL: C6 Strategy [N]
    RM->>PL: C7 Matching routines [L]
    PL->>P: C8 Propose habit, cue and time [B], plus what makes it enjoyable and satisfying [N]
    alt Priya accepts
        P->>PL: C9 Accept, habit saved [B]
    else Priya wants changes
        P->>PL: C9 Discuss and get a new proposal [B]
    end
    PL->>P: C12 Suggest how to set up her surroundings [N]
    PL->>PL: C10 Multi-week roadmap and several tracks [N]
```

## Phase D: Daily loop

```mermaid
sequenceDiagram
    participant P as Priya (app)
    participant SC as Scheduler
    participant NU as Nudge engine
    participant WR as AI writer
    participant AS as Assessment
    participant AP as Adaptation
    loop Each habit day
        SC->>NU: D1 Habit time is near [B]
        NU->>NU: D2 Rules decide nudge or silence [B]
        opt Nudge chosen
            NU->>WR: D3 Write short message [B]
            WR->>P: D4 Deliver in chat [B], phone push [L]
        end
        P->>AS: D5 Check in, done or not [B]
        AS->>AS: D6 Record, update habit strength and phase [B]
        opt Priya has done it
            AS->>P: D12 Positive feedback [P]
            AS->>P: D13 Ask whether the routine suited her [N]
        end
        opt Priya misses
            AS->>P: D7 Ask why [L]
            AS->>AP: D8 Reason and history [L]
            AP->>P: D9 Propose smaller, moved or swapped habit [L]
        end
        opt Habit is stable
            AP->>P: D9 Propose a slightly harder step [N]
        end
    end
    AP->>P: D10 Weekly review proposal [L], progress towards who she wants to become [N]
    AP->>AP: D11 Update profile and strategy choice [N]
    AS->>P: D14 Show progress and milestones, no shaming [N]
    NU->>P: D15 Fewer prompts as she manages alone [P]
```

## Phase E: Author dashboard, questions and consultation

```mermaid
sequenceDiagram
    participant P as Priya (app)
    participant DB as Author dashboard
    participant QA as Ask the author
    participant BK as Booking and payment
    participant AU as Author
    P->>DB: E2 Consent to share progress [N]
    DB->>AU: E3 Total users following the routine [N]
    DB->>AU: E4 How successfully they progress, as totals [N]
    P->>QA: E5 Question about the routine [N]
    QA->>AU: E6 Show who is asking to connect, with consent [N]
    AU-->>P: E7 Answer [N]
    P->>BK: E8 Request consultation with the author [N]
    BK->>AU: E9 Reserve slot [N]
    BK-->>P: E10 Confirm and take payment [N]
```

Step E1 was removed in v2. The other step numbers are unchanged.

## Behaviour that applies across phases

- **Crisis:** a crisis message stops coaching, gives referral help and blocks nudges until the user re-engages.
- **Failed reply:** a coach reply that fails its checks is rewritten once, then replaced by a template.
- **Silence:** the system may decide not to nudge.
- **Code decides, AI writes:** plan changes apply only when the user accepts them.

## Open points

| # | Point |
| --- | --- |
| 1 | Written permission for the book is still open (OD-17). |
| 2 | Today the app never remembers diagnoses, medication or pregnancy. The profile and future clinical content need a deliberate decision on this. |
| 3 | Future clinical content needs a qualified reviewer, legal and regulatory advice and new consent terms. An author who is not medically qualified should not advise on medication or test results. |
| 4 | Author revenue and conversion reporting is not in the "for now" dashboard views. |
| 5 | Author login, admin upload, author dashboard, questions, booking and payment are not designed. |
| 6 | Are the four laws the habit method, with *The 100 Year Blueprint* still the only routine source (Q-030)? |
| 7 | Are the author features (phase E) part of the immediate strategy or later (Q-031)? |
| 8 | Which of identity, surroundings, the four-laws check and progress views are needed for the pilot (Q-032)? |
| 9 | What counts as success, and over what period (Q-033)? |
| 10 | May the review sheet, which quotes the book, go to the author's nominee before written permission (Q-054)? |
