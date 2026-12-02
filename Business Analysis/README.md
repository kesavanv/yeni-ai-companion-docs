# Business Analysis

The overall product backlog and product discovery record (Business Analyst and Product Owner work): what was asked, by whom, and how far it has got. Kept up to date from `Docs/PMO/` and the rest of the repository.

`Docs/living/REQUIREMENTS.md` is the build authority. It is not edited from here until approvals and the way forward are settled and Mayilz or Kesavan instructs it (decision Q-001, 2026-11-25).

## Current documents

| Document | Version | Date | File |
| --- | --- | --- | --- |
| Traceability register | v19 | 2026-12-02 | [Register](RTM/RTM_Register_v19_2026-12-02.md) |
| Excel review copy | v19 | 2026-12-02 | [Workbook](RTM/RTM_Review_v19_2026-12-02.xlsx) |
| Handbook | v12 | 2026-12-01 | [Handbook](RTM/RTM_Handbook_v12_2026-12-01.md) |
| Prompts | v4 | 2026-11-27 | [Prompts](RTM/RTM_Prompts_v4_2026-11-27.md) |
| Blank register template | v6 | 2026-11-29 | [Template](RTM/RTM_Register_Template_v6_2026-11-29.md) |
| UC1 Book routine journey | v8 | 2026-12-01 | [UC1](<UC1 Book routine journey_v8_2026-12-01.md>) |
| Team meeting inputs of 2026-11-30 (source, never edited) | v1 | 2026-12-01 | [Meeting inputs](<Team meeting inputs 2026-11-30_v1_2026-12-01.md>) |
| Kesavan's strategy response (source, never edited) | v1 | 2026-11-27 | [My thoughts](<My thoughts on our Solution_v1_2026-11-27.md>) |
| Use case discussion (source of UC1 to UC3) | — | 2026-11-25 | [Discussion](<Yeni_SuperApp_3 Business requirement - use case Discussion_2026-11-25.md>) |

Older versions are in [RTM/archive](RTM/archive/) and [archive](archive/). v1 is the original template with fictional data.

## Reviews

Critiques from `/ba-critique`. A report is advice and records no requirement.

| Document reviewed | Version | Date | Verdict | File |
| --- | --- | --- | --- | --- |
| Kesavan's documents: differences file by file, in plain language (for discussion with Kesavan) | v2 | 2026-12-01 | Proceed with changes | [Review](Reviews/Review_Kesavan_documents_gap_analysis_v2_2026-12-01.md) |
| Kesavan's documents: gap analysis (design documents, PRD, proposal, living, superpowers, design, pre-pilot) | v1 | 2026-12-01 | Proceed with changes | [Review](Reviews/Review_Kesavan_documents_gap_analysis_v1_2026-12-01.md) |
| My thoughts on our Solution (from Kesavan) | v2 | 2026-11-27 | Proceed with changes | [Review](Reviews/Review_My_thoughts_on_our_Solution_v2_2026-11-27.md) |
| My thoughts on our Solution (from Kesavan) | v1 | 2026-11-27 | Proceed with changes | [Review](Reviews/Review_My_thoughts_on_our_Solution_v1_2026-11-27.md) |

## Updating

| You want to | In Claude Code |
| --- | --- |
| Add or change a requirement | `/ba-intake` |
| Sync with the whole repository | `/ba-sync` |
| Record testing | `/ba-test` |
| Critique a document and show gaps, decisions and recommendations (the register is not changed) | `/ba-critique` |

Names are `<title>_v<N>_<YYYY-MM-DD>.<ext>`. A new version bumps the number and date, records what changed and the instruction behind it near the top of the file, keeping earlier entries, and moves the old file to `archive/` unchanged.

## Version log

Newest first.

