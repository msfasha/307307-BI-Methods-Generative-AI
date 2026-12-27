# Module 11 — Lifecycle, Incidents and Audit (Lecture Notes)
**Course:** 307307 BI Methods for Generative AI — *AI Governance half* | **University of Petra**
**Reference:** Hemang Doshi, *AI Governance in Practice* (Packt, 2026), Chapters 14, 15, 16 and 17.

> Modules 7 to 10 built the foundations: principles, rules, the management system, the structure and the risk assessments. This operational module follows an AI system **through time**. We govern it across its **lifecycle**, protect it against **AI-specific security threats**, respond when something goes wrong through **incident management**, and finally prove that it all works through an **independent audit**.

![Cartoon: a manager celebrates "The AI is working again. Problem solved!" and the AI GRC officer answers "Not until we find out why it failed!"](img/fig16_1_incident_mgmt.png)
*Figure 16.1 — fixing is not learning. From AI Governance in Practice (Hemang Doshi, Packt, 2026).*

## Learning Objectives
By the end of this module you should be able to:
- Describe the **seven stages of the AI lifecycle** and the governance checkpoint at each one.
- Name the main **AI-specific security threats** and the three things to protect: **data, models and infrastructure**.
- Recognize an **AI incident**, rank its severity and follow the **incident process**, including the **incident register**.
- Explain why an **AI audit must be independent**, what it examines, and what the AI GRC officer does (and does not do) during it.

## 1. Governance across the AI lifecycle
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

### Checkpoints for the bank's multi-agent workflow

| Stage | Concrete check on the lending agent |
|---|---|
| Proposal | Approve read-only retrieval, calculation and recommendation; officer makes final decision |
| Data | Verify lineage, payroll period and access to each customer record |
| Design | Specify which agent calls which tool; require structured outputs and no autonomous final decision |
| Validation | Test missing-unit holds, equivalent earnings, irrelevant documents and attempted unauthorized tool calls |
| Deployment | Verify approved model, prompt, policy-index and tool versions; record authorization |
| Monitoring | Compare input errors by source and subgroup, review denied tool calls and investigate overrides |
| Retirement | Disable endpoints and credentials, handle outstanding applications, update register and retain necessary evidence |

Agents introduce more change surfaces than model weights. A prompt, retrieval index, connector, memory-store schema, tool permission or orchestration rule can change behavior while the prediction model remains the same. Version and test the complete deployed configuration. Test components and end-to-end outcomes.

### After go-live, where risk grows
- **Drift:** real-world data changes, so accuracy slowly falls although the code is the same. Think of a map that was correct five years ago.
- **Bias reviews:** outcomes must stay fair for all groups, not only on launch day.
- **Retraining:** a retrained model is a **changed** model. It needs testing and approval before it replaces the old one.
- **Reclassifying risk:** a new feature or use (a tool that used to recommend and now decides) can move a system into a higher risk class.

### Third-party AI
For bought systems the organization cannot see inside, lifecycle control rests on four things: **due diligence** before buying, **AI requirements in the contract**, **independent evidence** such as an ISO/IEC 42001 certificate or audit report, and **ongoing monitoring** after go-live.

## 2. AI security and agent-specific controls
AI security covers threats to models, data, integration and tools. Threats matter because they can affect confidentiality, integrity, availability and customer outcomes. Governance assigns who owns controls and verifies evidence.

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

### Security examples across the bank's agents

A customer service agent's retrieved document contains a misleading instruction. The text remains untrusted; a service-side policy check decides whether it may access account details. A collections agent accidentally retrieves a different customer’s history due to incorrect case isolation. Authorization must apply to the underlying retrieval, not just the user interface. A fraud agent is flooded with requests; rate limits and a manual fallback maintain service. A vendor supplies a changed model or tool connector; verify provenance and test the new configuration before allowing it into service.

A defense-in-depth approach combines least privilege, input and output validation, separate customer contexts, tool-call validation, approval gates, rate limits, version controls and independent monitoring. A prompt instruction is not a security boundary. Test that a forbidden tool action fails even when the generative component requests it.

