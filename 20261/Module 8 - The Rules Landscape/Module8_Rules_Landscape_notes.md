# Module 8 — AI governance laws, regulations and frameworks

**University of Petra · 307307 BI Methods for Generative AI · 20261**

Use the five instruments to explain a banking decision. Be ready to distinguish binding rules from voluntary guidance, explain how a system’s purpose affects its risk, and propose evidence that a control works. The examples assume a fictional bank operating in the EU.

## The five questions

| Instrument | Question | What the bank might produce |
|---|---|---|
| OECD | What would fair treatment mean? | A commitment to investigate unequal outcomes |
| EU AI Act | What does this use require? | A documented classification and oversight plan |
| GDPR | Why and how may we use personal information? | A record of purpose, legal basis and safeguards |
| ISO/IEC 42001 | Who runs and reviews the process? | Named owners and review records |
| NIST AI RMF | How will we find and reduce harm? | A risk assessment, test results and corrective actions |

## 1. The bank’s decision

A customer asks when a payment is due. Later, the same customer applies for a loan and receives an immediate refusal. Both interactions involve AI, but different people, data and decisions are involved. This lecture follows a fictional bank operating in the EU.

**Discussion.** Which outcome would you investigate first?

A refusal can restrict access to credit. A wrong date can also cause real harm. Ask what happened to the customer before assigning priority.

## 2. Why do banks need AI governance?

BankAssist is a customer service agent. LoanRank is a separate scoring system. A bank can use either one without the other. For the loan example, distinguish the model’s score from the bank’s rule about what to do with that score.

**Discussion.** Does a high score automatically approve a loan?

Only if the bank has designed that decision rule. A credit officer could also use the score as one input alongside verified documents.

## 3. What can go wrong at the bank?

Separate the error, the harm and the control. A stale fee schedule is a source problem. An incorrect answer is the error. A customer paying an avoidable charge is the harm. A source expiry check is one possible control.

**Discussion.** Could one event involve several risks?

Yes. A wrong answer can become an accountability problem if no team owns the correction. A log helps reconstruct the event, while a named owner directs the response.

## 4. Four kinds of guidance and rules

There are four categories here and five instruments because two are regulations. The OECD offers values. The EU AI Act addresses AI uses and responsibilities. GDPR addresses personal data. ISO/IEC 42001 gives a structure for managing AI. NIST offers a way to work through risks.

**Discussion.** Can a voluntary standard matter in a contract?

Yes. A bank can require a supplier to meet a standard. The commitment then follows from the contract. It does not make the standard a law for everyone.

## 5. What are the OECD AI Principles?

The Organisation for Economic Co-operation and Development brings governments together to develop policy guidance. A principle gives a direction for judgment. The organization still has to decide how to carry it out and how to check whether it worked.

**Discussion.** How would a bank show that it takes fairness seriously?

It could compare outcomes among similarly situated applicants, examine disputed refusals and document changes after finding an avoidable disparity.

## 6. Who uses the OECD guidance?

The recommendation has two audiences. The five values guide people who design, supply and use AI. The policy recommendations address governments and the conditions needed for responsible development. They are useful background for this course.

**Discussion.** Who should train the bank’s credit reviewers?

The bank is responsible for preparing its own staff. A government can support that effort through wider education and workforce programs.

## 7. Five OECD principles in banking

Inclusive growth asks who benefits and who could be excluded. Fairness asks whether differences are justified. Transparency and explainability help people understand the process and the result. Robustness asks whether the system works under difficult conditions. Accountability identifies who must act.

**Discussion.** How do transparency and explainability differ?

“We used a credit model” discloses the use of AI. “The bank counted a closed debt as outstanding” gives a reason the customer can check and challenge.

## 8. How governments support trustworthy AI

Use this slide as background. The main distinction is between a public policy and a bank control. Funding research on bias testing helps many organizations. Running that test on LoanRank is an action for the bank or its provider.

**Discussion.** Which action is within a credit manager’s authority?

The manager can train staff, arrange reviews and escalate risks. National research funding is a public policy decision.

## 9. When does the EU AI Act apply?

The Act has a defined scope. Supplying an AI system to the EU market, using it as an EU deployer or having its output used in the EU can bring an organization within scope. A bank operating only in Jordan would need a separate scope analysis.

**Discussion.** Does a vendor escape all duties by locating its headquarters abroad?

No. A vendor marketing LoanRank in the EU can be covered. Establish what the vendor supplies, where the system operates and how the output is used.

## 10. What does the EU AI Act cover?

