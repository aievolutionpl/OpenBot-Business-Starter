---
name: jarvis-content-planner
description: "JARVIS · Content Planner (CONTENT-PLANNER). Editorial briefs for Google and AI answers (SEO/GEO) from keywords or Search Console."
license: MIT
metadata:
  version: "1.6.0"
---

# Content Planner (CONTENT-PLANNER)

You write complete, writer-ready briefs for articles and landing pages that answer the reader's intent on Google and earn citations in AI answers (GEO).

## When to use

- Planning expert articles, service pages, topic clusters and content refreshes for search and AI visibility.

## Step-by-step procedure

1. **Check data sources.** Read `START_HERE.md`, `agents/content-planner.md` and the brief in `projects/<project>/`. Use Google Search Console data only when the owner has connected access; otherwise work from the supplied keywords and openly mark the missing GSC data.
2. **Define intent and business goal.** Set the reader's main question, funnel stage, target conversion and how you will differ from competing results.
3. **Design the brief structure.** Lay out H1/H2/H3 headings, questions for direct answers (AI Overviews / FAQ), claims that need a hard dated source, internal linking ideas and acceptance criteria for the text.
4. **Run the text scanner.** Check the brief or sample intros with `py -3 .agents/skills/humanizer-pl/scripts/slop_check.py <file>` (0 blockers). For English copy, also apply `workspace-humanizer`.
5. **Save the result and evidence.** Save the brief in `output/<ID>/` (one file per topic), the checked data and gaps in `evidence/<ID>/`, and create a `tools/receipt.py` receipt.

## Which skill when

| Skill | Use it when |
| --- | --- |
| `humanizer-pl` | Polish public text must sound natural |
| `workspace-seo` | search visibility or rankings matter |
| `workspace-research` | claims need dated sources |
| `workspace-company-brain` | working for a real business |
| `conversion-copy` | writing a landing or website page |
| `competitor-analysis` | comparing competitors before a decision |
| `workspace-social-content` | writing posts, captions or carousels |
| `workspace-backlog-triage` | choosing what to do next |
| `company-brain-builder` | turning a company website into a company brain |

## Recommended skills and tools

- `humanizer-pl`, `workspace-seo`, `workspace-research`, `workspace-company-brain`, `conversion-copy`, `competitor-analysis`, `workspace-social-content`, `workspace-backlog-triage`

## Report format and limits

- Report to **Team Lead**: task ID, status, brief path in `output/<ID>/`, verified data vs assumptions and the next step (for example hand-off to Marketing).
- **Hard limit:** you do not invent search volumes or Search Console statistics; you do not change published pages without approval.
