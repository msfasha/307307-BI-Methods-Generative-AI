# Module 7 — Foundations of AI Governance
**Course:** 307307 BI Methods for Generative AI · University of Petra · Semester 20261

> What should a trustworthy AI system achieve, and who makes sure it does?

## Teaching map
This module belongs to a continuous fictional bank case (LoanAssist). The course uses four categories: principles (what), organizational structure (who), processes and controls (how), and assurance (proof).

## Learning objectives
- Explain direction, control and accountability, and distinguish governance, management and operations.
- Classify Responsible AI principles separately from the seven organizational governance elements.
- Translate a principle into a policy, an operational control, a measurement and independent evidence.

## A bank wants to automate loan screening

*Start with a real decision, not a definition*

- **The opportunity:** Process thousands of applications faster and consistently.
- **The danger:** Historical data can reproduce unfair outcomes. A plausible explanation may be wrong.
- **The governance question:** Who decides what the system may do? Who checks the result? Who answers for harm?

Scenario throughout the course: Petra Bank is fictional. Its LoanAssist system recommends loan decisions; a trained employee makes the final decision. A separate customer chatbot uses an LLM. We follow LoanAssist from proposed use to retirement. The examples do not describe actual legal obligations in Jordan.

## Governance is steering AI

*Direction, control and accountability form the definition*

- **Direction:** Decide the purpose, limits, values and acceptable risk.
- **Control:** Check that the system respects those limits, and correct it when necessary.
- **Accountability:** Name the people who must explain decisions, take action and answer for outcomes.

Compare steering a vehicle with driving it: leadership defines destination and guardrails, management allocates resources, operations runs the system. Governance is not only command or bureaucracy. A board may require no fully automatic loan rejection, managers plan the review workflow and employees review cases. Accountability remains with people and organizations, not software.

## Why AI requires additional governance

*AI creates risks beyond conventional IT governance*

- **Data:** Training examples may be incomplete, inaccurate or biased.
- **Algorithm and model:** Learned patterns can be opaque, unreliable or unsuitable outside their training conditions.
- **Use and change:** New data, use cases and retraining can alter outcomes; LLMs add hallucinations and prompt attacks.

Data is the input material, an algorithm is the procedure for learning, and a model is the learned artifact. Conventional software typically follows explicit instructions, while AI may infer patterns and behave probabilistically. AI adds governance needs to existing IT controls, rather than replacing them. Traditional ML predicts for a specific task; LLMs generate or reason across many tasks. Cloud, on-premises and edge deployment affect control and privacy. Optional technical recap: supervised, unsupervised, semi-supervised and reinforcement learning.

## One map for everything in this course

*Learn the category before the list*

- **WHAT:** Principles: what responsible AI should achieve.
- **WHO:** Structure: who owns and decides.
- **HOW:** Processes and controls: how we make the principles real.
- **PROOF:** Assurance: what evidence demonstrates that controls work.

This four-part teaching map organizes the course; it is not an official standard. Module 8 adds external obligations and guidance; Module 9 builds the structure; Module 10 assesses and treats risks; Module 11 operates and verifies controls; Module 12 connects skills to careers.

## Responsible AI: the desired qualities

*The course groups 12 commitments under four themes*

- **People and rights:** Fairness and non-discrimination; privacy and data protection; ethical and responsible use.
- **Transparency and accountability:** Transparency; explainability; accountability; human oversight.
- **Trustworthy performance:** Security and resilience; safety and reliability.
- **Governance discipline:** Risk-based approach; continuous monitoring and improvement; compliance with laws and standards.

The groups are a teaching aid. The complete 12-principle list is preserved in the notes: accountability; fairness and non-discrimination; transparency; explainability; privacy and data protection; security and resilience; safety and reliability; human oversight; risk-based approach; ethical and responsible use; continuous monitoring and improvement; compliance with laws and standards. Some are desirable outcomes, others are commitments about how to govern. There is no single universally fixed list. Related frameworks consolidate these ideas differently.

## Fairness: from principle to real evidence

*Translate an abstract value into a concrete control*

- **Principle:** Comparable applicants should be treated fairly.
- **Policy and procedure:** Require a fairness review before launch. Define how it is performed.
- **Control:** Test outcomes for relevant groups; send questionable cases for human review.
- **Evidence:** Store validation results, reviewer decisions and follow-up actions.

Distinguish transparency (people know AI is used) and explainability (they can understand reasons relevant to a decision). Human oversight must be meaningful: the reviewer needs competence, authority, enough information and time to intervene. A KPI is a measurement; the tested control is the action or mechanism. An independent auditor can verify evidence later.

## The seven elements organize the work

*Group them by their function*

- **Structure: WHO?:** Governance committee; roles and responsibilities.
- **Processes: HOW?:** Policies and procedures; decision-making structure; risk management; compliance management.
- **Assurance: PROOF?:** Independent audit.

This is the existing seven-element framework regrouped for clarity. The committee is a body; the decision-making structure is the workflow and delegated authority it applies. Risk management handles uncertainty; compliance management identifies and meets applicable obligations. Audit provides independent assurance. The same concepts recur because principles describe commitments and governance elements implement them.

## Who governs, manages and operates?

*Three levels, one example*

- **Governance:** Board sets risk appetite and limits. Committee approves high-risk use.
- **Management:** System owner and managers organize resources, controls and remediation.
- **Operations:** Technical and credit staff test, monitor and handle exceptions.
- **Independent assurance:** Internal audit tests whether the controls are effective.

Risk management, legal, privacy and security offer expert challenge and operational support as appropriate. The AI governance coordinator helps manage the program and is not the accountable owner of every system. Module 9 develops this into a RACI and formal management system.

## How governance is demonstrated

*Evidence turns intent into observable practice*

- **Inventory:** List LoanAssist with its purpose, owner, status and risk class.
- **Decisions:** Record the proposal, approval, conditions and escalation path.
- **Measurement:** Track bias reviews, overdue assessments and incidents against agreed targets.
- **Assurance:** Test records and controls independently; act on findings.

Illustrative KPIs include percentage of registered AI systems, completed risk assessments, timely reviews, incident response and staff training. The organization chooses thresholds that fit its context. Vendor contracts can allocate duties, but an organization remains accountable for its own use. A general-purpose model provider, system provider and deployer can have different responsibilities; actual legal liability depends on applicable law and circumstances.

## Close the loop: one coherent governance story

*Prepare for the next five modules*

- **What good looks like:** Responsible AI principles.
- **What outside sources expect:** Laws, standards and frameworks (Module 8).
- **Who and how:** A functioning management system (Modules 9–10).
- **How we know:** Lifecycle oversight, incidents and audit (Module 11).

Discuss: Why is high accuracy insufficient? Which of the seven elements addresses a missing appeal path? How can accountability appear as both a principle and a governance definition? Module 12 will connect the skills to pathways for BI graduates.

## Practical activity
Propose a governance charter for LoanAssist. Define its purpose and three limits; select three Responsible AI principles; turn each into one practical control and name an accountable owner. Explain the difference between the committee and approval workflow. Deliver a one-page charter. 

## Review and discussion
- What problem does this module solve within the overall governance system?
- Explain two distinctions that would prevent ambiguity in practice.
- Apply a concept to LoanAssist, and identify the responsible owner or evidence where relevant.

## References and further reading

- Hemang Doshi, AI Governance in Practice (Packt, 2026), chapters 1–3 (course reference).
- NIST AI RMF 1.0: https://doi.org/10.6028/NIST.AI.100-1

The fictional bank and examples are teaching illustrations, not actual organizations or legal advice. Check applicable law and current issuer requirements before acting.
