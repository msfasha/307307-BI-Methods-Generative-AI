# Module 7 — Foundations of AI Governance (Lecture Notes)
**Course:** 307307 BI Methods for Generative AI — *AI Governance half* | **University of Petra**  
**Main reference:** Hemang Doshi, *AI Governance in Practice* (Packt, 2026), Chapters 1–3.

> **Three questions:** What is AI governance? What are the 12 principles of Responsible AI? What are the 7 elements of governance?

## Learning Objectives
- Explain AI governance and why AI needs it.
- Identify the **12 Responsible AI principles** (what we aim to ensure).
- Explain the **7 governance elements** (how an organization implements those principles).
- Apply the concepts to a bank's AI-assisted lending system.

## 1. Why AI needs governance

**Our case throughout this module: a fictional Jordanian bank.** The bank is piloting a vendor-built machine learning model that estimates repayment risk from historical lending records and recommends whether to approve, refer or reject personal-loan applications. Credit officers make the final decision.

The pilot reveals two concerns: applicants with similar financial circumstances sometimes get different recommendations, and officers cannot always explain why a recommendation was made. The bank needs to verify whether the differences are justified, protect customer information, and establish a review and complaint process before wider deployment.

An accurate model alone cannot answer these questions. In Modules 1–6 we learned how to build AI agents. Now we ask who decides what AI may do, who checks its behavior and who answers for the outcome. The same governance ideas apply if the bank later uses a generative AI assistant to summarize applications for credit officers; it must be governed as a distinct AI use case with its own risks.

| Traditional software | AI-based systems | Governance implication |
|---|---|---|
| Often follows explicit rules, e.g. a fixed eligibility check | Learns patterns from data, e.g. a repayment-risk model | Check data and model quality |
| Behavior is generally more predictable | Retraining, data drift or changing inputs can affect results | Test and monitor throughout use |
| Decision logic is often easier to trace | Model decisions can be difficult to explain | Document limitations and provide meaningful explanations |

AI governance builds on IT governance, adding attention to bias, explainability, human oversight and AI-specific risks. Existing IT controls remain important.

**AI refresher (Chapter 1):** The three elements of an AI system are **data** (historical lending records), **algorithm** (the learning method) and **model** (the learned repayment-risk predictor). These are technical elements, not governance elements.

![The three core elements of an AI system: data, algorithm and model](img/fig1_1_core_elements.png)
*Figure 1.1 — from AI Governance in Practice (Doshi, 2026).*

### Why a working IT system can still make poor recommendations

A bank can run a secure, available system that consistently underestimates the income of applicants paid weekly. The payment records load on time and the software runs as designed. The problem lies in what the model infers from those records.

| Question | IT governance | Additional AI governance question |
|---|---|---|
| Can we trust the data? | Who can change an income record? | Does the income calculation work for every pay schedule? |
| Can we trust a release? | Did the team test and authorize the change? | Did performance deteriorate for any applicant group? |
| How do we detect failure? | Track outages and access errors. | Track incorrect recommendations and investigate disparities. |

**Uncertainty.** Estimated repayment risk describes a prediction. Even a well-calibrated estimate of 10% default risk leaves uncertainty about this applicant. Among many comparable cases assigned that score, we would expect roughly one in ten to default over the specified period.

**Opacity and bias.** An officer may see a score without knowing which inputs influenced it. Past decisions can also shape the training data. If the bank only observes repayment for approved loans, it has little direct evidence of how rejected applicants would have repaid. Removing a sensitive attribute alone leaves this selection problem unresolved.

**Drift and autonomy.** A change in pay schedules can shift the distribution of inputs. A change in economic conditions can alter the relationship between income and default. Both warrant investigation even when code stays fixed. Giving the model authority to send a rejection automatically would also change the consequences of an error. That change needs a fresh approval decision.

## 2. What is AI governance?

**AI governance is direction, control and accountability for AI.** It establishes who is responsible, how decisions are made and how actions are monitored (Doshi, Ch. 2, p. 15).

