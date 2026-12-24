# Module 8 — The Rules Landscape
**Course:** 307307 BI Methods for Generative AI · University of Petra · Semester 20261

> How do regulations, standards and frameworks fit into one governance program?

## Teaching map
This module belongs to a continuous fictional bank case (LoanAssist). The course uses four categories: principles (what), organizational structure (who), processes and controls (how), and assurance (proof).

## Learning objectives
- Distinguish binding regulations, management-system standards, risk frameworks and principles.
- Explain the simplified EU AI Act risk model and the significance of actor roles and intended purpose.
- Compare the OECD values and NIST AI RMF functions and map overlapping expectations to controls.

## One bank, several external sources

*A single AI system may face many overlapping expectations*

- **Applicable law:** Determines mandatory obligations and prohibitions.
- **Management standard:** Gives a structured way to establish and maintain governance.
- **Risk framework:** Organizes how to identify, assess and address uncertainty.
- **Principles:** Describe desirable qualities and values.

Think of four different questions, rather than memorizing four lists. A standard or framework may become binding through regulation, contract or a certification commitment. Legal scope varies by jurisdiction and use.

## Four instruments, four jobs

*Use them together where relevant*

- **EU AI Act:** Regulation: what must covered actors do?
- **ISO/IEC 42001:** Management-system standard: how is governance institutionalized?
- **NIST AI RMF:** Voluntary framework: what risk management activities should we perform?
- **OECD AI Principles:** Shared values: what should trustworthy AI achieve?

GDPR and applicable local data protection, banking and sector requirements also matter. A legal team should determine actual applicability. NIST, OECD and ISO do not create legal obligations by themselves. Other references (IEEE ethical-design standards, industry playbooks) can supplement a program when relevant.

## EU AI Act: classify the use case

*The purpose and context matter more than the model*

- **Prohibited practices:** Certain uses are prohibited subject to the specified statutory scope and exceptions.
- **High-risk systems:** Some uses, including specified creditworthiness and employment applications, face strict requirements.
- **Specific transparency obligations:** Covered chatbots and certain synthetic-content uses may have disclosure duties.
- **Other systems:** May have fewer AI-Act-specific requirements; other laws can still apply.

The four-level teaching model is a simplification. The Act includes separately defined obligations for general-purpose AI models; categories, exceptions, actors and phased application dates require checking the current official text. For LoanAssist, first ask whether it falls within the territorial and substantive scope of the Act, then classify its intended purpose. A general FAQ chatbot has a different intended use from scoring loan applicants. Do not apply EU rules automatically to every Jordanian system.

## The actor's role determines the duties

*Identify the organization before assigning obligations*

- **Provider:** Develops or markets an AI system under its name.
- **Deployer:** Uses an AI system under its authority.
- **Importer:** Places a qualifying third-country system on the EU market.
- **Distributor:** Makes a system available in the supply chain under the Act's definitions.

Covered high-risk provider requirements include risk management, data governance, documentation, logs, information for deployers, human oversight, accuracy/robustness/cybersecurity, conformity and post-market responsibilities. Deployers have distinct duties including following instructions, oversight and monitoring. Check the official Act for exceptions and exact responsibilities. A bank that substantially modifies a system or changes its intended purpose may take on provider obligations. This is educational, not legal advice.

## NIST: four functions of AI risk management

*Govern supports the other three functions throughout*

- **Govern:** Establish policy, culture, accountability and the risk management process.
- **Map:** Understand the context, stakeholders, benefits and potential harms.
- **Measure:** Assess trustworthiness, performance and risk using evidence.
- **Manage:** Prioritize, treat, monitor and respond to risks.

NIST AI RMF 1.0 organizes these functions into categories and subcategories. The course's reference counts 19 categories and 72 subcategories; their purpose is detailed implementation, not memorization. Use a current and target profile to identify gaps, the Playbook for practical ideas, and crosswalks to avoid duplicate work. The functions can be iterative, not four rigid sequential steps.

## Three lists describing trustworthy AI

*They overlap because organizations care about the same outcomes*

- **Course: 12 principles:** Fairness, privacy, accountability and other commitments introduced in Module 7.
- **OECD: five values-based principles:** Benefit and sustainability; human rights and fairness; transparency and explainability; robustness and safety; accountability.
- **NIST: seven characteristics:** Valid and reliable; safe; secure and resilient; accountable and transparent; explainable and interpretable; privacy-enhanced; fair with harmful bias managed.

The OECD values-based principles have their own formal wording and are accompanied by policy recommendations. These teaching summaries show conceptual overlap, not identical definitions. The OECD and NIST frameworks group several ideas together that the course's 12-principle list separates.

## One fairness control can serve multiple needs

*Map common expectations to one implementation*

- **Responsible AI principle:** Fairness in credit decisions.
- **OECD and NIST:** Respect rights, manage harmful bias, measure outcomes.
- **ISO 42001:** Establish ownership, risk management, operational controls and supporting evidence.
- **Applicable law:** Identify and satisfy specific legal requirements; document the reasoning.

A bias test and a human-review workflow may help meet several expectations simultaneously. They do not automatically prove compliance with every instrument. Build a requirement-to-control crosswalk that records source, applicable obligation, owner, control, evidence and residual gaps.

## Choosing a starting point

*The organization can combine the instruments*

- **New program:** Use principles to set policy goals and a risk framework to prioritize work.
- **Formal program:** Use ISO/IEC 42001 to build an auditable management system.
- **Legal obligation:** Determine scope and compliance requirements first; address gaps.
- **Existing program:** Cross-map existing controls instead of building separate teams or registers.

Practical exercise: contrast a customer-service chatbot, a loan recommender and a biometric system. Classify by purpose and context, explain assumptions, and consult the exact current legal text for any decision. A current/target profile helps prioritize implementation without relying on an arbitrary checklist.

## Practical activity
Create a one-page requirements crosswalk for LoanAssist: choose two relevant Responsible AI principles, one OECD/NIST concept for each, one potential control, responsible owner and evidence. For a hypothetical EU deployment, explain the intended purpose and actor role, and list two questions a legal team must resolve. Do not claim legal compliance without a formal assessment.

## Review and discussion
- What problem does this module solve within the overall governance system?
- Explain two distinctions that would prevent ambiguity in practice.
- Apply a concept to LoanAssist, and identify the responsible owner or evidence where relevant.

## References and further reading

- Doshi (2026), chapters 4, 6–8.
- EU AI Act (Regulation (EU) 2024/1689): https://eur-lex.europa.eu/eli/reg/2024/1689/oj
- NIST AI RMF 1.0: https://doi.org/10.6028/NIST.AI.100-1
- NIST AI RMF: https://www.nist.gov/itl/ai-risk-management-framework
- OECD AI Principles: https://www.oecd.org/en/topics/ai-principles.html
- ISO/IEC 42001: https://www.iso.org/standard/42001

The fictional bank and examples are teaching illustrations, not actual organizations or legal advice. Check applicable law and current issuer requirements before acting.