| Date | Change | Instruction (who, when) |
| --- | --- | --- |
| 2026-12-02 | v19 of register and Excel: synced with #81 (knowledge build A5b: kb pack, external REVIEWS targets, kb eval extract). Runs on build 9b47288; TC-040 to TC-043 added; SUB-161 Done; Q-055 left open; Q-074 added (weekly evals not run on the new build). UC1 journey v8 unchanged. | "/ba-sync" (Mayilz, chat, 2026-12-02) |
| 2026-12-01 | Gap analysis v2: rewritten in plain language and organised file by file; v1 kept. Register, UC1 journey, handbook and Excel unchanged. | "I tried to read your report on gap analysis its a bit complex for me to understand .." (Mayilz, chat, 2026-12-01) |
| 2026-12-01 | Gap analysis v1 of Kesavan's documents added under Reviews. Register, UC1 journey, handbook and Excel unchanged. | "could you do a gap analysis with all the from Kesavan docs" (Mayilz, chat, 2026-12-01) |
| 2026-12-01 | Handbook v12: matrix rows of the Excel copy are coloured by the requirement's phase. | "Later phase items can be marked as the entire row in a different colour .." (Mayilz, chat, 2026-12-01) |
| 2026-12-01 | v18 of register and Excel, UC1 journey v8, meeting inputs v1: routine library, one Phase 1 routine, essential personalisation, author share, marketplace, online-only Phase 1 and offline use in Phase 2. | "Update all of these to all relevant files in the BA folder." Team meeting of 2026-11-30 (Mayilz, chat, 2026-12-01) |
| 2026-12-01 | v17 of register and Excel, UC1 journey v7: REQ-004 and REQ-023 placed in Later; Q-065 closed. | "Both Later" (REQ-004 and REQ-023 phase; Mayilz, chat, 2026-12-01) |
| 2026-12-01 | v16 of register and Excel, handbook v11, UC1 journey v6: Business needs review applied (decisions, wording, phases), accountability partner back in UC1, duplicate and dropped rows struck through and later-phase rows coloured in Excel. | "I have update the Business need sheet in the RTM master backlog register. Based on that I want you to update the whole RTM register and relevant files in the BA folder. While updating the wording .. dont remove the original source wording. Also for the lines where its marked as duplicate or dropped you can strike it out and keep it there .. Later phase items can be marked as the entire row in a different colour .." (Mayilz, chat, 2026-12-01) |
| 2026-11-30 | v15 of register and Excel, UC1 journey v5: synced with pull requests #74 to #80 (knowledge build A2 to A5a), runs on build a035e99 including a failed weekly judge eval, and open points Q-054 to Q-056. | "/ba-sync" (Mayilz, chat, 2026-11-30) |
| 2026-11-29 | v14 of register and Excel, handbook v10, template v6: review columns split into decision, wording, phase and note; Q-053 closed. | "Yes add them" (review columns), "Safety gates can't move to a later phase  -- agreed" (Mayilz, chat, 2026-11-29) |
| 2026-11-29 | v13 of register and Excel, handbook v9: upstream ID columns on the Excel sheets. No requirement or link changed. | "Yes, add them" (upstream ID columns in the Excel sheets; Mayilz, chat, 2026-11-29) |
| 2026-11-27 | v12 of register and Excel, UC1 journey v4, Kesavan's document saved as a source and review v2. | "Some of the information from the mythoughts file may be relevant to overall product implementation like security/architecture/environment etc .. which is mainly to be updated in the RTM register document and not in the swimlane may be" and "Yes. Agreed go ahead and do /ba-intake" (Mayilz, 2026-11-27) |
| 2026-11-27 | Review v1 of "My thoughts on our Solution" added under Reviews. Register, UC1 journey and Excel unchanged. | "I got this file from Kesavan asking me to cross check and update on the UC1 swinlane diagram and then the relevant documents .. So I want you to analyze this and tell me /ba-critique" (Mayilz, chat, 2026-11-27) |
| 2026-11-27 | Handbook v8 and prompts v4: `/ba-critique` added. Register and Excel unchanged. | "Yes, add it" (adding ba-critique to the handbook; Mayilz, chat, 2026-11-27) |
| 2026-11-27 | New skill `/ba-critique`: critical analysis of a document against the BA folder, reports saved under `Reviews/`. Register and handbook unchanged. | "I dont want you to build a simple standard skill this has to be also a highly experienze like 20+ experience in the Entrprise product building industry level" and "Yes, create it" (Mayilz, chat, 2026-11-27) |
| 2026-11-27 | v11 of register and Excel: Q-026 and Q-028 closed; synced with pull request #73 (developer kit); runs on build 6ba6b6a. PMO sync to follow separately. | "Q-026, Q-028  .. I see your recommendations for these .. I am ok for you to perform as per your recommendations as long as you are following the rule of updating on the information inside BA folder files on every BA-Sync Skill run. Also regarding the PMO sync .. I will perform seperatly in a seperate thread after the BA sync is succesfully done and completed" (Mayilz, 2026-11-27) |
| 2026-11-27 | v10 of register and Excel: synced with pull requests #65 to #72; knowledge build A1, new tests and runs on build 6c1d62b, PMO updates and open points Q-028, Q-029. | "Yes, run BA sync" (Mayilz, 2026-11-27) |
| 2026-11-27 | Handbook v7 and the BA skills: all three roles work to a shared enterprise expert standard. | "the expertise of these roles should be very high in standard as we are working on a product which will be a enterpise product completed the big 6 companies in the world" and "Yes record it .. I was trying to say that competing not completed .." (Mayilz, chat, 2026-11-27) |
| 2026-11-26 | Handbook v6 and the BA skills: folders starting with M_ are ignored by BA work. | "Going forward, the folders that starts with M_can be ignored while doing the BA sync skills or Any BA skills. record this rule." (Mayilz, 2026-11-26) |
| 2026-11-26 | v9 of register and Excel: synced with #64; Q-025 and Q-027 closed. | "Yes get the latest .. I agree with your recommendation.. I am not going to touch any files outside this BA folders thats the whole purpose of the BA skills." (Mayilz, 2026-11-26) |
| 2026-11-26 | v8 of register and Excel: synced with pull requests #55 to #64; new tests, runs and open points Q-025 to Q-027. | "/ba-sync" (Mayilz, 2026-11-26) |
| 2026-11-26 | Register and Excel v7, handbook v5, template v5, prompts v3, UC1 journey v3: Each file now keeps its own change history with the instruction behind it. The separate partner change file was removed. | "those are the information to be tracked on the exact specific files which goes in for an update" and "Yes, apply it" (Mayilz, 2026-11-26) |
| 2026-11-26 | UC1 journey v2 without the accountability partner; v6 of register and Excel. | "when I use the BA skills all relavent files from the BA folders should be updated.. Swinlane is not an exception" (Mayilz, 2026-11-26) |
| 2026-11-26 | v5 of register and Excel: accountability partner not required in UC1, mainly UC3. | "Accountability partner role in UC1 is not required. Mainly it will be used for UC3 use case. Please update" (Mayilz, 2026-11-26) |
| 2026-11-25 | v4 of register, handbook, template and Excel: Claude finds and Reviewer decision columns, and the rules for applying decisions. | Not recorded |
| 2026-11-25 | v3 of register, handbook, template and Excel: REQUIREMENTS.md rule recorded, BA folder defined as product backlog and discovery, PMO tracking added. | Not recorded |
| 2026-11-25 | RTM v2: handbook and prompts revised, register filled from Mayilz's use cases and Kesavan's requirements, Excel copy, blank template, three skills. | Not recorded |
