# Deck brief: Ignite Innovation 2026 (folder name: ecosystem-connect)

Layer C (this event only). Reusable rules live in `../../YENI_PRESENTATION_RULEBOOK.md`; identity lives in `../../YENI_BRAND_GUIDELINES.md`. Nothing here is a permanent rule.

**Status: DRAFT v2** until the open items at the end are closed. The v2 deck is built (see `STORYBOARD.md` and `QA_REPORT.md`). v1 written 2026-12-09 on assumed event facts; v2 written the same day after the event facts below were confirmed.

> **v2 change.** v1 assumed a 20-minute feedback session for wellness partners and clinicians. The real event is a 3-minute live startup pitch at a deeptech summit, in front of investors, VCs, incubators, industry and students. The v1 deck (10 core + 5 appendix slides) does not fit and is superseded. The storyboard, deck and leave-behind must be rebuilt once the open decisions below are made.

## Event context (confirmed)

| Item | Fact | Source |
| --- | --- | --- |
| Event | Ignite Innovation 2026, "a DeepTech Innovation & Growth Summit", organised by TheDeepTechVerse | Event page (below), read 2026-12-09 |
| Date and time | Sunday 13 December 2026, 9:00 AM to 6:00 PM IST | Event page |
| Venue | IIT Madras Research Park, Kanagam Road, Taramani, Chennai | Event page |
| Our slot | **3 minutes** | Event organiser, told to the presenter (2026-12-09) |
| Slot type | Live startup pitch to investors and VCs ("showcase and pitch slots are subject to eligibility and selection") | Event page |
| Themes | AI/ML, quantum, cybersecurity, robotics, space, biotech, climate, semiconductors, mobility and more | Event page |
| Event page | https://www.thedeeptechverse.com/ignite-innovation-2026 (the content sits in an embedded page; a plain fetch returns almost nothing) | n/a |

**Still unknown, ask the organiser:** whether the 3 minutes includes Q&A or setup; whether there is a slide limit, template or file type; submission deadline; whether we present from our laptop or theirs (font and video playback); whether a video may play; whether there is a jury and what it judges on; screen ratio.

## Audience (from the event page)

A "100+ curated audience". The page lists startup founders, investors and VCs, industry experts and leaders, incubation centre heads, government officials, students and researchers. Listed speakers include an angel investor, a fund general partner, an investments lead at a state startup agency, an automotive AI lead, an edtech co-founder, an IP attorney and academics. No speaker is from health or wellness.

What this means for the deck:

- **Nobody in the room is likely to be our pilot partner or clinician.** They are likely to know one, so introductions are realistic; direct pilot commitments are not.
- **It is a deeptech room.** Yeni will be heard next to robotics, quantum and semiconductor startups. "AI habit coach" on its own sounds like a wrapper around a chatbot. The deck must show the hard part: an AI system that is safe to use with personal health habits (code decides, AI writes; layered safety checks; erase and consent built in).
- **Investors listen for:** the problem, why now, why this team, what is built, what proves it, what is next and what we want. They do not need the internal review counts.
- **Students and industry listen for:** a story they remember. One concrete user moment beats a diagram.

## Desired takeaway (draft, depends on decision D1)

After 3 minutes a listener can say: "Yeni is a safety-first AI habit coach. The engine is built and passes hard safety tests. They need a partner to run a first pilot."

## Objective and ask (open: decision D1)

- **v1 ask (superseded):** "Help us test Yeni's assumptions and connect with a wellness partner for a small pilot and with the clinical and legal experts we still need." Not funding.
- **Proposed v2 ask:** introductions to (1) a wellness or employee-wellbeing partner for a 10 to 20 person pilot, (2) an incubator, (3) a clinical advisor. Say once that pre-seed conversations follow the pilot result. Do not ask for an amount.
- Why not a funding ask today: there is no user evidence yet (E05), so an amount would be the weakest claim in the pitch. Why mention investment at all: the room is there to invest, and saying "we are not raising" closes a door we may want open in three months.

## Product stage the repo supports

- **Working prototype, developer use only.** The engine (goals and habits, chat, safety, consent and erase, rules-based nudges, memory) is built and passes the team's automated tests and real-model checks on synthetic data (E02, E03).
- An Android app exists with three screens (E06). A private book-knowledge feature is in progress (E14).
- **No real users, no customer interviews, no clinician approval of safety wording, no signed partner, no book permission, no pricing** (E05, E09, E12, E13, E14).

## In scope (v2, 3 minutes)

- The problem in one human moment, what Yeni is, the hard technical part (safety-first AI), proof that it is built, the stage in one plain line, the next step, the team and the ask.
- Everything else moves to the spoken Q&A answers or the leave-behind (QR code).

## Out of scope (deliberately)

