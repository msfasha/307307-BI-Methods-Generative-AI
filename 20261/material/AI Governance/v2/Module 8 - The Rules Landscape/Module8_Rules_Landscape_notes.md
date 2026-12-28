# Module 8 — The Rules Landscape: EU AI Act, NIST AI RMF and OECD (Lecture Notes)
**Course:** 307307 BI Methods for Generative AI — *AI Governance half* | **University of Petra**
**Reference:** Hemang Doshi, *AI Governance in Practice* (Packt, 2026), Chapters 4, 6, 7 and 8.

> **Central question:** Which external rules apply, and how do we translate them into one governance program?

![Cartoon: a stressed professional behind a stack of books titled EU AI Act, GDPR, ISO/IEC 42001, NIST AI RMF, OECD AI Principles and IEEE 7000 Series](img/fig4_1_simplification.png)
*Figure 4.1 — many rules at once. From AI Governance in Practice (Hemang Doshi, Packt, 2026).*


## Teaching map
**External rules** → **EU AI Act** → **NIST AI RMF** → **OECD and alignment**.

## Learning objectives
By the end of this module you should be able to:
- Tell apart a **regulation**, a **standard** and a **framework**, and say which are legally binding.
- **Classify** an AI system under the EU AI Act’s **risk and transparency categories** and name the main duties of **providers and deployers**.
- Describe the **four functions** of the NIST AI RMF and how **profiles** support a gap analysis.
- Explain the **five OECD AI principles** and why governance programs share **common themes**.

## 1. External rules

**Teaching distinction.** These instruments address different questions. A law tells us what is required if it applies; a standard specifies structured requirements; a framework supports a method of work; international principles express values. Do not treat the four labels as four competing governance programs.

### Regulation, standard, framework
| Kind | Legally binding? | What it is | Example |
|---|---|---|---|
| **Regulation** | Yes | Rules issued by governments or regulators, with penalties | EU AI Act, GDPR |
| **Standard** | No, unless required | Documented requirements for consistent practice; certification possible | ISO/IEC 42001 |
| **Framework** | No, unless required | Structured guidance and good practice for one area | NIST AI RMF |

A standard or framework becomes mandatory when a law, a contract or a certification commitment requires it. AI-related instruments vary by jurisdiction and often reflect the responsible AI principles discussed in Module 7.

### The landscape at a glance
| Name | Type | Issued by | Main focus |
|---|---|---|---|
| EU AI Act | Regulation | European Union | Risk-based AI law for providers and deployers |
| GDPR | Regulation | European Union | Privacy and data protection, including AI |
| US Executive Order on AI (2023) | Directive | US government | National AI safety direction to agencies |
| ISO/IEC 42001 | Standard | ISO and IEC | Management system for AI governance |
| NIST AI RMF | Framework | NIST (USA) | Risk-based management of AI risks |
| OECD AI Principles | Intergovernmental principles | OECD | High-level principles for trustworthy AI |
| IEEE 7000 series | Standards | IEEE | Ethical design of AI and autonomous systems |
| WEF AI Governance Playbooks | Framework | World Economic Forum | Board-level and industry good practice |

*Based on Table 4.1 (Doshi, 2026).* **Update:** the table lists the 2023 US executive order, but it was withdrawn in January 2025. The row is historical; consult current federal, state and sector-specific rules rather than treating it as current law.

**GDPR in one paragraph.** Because most AI systems use personal data, GDPR matters: organizations need a lawful basis, a clear purpose, only the data necessary, accurate data, retention limits, security, a data protection impact assessment for high-risk processing, and safeguards (information, human intervention, the right to contest) for solely automated decisions with significant effects.

## 2. The EU AI Act

**Worked example — credit scoring and chatbots.** A bank may use a conversational assistant to explain mortgage documentation, and a separate model to estimate creditworthiness. The technology alone does not settle their obligations. The first step is intended purpose, then applicability, role, classification and transparency. The bank should record each system separately in its inventory and seek legal review if it enters an EU-regulated context. An AI system can have transparency obligations in addition to other duties. The EU AI Act also has specific rules applying to general-purpose AI model providers.

A comprehensive AI law. It is **legally binding** and **risk-based**.

**Who is in scope?** Article 2 includes providers placing AI systems or general-purpose AI models on the EU market, EU-based deployers, and certain third-country providers and deployers when outputs are used in the EU. Check scope, exclusions and actor-specific obligations.

**What is an AI system?** A machine-based system with some autonomy that infers from data how to produce predictions, recommendations or decisions. Fixed-rule software without learning or inference is generally not covered.

