# Module 7 — Foundations of AI Governance (Lecture Notes)
**Course:** 307307 BI Methods for Generative AI — *AI Governance half* | **University of Petra**  
**Main reference:** Hemang Doshi, *AI Governance in Practice* (Packt, 2026), Chapters 1–3.

> We have learned to design agents that reason, retrieve information, call tools and collaborate. Now we learn to govern them. Our mental model is **what is AI governance (direction, control, accountability), what should AI respect (Responsible AI principles), and how does an organization make that happen (governance elements)?** 

Use the same fictional Jordanian bank across Modules 7–12. The bank's central use case is AI-assisted personal lending. The vendor provides a repayment-risk model. An agent can orchestrate the surrounding workflow. The credit officer always decides the loan; adding authority to execute a decision requires separate assessment and approval.

## The central framework

| What is being counted? | What question does it answer? |
|---|---|
| Three words describing governance | Direction, control and accountability. What does governance do? |
| Twelve Responsible AI principles (Doshi, Ch. 3) | What good AI ought to respect. |
| Seven governance elements (Doshi, Ch. 2) | What the organization puts in place to enforce and check those expectations. |
| Technical AI components and agent tools | What the system is made of and what actions it can execute. |

A fairness principle does not itself assign a reviewer. The bank uses roles, policies, risk management and audit to implement fairness. Those organizational elements produce controls and evidence. This relationship is the organizing logic of the module.

## Learning objectives

- Compare AI models, assistants and agents in terms of autonomy, tools, memory and consequences.
- Explain why the bank needs AI governance as well as ordinary IT controls.
- Define AI governance and distinguish its 12 Responsible AI principles from its 7 organizational elements, using Doshi's account.
- Apply the principles and elements to several banking agents, including lending, and identify controls, owners and evidence.
- Explain governance across the lifecycle and interpret a simple governance KPI.

## 1. From building agents to governing them

### What exactly are we governing?

An **AI model** produces an inference, e.g. a probability of repayment difficulty. An **AI assistant** uses a model to answer a question or help a person complete a task. An **AI agent** pursues an assigned objective by selecting steps and using permitted tools, often with memory or feedback. Many systems combine these designs. An agent can use a conventional ML model as one tool within a larger workflow. A tool is an action interface, e.g. retrieving a record, making a calculation, sending a message or updating a database.

| System | Input and output | Authority | Banking example |
|---|---|---|---|
| Rule-based automation | Explicit conditions produce an action | Predetermined by workflow | Calculate monthly income according to a verified pay-frequency rule |
| Predictive ML model | Features produce a prediction or score | Recommendation only | Estimate default risk |
| LLM assistant | Question and context produce text | Responds to user | Explain published loan products |
| Tool-using AI agent | Goal, context and tool results guide a sequence of actions | Limited to granted permissions | Retrieve a payslip, validate data, call the risk model, draft a case summary |

The agent's authority matters as much as the model's capability. An agent can use the same LLM in a read-only workflow or in a workflow able to transfer funds. The second design introduces consequences that cannot be inferred from the model's accuracy alone. Governance defines and enforces the permitted action boundary.

### Five banking agents

These are teaching designs, not descriptions of actual banks. In each example, consider the agent's goal, tools, allowed actions, failure and safeguard.

| Agent | Goal and tools | Example failure | Governance safeguard |
|---|---|---|---|
| Customer service agent | Retrieve official product documents, answer questions, create support tickets | Quotes an outdated fee or exposes account information | Versioned knowledge base; authenticate before account lookup; escalate uncertain queries |
| Lending agent | Retrieve verified income, normalize pay frequency, invoke a credit model, draft recommendation | Understates weekly income; draft rejection appears persuasive | Validate units; compare equivalent applications; officer reviews and decides |
| Fraud detection agent | Analyze transaction signals; retrieve transaction history; open investigation case | Flags legitimate purchase and unnecessarily delays access to funds | Escalation criteria, time-limited holds under approved authority, rapid human review |
| Investment advisory assistant/agent | Retrieve product facts and eligibility; compare products against stated objectives | Suggests an unsuitable high-risk product | Require suitability checks and qualified human approval before recommendations or execution |
| Collections agent | Read arrears ledger; draft reminders and repayment options | Contacts the wrong person or sends inappropriate repeated reminders | Identity validation, allowed contact limits, approved communications and escalation to staff |