| Purpose | Question | Bank example |
|---|---|---|
| **Direction** (steer) | What are the objectives and boundaries? | The model may recommend a lending outcome; a credit officer makes the final decision. |
| **Control** (check and correct) | How do we know the system stays within the boundaries? | Validate the model, monitor errors and bias, and pause its use if needed. |
| **Accountability** (answer) | Who must explain and address the outcome? | Assign a named lending-system owner; establish a customer review process. |

These three words define governance. They are not another list of components. Think of governance as steering a ship: decide the destination and limits, check the route, and name who answers for the journey.

| Level | What it does | Bank example |
|---|---|---|
| Governance | Sets objectives, rules and boundaries | Requires human review of lending decisions. |
| Management | Plans and organizes implementation | Assigns teams, resources and validation schedules. |
| Operations | Carries out daily work | Credit officers review recommendations; technical staff monitor the system. |

### How related concepts fit together

Imagine the bank has access to detailed purchase histories. **AI ethics** asks whether using those records for this purpose is fair and proportionate. **Responsible AI** translates values into expectations such as privacy and fairness. **Governance** assigns the authority to approve or refuse that use and the responsibility to check it.

**Risk management** examines possible harms and ways to reduce them. **Compliance** identifies the obligations that apply and checks adherence. **Assurance** gives decision makers confidence through evidence. An independent **audit** is one way to obtain that assurance. For example, an auditor could compare the approved input list to the fields actually used in a sample of scored applications.

## 3. The 12 principles of Responsible AI — what we aim to ensure

![Why intelligence alone is insufficient for Responsible AI](img/fig3_1_intelligence_not_enough.png)
*Figure 3.1 — from AI Governance in Practice (Doshi, 2026).*

A technically accurate system can still be unfair, unsafe or difficult to explain. Responsible AI principles set expectations for design, deployment and use. The following **12 principles** are Doshi's synthesis (Chapter 3, pp. 28–45) of overlapping laws, standards and guidance. There is no universal rule that specifies exactly twelve principles.

| # | Principle | Meaning | What a failure looks like |
|---|---|---|---|
| 1 | Accountability | A named owner answers for decisions and outcomes. | A complaint circulates between the bank and vendor because neither has authority to correct the decision. |
| 2 | Fairness and non-discrimination | Avoid unjust bias and discriminatory outcomes. | A postcode acts as a proxy for disadvantage. Compare similar cases and investigate the reason for any gap. |
| 3 | Transparency | Disclose AI's use, purpose and limitations. | The application form gives customers no indication that a model influences the assessment. |
| 4 | Explainability | Give meaningful reasons for a particular output or decision. | A letter says only “low score.” A useful explanation identifies a verified factor, such as missing income records, and how to correct it. |
| 5 | Privacy and data protection | Protect personal information and limit its use. | A team keeps complete purchase histories indefinitely for an unrelated future project. |
| 6 | Security and resilience | Resist attacks and recover from disruptions. | A service outage leaves officers unable to retrieve records or process cases manually. |
| 7 | Safety and reliability | Operate as intended and avoid harm. | The model treats missing income as zero and produces a confident rejection recommendation. |
| 8 | Human oversight | Enable people to review, correct or stop the system. | An officer can click “approve” but lacks time, evidence or authority to challenge the recommendation. |
| 9 | Risk-based approach | Increase scrutiny as potential harm increases. | The bank uses the same minimal review for a branch-hours assistant and a lending model. |
| 10 | Ethical and responsible use | Use AI for legitimate purposes consistent with organizational values. | Staff reuse signs of financial distress to target customers with unsuitable offers. |
| 11 | Continuous monitoring and improvement | Detect problems and improve after deployment. | The team reports an increase in errors every month without assigning anyone to investigate. |
| 12 | Compliance with laws and standards | Meet applicable legal and adopted standards requirements. | The bank has a policy but cannot show how it checked the applicable requirements. |

**Transparency** concerns what AI is used for and how it is used. **Explainability** concerns why a particular outcome occurred.

## 4. The 7 elements of governance — how we put principles into practice

Doshi introduces these as general organizational governance elements applied to AI (Chapter 2, pp. 16–17). They are organizational mechanisms, not technical AI components.