**Roles.** The duties you carry depend on your role:
- **Provider**: develops an AI system or puts it on the market under its own name.
- **Deployer**: uses an AI system in its own operations.
- **Importer**: brings a non-EU provider's system onto the EU market.
- **Distributor**: makes a system available without changing it.

Example: a company that builds an employment-screening system is the provider; the organization that uses it to screen applicants is the deployer. This is the same logic as the A, B, C case in Module 7.

#### Risk and transparency categories (teaching model)
| Level | Rule | Examples |
|---|---|---|
| **Prohibited** (unacceptable risk) | Banned | Specified social scoring and manipulative practices, certain real-time remote biometric identification, emotion inference at work or school (subject to exceptions) |
| **High** | Allowed only with strict requirements | Specified recruitment, creditworthiness, medical devices, education and critical infrastructure uses (Article 6 and annex criteria) |
| **Limited** (transparency risk) | Applicable disclosure or marking duties | Specified chatbots and AI-generated content |
| **Minimal** | No specific high-risk duties solely on this basis; other laws may apply | Spam filters, video games, movie and music recommendations |

*Based on Tables 8.1 and 8.2 (Doshi, 2026).* **The category depends on the purpose and context, not only on the technology.** Facial verification used for access control differs from real-time remote biometric identification in public spaces; specific scope, context and exceptions matter. Always get legal advice for the final classification.

#### Classify it in four steps
1. **Define the purpose**: what is the system for, and how are its outputs used?
2. **Prohibited?** If yes, it cannot be used.
3. **High-risk criteria?** Check Article 6, Annexes I and III, and applicable exceptions. Being in a sector alone is not sufficient.
4. **A transparency duty?** Check Article 50 irrespective of other duties, plus other applicable law. The categories are not mutually exclusive.

Write down your reasoning, and **reassess** when a feature or the purpose changes. (Example: a bank assistant that gives general information later gains a creditworthiness feature and becomes high risk.)

#### What high-risk providers must do
Risk management system (Art. 9) · data governance (Art. 10) · technical documentation (Art. 11) · automatic record-keeping (Art. 12) · information for deployers (Art. 13) · human oversight (Art. 14) · accuracy, robustness and cybersecurity (Art. 15) · conformity assessment and CE marking, post-market monitoring and serious-incident reporting. **Deployers** must use the system as instructed, keep human oversight, monitor it, and make sure its use is not unlawful or discriminatory.

![Cartoon: a boardroom asks why the AI compliance budget is so big; the answer is that the EU AI Act has a bigger budget for penalties](img/fig8_1_eu_penalties.png)
*Image 8.1 — penalties make compliance a board-level topic. From AI Governance in Practice (Hemang Doshi, Packt, 2026).*

#### Penalties and enforcement
| Violation | Illustrative maximum under Article 99 (specific caps and SME treatment apply) |
|---|---|
| Prohibited AI practices | €35 million or 7% of worldwide annual turnover |
| High-risk obligations not met | €15 million or 3% of worldwide annual turnover |
| Misleading information to authorities | €7.5 million or 1.5% of annual turnover |

*Table 8.3 (Doshi, 2026).* The applicable cap depends on violation and operator type; for SMEs the applicable maximum is the lower of the prescribed amount or percentage. National authorities can investigate, audit, order corrective action, and restrict or withdraw systems, in a proportionate, risk-based way. Anyone can complain to their national market surveillance authority. *Check the official EU page for the Act's application dates, which are phased in.*

## 3. The NIST AI Risk Management Framework

**Teaching example — profile gap.** A BI team creates a dashboard showing model performance but has no record of which groups are represented or who reviews deterioration. Govern assigns ownership, Map documents the use and stakeholders, Measure tests performance for relevant segments, and Manage sets action thresholds and corrective actions. These are interrelated functions, not four steps that must be completed in a single sequence.

NIST is a US government standards agency, **not a regulator**. Its AI RMF is **voluntary, flexible and technology-neutral**, yet widely used. It rests on **seven traits of trustworthy AI**: valid and reliable, safe, secure and resilient, accountable and transparent, explainable and interpretable, privacy-enhanced, and fair with harmful bias managed.

It is organized as **Functions → Categories → Subcategories** (4 functions, 19 categories, 72 subcategories):
| Function | Categories | Subcategories | Purpose |
|---|---|---|---|
| **Govern** | 6 | 19 | Policies, roles, accountability, culture, stakeholder and third-party processes |
| **Map** | 5 | 18 | Understand context, purpose, stakeholders, risks, benefits and impacts |
| **Measure** | 4 | 22 | Measure and monitor risks, performance and trustworthiness |
| **Manage** | 4 | 13 | Prioritize and treat risks; respond, recover and improve |

