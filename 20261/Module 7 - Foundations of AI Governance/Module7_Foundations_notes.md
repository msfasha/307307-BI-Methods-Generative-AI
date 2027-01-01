# Module 7 — Foundations of AI Governance

**University of Petra · 307307 BI Methods for Generative AI · 20261**

**Governance is how an organization directs its work, controls decisions and holds people accountable.** The central question is who can make a decision, who checks it and who must respond if it causes harm. The purchasing, software and banking cases are fictional. The examples use local policies for illustration.

**Reading guide.** The three dimensions explain the purpose of governance. The twelve Responsible AI principles describe the qualities we want. The seven elements describe organizational arrangements that help achieve them. The lists follow Hemang Doshi, *AI Governance in Practice* (Packt, 2026), chapters 2 and 3. Other sources group ideas differently.

## 1. Why governance matters

Imagine that two managers each order laptops for the same team. Both acted in good faith. Neither saw the other order, and both had authority to spend. The duplicate purchase tells us something about the way the organization makes decisions. We can examine that arrangement before assigning individual blame.

**Think it through.** What would have helped before the second order went out?

A shared order record and a named approver could have exposed the duplicate. A rule requiring staff to be careful would give them no way to see the first purchase.

## 2. What should you be able to explain?

Governance appears in many settings. A purchase needs spending authority. A software release needs authority to change a live service. A credit model introduces a further question about the quality and fairness of predictions. Follow the decision in each example.

- **Recognize governance.** Locate the decision, the rule and the person who answers for the result.
- **Compare systems.** Explain what changes when software learns patterns from data.
- **Connect values to action.** Explain what Responsible AI principles guide and how governance elements support them.
- **Apply the ideas.** Propose a control for a risky decision and identify evidence that it worked.

**Think it through.** What does a signed approval prove?

It can show who authorized an action and when. It cannot by itself establish that the person checked the evidence or that the decision was sound.

## 3. What is governance?

Direction sets an objective and defines acceptable boundaries. Control provides a way to detect or prevent departures and to intervene. Accountability makes someone answerable and gives that person the authority to arrange a remedy. These dimensions reinforce one another. An owner without authority cannot put a decision right.

- **Direction.** Set objectives and limits. A company decides which purchases need approval.
- **Control.** Check whether decisions stay within those limits. Block orders that lack approval.
- **Accountability.** Name the person who must explain the result and arrange a correction.
- **How they fit together.** The spending rule, the approval check and the budget owner each serve a different purpose.

**Think it through.** What happens if the company has a rule but no way to enforce it?

Staff may interpret the rule differently or bypass it. A payment system that requires an approval record turns the rule into an enforceable check.

## 4. How does governance improve a decision?

Governance helps people make routine decisions quickly because authority is clear. It reserves extra attention for decisions with greater consequences. A duplicate order may reveal that the approval screen hides pending purchases. Showing pending orders could be more useful than adding another signature.

Suppose a department needs ten laptops.

- **Set the rule.** The budget owner sets a spending limit and approval route.
- **Check the order.** Purchasing verifies the budget, approval and existing orders.
- **Review the result.** The owner investigates a duplicate and changes the process.

**Think it through.** Would requiring the CEO to approve every purchase solve the problem?

That would add delay and could still miss duplicates. A proportionate control gives the right reviewer the information needed at the right time.

## 5. Who can spend company money?

An organization can delegate routine spending while reserving larger commitments for senior review. The person making a request should have a clear route to approval. Separating the requester from the approver helps prevent a single person from creating and authorizing a questionable payment.

Two employees each request ten laptops for the same team.

| Without governance | With governance |
|---|---|
| Both can order without a budget check. | A budget owner approves the request. |
| Neither can see the pending request. | Purchasing checks for open orders before releasing payment. |
| The company pays twice. No one owns the correction. | The owner cancels the duplicate and records the reason. |

**Think it through.** Which part of the example is accountability?

