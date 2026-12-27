# Module 9 — ISO/IEC 42001 and Governance Structure (Lecture Notes)
**Course:** 307307 BI Methods for Generative AI — *AI Governance half* | **University of Petra**
**Reference:** Hemang Doshi, *AI Governance in Practice* (Packt, 2026), Chapters 5, 11, 12 and 13. Supplement with the official ISO/IEC 42001:2023 standard.

> Module 8 looked at the rules outside the organization. This module is about building governance **inside** it. We study the standard for an **AI management system (ISO/IEC 42001)**, learn how to **choose among frameworks**, see **who owns what** in a governance structure, and list the **documents** that turn policy into evidence. In the activity you build a management system for the fictional Jordanian bank and its loan-recommendation agent.

![Cartoon: "What is the most difficult part of AIMS certification?" "The auditor."](img/fig5_1_auditor.png)
*Figure 5.1 — certification means proving it works. From AI Governance in Practice (Hemang Doshi, Packt, 2026).*

## Learning Objectives
By the end of this module you should be able to:
- Describe the structure of **ISO/IEC 42001**: clauses 4–10, Annex A controls and the **Statement of Applicability (SoA)**.
- Explain the **road to certification** and what **auditors look for**.
- **Choose** between the OECD principles, the NIST AI RMF and ISO/IEC 42001 for a given situation.
- Assign governance roles with a **RACI matrix** and name the **documents** a governance program needs.

## 1. ISO/IEC 42001 at a glance
- It is the **first international management-system standard for AI** (2023). It sets requirements for an **AI Management System (AIMS)**: the policies, processes, roles, responsibilities and controls used to manage AI in a structured way.
- It is published by **ISO** (International Organization for Standardization, members in 160+ countries) and **IEC** (International Electrotechnical Commission). Standards are drafted by expert working groups, reviewed by member countries and approved by a two-thirds vote.
- It uses the **same management-system structure as ISO/IEC 27001** (information security), so it fits with existing security, privacy and risk programs.
- Organizations can be **certified** by an accredited certification body. Certification assesses the management system against the requirements within its stated scope. Check the certificate scope and certification body.

## 2. Ten clauses
| Clause | Title | In plain words |
|---|---|---|
| 1–3 | Scope, normative references, terms | Informational, not audited |
| 4 | Context of the organization | Understand internal and external factors; define the AIMS scope |
| 5 | Leadership | Top management commitment, AI policy, roles and accountability |
| 6 | Planning | AI risk assessment, risk treatment, objectives |
| 7 | Support | Resources, competence, awareness, communication, documents |
| 8 | Operation | Operational controls across the AI lifecycle |
| 9 | Performance evaluation | Monitoring, measurement, internal audit, management review |
| 10 | Improvement | Corrective action and continual improvement |

*Based on Table 5.1 (Doshi, 2026).* **Clauses 4–10 contain the management-system requirements.** The defined scope matters. An audit evaluates the requirements and evidence across that scope.

## 3. Annex A, controls and Statement of Applicability

The requirements in Clauses 4–10 tell the organization what its management system must accomplish. Controls are measures selected to address actual risks and requirements. Annex A supplies reference controls against which the organization checks its selections. Annex B gives implementation guidance, Annex C describes potential AI-related organizational objectives and risk sources, and Annex D discusses cross-domain or sector-specific use of the management system.

| Annex A grouping | Example in our fictional bank |
|---|---|
| A.2 Policies related to AI | Approved scope of the lending and customer-service agents |
| A.3 Internal organization | Owner, responsibilities, concern reporting |
| A.4 Resources for AI systems | Inventory model, tools, data, computing and people |
| A.5 Assessing impacts of AI systems | Consider applicant access, privacy and ability to appeal |
| A.6 AI system lifecycle | Design, validation, deployment, monitoring and changes |
| A.7 Data for AI systems | Verify provenance, quality and units of income data |
| A.8 Information for interested parties | Customer notices, limitations, officer instructions |
| A.9 Use of AI systems | Ensure permitted use, competent operators and human review |
| A.10 Third-party and customer relationships | Vendor responsibility, change notices, evidence and service arrangements |