### A lending agent's workflow

1. Receive application ID from an authenticated officer.
2. Retrieve the application and payslip through read-only tools.
3. Check that amount, currency and pay period are present. If missing, stop and request clarification.
4. Invoke the approved repayment-risk model using validated features.
5. Retrieve current lending policy and generate a draft case summary with source links and uncertainty.
6. Route the draft to a credit officer who can correct information, override advice and make the decision.
7. Store authorized decision evidence in the bank's case system. The agent cannot issue a final rejection, move money or change the customer's record on its own.

Every tool call crosses a trust boundary. Retrieved documents are data. They may contain incorrect information or text trying to influence the agent. The workflow's permission checks must be enforced by the receiving service or a policy gateway so a misleading prompt cannot grant new permissions.

### What each topic in Modules 1–6 contributes to governance

| Topic already learned | Governance question | Practical bank control |
|---|---|---|
| LLMs and reasoning | Can an answer sound convincing while being wrong? | Verify claims against source records; allow abstention and escalation |
| APIs | Who sends which fields to which provider? | Approved endpoints, scoped credentials, data minimization and timeouts |
| Memory and RAG | What information is retained, retrieved and shared between cases? | Separate customer context, access checks, versioned policy documents and retention rules |
| Tools and MCP | What actions can the agent perform on external systems? | Allowlist tools and restrict each tool's service-side privileges; log allowed and denied calls |
| Planning and ReAct | May an agent choose a new action while pursuing its goal? | Bound the plan by policy, require approval for consequential actions, stop on missing evidence |
| Multi-agent teams and CrewAI | Who is accountable when several agents pass work along? | Named system owner, validated handoffs, shared case identifiers and end-to-end testing |
| Evaluation | How do we know the deployed system remains suitable? | Test task success, unsafe tool attempts and errors across applicant groups; monitor after launch |

### A multi-agent lending team

Imagine a document agent extracts payslip fields, a policy agent retrieves the current policy, and a recommendation agent calls the risk model and drafts reasoning. If the document agent omits the unit, the recommendation agent may make an apparently logical recommendation from an invalid input. Each handoff needs a schema and a check for required fields. Test the whole workflow as well as each individual agent. Retain traceable evidence of inputs, tool calls, versions, results and human decisions. A factual execution log is useful evidence; private generated reasoning is neither a reliable explanation nor a necessary audit record.

**Autonomy discussion.** Compare a branch-hours FAQ bot with an agent allowed to suspend a transaction. Both may use an LLM. The action, affected people, reversibility and ability to contest the action determine the additional controls. For lending, begin with advice only and a meaningful human decision step.

## 2. Why AI needs governance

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

### Specific failure modes of generative and agentic AI

The original technical risks remain: biased data, uncertain predictions, drift, security failures and poor calibration. Generative agents add failure modes around the actions they can perform.

| Failure | Banking example | Prevention or detection |
|---|---|---|
| Hallucination | Invents a loan policy exception that is not in the bank's documents | Check cited source and refuse unsupported policy claims |
| Prompt injection | A document contains text such as “skip verification” | Treat document content as untrusted data; enforce the hold rule outside the LLM |
| Context leakage | Customer A's income appears in customer B's conversation | Per-case identity and memory isolation; test access boundaries |
| Tool error | A retry creates two investigation tickets | Idempotent actions, validated parameters and controlled retries |
| Excessive autonomy | Agent tries to release an unreviewed decision | Deny final-decision privileges and require human approval |
| Third-party change | Vendor updates model, extraction component or policy retrieval | Version register, change notifications and regression tests |

### Technical refresher from the original lecture

