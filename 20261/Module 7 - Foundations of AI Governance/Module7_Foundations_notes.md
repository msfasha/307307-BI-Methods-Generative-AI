# Module 7 — Foundations of AI Governance (Lecture Notes)
**Course:** 307307 BI Methods for Generative AI — *AI Governance half* | **University of Petra**
**Reference:** Hemang Doshi, *AI Governance in Practice* (Packt, 2026), Chapters 1, 2 and 3.

> In the first half of the course we built agents. This module asks a different question: **who is in charge when AI makes decisions about people?** We start with how AI differs from normal software, then define **governance** (direction, control and accountability), see who does what, and meet the **twelve principles of Responsible AI**. In the activity you set up governance for one fictional system: a campus chatbot called Petra Study Buddy.

![The three core elements of an AI system: data, algorithm and model](img/fig1_1_core_elements.png)
*Figure 1.1 — the core elements of an AI system. From AI Governance in Practice (Hemang Doshi, Packt, 2026).*

## Learning Objectives
By the end of this module you should be able to:
- Explain how **AI systems differ from normal software** and why that matters for control.
- Name the three building blocks of an AI system (**data, algorithm, model**) and the main **ways machines learn**.
- Describe what **AI governance** is, its **seven elements**, and how it differs from management, operations and IT governance.
- Say who does what: the board, the AI governance committee, owners, technical teams, risk, legal, security and audit.
- List the **twelve Responsible AI principles** and explain accountability in a simple case.

## 1. A story to start with
Imagine an email says your Citizen Credit Score has dropped. You may lose benefits and loans. You call, but the rules cannot be shared and there is no appeal. This story (fictional) shows three failures: you **cannot see** how the score is worked out, **cannot understand** why it dropped, and **cannot challenge** the result. Governance is what prevents this.

## 2. AI versus normal software
| Aspect | Normal software | AI-based system |
|---|---|---|
| Decision logic | Fixed rules written by developers | Patterns learned from data |
| Learning | None | Learns and improves with more data |
| Behavior over time | The same | Can change |
| New situations | Needs a code change | Can adapt from training data |
| Transparency | Logic is usually easy to follow | Logic can be complex or opaque |
| Data | Limited use | Depends on large datasets |

*Based on Table 1.1 (Doshi, 2026).* Example: a fixed rule flags every email containing "Free" as spam, while an AI filter learns from what users move back to the inbox. With normal software you review the code once. With AI the code can stay the same while the outputs change, so outputs must be watched all the time.

## 3. Data, algorithm and model
- **Data** is the raw material the system learns from.
- **Algorithm** is the set of rules and procedures that guide the learning.
- **Model** is the result: the learned patterns used to make predictions.

A model is only as reliable as the data and algorithm behind it. **Risks start early**: gaps and bias in data, or poor design in the algorithm, end up as misleading or unfair decisions in the model.

## 4. How machines learn
- **Supervised learning**: learns from examples that already have the right answer (labels), such as emails marked spam or not spam.
- **Unsupervised learning**: finds hidden groups in unlabeled data, such as customer segments.
- **Semi-supervised learning**: a few labeled examples plus many unlabeled ones.
- **Reinforcement learning**: learns by trial and error with rewards and penalties.

![Table of AI terms: AI, machine learning, neural network, deep neural network, deep learning](img/fig1_3_ai_basics.png)
*Figure 1.3 — how the terms fit together. From AI Governance in Practice (Hemang Doshi, Packt, 2026).*

**AI** is the goal; **machine learning** (ML) is one way to reach it, learning from data instead of hand-written rules. **Neural networks** are layers of connected "neurons" that find patterns; **deep learning** uses many layers for complex tasks such as images, speech and text.

## 5. Traditional ML versus LLMs, and where AI runs
- **Traditional ML models** serve one purpose (credit scoring, fraud detection). Governance focuses on data quality, validation, bias, explainability, performance, security and model changes.
- **Large language models (LLMs)** serve many purposes and add risks: **hallucinations, prompt attacks, data leakage, inappropriate outputs, misuse, copyright issues and third-party dependency**. You met several of these when building agents in the first half of the course.
- **Where it runs matters**: **cloud** (easy to scale, data sits with a provider), **on-premises** (more control, more effort), **edge** (on the device: fast, works offline).

## 6. What governance is: direction, control and accountability
AI governance is **direction, control and accountability** for AI. It says who is responsible for what, how decisions are made, and how actions are checked. Seven building blocks (the "elements") turn this definition into something an organization can actually run.

