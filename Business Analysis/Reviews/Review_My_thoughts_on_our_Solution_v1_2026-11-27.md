# Review: My thoughts on our Solution

_Version v1, 2026-11-27._

| Item | Value |
| --- | --- |
| Document reviewed | "My thoughts on our Solution" (no version or date inside), received from Kesavan. `C:\AI-Workspace\Converted_Markdown\My thoughts on our Solution.md` |
| Baseline | Register v11 (2026-11-27), UC1 journey v3 (2026-11-26), branch `mayilz/workspace` at `e29e471` |
| Decision it informs | Whether and how to update the UC1 swimlane and the related BA documents |
| Assumption | Kesavan wrote it. It is meant to steer the product; it does not say whether it is a vision or a build plan |

A report is advice. It approves nothing and records no requirement.

## Change history

| Version | Date | Change | Instruction (who, when) |
| --- | --- | --- | --- |
| v1 | 2026-11-27 | First review. | "I got this file from Kesavan asking me to cross check and update on the UC1 swinlane diagram and then the relevant documents .. So I want you to analyze this and tell me /ba-critique" (Mayilz, chat, 2026-11-27) |

## 1. Verdict: Proceed with changes

Adopt it as product direction and as input to UC1. Do not adopt it as a build plan or pilot plan yet.

1. **The knowledge source is unclear (F-01).** It is built on the four laws from *Atomic Habits*. The agreed pilot uses one other book, *The 100 Year Blueprint*, and the app uses the Tiny Habits form.
2. **Its test phase leaves out safety, consent and the release gates (F-02),** while it plans to collect behaviour data from test users.
3. **It is not a UC1 document (F-03).** It describes a general habit loop. It adds useful steps to UC1, but must not replace UC1's book intake or author phases.

The core idea matches what is already designed: understand, start small, adapt without shame, and build independence. Most of the new value is in identity, environment, reinforcement, progress and success measures.

## 2. Decision sheet

Take them in this order.

### D-01. What is this document?

| | |
| --- | --- |
| Options | (a) Product direction: record the new needs and keep the pilot scope. (b) A new pilot scope. (c) Defer. |
| **Recommendation** | **(a)** |
| Why | F-03, F-04. Much of it is built or planned already, and the pilot order is approved. |
| Trade-off | Identity, environment design and richer progress views wait. |
| Cost of delay; reversibility | UC1 cannot be updated consistently until this is answered. Easy to reverse. |
| Who | Kesavan, with Mayilz |
| Would change it | Kesavan saying the pilot itself should test the four laws. |
| Confidence | High |

### D-02. Which book and which habit method?

| | |
| --- | --- |
| Options | (a) *The 100 Year Blueprint* stays the only pilot source; Tiny Habits stays the stored form; the four laws become a design checklist in our own words. (b) Add *Atomic Habits* as a second knowledge source. (c) Switch the source. (d) Defer. |
| **Recommendation** | **(a)** |
| Why | F-01, F-12. OD-13 and OD-17 name one book; its permission is still open (RSK-002). A second book adds a second rights question. |
| Trade-off | No extraction from *Atomic Habits*; it cannot be cited in the app. |
| Cost of delay; reversibility | High if slice 9 resumes on an unclear source. Hard to reverse after content is extracted and reviewed. |
| Who | Kesavan; legal advice on using a published framework |
| Would change it | Written rights to a second source and a wider pilot scope. |
| Confidence | High on keeping one source; legal position unverified |

### D-03. How should UC1 change?

| | |
| --- | --- |
| Options | (a) UC1 v4: keep every phase and step ID, add the new steps (section 10). (b) Replace UC1 with the eight-stage lifecycle. (c) A separate general core-loop diagram that UC1, UC2 and UC3 refer to. (d) Do nothing. |
| **Recommendation** | **(a) now.** Consider (c) when UC2 is taken up. |
| Why | F-03. Kesavan asked for UC1, and the register traces UC1 step IDs one by one. |
| Trade-off | General steps sit inside a book-specific journey and may be repeated for UC2. |
| Cost of delay; reversibility | Low cost. Easy to reverse; v3 is archived, not lost. |
| Who | Mayilz; Kesavan confirms |
| Would change it | Kesavan wanting one loop for all use cases now. |
| Confidence | High |

### D-04. Is "identity" something the product stores?

