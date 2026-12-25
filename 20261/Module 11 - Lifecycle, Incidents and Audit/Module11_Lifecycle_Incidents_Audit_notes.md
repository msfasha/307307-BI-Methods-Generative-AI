# Module 11 — AI Lifecycle, Incidents and Audit

**307307 · University of Petra · BI Methods for Generative AI**

The lending agent passed its initial tests. After a supplier update, officers report unexpected recommendations. Decide when to intervene, which files need review and what an independent auditor can conclude.

*Fictional Jordanian bank. All figures, decision rules and assignments are classroom examples.*

## 1. Where should checks occur?

### What must happen before release?

A lifecycle is the span from proposing an AI use to withdrawing it. Define decisions and evidence at each stage. The lender can review supplier evidence and perform its own acceptance tests even when it does not train the model.

- **Purpose** — Limit the agent to recommendations. Write down who can override them.
- **Data and design** — Define acceptable pay periods and what happens when a unit is missing.
- **Validation** — Test equivalent weekly and monthly earnings, missing units and unusual schedules.

**A test should state the expected result before the team sees the actual output.**

### What changes once the agent goes live?

A release connects the model to real data, permissions and staff. Protect data confidentiality, the integrity of versions and the availability of manual review. A supplier change can affect all three.

- **Deployment** — Allow authorized staff to install an approved version and record its identifier.
- **Monitoring** — Check errors by pay schedule and investigate abrupt shifts after changes.
- **Retirement** — Disable old endpoints, revoke unused access and preserve required evidence under retention rules.

**A retired version should no longer influence decisions.**

## 2. When does a signal become an incident?

### How strong is the warning signal?

The bank’s internal rule flags an input error rate above 5% for investigation. Use comparable windows. A rise could reflect a new payroll source, a different applicant mix or a defect. It does not by itself establish harm.

- **Before release** — 4 of 200 records had missing pay units. The rate was 2%.
- **After release** — 12 of 150 records have missing pay units. The rate is 8%.
- **Change** — The rise is 6 percentage points. The new rate is four times the earlier rate.

**The bank investigates rates above 5%. Protect applicants while checking the cause.**

### Which facts warrant escalation?

An alert is a signal. An incident is an event meeting the organization’s response criteria. The bank treats a confirmed failure of a required safeguard as an incident even if staff prevented harm. A near miss can therefore merit a formal response.

- **Observation** — The dashboard exceeds its threshold. Verify the source records and the calculation.
- **Confirmation** — A missing-unit record reached scoring even though policy requires a hold.
- **Escalation** — Open an incident, assign a lead and assess the affected population.

**Record confirmed facts separately from hypotheses about the cause.**

## 3. How should the bank respond?

### What comes first during an incident?

Containment limits further exposure. Preserve relevant records before routine processes overwrite them. Coordinate with privacy and compliance staff to determine what must be reported, to whom and when. Avoid copying customer details into unrestricted channels.

- **Contain** — Route uncertain cases to officers and pause the affected scoring path.
- **Preserve** — Secure timestamps, input units, version IDs, outputs and officer decisions.
- **Communicate** — Give the incident lead a factual update with uncertainties and the next review time.

**Run protection and evidence collection together whenever possible.**

### Which applications need another look?

Scope the incident using the first possible exposure and the last affected version. Reconcile processing logs with the application register, including retries. Separate the number of scoring events from the number of unique applicants or applications.

- **Population** — 30 scoring events include 6 extra retries. That leaves 24 distinct applications.
- **Triage** — Officers corrected 15 distinct applications before deciding. Prioritize the other 9.
- **Recovery** — Reassess those 9, check the earlier corrections and test the fix before restart.

**An application needing review is not automatically a confirmed wrong decision.**

## 4. What can an auditor verify?

### Can the bank demonstrate compliance?

Internal audit independently compares an explicit criterion with evidence. Choose a population that includes failures. Sampling only files with an override note would miss cases where staff omitted the note altogether.

- **Criterion** — Every file with an unknown pay period must be held before scoring.
- **Test** — Start from source files with missing units. Compare hold times with scoring timestamps.
- **Finding** — Two of 20 sampled files were scored first. Document both exceptions and the sample limits.

**A 10% sample exception rate does not establish the rate in the entire portfolio.**

### When is the incident ready to close?

The incident register should preserve the timeline, scope, response, decisions and lessons. Management owns remediation. An independent reviewer verifies corrective action without owning its implementation.

- **Cause** — The new feed supplied blanks where the old feed supplied a missing-value code.
- **Correction** — The data team treats both forms as unknown and adds regression tests.
- **Follow-up** — Risk staff check live records after restart. Audit retests the original exceptions and new files.

**A closed ticket should link to evidence of recovery and follow-up.**

## Workshop and review

Bank policy requires a hold before scoring when pay units are unknown. A release produced 28 flagged events including 4 extra retries. Logs confirm 3 distinct files were scored before a hold. Outcomes remain unknown.

Complete the fillable activity in teams. Then answer these questions individually.

1. Why test an unchanged model after a payroll change?
2. Does a jump in the rate identify the cause?
3. Why does rolling back leave work unfinished?
4. How does an operating test differ from a design review?

## Reading

Doshi, AI Governance in Practice, ch. 14 pp. 175–182, ch. 15 pp. 183–190, ch. 16 pp. 191–202 and ch. 17 pp. 203–210

Hemang Doshi, *AI Governance in Practice* (Packt, 2026). [NIST AI Risk Management Framework](https://doi.org/10.6028/NIST.AI.100-1).
