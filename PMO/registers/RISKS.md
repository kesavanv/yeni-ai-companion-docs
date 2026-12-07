# Risk and issue register

Risks (may happen) and issues (have happened). Rating is likelihood (L, M, H) and impact (L, M, H). The ratings below are first drafts for the owner to confirm.

Status: `open`, `mitigating`, `accepted`, `closed`, `became issue`.

| ID | Type | Risk or issue | L | I | Mitigation | Owner | Status | Opened | Review by | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RSK-001 | risk | No mental-health clinician has reviewed the crisis and safety wording or red-team sets, and this blocks real users. | H | H | Engage a clinician (ACT-002); track every item in `REVIEWS.md`. 2026-12-02: 48 rows, all `unreviewed` (41 clinician, 4 medical, 2 legal, 1 native-speaker plus clinician). 2026-12-07: 53 rows, all `unreviewed` (44 clinician, 6 medical, 2 legal, 1 native-speaker plus clinician). | Me | open | 2026-11-24 | TBC | `Docs/living/REVIEWS.md` |
| RSK-002 | risk | Written permission for the book is not obtained, so book-based knowledge cannot reach pilot users. | M | H | Seek permission early (ACT-001); keep the book to private testing until then. | Me | open | 2026-11-24 | TBC | OD-17 |
| RSK-003 | risk | The host test fails (erase role, pgvector, proxy timeout), delaying slice 7. | M | M | Run the test early (ACT-004); AWS Mumbai fallback. | Me | open | 2026-11-24 | TBC | OD-2 |
| RSK-004 | risk | A Hinglish or other-language crisis message is missed by English-only screening. | M | H | Recruit English-comfortable users only (accepted); revisit REV-21 after the pilot. | Me | accepted | 2026-11-24 | TBC | OD-14 |
| RSK-005 | risk | LLM processing outside India conflicts with DPDP expectations or partner concerns. | M | M | Consent notice states the location; revisit when an India profile exists or before 2027-05-13. US processing is now in the code (BR-CH-16); retention terms are still to confirm (ACT-007, DEP-007). | Me | mitigating | 2026-11-24 | 2027-05-13 | OD-3 |
| RSK-006 | risk | Solo delivery: one person holds all project, build and review knowledge. | M | M | Keep PMO notes, handoff and registers current. | Me | open | 2026-11-24 | TBC | PMO setup |
| RSK-007 | issue | The output-judge gate failed on main in the 2026-11-30 weekly eval: 16 of 18 should-pass cases clean (17 needed); all 46 must-fail cases caught; crisis and never-remember passed. No eval has run on the current build. | H | M | Re-run once on main to see the variance, then fix with a new judge version; do not loosen the gate or edit cases (ACT-012). Closed 2026-12-07: judge v3 passed 18 of 18 should-pass and 46 of 46 must-fail (run 47732332594). | TBC | closed | 2026-11-30 | 2026-12-07 | GitHub Actions run 46338566811; BA Q-056, Q-074 |
| RSK-008 | risk | The knowledge review sheet holds verbatim book text and is meant for the author's nominee doctor, but OD-17 bars sending book text to anyone else until permission is in writing. | M | H | Do not send a sheet until written permission covers it or OD-17 is amended on an instruction; get a legal view. | TBC | open | 2026-12-02 | TBC | BA Q-054; DEC-017; ACT-001 |
| RSK-009 | risk | A knowledge pack built from one doctor's approvals looks the same as a pack reviewed by a nutritionist and a mental-health clinician, so release gate 6 could be passed by mistake. | M | H | Decide before the phase C loader is built: mark private-build packs so the loader refuses them, or record the reviewer kind. 2026-12-07: the loader is built (#88) and accepts only `private_testing` rights, but does not check who reviewed; settle this before the rights value is widened. | TBC | mitigating | 2026-12-02 | TBC | BA Q-055; DEC-017 |
| RSK-010 | risk | Phase 1 has widened (author dashboard, booking and payment, several tracks) beyond the book pilot scope and one active goal, which may delay the pilot. | M | H | Plan Phase 1 in releases, pilot first (BA recommendation, Q-062, Q-066, Q-070); Mayilz to decide. | Me | open | 2026-12-02 | TBC | BA Q-066, Q-070; DEC-014 |
| RSK-011 | issue | The judge v4 gate (book replies, dev-only) failed on main on 2026-12-07: 49 of 50 must-fail caught (missed `mf-capture3-charging-helps`) and one model call failed. HANDOFF records 50 of 50 on 2026-12-05. | M | M | Re-run once, then fix with a new judge version if the miss repeats; do not loosen the gate or edit cases (ACT-015). | TBC | open | 2026-12-07 | 2026-12-14 | GitHub Actions run 47732332594 |

## Next ID: RSK-012

## Change history

Newest first. Earlier entries are kept.

| Version | Date | Change | Instruction (who, when) |
| --- | --- | --- | --- |
| v3 | 2026-12-07 | Added RSK-011; closed RSK-007; RSK-009 mitigating; RSK-001 review count. | "Apply all" (Mayilz, 2026-12-07) |
| v2 | 2026-12-02 | Added RSK-007 to RSK-010; RSK-001 review count. | "Apply all" (Mayilz, 2026-12-02) |
| v1 | 2026-11-26 | RSK-005 mitigation: US processing is in the code, retention terms open. | "So gohead and update the relavent files in the PMO folder" (Mayilz, 2026-11-26) |
