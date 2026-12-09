# Deck brief: Ecosystem Connect

Layer C (this event only). Reusable rules live in `../../YENI_PRESENTATION_RULEBOOK.md`; identity lives in `../../YENI_BRAND_GUIDELINES.md`. Nothing here is a permanent rule.

**Status: DRAFT** until the open items at the end are closed. Written 2026-12-09.

## Event context (assumed, to confirm)

| Item | Working assumption | Confirmed? |
| --- | --- | --- |
| Event | A startup event that connects founders with industry, investors and the innovation ecosystem | Yes (from the request) |
| Name, date, venue | Not known | No |
| Slot | 20 minutes: 15 presenting plus 5 discussion | No (provisional) |
| Format | In-person or online presenter deck; PDF submission possible | No |
| Submission rules (length, template, file type) | Not known | No |

## Audience

- **Primary audience:** potential ecosystem partners who can help validate and advance the startup: wellness and health-service providers, clinicians and doctors, and people who run pilots.
- **Secondary perspectives, one narrative:**
  - Industry listeners ask: would this fit our members and our workflow?
  - Incubation reviewers ask: what is validated, what is feasible, what is the next milestone?
  - Investors ask: is the customer clear and is the logic coherent? They get honest answers, but no investment ask.

## Desired takeaway

After 15 minutes a listener can say: "Yeni is an AI habit coach that is built and tested as a prototype, has no real-user evidence yet, and needs partners and experts to test three specific assumptions."

## Objective and ask

- **Objective:** get candid feedback and useful connections that move Yeni to a first small partner pilot.
- **Ask (refined against the repo):** "Help us test Yeni's assumptions and connect with a wellness partner for a small pilot and with the clinical and legal experts we still need."
- The provisional ask was "Help us test YENI's assumptions and connect with suitable pilot partners and domain experts." The repo shows what the domain experts are (mental-health clinician, doctor, nutritionist, data-protection counsel), so the deck names them.
- **Not an ask:** funding, valuation, runway, exit.

## Product stage the repo supports

- **Working prototype, developer use only.** The engine (goals and habits, chat, safety, consent and erase, rules-based nudges, memory) is built and passes the team's automated tests and real-model checks on synthetic data (E02, E03).
- An Android app exists with three screens (E06). A private book-knowledge feature is in progress (E14).
- **No real users, no customer interviews, no clinician approval of safety wording, no signed partner, no book permission, no pricing** (E05, E09, E12, E13, E14).

## In scope

- What Yeni is, who it is for (hypothesis), how it works, what exists, safeguards and human responsibility, what is untested, the route to a pilot, the team and the ask.

## Out of scope (deliberately)

| Left out | Why |
| --- | --- |
| Funding, valuation, projections, exit | Not the purpose (the request) |
| Market size, TAM/SAM/SOM | No sourced figure in the repo; not needed for this ask |
| Competitor comparison | No analysis in the repo; avoids unsupported superiority claims |
| Pricing | Business model is open (E13) |
| Name of the book and its author | Permission pending (E14) |
| Efficacy, outcomes, "clinically proven" | No evidence exists |
| Technical depth (ports, adapters, RLS) | Appendix only |
| Product screenshots | None captured in the repo; do a live or recorded demo instead (see QA report) |

## Narrative choices

- **Frame:** answer first. The title slide has a plain one-line product explanation and the ask. Slide 2 is the summary.
- **Arc (SCR):** the situation (people start habits and lapse, a belief we hold), the complication (health topics need safety and human oversight), the resolution (a coach where code decides and AI writes, tested as a prototype, ready for a partner-led pilot).
- **Honesty device:** slide 7 separates "tested", "believed" and "not done". The slide title says "We have tested the system, not yet the idea."
- **Who is who:** user (working adult), channel (wellness partner), payer (unknown), reviewers (clinicians). Never merged.
- **Human responsibility:** AI drafts; code decides; a person accepts changes; clinicians review wording (proposed, not yet done); crisis goes to human services.

## Length and time

- 10 core slides plus 5 appendix slides. 15 minutes presenting: roughly 0.5, 1.5, 1.5, 2, 1.5, 1.5, 1.5, 1.5, 1, 2.5 minutes (see storyboard). 5 minutes discussion on the three questions.
- Provisional. If the real slot is shorter, drop slide 6 into slide 4 and slide 9 into slide 10.

## Brand status

Confirmed identity (logo, colours, Mukta font) comes from the mobile design system. Mukta was not installed here and was not downloaded, so the file uses a fallback font (Calibri). This is a presentation-specific adaptation, recorded in the brand guidelines. Slide theme tokens are in `source/theme.py`.

## Evidence gaps and unresolved decisions

| # | Gap or decision | Blocks submission? | Owner |
| --- | --- | --- | --- |
| 1 | Event name, date, slot length, submission rules | Yes, for final | Team |
| 2 | Presenter names, roles, contact details, permission to be named (E19) | Yes | Each person |
| 3 | Confirm the repo's absence of user evidence is complete (E05) | Yes | Team |
| 4 | Confirm intended age range (22 to 45) and partner type with the team (E10, E12) | No (labelled "to confirm") | Team |
| 5 | Decide whether to name the book and author after permission (E14) | No | Team |
| 6 | Add a real product demo or screenshot from the running app | No, strongly advised | Team |
| 7 | Re-run `pnpm test` and the evals before presenting the numbers (E02, E03) | No, advised | Team |
| 8 | Brand: install Mukta and set `FONT` in `source/theme.py` (see brand guidelines) | No | Team |

## Success criteria for this event

1. A listener can explain Yeni in one sentence.
2. A listener can say what exists and what does not.
3. At least three specific challenges to our assumptions are captured in the discussion.
4. At least one introduction is offered in each of these: a wellness partner, a clinical reviewer, legal advice.
5. We leave with a follow-up list of named contacts (real ones, gathered in the room).

Not a success measure: money raised, investor interest, or compliments.

## Discussion questions (on the last slide)

1. Is follow-through, not advice, the real gap for the people you serve? (tests E11)
2. What human oversight would you need before offering an AI coach to your members? (tests E08, E09, E20)
3. What result from a 10 to 20 person pilot would convince you, and who would pay if it worked? (tests E10, E13)
