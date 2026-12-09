# QA report: Ecosystem Connect

Date: 2026-12-09. Status of the deck: **DRAFT, not ready for submission** (see "Blocking items"). All reviews below are **self-reviews by the author of the files**. No outside expert, real audience or team member has reviewed them.

## Checks performed

| Check | How | Result |
| --- | --- | --- |
| Build reproducible | `source/build_all.py` run end to end after the last edit | Pass: PPTX, deck PDF, leave-behind PDF and Markdown regenerated |
| Every slide rendered and looked at | PowerPoint exported 15 PNGs; each viewed after the final build, except slides 1 to 5, 7 and 9 which were viewed in the previous build and then changed only by an unrelated edit (see note) | Pass after fixes below |
| Overflow, clipping, overlap | Visual inspection of the renders | Found and fixed: slide 6 band overlapped the footer; slide 8 "Channel" text overflowed its card; slide 11 caption touched the table. Re-rendered and rechecked |
| PDF checked, not just the PPTX | `pdfinfo`, `pdffonts`, `pdftotext` on the deck PDF | 15 pages; Calibri embedded; text is selectable (native, not flattened) |
| Leave-behind length | `pdfinfo` and visual check of both pages | 2 pages, A4. Page 2 is about half full |
| Type floors (rulebook rule 12) | `source/qa_checks.py` reads every run's size | Core slides: titles 32 pt (title slide 44 pt), body 24 pt, diagram and card labels 18 to 22 pt, status tags 14 pt, captions 18 pt, footers 12 pt. Appendix: 14 to 16 pt |
| Contrast | `qa_checks.py` computes WCAG ratios for every token pair used | All 6.0:1 or higher (ink on surface 13.0:1) |
| Speaker notes | `qa_checks.py` counts lines | Core slides have 3 to 5 note lines plus a sources line; appendix slides have a short reference note |
| Colour by tokens | Code review of `build_deck.py` | All colours and the font come from `theme.py` |
| Logo integrity | SHA-256 of the copied file compared with the design-canvas original | Identical (`24bf13a5...`) |
| Status not carried by colour alone | Visual | Every status has a text label |
| Title-only story | Read the ten core titles in order (storyboard) | Coherent. Author only |
| Public-use screen | Searched the deck and leave-behind text for emails, keys, paths, book title, author, partner names | None found. Names present: two team members, flagged "to confirm" |
| Fabrication screen | Each number and claim on core slides mapped to a register ID | All map (E01 to E23). No external statistics used |

Note on re-viewing: after the last full rebuild I re-viewed slides 6, 8, 10 and 11 and the leave-behind. Slides 1 to 5, 7, 9 and 12 to 15 were last viewed one build earlier; the only later changes were slide 6 text, slide 8 text, slide 10 contact size, slide 11 widths and the appendix capitalisation. Slide 12 was re-viewed after the capital letter fix. The public-use text scan (emails, keys, private paths, book title, author, publisher, Tailscale, placeholder user name) was run on the final deck PDF, leave-behind PDF and Markdown: no matches.

## Checks not performed (unverified)

- **No real person tested** the title-only story, the three-minute skim or the spoken delivery. No timing rehearsal was done; the 15-minute plan is an estimate from slide content.
- **Not opened in a second app.** The PPTX was opened and exported only by desktop PowerPoint (version 16.0). Keynote, Google Slides and PowerPoint on Mac were not tried.
- **Font fallback.** Calibri was used because Mukta (the brand font) is not installed here. The PPTX will render in Calibri on machines with Office. Layout with Mukta is untested and will need an overflow check.
- **Tests and evals not re-run.** The figures (2,030 tests, 135 of 135, 0 of 51, 21 of 22, 18 of 18) come from `HANDOFF.md` dated 2026-12-05. Node and Docker were not used. Re-run `pnpm test` and `pnpm eval:*` before presenting them as current.
- **Accessibility.** Reading order, alt text for the logo and contrast were checked by code or construction only. A screen reader and PowerPoint's Accessibility Checker were not run.
- **Hyperlinks:** none in the deck, so none to check. The leave-behind has none.
- **The 39 design artboards and the private Claude Design link were not opened.** No product screenshot or demo was produced.
- **No external research.** No web search was used.

## Findings against the criteria

| Criterion | Finding |
| --- | --- |
| Objective fit | Feedback and connections are central: slides 2, 3 and 10 are built around questions and introductions. No funding, valuation or exit content. |
| Factual traceability | Pass for the core slides. E05 (no user evidence) is an inference from absence and must be confirmed by the team. |
| Stage accuracy | Built and tested, prototype and planned are separated on slides 4, 5, 7 and 8 with text labels. "Built and tested" is defined on slide 5 as our own checks on synthetic data. |
| Healthcare credibility | AI drafts, code decides, the user accepts; crisis goes to human services; clinical review is shown as not yet done (0 of 53); no outcome or efficacy claim. Data location is stated with both halves (Mumbai storage, US processing). |
| Practicality of the ask | Three questions and four named introduction types. The contact line is blank. |
| Readability | Core slides carry more words than the 30-word target (see below). Type sizes meet the floors. |
| Visual density | Slides 3, 6 and 10 are the densest. Whitespace is acceptable in the renders. |

### Word counts versus the 30-word editing target

Counted from the file, including labels and status tags: slide 1: 46, 2: 51, 3: 80, 4: 70, 5: 65, 6: 84, 7: 75, 8: 72, 9: 50, 10: 79. Every slide is above 30. They are structured as short labels in diagrams, columns and rows rather than paragraphs, which the rulebook allows (rule 14), but slides 3, 6 and 10 could be trimmed by 15 to 20 words if the room is large. Trade-off accepted for this draft: the honesty qualifiers (for example "0 of 53 reviewed", "none engaged") are what make the deck credible.

### Layout variety

Core layouts in order: title, three cards, key statement, workflow, three columns, rows, three columns, timeline, two panels, question cards. No more than one repeat in a row. Slides 5 and 7 share the three-column layout but are separated by slide 6.

## Blocking items before submission

1. Event name, date, slot length and submission rules are unknown (brief, gap 1).
2. Presenter names, roles, contact details and permission to be named are unverified (E19). Slides 9, 10 and the leave-behind carry "to confirm" placeholders.
3. Team to confirm that no user interviews, trials or partner talks exist outside the repo (E05). If any exist, they should be added and the "no real users" wording rechecked.
4. Re-run the test suite and the real-model evals so the numbers are current, or say "as of 5 Dec" aloud.

## Non-blocking recommendations

- Add a short real demo (live or screen recording) of `yeni chat` or the Android app, with synthetic data and the build date. The repo holds no screenshots.
- Decide whether the team is comfortable showing "0 of 53 reviewed" publicly. It is true and credible, but it is also an admission. The deck relies on it.
- Install Mukta and rebuild to match the app's look.
- Request logo variants (one-colour, white) and decide on the tagline.
- Have a clinician and a wellness-sector contact read slides 4 to 7 for wording that overstates safety.
- Rehearse once with a timer. Slide 10 is meant to stay on screen during discussion.

## Files

All under `presentations/events/ecosystem-connect/output/`. Nothing was committed, pushed or sent. The folder was moved to the docs repository; the code repository has no presentation files.
