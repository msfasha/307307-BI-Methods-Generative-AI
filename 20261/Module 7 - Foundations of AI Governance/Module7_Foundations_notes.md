# Module 7 — Foundations of AI Governance (Lecture Notes)

**Course:** 307307 BI Methods for Generative AI · University of Petra · Semester 20261

**Primary reference:** IAPP, *AI Governance Professional Training: Participant Guide*, v2.1 (2025), Modules 1–3; IAPP, *AIGP Study Guide*, effective February 2026, Domain I. **Supporting reference:** Hemang Doshi, *AI Governance in Practice* (Packt, 2026), Chapters 1–3.

> **The question changes in the second half of the course.** In Modules 1–6 we developed AI applications and agents. We now ask how organizations can obtain the benefits of AI while protecting people, meeting their obligations and remaining answerable for the results. Governance applies to every type of AI: predictive analytics, recommendation systems, computer vision, generative AI and agents. It is not another course on building agents.

## Learning objectives and mental model

By the end of this module, students should be able to explain why AI warrants specific governance practices; distinguish harms, risks and opportunities; define AI governance and distinguish it from management and operations; apply Responsible AI principles; identify organizational governance mechanisms and roles; and propose evidence that governance works.

| Question | What we study |
|---|---|
| Why is governance needed? | The characteristics, uses, benefits and potential harms of AI. |
| What is AI governance? | Direction, control and accountability. |
| What should AI achieve? | Responsible AI principles: desired qualities and values. |
| How is AI governed? | Organizational structures, roles, policies, decision processes, risk management, compliance and audit. |
| How do we know it works? | Decisions, documentation, lifecycle checks and performance measures. |

The numbered sets in this module answer different questions. Doshi's three governance dimensions, twelve Responsible AI principles and seven governance elements are a useful **teaching synthesis**; the counts are not universally mandatory lists. IAPP organizes professional governance competencies more broadly around foundations, laws and frameworks, AI development, and AI deployment/use. This module introduces the first of those areas; the remaining modules develop the others.

## 1. Why does AI need governance?

### 1.1 An opening case: the Citizen Credit Score

Imagine a fictional service whose score affects access to a loan, benefits or insurance. You receive an adverse result. The operator cannot tell you that AI was used, explain the reasons or arrange a meaningful review. Even a technically accurate system could fail people in these ways. Three questions arise: **What happened? Why did it happen? Who can do something about it?** These introduce transparency, explainability and accountability/human oversight. The case is fictional, not a claim about an existing government.

### 1.2 AI and conventional software

AI is a family of computational approaches used to perform tasks such as recognition, prediction, recommendation, content generation and decision support. Many modern AI systems infer patterns from data rather than depending solely on explicitly programmed rules. AI can bring significant value: for BI analysts, a forecast helps manage inventory; customer segmentation can support marketing; fraud detection helps prioritize investigation; document classification can reduce administrative work.

| Aspect | Conventional fixed-rule application | Typical learned AI system |
|---|---|---|
| Logic | Explicitly programmed rules | Relationships inferred through training or other inference methods |
| New situations | Behavior determined by programmed conditions | Can generalize to unseen examples, and can generalize poorly |
| Change | Updates, configuration, data and dependencies can change behavior | Retraining, model updates, input/context changes and changing real-world patterns can affect results |
| Transparency | Rules may be inspected, though complex systems can also be opaque | Learned representations may make specific decisions difficult to explain |
| Evaluation | Test specifications, interfaces, security and expected outputs | Also assess data quality, generalization, subgroup performance, robustness and drift |

For example, a fixed-rule spam filter flags messages containing selected words; a learned spam filter estimates whether a new message resembles previously labeled spam. A deployed model does **not** necessarily keep learning. A model often has fixed parameters until an approved update. Data drift is a change in the distribution of inputs; concept drift is a change in the relationship between those inputs and the target. Either may make performance on current cases worse. Generative models may also produce varied outputs due to sampling or context. Ordinary software still needs testing, change control and monitoring: the distinction is the additional uncertainty and risks of learned systems, not that conventional software can be tested only once.