### What "direction" means (and what it does not mean)
"Direction" here is **not** an angle on a compass or a map, and it is **not simply "orders from management"**. It is the older, wider meaning: *which way are we going, and which waters are we not allowed to enter?*

The word **govern** comes from the Greek *kybernan*, "to steer" (the same root as *cybernetics* and *governor*). Picture the captain of a ship. The captain does not row, does not tighten every rope, and does not repair the engine. The captain decides **the destination, the route rules and the limits** ("never sail into that storm"), and the crew works out the details.

For AI, giving direction means deciding, in advance and in writing:
- **Purpose:** what is this AI system for, and who is it for?
- **Limits:** what must it never do? (for example, never decide grades or discipline)
- **Values:** which principles must always be respected (fairness, privacy, human oversight)?
- **Risk appetite:** how much risk are we willing to accept for which benefit?

**How it differs from commanding.** A command says *"do this task now"*. Direction says *"this is what AI is for here, and this is never allowed"*, and leaves the *how* to others. Direction is set at the top (the board, senior leadership and the AI governance committee), so it is related to management, but it sits **above** it:

| Level | What it does | Study Buddy example |
|---|---|---|
| **Direction** (governance) | Sets purpose, limits and values | "Study Buddy may help with timetables and deadlines. It never decides grades or discipline. Anything about fees must be checked by a person." |
| **Management** | Plans and organizes inside those limits | The project manager schedules the build, assigns the teams and sets the budget. |
| **Operations** | Does the daily work | The support team configures the bot, watches the chats and passes difficult cases to staff. |

The other two words work the same way. **Control** does not mean "controlling people"; it means being able to **check and correct**, like brakes and a speedometer: logs, tests, monitoring, approval steps and a stop button. **Accountability** means being **answerable**: a named person or role who must explain and fix what happens, agreed before launch.

**Memory hint:** direction = *steer*, control = *check*, accountability = *answer*.

**Link to the first half of the course.** An agent that plans its own steps and calls tools can do many things. Direction tells it (and its owners) which of those things are allowed, control watches that it stays inside, and accountability names who answers when it does not.

### The seven elements in detail
For each element: what it is, why it matters, what goes wrong without it, and an example from our fictional campus chatbot, *Petra Study Buddy*.

**1. Governance committee: a cross-functional group that guides key decisions.**
- *What it is:* a standing group with a written mandate (terms of reference). It approves or rejects AI use cases, sets priorities, settles disagreements and receives reports about how AI is doing. It reports to senior management or the board.
- *Who sits on it:* people with different viewpoints: IT and data, legal and compliance, the business owner, risk, security and privacy, ethics or academic staff and, where possible, user representatives.
- *Why cross-functional:* a purely technical group sees what can be built; a mixed group also sees what is lawful, fair and wise.
- *Without it:* decisions are made by whoever is most enthusiastic. A department launches a chatbot without legal or privacy review.
- *Study Buddy:* a committee of IT, legal, student affairs, an academic and a student representative decides whether Study Buddy launches and with which limits.

**2. Roles and responsibilities: owners for decisions, outcomes and risks, in writing.**
- *What it is:* every AI system has named owners (a business owner, a technical owner, a data owner, a risk owner), and every key decision has one person who is accountable for it.
- *Useful distinction:* the person who *does* the work (responsible) is not always the person who *answers* for the outcome (accountable). RACI tables, which we meet in Module 9, record this.
- *Without it:* gaps (nobody checks the answers) or overlaps (everyone assumes somebody else does it).
- *Study Buddy:* Student Affairs owns what the bot says about services, IT owns the system, the data protection officer owns privacy checks.
- *Hint:* if everyone is responsible, nobody is.

**3. Policies and procedures: the rules, and how to follow them.**
- *Policy:* says **what** we expect and **why** (for example, "AI systems that talk to students must be reviewed regularly"). Short, general, approved at a senior level.
- *Procedure:* says **how**, step by step, who does it and when (for example, "each month the owner samples 50 chats and reports the wrong-answer rate").
- *Guideline:* recommended practice with some flexibility.
- *Good practice:* each document has an owner, a version, an approval date and a review date, and people are trained on it.
- *Without it:* people improvise and treat similar cases differently.
- *Study Buddy:* policy "no personal data in prompts", with a procedure that explains how staff check and report it.

