# Module 10 — AI Impact and Risk Assessment
**Course:** 307307 BI Methods for Generative AI · University of Petra · Semester 20261

> How do we identify potential harm, evaluate risk and decide what to do?

## Teaching map
This module belongs to a continuous fictional bank case (LoanAssist). The course uses four categories: principles (what), organizational structure (who), processes and controls (how), and assurance (proof).

## Learning objectives
- Distinguish impact assessment from risk assessment and apply the relevant areas, steps and risk types.
- Analyze and evaluate a risk with an illustrative likelihood-impact matrix, including its limitations.
- Choose a treatment, assign ownership and document residual risk in a living register.

## Start with people, not a risk score

*The bank considers allowing automatic rejections*

- **Impact:** What positive or negative effects could the AI decision have, and on whom?
- **Risk:** How could an uncertain event or outcome affect objectives, rights or operations?
- **Control:** What changes reduce likelihood or severity, or support detection and response?

Impact and risk assessments inform one another and may overlap. An impact assessment emphasizes individuals, groups and society, while a risk assessment evaluates uncertainty and treatment decisions. Both are reviewed when data, purpose, rules or system behavior changes. A high overall predictive accuracy does not rule out serious impact on a minority group.

## Eight areas of impact

*Use the areas as prompts, rather than eight separate procedures*

- **People and society:** Individuals and fundamental rights; ethics and society.
- **Rules and technology:** Legal and regulatory; technical and operational.
- **Safety and organization:** Safety and security; organizational and business.
- **Wider context:** Environment; third parties and stakeholders.

The eight areas are the reference checklist from the original notes. For LoanAssist, examples include denial of credit, discrimination, privacy, unlawful processing, wrong decisions, attacks, reputational loss and vendor dependence. Environmental impact may be less material for this use case but should be considered proportionately. Affected stakeholders include applicants, staff, communities, regulators and providers.

## An impact assessment takes seven steps

*Structure the investigation, response and governance*

- **Understand (1–3):** Understand the system; identify impacts and risks; assess severity and likelihood.
- **Respond (4–5):** Decide controls; document impacts, owners and decisions.
- **Govern (6–7):** Obtain appropriate approval; monitor and review.

Ask for the purpose, data, users, affected people, possible harm, safeguards and appeal options. Include affected stakeholders when appropriate. Obtain approval from delegated authority, informed by appropriate risk, security, privacy and legal specialists. Revisit when conditions change. The seven steps are an illustrative course workflow rather than a universal legal checklist.

## Six types of AI risk

*The categories describe the nature of the problem*

- **Technical and operational:** Wrong outputs, drift or unavailable service; ineffective use and oversight.
- **Ethical and legal/regulatory:** Harmful bias or unfair treatment; violation of a legal or contractual duty.
- **Security and reputational:** Compromised data/model/access; loss of trust following adverse events.

These six categories can overlap. A biased model is both technical and ethical, potentially creating legal and reputational risk. Use categories to identify overlooked risks rather than forcing each risk into one exclusive bucket. A risk description should link cause, uncertain event and consequence.

## Four risk assessment and treatment steps

*Move from a possible problem to a decision*

- **Identify:** Describe what could go wrong, who is affected and why.
- **Analyze:** Assess likelihood and impact, considering existing controls.
- **Evaluate:** Compare risk with agreed criteria and risk appetite.
- **Treat:** Choose and implement the response, then monitor and reassess.

The course groups risk treatment as a fourth step for teaching. In standards it is often distinguished from risk assessment (identification, analysis and evaluation). Identification methods include workshops, checklists, incident records, technical review, stakeholder analysis and lifecycle review. Risk appetite is the amount and type of risk the organization is willing to pursue or retain; criteria determine how it is evaluated.

## Risk score = likelihood × impact

*Use an illustrative 3 × 3 matrix to prioritize discussion*

| Impact / likelihood | Low (1) | Medium (2) | High (3) |
| --- | --- | --- | --- |
| High (3) | 3 | 6 | 9 |
| Medium (2) | 2 | 4 | 6 |
| Low (1) | 1 | 2 | 3 |

Score = likelihood × impact. Example: harmful bias with high impact and high likelihood scores 9. In this illustrative scale 1–3 is low, 4–6 medium and 7–9 high; possible multiplication outcomes are discrete. Scores reflect judgment and a chosen ordinal scale, not objective probabilities or expected monetary losses. Severe rights violations may need special escalation regardless of the score. Set criteria before assessing risk.

## Four options for treating risk

*Select a response based on the nature and severity of the risk*

- **Avoid:** Remove automatic rejection or abandon the harmful feature.
- **Reduce:** Add validation, meaningful human review and ongoing checks.
- **Transfer or share:** Use contracts or insurance where appropriate; accountability for own use remains.
- **Accept:** Formally approve a risk within agreed appetite, with continuing review.

Inherent risk is assessed before considering the effects of specified controls; residual risk remains after treatment. An owner must be accountable for any acceptance decision within delegated authority. A prohibited activity cannot be made acceptable by a risk score. Treating a risk is not the end: verify the control and revisit as conditions change.

## A risk register connects decisions to evidence

*Example of one living entry*

- **Risk statement:** Historical training data underrepresents some applicants, which could cause unfair rejections.
- **Assessment:** Likelihood 3, impact 3, score 9 (illustrative).
- **Treatment and owner:** Reduce risk through group-level validation and review; credit system owner accountable.
- **Follow-up:** Record evidence, residual rating, approval, due dates and review status.

Add ID, causes, impacted stakeholders, risk category, existing controls, likelihood/impact, level, treatment and control owners, dates and residual risk. Use the enterprise register where possible. A governance committee reviews significant risks and overdue actions rather than relying on disconnected spreadsheets.

## The decision determines the next step

*An assessment must lead to action*

- **Before deployment:** Reject, modify or approve the proposed use with clear conditions.
- **During operation:** Monitor the actual outcomes and alert the owner to meaningful changes.
- **After a change:** Reassess whether the previous approval and risk treatment remain valid.

Students should be able to distinguish impact from risk, describe the eight areas and six risk types, apply the assessment workflow, calculate an illustrative score, and choose treatment. Module 11 explains how to monitor, respond to incidents and independently verify controls.

## Practical activity
Use the fictional bank scenario. Identify three potential consequences for applicants and the bank; choose two distinct risk statements; score each with likelihood and impact, justify ratings, select treatments and specify a control owner and evidence. State when the assessment must be redone. Use the 3 × 3 example, but discuss its limitations.

## Review and discussion
- What problem does this module solve within the overall governance system?
- Explain two distinctions that would prevent ambiguity in practice.
- Apply a concept to LoanAssist, and identify the responsible owner or evidence where relevant.

## References and further reading

- Doshi (2026), chapters 9–10.
- NIST AI RMF 1.0: https://doi.org/10.6028/NIST.AI.100-1
- ISO/IEC 42001: https://www.iso.org/standard/42001

The fictional bank and examples are teaching illustrations, not actual organizations or legal advice. Check applicable law and current issuer requirements before acting.
