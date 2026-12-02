---
name: project-docs
description: Project documents for Yeni, an AI habit-coaching companion: the business analysis backlog (requirements traceability register, use-case journeys, reviews) and the PMO records (registers, roadmap, plans, meeting notes). Use when answering questions about how this codebase works, why it is built this way, or where to make changes.
---

# Yeni project docs

Open only the files relevant to the question. Do not read everything.

## 1. What is in these docs

Business Analysis (the product backlog and discovery record):

- `Business Analysis/README.md`: index of the current BA documents, versions and rules for editing them.
- `Business Analysis/RTM/RTM_Register_v19_2026-12-02.md`: the requirements traceability register (current version): requirements, stories, tasks, status and tests.
- `Business Analysis/RTM/RTM_Review_v19_2026-12-02.xlsx`: Excel review copy of the register.
- `Business Analysis/RTM/RTM_Handbook_v12_2026-12-01.md`: how the register is kept and the rules for each BA step.
- `Business Analysis/RTM/RTM_Prompts_v4_2026-11-27.md`: the prompts used to update the register.
- `Business Analysis/RTM/RTM_Register_Template_v6_2026-11-29.md`: blank register template.
- `Business Analysis/RTM/archive/`: older register, handbook and workbook versions.
- `Business Analysis/UC1 Book routine journey_v8_2026-12-01.md`: the UC1 book routine user journey (current version).
- `Business Analysis/archive/`: older versions of the UC1 journey.
- `Business Analysis/Reviews/`: reviews and gap analyses of solution and partner documents.
- `Business Analysis/My thoughts on our Solution_v1_2026-11-27.md`: Kesavan's strategy response (source, never edited).
- `Business Analysis/Team meeting inputs 2026-11-30_v1_2026-12-01.md`: team meeting inputs of 30 Nov (source, never edited).
- `Business Analysis/Yeni_SuperApp_3 Business requirement - use case Discussion_2026-11-25.md`: use case discussion that UC1 to UC3 come from.

PMO (project management):

- `PMO/README.md`: how the PMO folder works: principles, layout, ID scheme, skills. Read first for any PMO question.
- `PMO/CHANGELOG.md`: change register of PMO updates.
- `PMO/registers/ACTIONS.md`: action register (`ACT-` IDs).
- `PMO/registers/DECISIONS.md`: decision register (`DEC-` IDs).
- `PMO/registers/RISKS.md`: risk register (`RSK-` IDs).
- `PMO/registers/DEPENDENCIES.md`: dependency register (`DEP-` IDs).
- `PMO/registers/STAKEHOLDERS.md`: stakeholder register (`STK-` IDs).
- `PMO/roadmap/SLICES.md`: the slice roadmap and where each slice stands.
- `PMO/plans/BUILD_PLAN.md`: the delivery plan: phases, WBS, estimates, sprint and weekly plans.
- `PMO/plans/INPUTS.md`: the planning inputs (scope, team, hours, dates, buffer).
- `PMO/meetings/`: dated meeting notes, one file per meeting, by year.
- `PMO/status/`: weekly status notes.
- `PMO/templates/`: meeting and status note templates (daily scrum, planning, retro, review/demo, ad hoc, weekly status).
- `PMO/archive/`: older versions of registers, roadmap and plans.

Product requirements, business rules and review status are not here. They live in the code repository under `Docs/living/` (`REQUIREMENTS.md`, `BUSINESS_RULES.md`, `REVIEWS.md`).

## 2. Updating these docs

- To get the latest, run `git pull` in this folder.
- To save changes, commit them here with a short message, then `git push`, after asking the user.
- This folder is its own git repository, separate from the code repository. Do not copy these files back into the code repository.
