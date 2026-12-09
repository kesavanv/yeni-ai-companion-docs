# Storyboard v2: Ignite Innovation 2026 (3-minute pitch)

v2, 2026-12-10. Replaces the v1 storyboard (10 core and 5 appendix slides for an assumed 20-minute talk). Brief: `DECK_BRIEF.md` v2. Rules: rulebook v1.1, rules 43 to 51.

Defaults applied (approved by the team on 2026-12-10): the ask is three introductions, with pre-seed after the pilot and no amount (D1); 4 core slides (D2); one product visual, no live demo (D3). Presenter and contact (D4) are still to confirm.

## Slides

| # | Action title | Audience question answered | Visual | Evidence | Time |
| --- | --- | --- | --- | --- | --- |
| 1 | Most of us know what to do. We just don't keep doing it. | Why should I care? | Big statement, one-line pitch, "our belief" tag | E01, E11 | 0:00 to 0:35 |
| 2 | Yeni suggests one small step. You decide. | What does it actually do? | Phone with the coaching moment, three steps beside it | E06, E07, E18, E25 | 0:35 to 1:15 |
| 3 | Code decides. AI only writes the words. | What is hard about this, and does it work? | Pipeline with CODE / AI / YOU labels, three proof numbers, one source line | E03, E07, E08, E16 | 1:15 to 2:05 |
| 4 | Built and tested. Next: a pilot with 10 to 20 people. | Where are you, and what do you want from me? | Stage strip (built, next, then), ask box, contact line | E02, E05, E06, E09, E10, E20 | 2:05 to 3:00 |

Title-only test (author only, not tested on a real listener, rule 29): "Most of us know what to do. We just don't keep doing it. Yeni suggests one small step. You decide. Code decides. AI only writes the words. Built and tested. Next: a pilot with 10 to 20 people." It reads as one story: problem, product, the different part, stage and ask.

## Spoken script (the speaker notes carry the same text)

About 130 words per minute (rule 48). Words in [brackets] are stage directions.

**Slide 1 (about 70 words).** [Raise your own hand.] Raise your hand if you started a healthy habit this year and dropped it within a month. Most of us know what to do: sleep earlier, walk more. The hard part is keeping it going on a busy Tuesday. That is our belief, and our pilot will test it. Yeni is an AI coach that helps working adults keep one small daily habit going.

**Slide 2 (about 85 words).** Here is how it works. Priya, a software engineer, tells Yeni she wants to sleep better. Yeni does not lecture her. It suggests one small step: phone charging outside the bedroom by 10:30, for five nights. Nothing changes until she taps Accept. Then, the next evening, one short nudge. And if it is late at night, or she has just been chatting, Yeni stays silent. Silence is a decision it makes on purpose.

**Slide 3 (about 105 words).** In a plain chatbot, the model decides everything. For personal health habits we wanted more care, so in Yeni, code decides and the AI only writes the words. Every message goes through a safety check first. If someone is in crisis, coaching stops and they are shown crisis help. The AI can propose a change, but it cannot save anything: rules check it, and the user accepts it. We test this hard. 135 of 135 crisis test cases went to the crisis path. In 51 test chats full of sensitive details, it remembered nothing it should not. These are our own synthetic tests, not real users.

**Slide 4 (about 90 words).** Where are we? The engine is built and tested, and we have an Android prototype. We have no real users yet; that is the next step. With one wellness partner, we want to run a pilot with 10 to 20 working adults, after a clinician reviews our safety wording. With pilot results, we will open pre-seed conversations. Today we are asking for three introductions: a wellness partner, an incubator and a clinical advisor. I am [name]. Please find me after the session. Thank you.

Total: about 330 words (counted from the speaker notes), about 2:30 at 130 words a minute. That leaves about 30 seconds for pauses and the hand-raise (rule 48: finish at 90 to 95 percent of the slot).

**If the slot is cut to 2 minutes:** drop slide 2 and say one line on slide 1 instead: "It suggests one small step, and nothing changes until you accept."

## Notes on the wording

- "Priya" is an illustrative persona, not a user (E25). Say "for example" if asked.
- "Zero rows left after erase" is on slide 3 but not in the spoken script, to save time. It is true in the team's automated tests (E16).
- Slide 2 shows a labelled illustration until a real screenshot is added (rule 35). To add one: save a phone screenshot of the chat screen (synthetic user only) as `presentations/assets/app-chat-screenshot.png`, set `SCREENSHOT_LABEL` in `source/theme.py` to the build and date, and rebuild.
- "0 of 53 reviewed", the evidence IDs and the architecture stay off the slides (rules 17 and 47). They are in the leave-behind and the answers below.

## Hard questions: 20-second answers (rule 49)

| Question | Answer (only what the register supports) |
| --- | --- |
| Why not just use ChatGPT? | A general chatbot decides everything inside the model. Ours puts rules in charge: a safety check first, rules decide when to speak, the user accepts every change, and memory is short facts you can see and delete. We have not benchmarked ourselves against any chatbot, so we do not claim to be better; we claim to be built differently. (E07, E08, E16) |
| Is this really deeptech? | The hard part is not the chat. It is a safety-first AI system for personal health habits, with test sets that must pass before any real user: 100% of crisis cases routed, zero memory leaks, zero rows after erase. (E03, E23) |
| What is the market size? | We have not sized it with a sourced figure yet, so we will not quote one. Our first market is working adults in India, through one wellness partner. (E10, E13) |
| Who pays? | Not decided. The person, the employer or the wellness partner could pay; the pilot is how we find out. (E13) |
| Is it safe? Is it medical? | It is wellness coaching, not treatment. Diagnosis, medicines, fasting, supplements and test results are out of scope. Our safety checks pass our own tests; a clinician has not reviewed the wording yet, and that review comes before the pilot. (E09, E15) |
| Where does the data go? | Storage is planned in Mumbai. Chat messages are processed by the AI provider in the United States, and the consent notice will say so. (E17) |
| Do you have users or revenue? | Not yet. A developer test has run; the pilot is next. (E05) |
| How big is the team? | [Presenter to answer from confirmed facts; E19 is not yet confirmed.] |

## Customer, user, buyer, payer

| Role | Who | Status |
| --- | --- | --- |
| End user | Working adult in India, 22 to 45 (to confirm), comfortable in English | Hypothesis |
| Channel | One wellness partner who invites its members | Planned, no partner named |
| Payer | Not decided | Unknown |
| Reviewers | Mental-health clinician, doctor, nutritionist, data-protection counsel | Needed, none engaged on record |