**What to protect:**
- **Data:** classify and limit access, encrypt and mask sensitive fields, check quality and lineage, set retention, back up.
- **Models:** control access and versions, validate and security-test, approve every change, check outputs, retire safely.
- **Infrastructure:** keep an inventory, harden and patch, strong identity (MFA, least privilege), separate networks, log activity, keep the service available.

**Who does what:** the **CISO** (chief information security officer) and security teams run the controls. The **AI GRC officer** makes sure AI-specific risks are covered and not forgotten.

## 3. AI incident management
### What is an AI incident?
An **AI incident** is an event where an AI system behaves in a way that **causes or may cause** harm, noncompliance or significant risk. The words *may cause* matter: a near miss is already an incident, and repeated small problems count too.

In our fictional bank, imagine that the **loan rejection rate for one customer group** rose after a data change. Even with no outage or attack, the rise warrants investigation and escalation if the bank’s incident criteria are met.

When judging how seriously to take an event, consider: **criticality** of the system, **severity** of the effect, **sensitivity of the data**, **regulation** (a duty to report?), **AI-specific risks** (bias, drift, poisoning, prompt injection) and **recurrence**.

### Turning "serious" into numbers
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

### The framework
![Incident management framework with seven parts](img/fig16_2_incident_framework.png)
*Figure 16.2 — incident management framework. From AI Governance in Practice (Hemang Doshi, Packt, 2026).*

The framework has seven parts: **definition, roles and responsibilities, reporting process, procedures, logging and categorization, communication and escalation, third-party roles**. AI incidents should integrate with existing IT, cyber, privacy and operational incident arrangements. Prioritize according to predefined severity and escalation criteria.

### The incident process in six steps
1. **Triage:** log it, judge severity, decide who must be told.
2. **Investigate:** find the **root cause**, not only the symptom.
3. **Respond:** contain the harm, fix it, check the fix works.
4. **Report:** check legal and contract duties to notify.
5. **Review:** hold a post-incident review and write down lessons.
6. **Document:** keep the evidence and update the register.

Lessons should change policies, risk assessments, controls, monitoring or training.

### The incident register
AI incidents go into the **common incident register**, tagged as AI (for example "Cybersecurity – AI" or "AI – Fairness"). Fields include ID and date, category, affected system, description, severity, business impact, owner, initial action, root cause, corrective action with owner and due date, regulatory reporting, status, closure date and lessons learned (Table 16.2).

**Worked incident record:** INC-014, AI – income validation, lending agent, confirmed required hold breached. New payroll feed supplied blanks instead of a previously used missing-value code. Lending owner pauses the scoring path, data lead fixes the normalization and risk team verifies regression tests. Retain source timestamps, versions, affected application IDs, decisions and corrective actions. Reassess cases before closure. Check applicable reporting duties with compliance.

### BI incident triage

The internal warning threshold is a rate above 5%. Before release, 4/200 files had missing pay units (2%). After release, 12/150 (8%). The rise is 6 percentage points, or fourfold. Confirm comparable data definitions and populations. If policy required a hold and records reached scoring before the hold, open an incident under the bank's criteria.

Thirty flagged scoring events include six extra retries, leaving 24 distinct applications. Fifteen distinct applications were corrected before decision. Prioritize the other nine for reassessment. The number requiring review is not the number wrongfully denied. Preserve evidence, contain further exposure and distinguish confirmed facts from hypotheses about causation.

### Investigation and root cause

A symptom is an unusual rejection trend. The immediate defect is an unrecognized blank payroll period. The root cause may include inadequate contract change notice, schema validation, missing regression tests or a bypassed approval process. Trace causal evidence from source record to decision. Fix systemic causes as well as individual records. A containment rollback prevents new exposure but does not rectify existing decisions.

The AI GRC coordinator reviews repeat incidents, overdue actions and recurring control failures. The incident register connects these lessons to the risk register, change management and management review.

### Common pitfalls
No clear definition · a separate process · delayed reporting · a technical-only view · unclear roles · poor escalation · incomplete records · **closing without root cause** · untracked corrective actions · ignoring third-party responsibilities · treating closure as the end. A checklist of 22 items can test whether the process is both documented and working.

