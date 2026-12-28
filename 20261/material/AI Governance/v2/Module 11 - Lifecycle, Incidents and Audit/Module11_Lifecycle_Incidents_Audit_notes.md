# Module 11 — Lifecycle, Incidents and Audit (Lecture Notes)
**Course:** 307307 BI Methods for Generative AI — *AI Governance half* | **University of Petra**
**Reference:** Hemang Doshi, *AI Governance in Practice* (Packt, 2026), Chapters 14, 15, 16 and 17.

> **Central question:** How do we govern AI after approval, respond to failure and demonstrate that controls work?

![Cartoon: a manager celebrates "The AI is working again. Problem solved!" and the AI GRC officer answers "Not until we find out why it failed!"](img/fig16_1_incident_mgmt.png)
*Figure 16.1 — fixing is not learning. From AI Governance in Practice (Hemang Doshi, Packt, 2026).*


## Teaching map
**Lifecycle governance** → **Security** → **Incident management** → **Independent audit**.

## Learning objectives
By the end of this module you should be able to:
- Describe the **seven stages of the AI lifecycle** and the governance checkpoint at each one.
- Name the main **AI-specific security threats** and the three things to protect: **data, models and infrastructure**.
- Recognize an **AI incident**, rank its severity and follow the **incident process**, including the **incident register**.
- Explain why an **AI audit must be independent**, what it examines, and what the AI GRC officer does (and does not do) during it.

## 1. Lifecycle governance

**Worked example — governance gates.** A bank’s credit-scoring model is proposed with an explicit decision purpose, assessed for data quality and impacts, tested independently, approved with conditions, monitored through a BI dashboard and eventually retired. Each checkpoint has an owner, decision, evidence and escalation path. Bought AI still requires due diligence and ongoing assurance; the vendor’s own monitoring does not replace the buyer’s responsibilities.

### Governance across the AI lifecycle
Governance is not a gate at the end. It starts before the first line of code and continues after the system is switched off. The lifecycle can be divided into **seven stages**. This is an **illustrative** model: other organizations may use different names or split the stages differently.

![The seven stages of the AI lifecycle](img/fig14_2_ai_lifecycle.png)
*Figure 14.2 — the AI lifecycle. From AI Governance in Practice (Hemang Doshi, Packt, 2026).*

| # | Stage | Governance checkpoint |
|---|---|---|
| 1 | Ideation and use-case definition | Use-case proposal and approval; first risk classification; ethical and societal impact |
| 2 | Data collection and preparation | Data quality, privacy and consent checks; bias in the data |
| 3 | Model design and development | Documented design choices; explainability and security built in |
| 4 | Testing and validation | **Independent** testing (accuracy, bias, robustness); formal sign-off |
| 5 | Deployment and integration | Go-live authorization; access control, logging, human oversight, transparency |
| 6 | Monitoring and ongoing management | Watch for drift and bias; incident process; approve retraining; re-check the risk class |
| 7 | Retirement and decommissioning | Approved shutdown; secure data disposal; keep audit records; lessons learned; update the inventory and risk register |

#### After go-live, where risk grows
- **Drift:** real-world data changes, so accuracy slowly falls although the code is the same. Think of a map that was correct five years ago.
- **Bias reviews:** outcomes must stay fair for all groups, not only on launch day.
- **Retraining:** a retrained model is a **changed** model. It needs testing and approval before it replaces the old one.
- **Reclassifying risk:** a new feature or use (a tool that used to recommend and now decides) can move a system into a higher risk class.

#### Third-party AI
For bought systems the organization cannot see inside, lifecycle control rests on four things: **due diligence** before buying, **AI requirements in the contract**, **independent evidence** such as an ISO/IEC 42001 certificate or audit report, and **ongoing monitoring** after go-live.

## 2. AI security

**Teaching distinction.** Security threats exploit systems, while governance determines who owns the risk, which controls are required, and how effectiveness is verified. Prompt injection is one example relevant to agents and chatbots; model drift, poisoning and access-control failures also apply to predictive AI. A BI analyst may help monitor anomalies while security teams investigate threats.

