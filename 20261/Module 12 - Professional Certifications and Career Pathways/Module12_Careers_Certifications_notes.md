# Module 12 — Professional Certifications and Career Pathways
**Course:** 307307 BI Methods for Generative AI · University of Petra · Semester 20261

> Which BI, data and AI career path fits a student's interests?

## Learning map
This module belongs to our continuous fictional Jordanian bank lending-agent case. The course uses four categories: principles (what), organizational structure (who), processes and controls (how), and assurance (proof).

## Learning objectives
- Compare BI, data engineering, AI governance and risk/audit career paths.
- Distinguish organizational certification, professional credentials and training certificates.
- Research suitable credential eligibility, costs, renewal and a practical portfolio plan.

## 1. Career opportunities

### A BI degree opens more than one career path

*Different roles deliver different kinds of value*

- **BI and analytics:** Turn data into decisions: SQL, dashboards, statistics and semantic models.
- **Data and AI engineering:** Build reliable pipelines, models, agents and applications.
- **Data and AI governance:** Define policy, ownership, controls and responsible use.
- **Risk, compliance and audit:** Assess potential failures, obligations and independent evidence.

Career roles overlap, especially in banks, consulting firms, IT companies and public organizations. Students can specialize or combine capabilities. Certifications are signals of knowledge, not substitutes for a degree, practical projects or experience. This module is career guidance, not an additional memorization topic.

## 2. Credentials and learning pathways

### Understand what a credential actually means

*Three distinct forms of certification and evidence*

- **Organizational certification:** Independent assessment of an organization's management system, e.g. ISO/IEC 42001.
- **Individual professional certification:** A credential testing an individual's knowledge or skills, sometimes requiring experience.
- **Training certificate:** Evidence of course completion or attendance; check whether an independent exam is required.

ISO develops standards; it does not itself issue certification. Independent certification bodies assess management systems. Individual credentials related to ISO standards are issued through schemes offered by providers such as PECB. Verify accreditation, recognition, examination and experience requirements before paying.

### Governance pathway: begin with foundations

*Choose credentials that build on Modules 7–11*

- **ISO/IEC 42001 Foundation (PECB):** Introductory AI management-system knowledge; check current entry and credential requirements.
- **AIGP (IAPP):** Artificial Intelligence Governance Professional; responsible AI, law and lifecycle governance.
- **ISO/IEC 42001 Implementer / Auditor:** Provider-specific credentials for building or assessing an AIMS; full lead credentials require experience.

Some issuer schemes distinguish provisional implementer or auditor credentials from full lead designations. Verify the current experience, project/audit, application and exam requirements with the issuer. IAPP's AIGP aligns particularly well with this course. Check current exam content, fees, maintenance and eligibility on official issuer pages.

### BI and analytics pathway

*Develop practical skills, then select credentials that match target jobs*

- **PL-300 (Microsoft):** Power BI Data Analyst Associate: prepare, model, visualize, analyze and secure data.
- **DP-600 (Microsoft):** Fabric Analytics Engineer Associate: enterprise analytics, semantic models and analytical assets.
- **Databricks Data Analyst Associate:** SQL, dashboards and analytics on the Databricks platform.

PL-300 is a useful early target after practical Power BI work. DP-600 and Databricks Analytics require hands-on preparation; certifications are not mandatory prerequisites for one another. Microsoft learning paths and practice materials are available from official Microsoft Learn. Build a portfolio dashboard that explains business questions, data quality and decisions.

### Data management and engineering pathway

*Connect the Big Data course to professional practice*

- **CDMP Associate (DAMA International):** Foundation in data management: data governance, quality, architecture, warehousing and integration.
- **CDMP Practitioner or Master:** More advanced achievement with additional examinations and experience requirements as applicable.
- **Databricks Data Engineer Associate:** Entry-level platform-specific data engineering tasks.
- **Databricks Generative AI Engineer Associate:** Develop and evaluate generative AI solutions in the platform ecosystem.

CDMP is vendor-neutral while Databricks is platform-specific. Consider actual job descriptions and learn transferable skills (SQL, data modeling, data quality, version control, distributed processing and security). Certification-specific requirements change; visit official providers before deciding.

### Risk and audit pathway

*These credentials usually become relevant with professional experience*

- **CISA (ISACA):** Information systems audit and assurance.
- **CRISC (ISACA):** IT risk and information systems control.
- **AAIA (ISACA):** Advanced in AI Audit; requires an eligible existing professional designation.
- **AAIR (ISACA):** Advanced in AI Risk; intended for experienced risk professionals with qualifying credentials.

Do not present advanced credentials as immediately obtainable by every graduating student. ISACA also offers an Artificial Intelligence Fundamentals Certificate for foundational learning. Check exactly which designations and work requirements apply to each credential. A student may prepare for a professional exam before meeting all credential requirements.

### Agent engineering and evaluation

The first half of the course taught tools, RAG, planning and multi-agent teams. A student interested in engineering can build a fictional loan assistant with tool stubs, synthetic applications, a permission boundary, source-linked answers and an officer approval step. A student interested in governance can use the same system to demonstrate an inventory, approval decision, risk register and independent testing plan. A BI analyst can use the execution records to report grounded-answer rate, missing data, tool failures and review coverage.