Consult the licensed standard for the exact text and control identifiers. The controls are a reference set, with applicability determined by risk treatment and applicable requirements. A bank may need additional controls for agent tool calls, document injection, or memory isolation. Do not exclude every development-related control simply because the model is purchased: the bank may build an agent integration or configure the workflow itself.

### Statement of Applicability (SoA)

The SoA documents necessary controls, reasons for inclusion, implementation status and reasons for exclusions from the reference set. It is connected to the risk treatment plan rather than a generic checklist.

| Reference/measure | Decision and rationale | Implementation evidence |
|---|---|---|
| A.6 lifecycle | Include because updates can alter recommendations and tool use | Version-specific test and approval record |
| A.10 supplier oversight | Include because the credit model is vendor supplied | Supplier change notice reconciled to deployed version |
| Extra agent permission control | Include because a tool-using agent could alter a customer record | Read-only authorization test, denied write test and permission inventory |
| Training-specific control | Assess individually within actual scope; justify any exclusion | System architecture, supplier evidence and documented rationale |

A full SoA uses the actual control references and covers the entire AIMS scope. This table is a miniature exercise.

### Implement the management-system cycle

Plan sets scope, objectives and risk criteria (4–6). Do provides competent people, documented information and operational controls (7–8). Check compares results with objectives and independently audits (9). Act corrects nonconformities and improves the management system (10). For example, after the weekly-pay error, verify the validation rule, deploy under approval, check the next 100 comparable files, and address repeated exceptions. A project ending on go-live cannot complete this cycle.

## 4. The road to certification
1. **Write an AI governance policy** aligned with the standard.
2. **Run a gap assessment** against the requirements and assign fixes.
3. **Prepare the SoA.**
4. **Implement and keep evidence**: risk and impact assessments, data checks, bias tests, documentation, human review, monitoring.
5. **Certification audit** by an accredited body.

Case study: a lender using AI for loans found no AI-specific impact assessment, an incomplete inventory, weak data quality and bias checks, limited explainability, and no defined human oversight or monitoring, and assigned each gap to an owner.

### What auditors look for
The auditor does not only check that documents exist. They want **objective evidence** that the system is established, followed, monitored and improved, and may interview staff.
- **AI inventory**: systems in scope, purpose, owner, data, risk class, status.
- **Risk assessment and treatment**: risks found, plans made, owners assigned, controls implemented.
- **Roles and responsibilities**: assigned, understood, with authority and resources.
- **Controls in operation**: data, oversight, transparency, security, lifecycle, monitoring, third parties.
- **Policies and procedures**: approved, communicated, followed.
- **Monitoring and measurement**: results, risk indicators, incident records.
- **Incidents and corrective action**: recorded, investigated, fixed, re-checked.
- **Internal audit and management review**: done on a schedule, with follow-up.
- **Training, documented information and continual improvement.**

A well-written policy that is not followed leads to **findings (nonconformities)**.

### Choosing and integrating frameworks
| Our situation | Good starting point | Why |
|---|---|---|
| Just starting an AI governance program | OECD AI Principles | Direction without heavy process |
| Ready for detailed policies but want flexibility | NIST AI RMF | Four functions; you choose how to apply them |
| Need a formal, organization-wide, auditable system, maybe certification | ISO/IEC 42001 | Management system with roles, controls and audit |
| Potential EU AI Act scope | EU AI Act | It is law: first check whether it applies |

*Based on Chapter 11.* The instruments are **complementary**: OECD says what good looks like, NIST says which risk activities to run, ISO says how to build them into the organization, and the law says what you must do. ISO has a practical advantage because it is a management system, is implementation-oriented, supports audit evidence, gives enterprise-wide consistency and fits lifecycle thinking. In its mapping tables, the OECD principles and NIST's Govern, Map, Measure and Manage correspond to ISO clauses and Annex A controls, so a well-run ISO system covers much of both. *Counter-view for discussion:* a small organization may find a full management system too heavy, and may start with NIST or the OECD principles.