The budget owner must explain the duplicate and arrange its correction. The list of pending requests is a control that helps the owner fulfill that responsibility.

## 6. Who can change the bank’s transfer system?

The risk arises when the first transfer succeeds but the confirmation is lost. A customer tries again. The bank can test this exact sequence before deployment. A release owner decides whether the test evidence is sufficient and maintains a recovery plan. Restoring old code stops new failures but does not reverse completed payments.

A developer changes how the bank handles a repeated transfer request.

| Without governance | With governance |
|---|---|
| The developer deploys directly to production. | A second developer reviews the change. |
| Nobody tests what happens when a connection drops. | A test verifies that a retry sends the transfer only once. |
| A retry sends money twice. Staff cannot identify the release. | The release owner can trace the change and restore the prior version. |

**Think it through.** What still needs to happen after rollback?

Operations must identify affected transactions, reconcile them and arrange customer remedies. The release owner should check that the failure is covered by future tests.

## 7. Who can challenge a loan score?

Here a data preparation rule can distort the input before the model produces a score. Someone who invoices several clients may have no salary entry but substantial income. Locate the failure before choosing a remedy. Retraining the model will not repair an input rule that still replaces missing values with zero.

LoanRank uses income records to assess personal loan applications.

| Without governance | With governance |
|---|---|
| A missing salary field counts as zero income. | The system flags missing income for review. |
| Staff accept the score without checking other income records. | A credit officer checks invoices and can override the recommendation. |
| A qualified freelancer is refused and cannot get a review. | The lending owner checks similar cases and corrects the data process. |

**Think it through.** Did the model necessarily cause this refusal?

No. Check the incoming record, the conversion rule, the score and the bank’s decision threshold. Any of these could contribute to the outcome.

## 8. Governance, management and operations

Governance decides what may happen and who has authority. Management makes it feasible. Operations handles actual cases. One person in a small organization might perform more than one function. Classify the decision being made, even if a job title is ambiguous.

| Level | Decision | Example |
|---|---|---|
| Governance | Sets the limits and assigns decision authority. | The bank requires a human review before refusal when income is missing. |
| Management | Organizes people, time and resources. | The lending manager assigns reviewers and arranges training. |
| Operations | Carries out the work and records what happened. | A credit officer verifies invoices and records a decision. |

**Think it through.** The lending manager adds another reviewer on Fridays. Which level is this?

This is management because it allocates resources within an existing rule. Changing which applicants are entitled to review would require the authority to change that rule.

## 9. How does a rule reach the front line?

A policy states a required outcome. A procedure gives staff repeatable steps. A guideline offers flexible advice such as using everyday terms when explaining a decision. Evidence lets another person check what happened. A blank form is a tool. A completed, accurate review record is evidence.

The bank wants to prevent refusals based on incomplete income data.

- **Policy.** A missing income field requires human review before refusal.
- **Procedure.** Check invoices, verify the period and record the reason for the decision.
- **Evidence.** The case file shows who reviewed it, what they checked and what changed.

**Think it through.** Would an empty checklist satisfy an auditor?

It shows a control was designed. To see whether it operated, inspect completed cases and compare the recorded reasons with the underlying evidence.

## 10. What stays the same when a bank adopts AI?

AI systems operate inside software services. A scoring model may depend on a database, an API, identity controls and an application screen. An incorrect permission can expose private records regardless of how the score is calculated. Begin with the existing control environment.

- **Access control.** Limit who can change a transfer rule, model or input dataset.
- **Testing.** Check expected behavior and failure cases before release.
- **Change approval.** A named owner reviews evidence before a new version goes live.
- **Incident response.** Staff can pause a faulty service, recover safely and help affected customers.

**Think it through.** What could go wrong even if every model prediction were correct?

An access error could disclose another applicant’s data. A faulty interface could display one customer’s correct score on a different customer’s file.

## 11. What changes when software learns from data?