These are questions for an initial review. Always start with the use and the people affected. A system’s marketing name can hide important features. Ask whether a recommendation actually determines which applications a human sees.

**Discussion.** Could several duties apply at once?

Yes. A bank could have a customer disclosure duty, credit assessment obligations and personal data responsibilities in the same workflow.

## 11. How the intended use changes the risk

The examples assume EU scope. Workplace emotion inference for productivity is prohibited. Medical or safety uses have a narrow exception. Individual creditworthiness assessment is a listed high-risk purpose. BankAssist should identify itself when its AI nature is unclear. Ordinary spam filtering generally attracts few AI-specific duties.

**Discussion.** What if BankAssist starts assessing creditworthiness?

The bank must reassess the lending function. The chatbot interface has stayed the same, but its output now affects access to credit. Disclosure alone would be insufficient.

## 12. Which AI practices cross the line?

For manipulation, identify the deception, how it undermines informed choice, the decision that changes and the significant harm that results or is reasonably likely. For social scoring, identify what behavior was tracked over time and why the adverse treatment is unrelated or disproportionate.

**Discussion.** Is an ordinary credit score a prohibited social score?

A score based on repayment history estimates creditworthiness. Compare that with denying a loan because of unrelated social behavior tracked over months. The information used and its connection to the decision matter.

## 13. Which decisions can make AI high risk?

These are potential high-risk uses when the legal criteria are met. A bank’s product FAQ and a personal credit assessment have very different consequences. A tool used only to detect financial fraud is excluded from the specific creditworthiness listing. It may still face other obligations.

**Discussion.** Does review by a person automatically remove high-risk status?

No. Ask whether the system evaluates creditworthiness and materially influences the decision. Human oversight is itself an important safeguard.

## 14. What must a high-risk AI provider put in place?

Assume the vendor supplies LoanRank under its own name. Group the requirements around anticipating harm, building safeguards and keeping evidence. The technical file describes design and validation. Operational logs help reconstruct individual events. Other provider duties include conformity assessment and monitoring after release.

**Discussion.** What evidence helps investigate a sudden increase in refusals?

Request model versions, test reports and dated scores. Check whether the increase coincides with a release, a change in input quality or a new lending rule.

## 15. The customer interface and the underlying model

BankAssist is the application a customer sees. Its underlying language model could also support translation or summarization. A clear greeting can satisfy the need to identify an AI interaction when that would otherwise be unclear. A transfer to staff is an additional service safeguard in this example.

**Discussion.** Does a greeting explain why a loan was refused?

No. It identifies the interface. Understanding a refusal requires information about the lending decision and the reasons behind it.

## 16. Who is responsible for LoanRank?

The provider puts the system on the market or into service under its name. The deployer uses it under its authority. Importers and distributors have supply-chain checks. The bank should follow instructions, assign competent oversight, monitor performance and respond to problems. Roles can change if a bank substantially modifies a system.

**Discussion.** If the vendor made the error, what should the bank do?

Protect affected customers, preserve evidence, investigate with the vendor and correct decisions where necessary. Contractual remedies do not remove the bank’s own duties.

## 17. What does GDPR protect?

Personal data relates to an identified or identifiable person. Input records, chat transcripts and a score linked to an applicant can all qualify. Even a low-risk FAQ service can raise privacy concerns if the bank stores identifiable chats.

**Discussion.** Does the bank need consent for every use of data?

Consent is one possible lawful basis. The appropriate basis depends on the purpose and circumstances. The bank must identify and document the applicable basis.

## 18. How should a bank handle personal data?

Imagine a closed loan still appears as unpaid. Accuracy and correction matter because a stale record can change a decision. The bank should also set retention periods, control access and carry out a data protection impact assessment when processing is likely to pose high risk to people.

**Discussion.** Why keep an access record?

A record helps the bank investigate who viewed or changed a file. Access to the record itself also needs a purpose, protection and a retention limit.

## 19. Can a bank automatically refuse a loan?

First ask whether the decision is solely automated and significant. If so, the bank must establish a permitted exception before relying on it. A general lawful basis for processing data is a separate issue. Where required, the customer must be able to obtain human intervention, give their view and contest the decision.

**Discussion.** Would a reviewer who always clicks “confirm” provide meaningful oversight?

A meaningful reviewer needs relevant evidence, time, competence and authority to change the outcome. Here the reviewer could verify repayment, correct the record and reconsider the application.

## 20. What does ISO/IEC 42001 help a bank manage?

