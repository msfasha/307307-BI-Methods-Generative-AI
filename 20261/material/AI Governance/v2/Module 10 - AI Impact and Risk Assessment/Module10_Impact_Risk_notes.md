# Module 10 — AI Impact & Risk Assessment (Lecture Notes)
**Course:** 307307 BI Methods for Generative AI — *AI Governance half* | **University of Petra**
**Reference:** Hemang Doshi, *AI Governance in Practice* (Packt, 2026), Chapters 9 and 10.

> **Central question:** Who could be affected, how serious is the exposure, and what decision follows?

![Cartoon: the governance officer explains that impact assessment is about customers, employees and stakeholders, not just profitability](img/fig9_1_areas_of_impact.png)
*Figure 9.1 — impact means impact on people, not only on profit. From AI Governance in Practice (Hemang Doshi, Packt, 2026).*


## Teaching map
**Impact assessment** → **Risk assessment** → **Risk evaluation and treatment** → **Evidence and decision**.

## Learning objectives
By the end of this module you should be able to:
- Explain what an **AI impact assessment (AIIA)** is and why standards and laws ask for one.
- Describe the **seven steps** of an AIIA and the main **areas of impact**.
- Name the main **types of AI risk** and the **four steps** of a risk assessment.
- Score a risk using **likelihood × impact** and read off its level.
- Choose a **treatment** (avoid, reduce, transfer, accept) and record it in a **risk register**.

## 1. AI impact assessment

**Teaching distinction.** An impact is an effect on a person, group, society or organization; a risk concerns uncertainty about an outcome and can include the likelihood and severity of negative effects. A risk assessment draws on impact findings rather than replacing them. For a BI example, a credit-risk report may exclude a group of applicants because missing values are mishandled. The impact is unfair denial or delay; the risk source is biased/incomplete data and the control can be data-quality checks plus a human review.

### Impact first, then risk
An **AI impact assessment** studies how an AI system could affect people, society and the organization, **before and after** launch. It is wider than "will the system fail?": it also asks how decisions made by the system affect fairness, transparency and trust.

An **AI risk assessment** takes those impacts and makes them measurable: how likely is each problem, how serious would it be, and what should we do about it?

Different frameworks use different words (ISO/IEC 42001, applicable EU AI Act risk management and fundamental-rights assessment duties, the NIST AI RMF, and GDPR data protection impact assessments), but they agree on the basics: find harm early, focus on the people affected, match the effort to the level of risk, write things down, and keep reviewing.