| | |
| --- | --- |
| Options | (a) An optional line in the user's own words, editable and deletable, never inferred. (b) An AI-inferred identity profile. (c) Use only the goal's existing "why". (d) Do nothing. |
| **Recommendation** | **(c) for the pilot, (a) afterwards** |
| Why | F-09. `Goal` already has `why`; System Architecture already lists desired identity (FR-19); inferences must be confirmed. |
| Trade-off | The "become a reader" framing is weak in the pilot. |
| Cost of delay; reversibility | Low. Adding a field later is easy; removing inferred personal data is not. |
| Who | Kesavan |
| Would change it | Pre-pilot or pilot evidence that identity framing keeps people going. |
| Confidence | Medium |

### D-05. How much does the app ask before recommending?

| | |
| --- | --- |
| Options | (a) Keep the short chat setup (at most four questions, BR-CH-08) and learn more over time. (b) A full discovery onboarding. (c) Optional deeper onboarding the user can skip. (d) Do nothing. |
| **Recommendation** | **(a) now; test (c) later** |
| Why | F-09. Every extra question costs drop-off and personal data. The drop-off effect here is unmeasured. |
| Trade-off | Early habit proposals are less personal. |
| Cost of delay; reversibility | Low. Easy to reverse. |
| Who | Kesavan |
| Would change it | Users saying first proposals do not fit their day. |
| Confidence | Medium |

### D-06. What does success mean, over what period?

| | |
| --- | --- |
| Options | (a) Keep the 4-week pilot (PRD §18.1), define each measure, claim only early adherence, and follow up later. (b) Claim habit formation at 30 days. (c) Lengthen the pilot to at least the 45 days the app needs to call a habit Automatic. (d) Do nothing. |
| **Recommendation** | **(a)**, with a follow-up check after the pilot for the independence measure |
| Why | F-05, F-06 |
| Trade-off | No "habit formed" claim from the pilot. |
| Cost of delay; reversibility | Measures must exist before the first user or the baseline is lost. Hard to reverse. |
| Who | Kesavan; wellness partner for the follow-up |
| Would change it | A partner willing to run a longer pilot (then (c)). |
| Confidence | High |

### D-07. Who chooses the strategy and changes the plan?

| | |
| --- | --- |
| Options | (a) Code selects, the AI words it, the user accepts. (b) The AI selects and adapts by itself. (c) Do nothing and leave the document silent. |
| **Recommendation** | **(a)**, written into the document |
| Why | F-07. It is a core design rule (FR-02, API-10, BR-AUT-01 to BR-AUT-03). |
| Trade-off | Slower adaptation; one more tap for the user. |
| Cost of delay; reversibility | Medium. Hard to reverse once built as autonomous. |
| Who | Kesavan |
| Would change it | Nothing recommended; only a change to the core rules. |
| Confidence | High |

### D-08. Should its roadmap replace the slice plan?

| | |
| --- | --- |
| Options | (a) Keep the slices; map the four phases onto them; rename its "pre-pilot" to "pilot". (b) Replace the slice plan. (c) Do nothing. |
| **Recommendation** | **(a)** |
| Why | F-04 |
| Trade-off | The document's simpler four-phase story needs a mapping. |
| Cost of delay; reversibility | Two plans cause confusion. Easy to fix now. |
| Who | Kesavan |
| Would change it | A decision to restart planning. |
| Confidence | High |

### D-09. Build for several books now?

| | |
| --- | --- |
| Options | (a) Keep a source ID (already in the pack schema) and a review status (FR-25) on every item; build no multi-source features before the pilot. (b) Build multi-source now. (c) Do nothing. |
| **Recommendation** | **(a)** |
| Why | F-12. The pilot excludes multiple sources. |
| Trade-off | Conflicts between books are not handled yet. |
| Cost of delay; reversibility | Low. |
| Who | Kesavan |
| Would change it | A second licensed source before the pilot. |
| Confidence | High |

## 3. Decide now, later, and test first

- **Decide now:** D-01, D-02, D-03.
- **Before slice 10 design:** D-04, D-05, D-07.
- **Before the pilot:** D-06.
- **Can wait:** D-08 can be settled in a sentence; D-09 needs no work now.
- **Test first (cheap):** in dev pre-pilot stage 2, have synthetic personas try a four-laws-style habit setup and see which questions add something. This shows usability only, not behaviour change.

## 4. Findings