### 1.3 Data, algorithm and model: the technical foundation

- **Data:** the observations used to learn from, test or operate a system. A lender's historical applications, outcomes and repayment records are data.
- **Algorithm:** the computational method or learning procedure that determines patterns or parameters. Training a decision tree or estimating regression coefficients uses an algorithm.
- **Model:** the trained representation that maps inputs to an output, such as a probability of late repayment. Model performance depends on the data, learning objective and design.

These are core technical concepts, not an exhaustive specification of an AI system. A **socio-technical system** also includes the people using the model, purpose, interface, policies, business workflow, suppliers and environment. A credit-risk model can be well calibrated on a valid test set yet be misused by a lending officer treating its output as a final decision. The governance boundary must include how the output affects people, not just the model.

| Learning method | Meaning and example | Governance concern |
|---|---|---|
| Supervised learning | Learn from labeled examples; predict customer churn from past churn labels. | Label quality, biased historical decisions, leakage and representative validation. |
| Unsupervised learning | Find patterns without predefined labels; cluster customers by purchasing behavior. | Whether clusters are meaningful and used fairly rather than treated as immutable categories. |
| Semi-supervised learning | Use a smaller labeled set and many unlabeled examples; classify expense documents. | Incorrect or biased labels propagated to the unlabeled data. |
| Reinforcement learning | Learn a policy of actions using rewards or penalties; optimize a simulated scheduling process. | Poor reward design can incentivize harmful shortcuts or unexpected behavior. |

### 1.4 Types of AI and their risks

AI is the broad field. **Machine learning** (ML) is one approach within AI; **neural networks** are a family of ML models; **deep learning** uses neural networks with multiple learned layers. Generative AI creates content such as text, images or code. Many contemporary generative models use deep learning; an LLM is a language-focused model. A model is not the same as an application, and an application is not necessarily an autonomous agent.

Traditional ML often addresses a bounded prediction or classification problem (credit scores, fraud alerts, demand forecasts). Its governance concerns include training-data quality, validation, fairness, explainability, performance and changes. Large language models (LLMs) have broader possible uses; these concerns still apply, along with risks specific to general-purpose generative systems. Doshi highlights the following additional concerns:

| LLM concern | Example | Illustrative safeguard |
|---|---|---|
| Hallucination | A chatbot invents an exam deadline. | Verify critical claims against authoritative records; allow abstention. |
| Prompt attacks | Untrusted text attempts to override system instructions. | Treat external content as untrusted; restrict privileges and test adversarial cases. |
| Data leakage | An answer exposes another customer's information. | Access control, data minimization, redaction and appropriate retention. |
| Inappropriate outputs | Harmful or offensive content appears in a service. | Content safety evaluation and escalation. |
| Misuse | A tool is used for an unauthorized business purpose. | Define approved uses and monitor violations. |
| Intellectual property issues | Generated content or source data may implicate rights. | Review data rights, licensing and output-use policy. |
| Third-party dependency | A provider changes the hosted model. | Document dependencies and contract terms, test updates, plan fallback. |

An **agent** uses a model and other components to choose steps and potentially call tools. The examples from Modules 1–6 remain relevant: for RAG, control document access and verify retrieval; for tools/MCP, limit permissions and require approval for consequential actions; for multi-agent workflows, retain traceable handoffs and an accountable owner. Agents add action-related exposure; the foundation of governance also applies to non-agent AI. No agent development is required in this module.

| Deployment environment | Advantages and governance considerations |
|---|---|
| Cloud | Scalability and managed infrastructure; examine data access, location, retention, vendor changes, contracts and continuity. |
| On-premises | Direct organizational control; the organization must provide security, infrastructure, capacity and updates. |
| Edge | Local processing, lower latency and potential offline use; monitor versions, device security and updates across devices. |

### 1.5 Benefits, harms and risks

IAPP starts from the impact of AI on people and society. This avoids treating governance as a purely technical or compliance checklist.