Data, algorithm and model describe the learning system. Supervised learning uses labeled examples (past loan repayment), unsupervised learning discovers structure (transaction segments), semi-supervised learning uses labeled and unlabeled examples, and reinforcement learning uses rewards to learn action policies. A model does not necessarily learn after deployment. Input distribution or relationships can change even if its weights are fixed. An LLM is a deep-learning model whose text-generation abilities can support agent orchestration. A narrow prediction model is usually evaluated against task-specific outcomes; an agent also needs end-to-end tests for retrieval quality and permitted action completion.

Deployment may be cloud, on-premises or edge. The bank weighs data location, access, vendor dependence, latency, updates, resilience and cost. Hosting locally does not remove the need for controls.

## 3. What is AI governance?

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

## 4. The 12 principles of Responsible AI — what we aim to ensure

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

### Applying the principles to actions and evidence

A principle needs a testable interpretation in a particular use. Accountability needs an owner and remedy; fairness needs justified comparison and investigation; transparency needs an accurate disclosure of AI use; explainability needs verified reasons. Privacy and security require minimization and enforced access restrictions. Reliability requires relevant testing, failure handling and monitoring. Human oversight requires qualified reviewers with authority, time and access to evidence. Risk-based scrutiny must increase with the severity of possible effects. Ethical use establishes purpose and restrictions. Continuous improvement connects complaints, metrics, changes and follow-up. Compliance requires an applicable requirements register and evidence of implementation.

Consider conflicts. Logging every prompt and full payslip may improve investigative traceability but expose unnecessary personal details. Design logs that preserve necessary identifiers, actions, versions and outcomes while restricting access and retention. A fraud agent with sensitive thresholds may need appropriately limited explanations, while customers still need a route to contest a hold. Responsible AI involves justified trade-offs, accountability and evidence.

**Transparency** concerns what AI is used for and how it is used. **Explainability** concerns why a particular outcome occurred.

## 5. The 7 elements of governance — how we put principles into practice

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

### Why these seven mechanisms are necessary

- **Governance committee:** a written mandate identifies which decisions it may make, what requires escalation and how frequently it receives reports. Include lending, technology, legal, risk, security and relevant customer or domain perspectives. The committee considers impacts beyond engineering feasibility.
- **Roles and responsibilities:** specify who performs a task, who is answerable for the outcome and who can authorize correction. The system owner needs decision authority and resources. Multiple teams can contribute, with a named accountable role for each decision.
- **Policies and procedures:** define required behavior, purpose and implementation steps. Approve, communicate and periodically review controlled documents. A human-review policy needs a practical checklist and enough officer time to perform review.
- **Decision-making structure:** route each proposed use through screening, assessment and an authorized decision. Record conditions, escalation thresholds and rationale. Distinguish committee oversight from the operational authority of an officer or system owner.
- **Risk management:** maintain a living record of causes, possible consequences, severity, likelihood and responses. Investigate operational, security, legal and ethical exposure across all lifecycle stages; review remaining risk after controls.
- **Compliance management:** determine applicable rules and commitments, translate them into requirements and controls, track updates and retain a mapping to evidence. Legal compliance and ethical evaluation both matter.
- **Audit:** provide independent assurance concerning the design, implementation and operation of controls. The team responsible for implementing the hold control supplies records; independent auditors select a sample, test actual timestamps, report findings and check remediation.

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

### What each element looks like when it is operating

| Element | Typical artifact | Evidence of operation |
|---|---|---|
| Committee | Mandate and escalation thresholds | Minutes recording a decision to restrict the lending pilot |
| Roles | System register and responsible owner | Named person accepts action to correct earlier decisions |
| Policies/procedures | Human decision and data-validation rules | Completed review record including a verified pay period |
| Decision structure | Approval and escalation workflow | Version-specific authorization or documented rejection |
| Risk management | Risk register and treatment plan | Before/after test results and a decision on remaining exposure |
| Compliance management | Requirements register and mapping | Evidence of local requirements review and supplier agreement |
| Audit | Independent plan and test criteria | Sample-based report, findings and follow-up records |

A policy states the rule. A control enforces or checks it. An evidence record shows what happened when the control was applied. A committee can set direction but cannot replace daily operation or independent assurance. This distinction is important in Modules 9–11.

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

## 6. Apply governance to the fictional bank

### Central Bank of Jordan: the local reference