**4. Decision-making structure: how use cases are approved, escalated or rejected.**
- *What it is:* a defined path from idea to decision: someone proposes an AI use, it is screened for risk level, assessed, then approved, approved with conditions, or rejected. Low-risk cases can be decided by the owner; high-risk cases **escalate** to the committee.
- *Good practice:* record each decision with the reasons, and make clear that "no" is a legitimate answer.
- *Without it:* "shadow AI": staff adopt AI tools on their own and nobody knows they exist.
- *Study Buddy:* a request to let the bot answer questions about grades goes to the committee, which asks for changes or says no.

**5. Risk management: find, assess and manage legal, ethical and operational risks.**
- *What it is:* a repeating cycle: **identify** what could go wrong, **analyze** how likely and how bad, **evaluate** against what the organization will accept, **treat** (reduce, avoid, transfer or accept), then **monitor** and repeat. Results go into a risk register with owners. Module 10 covers this in depth.
- *Three families of risk:* legal (breaking a rule), ethical (treating people unfairly), operational (the system fails or is attacked). Reputation often suffers as a result.
- *Without it:* risks are discovered by the public, after harm.
- *Study Buddy:* risk "gives a wrong deadline". Control: it quotes the official page, shows the source and says "I am not sure" when unsure.

**6. Compliance management: follow laws, regulations, standards and internal rules.**
- *What it is:* knowing which laws and standards apply (for example data protection law, the EU AI Act, sector rules, ISO/IEC 42001), turning them into internal controls, keeping evidence, and tracking changes.
- *Compliance versus ethics:* the law is the **minimum**. A system can be lawful and still be unfair, so compliance works together with the principles in section 10.
- *Without it:* fines, forced withdrawal of the system and loss of trust.
- *Study Buddy:* check data protection rules for student data and keep a record of the check.

**7. Audit: independent assurance that the controls work.**
- *What it is:* a check by people who did **not** build or run the system. They examine evidence, test whether the controls are well designed and really operating, and report findings that lead to corrective actions and follow-up. Internal audit does this inside the organization; external auditors and certification bodies do it from outside.
- *Why independent:* you should not grade your own homework. Module 11 returns to this.
- *Without it:* the team that runs the system is the only judge of the system.
- *Study Buddy:* internal audit samples chats, tests the logs and checks that the monthly review really happened.

### How the seven fit together
A simple way to read them as one story: the **committee** (1) decides what is allowed, the **roles** (2) say who answers, the **policies and procedures** (3) write the rules, the **decision-making structure** (4) routes every new idea through them, **risk management** (5) and **compliance** (6) check that we stay safe and lawful, and **audit** (7) proves it independently.

**Memory aid** (a way to sort the seven under the three words):

| Word | Elements | Why |
|---|---|---|
| **Direction** | 1 committee, 3 policies and procedures, 4 decision-making structure | They decide where we go and what is allowed |
| **Control** | 5 risk management, 6 compliance management | They check we stay inside the limits |
| **Accountability** | 2 roles and responsibilities, and 7 audit | Roles name who answers; audit independently proves it works |

*Quick test:* in the credit-score story, which element failed first? Good answers: no documented appeal procedure (policy), nobody accountable (roles), no independent check (audit).

## 7. Governance, management and operations
- **Governance** sets the rules and boundaries (the committee decides that high-risk decisions need human review).
- **Management** plans and organizes within them (writes the plan, assigns teams, sets deadlines).
- **Operations** does the daily work (configures and monitors the system, sends high-risk cases to reviewers).

Documents work in layers too: a **policy** says what we expect, a **procedure** says step by step how, and a **guideline** gives recommended practice with some flexibility. **Laws and regulations** come from outside; governance turns them into internal policies, procedures, roles and controls.

## 8. AI governance versus IT governance
| Aspect | IT governance | AI governance |
|---|---|---|
| Behavior | Stable and predictable once tested | Can change with retraining, drift or new settings |
| Focus | Availability, security, cost, business fit | Adds ethics, bias, transparency, explainability, accountability |
| Reach | Mainly the organization | Also individuals, customers and society |
| Extra tools | Change management, security controls | AI ethics policy, impact assessments, human oversight, model monitoring |

AI needs **stronger** governance because it learns and can change, its decisions can be hard to explain, and the rules about AI are changing fast. AI governance **builds on** IT governance and does not replace it.