- A **benefit** is a desirable outcome (earlier detection of fraud, better scheduling).
- A **harm** is a negative consequence for a person, group, organization, society or environment (an eligible applicant denied a service).
- A **risk** concerns the possibility and consequences of uncertain outcomes; in this course we focus primarily on possible harm and the organization's exposure to it.
- A **risk source or failure mode** is what may produce that harm (biased labels, inaccurate input, a security breach, misuse).
- A **control** is a measure used to prevent, detect, reduce or respond to the risk (subgroup validation, manual review, access control).

| Who may be affected? | Illustrative harm |
|---|---|
| Individuals | A person loses access to a service or receives an incorrect medical recommendation. |
| Groups | A screening system systematically disadvantages a group of qualified applicants. |
| Society | Automated misinformation erodes trust in public information. |
| Organizations | A forecasting or fraud system causes financial losses or reputational damage. |
| Environment | Excessive computation, energy and resource consumption without sufficient benefit. |

For a BI example, an organization uses historic sales to allocate inventory. Under-representation of a region may produce inaccurate forecasts; stock is then systematically unavailable to customers in that region. The analytics team can measure forecast error, but a governance team must also ask whether the allocation process produces unfair or harmful outcomes. **Accuracy, fairness and suitability are related but different questions.** A risk-based approach allocates more attention to higher-consequence uses, while basic safeguards remain necessary for all use.

### 1.6 AI governance and IT governance

AI governance builds on established IT governance rather than replacing it. IT governance addresses technology's business alignment, service performance, security, reliability, cost, change management and accountability. Many of those controls remain necessary for AI. AI governance also pays particular attention to data and model risks, transparency and explainability, fairness, societal impacts, AI-specific legal obligations and human oversight. Traditional IT can also affect people and be complex; what matters is extending existing controls to the particular purpose, risk and characteristics of AI.

## 2. What is AI governance?

Doshi describes AI governance using three words: **direction, control and accountability**. Together they capture how an organization sets expectations for AI, makes decisions and ensures answerability.

| Dimension | Core question | Example |
|---|---|---|
| Direction | Where are we going, and what is allowed? | A hospital sets the intended use and limits for a diagnostic support model. |
| Control | Are we staying within those limits, and can we correct problems? | Clinical validation, monitoring, escalation and the ability to suspend use. |
| Accountability | Who is answerable for decisions and outcomes? | Named clinical and technical owners; a process for investigating complaints. |

**Direction** is strategic steering, not issuing every individual instruction. Think of a ship's captain: the destination, route constraints and safety limits are set in advance, while the crew organizes the work. In an AI context, leadership establishes the purpose and intended benefits, prohibited uses and boundaries, organizational values, and risk appetite (the type and level of risk it is prepared to accept). A command says “perform this task now”; direction sets the expectations and boundaries within which the task is performed.

**Control** includes the ability to check and correct, not just observe. Examples are testing, validation, approval steps, logs, monitoring, escalation, access restrictions and suspension. **Accountability** means that a person or organizational role must explain decisions, respond to concerns and arrange remediation. It is established before deployment. It does not mean attributing blame automatically to one person for all failures.

### Governance, management and operations

| Level | Function | Example: a fraud detection system |
|---|---|---|
| Governance | Set objectives, risk appetite, policies and decision boundaries; oversee outcomes. | Leadership requires human review before blocking a legitimate transaction on the basis of a model alert. |
| Management | Translate direction into plans, resources, procedures and assignments. | Fraud and IT managers organize pilot testing, train analysts and establish escalation procedures. |
| Operations | Perform and monitor the daily work using the agreed procedures. | Analysts review alerts, escalate uncertain cases and record outcomes. |

Direction flows down; evidence, issues and decisions flow back up. Management is not excluded from governance: senior management may have both governance-related responsibilities and managerial work. Distinguish the functions rather than assume organizational titles are always separate.

## 3. What should AI achieve? Responsible and trustworthy AI

A system can be intelligent and useful without being responsible. IAPP's training connects human and societal impacts to trustworthy AI, ethical culture and organizational safeguards. There is no single worldwide list fixing the number of Responsible AI principles. Different frameworks group similar expectations differently; for example, OECD's AI Principles and NIST's trustworthy AI characteristics overlap with many of the topics below. Module 8 compares those frameworks in context.

