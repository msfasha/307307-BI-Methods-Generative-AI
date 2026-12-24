# Module 9 — ISO 42001 and Governance Structure
**Course:** 307307 BI Methods for Generative AI · University of Petra · Semester 20261

> How does an organization turn principles and requirements into a management system?

## Teaching map
This module belongs to a continuous fictional bank case (LoanAssist). The course uses four categories: principles (what), organizational structure (who), processes and controls (how), and assurance (proof).

## Learning objectives
- Explain ISO/IEC 42001 clauses 4–10, the reference controls and the Statement of Applicability.
- Assign accountability with RACI and distinguish organizational roles, policies, procedures and evidence.
- Explain how management-system implementation and certification differ.

## From policy intent to an operating system

*Module 7 defined governance; Module 8 identified external expectations*

- **Governance framework:** Defines authority, commitments and the way decisions are made.
- **AI management system (AIMS):** Institutionalizes those commitments through roles, processes, resources and evidence.
- **ISO/IEC 42001:** Specifies requirements for establishing, maintaining and improving an AIMS.

ISO and IEC publish the standard. Organizations can seek independent certification of their management system within a defined scope. Certification is not evidence that every model is flawless or that all laws are met. An AIMS can build on existing quality, information security and risk management systems.

## Seven mandatory requirements clauses

*Clauses 1–3 are introductory; clauses 4–10 establish the AIMS*

- **Plan: 4, 5, 6:** Context and scope; leadership and policy; planning and risk.
- **Enable: 7:** Resources, competence, communication and documented information.
- **Do: 8:** Operate the planned processes and controls.
- **Check and improve: 9, 10:** Performance evaluation, internal audit, management review and continual improvement.

This grouping is a teaching interpretation of the standard's management-system cycle. Formal clause titles are: 4 Context of the organization; 5 Leadership; 6 Planning; 7 Support; 8 Operation; 9 Performance evaluation; 10 Improvement. Clauses 1–3 cover scope, normative references, and terms. Use authorized copies of the standard for exact requirements.

## Controls make the management system operational

*Annex A helps select and justify controls*

- **Risk assessment:** Understand the risks and impact of using LoanAssist.
- **Controls:** Choose appropriate measures for policy, data, lifecycle, accountability and monitoring.
- **Statement of Applicability (SoA):** Record applicable controls, implementation status and justification for inclusion or exclusion.
- **Evidence:** Show how the selected controls operate in practice.

Annex A is the reference control set; B offers implementation guidance; C addresses AI-related organizational objectives and risk sources; D covers use across domains or sectors. Common control topics include policies, internal organization, resources, impact assessment, lifecycle, data, information for interested parties, use and third-party/customer relationships. The SoA records necessary controls and justifications; additional controls may be needed. An example: a vendor model is assessed even if the bank does not train its own models.

## Governance structure: who is accountable?

*Establish ownership rather than a separate committee for every issue*

- **Board and leadership:** Set direction, resources and risk appetite.
- **Governance committee:** Approve or escalate significant AI uses and risks.
- **System owner and delivery team:** Own the use case and implement the controls.
- **Oversight and audit:** Challenge or support controls within their mandates; internal audit provides independent assurance.

The AI GRC officer coordinates inventory, policies, risk communication and reporting; the officer does not own every system. Business owners, technical teams, data owners, privacy specialists and IT security have dedicated responsibilities. Build on existing committees if they have the mandate, capacity and authority. Independent audit must not run or approve the controls it audits.

## RACI specifies responsibility for an activity

*One accountable role per decision, with clear escalation*

- **R: Responsible:** Performs the work: the model-validation team tests LoanAssist.
- **A: Accountable:** Owns the outcome: the named system owner accepts responsibility for validation completion.
- **C: Consulted:** Offers input: credit-risk, privacy and legal specialists.
- **I: Informed:** Receives updates: the governance committee and relevant leadership.

RACI is a way to allocate roles, not an AI standard. One accountable role for each activity avoids ambiguity; responsibility can be shared where the process requires it. For high-risk launch, assign a separate approval activity: committee or delegated senior leader is accountable, owner prepares recommendation, risk and legal are consulted. Independence applies to internal audit.

## From policy to evidence

*Each document serves a distinct function*

- **Policy:** What and why: define approved use and required review.
- **Procedure and guideline:** How and who: operational steps and recommended practices.
- **Template and checklist:** Standardize how staff record decisions and assessments.
- **Record and evidence:** Show what actually happened: approval, validation result, log or action.

The five levels are policy, procedures, guidelines, templates/checklists, and records/evidence. Typical governance documents include AI inventory, use-case proposal and approval, impact assessment, risk register, vendor assessment, model documentation, monitoring logs, incident records, change approvals, committee and training records, and audit evidence. The AI policy sets scope, objectives, principles, risk approach, roles, ownership, controls, oversight, exceptions, reviews and updates. Avoid creating documents that staff never use.

## A certification audit assesses the management system

*The path to certification is a systematic evidence exercise*

- **Establish:** Scope, policy, roles, objectives and gap assessment.
- **Implement:** Assess impacts and risks, select controls and prepare the SoA.
- **Verify:** Monitor results, conduct internal audit and management review, correct gaps.
- **External assessment:** An independent certification body assesses the AIMS against requirements.

Certification is optional unless required by another obligation. The textbook's five steps are policy, gap assessment, SoA, implement and keep evidence, then certification audit; this slide groups the same process in operational order. Relevant evidence includes inventory, risk and impact assessment, working controls, ownership, monitoring, incident correction, training, review and audit. Passing a certification audit does not eliminate risk or replace compliance checks.

## The first governance package for LoanAssist

*Use a small set of linked records, not isolated paperwork*

- **System inventory:** Purpose, scope, model/vendor, owner, status and risk class.
- **Approval record:** Conditions, reasons, oversight plan and escalation authority.
- **Risk register and SoA:** Risks, responses, selected controls, justifications and evidence.
- **Review and audit schedule:** When to measure, reassess and independently test the system.

Treat the package as a living set of records. When a tool changes from recommendation to automatic decisions, reassess impact/risk and seek appropriate approval. Align with ISO 27001 or existing GRC systems where applicable, especially scope, risk criteria, committee, review and audit. ISO 42001 focuses on AI management, whereas ISO 27001 focuses on information security.

## Practical activity
Build a governance package for LoanAssist: name its accountable owner, assign RACI for validation and launch approval, write one policy and one operational procedure, define three inventory fields, and describe one control and the evidence an independent reviewer needs. Explain why the system owner cannot independently audit their own work.

## Review and discussion
- What problem does this module solve within the overall governance system?
- Explain two distinctions that would prevent ambiguity in practice.
- Apply a concept to LoanAssist, and identify the responsible owner or evidence where relevant.

## References and further reading

- Doshi (2026), chapters 5, 11–13.
- ISO/IEC 42001:2023: https://www.iso.org/standard/42001
- ISO certification: https://www.iso.org/certification.html

The fictional bank and examples are teaching illustrations, not actual organizations or legal advice. Check applicable law and current issuer requirements before acting.