| # | Governance element | What it does | What can go wrong without it |
|---|---|---|---|
| 1 | Governance committee | Cross-functional oversight and direction. | A vendor release goes live on technical approval alone, without considering customer impact. |
| 2 | Documented roles and responsibilities | Names who owns decisions, outcomes and risks. | The team detects an error but nobody owns the affected applications. |
| 3 | Documented policies and procedures | Establishes rules and how to follow them. | Different branches handle the same appeal differently. |
| 4 | Decision-making structure | Defines approval, escalation and rejection routes. | An officer finds a flawed recommendation but has no route for escalating a systemic issue. |
| 5 | Risk management | Identifies, assesses, treats and monitors risk. | An income conversion error affects hundreds of files before anyone checks for it. |
| 6 | Compliance management | Identifies applicable requirements and retains evidence of compliance. | A change in applicable requirements never reaches the operating procedure. |
| 7 | Audit | Independently assesses the effectiveness of policies and controls. | The team that built the control is the only team judging its effectiveness. |

### Who does what?

Roles belong inside the governance structure, especially elements 1 and 2. They are not a separate set of governance elements.

| Role | Typical responsibility |
|---|---|
| Board and senior management | Set direction and risk appetite; oversee the framework. |
| AI governance committee or equivalent body | Review, approve or escalate AI use cases within its authority. |
| Lending / business owner | Own intended use and business outcomes; address failures. |
| Data science and technical teams | Build, test, document and monitor systems. |
| Risk management | Assess model and business risks; monitor exposure. |
| Legal and compliance | Identify applicable obligations, including vendor-related requirements. |
| Information security and privacy | Protect information, systems and access. |
| Internal audit | Provide independent assurance. |

### Policy, procedure and guideline (element 3)

- **Policy:** the rule and its purpose. Example: a credit officer must review each AI lending recommendation.
- **Procedure:** the required implementation steps. Example: check the information, review the explanation, decide and record the rationale.
- **Guideline:** recommended practice allowing professional judgment. Example: use plain language when explaining a decision to a customer.

External regulations establish requirements from authorities. Governance translates applicable requirements into internal rules, responsibilities and controls. Module 8 examines that external landscape.

### Connect the principles and elements

The same idea sometimes appears at both levels because it is both a desired outcome and a practical responsibility. A principle can require several elements; one element can support several principles.

| Principle (what) | Governance mechanism (how) |
|---|---|
| Accountability | Document owners and decision responsibilities; retain review records. |
| Fairness | Set a policy, assess bias risk and independently audit controls. |
| Explainability | Require meaningful explanations through policy and validate them through risk management. |
| Human oversight | Define decision-making, escalation and review procedures. |
| Risk-based approach | Risk management determines the scrutiny appropriate to the use. |
| Compliance with laws and standards | Compliance management implements requirements; audit independently tests controls. |

## 5. Apply governance to the fictional bank

### Central Bank of Jordan: the local reference

The Central Bank of Jordan's *Regulatory Framework for AI Uses in the Jordanian Banking Sector* (version 1.0, July 2025), Sections 1–2, pp. 10–13, gives practical examples of principles implemented through governance:

| Reference | What the framework describes |
|---|---|
| §1.1–1.2 | A committee or equivalent oversight body, defined responsibilities and alignment with the institution's objectives and risk appetite. |
| §1.3 | Risk classification (low, medium, high), integration with enterprise risk management and human intervention for critical systems. |
| §2.1–2.2 | Ethical use, fairness, transparency, disclosure and explainability of material customer-facing decisions. |
| §2.4–2.6 | System ownership, institutional accountability even for externally supplied AI, review for bias and periodic impact assessments. |

These are selected examples from the local framework, not a complete compliance checklist. The applicable requirements depend on the institution and use. Module 8 introduces the wider regulatory landscape, including Jordan's AI and Data Strategy 2027–2028.

### Who is accountable when the vendor built the model?

