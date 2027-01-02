# Module 7 — Foundations of AI Governance

University of Petra · 307307 BI Methods for Generative AI · 20261

How organizations set direction, oversee decisions and assign responsibility.

Examples and test data are fictional. Agent examples illustrate the concepts and can be skipped during the lecture.

## 1. Who has authority to decide?

Two managers independently order the same equipment. Both follow their budgets, yet the organization pays twice. Ask students to locate the missing decision rule before blaming either manager. This distinction between individual performance and organizational design motivates governance.

**Discussion.** Could competent people still produce a bad outcome?

Yes. Each manager saw a local need. Neither could see the other order or knew who had final authority.

## 2. What is governance?

Governance allocates decision rights, sets expectations and establishes oversight. A decision right is authority to make a particular choice. Accountability means a named person must explain the outcome and secure a remedy when needed. These three questions are a teaching framework for examining any organization.

Governance is the system by which an organization is directed and held accountable.

- **Direction** — Who sets objectives and limits on acceptable action?
- **Oversight** — Who checks decisions and responds to warning signs?
- **Accountability** — Who must explain outcomes and arrange corrections?

**Agent example — A purchasing agent may draft an order. Only an authorized employee may approve it.**

**Discussion.** Does a written rule guarantee good governance?

No. Staff need a way to follow it, someone must check that it works and someone must respond when it fails.

## 3. How does governance differ from management?

The same individual may perform different functions in a small organization. Classify the decision by its purpose. Setting a requirement, designing the process and carrying out a check are distinct activities even if one person performs all three.

| Level | Central question | Example from purchasing |
|---|---|---|
| Governance | What limits and responsibilities should apply? | Leadership requires independent approval for large orders. |
| Management | How will teams meet the requirement? | A manager assigns reviewers and configures approval limits. |
| Operations | What happens on this request? | A reviewer checks the order against existing purchases. |

**Agent example — An agent can flag a duplicate. A designated reviewer decides whether to cancel it.**

**Discussion.** Who should decide whether to raise an approval limit?

The person or body with delegated authority over the policy. A reviewer can recommend a change using evidence from previous orders.

## 4. What changes when governance is missing?

A technical safeguard can be part of governance when it implements a decision about responsibility or acceptable risk. For example, a backup is useful only if a responsible person ensures it can be restored. The consequences determine how demanding the safeguard should be.

| Setting | Without clear oversight | With governance |
|---|---|---|
| Management | Two teams purchase the same equipment. | A shared register and a named approver prevent duplicate orders. |
| Software | A release deletes valid records and nobody can restore them. | A release owner requires recovery tests and a rollback plan. |
| AI | An unreliable prediction removes qualified candidates from review. | A hiring lead checks missed candidates and provides a review route. |

**The common question is who can detect a mistake and act on it.**

**Discussion.** Which control detects a failure after it occurs?

Reviewing missed candidates can reveal errors in earlier screening. Approval before purchase primarily prevents a mistake. Some controls serve both purposes.

## 5. What does AI add to software governance?

AI systems still need release controls, security and recovery procedures. A learned model adds statistical uncertainty. A classifier trained on last year’s requests may perform poorly on new terminology. This change in the conditions of use can affect outcomes without a software release.

| Question | Fixed-rule software | AI using a learned model |
|---|---|---|
| Where does behavior come from? | Developers specify the rule, such as a minimum age. | Training examples influence how the model classifies a request. |
| What should we test? | Boundary values, permissions and expected outputs. | Also test data coverage, error rates and differences across groups. |
| What can change? | Code, configuration and connected services. | The population or language may change while the model stays fixed. |

**Agent example — Test both the classification of a request and permission to act on it.**

**Discussion.** Can a repeatable prediction still be unreliable?

Yes. The same input can consistently produce the same wrong prediction. Repeatability alone gives no assurance that the prediction is correct.

## 6. What is AI governance?

AI governance covers the choices to develop, acquire, deploy, change and withdraw AI. Organizations must examine how people use outputs. A ranking may influence who receives attention even when a person formally signs the final decision.

AI governance assigns authority and oversight throughout the life of an AI system.

- **Before use** — Define a legitimate purpose, affected people and unacceptable harms.
- **During use** — Check actual results, investigate complaints and allow intervention.
- **When use changes** — Reassess evidence, restrict harmful uses or retire the system.

**Agent example — Permission to summarize a complaint does not include permission to close it.**

**Discussion.** Why revisit a tool that was already approved?

Approval relied on assumptions about purpose, population and consequences. A new use may invalidate the original evidence.

## 7. Can 90% accuracy hide a serious problem?

Compute overall accuracy by dividing all correct predictions by all requests. The larger group has four times the influence of the smaller group. The 37.5 percentage point gap warrants investigation. Twenty observations provide limited evidence about the true error rate. Examine labeling quality, topic mix and representative samples before drawing conclusions about causes.

