# Decision log

Project and delivery decisions. The authoritative text of a product decision lives where it changes something: `Docs/living/REQUIREMENTS.md`, `Docs/living/BUSINESS_RULES.md`, `README.md` open decisions, or `Docs/decisions/`. This log records who decided what, when, why, and where it is enforced. Never renumber.

Status: `proposed`, `accepted`, `superseded`, `reversed`.

| ID | Date | Decision | Why | Decided by | Status | Linked doc or OD | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DEC-001 | 2026-11-24 | Run PMO as Markdown in `PMO/`; the LLM drafts, the owner approves register changes. | Keep project management in the repo with the code, auditable in git. | Me | accepted | `Docs/PMO/README.md` | PMO setup |
| DEC-002 | 2026-11-24 | Pilot host is Fly.io Mumbai (api, worker) with Supabase Mumbai (Postgres, pgvector); AWS Mumbai is the fallback. Subject to the half-day host test. | India data residency (DPDP). | Me | accepted | OD-2 | `README.md` open decisions |
| DEC-003 | 2026-11-24 | LLM requests go to the Anthropic API with `inference_geo` `us`; the consent notice says so. Stored data stays in Mumbai. Revisit when Haiku 5.5 has an India profile, or before 13 May 2027. | Processing location trade-off. | Me | accepted | OD-3 | `README.md` open decisions |
| DEC-004 | 2026-11-24 | Pilot users sign in with a partner-sent one-time invite code exchanged for device-bound tokens. Tenant API keys stay in slice 8. | Simple onboarding through one partner. | Me | accepted | OD-9 | `README.md` open decisions |
| DEC-005 | 2026-11-24 | The pilot is the book pilot: 10 to 20 working adults through one wellness partner; domains follow *The 100 Year Blueprint*. Slices 9 and 10 added; order 9, host test, 7, 10, gate review, pilot; slice 8 after. | Book pilot restructure. | Me | accepted | OD-13 (revised) | `Docs/Book Pilot Restructure Proposal.md` |
| DEC-006 | 2026-11-24 | The pilot is English only; the untested Hinglish crisis gap is an accepted risk. | Recruit users comfortable in English; wording is English only. | Me | accepted | OD-14, REV-21 | `README.md` open decisions |
| DEC-007 | 2026-11-24 | Offline knowledge extraction may use a stronger model than Haiku; every real-user call stays on `claude-haiku-5-5`. | Extraction touches no user data. | Me | accepted | OD-15 note | `README.md` open decisions |
| DEC-008 | 2026-11-18 | A dev pre-pilot (5 named developers, Android, chat only, synthetic personas, dev tenant over Tailscale, about two weeks) comes before the pilot. | De-risk before real users. | Me | accepted | OD-16 | `README.md` open decisions |

## Next ID: DEC-009