This comparison uses fixed rules and predictive models as two examples. A trained model can give the same score every time for the same input. Its accuracy across a population can still deteriorate. Fixed rules can also be unfair, so fairness questions should follow the consequences of the decision.

| Question | Fixed rules | AI |
|---|---|---|
| How is a result produced? | Developers specify a rule, such as a transfer limit. | Training data shape the model’s estimate of repayment risk. |
| What do we test? | Check known cases just below, at and above the limit. | Estimate errors on new cases and compare results across groups. |
| What can change? | Code, configuration and input conditions can change. | A shift in applicant data can also reduce model accuracy. |
| How do we explain it? | Trace the rule and values that triggered it. | Check inputs, model factors and the bank’s final decision rule. |

**Think it through.** Can an unchanged model become less useful?

Yes. If more customers have variable income than the model encountered in training, earlier performance estimates may no longer describe today’s applicants.

## 12. How can overall accuracy hide a problem?

Add correct predictions across both groups and divide by the total number of observations. The larger group contributes more to the combined result. An unweighted average of the two percentages would answer a different question. This small illustration raises a concern without establishing its cause.

A fictional test compares 100 predictions with independently verified outcomes.

- **Salaried group.** The model gets 78 of 80 cases right. Accuracy is 97.5%.
- **Freelance group.** The model gets 12 of 20 cases right. Accuracy is 60%.
- **Combined result.** 90 of 100 are correct. Overall accuracy is 90%.

**Think it through.** What evidence would you request next?

Check which mistakes were wrongful refusals, how outcomes were verified and whether the pattern persists in a larger representative sample. Different error types can have different consequences.

## 13. What is AI governance?

BankAssist is a customer service agent. LoanRank is a separate credit scoring system. Their owners need different evidence because the services perform different tasks. An answer about fees needs a current source. A score that influences credit needs testing, oversight and a route for review.

AI governance sets who may use AI, under what conditions and who answers for its effects.

- **Direction.** BankAssist may explain published fees. It cannot approve a loan.
- **Control.** A permissions check blocks any attempt to change a credit decision.
- **Accountability.** The Head of Customer Services investigates incorrect answers and arranges corrections.

**Think it through.** Why govern an agent that only answers questions?

Customers may rely on inaccurate information. The bank should limit its scope, keep sources current and provide help when the answer is uncertain.

## 14. When does governance matter?

Consider a proposal to add loan eligibility predictions to BankAssist. The interface might remain identical while its influence over customers changes substantially. A new purpose should trigger review of data quality, risks, authority and safeguards before launch.

A bank remains responsible for its use of AI throughout the system’s life.

- **Before launch.** Define the purpose, test likely failures and decide who can approve release.
- **During use.** Monitor errors, handle complaints and pause unsafe decisions.
- **Change or retirement.** Reassess new uses, remove outdated access and retain required records.

**Think it through.** What should happen to an old version after replacement?

Stop unintended use, remove obsolete permissions and preserve the records needed to investigate earlier decisions. Later modules examine these steps in detail.

## 15. How do Responsible AI and governance fit together?

The next three slides group the twelve principles from the course reference into sets of four for teaching. These groups help organize the discussion. Different sources combine or separate the same ideas. In Module 8 the OECD groups related values into five principles.

Responsible AI describes the standards of behavior we want from AI and the people using it.

- **Principle.** Fairness means comparable applicants deserve comparable treatment.
- **Governance.** The lending owner must investigate differences in error rates.
- **Evidence.** A review report records the gap, the cause and what the bank changed.

**Think it through.** Is an error report itself a principle?

The report is evidence. Fairness is the principle. Assigning a person to investigate the report is part of governance.

## 16. How should people be treated?

An applicant needs enough information to identify a mistaken fact. Saying “your score was too low” simply repeats the decision. A useful explanation identifies a verified factor such as an outstanding debt, describes its relevance and gives the customer a way to provide a correction.