### Eight areas of impact
A good assessment looks beyond technical performance. An assessment should cover these areas (our scholarship-tool examples in brackets):
1. **Individuals and fundamental rights** — unfair treatment, privacy, ability to challenge a decision. *(A transfer student is rejected with no appeal.)*
2. **Ethics and society** — trust, exclusion, over-reliance on automation.
3. **Legal and regulatory** — data protection, equal treatment, contracts.
4. **Technical and operations** — accuracy, reliability, explainability, known limits.
5. **Safety and security** — misuse, tampering, unauthorized access. *(Forged documents.)*
6. **Organization and business** — reputation, cost, changing staff roles.
7. **Environment** — energy and resources used to build and run the system.
8. **Third parties and stakeholders** — vendors, cloud hosts, partners. *(Who is responsible if the vendor's model is wrong?)*

Not every area matters equally for every system. The depth of the assessment should fit the system's purpose, risk and context.

### Seven steps of an AIIA
1. **Understand the system** — what it does, who uses it, what data it needs, who is affected.
2. **Identify impacts and risks** — fairness, privacy, legal, safety, security, reputation.
3. **Assess severity and likelihood** — which problems are serious, and which are probable?
4. **Decide controls** — human review, bias testing, security measures, monitoring.
5. **Document** — impacts, controls, owners and decisions.
6. **Get approval** — from people such as risk, legal, security and the AI governance committee.
7. **Monitor and review** — reassess when the system, its data, its purpose or the rules change.

*Easy way to remember:* steps 1–3 **understand**, steps 4–5 **respond**, steps 6–7 **govern**.

![Cartoon: "But we completed the impact assessment last year!" — "What if AI changes its mind afterwards?"](img/fig9_2_not_one_time.png)
*Figure 9.2 — an assessment is not a one-time activity. From AI Governance in Practice (Hemang Doshi, Packt, 2026).*

## 2. AI risk assessment

**Identify causal chains.** State risks in the form “Because of [source], [event] may occur, leading to [impact].” This structure helps distinguish causes, events and consequences. A vendor model update is a cause; ranking changes are the event; unfair scholarship decisions are the consequence. Risks can overlap across categories, so avoid entering the same exposure several times simply to satisfy a taxonomy.

### Types of AI risk
| Type | What goes wrong | Scholarship-tool example |
|---|---|---|
| Technical | Wrong or worsening outputs | Poor ranking of unusual transcripts |
| Ethical | Unfair or biased outcomes | The tool repeats bias found in past decisions |
| Legal and regulatory | Laws or contracts broken | Mishandled applicant data |
| Security | Attacks on data or model | Forged documents fool the screener |
| Operational | Poor use or oversight | The committee stops checking the ranking |
| Reputational | Loss of public trust | A news story about an unfair algorithm |

One situation can involve several types, and reputational risk often amplifies the others.

### The four steps of risk assessment
![Four risk assessment steps: identification, analysis, evaluation, mitigation](img/fig10_1_risk_steps.png)
*Figure 10.1 — risk assessment steps. From AI Governance in Practice (Hemang Doshi, Packt, 2026).*

- **Identify** what could go wrong. Useful techniques: expert workshops, risk checklists, learning from past incidents, stakeholder impact analysis, technical review, model documentation review, and checking every lifecycle stage. (Try the free *AI Incident Database*, incidentdatabase.ai, and the *MIT AI Risk Repository*, airisk.mit.edu/risks, both cited in Doshi (2026).)
- **Analyse** how likely each risk is and how serious it would be.
- **Evaluate** the result against the organization's risk criteria: is it acceptable, or does it need action?
- **Treat** (mitigate) the risks that need it.

## 3. Risk evaluation and treatment

**Inherent and residual risk.** Inherent risk is exposure before the selected controls; residual risk is what remains after the controls operate. Example: a biased ranking initially scores 3 × 3 = 9. Testing and meaningful human review may lower likelihood to 1 so the estimated residual score is 1 × 3 = 3, provided evidence supports the estimate. Severity may remain high; rights, safety and legal requirements can override the numerical category. A named decision-maker must accept remaining risk, request additional controls or reject deployment. Review changes in data, context, models, law or incident trends.

### Scoring a risk
Rate **likelihood** and **impact** from 1 (Low) to 3 (High) and multiply:

| Impact ↓ / Likelihood → | Low (1) | Medium (2) | High (3) |
|---|---|---|---|
| **High (3)** | 3 | 6 | 9 |
| **Medium (2)** | 2 | 4 | 6 |
| **Low (1)** | 1 | 2 | 3 |

| Score | Level | What it means |
|---|---|---|
| 0–3 | Low | Standard controls and routine monitoring |
| 4–6 | Medium | Needs attention, defined controls and periodic review |
| Above 6 | High | Immediate action, strong controls, senior management oversight |

*Scoring scheme as in Tables 10.1 and 10.2 (Doshi, 2026). Each organization defines its own scales; the lowest possible score on the 1–3 scales is 1.* Worked example: a biased ranking with impact 3 and likelihood 3 scores 9, so it is **High**.

### Treating risks and recording them
For each risk the organization chooses one of four responses:
- **Avoid** — do not proceed, or drop the risky feature (for example, no automatic rejection emails).
- **Reduce** — add controls that lower the likelihood or the impact (bias testing, human review, monitoring).
- **Transfer** — share the risk by contract or insurance. The organization **stays accountable** for the outcome.
- **Accept** — keep a small risk, with formal approval, and keep watching it.

The goal is that the **residual risk** (what is left over) fits the organization's **risk appetite**.



## 4. Evidence and decision

All of this goes into a **risk register**: a living table with, for each risk, an ID, a description, its cause, likelihood and impact, level, treatment, controls, an owner and a review status. Ideally AI risks sit in the organization's main (enterprise) register rather than a separate one.

**Assessment outputs.** The impact report documents affected stakeholders, impacts, controls and approval; the risk register records individual exposures, treatment, controls and accountability. Both must be kept current. The activity requires an approval recommendation supported by risk and impact evidence, not a decision based on a numeric score alone.

## Review Questions
1. What is the difference between an AI impact assessment and an AI risk assessment?
2. Name four of the eight areas of impact and give one example for each.
3. List the seven steps of an AIIA. Which steps are about *governing* rather than understanding?
4. Name the six types of AI risk. Which one often makes the others worse?
5. A risk has impact High (3) and likelihood Medium (2). What is its score and level using the scheme in this module? Do you think that level is right for a risk to people's rights? Why or why not?
6. What are the four ways to treat a risk? Why does transferring a risk not remove responsibility?
7. Why should every risk in a register have a named owner?

---
*Figures in these notes and slides are reproduced from Hemang Doshi, AI Governance in Practice (Packt, 2026), for internal University of Petra classroom use. The scholarship-screener scenario is fictional.*
