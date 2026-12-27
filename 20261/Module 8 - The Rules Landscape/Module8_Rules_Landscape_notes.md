# Module 8 — The Rules Landscape

**307307 · University of Petra · BI Methods for Generative AI**

> The vendor says, “We follow NIST.” What evidence would convince you to let the bank use its lending model?

Module 7 asked who controls the model. This time the bank must identify which outside requirements apply, what risks to test and what it owes applicants. By the end, you should be able to defend a scope decision, distinguish the parties’ duties and use pilot data to recommend a response.

All bank facts and numbers are fictional. The EU exercise uses Regulation (EU) 2024/1689 as adopted. Assume the relevant provisions apply for the exercise. For a real decision, check the current text, dates, exemptions and sector rules with qualified counsel.

## Learning objectives

- Distinguish binding regulation, voluntary standards, risk frameworks, ethical principles, contracts and national strategy.
- Apply EU AI Act scope, role and intended-use tests to multiple banking agents, including loans, fraud and customer service.
- Explain the NIST AI RMF trustworthiness characteristics, Core functions, categories and profiles with specific evidence.
- Interpret the five OECD values and map them to shared controls while retaining legal obligations.
- Analyze a pilot error rate and recommend an evidence-based release decision.

## 1. Sources of authority

*Doshi, AI Governance in Practice (2026), chapters 4, 6–8*

### The Rules Landscape

A payroll system passed weekly income into a monthly field. A technically successful transfer understated income. Now an EU subsidiary wants the same product. A process claim tells us little about whether the error was fixed or which law applies.

- **The bank** — A Jordanian bank tests a vendor’s lending model. Officers make the final decision.
- **The claim** — “We follow the NIST AI Risk Management Framework.”
- **Your decision** — Is that enough to launch? What would you ask the vendor to show you?

**Start with the decision the model influences and the people affected.**

### Which source answers which question?

A procurement contract can require a supplier to deliver a risk report based on a voluntary framework. The agreed delivery duty comes from the contract. A certification also has a defined scope. Ask which business units and activities it covers before relying on it.

- **Regulation** — The EU AI Act sets binding duties within its scope. Who must do what?
- **Standard** — ISO/IEC 42001 specifies requirements for an AI management system. How is oversight organized?
- **Framework** — NIST AI RMF 1.0 offers voluntary guidance. How will the bank identify and manage risk?
- **Principles** — OECD values guide judgment. What outcomes matter for people affected by AI?

**Ask who issued the document, whom it covers and what gives it force.**

### A landscape map from the original lecture

| Instrument | Issuer and nature | Banking agent question |
|---|---|---|
| EU AI Act | European Union, regulation | Is this use within scope? What specific duties follow? |
| GDPR | European Union, data protection regulation | Is processing personal data permitted and subject to required safeguards? |
| ISO/IEC 42001 | ISO/IEC management-system standard | Does the bank have a repeatable, assessable AI management system? |
| NIST AI RMF 1.0 | NIST risk management framework | How does the team identify, assess, prioritize and respond to AI risks? |
| OECD AI Principles | Intergovernmental recommendation | Which human-centered values guide the system? |
| IEEE 7000 series | Technical/ethical design standards | How can engineers translate human values into design requirements? |
| CBJ banking framework | Sector regulator | What banking-specific oversight and customer protection requirements apply? |

Each instrument has a different authority and scope. Voluntary standards may be made obligatory by a contract or by reference in a law. The bank cannot substitute a favorable framework assessment for a legal assessment. A procurement agreement should name version, scope, evidence and change obligations rather than just require that a vendor “follows AI ethics.”

Privacy is a parallel governance issue. Customer service, lending and collections agents handle personal information. In the EU exercise, check GDPR lawful basis, purpose, appropriate minimization, security, data subject rights and whether an impact assessment or additional safeguards for solely automated significant decisions apply. Human involvement should be meaningful. Outside the EU, determine the actual applicable privacy law rather than assuming GDPR automatically applies.