### AI security (a light touch)
Chapter 15 is mostly for security specialists. For governance, it is enough to know that AI adds new ways to attack a system, and that someone must own each risk.

| Threat | In plain words |
|---|---|
| Data poisoning | Bad data is slipped into the training data so the model learns the wrong thing |
| Adversarial attack | Inputs crafted to fool a model, such as a sticker that makes a camera misread a sign |
| Prompt injection | Hidden instructions in text that make a chatbot ignore its rules |
| Model theft or extraction | Copying a model by sending it many queries and studying the answers |
| Model inversion | Recovering private training data from what the model outputs |
| AI supply chain attack | A tampered pre-trained model, library or dataset is brought in from outside |
| Denial of service | Overloading the system so honest users cannot use it |

*Threat list from Chapter 15. Plain-language examples are ours.*

**What to protect:**
- **Data:** classify and limit access, encrypt and mask sensitive fields, check quality and lineage, set retention, back up.
- **Models:** control access and versions, validate and security-test, approve every change, check outputs, retire safely.
- **Infrastructure:** keep an inventory, harden and patch, strong identity (MFA, least privilege), separate networks, log activity, keep the service available.

**Who does what:** the **CISO** (chief information security officer) and security teams run the controls. The **AI GRC officer** makes sure AI-specific risks are covered and not forgotten.

## 3. Incident management

**Teaching distinction.** Containment limits immediate harm; root-cause analysis determines why the event happened; correction restores operation; corrective action prevents recurrence. For Study Buddy, turning off an incorrect answer feature might contain the harm, updating the source fixes the immediate symptom, and an approval workflow for source-document changes reduces recurrence. The incident is not finished merely because the service works again. Thresholds are illustrative governance criteria and do not replace statutory notification duties.

### AI incident management
#### What is an AI incident?
An **AI incident** is an event where an AI system behaves in a way that **causes or may cause** harm, noncompliance or significant risk. The words *may cause* matter: a near miss is already an incident, and repeated small problems count too.

Consider a bank where the **loan rejection rate for one customer group** rose after a data change. Nothing crashed and nothing was hacked, yet it is clearly an AI incident.

When judging how seriously to take an event, consider: **criticality** of the system, **severity** of the effect, **sensitivity of the data**, **regulation** (a duty to report?), **AI-specific risks** (bias, drift, poisoning, prompt injection) and **recurrence**.

#### Turning "serious" into numbers
Written thresholds mean that two people reach the same severity. The values below are **illustrative**; each organization sets its own.

| Area | Example trigger for higher severity |
|---|---|
| Downtime | A critical AI system is down for more than 30 minutes |
| People affected | 10 or more customers affected |
| Money | Direct loss of USD 10,000 or more |
| Performance | Accuracy falls 10%, or the error rate rises 20% |
| Data | Any exposure of sensitive data |
| Security | Confirmed unauthorized access; a successful prompt injection that bypasses a control |
| Compliance and governance | A regulatory breach; AI deployed or changed without approval |

*Illustrative values based on Table 16.1 (Doshi, 2026).* Some triggers need no number at all: any sensitive data exposure is serious.

#### The framework
![Incident management framework with seven parts](img/fig16_2_incident_framework.png)
*Figure 16.2 — incident management framework. From AI Governance in Practice (Hemang Doshi, Packt, 2026).*

The framework has seven parts: **definition, roles and responsibilities, reporting process, procedures, logging and categorization, communication and escalation, third-party roles**. AI incidents should **join the organization's existing IT, cyber and privacy incident process**, not form a separate one, and be treated as high priority.

#### The incident process in six steps
1. **Triage:** log it, judge severity, decide who must be told.
2. **Investigate:** find the **root cause**, not only the symptom.
3. **Respond:** contain the harm, fix it, check the fix works.
4. **Report:** check legal and contract duties to notify.
5. **Review:** hold a post-incident review and write down lessons.
6. **Document:** keep the evidence and update the register.

Lessons should change policies, risk assessments, controls, monitoring or training.

