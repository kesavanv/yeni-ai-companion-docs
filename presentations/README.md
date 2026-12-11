# YENI presentations

The presentation system for YENI. Three instruction layers are kept apart so a change in one does not leak into the others.

| Layer | File | Holds |
| --- | --- | --- |
| A. Rules | [`YENI_PRESENTATION_RULEBOOK.md`](YENI_PRESENTATION_RULEBOOK.md) | Reusable rules for every deck type, split into mandatory safeguards [M] and default heuristics [D] |
| B. Identity | [`YENI_BRAND_GUIDELINES.md`](YENI_BRAND_GUIDELINES.md) | Logo, colour, type, tone, accessibility. Marked confirmed, adaptation or provisional |
| C. Event | `events/<event>/DECK_BRIEF.md` | One event's audience, objective, ask, scope and storyline |

## Events

| Event | Status | Start here |
| --- | --- | --- |
| Ignite Innovation 2026, Chennai, 13 Dec (folder `ecosystem-connect`) | DRAFT v4.1 (2026-12-10): 11-slide, 3-minute pitch in the organiser's format; team and contact are placeholders; blocking items in `QA_REPORT.md` | [`events/ecosystem-connect/DECK_BRIEF.md`](events/ecosystem-connect/DECK_BRIEF.md) |

Each event folder has `DECK_BRIEF.md`, `EVIDENCE_REGISTER.md`, `STORYBOARD.md`, `QA_REPORT.md`, `source/` (generation code and theme) and `output/` (PPTX, PDFs, leave-behind).

## Ignite Innovation 2026 deliverables (`events/ecosystem-connect/output/`)

| File | What |
| --- | --- |
| `YENI_Ignite_Innovation_2026_Deck.pptx` | Editable presenter deck: 11 slides in the organiser's order, the spoken script in the speaker notes |
| `YENI_Ignite_Innovation_2026_Deck.pdf` | PDF export of the deck, made by PowerPoint (bring it as a backup: fonts are embedded) |
| `YENI_Ignite_Innovation_2026_LeaveBehind.pdf` | Two-page leave-behind, readable without a presenter |
| `YENI_Ignite_Innovation_2026_LeaveBehind.md` | Editable Markdown source of the leave-behind |

The v1 deck (10 core and 5 appendix slides, for an assumed 20-minute talk) was removed on 2026-12-10. It is in the docs repository's history (commit `aca63a1`).
| `render/` | Slide PNGs used for visual checks (not deliverables) |

## Rebuild

Needs Windows, desktop PowerPoint, Microsoft Edge and Python 3.

```powershell
pip install python-pptx pillow
python presentations/events/ecosystem-connect/source/build_all.py
```

`export_deck.ps1` is run with a process-only execution-policy bypass because script execution is disabled by default on Windows. It only drives PowerPoint through COM.

Colours, font, sizes, the event name, the DRAFT tag, the team and contact placeholders (`TEAM`, `CONTACT`) and the slide 3 screenshot path live in `events/ecosystem-connect/source/theme.py`. To replace the slide 3 illustration, save the screen as `assets/app-screen.png`, set `SCREENSHOT_KIND` ("design" or "real") and `SCREENSHOT_LABEL`, and rebuild. To use the brand font, install Mukta and set `FONT = "Mukta"`, then rebuild and re-check overflow (Mukta is wider than Calibri).

## Starting a new event

1. Copy `events/ecosystem-connect/` to `events/<new-event>/` and clear `output/`.
2. Write the brief and a fresh evidence register. Do not reuse claims without re-checking them.
3. Follow the rulebook, section 8.

## Handling notes

- v1 is in commit `aca63a1`, v2 in the commit after it; v3 and v4.1 are not committed yet (v3's 4-slide deck was replaced by the v4.1 build). Nothing has been pushed or sent. Review before any external use.
- Never put book text, partner or reviewer identities, test user IDs, keys or internal setup details in a deck (rulebook rule 25).
- This folder lives in the docs repository (`yeni-ai-companion-docs`) only. Keep nothing from it in the code repository.