| Role | Core competencies | Suggested work sample |
|---|---|---|
| Business analyst / BI analyst | SQL, statistics, data models, dashboards, stakeholder communication | Risk and oversight dashboard with consistent denominators |
| Data engineer | Ingestion, validation, pipelines, orchestration, lineage, access | Test payroll input units, missing fields and duplicate event retries |
| AI or agent engineer | Python, APIs, RAG, tool calling, evaluation, versioning | Agent that produces verifiable recommendations but cannot execute loan decisions |
| Data / AI governance analyst | Policy, ownership, metadata, risk and controls | AI inventory, SoA example, approval evidence |
| Model risk / compliance analyst | Validation, scenario analysis, assessment, regulatory mapping | Compare risk exposure and draft a control assessment |
| Audit / assurance analyst | Evidence, sampling, control testing, independence | Test hold-before-scoring and document sample limitations |

Job titles differ across employers. Read actual vacancies for required tools, deliverables and decision responsibilities. Experience-oriented credentials may be appropriate later. The foundational stages of learning can begin immediately.

### Pick a pathway based on the job

*Compare fit before investing money*

- **Desired role:** Read actual job requirements and identify the skill gaps.
- **Credential:** Compare provider, exam objectives, eligibility, total costs and renewal.
- **Practical evidence:** Build a portfolio project and explain the decisions made.
- **Learning plan:** Set realistic milestones, practice and evaluate progress.

Example: a BI graduate interested in AI governance may learn SQL and dashboards, take an AIMS foundation course, practice with an AI inventory and risk register and later consider AIGP. A student interested in data engineering may build a pipeline and choose a platform-oriented exam. Certifications do not guarantee employment.

## 3. Bank portfolio

### A portfolio project connects the whole course

*Demonstrate both analytics and governance skills*

- **Build:** Create a dashboard using fictional credit application data.
- **Govern:** Write a use-case charter, assign an owner and create risk and impact records.
- **Verify:** Define a fairness metric, monitor outcomes and simulate an incident.
- **Explain:** Present limitations, controls, evidence and lessons to a reviewer.

Do not use actual personal or confidential bank data without authorization. Use synthetic data, documented assumptions and a clear purpose. A combined project can demonstrate technical work, stakeholder communication, governance reasoning and professional judgment.

### Reproducible BI portfolio case

Module 11 gives 28 scoring events with four retries, 24 distinct flagged applications and three confirmed hold breaches. Assume each event has an application ID, timestamp, source, pay period, agent/configuration version, hold time and scoring time. Define one row per logged event; identify duplicates by application ID and event type as appropriate. The metric for this exercise is distinct flagged applications with a confirmed breach divided by distinct flagged applications: 3/24 = 12.5%. It is not a rate for all bank applications. A reviewer should be able to reproduce the result from source data.

An SQL query for a synthetic one-row-per-event table can start as follows:

```sql
SELECT
  COUNT(DISTINCT application_id) AS flagged_applications,
  COUNT(DISTINCT CASE WHEN breach_confirmed = 1
                      THEN application_id END) AS breached_applications
FROM flagged_events;
```

Show both counts and calculate the ratio separately or with a decimal cast and null-safe denominator. Test duplicate event handling, filters and missing values. A dashboard highlights the metric, denominator, time window, agent version and limitations. Include a small data dictionary, transformation script or notebook, test cases, screenshots and a README explaining how to reproduce it.

For an engineering portfolio, show unit normalization and rejection of ambiguous values, tests for retries and invalid tool calls, and a manual review route. For governance, map the underlying risk to a policy, control, responsible owner and evidence. For audit, independently sample records and compare timestamps against the criterion, explicitly stating scope and limitations.

## 4. Personal development plan

### A staged learning plan

1. Before graduation: solid SQL, Excel or Power BI, statistics, data modeling, Python basics, API literacy, responsible AI and a small applied project.
2. First month: choose a target role, compare two job descriptions and make a small synthetic agent or analytics project.
3. Next two months: improve data quality, evaluation and reproducibility, request peer review, and prepare a credential aligned with the target role if it makes sense.
4. Later: gain practical experience and consider advanced professional designations when eligible.

Check the current official provider catalogue, exam outline, total costs, renewal rules and experience requirements before enrolling. Credentials and admission rules change. An exam pass, training certificate and professional designation are distinct claims.

### Practical activity
Calculate the updated sample rate from 42 events, six retries and four breached distinct applications. Identify the denominator and one limitation. Then prepare a one-page career development plan. Choose a role, two suitable credentials, official links, current eligibility, estimated exam and renewal costs from the issuer, existing skills, remaining gaps, a portfolio project, and a realistic preparation schedule. Distinguish what you can do before graduation and what requires experience.

## Review and discussion
- What problem does this module solve within the overall governance system?
- Explain two distinctions that would prevent ambiguity in practice.
- Apply a concept to the lending agent, and identify the responsible owner or evidence where relevant.

## References and further reading

- IAPP AIGP: https://iapp.org/certify/aigp
- PECB ISO/IEC 42001: https://pecb.com/en/education-and-certification-for-individuals/iso-iec-42001
- Microsoft PL-300: https://learn.microsoft.com/en-us/credentials/certifications/exams/pl-300/
- Microsoft DP-600: https://learn.microsoft.com/en-us/credentials/certifications/exams/dp-600/
- DAMA CDMP: https://dama.org/certification/
- Databricks certification catalog: https://www.databricks.com/learn/training/certification
- ISACA CISA: https://www.isaca.org/credentialing/cisa
- ISACA CRISC: https://www.isaca.org/credentialing/crisc
- ISACA AAIA: https://www.isaca.org/credentialing/aaia
- ISACA AAIR: https://www.isaca.org/credentialing/aair
- ISACA AI Fundamentals: https://www.isaca.org/credentialing/artificial-intelligence-fundamentals-certificate
- ISO on certification: https://www.iso.org/certification.html

The fictional bank and examples are teaching illustrations, not actual organizations or legal advice. Check applicable law and current issuer requirements before acting.