The bank is the deployer, and the vendor supplies the system. The vendor should communicate limitations, supporting evidence and relevant changes. The bank must govern its use, validate its suitability, ensure oversight and address customer complaints. Contractual and legal responsibility may depend on the facts and applicable requirements. **Outsourcing a model does not transfer the bank's responsibility for its own AI-supported decisions.** See Doshi, Chapter 3, pp. 29–30 and CBJ framework §2.4.

### Evidence: one governance KPI

**KPI:** percentage of sampled AI-assisted lending decisions with a documented credit-officer review.

| Measure | Example |
|---|---|
| Formula | Sampled decisions with documented human review / sampled AI-assisted decisions × 100% |
| Illustrative target | 100%, consistent with the fictional bank's proposed policy |
| Owner and frequency | Lending-system owner reports monthly; missed reviews trigger investigation and correction. |

A KPI is evidence that a governance mechanism operates. It does not by itself prove that decisions are fair or accurate. More risk metrics and audit practices appear in Modules 10 and 11.

### Worked example: a signature can hide a weak review

The BI team samples 50 decisions. All 50 contain an officer signature, but only 42 include the required rationale. The fictional bank defines a documented review as a signature **and** a rationale. The correct KPI is **42 / 50 = 84%**. Eight records need follow-up. The missing evidence alone cannot tell us whether officers skipped the checks or failed to record them.

The **principle** is human oversight. The **governance elements** include a review policy, named responsibilities and independent audit. The **control** requires the officer to verify income and explain the decision before release. The **evidence** includes the original inputs, the officer’s rationale and any override. To check the quality of oversight, an auditor can repeat the income calculation and compare it with the recorded reasoning. A complete form alone cannot establish fairness.

### Class activity

Use the fictional bank activity handout. Define the governance purpose and boundaries, apply principles to the pilot concerns, assign governance responsibilities and mechanisms, then propose a policy and a KPI.

### Summary

| Remember | Answer |
|---|---|
| **What is AI governance?** | Direction, control and accountability. |
| **What are the principles?** | The twelve Responsible AI expectations summarized in Doshi. |
| **What are the elements?** | Seven mechanisms for governing AI in an organization. |

## Review Questions
1. Define AI governance and explain direction, control and accountability in the bank case.
2. Distinguish a Responsible AI principle from a governance element.
3. List the seven governance elements. Which provides independent assurance?
4. Choose three of the twelve principles and propose one bank practice for each.
5. How does transparency differ from explainability?
6. Distinguish governance from management and operations, and policies from procedures and guidelines.
7. What responsibilities remain with the bank when the model comes from a vendor?
8. Choose one governance mechanism and propose a KPI to evaluate it.

## Optional refresher: AI fundamentals

Already covered in earlier modules; this is reference material rather than a governance list.

- **Supervised learning:** learns from labeled examples, e.g. historical loans with repayment outcomes.
- **Unsupervised learning:** finds patterns in unlabeled data, e.g. customer segmentation.
- **Semi-supervised learning:** combines a smaller labeled set with unlabeled records.
- **Reinforcement learning:** learns actions from rewards, e.g. sequential optimization.

![AI, machine learning, neural networks and deep learning](img/fig1_3_ai_basics.png)
*Figure 1.3 — from AI Governance in Practice (Doshi, 2026).*

AI is the broad field; machine learning is one approach; neural networks are a family of ML models and deep learning uses many layers. Traditional ML often targets a specific task; LLMs have broader uses and additional risks including hallucinations, prompt attacks, leakage, misuse and vendor dependency. Cloud, on-premises and edge deployment have different control and maintenance considerations.

---
**References:** Hemang Doshi, *AI Governance in Practice* (Packt, 2026), Chapters 1–3. Central Bank of Jordan, *الإطار التنظيمي لاستخدامات الذكاء الاصطناعي للقطاع المصرفي الأردني*, v1.0 (July 2025), §§1–2. Jordan, *الجيل الثاني من الاستراتيجية الأردنية للذكاء الاصطناعي والبيانات 2027–2028*, p. 12.

*Textbook figures retained from the original module for internal University of Petra classroom use. The bank, pilot, loan model and illustrative KPI are fictional and do not describe any actual Jordanian bank.*