### Where should the Jordanian bank start?

Start with the regulated institution and the service. Ask compliance staff to identify applicable CBJ provisions and record their interpretation. National policy helps explain priorities. For a customer complaint, the reviewer still needs a specific procedure and authority to act.

- **Sector oversight** — Check Central Bank of Jordan (CBJ) expectations for ownership, risk review and customer explanations.
- **National direction** — Jordan’s AI and Data Strategy describes national priorities and coordination across institutions.
- **Bank evidence** — Request the named owner, review procedure and a file showing how an officer corrected an error.

**A document called a framework can come from a sector regulator. Check its authority.**

### Jordan's two different levels of governance

The CBJ banking framework (v1.0, July 2025, §§1–2) provides institutional examples of committee oversight, documented responsibilities, risk classification, oversight for critical systems, explanations and bias review. Its low/medium/high classification is a separate scheme from the EU Act. Jordan's AI and Data Strategy 2027–2028 (p. 12) describes national strategic oversight, ministry coordination, implementation by government entities and private-sector/academic participation. Use the strategy to understand national priorities and the sector framework to examine the bank's specific expectations. Confirm applicability with qualified compliance staff.

A hypothetical government service agent and a bank loan agent both need accountability, but the authority, purpose, affected people and remedies differ. The course uses the bank as the consistent case.

## 2. EU AI Act

*Regulation (EU) 2024/1689, Arts. 2, 3, 5, 6 and 50, Annex III point 5(b)*

### Does the EU AI Act reach this use?

For the Amman pilot the facts establish no EU trigger. For the subsidiary, the deployer is established in the Union. Document the legal entity, where the system is offered and who uses the output. Check exclusions before classifying the use.

- **Amman pilot** — The bank operates in Jordan. Assume no EU market, establishment, output use or other EU connection.
- **EU subsidiary** — An EU-based bank uses the same system to recommend decisions on personal loans.
- **Cross-border variant** — The model runs in Amman, but an EU office uses its output. Check Article 2 even though the server is abroad.

**The server location alone cannot settle territorial scope.**

### Four common labels for AI risk

The textbook uses “limited risk” for certain transparency cases. The Act sets separate tests. Check prohibited practices first, then high-risk routes under Article 6, then relevant disclosure duties. Article 50 includes an exception when the AI interaction is obvious in context.

- **Prohibited practices** — An example is workplace emotion inference outside the medical or safety exceptions.
- **High risk** — A system that materially influences an individual’s creditworthiness assessment falls under Annex III 5(b).
- **Specific transparency** — For a customer chatbot, check whether users must be told they are interacting with AI.
- **Minimal risk** — An ordinary spam filter illustrates a use with few AI Act duties. Other laws may still apply.

**These teaching labels can overlap. Transparency duties can also apply to high-risk systems.**

### One model, two intended uses

Article 6(3) allows a narrow exception for certain low-impact Annex III tasks. An Annex III system that profiles people remains high risk. In this case the score materially affects access to credit. A human signature alone does not change that fact. Ask whether a fraud flag also changes a credit score.

- **Creditworthiness** — A score changes whether a person gets a loan. It materially influences the decision even when an officer signs.
- **Fraud detection only** — A tool flags suspected financial fraud. Annex III 5(b) expressly excludes this purpose.

**The fraud exception concerns one entry. Check other provisions before reaching a conclusion.**

### Practice classifying banking agents

Use the adopted EU Act provisions named below for this educational exercise. Assume relevant provisions apply. Classification depends on intended purpose, use and exemptions, including facts missing from these short scenarios.

