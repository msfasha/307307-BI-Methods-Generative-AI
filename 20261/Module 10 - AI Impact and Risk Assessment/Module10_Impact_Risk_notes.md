# Module 10 — AI Impact and Risk Assessment

**307307 · University of Petra · BI Methods for Generative AI**

The bank found an unverified update. Its lending agent may understate weekly income. Decide whose interests are affected, how to prioritize the risk and what evidence could justify continued use.

*Fictional Jordanian bank. All figures, decision rules and assignments are classroom examples.*

## 1. Who experiences the impact?

### Who benefits and who might lose out?

An AI impact assessment (AIIA) examines how using a system changes outcomes for individuals, groups and society. Compare against the previous process. Faster processing can benefit many applicants while income errors concentrate among a smaller group.

- **Applicants** — Routine cases may move faster. Workers with variable pay may face delays or unjustified rejection.
- **Officers** — Recommendations save time but may make staff less likely to challenge a score.
- **Bank** — Faster service competes with the cost of complaints and corrective reviews.

**A better average can conceal a worse outcome for one group.**

### What should an impact assessment contain?

Describe the purpose and alternatives, identify affected people, consult them, examine consequences, select safeguards, document the decision and revisit it after change. Consider privacy, fairness, safety, autonomy and wider effects where relevant.

- **Scope** — Compare assisted lending with manual review over the same period.
- **Consultation** — Ask applicants whether they can correct errors and officers whether they can override advice.
- **Action** — Provide a correction route and measure how long reassessment takes.

**Record who was missing from the consultation and how that limits the conclusion.**

## 2. What could go wrong?

### Trace one error to its consequences

A useful risk statement links a cause, an uncertain event and a consequence. Document the point at which intervention is possible. A malformed input is a data risk. An unjustified denial is a possible consequence for the applicant.

- **Cause** — A payroll feed omits the pay period.
- **Event** — The agent treats one weekly payment as a full month of income.
- **Consequence** — An officer may accept a rejection recommendation and deny an eligible applicant.

**Test each link before attributing an adverse decision to the agent.**

### Which rate answers the question?

In 100 reviewed applications, ten records have incorrect income. Officers catch eight before a decision. The remaining two reach the decision stage. An independent reassessment is needed to determine whether either outcome changed.

- **Input error rate** — 10 of 100 records contain errors, or 10%.
- **Detection among errors** — Officers catch 8 of the 10 errors, or 80%.
- **Uncorrected exposure** — 2 of 100 applications reach a decision with an error, or 2%.

**A 2% exposure rate cannot tell us how many applicants were wrongly denied.**

## 3. How should the bank prioritize risk?

### How does a risk score work?

Identify a scenario, analyze it, compare it with decision criteria and choose a treatment. For this exercise rate likelihood from 1 (rare) to 5 (frequent) and severity from 1 (minor) to 5 (severe). The middle value 3 means possible or moderate. These are ordered judgments.

- **Likelihood** — Repeated omissions across payroll feeds support a rating of 4, meaning likely.
- **Severity** — A denial that disrupts access to essential funds could merit 5.
- **Priority** — 4 × 5 = 20. In this exercise scores of 12 or more require escalation.

**Escalate scores of 12 or more and all severity-5 cases. Scores rank risks, not probabilities.**

### Can a low score still need attention?

The bank also escalates any severity of 5. This separate rule protects against rare, severe events. Explain the rating evidence and uncertainty rather than relying on arithmetic alone.

- **Case A** — A rare but severe disclosure scores 1 × 5 = 5. Escalate under the severity rule.
- **Case B** — A frequent minor formatting issue scores 5 × 1 = 5. Routine correction may suffice.
- **Sensitivity** — If estimates are weak, repeat the decision with plausible alternative ratings.

**An equal score can mask very different consequences.**

## 4. What risk remains after treatment?

### Which response fits the exposure?

Inherent risk describes exposure before controls. Residual risk remains after controls. A forecast of residual risk must be distinguished from a verified result. The authorized owner decides whether to accept what remains.

- **Avoid** — Suspend automatic scoring for records with missing units.
- **Reduce** — Validate payroll fields and route ambiguous cases to an officer.
- **Share or accept** — Contract for vendor remediation or formally accept a justified remaining exposure.

**Sharing costs with the vendor leaves the applicant’s problem unresolved.**

### What belongs in the risk register?

A register lets managers track a decision over time. Link each row to its impact assessment, tests and review date. If the only evidence is a vendor promise, keep the new rating provisional.

- **Risk and owner** — R-01 covers understated income. The lending director owns the response.
- **Action and evidence** — The data lead blocks missing units. Risk staff independently test every supported pay schedule.
- **Remaining risk** — A proposed 2 × 5 = 10 still requires escalation because severity remains 5.

**Reassess after a supplier change or a new pattern of complaints.**

## Workshop and review

The agent misread 12 of 150 files. Officers caught 9 before a decision. The bank rates likelihood 3 and severity 4. Escalate scores of 12 or more or severity 5. The vendor predicts likelihood 2 after a fix.

Complete the fillable activity in teams. Then answer these questions individually.

1. How does an impact assessment differ from a risk assessment?
2. Why is a bad input different from a harmful outcome?
3. Why can equal scores require different actions?
4. When can a proposed lower rating be trusted?

## Reading

Doshi, AI Governance in Practice, ch. 9 pp. 117–123 and ch. 10 pp. 125–135

Hemang Doshi, *AI Governance in Practice* (Packt, 2026). [NIST AI Risk Management Framework](https://doi.org/10.6028/NIST.AI.100-1).
