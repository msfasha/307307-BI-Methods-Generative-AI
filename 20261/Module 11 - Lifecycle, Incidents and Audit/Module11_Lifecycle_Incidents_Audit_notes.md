# Module 11 — Lifecycle, Incidents and Audit
**Course:** 307307 BI Methods for Generative AI · University of Petra · Semester 20261

> How do we keep AI governance effective after the initial decision?

## Teaching map
This module belongs to a continuous fictional bank case (LoanAssist). The course uses four categories: principles (what), organizational structure (who), processes and controls (how), and assurance (proof).

## Learning objectives
- Apply governance checkpoints during the seven lifecycle stages and identify AI security threats.
- Describe incident triage, investigation, response, reporting, review and documentation.
- Distinguish operational monitoring from independent audit, and test evidence of an effective control.

## Approval is the beginning of operational governance

*A model can change even after it passes validation*

- **Design and launch:** Establish an approved use, appropriate controls and validation evidence.
- **Ongoing operations:** Monitor shifts in outcomes, data quality, security and usage.
- **Assurance and correction:** Address incidents, learn from failures and independently test controls.

This continues the risk and control register from Module 10. Governance spans the whole period, not a one-off approval. A control may be preventive, detective or corrective; monitoring looks for signals, incident response handles events, and assurance provides independent evaluation.

## Seven lifecycle stages

*Each stage has a governance checkpoint*

- **1 Ideation; 2 Data preparation:** Approve intended use; check source, quality, legality and bias of data.
- **3 Development; 4 Validation:** Document design and test performance, bias, robustness and security; obtain sign-off.
- **5 Deployment; 6 Monitoring:** Authorize launch, enforce access and oversight, review drift and incidents.
- **7 Retirement:** Approve decommissioning, dispose of data safely and retain required records.

This seven-stage lifecycle is an illustrative course model. Testing and validation should have appropriate independence; formal deployment approval should verify risk and impact assessments, oversight and support readiness. Retirement includes updating inventory and registers, fulfilling retention obligations and lessons learned. For third-party systems, perform due diligence, contract for appropriate requirements, obtain assurance evidence and monitor after deployment.

## Monitoring is the control feedback loop

*The bank sees a rise in rejection rates for a group*

- **Signal:** A dashboard shows a divergence in outcomes or worsening validation measures.
- **Investigate:** Determine whether the cause is drift, data quality, a process change or other explanation.
- **Correct:** Escalate, suspend or adjust the use as appropriate; approve changes before release.
- **Verify:** Recheck the affected controls and record decisions and residual risk.

Drift can mean changes in input data or in relationships between inputs and outcomes; monitor relevant performance and fairness metrics, not just overall accuracy. Retraining creates a changed model requiring appropriate testing and approval. A change in intended purpose may change risk classification and legal duties. BI students can build operational dashboards while understanding that dashboards support decisions and are not governance by themselves.

## AI security protects three kinds of assets

*Understand what attackers or accidents could affect*

- **Data:** Poisoning, leakage or tampering; protect access, provenance and integrity.
- **Models:** Adversarial inputs, extraction or inversion; test robustness and control access/versions.
- **Infrastructure and integration:** Prompt injection, supply-chain failures and denial of service; secure tools, dependencies and availability.

The seven threats from the original module are data poisoning, adversarial attacks, prompt injection, model theft/extraction, model inversion, supply-chain compromise and denial of service. Some span multiple assets. Security specialists run controls (e.g. least privilege, encryption, validation, patching, logging, monitoring); GRC coordinates coverage and oversight. Avoid treating an LLM's output as trusted instructions to a tool without appropriate controls.

## When a potential harm becomes an incident

*An incident is broader than a system outage*

- **Definition:** An event causing or potentially causing harm, noncompliance or significant risk.
- **Severity:** Assess impact, criticality, data sensitivity, recurrence and reporting obligations.
- **Framework:** Agree roles, reporting, procedures, logging/categorization, communication/escalation and third-party responsibilities.

The seven incident-framework components are definition, roles/responsibilities, reporting process, procedures, logging/categorization, communication/escalation, and third-party roles. Integrate AI incidents with the organization's existing IT, security, privacy and operational incident management. Document severity thresholds, such as critical outage or sensitive-data exposure, and ensure legal/reporting timelines are evaluated appropriately. Near misses and repeated small events can count.

## Six steps of incident response

*Handle the harm first, investigate the cause, prevent recurrence*

- **1 Triage; 2 Investigate:** Log, assess severity, escalate and identify the root cause.
- **3 Respond; 4 Report:** Contain harm, correct and verify; evaluate notification duties.
- **5 Review; 6 Document:** Learn, assign follow-up actions and retain evidence in the incident register.

Actions may overlap and chronology depends on urgency: containment may need to start immediately. Record ID, affected system, category, impact, owner, time, immediate actions, root cause, corrective actions, reporting, status, closure and lessons. Check repeat incidents and overdue actions. Closure should require effective remediation, not simply restored service.

## Independent audit answers a different question

*Monitoring asks whether there is a problem; audit asks whether controls work*

- **Owner and technical team:** Operate the controls, monitor outcomes and provide evidence.
- **Risk and GRC:** Coordinate oversight and track remediation.
- **Internal audit:** Independently evaluate design, implementation and operation.
- **External assessor:** Provides independent evaluation when required, including management-system certification.

Independence is crucial: the AI GRC officer can coordinate and supply documents but should not audit governance controls for which they are responsible. Audit examines governance, data quality, fairness, privacy, transparency, security, model performance, human oversight, incidents and improvement. Audit evidence must show actual practice. Internal audit and certification audit have different objectives and scopes.

## How an audit tests a fairness control

*Follow evidence rather than accepting a policy statement*

- **Understand:** Read the requirement, control design, owner and testing criteria.
- **Obtain and test:** Sample records and reproduce or inspect validation results.
- **Report:** Record exceptions, assess risk and agree corrective action and ownership.
- **Follow up:** Verify remediation and test effectiveness again.

For example, a written rule mandates human review of questionable loan recommendations. Audit samples a defined set of actual decisions, tests whether reviews took place and were meaningful, documents exceptions, then checks remediation. Use appropriately authorized and protected data. Audit is not a guarantee of perfect AI.

## Governance continues through retirement

*Close the system responsibly and feed lessons into the next use case*

- **Retire:** Disable the model and its integrations, revoke access and handle data retention.
- **Preserve:** Retain appropriate decision records, incident evidence and audit history.
- **Improve:** Update policies, risk criteria and controls using operational lessons.

This links back to Module 7: governance is direction, control and accountability. The four-part mental model (what, who, how, proof) is applied across every stage of AI use. A management system brings the records, responsibilities and feedback together.

## Practical activity
LoanAssist shows a persistent disparity in rejection rates after a data update. Decide immediate actions and severity criteria; write an incident record with root cause hypothesis, containment, reporting check and corrective action; describe how the system owner verifies the fix and how an independent auditor would test the fairness control. Explain whether reassessment and reapproval are needed.

## Review and discussion
- What problem does this module solve within the overall governance system?
- Explain two distinctions that would prevent ambiguity in practice.
- Apply a concept to LoanAssist, and identify the responsible owner or evidence where relevant.

## References and further reading

- Doshi (2026), chapters 14–17.
- NIST AI RMF 1.0: https://doi.org/10.6028/NIST.AI.100-1
- ISO/IEC 42001: https://www.iso.org/standard/42001

The fictional bank and examples are teaching illustrations, not actual organizations or legal advice. Check applicable law and current issuer requirements before acting.