#### The incident register
AI incidents go into the **common incident register**, tagged as AI (for example "Cybersecurity – AI" or "AI – Fairness"). Fields include ID and date, category, affected system, description, severity, business impact, owner, initial action, root cause, corrective action with owner and due date, regulatory reporting, status, closure date and lessons learned (Table 16.2).

*Invented example:* INC-014 · AI – Accuracy · Study Buddy · wrong exam date given to 40 students · High · owner: Head of Student Services · root cause: old timetable left in the chatbot's sources · action: add a review step, IT, due 30 April · status: open.

The AI GRC officer reviews the register for **repeat incidents, overdue actions and repeated control failures**. The aim is not to close incidents but to strengthen governance.

#### Common pitfalls
No clear definition · a separate process · delayed reporting · a technical-only view · unclear roles · poor escalation · incomplete records · **closing without root cause** · untracked corrective actions · ignoring third-party responsibilities · treating closure as the end. A checklist of 22 items can test whether the process is both documented and working.

## 4. Independent audit

**Worked example — audit evidence.** A bank claims every monthly fairness review is completed. The auditor samples dated review reports, validates population completeness, checks evidence of exceptions and confirms escalation and follow-up. The audit tests control design, implementation and operation; a successful dashboard count alone does not establish the fairness of individual decisions.

### AI audit
![Cartoon: "Why not audit it ourselves?" "Because you shouldn't be the one grading your own homework!"](img/fig17_1_audit_independence.png)
*Figure 17.1 — audit independence. From AI Governance in Practice (Hemang Doshi, Packt, 2026).*

#### Why independent?
Take a hospital that has everything on paper: policy, roles, risk assessment, documentation, testing, oversight, monitoring, an incident process. What is missing is **independent oversight**. The people who run the system also judge it. An independent review might find that accuracy is fine overall but much lower for one patient group. AI audits also go deeper than IT audits: type of AI, training data, model behavior, explainability, human oversight and continuous monitoring.

#### Who does what
- **Audits:** the **internal audit** function, led by the **Chief Audit Officer (CAO)**, with AI knowledge. If skills are missing, an **independent external assessor** (the CAO checks independence and qualifications).
- **Supports:** the **AI GRC officer** coordinates the audit, supplies documents, explains processes, covers AI risks and regulations in the scope, tracks remediation and reports to management. The officer **must not audit controls they are responsible for governing** (self-review).
- **Operates the controls:** system owners, technology leaders and the CISO, who provide evidence and fix findings.

#### What an AI audit examines
Governance and oversight · data quality and integrity · bias and fairness · transparency and explainability · security · privacy and compliance · model performance and reliability · human oversight and accountability · incident management. The auditor checks whether controls are **designed, implemented and operating**, not only whether policies exist. A detailed checklist is Template 11 (Doshi, 2026).

#### How an audit works
Understand the control → obtain evidence → test the control → identify exceptions → assess the risk → document the finding → agree corrective action → follow up.

#### Internal and external audits
- **Internal AI audit:** performed by the organization's internal audit function; independent assurance to management and the committee. ISO/IEC 42001 requires **internal audits**.
- **External AI audit:** performed by an independent third party when expertise or independence is needed. **ISO/IEC 42001 certification** is an external audit by a certification body.

## Review Questions
1. Name the seven lifecycle stages. Choose two and describe the governance checkpoint at each.
2. Why is retirement a governance task? What should happen at that stage?
3. Explain drift. Why must retraining go through approval?
4. What can the organization still do about the lifecycle of a system it buys from a vendor?
5. Give three AI-specific security threats in your own words.
6. Define an AI incident. Why do the words "may cause" matter?
7. Why do organizations write numerical thresholds for incident severity? Give two examples.
8. Describe the six steps of the incident process. Why is root cause analysis important?
9. Why should AI incidents use the common incident register?
10. Why must an AI audit be independent? What does the AI GRC officer do during an audit?
11. List four areas an AI audit examines.
12. What is the difference between an internal and an external AI audit? Which one is ISO/IEC 42001 certification?

---
*Figures in these notes and slides are reproduced from Hemang Doshi, AI Governance in Practice (Packt, 2026), for internal University of Petra classroom use. The University of Petra scenario in the activity is fictional.*