| Request language | Correct classifications | Errors |
|---|---|---|
| Language A | 78 of 80 correct (97.5%) | 2 requests routed incorrectly |
| Language B | 12 of 20 correct (60%) | 8 requests routed incorrectly |
| Overall | 90 of 100 correct (90%) | 10 errors, including 8 in language B |

**Agent example — A routing agent may need a human fallback for requests it frequently misclassifies.**

**Discussion.** Would averaging the two percentages give overall accuracy?

No. Their simple average is 78.75%, giving equal weight to each language. The observed request mix gives 90%. The two measures answer different questions.

## 8. How do principles relate to governance?

The next three slides group the twelve principles from the course reading by teaching theme. The seven elements that follow describe organizational arrangements. A principle can guide several arrangements, and one arrangement can serve several principles.

Responsible AI describes the qualities and conduct expected of AI systems and their users.

- **Principle** — Fairness calls for examining unjustified differences in treatment.
- **Governance** — An accountable owner must investigate disparities and decide what to change.
- **Evidence** — A report shows errors by group, decisions taken and results after correction.

**The course uses 12 principles and 7 organizational elements. Other sources group these ideas differently.**

**Discussion.** Is fairness a committee?

Fairness is a goal. A committee is one structure that can require evidence of progress toward that goal.

## 9. How should people be treated?

Transparency describes the process. Explainability helps someone understand an outcome. An explanation must be faithful to the actual decision. A plausible explanation generated after the event can mislead if the stated reason played no role.

| Principle | Meaning | Illustration |
|---|---|---|
| Accountability | Someone answers for outcomes and corrective action. | A service owner investigates lost applications. |
| Fairness and non-discrimination | Avoid unjustified differences in treatment. | Test whether equivalent qualifications receive similar rankings. |
| Transparency | Disclose where and how AI is used. | A notice explains that AI prioritizes requests. |
| Explainability | Provide understandable reasons for a result. | A user learns which missing document caused a delay. |

**Agent example — Disclosing an agent’s identity and explaining its recommendation serve different purposes.**

**Discussion.** How could someone test an explanation?

Compare the stated reason with the recorded inputs, decision rule and review history. Correcting the relevant input can provide additional evidence.

## 10. What protects people when systems fail?

A system may operate reliably while exposing private data. It may also be secure yet give unsafe advice. Evaluate each property with evidence suited to the harm. Effective human oversight requires time, relevant information and authority to intervene.

| Principle | Meaning | Illustration |
|---|---|---|
| Privacy and data protection | Limit collection and protect personal information. | A timetable search requires no identity document. |
| Security and resilience | Prevent misuse and recover from disruption. | Restrict access and test service recovery. |
| Safety and reliability | Reduce harm and perform consistently. | Check warnings against verified sensor readings. |
| Human oversight | Give people the means to question or stop outcomes. | A supervisor can suspend faulty recommendations. |

**Agent example — A scheduling agent can suggest a meeting without revealing private calendar entries.**

**Discussion.** Is a confirmation button sufficient oversight?

Only if the reviewer can understand the proposed action, reject it and choose a meaningful alternative before harm occurs.

## 11. How should organizations sustain responsible use?

These four principles concern decisions over time. A lawful use can still raise ethical concerns. A useful review asks who benefits, who bears errors and whether a less intrusive option could achieve the same purpose.

| Principle | Meaning | Illustration |
|---|---|---|
| Risk-based approach | Match safeguards to likely harm and severity. | Review safety alerts more closely than spelling suggestions. |
| Ethical and responsible use | Ask whether the purpose is justified. | Reject a proposal to exploit a user’s distress. |
| Continuous monitoring and improvement | Detect changes and verify corrections. | Retest routing after new vocabulary appears. |
| Compliance with laws and standards | Identify applicable duties and commitments. | Document how data retention requirements are met. |

**Agent example — Reassess risk when an agent gains permission to publish content.**

**Discussion.** Should every application receive identical scrutiny?

No. Consider severity, likelihood, scale and reversibility. An inaccurate public warning deserves closer review than an optional spelling suggestion.

## 12. What are the seven elements of governance?

The course reading describes seven complementary elements. Organizations can assign them to existing functions. A committee brings people together, whereas a decision-making structure specifies which people may approve which choices. The next two slides illustrate the distinction.

The seven elements describe how organizations organize and check decisions.

- **Who oversees?** — 1. Governance committee. 2. Roles and responsibilities.
- **How are decisions made?** — 3. Policies and procedures. 4. Decision-making structure.
- **How are results checked?** — 5. Risk management. 6. Compliance management. 7. Audit.

**These three questions group the seven elements for study. They add no new requirements.**

**Discussion.** Does every organization need seven departments?

No. These elements describe functions. Small teams can combine duties while preserving appropriate independence for review.

## 13. Who sets rules and makes decisions?