| Principle | Meaning | Example |
|---|---|---|
| Accountability | Someone must explain outcomes and arrange repairs. | The lending owner investigates a pattern of incorrect refusals. |
| Fairness and non-discrimination | Avoid unjustified differences in treatment. | Check if equally qualified applicants fare worse with irregular income. |
| Transparency | Tell people where AI is used and what it does. | The bank tells applicants that an AI score informs the review. |
| Explainability | Give understandable reasons for a result. | The officer explains that the score used a debt already repaid. |

**Think it through.** Can a transparent process still be unfair?

Yes. A bank could openly disclose that it uses a model but continue to ignore evidence that one group is systematically misclassified.

## 17. What protects customers when AI fails?

Consider a reviewer who can only click “confirm.” A human is present but cannot change the result. Effective oversight requires a trained reviewer, access to relevant records, a meaningful alternative and a clear escalation route. The bank should check how staff actually use those powers.

| Principle | Meaning | Example |
|---|---|---|
| Privacy and data protection | Use necessary data for a defined purpose and protect it. | BankAssist explains public fees without asking for an account number. |
| Security and resilience | Prevent misuse and recover from disruption. | Limit access to chats and provide a safe fallback if the service fails. |
| Safety and reliability | Perform consistently and reduce harm from errors. | Test due dates against current records and escalate uncertain answers. |
| Human oversight | Give a person authority to question or stop an outcome. | A credit officer can correct an input and reconsider the recommendation. |

**Think it through.** If BankAssist cannot verify a payment date, what should it do?

It should acknowledge uncertainty and route the customer to a verified source or authorized employee. A confident guess could cause a missed payment.

## 18. How should the organization manage AI over time?

The risk-based approach concerns how much attention a use needs. Ethical judgment also asks whether the use should proceed at all. Monitoring reveals whether safeguards still work, while compliance checks the obligations that apply. A practice can raise ethical concerns even where a rule leaves room for discretion.

| Principle | Meaning | Example |
|---|---|---|
| Risk-based approach | Match safeguards to the potential harm. | Check a credit scoring system more closely than a branch-hours search. |
| Ethical and responsible use | Consider whether a use is appropriate and justified. | Decline a proposal to exploit customer distress to sell expensive credit. |
| Continuous monitoring and improvement | Find changing failure patterns and test corrections. | Track disputed scores each month and retest after fixing a data feed. |
| Compliance with laws and standards | Identify applicable requirements and show how they are met. | Review data handling against relevant obligations and keep the findings. |

**Think it through.** Must the bank monitor every service in exactly the same way?

No. Choose measures that fit the likely harm. A search tool needs accurate opening hours. LoanRank warrants closer scrutiny of errors, fairness and the ability to correct decisions.

## 19. What are the seven elements of governance?

This grouping is a teaching aid for the seven elements in the course reference. A committee oversees significant choices. Documented roles assign ownership. Policies and procedures guide action. A decision structure sets delegated authority. Risk, compliance and audit provide different kinds of checks.

The seven elements describe how an organization makes and checks decisions.

- **Who oversees AI?** 1. Governance committee · 2. Roles and responsibilities
- **How are decisions made?** 3. Policies and procedures · 4. Decision-making structure
- **How are results checked?** 5. Risk management · 6. Compliance management · 7. Audit

**Think it through.** Why separate the committee from the decision-making structure?

The committee is a group of people. The decision structure defines what that group can approve, what a business owner may handle directly and when a decision must go higher.

## 20. Who sets the rules and makes decisions?

An oversight committee should focus on decisions that exceed delegated authority or expose people to significant risk. Sending every complaint to the committee would slow routine corrections. A written decision structure lets staff act within boundaries and refer unusual cases to the right level.

| Element | Purpose | Bank example |
|---|---|---|
| Governance committee | Brings business, technical and risk perspectives together. | Reviews a proposal to let BankAssist assess loan eligibility. |
| Roles and responsibilities | Document who owns each outcome and task. | Lending owns credit outcomes. IT maintains the scoring service. |
| Policies and procedures | Set requirements and the steps for following them. | Staff must verify missing income before issuing a refusal. |
| Decision-making structure | Define approval limits and escalation routes. | Credit officers review cases. The committee reviews changes to the system’s purpose. |