For continuity with our textbook, **Doshi's twelve-principle synthesis** is used as a teaching checklist. The principles describe **what good AI should be like** and **how it should be used**. The seven organizational elements in Section 4 describe how those expectations are implemented.

### People, rights and trust

| Principle | Explanation | Example of implementation |
|---|---|---|
| 1. Accountability | Ensure identifiable people or organizations take responsibility for decisions, communicate obligations and respond to failures. | A lender names the business owner and establishes a complaint and correction process. |
| 2. Fairness and non-discrimination | Identify and mitigate unjustified differences in outcomes; assess relevant groups and use contexts rather than assume equal overall accuracy is enough. | A hiring model is evaluated for disparities in selection rates and error rates among appropriately comparable applicants. |
| 3. Transparency | Make relevant information about AI use, purpose, data practices, capabilities and limitations available to the appropriate audiences. | Applicants are informed about AI-assisted screening and how to seek review. |
| 4. Explainability | Make model behavior or individual outputs understandable to the intended audience, to the extent necessary for the use. | A loan decision can be explained in terms of relevant application factors and checked by a qualified reviewer. |

**Transparency versus explainability:** transparency asks what system is used, for what purpose and with what limitations; explainability asks why or how an output was produced. A public notice does not itself explain a rejection. A cited document supports verification of a chatbot answer; it does not necessarily explain the full internal model computation.

### Protection, safety and human agency

| Principle | Explanation | Example of implementation |
|---|---|---|
| 5. Privacy and data protection | Limit collection and use to appropriate purposes; protect personal information and manage retention and access. | A customer-service assistant does not expose records belonging to other customers. |
| 6. Security and resilience | Protect data, models and systems against unauthorized access, manipulation or disruption; plan for failure and recovery. | Access to a fraud model is restricted, attacks are tested and a fallback process exists. |
| 7. Safety and reliability | Validate that the AI works as intended in relevant conditions and reduce unacceptable harm when it fails. | A diagnostic assistance model is tested on relevant populations; uncertain outputs are referred to clinicians. |
| 8. Human oversight | Enable people with appropriate knowledge, authority and time to supervise, challenge, override or suspend AI use. | Credit officers can reject an unreliable recommendation and record the rationale. |

Privacy protects people and appropriate use of information; security protects assets and access. One can have secure processing that is nevertheless inappropriate. Reliability is consistent and suitable performance; safety concerns avoiding unacceptable harm. Human presence alone is not effective oversight if reviewers lack information, time or authority.

### Responsible management over time

| Principle | Explanation | Example of implementation |
|---|---|---|
| 9. Risk-based approach | Match the depth of assessment and controls to the nature, uncertainty and consequences of the use. | A product recommender and an automated lending decision receive different levels of review. |
| 10. Ethical and responsible use | Select purposes and practices consistent with organizational values and respect for people, not merely what is technically feasible or legally permitted. | An employer declines intrusive monitoring even if implementation is possible. |
| 11. Continuous monitoring and improvement | Monitor performance, harms, errors and changes after deployment; investigate deviations and improve or retire the system. | A demand forecasting team tracks error and drift, and reviews performance across regions. |
| 12. Compliance with laws and standards | Identify applicable requirements, implement controls, retain evidence and review changes to obligations. | A business documents an assessment of applicable privacy requirements and supplier conditions. |

Compliance with applicable law is not identical to ethics, fairness or safety. A system can satisfy a legal requirement yet still create avoidable harm. Standards may be voluntary, contractually required or referred to by a law; the applicable obligations depend on context. Module 8 develops that distinction.

## 4. How is AI governed in an organization?

IAPP emphasizes that an organization's AI strategy, structure, risk appetite and culture shape governance. A large financial institution, a small software company and a university may use different arrangements. All need a workable way to set direction, assign responsibilities, oversee AI use and obtain evidence.

### The seven governance elements

Doshi's seven elements form a practical organizational checklist. Each element is a **mechanism**, not another value or principle.

