# QA report v2: Ignite Innovation 2026 (3-minute pitch)

Date: 2026-12-10. Replaces the v1 report (10-slide deck for an assumed 20-minute talk). Status of the deck: **DRAFT, not ready for the event** (see "Blocking items"). All reviews below are **self-reviews by the author of the files** (rule 29). No outside expert, real audience or team member has reviewed them.

## What was built

- `output/YENI_Ignite_Innovation_2026_Deck.pptx`: 4 slides, editable, the spoken script in the speaker notes.
- `output/YENI_Ignite_Innovation_2026_Deck.pdf`: PowerPoint export, 4 pages.
- `output/YENI_Ignite_Innovation_2026_LeaveBehind.pdf` and `.md`: 2 A4 pages.
- Rulebook v1.1 (rules 43 to 51) applied. Storyboard v2 has the script and the hard-question answers.

## Checks performed

| Check | How | Result |
| --- | --- | --- |
| Build reproducible | `build_deck.py`, `export_deck.ps1`, `build_leavebehind.py`, `qa_checks.py` run after the last edit | Pass |
| Every slide rendered and looked at | PowerPoint exported 4 PNGs; all 4 viewed after the final build | Pass after fixes below |
| Overflow, clipping, orphans | Visual inspection | Found and fixed: one-word last lines on slide 1 (pitch line), slide 3 (source line) and slide 4 (ask box); uneven gap under the slide 4 title. Re-rendered and rechecked |
| PDF checked, not just the PPTX | `pdfinfo`, `pdffonts` | Deck 4 pages, leave-behind 2 pages; Calibri embedded; text selectable |
| Type floors (rule 12) | `qa_checks.py` | Titles 36 pt (slide 1 statement 54 pt), body 20 to 28 pt, phone and diagram labels 18 to 20 pt, CODE / AI / YOU tags and status tags 14 pt, source line 18 pt |
| Contrast | `qa_checks.py` (WCAG ratios for every token pair) | All 5.8:1 or higher |
| Speaker notes (rule 37) | `qa_checks.py` | 4 to 5 lines per slide plus a sources line |
| Script length (rule 48) | Words counted from the notes, stage directions removed | 64, 73, 106, 84 words: 327 in all, about 2:30 at 130 words a minute |
| Internal IDs off live slides (rule 17) | Visual | No evidence IDs or footers on slides; IDs are in notes and the leave-behind |
| Stage said once (rule 47) | Visual | "No real users yet" on slide 4; "not real users" on the slide 3 source line, because it qualifies the numbers there (rule 18) |
| Illustration labelled (rule 35) | Visual | Slide 2 tag reads "ILLUSTRATION, NOT A SCREENSHOT"; the persona is marked illustrative in notes (E25) |
| Status not carried by colour alone | Visual | Flow boxes carry CODE / AI / YOU text tags; stage columns carry text pills |
| Logo integrity | SHA-256 against the design-canvas original | Identical (`24bf13a5...`) |
| Public-use screen (rule 25) | Searched the deck PDF, leave-behind PDF and Markdown for emails, keys, private paths, network setup, the book title, passwords | None found. The leave-behind still names two team members, flagged "to confirm" |
| Fabrication screen | Every number and claim on the 4 slides maps to a register ID | All map (E01 to E25). No outside statistics used |

## Checks not performed (unverified)

- **No timed rehearsal and no real listener.** The 2:30 estimate is a word count. The title-only test was read by the author only.
- **The numbers were not re-run.** 135 of 135, 0 of 51 and the erase test come from `HANDOFF.md` dated 2026-12-05. Node and Docker were not available in this session.
- **No real screenshot.** The app could not be run here (no Docker, Node or Android tools). Slide 2 is a labelled illustration.
- **Font.** Calibri, because Mukta is not installed. Not tried on the organiser's laptop. The PDF embeds the fonts.
- **Not opened in a second app** (Keynote, Google Slides, PowerPoint on Mac).
- **Accessibility.** No screen reader and no PowerPoint Accessibility Checker run.

## Word counts versus the 30-word target (rule 13)

Slide 1: 36, 2: 88, 3: 86, 4: 77, counting every label. Slide 2's phone illustration accounts for about 40 of its words, and slide 3's CODE / AI / YOU tags and flow labels for about 25. Each slide's main message is one title and one visual, so the trade-off is accepted. Slide 4 could lose the "THEN" column if the room feels crowded.

## Blocking items before the event

1. **Presenter name and verified contact** on slide 4 and in the leave-behind (D4, E19). Today they are placeholders.
2. **Ask the organiser:** is Q&A inside the 3 minutes, is there a slide limit, file type or deadline, whose laptop, can a video play, is there a jury (rule 43, E24).
3. **Team confirms** no user interviews, trials or partner talks exist outside the repo (E05).
4. **Real screenshot** for slide 2 (D3): a phone screenshot of the chat screen with a synthetic user, saved as `presentations/assets/app-chat-screenshot.png`, with the build and date in `SCREENSHOT_LABEL`. Then rebuild. Without it, the illustration stays and is labelled.
5. **Remove the DRAFT tag** (`STATUS_LINE = ""` in `theme.py`) only after items 1 to 4 are closed.

## Strongly advised

- Three timed rehearsals, finishing under 2:50 (rule 48).
- Re-run the real-model evals before quoting the numbers, or say "as of 5 December" aloud (this costs money, billed to the Anthropic API key, not the Claude subscription; get a cost estimate before running).
- Practise the eight hard-question answers in `STORYBOARD.md`, especially "Why not ChatGPT?" and "Is this deeptech?".
- Bring the PPTX and the PDF on a USB stick, and the leave-behind printed or as a link (rule 50).

## Files

All under `presentations/events/ecosystem-connect/`. The v1 outputs were removed (they are in commit `aca63a1`). v2 is committed locally; nothing was pushed or sent.
