# Module 10 — AI Impact & Risk Assessment (Lecture Notes)
**Course:** 307307 BI Methods for Generative AI — *AI Governance half* | **University of Petra**
**Reference:** Hemang Doshi, *AI Governance in Practice* (Packt, 2026), Chapters 9 and 10.

> In the first half of the course we built agents that can think, remember and act. This module asks a different question: **who could be harmed when an AI system gets things wrong, and how should an organization decide what to do about it?** We answer it in two connected steps: an **AI impact assessment** (who is affected, and how?) and an **AI risk assessment** (how likely, how serious, and what will we do?). In the activity you apply both to one fictional case: the same fictional Jordanian bank lending agent.

![Cartoon: the governance officer explains that impact assessment is about customers, employees and stakeholders, not just profitability](img/fig9_1_areas_of_impact.png)
*Figure 9.1 — impact means impact on people, not only on profit. From AI Governance in Practice (Hemang Doshi, Packt, 2026).*

## Learning Objectives
By the end of this module you should be able to:
- Explain what an **AI impact assessment (AIIA)** is and why standards and laws ask for one.
- Describe the **seven steps** of an AIIA and the main **areas of impact**.
- Name the main **types of AI risk** and the **four steps** of a risk assessment.
- Score a risk using **likelihood × impact** and read off its level.
- Choose a **treatment** (avoid, reduce, transfer, accept) and record it in a **risk register**.

## 1. Impact first, then risk
An **AI impact assessment** studies how an AI system could affect people, society and the organization, **before and after** launch. It is wider than "will the system fail?": it also asks how decisions made by the system affect fairness, transparency and trust.

An **AI risk assessment** takes those impacts and makes them measurable: how likely is each problem, how serious would it be, and what should we do about it?

Different frameworks use different words (ISO/IEC 42001, the EU AI Act for high-risk systems, the NIST AI RMF, and GDPR data protection impact assessments), but they agree on the basics: find harm early, focus on the people affected, match the effort to the level of risk, write things down, and keep reviewing.

### Two assessments, different outputs

An impact assessment includes beneficial as well as adverse consequences. It asks who is affected, how severely, whether alternatives exist and what affected people can do about the outcome. A risk assessment turns a particular potential failure into a risk scenario, evaluates it against criteria and selects a treatment. Some impacts are difficult to quantify. Document qualitative evidence and uncertainty. Neither assessment automatically satisfies a separate required fundamental-rights or privacy assessment.

Compare manual loan review with agent-assisted review. A faster median processing time may benefit salaried workers while omissions in pay frequency cause delays for weekly-paid applicants. Interview officers and applicants, test the correction process and compare outcome data. Consider the privacy and costs of more detailed records. Look beyond averages.

### Eight areas of impact
A good assessment looks beyond technical performance. An assessment should cover these areas (our lending-agent examples in brackets):
1. **Individuals and fundamental rights** — unfair treatment, privacy, ability to challenge a decision. *(A weekly-paid applicant is rejected with no appeal.)*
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

### Worked impact assessment for three banking agents

| System | Benefit | Possible adverse impact and affected party | Safeguard and follow-up |
|---|---|---|---|
| Lending agent | Reduce repetitive document checks | Workers on irregular pay may have income understated | Validate pay period; compare rejection recommendations and actual outcomes |
| Customer service agent | Accessible help outside branch hours | Customer acts on an invented fee or disclosed private information | Verify policy grounding, authenticate before account lookup, offer human channel |
| Fraud agent | Faster suspicious transaction review | A genuine transaction may be delayed, affecting access to funds | Time-bound authorized hold, escalation and manual review; measure resolution time |

Record scale, severity, duration, reversibility, affected groups, consultation limitations and residual concerns. Reassess when a read-only agent gains a write tool, when data changes, or when the agent serves a new population.

## 2. Risk identification and analysis

### Types of AI risk
| Type | What goes wrong | Banking-agent example |
|---|---|---|
| Technical | Wrong or worsening outputs | Incorrect conversion of unusual payroll records |
| Ethical | Unfair or biased outcomes | The risk model reproduces bias from historical lending decisions |
| Legal and regulatory | Laws or contracts broken | Agent retrieves another applicant’s personal data |
| Security | Attacks on data or model | Untrusted document content tries to bypass verification |
| Operational | Poor use or oversight | Officers stop checking recommendations |
| Reputational | Loss of public trust | Public complaints about unexplained denials |

One situation can involve several types, and reputational risk often amplifies the others.

### Risk statements for an agent workflow

Use cause → uncertain event → consequence. “Prompt injection” or “bias” is merely a category until it is connected to a scenario. Example: a retrieved document contains misleading instructions (cause), the agent attempts to bypass pay-period verification (event), and an officer may rely on the resulting understated income (consequence). Enforce the verification rule outside the generative component and test the failed path.

Another example: an agent can retry its ticket-creation tool (cause), a timeout leads to duplicate requests (event), and an applicant receives repeated messages (consequence). Idempotency, retry limits and monitoring reduce the risk.

A defect may already be known. The uncertainty may concern whether it reaches an applicant, how often it occurs or what consequences follow.

### The four steps of risk assessment
![Four risk assessment steps: identification, analysis, evaluation, mitigation](img/fig10_1_risk_steps.png)
*Figure 10.1 — risk assessment steps. From AI Governance in Practice (Hemang Doshi, Packt, 2026).*