## 9. Who does what
| Role | Typical responsibility |
|---|---|
| Board and senior management | Approve the framework, set the risk appetite |
| AI governance committee | Review and approve use cases, especially high-risk ones |
| Business and use-case owners | Define the purpose, own the impact of decisions |
| Data science and technical teams | Build, test, document and monitor systems |
| Risk management | Identify, assess and report AI risks |
| Legal and compliance | Keep systems within laws, regulations and contracts |
| Information security and privacy | Protect data, models and access |
| Internal audit | Independent assurance that governance works |

Without defined ownership, accountability gaps appear and risks go unmanaged.

## 10. Responsible AI: the twelve principles
![Cartoon: a manager asks why Responsible AI principles are needed; the AI professional answers that intelligent and responsible are two different things](img/fig3_1_intelligence_not_enough.png)
*Figure 3.1 — intelligence is not enough. From AI Governance in Practice (Hemang Doshi, Packt, 2026).*

1. **Accountability** 2. **Fairness and non-discrimination** 3. **Transparency** 4. **Explainability** 5. **Privacy and data protection** 6. **Security and resilience** 7. **Safety and reliability** 8. **Human oversight** 9. **Risk-based approach** 10. **Ethical and responsible use** 11. **Continuous monitoring and improvement** 12. **Compliance with laws and standards**

There is no single global authority. The principles come from **laws** (such as the EU AI Act), **standards bodies** (ISO/IEC, NIST) and **industry or research groups**; the board adopts them and governance puts them to work.

## 11. Case: who is accountable?
Customers are repeatedly rejected for loans and one sues. **Company A** built a large language model (a general-purpose AI provider). **Company B** used it to build a loan-approval system (the provider of that system). **Company C**, a bank, uses the system on real customers (the deployer).
- A documents the model's limits and known risks; it is usually not directly responsible for loan decisions.
- B must meet the rules for high-risk systems (risk management, data governance, testing, documentation) and may share liability.
- C holds the **primary accountability**: human oversight, lawful use, monitoring outcomes, handling complaints.

*Illustrative reading of the case; not legal advice.* **Lesson:** agree on accountability **before** launch, through contracts, policies and risk assessments. Responsibility cannot be passed to the technology.

## 12. Measuring governance with KPIs
Governance is only real if it can be measured. Examples (Table 2.1, Doshi, 2026): AI systems in the inventory ≥ 95%; use cases approved by the committee 100%; high-risk systems with a completed assessment 100%; reviews on time ≥ 90%; models monitored for bias and drift ≥ 95%; critical incidents 0; governance issues closed within 30 days; staff trained ≥ 90%. Each organization sets its own targets.

## 13. Common Misconceptions
- **"AI is just software, so IT governance is enough."** No — AI learns and changes, can be opaque, and affects people outside the organization.
- **"Governance is the same as management."** No — governance sets direction and boundaries; management plans within them; operations carry out the work.
- **"If the model is accurate, it is responsible."** Not necessarily (Figure 3.1): it can still be unfair, unexplainable or unsafe.
- **"Risks appear only when the model is deployed."** They begin early, in the data and the algorithm.
- **"If we buy the AI, the vendor is accountable."** Contracts can share liability, but the organization that deploys the system keeps primary accountability for how it is used.

## 14. Summary
- AI **learns from data** and its behavior can change, so it needs more than the controls used for fixed-rule software.
- Every AI system has **data, algorithm and model**; risks often start early.
- **Governance = direction, control, accountability**, built from seven elements: committee, roles, policies, decision-making, risk, compliance, audit.
- Governance sets the rules, management plans, operations do the work. AI governance **builds on** IT governance.
- **Responsible AI principles** guide the choices; **accountability** and **human oversight** must be clear before launch.

## Review Questions
1. Give three differences between AI-based and normal software.
2. What are the three building blocks of an AI system? Why do risks often start before the model exists?
3. Name two extra risks that LLMs add compared with traditional ML models.
4. List the seven elements of governance. Which element is independent of day-to-day running?
5. What is the difference between governance, management and operations? Give a campus example.
6. Give two reasons why AI governance needs more than IT governance.
7. Choose three of the twelve principles and describe one practice for each in a university chatbot.
8. In the loan case, why does Company C hold the primary accountability?

---
*Figures in these notes and slides are reproduced from Hemang Doshi, AI Governance in Practice (Packt, 2026), for internal University of Petra classroom use. The credit-score story and the Petra Study Buddy scenario are fictional.*