## 4. AI audit
![Cartoon: "Why not audit it ourselves?" "Because you shouldn't be the one grading your own homework!"](img/fig17_1_audit_independence.png)
*Figure 17.1 — audit independence. From AI Governance in Practice (Hemang Doshi, Packt, 2026).*

### Why independent?
Consider our bank, which has everything on paper: policy, roles, risk assessment, documentation, testing, oversight, monitoring, an incident process. What is missing is **independent oversight**. The people who run the system also judge it. An independent review might find that accuracy is fine overall but much lower for one applicant group. AI audits also go deeper than IT audits: type of AI, training data, model behavior, explainability, human oversight and continuous monitoring.

### Who does what
- **Audits:** the **internal audit** function, led by the **Chief Audit Officer (CAO)**, with AI knowledge. If skills are missing, an **independent external assessor** (the CAO checks independence and qualifications).
- **Supports:** the **AI GRC officer** coordinates the audit, supplies documents, explains processes, covers AI risks and regulations in the scope, tracks remediation and reports to management. The officer **must not audit controls they are responsible for governing** (self-review).
- **Operates the controls:** system owners, technology leaders and the CISO, who provide evidence and fix findings.

### What an AI audit examines
Governance and oversight · data quality and integrity · bias and fairness · transparency and explainability · security · privacy and compliance · model performance and reliability · human oversight and accountability · incident management. The auditor checks whether controls are **designed, implemented and operating**, not only whether policies exist. A detailed checklist is Template 11 (Doshi, 2026).

### How an audit works
Understand the control → obtain evidence → test the control → identify exceptions → assess the risk → document the finding → agree corrective action → follow up.

### Worked audit test

**Criterion:** each input with an unknown pay period must enter a hold queue before the scoring tool is invoked.

**Population:** start from source files containing missing pay units, not from only the files with documented holds. Select 20 source files, reconcile IDs, compare scoring and hold timestamps, check version and permissions, then investigate exceptions.

**Observation:** two sampled files were scored before the hold, a 2/20 = 10% exception rate within the sample. The sample alone does not establish portfolio-wide rates or actual harm.

**Finding:** the hold control was not operating as required in these sampled cases, exposing applicants to possibly incorrect recommendations. Management assigns corrective action, a due date, regression tests and reassessment. Audit independently checks supporting evidence before closing the finding. Separate design adequacy, implementation and operating effectiveness.

### Example audit evidence for different agents

| Agent | Criterion | Evidence and test |
|---|---|---|
| Customer service | Only authorized account details can be retrieved | Independently test identity checks and sample access-denial logs |
| Lending | Missing pay units are held before scoring | Compare source timestamps against tool and review logs |
| Fraud | Consequential holds comply with assigned authority and review rules | Sample hold decisions, approvers, duration and reviewed exceptions |
| Collections | Communication follows approved contact and identity rules | Sample event logs and compare against approved procedure |

An independent audit does not necessarily certify that every decision is correct. It assesses evidence against defined criteria, states sampling limitations, communicates findings and follows up. Management owns remediation.

### Internal and external audits
- **Internal AI audit:** performed by the organization's internal audit function; independent assurance to management and the committee. ISO/IEC 42001 requires **internal audits**.
- **External AI audit:** performed by an independent third party when expertise or independence is needed. **ISO/IEC 42001 certification** is an external audit by a certification body.

## 5. Integrated operational workshop

The worksheet provides 28 flagged events with four extra retries and three confirmed instances of scoring before the required hold. Identify a test that should have caught the defect. Distinguish alerts from incidents, calculate the rate among flagged applications and document an audit finding. Set separate conditions for restart (safe operation demonstrated and authorized) and incident closure (affected decisions reassessed, causes addressed, reporting considered and follow-up completed).

The bank learns from evidence across the entire lifecycle. An actual incident may require immediate containment before investigation is complete. Maintain a manual fallback to protect applicants while the team verifies the fix.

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
*Figures in these notes are reproduced from Hemang Doshi, AI Governance in Practice (Packt, 2026), for internal University of Petra classroom use. The fictional bank and figures are teaching examples.*