### Build on ISO/IEC 27001
If you already have an information security management system, you can reuse much of it, though 42001 is not only an extension (security and responsible AI have different goals):
1. **Review the scope** (it need not be identical).
2. **Align risk management**: add AI risk criteria (fairness, transparency, safety, oversight) to the existing method and register.
3. **Align the committee**: widen the existing IT or security committee to include AI.
4. **Align management review.**
5. **Align internal audit**, adding AI expertise where needed.

## 5. Governance structure
![Cartoon: people in a meeting each say "I thought someone else was responsible"; one says "This is why we require a RACI matrix!"](img/fig12_1_raci_cartoon.png)
*Figure 12.1 — role clarity. From AI Governance in Practice (Hemang Doshi, Packt, 2026).*

A structure answers **four questions**: who **owns** the AI system, who **approves** its use, who **monitors** its behavior, and who is **accountable** when something goes wrong. It should build on existing governance and risk arrangements.

| Role | Main job |
|---|---|
| Board and senior management | Set direction, approve policy, define risk appetite |
| AI governance committee | Review high-risk use cases and significant risks (may be an existing committee) |
| **AI GRC officer** | Coordinates governance: policies, inventory, risk register, regulation tracking. **Not** the owner of every system |
| **AI system owner** | Accountable for one system's purpose, risks and lifecycle |
| Business and AI development teams | Build and run systems; control data, bias and performance |
| IT and information security | Secure environment, access, logging, incident response |
| Risk and compliance | Second-line oversight; review high-risk use cases |
| Legal and privacy | Laws, contracts, data protection, intellectual property |
| Internal audit | Independent assurance; never runs AI systems |

### Governance operating models

A centralized model gives a central committee and risk function a company-wide view; it risks bottlenecks if every low-risk decision must reach the board. A decentralized model delegates to business units and can respond quickly but may produce inconsistent practices. A hybrid model sets common rules and high-risk escalation centrally while lending, fraud and service teams own their systems. Choose based on authority, consistency and expertise. Independent audit remains separate from the teams operating controls.

The bank can use its existing committee with an expanded mandate. The AI GRC coordinator maintains the overall inventory and organizes reporting. The lending director owns the lending outcomes and has delegated authority for releases within policy. Fraud and service owners handle their respective agents. The CISO and data protection function advise on security and privacy. Each agent's business owner remains accountable for its lifecycle and must have the resources to act.

### RACI matrix
**R**esponsible (does the work) · **A**ccountable (owns the outcome; one per activity) · **C**onsulted · **I**nformed. Selected rows of Table 12.1:

| Activity | Board | AI cttee | GRC officer | System owner | Dev team | Risk/ compl. | Legal/ privacy | Security | Audit |
|---|---|---|---|---|---|---|---|---|---|
| Approve AI governance policy | A | R | C | I | I | C | C | C | I |
| Maintain AI inventory | I | I | R | A | C | C | I | C | I |
| Conduct AI risk assessment | I | C | R | A | C | C | C | C | I |
| Regulatory and legal assessment | I | C | R | C | I | C | A/R | I | I |
| Approve high-risk AI system | A | R | C | C | C | C | C | C | I |
| Monitor AI system | I | C | C | A | R | C | C | R | I |
| Manage AI incidents | I | C | R | A | R | C | C | R | I |
| Independent governance audit | I | I | C | C | I | C | C | C | A/R |

#### Worked RACI for a model and agent release

| Task | Lending director | Release analyst | Risk team | Security | Branch supervisors | Internal audit |
|---|---|---|---|---|---|---|
| Prepare regression evidence | A | R | C | C | I | I |
| Authorize release within delegated limits | A | R | C | C | I | I |
| Review tool permissions | C | R | C | A | I | I |
| Test approvals independently | I | C | C | C | I | A/R |