**1. Governance committee (or an equivalent oversight body).** A cross-functional group with a written mandate and escalation authority guides decisions, evaluates significant proposals and reviews risks and performance. Include perspectives from business, technology and data, legal, risk, security, privacy, and affected stakeholder representatives where appropriate. Technical feasibility alone does not determine whether a use is desirable or appropriate. Without a defined oversight function, departments may approve new AI tools independently. Example: a university's oversight body decides whether an academic advising system may recommend courses and under which limits.

**2. Roles and responsibilities.** Identify accountable owners for AI use, technical operation, data and key risks. Distinguish responsibility for performing work from accountability for decisions and outcomes. Document responsibilities and escalation routes; a RACI matrix (responsible, accountable, consulted, informed) can help, as covered in Module 9. Without named ownership, teams may assume that somebody else handles quality, complaints or failures. Example: an insurance product owner is answerable for intended use and outcomes; the technical team maintains the model; risk and compliance teams review their respective obligations.

**3. Policies and procedures.** A policy sets expectations, required boundaries and the reason for them. A procedure describes how to implement a policy, including steps, frequency, roles and records. A guideline provides recommended practice with appropriate flexibility. Assign document owners, approval and review dates, versions, and communicate them through training. External laws are not internal policies; governance translates applicable obligations into rules and controls. Without policies, similar uses may receive inconsistent decisions.

| Document | Example |
|---|---|
| Policy | AI-assisted lending recommendations must be reviewed by an authorized officer before an adverse decision. |
| Procedure | The officer inspects the supporting factors, records accept/override and a rationale, and escalates uncertainty. |
| Guideline | Use plain language and explain material factors when communicating decisions to applicants. |
| Evidence | Review records, test results, exception logs and evidence of staff training. |

**4. Decision-making structure.** Define how proposals enter the inventory, receive risk screening and assessment, get approval (with or without conditions), are rejected or escalated. Record the reasons, decision-maker, conditions and next review. Lower-risk decisions may be delegated; high-consequence or unusual proposals require further oversight according to the organization's policy. Without this process, shadow AI and poorly controlled changes can occur. Example: a request to use facial recognition for attendance is reviewed for purpose, necessity, less intrusive alternatives, impacts and the applicable requirements before any authorization.

**5. Risk management.** The repeating cycle is to identify sources of possible harm, analyze likelihood and consequences, evaluate against risk criteria, choose treatment and monitor the remaining risk. Risk may be reduced, avoided, shared/transferred in appropriate cases or accepted through authorized decisions. Legal, ethical, operational, security, financial and reputational risks may overlap. Record the risk, owner, controls, remaining risk and action in a risk register. Module 10 develops assessment and evaluation. Example: a retail demand model is tested and monitored so systematic forecast errors do not cause harmful stock allocation.

**6. Compliance management.** Identify laws, regulations, contracts, relevant standards and internal requirements; determine applicability, assign responsibilities, translate requirements into controls, maintain evidence and track changes. Compliance is not the same as risk management: it concerns whether applicable obligations are met. Without it an organization may fail to meet requirements or demonstrate reasonable assurance. Module 8 covers rules and frameworks; Module 9 examines the management system.

**7. Audit.** Independent assurance evaluates whether governance and controls are suitably designed and actually work. Auditors examine documentation, sample transactions or outcomes, test controls, report findings and follow up corrective actions. Internal audit can be organizationally independent of the operational teams; external audit may provide further assurance within an agreed scope. It is distinct from daily monitoring, which operational teams perform. Without independence, the team running the AI may be its only judge. Module 11 examines AI audit. Example: internal audit independently samples decision reviews and assesses whether the required escalation procedure operated.

### Who does what?

These roles implement the elements above, rather than constitute an additional mandatory list.