**Think it through.** Who can correct one customer’s missing income record?

An authorized officer can follow the correction procedure. The committee would become involved if the bank proposed changing the review policy or expanding the system’s purpose.

## 21. How do risk, compliance and audit differ?

Risk management looks ahead to possible harm and how to address it. Compliance interprets the requirements the bank must meet. Audit independently examines evidence that controls are designed and operating effectively. In this example, an auditor compares original files with review records.

| Element | Purpose | Bank example |
|---|---|---|
| Risk management | What could go wrong, how serious could it be and how can we reduce it? | Estimate the risk of wrongful refusals and introduce an income check. |
| Compliance management | Which requirements apply, and are we meeting them? | Check that the review procedure meets applicable rules and bank policy. |
| Audit | Can an independent reviewer verify that the control works? | Sample declined files and verify that staff actually checked missing income. |

**Think it through.** Why should the team running the review avoid auditing its own work?

Self-review weakens independence. The operating team can monitor its own performance, while an independent reviewer tests whether its claims are supported.

## 22. Who answers for a decision made with vendor AI?

The vendor can document how LoanRank handles missing values, but the bank controls which data it sends and what staff do with the score. Their responsibilities overlap at the interface. Assign a business owner who can coordinate an investigation across teams and communicate with customers.

| Role | Responsibility | Question |
|---|---|---|
| Senior leadership | Sets limits on the risks the bank will accept. | Which lending decisions require human review? |
| AI governance committee | Reviews important changes and unresolved risks. | Does LoanRank have enough evidence for wider use? |
| Business owner | Answers for customer outcomes and corrective action. | Who will investigate and remedy wrongful refusals? |
| Vendor and technical team | The vendor tests the model. Bank IT checks the integration. | Did the income value change before it reached the model? |

**Think it through.** Does the business owner personally fix the software?

The owner arranges the response and checks the outcome. A technical team may perform the repair. Accountability and task execution can sit with different people.

## 23. Who challenges the decision and checks the fix?

Reviewing one application and reviewing a whole system answer different questions. An officer can correct a customer’s file today. A risk analyst can estimate how widespread the problem is. Internal audit can later test whether the revised procedure continued to work.

| Role | Responsibility | Question |
|---|---|---|
| Credit officer | Reviews the individual case and can override the score. | What evidence supports this applicant’s income? |
| Risk team | Checks patterns across cases and recommends safeguards. | Which groups experience the most errors? |
| Compliance and privacy staff | Review obligations and limits on data use. | May the bank use these records for this purpose? |
| Internal audit | Independently tests completed reviews. | Do sampled files show that the income check happened? |

**Think it through.** What if a credit officer sees the same mistake three times?

Correct the individual cases and escalate the pattern to the owner and risk team. Preserve examples through approved channels so the technical team can reproduce the issue.

## 24. How does a principle become a working control?

The governance mechanism is the written procedure and delegated authority. The control is the review performed on a disputed application. Evidence is what the bank retains to show the review happened. A review may confirm the original result if the information is accurate.

The bank promises that applicants can challenge incorrect data.

- **Principle.** Human oversight requires a person who can change a decision.
- **Control.** An officer reviews disputed records and can request a new score.
- **Evidence.** A case record shows the correction, the revised score and the final decision.

**Think it through.** Would counting overrides alone show effective oversight?

No. Few overrides might reflect accurate decisions or staff who never challenge the model. Sample the reasons and evidence behind reviews, including decisions left unchanged.

## 25. Which mechanisms support each principle?

These rows illustrate possible links. They are not exclusive pairings. For fairness, the risk team can measure differences, a committee can require action and an auditor can verify the fix. The same audit can also evaluate reliability and privacy.