*Table 6.1 (Doshi, 2026).* You do **not** have to apply every subcategory: an organization that only buys third-party AI may skip those about building its own models.

**Putting it to work.**
- **Profiles**: a *current profile* says what you do now, a *target profile* says what you want. The difference is your gap and your to-do list. (Example: for GOVERN 1.1, current "AI laws are identified but not documented or reviewed", target "documented, assigned to owners and reviewed periodically".)
- **Playbook**: practical suggestions for each subcategory.
- **Crosswalks**: show how the AI RMF lines up with other frameworks such as ISO/IEC 27001, so you do not repeat work.
- Treat the checklist as an **implementation tool, not a tick-box list**: pick relevant subcategories, assess current state, find gaps, assign owners, keep evidence, review again.

## 4. OECD principles and alignment

**One control, several purposes.** An agreed human-review process, recorded in an approval workflow, may support fairness, accountability and applicable regulatory requirements. The control is implemented once, but the team still maps it to each instrument, verifies the specific obligations and retains evidence.

### The OECD AI Principles
The OECD has 38 member countries. Its AI Principles (adopted 2019, the first intergovernmental AI standard; updated May 2024 for generative AI, safety, information integrity, privacy, copyright and sustainability) are **not legally binding** but have shaped the EU AI Act and ISO/IEC 42001. They are technology-neutral and apply to developers, deployers and buyers across the lifecycle.
1. **Inclusive growth, sustainable development and well-being**: benefit people and the planet, including AI's energy use.
2. **Respect for the rule of law, human rights and democratic values, including fairness and privacy.**
3. **Transparency and explainability**: people know when AI is used and can understand outcomes.
4. **Robustness, security and safety** throughout the lifecycle.
5. **Accountability**: clear roles for who answers for the system.

Practice examples: assess social impact before approving a hiring tool; test for bias across groups; disclose chatbot use; test regularly and monitor for drift; name an owner for each AI system and give people a way to appeal.

### One program, many rules
| OECD principle | ISO/IEC 42001 | NIST AI RMF |
|---|---|---|
| Inclusive growth and well-being | AI policy, objectives, risk assessment, continual improvement | Govern and Map: impacts, benefits and costs |
| Human rights and fairness | Data governance, human oversight, bias controls | Map, Measure (bias), Manage |
| Transparency and explainability | Documentation, communication, disclosure | Map, Measure (explainability), Manage |
| Robustness, security and safety | Lifecycle controls, monitoring, incident management | Measure and Manage |
| Accountability | Leadership, roles, governance structures, audits | Central to Govern |

*Based on Table 7.1 (Doshi, 2026).* Table 4.2 (Doshi, 2026) compares six sources (OECD, ISO/IEC 42001, NIST AI RMF, EU AI Act, WEF, IEEE) against the twelve Responsible AI principles. Accountability, fairness, transparency, explainability, security, safety, human oversight and compliance appear in all six. **Practical lesson:** do not build six programs. Find the common requirements, build shared controls once, then add the extras that a specific law demands.

## Primary sources and further reading
- [EU AI Act, Regulation (EU) 2024/1689](https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng) — Articles 2, 5, 6, 9–15, 25–26, 50, 99 and Annexes I and III.
- [NIST AI RMF 1.0](https://doi.org/10.6028/NIST.AI.100-1)
- [OECD AI Principles](https://oecd.ai/en/ai-principles)
- [ISO/IEC 42001:2023](https://www.iso.org/standard/42001)

## Review Questions
1. What is the difference between a regulation, a standard and a framework? Give one example of each.
2. Explain the four teaching categories and give an example; why can transparency duties overlap?
3. Why can the same technology (for example facial recognition) fall into different risk levels?
4. What is the difference between a provider and a deployer? Give an example of a duty for each.
5. List the four NIST AI RMF functions and say in one sentence what each does.
6. What are a current profile and a target profile, and how do they help?
7. List the five OECD AI principles. Which one do you think is hardest to apply, and why?
8. Why should an organization look for common themes across AI rules instead of building a separate program for each?

---
*Figures in these notes and slides are reproduced from Hemang Doshi, AI Governance in Practice (Packt, 2026), for internal University of Petra classroom use. The campus scenario in the activity is fictional. This module gives practical guidance, not legal advice.*
