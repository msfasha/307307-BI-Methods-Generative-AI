# AI Governance: instructor and student roadmap

307307 BI Methods for Generative AI, University of Petra (semester 20261)

The AI governance sequence revolves around a fictional bank and a loan decision-support system, LoanAssist. Each module answers a different practical question and produces one piece of a governance portfolio.

| Module | Question | Output from the class activity |
| --- | --- | --- |
| 7: Foundations | What does trustworthy AI mean, and how do we govern it? | Governance charter |
| 8: Rules landscape | Which external obligations and guidance apply? | Requirements-to-control crosswalk |
| 9: Governance structure | How do we establish an AI management system? | Ownership, policy and evidence package |
| 10: Impact and risk | What could go wrong, and what treatment should we choose? | Impact assessment and risk register |
| 11: Lifecycle and assurance | How do we keep controls effective over time? | Incident record and audit plan |
| 12: Certifications and careers | What career pathway and practical evidence should I develop? | Individual career development plan |

The **WHAT / WHO / HOW / PROOF** teaching model is a course synthesis, not an official standard.

## Using the slides

Start with the question on each cover. Introduce the fictional case, then explain what each classification is *of* before presenting its members. Slide text is deliberately concise; instructor notes contain further explanation, definitions, examples, caveats and reading links. Keep the activity at the end of the module or run it during discussion. Module 12 is designed as career guidance; the instructor may choose whether to assess it.

## Editing this course

The source of the new lecture sequence is `AI_Governance_course_source.txt`. The generator `site/build_governance.py` builds the Markdown lecture notes, both slide palettes, and the activity PDFs. From the semester directory, execute `python site/build_governance.py` in a Python environment with ReportLab. For new content edits, change the source text and regenerate instead of modifying the PDF files directly. Keep legal and certification details under review and consult the official sources linked in the notes. The prior material remains recoverable from repository history.

## Publishing changes

Before committing changes to the module list or downloadable assets, regenerate the student download table using the existing course publishing scripts:

```bash
python3 20261/site/build.py
python3 20261/site/publish_release.py --write-readme --no-push
```

Commit the regenerated README together with the changed course files. The publishing workflow requires the generated table to match exactly, including spacing. A change under `20261/` on `main` triggers a new site build and release update.
