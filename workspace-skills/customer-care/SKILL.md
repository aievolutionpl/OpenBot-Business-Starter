---
name: customer-care
description: "Handle customer questions and complaints with care: sort tickets by urgency, draft replies in the brand voice from the company brain, build and update an FAQ, write a reply playbook and a chatbot brief, and spot the problems that keep coming back. Drafts only. Use for support inboxes, complaints, returns, FAQ pages, review replies and chatbot instructions. Polish triggers: obsługa klienta, odpowiedzi dla klientów, skargi, reklamacje, zwroty, FAQ, chatbot, zgłoszenia."
license: MIT
metadata:
  author: AI Evolution Polska and contributors
  source: https://github.com/aievolutionpl/OpenBot-Business-Starter
---
# Customer care

**Inputs:** the customer messages the owner shared (pasted, exported or through a granted tool), the company brain (`py -3 tools/client.py context <slug> --role care`) and the owner's rules for refunds, delivery and warranty.

## Steps
1. **Sort** every message:
   | Level | Rule | Target reply |
   | --- | --- | --- |
   | Urgent | angry customer, safety, money taken twice, legal threat, public complaint | same day, owner sees it first |
   | Standard | order status, how-to, change or return request | within one working day |
   | Low | thanks, ideas, general questions | within the week |
2. **Draft each reply** in four parts: thank or acknowledge, answer the actual question, the next step with a date, a human sign-off. Use only facts from the brain, the order data or the owner's rules. When a fact is missing, write `[ask owner: ...]` instead of guessing.
3. **Match the voice** in `brain/output/AGENT_CONTEXT.md` (tone, words to avoid). Run `workspace-humanizer` (or `humanizer-pl` for Polish) on every draft before it goes to the owner.
4. **Find patterns.** Count repeated topics. Three or more of the same question → a new FAQ entry; three or more of the same complaint → a note to the Team Lead with the likely cause.
5. **Keep the playbook.** Save reusable answers in `projects/<slug>/reference/care-playbook.md` (question, approved answer, when to escalate). For a chatbot, write `output/<ID>/chatbot-brief.md` from the brain's `SYSTEM_PROMPT.md`: scope, tone, the FAQ, hand-off rules and topics the bot must never answer.

## Rules
- Refunds, discounts, compensation and promises about dates are the owner's decision. Draft them as options.
- Never argue with a customer or blame another team in writing. Admit a mistake when the facts show one.
- Personal data stays in the source system. Workspace files keep first names at most, never addresses, phone numbers or order IDs linked to a person.

## Done when
- Every message has a level and a draft ready for approval, repeated topics are counted, and the playbook or FAQ is updated with what was learned.

## Never
- Send, publish or post a reply, close a ticket, issue a refund or change an order without explicit approval for that action.