- **Identify** what could go wrong. Useful techniques: expert workshops, risk checklists, learning from past incidents, stakeholder impact analysis, technical review, model documentation review, and checking every lifecycle stage. (Try the free *AI Incident Database*, incidentdatabase.ai, and the *MIT AI Risk Repository*, airisk.mit.edu/risks, both cited in Doshi (2026).)
- **Analyse** how likely each risk is and how serious it would be.
- **Evaluate** the result against the organization's risk criteria: is it acceptable, or does it need action?
- **Treat** (mitigate) the risks that need it.

## 3. Risk priority and treatment

### Scoring a risk

Doshi illustrates a simple 3×3 approach. The bank uses a more granular **5×5 scale** for the exercise. These are classroom conventions; organizations define scales and decision criteria. Likelihood 1 means rare, 2 unlikely, 3 possible, 4 likely and 5 frequent. Severity 1 means minor, 2 limited, 3 moderate, 4 major and 5 severe. Use documented rating criteria and evidence.

| Severity ↓ / Likelihood → | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|
| 5 | 5 | 10 | 15 | 20 | 25 |
| 4 | 4 | 8 | 12 | 16 | 20 |
| 3 | 3 | 6 | 9 | 12 | 15 |
| 2 | 2 | 4 | 6 | 8 | 10 |
| 1 | 1 | 2 | 3 | 4 | 5 |

In our fictional bank, **escalate any score of 12 or more or any severity-5 case**. Other risks still need consideration. Scores are ordinal prioritization heuristics. Multiplication does not yield a calibrated probability or expected monetary loss. A rare severe disclosure (1×5=5) and a frequent formatting problem (5×1=5) have the same product but different decisions under the severity rule.

A proposed likelihood of 2 after a control is a forecast until tests show the control operates. Distinguish **inherent risk** (before controls), **current residual risk** (after existing controls) and **target residual risk** (expected after proposed treatment). For likelihood 4, severity 5, inherent score 20. A validation rule may reduce likelihood to 2, target score 10. It still escalates because severity is 5.

### BI worked measurement

In 100 reviewed files, ten income records are wrong. Officers catch eight before a final decision. Input error rate = 10/100 = 10%. Detection among errors = 8/10 = 80%. Uncorrected exposure = 2/100 = 2%. Neither the 2% nor a model's rejection rate establishes actual harm. Independently reassess the two applications, understand why the checks failed and investigate whether the recommendation changed the outcome.

Use matched weekly/monthly cases to isolate unit-related errors. Stratify results by pay schedule, compare precision and coverage of flags as appropriate, and retain denominator and sample selection. Track drift in the distribution of payroll sources.

### Treating risks and recording them
For each risk the organization chooses one of four responses:
- **Avoid** — do not proceed, or drop the risky feature (for example, no automatic rejection emails).
- **Reduce** — add controls that lower the likelihood or the impact (bias testing, human review, monitoring).
- **Transfer** — share the risk by contract or insurance. The organization **stays accountable** for the outcome.
- **Accept** — keep a small risk, with formal approval, and keep watching it.

The goal is that the **residual risk** (what is left over) fits the organization's **risk appetite**.

All of this goes into a **risk register**: a living table with, for each risk, an ID, a description, its cause, likelihood and impact, level, treatment, controls, an owner and a review status. Ideally AI risks sit in the organization's main (enterprise) register rather than a separate one.

## 4. A risk register that supports decisions

| Field | Illustrative entry |
|---|---|
| Risk ID and owner | R-01, lending director |
| Scenario | Missing pay unit → wrong normalized income → possible unjustified loan denial |
| Inherent rating | 4×5 = 20; severity 5 escalation |
| Current control and evidence | Credit officer review; 8 of 10 errors detected in sample |
| Treatment | Enforce required pay unit before scoring; add matched-case and permission tests |
| Target rating | 2×5 = 10, provisional and still escalated |
| Remaining uncertainty | Actual outcome changes and effect of new payroll sources |
| Approval and review | Authorized risk decision, retest evidence and trigger on new source or complaint spike |

Risk acceptance is a recorded decision by an authorized owner operating within risk appetite. A severe exposure may require higher approval or prohibition under applicable requirements. Risk transfer shares some consequences through contracts or insurance; it does not automatically protect customers or resolve legal responsibility.

### Workshop

Use the activity's different sample (12 errors among 150 files, 9 caught). Distinguish error, detection and exposure rates. Score the stated scenario, defend an intervention, estimate remaining risk and create an evidence-backed register entry. Consider how adding a final-decision tool changes the assessment.

## Review Questions
1. What is the difference between an AI impact assessment and an AI risk assessment?
2. Name four of the eight areas of impact and give one example for each.
3. List the seven steps of an AIIA. Which steps are about *governing* rather than understanding?
4. Name the six types of AI risk. Which one often makes the others worse?
5. A risk has severity 5 and likelihood 2. What is its score and does it meet the bank’s escalation rule? Why might severity change the decision?
6. What are the four ways to treat a risk? Why does transferring a risk not remove responsibility?
7. Why should every risk in a register have a named owner?

---
*Figures in these notes are reproduced from Hemang Doshi, AI Governance in Practice (Packt, 2026), for internal University of Petra classroom use. The bank scenario is fictional.*