| Role | Typical responsibilities |
|---|---|
| Board and senior leadership | Set strategy, risk appetite and governance expectations; oversee material risks and outcomes. |
| AI governance committee / oversight function | Review proposals, prioritize uses, approve or escalate according to authority, review evidence. |
| Business / use-case owner | Specify intended use; own business outcomes, complaints and suitable operational use. |
| Data science and technical teams | Build, test, document, maintain and monitor the system; report limitations. |
| Risk management | Assess and challenge risk, report exposures, track treatment. |
| Legal and compliance | Determine applicable obligations, review contracts and support evidence of compliance. |
| Information security and privacy | Protect data, models and access; evaluate security and privacy controls. |
| Internal audit | Independently assess the adequacy and effectiveness of governance and controls. |

There may be other stakeholders: procurement, HR, domain experts, customers or affected people. Perspectives of people affected by a system can reveal harms that are not visible in technical validation. Training and awareness support a culture in which staff know which AI uses are permitted, how to report problems and when to escalate.

### Governance models: centralized, decentralized and hybrid

A **centralized model** concentrates authority in a central governance function: consistency and enterprise-wide visibility may improve, but bottlenecks are possible without enough domain knowledge or capacity. A **decentralized model** delegates governance decisions to business units within established authority; local responsiveness improves, but inconsistent standards and duplicate effort may result. A **hybrid model** sets common policies and escalation criteria centrally while delegating routine assessment and implementation to units. No model is automatically best. Consider organizational size, regulatory obligations, risk exposure and maturity. For example, a university might set a central AI policy and let faculties review low-risk classroom uses, escalating sensitive student decisions centrally.

### How principles and elements fit together

| Desired principle | Organizational implementation | Evidence of effectiveness |
|---|---|---|
| Fairness | Policy requires relevant subgroup evaluation; risk owner assesses disparities; reviewers evaluate mitigation. | Disaggregated validation results, documented limitations and decision records. |
| Accountability and human oversight | Document ownership and defined review/appeal decision rights. | Named owners, review records, resolved complaints and escalation logs. |
| Privacy and security | Data-use rules, role-based access, supplier assessment and monitoring. | Access review, retention checks and security test records. |
| Risk-based approach and compliance | Risk classification, treatment, delegated authority and review of applicable obligations. | Risk register, assessment, approval conditions and compliance evidence. |
| Continuous improvement | Establish monitoring and corrective procedures, risk review and independent assurance. | KPI trends, incident logs, corrective actions and audit follow-up. |

There is no one-to-one mapping. One control can support multiple principles; one principle may require several controls and owners. This is the practical relationship between **the objectives** (Responsible AI), **the governance mechanisms** (the seven elements), **the people** (roles) and **the evidence** (records and measurements).

## 5. How do we apply and measure governance?

### Governance across the AI lifecycle

Governance is integrated into the lifecycle rather than performed once at launch. IAPP distinguishes governance of development from governance of deployment and use. These activities can iterate, and responsibilities can be shared across organizations.

| Stage | Governance question | Example evidence |
|---|---|---|
| Plan and design | Is the use valuable, suitable and acceptable? Who might be harmed? | Intended-use description, alternatives, risk/impact screening, stakeholder input. |
| Develop and validate | Are the data and model appropriate and sufficiently tested? | Data lineage, validation results, documentation of model limits, model card. |
| Release and deploy | Is the system ready in its intended context? Are users, controls and suppliers prepared? | Readiness assessment, approval and conditions, vendor review, user training. |
| Operate and maintain | Does the system continue to meet expectations? | Monitoring, review logs, complaints, incidents, documented change assessments. |
| Retire or replace | How will use stop or migrate without unacceptable impacts? | Transition plan, retained records, approved retirement. |

A **model card** is a concise model description of purpose, intended uses, performance, limitations and other relevant information; it supports transparency and review, but does not itself constitute approval. **Data lineage** records where data came from and how it was transformed; it supports traceability and data-quality review. Module 11 develops lifecycle governance in more depth.

### Case: who is accountable for an AI-assisted loan decision?

Company A creates a general-purpose model. Company B uses it to build a loan decision-support system. Company C, a bank, applies the system to real applicants. Some qualified applicants report unjustified rejections.

- A should provide appropriate information about model capabilities, limitations and dependencies within its role.
- B should design and validate the lending system for its intended use, document limitations and provide information to its customers.
- C must govern its own decisions and the system's use: evaluate suitability, assess supplier risks, arrange meaningful human oversight, monitor outcomes and handle complaints.