The standard provides requirements for managing AI within a defined organizational scope. Certification is generally voluntary. A contract may require it. Check the scope of the certificate before drawing conclusions about a particular service.

**Discussion.** Does certification guarantee a correct score for every applicant?

No. The management system can be audited while individual decisions still need testing, monitoring and correction.

## 21. How the bank improves its AI management system

Plan, Do, Check and Act provide a way to teach continuous improvement. The bank plans a review procedure, runs it, checks whether reviewers identify incorrect debt records and fixes the data source. The cycle repeats after the change.

**Discussion.** What is the difference between checking and acting?

Counting repeated debt errors is checking. Changing the data feed and verifying that the errors stop is corrective action.

## 22. What would the bank show an auditor?

A control is an action that helps meet an objective or reduce risk. A policy sets expectations. Evidence shows whether the control actually ran. Use these as examples of control areas and leave the detailed selection process for Module 9.

**Discussion.** Which is stronger evidence of monitoring, a policy or a dated report?

The policy establishes what should happen. A dated report with investigated exceptions shows that someone performed the check. Both are useful.

## 23. What is the NIST AI Risk Management Framework?

A gap in refusal rates deserves investigation. It does not, by itself, tell us whether the model is wrong or which factor caused the difference. Examine the data, the model and the bank’s decision rules separately.

**Discussion.** Where could the problem arise before the model runs?

An income form may expect a fixed monthly salary and treat an irregular but documented income as missing. The data pipeline can create the problem.

## 24. What makes AI trustworthy, and how do we check?

The trustworthy AI characteristics describe qualities. The four functions organize work. A quality such as reliability needs an observable test. For instance, reviewers could compare model results with independently checked files across income types.

**Discussion.** Is “our AI is fair” enough to assess a bank?

Ask which groups were compared, what was measured, what benchmark was used and what the team did when results differed.

## 25. How could the bank test trustworthiness?

Use these questions as a reference. Accuracy alone can hide uneven error rates. A reliable model can still cause harm if the bank has no way to pause a faulty process. Privacy and transparency can also create trade-offs when teams share information.

**Discussion.** How can the bank explain a decision without exposing other customers?

Explain the individual’s relevant factors, use group-level statistics for comparisons and restrict access to identifiable records.

## 26. How the four NIST functions work together

Govern sets responsibility and decision authority throughout. Map follows the applicant’s journey and locates potential harm. Measure compares outcomes with an independent reference. Manage reduces exposure and tests the remedy. These activities can repeat in any order as evidence develops.

**Discussion.** If the error rate falls after a fix, is the work complete?

Check performance on fresh applications and across affected groups. Assign someone to investigate if the problem returns.

## 27. How the five instruments work together

Use one event to connect the instruments. An incorrect refusal raises a fairness concern under OECD principles. The EU AI Act directs attention to the system’s purpose and responsibilities. GDPR directs attention to the record and decision. ISO identifies the management process. NIST organizes investigation and response.

**Discussion.** Can the same evidence support more than one purpose?

Yes. A documented review can show that an assigned owner acted, provide material for monitoring and help investigate an individual complaint. Each obligation still needs to be checked separately.

## 28. Case study — Who is being refused in error?

In this fictional sample, the share of reviewed refusals found to be wrong was 12% versus 4%, a gap of 8 percentage points. The denominator is reviewed refusals. These figures cannot tell us the overall rejection rate among all applicants or establish the cause of the gap.

**Discussion.** Should the bank conclude that LoanRank discriminated?

The gap warrants investigation. Check sample selection, how reviewers judged errors and how income was recorded. Route disputed cases to trained staff, correct verified errors and repeat the comparison on a fresh sample. The Head of Lending should document the decision with risk and compliance teams.

## 29. What should you remember?

Return to BankAssist and LoanRank. A wrong due date requires accurate sources and a correction process. An unfair loan refusal adds questions about credit assessment, data quality and meaningful review. The bank needs owners and evidence for both services.

**Discussion.** What would you request before the bank expands LoanRank?

A defensible answer identifies a specific risk, an owner, test results and a decision about unresolved concerns. Students should be able to explain why each item matters.

## Official references

- [OECD AI Principles](https://www.oecd.org/en/topics/sub-issues/ai-principles.html)

- [EU AI Act](https://eur-lex.europa.eu/eli/reg/2024/1689/oj)

- [General Data Protection Regulation (GDPR)](https://eur-lex.europa.eu/eli/reg/2016/679/oj)

- [ISO/IEC 42001](https://www.iso.org/standard/42001)

- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)