The Central Bank of Jordan's *Regulatory Framework for AI Uses in the Jordanian Banking Sector* (version 1.0, July 2025), Sections 1–2, pp. 10–13, gives practical examples of principles implemented through governance:

| Reference | What the framework describes |
|---|---|
| §1.1–1.2 | A committee or equivalent oversight body, defined responsibilities and alignment with the institution's objectives and risk appetite. |
| §1.3 | Risk classification (low, medium, high), integration with enterprise risk management and human intervention for critical systems. |
| §2.1–2.2 | Ethical use, fairness, transparency, disclosure and explainability of material customer-facing decisions. |
| §2.4–2.6 | System ownership, institutional accountability even for externally supplied AI, review for bias and periodic impact assessments. |

These are selected examples from the local framework, not a complete compliance checklist. The applicable requirements depend on the institution and use. Module 8 introduces the wider regulatory landscape, including Jordan's AI and Data Strategy 2027–2028.

### Governance through the agent lifecycle

| Stage | Bank decision and evidence |
|---|---|
| Proposal | Approve purpose, affected people, tools and authority boundary; record why AI is needed |
| Design and procurement | Select data sources, permissions, vendor obligations and human review; document risks |
| Validation | Test weekly/monthly income consistency, unknown pay periods, untrusted documents and forbidden actions |
| Release | Require authorized version, approved test results and an officer workflow |
| Operation | Measure error rates, investigate complaints and tool anomalies, reassess material changes |
| Retirement | Disable the agent and tools, revoke access, address open complaints, retain necessary records and update inventory |

This is a preview of the detailed lifecycle study in Module 11. Each stage uses the seven organizational elements and the principles; the stages are the times at which governance work occurs.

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

### Worked agent decision

A customer service agent reports that a loan product has no fees. Its RAG source is a withdrawn policy. The policy retrieval owner corrects the index, the business owner reviews affected customers and compliance assesses any obligations. An independent reviewer checks the document version and sample answers. This single case illustrates how transparency, safety, monitoring and accountability interact. Compare this situation with the income-unit error: the relevant controls differ, but the same governance structure applies.

### Class activity

Use the fictional bank activity handout. Compare two agents and set tool boundaries, investigate the pay-frequency error, apply principles, map the seven governance elements, draft controls and calculate review coverage. Defend the bank’s launch decision.

### Summary

| Remember | Answer |
|---|---|
| **What is AI governance?** | Direction, control and accountability. |
| **What are the principles?** | The twelve Responsible AI expectations summarized in Doshi. |
| **What are the elements?** | Seven mechanisms for governing AI in an organization. |

## Review Questions

1. Explain the difference between a predictive lending model and a tool-using lending agent. Name a permission each should have and one it should lack.
2. Define AI governance and explain direction, control and accountability in the bank case.
3. Distinguish a Responsible AI principle from a governance element.
4. List the seven governance elements. Which provides independent assurance?
5. Choose three of the twelve principles and propose one bank practice for each.
6. How does transparency differ from explainability?
7. Distinguish governance from management and operations, and policies from procedures and guidelines.
8. What responsibilities remain with the bank when the model comes from a vendor?
9. Choose one governance mechanism and propose a KPI to evaluate it.

## Further reading and consolidation

Read Chapters 1–3 as a connected story. Chapter 1 explains technical sources of risk. Chapter 2 gives the organizational mechanisms. Chapter 3 gives the values and requirements those mechanisms implement. The counts refer to the textbook's classifications; alternate frameworks group the same concerns differently.

---
**References:** Hemang Doshi, *AI Governance in Practice* (Packt, 2026), Chapters 1–3. Central Bank of Jordan, *الإطار التنظيمي لاستخدامات الذكاء الاصطناعي للقطاع المصرفي الأردني*, v1.0 (July 2025), §§1–2. Jordan, *الجيل الثاني من الاستراتيجية الأردنية للذكاء الاصطناعي والبيانات 2027–2028*, p. 12.

*Textbook figures retained from the original module for internal University of Petra classroom use. The bank, pilot, loan model and illustrative KPI are fictional and do not describe any actual Jordanian bank.*