| Principle | Mechanism | Evidence |
|---|---|---|
| Fairness | Risk management compares errors across groups. | A report shows differences, likely causes and follow-up actions. |
| Accountability | Documented roles assign a lending owner. | A complaint log identifies who arranged the correction. |
| Privacy | Compliance checks the data collected by BankAssist. | A review shows unnecessary account details were removed. |
| Reliability | Audit tests whether staff check sources. | Sampled answers match the approved fee schedule. |

**Think it through.** Which other element would support human oversight?

A documented role identifies the reviewer. A decision structure grants override authority. A procedure specifies what to examine. Independent audit can check whether reviews are genuine.

## 26. Why did the bank refuse Rana’s application?

Follow the record from the customer to the final action. The uploaded invoices were available but the workflow ignored them. The score reflected a misrepresented input. The bank then allowed that score to trigger a refusal without an effective correction route. We have no evidence yet about whether Rana qualifies.

Rana is a freelance designer. She submits paid invoices and has no fixed salary.

- **Input.** The application leaves monthly salary blank. A data rule converts the blank to zero.
- **Model.** LoanRank receives zero income and produces a low score.
- **Decision.** The bank automatically refuses the loan. Staff cannot reopen the case.

**Think it through.** Would automatically approving Rana be a fair correction?

The appropriate remedy is an informed reassessment using verified income and the same relevant lending criteria. A flawed refusal does not establish that approval is warranted.

## 27. What should the bank do next?

Containment can be targeted to applications with missing salary data. A broader pause may be justified if the team cannot identify affected cases. Test genuine zero income, missing data and verified variable income separately. Keep a record of the approval decision and residual risks.

Separate the immediate customer remedy from the long-term system correction.

- **Correct the case.** A credit officer verifies the invoices, reassesses the file and explains the result.
- **Limit further harm.** The lending owner pauses similar automated refusals and identifies past cases.
- **Verify the fix.** IT corrects the data rule. Risk retests affected groups. Audit checks a sample.

**Think it through.** What would you ask for before restoring automatic processing?

Request test cases showing that blanks remain distinct from zero, evidence that disputed cases reach an authorized reviewer, results across income groups and a plan to monitor repeat errors.

## 28. Can you design a control that someone can verify?

Have groups use the worksheet to compare all three cases, then focus on the loan example. Ask one student to defend the proposed safeguard and another to challenge the evidence. A useful answer should identify the specific decision, an authorized person and a way to verify the result.

- **Choose a failure.** Use a duplicate order, a repeated transfer or an incorrect loan refusal.
- **Assign authority.** Who may act immediately? Who approves a change to the rule?
- **Connect the concepts.** For the AI case, choose a principle and a governance element that supports it.
- **Test your proposal.** Name a record that would show whether the control worked. Explain what the record cannot prove.

**Think it through.** What makes “monitor the model” an incomplete answer?

It leaves the measure, reviewer and response undefined. A stronger answer names who checks missing-income refusals, how often they check and what happens when an error appears.

## 29. What should you take into Module 8?

Return to the opening purchase. The same questions about authority, checks and responsibility apply to the bank. AI adds uncertainty about learned behavior and data quality. The goal is to explain a decision and justify a control in a new situation.

- **Governance.** Direction sets limits. Control checks decisions. Accountability identifies who must respond.
- **AI governance.** Keep software safeguards and examine the data, predictions and effects on people.
- **Responsible AI.** The 12 principles describe desired behavior. The 7 governance elements help put it into practice.
- **Evidence.** Ask who can correct a decision and what would show that the correction worked.

**Think it through.** What changes if BankAssist begins to evaluate borrowers?

The purpose and consequences change. The bank should reassess permission, evidence, oversight and external requirements. Module 8 examines how to identify those requirements.

## Further reading

Hemang Doshi, *AI Governance in Practice* (Packt, 2026), chapter 2, especially pages 15–20 on governance elements and roles, and chapter 3, pages 28–29 on Responsible AI principles. The examples and numerical exercise are fictional teaching illustrations.