| Left out | Why |
| --- | --- |
| Valuation, projections, exit, a funding amount | No user evidence yet (E05); pending decision D1 |
| Market size, TAM/SAM/SOM on a slide | No sourced figure in the repo. **Prepare a spoken Q&A answer**: investors will ask |
| Competitor table on a slide | No analysis in the repo. **Prepare a spoken answer to "why not ChatGPT or an existing habit app?"**: it will be the first question |
| Pricing | Business model is open (E13). Prepare a one-line honest answer |
| Name of the book and its author | Permission pending (E14) |
| Efficacy, outcomes, "clinically proven" | No evidence exists |
| Internal counts such as "0 of 53 reviewed", evidence IDs in footers | True, but internal. Stage is said once in plain words; detail goes in the leave-behind |
| Architecture detail (ports, adapters, RLS) | Leave-behind or Q&A only |

## Narrative choices (proposed, see open decisions)

- **Open on a person, not a product.** A working adult who knows what to do and still does not do it. Stated as our belief, not a statistic (E11).
- **Show the product.** One real screen from the Android prototype or a 15-second recording, labelled with the build date (rule 35). Open decision D3.
- **Make the hard part visible.** "Code decides, AI writes" plus the safety checks, with the strongest real numbers: 135 of 135 crisis cases routed to help; 0 memory leaks in 51 attempts; erase leaves zero rows (E03, E16), labelled "our own synthetic test sets, 5 Dec 2026".
- **Say the stage once.** "Working prototype. No users yet. Pilot next." Not on every slide.
- **End on one ask the room can act on**, with a QR code to the leave-behind and a verified contact.

## Length and time

- 3 minutes is about 400 spoken words. Plan 4 core slides (about 45 seconds each), no appendix on screen.
- Draft running order: (1) the person and the gap, 0:00 to 0:35; (2) Yeni in use, 0:35 to 1:15; (3) code decides, AI writes, with the proof numbers, 1:15 to 2:05; (4) stage, next step, team and ask, 2:05 to 3:00.
- If the slot includes Q&A or setup, cut to 3 slides by merging 1 and 2.
- Have 3 to 5 backup slides ready but hidden, only if the organiser allows Q&A with slides.

## Brand status

Confirmed identity (logo, colours, Mukta font) comes from the mobile design system. Mukta was not installed here and was not downloaded, so the file uses a fallback font (Calibri). This is a presentation-specific adaptation, recorded in the brand guidelines. Slide theme tokens are in `source/theme.py`. **For this event:** bring a PDF as well as the PPTX, because the organiser's laptop may not have the font.

## Open decisions (v2)

| # | Decision | Outcome |
| --- | --- | --- |
| D1 | The ask | **Decided 2026-12-10:** introductions to a wellness partner, an incubator and a clinical advisor; pre-seed conversations after the pilot, with no amount |
| D2 | Number of slides | **Decided 2026-12-10:** 4 core slides |
| D3 | Product visual | **Decided 2026-12-10:** one real screenshot from the Android prototype, labelled; no live demo. Until the screenshot exists, slide 2 shows a labelled illustration |
| D4 | Presenter and contact | Open: to be named by the team (E19) |

## Evidence gaps and blocking items

| # | Gap or decision | Blocks submission? | Owner |
| --- | --- | --- | --- |
| 1 | Organiser answers: Q&A inside the 3 minutes, slide limit, file type, deadline, whose laptop, video allowed, jury criteria | Yes | Presenter |
| 2 | Presenter names, roles, contact details, permission to be named (E19) | Yes | Each person |
| 3 | Confirm the repo's absence of user evidence is complete (E05) | Yes | Team |
| 4 | A real screenshot or short recording from the running app, synthetic data, with the build date | Yes, if D3 is accepted | Team |
| 5 | Re-run the real-model evals, or say "as of 5 December" aloud (E03) | No, advised | Team |
| 6 | Spoken answers ready for: why not ChatGPT, market size, who pays, data location, is this deeptech | No, strongly advised | Presenter |
| 7 | Timed rehearsal, at least three runs, under 2:50 | No, strongly advised | Presenter |
| 8 | Confirm intended age range (22 to 45) and partner type with the team (E10, E12) | No | Team |
| 9 | Brand: install Mukta and set `FONT` in `source/theme.py` | No | Team |

## Success criteria for this event

1. A listener can explain Yeni in one sentence.
2. A listener remembers one thing that makes it different (safety-first AI, code decides).
3. At least one introduction is offered toward a pilot partner, an incubator or a clinical advisor.
4. We leave with a follow-up list of named contacts (real ones, gathered at the event).
5. We finish inside 3 minutes.

Not a success measure: money raised, applause or compliments.

## Questions to ask people after the pitch (networking, not on a slide)

1. Is follow-through, not advice, the real gap for the people you know? (tests E11)
2. What would you need to see before offering an AI coach to employees or members? (tests E08, E09, E20)
3. Who would pay if a pilot worked: the person, the employer or the wellness partner? (tests E13)
