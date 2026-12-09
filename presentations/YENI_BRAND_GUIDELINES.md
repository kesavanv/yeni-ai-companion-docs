# YENI brand guidelines (for presentations)

Layer B: visual and verbal identity for large-screen and print use. It evolves as brand inputs arrive. It holds no event facts.

Version 0.1, 2026-12-09.

## How each item is marked

- **Confirmed:** taken from the mobile design system the team uses. It is the only brand input found.
- **Adaptation:** a choice made for slides and print because a phone screen differs from a slide. Proposed here, not brand-approved.
- **Provisional:** a placeholder awaiting brand input.

**Approval status of the source.** `Docs/design/canvas/SOURCE.md` records that the design direction "Quiet morning" was recommended and chosen for the app (design system `Yeni` version 1, canvas version `1795540606-8488`, imported 2026-11-24). There is no separate brand-approval record. Treat the tokens as confirmed for the app and for consistent presentations, and ask the team whether they are final brand.

## 1. Logo

| Item | Value | Mark |
| --- | --- | --- |
| File | `presentations/assets/yeni-logo.png` (copy of `Docs/design/canvas/assets/yeni-logo.png` in the code repo, SHA-256 `24bf13a5...`), 1389 x 510 px, transparent background | Confirmed |
| Form | Wordmark "YENI": letters Y, N, I in logo blue; the E is three stacked rungs in moss over lime ("ladder") | Confirmed |
| Colours | Blue `#05668D`, moss `#679436`, lime `#A5BE00` | Confirmed |
| Tagline | The design tokens mention a "Ladder of Life" tagline in `#427AA1`. The logo file has no tagline. Do not use the tagline until the team confirms it | Provisional |
| Placement on slides | Title slide and closing slide, top left, at least 2.2 in wide. Not on every slide; a small mark on appendix slides is allowed | Adaptation |
| Clear space | At least one rung height (about 10% of logo height) on all sides | Adaptation |
| Do not | Recolour, stretch, add effects, place on busy images, or set text in the moss or lime (they are for the logo and reached-state graphics only) | Confirmed (token usage notes) |
| Missing | No one-colour, white or dark-background variant, no favicon or small-size variant. Request these | Provisional |

## 2. Colour

From `Docs/design/canvas/ds/yeni/tokens.json` (light theme). Slides use the light theme.

| Role | Token | Hex | Use on slides | Mark |
| --- | --- | --- | --- | --- |
| Slide background | surface | `#F7F8F3` | All slide backgrounds | Confirmed |
| Card | surface-raised | `#FFFFFF` | Cards, tables | Confirmed |
| Quiet panel | surface-sunken | `#EAEEE5` | Planned or unreached items, table header rows | Confirmed |
| Text | ink | `#12303D` | Titles and body | Confirmed |
| Secondary text | ink-muted | `#4D626C` | Footers, notes lines | Confirmed |
| Hairline | line | `#D5DCD6` | Dividers | Confirmed |
| Control edge | line-strong | `#7D8F96` | Outlines of planned items | Confirmed |
| Primary | primary | `#05668D` | Key shapes, links, emphasis | Confirmed |
| Primary soft | primary-soft | `#DCEDF3` | Highlight panels | Confirmed |
| On primary soft | on-primary-soft | `#044E6C` | Text on primary-soft | Confirmed |
| Growth | growth | `#466B1F` | "Built and tested" state | Confirmed |
| Growth soft | growth-soft | `#E6EFD8` | Fill behind growth items | Confirmed |
| On growth soft | on-growth-soft | `#3B5C18` | Text on growth-soft | Confirmed |
| Danger | danger | `#B3261E` | Not used in decks (reserved for destructive actions in the app; never for a missed habit) | Confirmed |

**Two main colours:** blue (primary) and green (growth), plus neutrals.
**Status colours on slides (Adaptation):** Built and tested = green; Prototype = blue; Planned = grey outline on the sunken panel; Unknown = grey. Every status also carries a text label, never colour alone.

## 3. Typography