| ID | Severity | Seat | Location | What is wrong | Why it matters | ID | Label, confidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| F-01 | Blocker | Product, security and legal | Four laws; Phase 1; "multiple books" | "The book" is never named. The four laws, habit stacking and the two-minute rule are associated with *Atomic Habits*. *The 100 Year Blueprint* is not mentioned. | Wrong content may be extracted; rights are unsettled. | OD-13, OD-17, FR-24, RSK-002 | Fact (conflict), High; rights position unverified |
| F-02 | Blocker | Safety and privacy | Whole document; Phase 4 | No crisis handling, consent, erasure, age limit, health-claim limits or release gates. Phase 4 recruits users and collects behaviour data. | No real user may join until the gates and reviews pass. | SAF-01 to SAF-04, SAF-12, PRV-01, PRV-05, PRV-12, release gates 1 to 6 | Fact, High |
| F-03 | Major | Business analyst | Whole document | It does not mention UC1, the author, the dashboard, consultation or book intake. | Updating UC1 "to match" could delete phases A and E by mistake. | BRD-002, BRD-003, SRC-002 | Fact, High |
| F-04 | Major | Delivery | Development roadmap | Four phases starting from a foundation, with no link to slices 0 to 10. "Pre-pilot" here means real users for 30 days; in the repo it means five developers, synthetic personas, chat only. | Rework, wrong expectations, and stage 2 evidence read as user validation. | OD-16, slices 9 and 10 | Fact, High |
| F-05 | Major | Product, QA | "30 days"; Phase 4 | 30 days cannot show a formed habit. The app calls a habit Automatic only after 45 days. The planned pilot is 4 weeks. A published study reports an average of 66 days to automaticity, with a wide range ([BPS Research Digest](https://bps.org.uk/research-digest/how-form-habit), [UCL](https://www.ucl.ac.uk/news/2009/aug/how-long-does-it-take-form-habit)). | The headline claim would be unsupported. | BR-HS (Automatic rule), PRD §18.1 | Fact, High (study read through secondary summaries) |
| F-06 | Major | QA | Product success metrics | No definitions, targets, baseline or comparison group. "Continue without frequent AI intervention" does not say what "frequent" or "continue" means, or how it is observed once check-ins stop. "Adaptation effectiveness" needs a comparison. 10 to 20 users give indications only. | Results cannot pass or fail. | FR-31, REQ-041, SAF-13, NFR-10, Q-019 | Fact on missing definitions, High |
| F-07 | Major | Architect, safety | Proposed AI capabilities; stage 7; learning loop | Does not say the user accepts changes, or that code decides. Seven "AI capabilities" can be read as seven AI agents deciding. | Breaks "code decides, the AI writes"; adds cost, risk and untestable behaviour. | FR-02, API-10, BR-AUT-01 to BR-AUT-03, NFR-02 | Fact (omission), High |
| F-08 | Major | Architect | Decision 3: learning as core IP | Today's policy is fixed rules, logged with probability 1. Such logs cannot by themselves show how a different choice would have done. The learner and holdout come after the pilot, with few users. | The claimed differentiator will have little evidence at pilot end. | FR-12, FR-21, NFR-10, BR-NUD-09, BR-NUD-20 | Fact (code), High; effect is Opinion |
| F-09 | Major | Privacy, UX | Capability 1; stages 1 and 2; "social and environmental influences" | Asks for identity, lifestyle, environment, motivations, social influences and obstacles, with no limits, consent purpose or retention. | More personal data, some about other people or health; memory must never keep some of it. | FR-19, PRV-01, PRV-08, SAF-14, BR-CH-08, REQ-006, REQ-007 | Fact (omission), High |
| F-10 | Major | QA | Current app functionality | See the list below. | Others will plan on wrong facts. | See below | Fact, High |
| F-12 | Major | Product, delivery | Multiple books; Decision 2 | Multi-source and a strategy library are presented as current direction. Both are outside the pilot. | Scope growth; each source needs rights and expert review. | REQ-011, FR-25, PRD §18.1 exclusions | Fact, High |
| F-11 | Minor | UX, safety | Law 4; progress and insights | History, visualisation, milestones and rewards can expose misses or become gamification. | Must keep "no shame, no streak talk"; complex gamification is excluded. | FR-06, BR-HS-04, BR-HS-07, REQ-040 | Opinion, Medium |
| F-13 | Minor | Product | Reading example | Reading is outside the pilot's habit domains. | The demo story would not match what pilot users can do. | OD-13 | Fact, High |
| F-14 | Minor | Business analyst | Whole document | Five capabilities, four laws, eight stages, seven AI capabilities and six modules overlap. Terms such as "context-aware" and "intelligent guidance" are not testable. | Hard to trace and estimate. | Nothing found | Opinion, High |
| F-15 | Minor | Product, operations | Whole document | No target user, buyer, cost, failure paths (rest day, silence, abandonment, model failure) or evidence for the "traditional tracker" comparison. | Value and run cost cannot be judged. | OD-13, FR-03, NFR-02, `Docs/Competitor Analysis.md` | Fact (omission); comparison unverified |
| F-16 | Minor | Business analyst, safety | Law 3; Habit Management | "Gradually increase difficulty" and "pause" are not designed; habits can be edited or archived. Raising movement load needs the safety codes. | Missing behaviour that readers may assume exists. | FR-32 (smaller, move, swap only), SAF-15 | Fact, Medium |

### F-10 detail: "Current app functionality" against the code

| Claim | What the repository shows |
| --- | --- |
| Every habit has a celebration and recovery plan | Not so. Anchor, full and tiny versions are required; celebration and recovery plan are optional (BR-GH-03). With no recovery plan, that nudge becomes silence. |
| All guardrails are re-checked under a lock before storing | Not so. `storeNudge` re-checks consent, pending erase, safety hold, habit still sendable and quiet hours. Daily cap, spacing, ignored back-off and recent chat are not re-checked there; cap and spacing count pending sends at decision time (BR-NUD-03, BR-NUD-18). |
| No strength scores or missed-day counts shown | Enforced by the prompt only; the model still receives both (BR-HS-07). |
| Plan changes are proposals | Correct for plan changes. A check-in clearly stated in chat applies at once (BR-AUT-04). |
| Slice 9 planned | Partly started: A1 merged and parked (HANDOFF.md). |
| Slice 10 list | Leaves out the Knowledge Library screen (FR-34). |
| Not listed | Safety screening and crisis path, consent and erase, 18+ gate, data export, the dev app (Settings, Consent, Chat screens only), welcome greeting. |

The strength formula, Automatic rule (45 days and over 0.85), rest-day cap, timer times, rule table, 25-word limit, reward and 24-hour reply link match the code or business rules.

## 5. Gap tables

### Document to baseline

| Document item | State | What is missing or conflicting | IDs |
| --- | --- | --- | --- |
| Understand the individual | Partly covered | Intake, engaging questions, environment | FR-19, REQ-006, REQ-007 |
| Identity and outcome | Partly covered | Identity is designed, not built | FR-19, System Architecture §2, UC1 C1 |
| Tiny actions, two-minute start | Covered | | FR-04, BR-GH-03 |
| Habit stacking, cue, time | Covered | Anchor and cue time | FR-04, BR-GH-09 |
| Location-based triggers, context-aware reminders | Missing | Today: time, phase, chat recency. Calendar is post-pilot; location is nowhere | FR-23 |
| Environment design | Missing | Nothing found | |
| Make attractive: motivation, goals | Partly covered | Goal "why" only | BR-CH-08, FR-19 |
| Rewards, milestones | Partly covered | Optional celebration only | FR-04 |
| Immediate feedback, history, visualisation | Partly covered | Data exists; no progress screen | FR-05, REQ-040 |
| Four laws applied to each habit | Missing | Conflicts in method with "only Tiny Habits today" | REQ-011 |
| Check-ins and prompts | Covered | Push is planned | FR-07 to FR-15, FR-20 |
| Ask whether the routine was convenient | Partly covered | Only on a miss | FR-32 |
| Missed habit is feedback | Covered | | FR-06, FR-32 |
| Adapt cue, timing, difficulty, motivation | Partly covered | Smaller, move, swap only | FR-32, FR-22, REQ-015 |
| Weekly reflection | Covered (planned) | | FR-22, FR-33 |
| Reinforce identity from evidence | Missing | Design mentions it; no requirement | System Architecture §2 (Motivate) |
| Multiple books | Partly covered | Excluded from pilot | REQ-024, FEAT-010, FEAT-018 |
| Metric: activation, consistency, continuation | Partly covered | No definitions | REQ-041, PRD §20 |
| Metric: adaptation effectiveness | Missing | | NFR-10 |
| Metric: user confidence | Covered (planned) | | FR-31, PRD §20 |
| Metric: continues without AI help | Missing | New and valuable; SAF-13 is related | SAF-13 |
| Pause a habit | Missing | | BR-GH-05 |

### Baseline to document

| Commitment | In the document? |
| --- | --- |
| Code decides, the AI writes | Only in the nudge section |
| The AI never writes state; user accepts plan changes | Only under current functionality |
| Silence is a logged action | Yes, in nudges |
| Log every decision with its probability | Partly |
| Crisis handling and the crisis gate | No |
| Erase leaves zero rows | No |
| Never-remember gate and short facts only | Mentioned in passing, no limits |
| No message text in logs; data in India; DPDP | No |
| Medical reviewer, excluded topics, source labels | No (SAF-17, FR-25, FR-27) |
| Anti-dependence | Yes in spirit (SAF-13) |
| Multi-tenant separation | No (NFR-01, Q-011) |
| Accessibility | No (REQ-036) |
| One active goal | Yes (BR-GH-01); your tracks need is still open (Q-003) |

## 6. Strongest case, premises and pre-mortem

**Strongest case.** A tracker records; Yeni should work out why a habit fails and change the design, then step back. Measuring behaviour and independence, not app use, is a clear and honest position. Separating knowledge from execution already matches the slice 9 design.

| Premise | Proven? | Cheapest test |
| --- | --- | --- |
| People will answer discovery questions | No | Onboarding completion with and without them |
| Adapting the strategy beats fixed reminders | No | Later holdout or comparison; interviews meanwhile |
| Four laws can be applied by rules to any habit | No | Write the rules for the pilot domains and have a reviewer check them |
| Identity framing helps | No | Ask pilot users; compare wording later |
| Book content may be used | No (OD-17) | Written permission |
| Users stay consistent with less help | No | Follow-up after the pilot |

**Pre-mortem.** If it failed after a year, likely reasons: book rights not obtained; long onboarding lost users; "adaptive" meant a few fixed rules and users saw an ordinary tracker; the pilot was too short and small to show change; scope spread across many books before one worked; nobody was clear who pays.

## 7. Limits

- The document was read in full. It has no images.
- Not run: the app, tests or any model. Code was read only for the claims in F-10 and related points.
- The register was read in part (needs, use-case coverage, features, requirement one-liners, questions), not its tests or runs.
- `M_` folders were not read.
- Legal advice is needed on book and framework rights and DPDP; clinical review on health wording and activity difficulty. This review replaces neither.
- External sources were summaries, not the original paper or book: [habit study summary](https://bps.org.uk/research-digest/how-form-habit), [four laws summary](https://www.shortform.com/blog/?p=27131).

## 8. Proposed UC1 changes (not applied)

For a UC1 v4 if D-03 (a) is agreed. Existing step IDs keep their numbers. Tags are those of UC1 and are an analyst view.

| Step | Change | Tag | Basis |
| --- | --- | --- | --- |
| B3 | Reword: add available time, environment and obstacles | [N] | REQ-006 |
| B4 | Reword: add motivations | [N] | REQ-007 |
| C8 | Reword: tiny habit, anchor, time; celebration and recovery plan optional | [B] | FR-04, BR-GH-03 |
| C11 new | User states why, and who they want to become (optional, own words); sits after C1 | [P] why; [D] identity | FR-19, BR-CH-08 |
| C12 new | Check the proposal against the four laws: obvious, attractive, easy, satisfying; sits before C8 | [N] | REQ-011, D-02 |
| C13 new | Suggest an environment change; sits after C9 | [N] | New |
| D12 new | Positive feedback at check-in | [P] to be verified | FR-04 |
| D13 new | Ask whether the routine was convenient, even when done | [N] | New |
| D14 new | When stable, propose a slightly harder step; user accepts; safety codes apply | [N] | SAF-15 |
| D15 new | Pause and resume a habit | [N] | New |
| D16 new | Stay silent once the habit is Automatic | [B] | BR-NUD-20 |
| Phase F new: Progress and identity | F1 weekly summary [L] FR-33; F2 history and consistency view without shaming [N] REQ-040; F3 milestones [N]; F4 reflect evidence for the identity [N]; F5 support fades as the user manages alone [P] | Mixed | System Architecture §2 |
| Across phases | Add consent, withdrawal, export and erase; code decides which strategy, the user accepts | [B] | PRV-01 to PRV-05, FR-02 |
| Open points | Add: which book and method (D-02); how success is measured (D-06) | | F-01, F-05 |
| Unchanged | Phase A (book intake) and phase E (author, questions, booking) | | F-03 |

## 9. Documents to update after the decisions

| Order | Document | Change |
| --- | --- | --- |
| 1 | Kesavan's file | Save unchanged in the BA folder as a source (`/ba-intake`) |
| 2 | Register and Excel (v12) | New needs, requirements and questions |
| 3 | UC1 journey (v4) | Section 8; v3 moves to `archive/` |
| 4 | BA README | Current versions and version log |
| Not now | `Docs/living/`, design documents | Only on an instruction from Mayilz or Kesavan (Q-001) |
| Separate | `Docs/PMO/` | Through `/pmo-sync` |