| Proposed system | Classification starting point | Evidence needed |
|---|---|---|
| Branch-hours or product FAQ chatbot | Examine Article 50 interaction disclosure | User-facing notice, actual interaction and purpose |
| Loan-recommendation agent used for personal creditworthiness | Annex III 5(b), apply Article 6 | Intended purpose, material influence, profiling and human decision design |
| Fraud investigation agent used solely for detecting financial fraud | Exception within Annex III 5(b) | Confirm no credit scoring or other high-risk intended use |
| Employee hiring agent for screening applicants | Annex III employment use | Job-screening role, influence and applicable Article 6 analysis |
| Investment or collections agent | Examine actual purpose, specific prohibited or high-risk categories and separate financial/privacy duties | Tool actions, affected people, oversight and legal scope |

### Role and duty map

The original module included importers and distributors. A **provider** develops or commissions a system and markets or puts it into service under its own name. A **deployer** uses it under its authority. An **importer** is an EU-established party placing a system carrying a non-EU party's name or trademark on the Union market. A **distributor** is a supply-chain actor other than provider or importer making a system available. A bank may take on provider duties when a relevant modification or change in intended purpose meets Article 25. The same organization may have multiple roles.

For a high-risk credit system, provider requirements in Articles 9–15 cover risk management, data governance, technical documentation, logs, information for deployers, human oversight, accuracy, robustness and cybersecurity. Check Articles 16 onward for relevant conformity assessment, registration, monitoring and other obligations. Article 26 addresses deployer duties including competent oversight, use as instructed, relevant input data within its control and monitoring. Article 27 addresses the fundamental rights impact assessment for specified deployers and uses including the creditworthiness example. The bank must separately identify its duties and verify the provider's evidence.

### Enforcement and penalties in the adopted text

| Article 99 infringement category | Maximum fixed ceiling and corresponding undertaking turnover ceiling |
|---|---|
| Prohibited AI practices | €35 million or 7% |
| Specified operator or notified-body obligations | €15 million or 3% |
| Supplying incorrect, incomplete or misleading information in specified circumstances | €7.5 million or 1.5% |

For undertakings the percentages refer to total worldwide annual turnover in the preceding financial year; the adopted text generally uses the higher ceiling, with a special lower-ceiling rule for SMEs including start-ups. These are ceilings, not automatic fines. Authorities assess the circumstances and may take other enforcement measures. Refer to current consolidated text and applicable provisions for real cases. [Regulation (EU) 2024/1689, Article 99](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX%3A32024R1689).

### Who has to produce the evidence?

A provider may commission development and market a system under its own name. A deployer uses the product professionally. For this high-risk credit case the bank must assess potential effects on fundamental rights before first use under the exercise assumptions. Consider affected groups, possible harms, review arrangements and complaint channels. Enforcement and penalties depend on the infringement and actor. See Article 99.

- **Provider** — The vendor markets the model under its name. Ask for technical documentation, risk controls and conformity evidence.
- **Deployer** — The bank uses the system under its authority. It assigns competent reviewers, follows instructions and monitors use.
- **Role change** — If the bank substantially modifies the high-risk system, reassess whether it assumes provider duties.

**For the EU credit case, check the deployer’s fundamental rights impact assessment under Article 27.**

## 3. Risk management

*NIST AI RMF 1.0, sections 5–6 · Doshi, chapter 6, pp. 77–92*

### What would following NIST look like?

These are four functions of the NIST AI Risk Management Framework. They describe risk work. Module 7’s seven elements describe how the organization assigns and supports that work. For example, a risk team measures errors while a committee decides whether the residual risk is acceptable.

- **Govern** — Name the lending owner and give that person authority to pause recommendations.
- **Map** — Trace the pay field from payslip to score. Identify applicants whose income may be understated.
- **Measure** — Compare verified input errors across pay schedules using the same definition.
- **Manage** — Correct the conversion, review affected decisions and retest before restarting.

**Govern applies throughout. New evidence can send the team back to Map or Measure.**

### Seven characteristics of trustworthy AI

NIST AI RMF 1.0 (section 3) describes qualities to pursue and balance:

| Characteristic | Evidence or trade-off at the bank |
|---|---|
| Valid and reliable | Equivalent valid payslips give consistent inputs; assess prediction accuracy on suitable test data |
| Safe | Harmful recommendations are contained by a real human review and manual fallback |
| Secure and resilient | Tool permissions prevent unauthorized changes; recovery procedure works |
| Accountable and transparent | Identify owner and disclose system use; record decisions |
| Explainable and interpretable | Provide a faithful explanation of factors and understandable consequences |
| Privacy-enhanced | Limit customer information retrieved, sent, stored and shared |
| Fair with harmful bias managed | Evaluate group-level errors and investigate unjustified differences |

Trade-offs require judgment. More detailed logging can improve traceability but expose personal data. Minimize and protect each record. Explainability does not replace validation of the underlying model. A secure agent can still generate inaccurate results.

### The RMF Core hierarchy

Functions are broad activities, categories group outcomes, and subcategories specify more focused outcomes. The NIST RMF 1.0 Core includes four functions. Do not memorize all subcategories. Use the official Core and Playbook to choose relevant outcomes, document gaps and specify measures. For a purchased model, the bank cannot assume vendor-side activities are done; request evidence and assess interfaces and its actual use.

| Function | Illustrative outcome for a tool-using agent | Evidence |
|---|---|---|
| Govern | Define escalation and supplier oversight | Owner mandate, approved tool register |
| Map | Document use, affected applicants, model inputs and tool permissions | System map, impact assessment |
| Measure | Test permissions, pay periods and recommendation errors | Validation results, subgroup report |
| Manage | Prioritize remediation, contain errors and approve residual risk | Risk treatment, correction and restart decisions |

NIST profiles describe current and target outcomes in a particular context. The Playbook gives implementation suggestions. A crosswalk aligns related provisions from different instruments, exposing gaps without duplicating work. The four functions are iterative. A failed Manage action can require new Map and Measure work.

### Which group has the higher error rate?

A reviewer checked each recorded monthly income against its payslip. Divide the number of incorrect files by all checked files in that group. The pooled rate weights the larger group more heavily. Equal error counts conceal unequal rates. This sample alone cannot establish a cause, discrimination or the impact on final decisions.

- **Weekly pay** — 6 errors in 40 files — 6 ÷ 40 = 15%
- **Monthly pay** — 6 errors in 160 files — 6 ÷ 160 = 3.75%
- **All files** — 12 errors in 200 files — 12 ÷ 200 = 6%

**The weekly rate is four times the monthly rate. The gap is 11.25 percentage points.**

### How does a profile expose a gap?

A use-case profile adapts the framework to a particular setting. Compare current and target outcomes to prioritize work. The manual sample gave us one comparison. It does not show that staff can detect the next failure routinely.

- **Current profile** — Reviewers can see an overall rate but must inspect payslips manually to identify pay frequency.
- **Target profile** — Every application records pay frequency. The system routes missing units to an officer before scoring.
- **Gap and action** — The data owner adds a required field and tests missing, weekly and monthly inputs. Risk staff verify the results.

**A profile describes desired or observed practices. A metric helps test whether they work.**

## 4. OECD principles

*OECD AI Principles, updated 2024, section 1 · Doshi, chapter 7, pp. 95–100*

### What does the applicant stand to lose?

The OECD groups values differently from Doshi’s twelve Responsible AI principles. For example, transparency and explainability appear together here. The useful question is whether a person can understand and contest an outcome. A notice saying only “AI was used” leaves the income error hidden.

- **Inclusive growth** — Consider well-being and sustainable development. Can workers on irregular pay access the service?
- **Rights and fairness** — Respect law, human rights, privacy and democratic values. Collect only necessary payroll data.
- **Transparency** — Explain where AI contributed and how an applicant can challenge a recorded income.

**These are three of the five OECD values-based principles.**

### Who corrects the applicant’s record?

Suppose the bank fixes future conversions but leaves earlier denials untouched. The system may pass fresh tests while existing applicants remain harmed. Ask the owner to identify earlier cases, reassess them and record the outcome.