| Item | Value | Mark |
| --- | --- | --- |
| Brand family | Mukta (Latin and Devanagari), weights 400, 600, 800; stack `"Mukta", "Mukta Devanagari", system-ui, sans-serif` | Confirmed |
| Mobile scale | display 40, title 28, heading 20, body-lg 18, body 16, label 14, caption 13 px | Confirmed (mobile only) |
| Slide scale | Title 32 pt bold, body 24 pt, diagram label 18 to 20 pt, footer 12 pt. Do not inherit mobile sizes | Adaptation |
| Font used in the files today | Calibri (installed with Office on Windows and Mac) | Provisional |
| Why | Mukta is not installed on the build machine, and fetching it was not done without permission. PowerPoint would silently substitute it on other machines | Note |
| To switch | Install Mukta (SIL Open Font License; the app already uses it through `@expo-google-fonts/mukta`), set `FONT = "Mukta"` in `presentations/events/ecosystem-connect/source/theme.py`, rebuild and re-render. Mukta is wider than Calibri: re-check overflow | Procedure |

## 4. Spacing, shape and hierarchy

| Item | Value | Mark |
| --- | --- | --- |
| Radii | cards 14 px, buttons 8 px, badges 4 px, logo rungs square (0) | Confirmed |
| Slide margins | 0.6 in left and right, 0.45 in top, 0.5 in bottom | Adaptation |
| Gaps | 0.2 in between related items, 0.35 in between groups | Adaptation |
| Hierarchy | One title, one main visual or statement, one accent colour per slide | Adaptation |
| Rungs motif | Square, flat, stacked bars echo the logo. Use sparingly as a progress or milestone device | Adaptation |

## 5. Icons, illustration, charts, diagrams

| Item | Guidance | Mark |
| --- | --- | --- |
| Icons | No icon set confirmed for decks. The app's design system has its own icon font that was not copied. Use text labels and simple native shapes until one is chosen | Provisional |
| Illustration | None approved. Do not use stock or generated people imagery | Provisional |
| Charts | Real data only. Blue for the main series, green for completed or positive, grey for the rest. Label directly, no legend where avoidable | Adaptation |
| Diagrams | Native boxes and arrows, 18 pt or larger labels, one flow direction (left to right), status labels as text | Adaptation |
| Rungs | Square progress rungs from the logo may show milestones. Never use them for invented percentages | Adaptation |

## 6. Product screenshots and mock-ups

- Real screenshots: crop to the phone screen, show the build name and date in the caption, no personal data, use synthetic users only.
- Design mock-ups (from the Claude Design canvas) are labelled "Design concept, not built".
- None is used in the current deck: the repo has no screenshots (see the QA report).
- The sample name "Lakshmi" on two design screens is invented placeholder copy. Do not present it as a user.

## 7. Tone of voice

Taken from the product rules and `Docs/design/claude-design-prompt.md` (not re-read in full) and the product principles in `README.md`.

- Coach, not companion. Calm, plain, respectful, never shaming. "Missed" is not a failure.
- Plain English. Short sentences. No hype, no medical claims, no "revolutionary".
- Wellness coaching, not treatment. Never promise health outcomes.
- State limits first. Say "tested on synthetic data" before "works".
- Do not use words with unearned authority: validated, proven, clinical, safe (unqualified), compliant.

## 8. Accessibility and contrast

- Body text contrast at least 4.5:1, large text (24 pt and above) at least 3:1. Computed with `source/qa_checks.py` on 2026-12-09: ink on surface 13.0:1, ink-muted on surface 6.0:1, white on primary 6.4:1, on-primary-soft on primary-soft 7.5:1, on-growth-soft on growth-soft 6.5:1, white on growth 6.2:1. All pass.
- Do not use moss `#679436` or lime `#A5BE00` for text.
- No information by colour alone: status always has a label.
- Add alt text to logo and any image. Keep reading order logical (title first).
- Minimum sizes: see the rulebook, rule 12.

## 9. Theme tokens in code

All colours, font, sizes and spacing for the Ecosystem Connect deck are in `presentations/events/ecosystem-connect/source/theme.py`. Change brand values there once; rebuild with `build_all.py`. Do not hand-set colours on slides.

## 10. Open brand inputs wanted

1. Is the token set final brand, or app-only?
2. Logo variants: one-colour, white, small size; the tagline decision.
3. A presentation icon set or "no icons" decision.
4. Mukta installed on presenter machines, or Calibri accepted for decks.
5. Approved short company description and boilerplate.
