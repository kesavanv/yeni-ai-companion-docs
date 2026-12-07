---
type: daily-scrum
date: 2026-12-07
window: 2026-12-04 09:45 to 2026-12-07 10:00 IST
attendees: [Me, STK-08]
---

# Daily scrum 2026-12-07

Written about 10:00 IST. The window runs from the last note, over the weekend. Sessions are from this computer only.

## Kesavan
**Done**
- Merged the habit-drafting step (`kb activities`, pull request 87): the doctor picks items, reviews the drafted habits, and they go into the pack.
- Merged book knowledge in chat (pull requests 88 to 90): storage and loader, coach replies with sources, new safety judge and attribution eval; live evals passed on 5 December.
- Excel round trip passed on the newest sheet format (ACT-013); old synthetic and private count-check copies deleted (ACT-014).
- Added a `/land` command to merge tested pull requests; no change in screens or review notes in the three shared designs.

**Plan** (open next steps from `HANDOFF.md`, last updated 5 December)
- Send the external requests: doctor review, book permission, clinician, partner, Anthropic retention.
- Real book: send the medical sheet to the author's doctor, import it, then draft habits for 3 sample items.
- Then start pre-pilot stage 2; repeat the sheet test in Numbers only if the doctor may use it.

**Blockers**
- The weekly evals failed today on the new safety judge (`judge.v4`): one model call failed and 49 of 50 must-fail cases were caught; the other eval steps passed.

**Decisions**
None

**Actions**
None

## Mayilz
**Done**
- Brought the local code up to date with GitHub (pull requests 88 to 90, book knowledge in chat).
- Started a PMO sync (not finished when this note was written).

**Plan**
- Call Kesavan on the `REQUIREMENTS.md` gaps; Kesavan to update the living folder (carried over).
- Explore competitor features relevant to the pilot use case (carried over).
- Create the [event](https://www.instagram.com/p/DgK98qaJGJt/) deck (carried over).

**Blockers**
- No forecast date: three post-pilot items, tester start date and target date are open (carried over).
- This computer has no Node.js or pnpm, so the code cannot be built or tested here (install put off).

**Decisions**
None

**Actions**
None

## Due actions (to pick up at the end of the scrum)
No due dates are set in the register. These are the open actions closest to today's plan and blockers.

| ID | Action | Owner | Due | Status |
| --- | --- | --- | --- | --- |
| ACT-012 | Re-run evals and fix the failing output-judge gate | TBC | TBC | open |
| ACT-001 | Get written permission for the book | Me | TBC | waiting |
| ACT-002 | Engage a mental-health clinician for safety wording | Me | TBC | open |
| ACT-003 | Decide who reviews the extracted book knowledge | Me | TBC | open |
| ACT-014 | Delete the private count-check copy (handoff says deleted) | Kesavan (TBC) | TBC | open |
