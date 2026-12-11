# QA report v4.1: Ignite Innovation 2026 (3-minute pitch, organiser's format)

Date: 2026-12-10. Status: **DRAFT, not ready for submission** (see "Blocking items"). The deck in `output/` is now the 11-slide v4.1 build. All reviews here are **self-reviews by the author of the files** (rule 29). No outside expert, real audience or team member has reviewed them.

## What changed

- **v4:** structure moved to the organiser's 11 sections (D2); Why now, Market and competition, Financials and Team added; financials pre-revenue (D5); market without a size figure (D6). Rulebook v1.3 adds rule 53.
- **v4.1 (founder's answers):** the ask is partners: technology partners, industry partners, a wellness partner for the pilot, a clinical advisor, an incubator, with no amount (D1). "Founder-funded to date" and "No patent filed" are on the slides (E29, E31). Team and contact are placeholders in `source/theme.py`. The deck, PDF and leave-behind were rebuilt.

## Organiser's grooming checklist against the built deck

The guide's own checklist (E27). Nothing here has been checked by a real listener.

| Checklist item | Where | Status |
| --- | --- | --- |
| Can someone understand what we do within the first 15 seconds? | Slide 1 (10 s) | Ready; untested with a real listener |
| Is the problem clearly defined? | Slide 2 | Ready (observation and belief, no statistic) |
| Is the solution easy to understand? | Slide 3 | Ready; the phone is a labelled illustration |
| Have we clearly explained our differentiation? | Slides 5 and 6 | Ready |
| Have we shown evidence of progress? | Slides 5 and 7 | Ready (synthetic tests, prototype; dated 5 Dec 2026) |
| Have we clearly stated our current stage? | Slide 7: prototype, TRL 4 (our estimate) | Ready |
| Have we mentioned revenue / funding / traction where applicable? | Slides 7 and 9 | Ready: 0 users, 0 revenue, founder-funded |
| Have we shown realistic financial projections and the key assumptions behind them? | Slide 9 | Partly, by decision: pre-revenue, assumptions to test; no projection exists (D5) |
| Is our funding ask specific? | Slide 10 | Not applicable: no funding is asked for; "Founder-funded to date" (D1) |
| Have we clearly explained what the funds will be used for? | n/a | Not applicable (D1) |
| Have we stated what other support we are looking for? | Slide 10 | Ready (five kinds of partner) |
| Can we complete the presentation comfortably within 3 minutes? | Speaker notes | 367 words before placeholders, about 2:49 by calculation. **Not rehearsed** |

## Checks performed on the v4.1 build

| Check | How | Result |
| --- | --- | --- |
| Build | `build_deck.py`, `export_deck.ps1` (PowerPoint), `build_leavebehind.py` (Edge) | Pass: 11-slide PPTX, deck PDF (11 pages), 2-page A4 leave-behind PDF and Markdown |
| Every slide rendered and looked at | PowerPoint exported 11 PNGs (`output/render/`); all 11 viewed | Pass after fixes: the slide 7 title wrapped into the stage bar (shortened); the slide 8 VISION card was nearly full (shortened); slide 3's user line wrapped (shortened); spacing on slides 2, 4 and 9 tightened. Changed slides re-rendered and viewed |
| Leave-behind | Rendered with Edge and viewed; PDF page count | 2 pages; follows the 11 sections; ask, funding and IP lines match the deck |
| Every guide section has a slide | Section label on each slide (`01 · STARTUP INTRODUCTION` to `11 · TEAM`) | All 11, in the guide's order |
| Type floors (rule 12) | `qa_checks.py` | Smallest text is the 14 pt DRAFT tag and section labels; status tags 14 pt; source lines 16 to 18 pt; body 18 to 28 pt; titles 36 pt. Source lines at 16 pt meet the 12 pt footer floor but sit under the 18 pt caption floor on slides 4, 6, 7, 8 (deliberate: they are source lines, rule 17) |
| Contrast | `qa_checks.py` | All pairs 5.8:1 or higher |
| Speaker notes (rule 37) | `qa_checks.py` | 3 to 4 lines per slide plus a sources line |
| Script length (rule 48) | Words counted from the notes, stage directions and placeholders removed | 22, 43, 53, 30, 54, 42, 39, 29, 18, 21, 16 = 367 (first build was 383, about 2:57; the slide 7 pipeline sentence was cut) |
| On-slide words (rule 13) | `qa_checks.py` | 36 to 95 per slide; slide 3's phone illustration is about 40 of its 95 |
| Public-use screen (rule 25) | Searched the leave-behind Markdown for emails, passwords, keys, private paths, network setup, the book title | None found |
| Fabrication screen (rule 23) | Every claim mapped to a register ID | All map (E01 to E31). Funding and patent facts are the founder's statements of 2026-12-10 |
| Logo integrity | SHA-256 | Identical to the design-canvas original |

## Checks not performed

- No timed rehearsal and no real listener (rule 52).
- The numbers were not re-run (from `HANDOFF.md`, 5 Dec 2026). The DPDP date (E28) was not checked against the gazette; the slide avoids the date.
- The deck PDF was not searched separately; the PPTX slide text and speaker notes were searched (no emails, keys, private paths, book title or personal names found).
- Font: Calibri; not tried on the organiser's laptop. No accessibility checker run.

## Blocking items before submission

1. **Team and contact:** fill `TEAM` and `CONTACT` in `source/theme.py` with confirmed details and permission to be named (D4, E19), then rebuild.
2. **Ask the organiser:** submission deadline and file type, whether Q&A is inside the 3 minutes, whose laptop, video, screen ratio (rule 43, E27).
3. **Team confirms** no users, interviews, LOIs or partner talks exist outside the repo (E05).
4. **Remove the DRAFT tag** (`STATUS_LINE = ""` in `theme.py`) only after items 1 to 3, then rebuild with `python build_all.py`.

## Strongly advised

- Three timed rehearsals with the 11 slide changes, finishing under 2:50; ask a listener what they remember (rule 52).
- Prepare the answers in `STORYBOARD.md`, especially "Are you raising money?", "What do technology and industry partners mean for you?" and "Why not ChatGPT?".
- Add an app screen to slide 3 (`presentations/assets/app-screen.png`).
- Bring the PPTX and the PDF on a USB stick (rule 50).

---

# QA report v3 (superseded; the 4-slide deck is in the docs repository's history)

Date: 2026-12-10. Replaces v2 (same day). Status of the deck: **DRAFT, not ready for the event** (see "Blocking items"). All reviews below are **self-reviews by the author of the files** (rule 29). No outside expert, real audience or team member has reviewed them.

## What changed from v2

v2 was clear and honest but forgettable. v3 keeps every fact and label and changes the story:
- **Slide 1:** now the founder's reason, with one line to remember: "Most apps want more of your time. Yeni is built to leave you alone." Dark slide, 22 words.
- **Slide 2:** three big steps; the phone stays a labelled illustration (placeholder).
- **Slide 3:** four-step flow and one hero number (135 / 135).
- **Slide 4:** adds a labelled VISION column (expert routines, later a companion device).
- Rulebook v1.2 adds rule 52 (one repeatable idea). The export script no longer closes PowerPoint when another deck is open.

## Checks performed

| Check | How | Result |
| --- | --- | --- |
| Build reproducible | `build_all.py` run end to end after the deck was closed in PowerPoint | Pass: v3 PPTX, deck PDF (4 pages, fonts embedded), leave-behind and renders in `output/` |
| Every slide rendered and looked at | PowerPoint exported 4 PNGs; all 4 viewed in the scratchpad build and again in the final `output/` build | Pass after one fix: the slide 4 title wrapped into the column tags and was shortened |
| Public-use screen (rule 25) | Searched the final deck PDF, leave-behind PDF and Markdown for emails, keys, private paths, network setup, the book title, passwords | None found |
| Type floors (rule 12) | `qa_checks.py` | Slide 1 lines 50 pt; titles 36 pt; step heads 40 pt; body 20 to 28 pt; tags 14 to 16 pt; source line 18 pt |
| Contrast | `qa_checks.py`, including the dark slide 1 pairs | All 5.8:1 or higher (slide 1: 9.9:1 to 13.0:1) |
| Speaker notes (rule 37) | `qa_checks.py` | 4 to 5 lines per slide plus a sources line |
| Script length (rule 48) | Words counted from the notes, stage directions removed | 84, 65, 93, 103: 345 in all, about 2:40 at 130 words a minute |
| On-slide words (rule 13) | `qa_checks.py`, every label counted | 22, 79, 72, 70. Slide 2's phone illustration is about 40 of its words |
| Labels (rules 19, 35) | Visual | Illustration tag on slide 2; TODAY, NEXT and VISION are text tags; "No real users yet" on slide 4 |
| Leave-behind | Rebuilt, rendered, viewed | 2 A4 pages; new "Why we are building it" and "Where we are going (vision, not built)" sections |
| Fabrication screen | Every claim on the slides maps to a register ID | All map (E01 to E26). The founder's observation is marked as an observation, not research (E26) |
| Logo integrity | SHA-256 | Identical to the design-canvas original |

## Checks not performed (unverified)

- **No app screen.** The design screens are in a claude.ai folder that needs a sign-in, which the build browser did not have. Slide 2 keeps the labelled illustration.
- **No timed rehearsal and no real listener.** Rule 52's "what do you remember?" test has not been run.
- **The numbers were not re-run.** They come from `HANDOFF.md`, dated 2026-12-05.
- **Font:** Calibri; not tried on the organiser's laptop. The PDF embeds fonts.
- **Accessibility:** no screen reader or PowerPoint Accessibility Checker run.

## Blocking items before the event

1. **Presenter name and verified contact** on slide 4 and in the leave-behind (D4, E19).
2. **Ask the organiser:** whether Q&A is inside the 3 minutes, any slide limit, file type or deadline, whose laptop, whether video plays, whether there is a jury (rule 43, E24).
3. **Team confirms** no user interviews, trials or partner talks exist outside the repo (E05), and whether any hardware work has started (E26).
4. **Remove the DRAFT tag** (`STATUS_LINE = ""` in `theme.py`) only after items 1 to 3 are closed.

## Strongly advised

- Add one app screen to slide 2 (`presentations/assets/app-screen.png`, labelled APP DESIGN because the folder holds designs).
- Add the founder's "why me" moment if there is a true one (storyboard, "The founder's reason").
- Three timed rehearsals, finishing under 2:50. After one, ask a listener what they remember (rule 52).
- Re-run the real-model evals before quoting the numbers, or say "as of 5 December" aloud. This costs money, billed to the Anthropic API key, not the Claude subscription; get a cost estimate before running.
- Practise the hard-question answers in `STORYBOARD.md`, especially "Why not ChatGPT?", "Is this deeptech?" and "Isn't that three companies?".
- Bring the PPTX and the PDF on a USB stick (rule 50).

## Files

All under `presentations/events/ecosystem-connect/`. v2 is committed locally; v3 is not committed, pushed or sent.