For changes beyond delegated limits, the committee or senior authority decides. The agent itself cannot be the accountable party. Neither a completion event nor a vendor approval is the bank's release authorization.

Disagreements (for example between the business owner and Legal) are escalated to the committee or senior management. Customize the matrix: not every organization has all these roles.

**Typical pitfalls:** a separate structure when an existing committee could do it · no named owner per system · the GRC officer becoming the owner of everything · a committee with no real authority · no escalation path · governance as a one-time activity · weak evidence · no independent assurance.

## 6. Governance documents
![The five levels of AI governance documents: policy, procedures, guidelines, templates and checklists, records and evidence](img/fig13_2_doc_hierarchy.png)
*Figure 13.2 — from intent to evidence. From AI Governance in Practice (Hemang Doshi, Packt, 2026).*

**Policy** (what and why) → **Procedures** (how and who) → **Guidelines** (recommended practice) → **Templates and checklists** (make it repeatable) → **Records and evidence** (prove it was done).

Documents a program typically needs: AI governance policy · use-case assessment and approval form · AI system inventory · impact assessment · risk assessment and risk register · vendor and third-party assessment · model and system documentation · monitoring and review records · incident procedure and records · change management records · committee records · training records · governance review and audit records.

Example of change management: a loan model that only recommended now decides loans automatically. That is a significant change, so it needs a new risk and impact assessment and approval.

### Documents demonstrated in the bank

A real inventory could record system ID, owner, intended purpose, underlying model/API, tools, sensitive data, users, deployment status, risk class, approval date and version. Register the customer service agent as a separate use case from the lending agent. When a multi-agent team is assessed as one system, retain its component interfaces as well.

A change-management record captures old and new model, prompt, retrieval index and tool versions, reason, affected workflows, tests, exceptions and authorized approver. The bank needs regression tests after any material change, including altered data schema and tool permissions. A template supplies fields. A completed record documents the specific event. The evidence is stronger when it can be reconciled with an independent deployment log.

### What an AI governance policy contains
Purpose and objectives · scope and applicability · governance principles · roles and responsibilities · AI risk management · AI use-case governance · data governance for AI · model and system governance · human oversight and accountability · third-party and vendor governance · security and resilience · compliance and legal alignment · incident management and response · documentation and record keeping · training and awareness · monitoring, review and continuous improvement · exceptions and non-compliance · policy approval, review and maintenance. *(Figure 13.3.)* The policy should cover built, bought and third-party AI, including generative AI tools.

## 7. Worked case and workshop

The bank's release dashboard says all 18 submitted forms have approval. Its separate deployment inventory contains 20 installed versions. After reconciliation, verified coverage is 18/20 = 90%. Two deployments lack matching approval records. Investigate whether the approval was omitted from the register or a deployment bypassed the gate. Review version-specific test evidence and tool permissions. The lending director makes the response decision under delegated authority and records it.

In the worksheet, students map a control to its risk, create a RACI assignment, distinguish policy from procedure, calculate approval coverage and defend a release decision. One shared management system can support several AI agents using different controls. Module 10 examines risk and impact assessment in depth.

## Review Questions
1. What is an AI Management System, and why is ISO/IEC 42001 called a management-system standard?
2. Which clauses are mandatory for certification? Name three of them and their purpose.
3. What is a Statement of Applicability and why do auditors value it?
4. List the steps on the road to certification. Why is a gap assessment useful?
5. Give four kinds of evidence an auditor may ask for.
6. In which situations would you start with the OECD principles, the NIST AI RMF or ISO/IEC 42001?
7. What do R, A, C and I stand for? Why should each activity have only one A?
8. Why is the AI GRC officer not the owner of every AI system?
9. Name the five levels of the document hierarchy and give one example of each.

---
*Figures in these notes are reproduced from Hemang Doshi, AI Governance in Practice (Packt, 2026), for internal University of Petra classroom use. The bank and all activity data are fictional.*

**Further reading:** [ISO/IEC 42001:2023](https://www.iso.org/standard/42001).
