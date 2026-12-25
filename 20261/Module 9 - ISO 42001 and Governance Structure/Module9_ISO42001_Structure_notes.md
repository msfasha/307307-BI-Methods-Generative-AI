# Module 9 — ISO/IEC 42001 and Governance Structure

**307307 · University of Petra · BI Methods for Generative AI**

The vendor fixed the weekly-pay error from Module 8. How can the bank keep the next update from bringing it back? Build a management system for the lending agent and identify who can authorize its use.

*Fictional Jordanian bank. All figures, decision rules and assignments are classroom examples.*

## 1. What does the bank manage?

### What does an AI management system cover?

An artificial intelligence management system (AIMS) connects policies, responsibilities and processes so an organization can set objectives and improve how it uses AI. The bank defines a boundary before it claims coverage.

- **In scope** — The lending agent reads income data and recommends approval, referral or rejection.
- **Human decision** — A credit officer checks the source record and makes the lending decision.
- **External dependency** — The vendor supplies updates. The bank controls which version enters service.

**The bank must manage the handoff between the vendor and its own staff.**

### How do the clauses fit together?

Clauses 1–3 introduce scope, references and terms. Clauses 4–10 contain the management system requirements. Read them as a cycle that repeats whenever the process changes.

- **4–6   Plan** — Context, leadership and planning set the scope, objectives and treatment of risks.
- **7–8   Put it to work** — Support and operations provide competent staff, controlled documents and working processes.
- **9   Evaluate** — Review measures, conduct internal audits and bring findings to management.
- **10   Improve** — Correct failures, address their causes and check whether the changes worked.

**An approved policy starts the cycle. Evidence shows whether the bank followed it.**

## 2. Who can approve a change?

### Who owns the release decision?

A central governance, risk and compliance team can set common rules while lending managers apply them. A RACI matrix assigns people to individual tasks. In this exercise give each task one accountable decision maker.

- **Responsible** — The release analyst assembles the test results and prepares the recommendation.
- **Accountable** — The lending director signs or declines the release under delegated authority.
- **Consulted and informed** — Risk staff advise before approval. Branch supervisors receive the decision afterward.

**RACI describes roles for a specific task. The same person can play another role on a different task.**

### What belongs in the release record?

A blank checklist standardizes work. A completed one records what happened. A reviewer still needs to verify its claims against source data. Keep the version and date so evidence can be tied to the correct release.

- **Policy** — Only approved versions may influence lending.
- **Procedure** — Compare pay units, test missing values and route exceptions to an officer.
- **Guideline and template** — Recommend typical test cases and provide a reusable sign-off form.
- **Completed record** — Log the version, test results, unresolved issues, person approving and date.

**A missing signature and a failed test require different follow-up.**

## 3. Which controls belong here?

### How does the bank select controls?

A control is a measure that changes risk. Compare necessary measures with Annex A to catch omissions. The Statement of Applicability (SoA) records necessary controls and reasons for including them or excluding reference controls. Additional controls can address local risks.

- **Exposure** — A vendor update could interpret weekly income as monthly income.
- **Control** — Require a pay-frequency test before each version can enter service.
- **Evidence** — Link the approved test suite to the release record and the person responsible.

**The bank chooses controls for its actual exposure and documents its reasoning.**

### What does a useful SoA entry say?

This simplified entry illustrates the logic of a control decision. A full SoA addresses all relevant controls. The bank must examine each exclusion individually and revisit it when scope changes.

- **Decision** — Include supplier change oversight because the lender depends on vendor updates.
- **Implementation** — Procurement requests change notices. The release analyst checks each notice against the installed version.
- **Verification** — Compare the release inventory with notices and signed test reports.

**An outsourced task still needs an owner inside the bank.**

## 4. How can the bank verify performance?

### Can a dashboard hide missing approvals?

The dashboard counts only releases with records. The deployment inventory also lists versions installed outside the normal process. Reconcile the two sources before reporting performance.

- **Dashboard** — All 18 submitted release forms have approvals. The dashboard displays 100%.
- **Inventory** — The bank deployed 20 versions. Two have no matching form.
- **Verified coverage** — 18 of 20 releases have documented approval. Coverage is 90%.

**Investigate the two unmatched releases before assuming what happened.**

### What would a certification auditor check?

First compare current processes with the requirements. Close gaps, run the controls, perform internal audit and management review, and address findings. An external certification body evaluates readiness and then implementation. Ongoing surveillance follows certification.

- **Readiness** — Does the stated scope include the lending process and supplier interfaces?
- **Implementation** — Can staff trace an installed version to its approval, test and follow-up?
- **Reuse** — Existing ISO/IEC 27001 access reviews can help. Add checks for AI impacts and lending outcomes.

**Certification concerns the management system within its stated scope.**

## Workshop and review

The bank installed 25 updates. Its register has 23 matching signed approvals. A supplier claims its own tests cover everything. The lending director can authorize releases and the analyst runs tests.

Complete the fillable activity in teams. Then answer these questions individually.

1. Why does a model test leave a governance question open?
2. Why separate the technical test from authorization?
3. Can a supplier agreement replace the bank’s controls?
4. What does certification leave uncertain?

## Reading

Doshi, AI Governance in Practice, ch. 5 pp. 63–74, ch. 12 pp. 147–155 and ch. 13 pp. 157–173

Hemang Doshi, *AI Governance in Practice* (Packt, 2026). [ISO/IEC 42001 overview](https://www.iso.org/standard/42001).
