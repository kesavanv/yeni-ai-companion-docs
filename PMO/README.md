# PMO

Project management for Yeni, kept as Markdown in the repo. One person drives it; stakeholders vary by meeting. This folder holds the plan, the meeting record and the registers. It does not hold product requirements, business rules or review status: those stay in `Docs/living/` and the PMO links to them.

## Principles

1. **One file per event, one living register per topic.** Meeting notes are dated and never rewritten afterwards. Actions, decisions, risks, dependencies and stakeholders live in the registers.
2. **Stable IDs, never renumbered.** `ACT-`, `DEC-`, `RSK-`, `DEP-`, `STK-`. A meeting note links to the IDs it created or changed.
3. **Objective and expected outcomes are written before the meeting.** After it, the note records what was achieved against them.
4. **The LLM drafts, the owner approves.** The skills below propose register changes as a diff. Nothing is written to a register, committed or sent to anyone until the owner agrees.
5. **Link, do not duplicate.** A decision that changes a requirement gets a `DEC-` row here and a change-log row in `Docs/living/REQUIREMENTS.md`, in the same change.
6. **No personal data or message text.** Use roles or first names. Never paste real user conversations, contact details or credentials. Raw transcripts are not committed (use the git-ignored `Docs/PMO/_raw/`).
7. **Folders under `Docs/` starting with `M_` are out of scope.** The PMO skills do not read them as sources, raise findings from them or count their IDs.

## Layout

```
Docs/PMO/
  README.md
  templates/
    daily-scrum.md        planning.md        review-demo.md
    retro.md              adhoc-meeting.md   weekly-status.md
  meetings/YYYY/MM/       YYYY-MM-DD-<type>-<topic>.md
  registers/
    ACTIONS.md   DECISIONS.md   RISKS.md   DEPENDENCIES.md   STAKEHOLDERS.md
  status/                 YYYY-Www.md  (weekly status)
  roadmap/SLICES.md       slice status and gate evidence
  plans/                  INPUTS, BUILD_PLAN, WBS, ESTIMATE, ROADMAP, sprints/, weekly/, daily/ (created by /pmo-plan)
  _raw/                   git-ignored: transcripts, voice-to-text dumps
  CHANGELOG.md            sync versions and source fingerprints (created by the first /pmo-sync)
  archive/                previous copies of files changed by /pmo-sync
```

## Cadence

| When | What | Template | Output |
| --- | --- | --- | --- |
| Daily | Scrum or daily log (solo: three lines; with others: full note) | `daily-scrum.md` | `meetings/` note; actions and blockers to registers |
| Start of a slice or sprint | Planning | `planning.md` | Scope, expected outcomes, risks |
| End of a slice or sprint | Review or demo | `review-demo.md` | Outcomes vs gate, feedback, decisions |
| End of a slice or sprint | Retro | `retro.md` | Changes to try, actions |
| As needed | Stakeholder or ad hoc meeting | `adhoc-meeting.md` | Decisions, asks, commitments |
| Weekly (Friday) | Status roll-up | `weekly-status.md` | `status/YYYY-Www.md` |

## Workflow with the LLM

1. **Prepare**: `/pmo-prep <meeting type and topic>` creates the note from the template, fills the audience brief, the open items for those attendees and the git and PR activity since the last meeting, and proposes an objective and expected outcomes.
2. **Capture**: paste or type raw notes into the note's `## Raw notes` section (or point to a file in `_raw/`).
3. **Process**: `/pmo-process <note>` structures the notes, checks expected against achieved, extracts decisions, actions and risks, shows the proposed register changes, and drafts a follow-up message. You approve; it then updates the registers.
4. **Daily**: `/pmo-daily` drafts today's scrum from git activity, due actions and open blockers.
5. **Weekly**: `/pmo-weekly` writes the status note and runs a hygiene pass (overdue actions, actions with no owner, stale risks, waiting-on items to chase).
6. **Sync**: `/pmo-sync` compares the whole repository (Business Analysis, `Docs/`, code, pull requests) with the PMO files and shows a proposed diff. After approval it applies it as a new version, with a change history in each changed file, `CHANGELOG.md` and a copy of the previous file in `archive/`. `/pmo-sync report only` changes nothing.
7. **Plan**: `/pmo-plan <mode>` (`intake`, `build-plan`, `wbs`, `estimate`, `roadmap`, `sprint`, `weekly`, `daily`, `replan`, `all`) builds the delivery plan from the inputs you give: phases with exit gates, WBS, three-point estimates with a visible buffer and P50/P80 dates, roadmap, and sprint, weekly and daily plans. Files go in `plans/` as new versions, the previous copy in `archive/`. Register changes are proposed as a diff for your approval.

The skills are personal skills in `~/.claude/skills/`, not in this repository. They work to the expert standard in `~/.claude/skills/pmo-sync/EXPERT_STANDARD.md`: Product Management Consultant level, covering product, program, project, delivery, scrum and management consulting roles.

## Register conventions

- Dates are ISO (`2026-11-24`). Status values are listed at the top of each register.
- Owner is a name or `STK-` ID. Default owner for the builder's own work is `Me`.
- Every row has a `Source` column linking the meeting note (or document) that created it.
- Closing an item: set the status, fill `Closed`, add one line of outcome. Do not delete rows.

## What stays outside the PMO

| Topic | Lives in |
| --- | --- |
| Requirements and their status | `Docs/living/REQUIREMENTS.md` |
| Business rules and definitions | `Docs/living/BUSINESS_RULES.md` |
| Clinician and legal review status | `Docs/living/REVIEWS.md` |
| Product backlog and discovery record | `Docs/Business Analysis/` |
| Build plan and design | `Docs/Build Architecture & Incremental Plan.md`, `README.md` roadmap |
| Product and strategy decisions (pitch work) | `Docs/M_PROJECT_CONTEXT/DECISIONS.md` (ignored by the PMO skills) |
| Session handoff for development | `HANDOFF.md` |

## Change history

Newest first. Earlier entries are kept.

| Version | Date | Change | Instruction (who, when) |
| --- | --- | --- | --- |
| v3 | 2026-12-07 | Corrected where the PMO skills live. | "Apply all" (Mayilz, 2026-12-07) |
| v1 (edit, not a sync) | 2026-12-02 | Added `/pmo-plan` to the workflow and the `plans/` folder to the layout. | "Yes, add it" (Mayilz, 2026-12-02) |
| v1 (edit, not a sync) | 2026-11-27 | Added the expert standard line under the workflow. | "The expertise should be more of a Product Management Consultant level" (Mayilz, 2026-11-27) |
| v1 | 2026-11-26 | Added the `M_` folder rule, the Business Analysis row and the `/pmo-sync` layout and workflow lines. | "So gohead and update the relavent files in the PMO folder" (Mayilz, 2026-11-26) |