A policy expresses what must happen. A procedure specifies how to do it. Delegation gives a person power to act within limits. Escalation directs exceptional decisions to someone with greater authority.

| Element | Function | Illustration |
|---|---|---|
| Governance committee | Reviews significant proposals across disciplines. | Evaluates a new use for employee data. |
| Roles and responsibilities | Assigns ownership and operational duties. | A service lead owns outcomes. Engineers maintain the system. |
| Policies and procedures | State requirements and steps to follow. | A policy allows appeals. A procedure explains how to file one. |
| Decision-making structure | Sets approval limits and escalation routes. | Staff correct records. Leadership approves a new purpose. |

**Agent example — A team lead can correct a reply. Expanding the agent’s permissions requires separate approval.**

**Discussion.** Why distinguish ownership from permission?

An owner answers for outcomes but may need independent approval to expand a system’s purpose or accept a major risk.

## 14. How do risk, compliance and audit differ?

Risk assessment considers uncertain future events. Compliance checks obligations. Audit tests evidence independently against defined criteria. Teams can monitor themselves during ordinary operations, while independent review provides additional assurance.

| Element | Main question | Illustration |
|---|---|---|
| Risk management | What could go wrong and how can we reduce harm? | Identify missed urgent messages and introduce secondary review. |
| Compliance management | Which requirements apply and how do we meet them? | Compare review times with applicable obligations and policies. |
| Audit | Can independent examination confirm that controls work? | Sample records to verify that urgent messages were reviewed on time. |

**Agent example — An audit can compare an agent’s recorded actions with its approved permissions.**

**Discussion.** Does passing an audit eliminate risk?

No. An audit has a scope, a time period and a sample. New risks and unobserved failures can remain.

## 15. Who answers for AI supplied by a vendor?

A supplier can test a model in a controlled environment. The organization using it knows the local workflow and population. Their evidence must be combined. Assign responsibility for reporting defects, pausing use and informing affected people before deployment.

- **Leadership** — Sets limits on acceptable risk and assigns authority for major decisions.
- **Service owner** — Decides how outputs affect people and arranges remedies for errors.
- **Supplier and technical team** — Test the model, document limitations and verify local integration.
- **Independent reviewer** — Examines evidence and challenges unsupported claims about performance.

**Agent example — A supplier provides the model. The deploying organization chooses which tools it may use.**

**Discussion.** Why might strong vendor results fail locally?

Different languages, input formats or user behavior can change performance. A local test should reflect actual conditions.

## 16. How does a principle become a testable control?

A review procedure should specify who acts, what information they inspect and when they must intervene. The reviewer may uphold an accurate result. Count both corrected and unchanged decisions when checking whether reviews are substantive.

A control is a specific safeguard. Evidence lets someone check whether it worked.

- **Principle** — Human oversight requires a meaningful chance to challenge an outcome.
- **Control** — An authorized reviewer examines disputed classifications and can correct them.
- **Evidence** — Records show the original result, reasons for review and final action.

**Agent example — A log of proposed actions alone cannot prove that a person approved them.**

**Discussion.** What is missing from the instruction to monitor quality?

A measure, an owner, a review interval and a response to poor results. For example, a service lead reviews misrouted requests weekly and investigates any missed urgent case.

## 17. What should happen after a pattern of errors?

Separate the immediate remedy from prevention. Correcting future output does little for people who already missed a deadline. Students should propose who can authorize a remedy and identify what evidence would justify resuming the service.

A translation tool omits deadlines from some notices. Several recipients miss a filing date.

- **Respond** — Identify affected notices and arrange a route for individual remedies.
- **Investigate** — Compare source and translated text across languages and formats.
- **Verify** — Retest dates and deadlines before restoring automatic publication.

**Agent example — Hold publication when an agent cannot verify a deadline against the source.**

**Discussion.** Would a high average translation score settle the issue?

No. Test the specific failure that caused harm. Measure preservation of critical dates and review representative notices with qualified readers.

## 18. What should you take into Module 8?

Use the worksheet to connect one principle to an organizational element, a control and a record. Encourage students to defend why their evidence is relevant. A good answer distinguishes desired behavior from the process used to achieve it.

- **Governance** — Who sets direction, checks decisions and answers for outcomes?
- **AI governance** — How do data, learned behavior and changing conditions affect those duties?
- **Responsible AI** — Which qualities should guide the design and use of a system?
- **Organizational elements** — Who can put safeguards in place and how can their work be verified?

**Module 8 examines where external guidance and binding requirements come from.**

**Discussion.** How would an external standard change this analysis?

It can provide criteria for organizing and assessing the process. The organization still needs to choose suitable controls for its context.

## References

Hemang Doshi, *AI Governance in Practice* (Packt, 2026), chapter 2, especially pages 15–20 on governance elements and roles, and chapter 3, pages 28–29 on Responsible AI principles. The examples and numerical exercise are fictional teaching illustrations.