The bank is the organization using the system and must not pass off its responsibilities to the technology or the vendor. Exact legal obligations and liability depend on the jurisdiction, role, facts and contracts; the example is not a legal conclusion. Accountability also concerns the other actors' own responsibilities. A sound governance arrangement allocates them **before deployment** and requires information and evidence to flow between organizations. The same logic applies to a hospital purchasing diagnostic support, or a retailer deploying a supplier's demand forecasting model.

### Governance KPIs: measuring what we actually do

Governance performance indicators provide evidence about the operation of policies, controls and oversight. Technical model metrics (accuracy, error rate, latency) remain essential but are not sufficient to measure governance. A KPI should state its definition, denominator where relevant, target, owner, frequency and what happens when performance is below target.

| Example governance KPI | Illustrative target (not a regulatory requirement) |
|---|---|
| Known AI systems recorded in the inventory | At least 95% of known systems |
| AI use cases authorized before release | 100% of those requiring approval |
| High-risk systems with completed required assessment | 100% |
| Scheduled reviews completed on time | At least 90% |
| In-scope models monitored for bias and drift | At least 95% |
| Critical AI incidents | Zero; reporting is encouraged, not suppressed |
| Governance issues closed within 30 days | Target set according to risk and severity |
| Staff who complete required AI training | At least 90% |

Example: of 50 reviews of high-consequence recommendations scheduled during a month, 42 were completed and documented on time.

**On-time review completion = 42 / 50 × 100 = 84%.** If the target is 90%, the gap is six percentage points (three additional timely reviews would have met the target). The owner should investigate the reasons for the missed reviews and agree corrective action. This KPI measures review completion, not model accuracy, fairness, quality of review or the absence of harms. A BI dashboard should show evidence, trends and exceptions, not simply report a green indicator. Targets should be justified for the actual context.

## Review questions

1. Why can a deployed AI model become less suitable without a change to its parameters?
2. Explain data, algorithm and model, using a predictive BI example. What else belongs inside the governance boundary?
3. Distinguish an AI harm, a risk source, a risk and a control using an AI application.
4. Explain direction, control and accountability. Distinguish governance, management and operations.
5. Explain how transparency differs from explainability, and how safety differs from reliability.
6. Distinguish Responsible AI principles from governance elements. Map three principles to mechanisms, owners and evidence.
7. Explain the advantages and limitations of centralized, decentralized and hybrid governance.
8. In the loan case, why must the bank govern its own use of the supplier's AI? What information is needed from the supplier?
9. Calculate an on-time review KPI when 36 of 40 required reviews are completed on time. What can it tell you, and what can it not tell you?

## References and further reading

- IAPP. *AI Governance Professional Training: Participant Guide*, v2.1 (2025). Module 1 (AI foundations); Module 2 (AI impacts and Responsible AI, PDF pp. 60–95); Module 3 (organizational governance and risk management, PDF pp. 96–128); selected lifecycle and accountability topics from Modules 4–5 (pp. 129–190). Primary instructional reference; the explanations, diagrams, examples and exercises in this university module are original.
- IAPP. *AIGP Study Guide*, effective February 2026, pp. 3–5. Domain I (foundations); Domains II–IV form the wider professional knowledge context. See the [IAPP AI Governance Center](https://iapp.org/about/ai-governance-center).
- Hemang Doshi. *AI Governance in Practice: Build with ISO/IEC 42001* (Packt, 2026), Chapters 1–3: technical foundations, governance elements and KPIs, and the twelve-principle teaching synthesis. Further chapters cover the detailed frameworks, risk, lifecycle and audit topics.
- OECD. [OECD AI Principles](https://oecd.ai/en/ai-principles). A recognized intergovernmental principles framework.
- NIST. [AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework). A risk management and trustworthiness reference, studied in more detail in Module 8.

*All scenarios are fictional teaching examples. The course supports professional learning but is not an IAPP-certified training course or a guarantee of exam readiness.*
