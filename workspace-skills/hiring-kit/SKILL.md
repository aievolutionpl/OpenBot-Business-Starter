---
name: hiring-kit
description: "Prepare a fair hiring process for a small business: role profile, job ad in the brand voice, must-have versus nice-to-have criteria, a scoring sheet, structured interview questions, a trial task and candidate message templates. No candidate data is stored and no decisions are automated. Use when the owner wants to hire, write a job ad, compare candidates or plan onboarding for a new person. Polish triggers: rekrutacja, ogłoszenie o pracę, kandydaci, rozmowa kwalifikacyjna, zatrudnienie, wdrożenie pracownika."
license: MIT
metadata:
  author: AI Evolution Polska and contributors
  source: https://github.com/aievolutionpl/OpenBot-Business-Starter
---
# Hiring kit

**Inputs:** what the new person must achieve in the first 90 days, budget range, working mode (on site, hybrid, remote), the company brain for the employer voice, and any legal notes the owner has (contract type, required clauses).

## Steps
1. **Role profile.** Write the purpose in one sentence, 3 to 5 outcomes for the first 90 days, the tools they will use and who they report to.
2. **Criteria.** Split into must-have (at most 5, each provable in an interview or a task) and nice-to-have. Remove anything that is not needed for the work: age, appearance, family status, "native speaker" when fluency is enough.
3. **Job ad.** Hook with the work itself, then outcomes, must-haves, what the company offers (only true, owner-approved facts), salary range if the owner agrees, and one clear way to apply. Run `workspace-humanizer` or `humanizer-pl`.
4. **Scoring sheet.** One row per must-have, a 1–4 scale with a description for each score, and space for evidence. Every candidate is scored on the same sheet.
5. **Interview and trial task.** 6 to 8 structured questions (past behaviour: "tell me about a time..."), the same for every candidate. A trial task of at most 2 hours, paid or clearly scoped, with the criteria it tests.
6. **Messages.** Templates for invitation, rejection (kind, short, no false hope) and offer. Save the kit in `output/<ID>/hiring-kit.md`.
7. **First week.** A simple onboarding plan: accounts the owner must create, people to meet, the first small win.

## Rules
- Candidate CVs and notes stay in the owner's recruitment tool or mailbox, never in this workspace. Summaries here use initials or "Candidate A".
- Add the data-processing (GDPR/RODO) clause the owner's lawyer approved; do not invent one.

## Done when
- The kit has the profile, criteria, ad, scoring sheet, questions, trial task, message templates and first-week plan, all in the owner's language.

## Never
- Publish the ad, contact candidates, reject or invite anyone, or rank people automatically. The owner decides every hire.