- **Robustness, security and safety** — Reject ambiguous units before scoring. Protect the source record and keep a manual route available.
- **Accountability** — Assign a named owner to investigate complaints, correct records and document each reassessment.

**The last two OECD principles connect a technical safeguard to a person who can act.**

### Crosswalk example for a common program

| OECD value | NIST activities | ISO/IEC 42001 management-system practice | Bank evidence |
|---|---|---|---|
| Well-being and inclusion | Map impacts, Govern objectives | Objectives, impact and risk planning | Applicant access analysis |
| Rights, fairness and privacy | Map groups and Measure disparities | Data and impact controls | Group-level error report, restricted data flows |
| Transparency and explainability | Map intended use, Measure explanation quality | Documentation and communication | Verified customer explanation |
| Robustness, security and safety | Measure test results, Manage failures | Lifecycle and operational controls | Regression tests and incident register |
| Accountability | Govern roles, Manage responsibilities | Leadership, review and improvement | Decision register, audit findings |

The mapping is illustrative and many-to-many. Only a requirement-level legal and conformity assessment can establish whether a particular obligation is satisfied. An aligned control does not remove requirements unique to an instrument.

The OECD recommendation also contains five recommendations to policymakers. In this course the five values-based principles concern how AI actors should design, use and govern systems. The policymaker recommendations concern the broader environment, such as investment, infrastructure, skills, policy and international cooperation. They answer a different question.

## 5. Evidence and decision

*Case synthesis · Doshi, chapters 4 and 6–8 · CBJ §§1–2 · EU AI Act Arts. 26–27*

### Can one record answer several questions?

A crosswalk links a requirement or principle to a control, its owner and the evidence it produces. The mapping is rarely one-to-one. A log can support several reviews, but it may contain sensitive data. Restrict access and define how long the record is needed.

- **Record** — An officer logs the original pay interval, corrected amount, model version, decision and reason.
- **What it supports** — The log supports an oversight check, a NIST measurement task and an OECD accountability discussion.
- **What is missing** — One file cannot establish the error rate for every group or replace a required impact assessment.

**Reuse evidence where it fits. Record the remaining gap for each obligation.**

### Would you authorize the next pilot?

Use the fillable activity in groups of three or four. Assign a BI analyst, a lending owner and an applicant advocate. A fourth member can challenge the evidence as an auditor. Allow 30–35 minutes.

- **Scope** — Compare the Jordanian and EU uses. Identify a duty for each party.
- **Test** — Calculate the new sample rates in the worksheet. Give one alternative explanation for the gap.
- **Decision** — Recommend a course of action. Name the owner, the evidence needed and a condition for reconsideration.

**Module 9 asks how ISO/IEC 42001 makes this work repeatable.**

## Review questions

1. Why does a supplier’s NIST claim leave the legal question open?
2. Which fact changes the scope analysis when the EU subsidiary adopts the model?
3. How does financial fraud detection differ from credit scoring under Annex III?
4. Give one document or record you would request from each party and explain why.
5. How do the four NIST functions interact after an input error?
6. Why did equal counts produce different rates? What does a current profile reveal?
7. Which OECD principles support a complaint channel and a safe manual fallback?
8. What can a review log show, and which conclusion would require additional evidence?

## Further reading

- Hemang Doshi, *AI Governance in Practice* (Packt, 2026), chapters 4, 6, 7 and 8.
- [EU AI Act, adopted text](https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng), especially Articles 2, 6, 26, 27 and Annex III.
- [NIST AI RMF 1.0](https://doi.org/10.6028/NIST.AI.100-1), Core and Profiles.
- [OECD AI Principles](https://www.oecd.org/en/topics/sub-issues/ai-principles.html), five values-based principles.
- Central Bank of Jordan, *الإطار التنظيمي لاستخدامات الذكاء الاصطناعي للقطاع المصرفي الأردني*, July 2025, sections 1–2. Jordan, *الجيل الثاني من الاستراتيجية الأردنية للذكاء الاصطناعي والبيانات 2027–2028*, p. 12.
