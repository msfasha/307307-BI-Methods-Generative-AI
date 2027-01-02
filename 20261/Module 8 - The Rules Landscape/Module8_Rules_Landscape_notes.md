# Module 8 — AI Governance: Laws, Standards and Frameworks

University of Petra · 307307 BI Methods for Generative AI · 20261

How principles, public policy and organizational practices guide the use of AI.

Examples and test data are fictional. Agent examples illustrate the concepts and can be skipped during the lecture.

## 1. Why do external rules matter?

Governance determines who may decide, how decisions are checked and who must respond to harm. External sources can shape these choices in different ways. Begin by asking students whether a professional recommendation and a legal obligation have the same force.

**Discussion.** Can two sources support the same goal in different ways?

Yes. A principle can encourage transparency, while a law can require a particular disclosure in a defined situation.

## 2. How did today’s AI governance landscape emerge?

Governance means deciding who may act, who checks the results and who answers for harm. Start with a person whose records are collected and later used to rank applications. Data protection already mattered before AI entered the process. Adding a prediction raises further questions about fairness, accuracy and oversight. These milestones trace the five sources in this lecture. They are not a complete history of AI governance.

AI governance combines older protections for people with newer approaches to AI risk.

- **2016–2018** — The EU adopted the GDPR in 2016. It began applying in 2018 to protect personal data.
- **2019** — The OECD agreed on shared principles for trustworthy AI, updated in 2024.
- **2023** — NIST published a risk framework in January. ISO and IEC published a management standard in December.
- **2024** — The EU AI Act entered into force. Its requirements apply in stages.

**Each source answers a different question. Earlier protections still matter when new AI rules appear.**

**Discussion.** Why start a history of AI governance with a data protection law?

Many AI systems use information about identifiable people. The decision to collect, reuse or retain that information can affect rights even before a model makes its first prediction.

## 3. What is AI governance?

Module 7 introduced the internal arrangements that support responsible decisions. This lecture asks where expectations come from. An organization may adopt a principle voluntarily, follow a legal duty or use a standard to improve its processes.

AI governance directs and oversees how organizations develop, acquire and use AI.

- **Set direction** — Define the purpose, decision authority and limits on acceptable use.
- **Check outcomes** — Evaluate errors, identify affected people and investigate possible harm.
- **Assign accountability** — Name who must explain decisions, correct errors and review changes.

**Agent example — An agent may prepare a report. A named editor decides whether to publish it.**

**Discussion.** Why is a model accuracy report insufficient?

It describes performance under particular conditions. It cannot establish whether the use is permitted, who approved it or how affected people can challenge errors.

## 4. How does a principle influence everyday decisions?

This example describes an illustrative organizational policy. Public policy has a broader purpose. Governments use tools such as funding, education, infrastructure and regulation to influence outcomes across society. The OECD offers guidance for both responsible AI behavior and public policy.

A principle guides judgment. A policy sets a rule. A procedure explains what to do.

- **Principle** — People should know when AI influences a decision.
- **Internal policy** — Disclose the use of AI in all automated application reviews.
- **Procedure** — Staff check for a clear notice before activating a new review system.

**Agent example — A support agent identifies itself before collecting information.**

**Discussion.** Which item would you check to see whether the procedure worked?

Inspect a sample of actual notices and records of pre-release checks. A policy document alone cannot establish that users saw the notice.

## 5. What kind of authority does each source have?

A law can impose enforceable duties. A standard may be adopted voluntarily or required by contract. A framework helps organize work. Alignment with guidance alone cannot establish legal compliance. The next sections explain each source using a different question.

| Source | What it provides | Question it helps answer |
|---|---|---|
| OECD AI Principles | International guidance for AI actors and policymakers. | What should trustworthy AI aim to achieve? |
| EU AI Act and GDPR | Binding EU laws within their respective scopes. | Which legal obligations apply to this activity? |
| ISO/IEC 42001 | A standard for an AI management system. | How can an organization assign and review responsibilities? |
| NIST AI RMF | A voluntary framework for managing AI risks. | How can teams identify, measure and respond to harm? |

**Start with the decision, the parties involved and the relevant jurisdiction.**

**Discussion.** Does using a voluntary framework remove legal obligations?

No. Teams still need to determine the laws that apply to their activities and meet those obligations.

## 6. Why did governments agree on AI principles?

The OECD recommendation gave governments a common starting point while allowing different implementation choices. A cross-border problem illustrates the need. A synthetic image can spread through services in several countries. Shared expectations about disclosing AI-generated material help users judge what they see, even where national laws differ.

- **Who and when?** — The Organisation for Economic Co-operation and Development adopted the principles in 2019 and updated them in 2024.
- **What problem arose?** — Countries wanted the benefits of AI but faced common concerns about unfair decisions, safety and rights.
- **What was the central idea?** — Agree on shared values for trustworthy AI and identify steps governments can take to support them.
- **What changed in 2024?** — The update addressed developments including generative AI, information integrity and evolving safety risks.

**The OECD principles are international guidance. They do not themselves create a law for companies.**

**Discussion.** Could two countries endorse the same principle but choose different policies?

Yes. Both could promote inclusion. One might fund accessible public services and the other might support research into speech tools for underrepresented languages.

## 7. What are the OECD AI Principles?

The OECD recommendation separates values for responsible stewardship from national policies and international cooperation. Its five principles group several ideas that Module 7 discussed separately. Different groupings explain why the counts differ.

The Organisation for Economic Co-operation and Development offers two sets of guidance.

- **Five principles** — What qualities should guide people and organizations developing or using AI?
- **Five policy recommendations** — What can governments do to create conditions for trustworthy AI?

**Agent example — An organization tests its agent for accessibility. A government funds accessibility research.**

**Discussion.** Is the list of five a replacement for the twelve principles in Module 7?

No. The course reading separates ideas such as privacy and fairness. The OECD includes both within a wider human rights principle. Compare the underlying ideas before comparing counts.

## 8. Who benefits, whose rights matter and what is disclosed?

Inclusion asks who gains access to benefits. Fairness asks whether treatment is justified. Transparency concerns what people know about the system. These questions overlap, but each calls for distinct evidence. Accessibility testing, group comparisons and explanations are examples of different checks.

| Principle | Plain meaning | General example |
|---|---|---|
| Inclusive growth, sustainable development and well-being | Share benefits widely and consider effects on society and the environment. | A public information service offers speech and text options for people with different needs. |
| Human rights, democratic values and fairness | Protect rights, privacy and equal treatment. Preserve human agency. | A hiring team checks whether comparable qualifications receive similar scores across groups. |
| Transparency and explainability | Make AI use visible and help people understand and challenge outcomes. | A course platform explains why it recommended an advanced class and lets the learner correct their profile. |

**Agent example — A study agent shows which completed courses informed its recommendation.**

**Discussion.** Can a transparent system still be unfair?

Yes. Disclosing that an algorithm ranks candidates does not correct an unjustified difference in rankings.

## 9. What happens when AI fails?

Robustness concerns behavior under changing conditions. Security addresses threats such as unauthorized access. Safety focuses on preventing harm. Accountability asks who must act and what evidence allows others to examine that action.

| Principle | Plain meaning | General example |
|---|---|---|
| Robustness, security and safety | Handle unexpected conditions, resist misuse and limit harm when something fails. | A navigation tool detects outdated road data and withdraws unsafe directions until routes are verified. |
| Accountability | People and organizations answer for the systems they develop and use according to their roles. | A service owner investigates incorrect notices, arranges corrections and records the outcome. |

**Agent example — An agent pauses when instructions conflict. The service owner investigates the incident.**

**Discussion.** What evidence would distinguish a safe response from an unexplained outage?

A record should identify the triggering condition, the protective action, who reviewed it and when the service was judged safe to resume.

## 10. How can governments support trustworthy AI?

Funding research creates knowledge. Shared infrastructure allows a wider range of participants to use it. A supportive policy environment clarifies how innovators can test and deploy responsibly. A supervised trial does not automatically waive legal obligations.

| Policy recommendation | What government can do | Illustrative public action |
|---|---|---|
| Invest in AI research and development | Support research with long-term public benefits. | Fund university studies of speech recognition for underrepresented dialects. |
| Foster an inclusive AI ecosystem | Expand access to data, infrastructure and tools with appropriate safeguards. | Offer shared computing facilities to smaller research teams. |
| Shape an enabling governance and policy environment | Make expectations clear and allow supervised experimentation. | Create a supervised trial where new services are tested under defined conditions. |

**These examples illustrate possible policy choices. The OECD does not prescribe these specific programs.**

**Discussion.** How does a research grant differ from access to shared computing?

The grant pays for an investigation. Shared computing provides infrastructure that many projects can use. One program can support both aims.

## 11. How can societies prepare for change?

These recommendations concern capabilities within societies and coordination across borders. A training program may include practical verification skills and support for career changes. Cooperation can reduce the cost of comparing evidence while allowing different legal systems.

| Policy recommendation | What government can do | Illustrative public action |
|---|---|---|
| Build human capacity and prepare for labor market change | Help people learn new skills and support workers whose tasks change. | Fund training for translators to evaluate machine translations and detect omissions. |
| Promote international cooperation | Help countries share knowledge and develop compatible approaches. | Several countries agree on common ways to report AI incidents and compare findings. |

**Agent example — A public training program teaches workers to verify an agent’s proposed actions.**

**Discussion.** Is an internal staff training rule itself a national policy?

No. It is an organizational decision. A government funding training across industries is a public policy action. Both can contribute to the same goal.

## 12. Is it a principle or a policy recommendation?

The actor alone is an imperfect guide. A ministry can use AI in its own services and also formulate national policy. Look at the purpose of the action. An organization can implement a principle through an internal policy.

| Scenario | Which idea applies? | Why? |
|---|---|---|
| A platform explains why content was recommended. | Transparency and explainability | The example describes what users learn about a particular outcome. |
| A ministry funds a public research laboratory. | Investment in research and development | The action builds research capacity across society. |
| A company names an owner for AI complaints. | Accountability | The organization assigns responsibility for responding to harm. |
| Countries share a common testing method. | International cooperation | The action helps different jurisdictions compare evidence. |

**Ask whether the example describes desired AI behavior or a public measure that supports it.**

**Discussion.** A ministry explains its automated recommendations. Which category fits?

Transparency and explainability. The ministry is acting as the user of a particular system. Funding a national program for explanation research would be a policy measure.

## 13. Why did the EU adopt an AI-specific law?

The EU sought a common legal framework for trustworthy AI while supporting innovation. A faulty industrial safety system can endanger a worker even if it detects objects without identifying anyone. Data protection alone does not address every safety problem. This helps explain why an AI-specific law and the GDPR coexist.

- **Who and when?** — The European Parliament and the Council adopted the AI Act in 2024. It entered into force on 1 August 2024.
- **What problem arose?** — AI can affect safety and fundamental rights even when personal data are absent. Different national rules could fragment the EU market.
- **What was the central idea?** — Create common EU rules. The intended use and risk help determine which safeguards apply.
- **What does timing mean?** — Entry into force established the law. Different obligations begin to apply at different times.

**Compare a spelling suggestion with a system that determines which candidates reach an interview.**

**Discussion.** Did all AI systems become subject to the same duties in August 2024?

No. The law has a phased application schedule. The relevant use, role and legal conditions determine which duties apply.

## 14. What does the EU AI Act regulate?

An organization outside the EU may still fall within scope in defined circumstances, including certain uses of output in the EU. The Act also contains exclusions, phased application dates and rules for general-purpose AI models. Check the current legal text for a real deployment.

The EU AI Act sets legal requirements for AI within its scope. Begin with three questions.

- **Scope** — Where is the system offered or used? Does the activity have a relevant EU connection?
- **Purpose** — What task does the system perform and how can its output affect people?
- **Role** — Who provides the system and who deploys it in practice?

**Agent example — Drafting a vacancy announcement and ranking applicants are different intended uses.**

**Discussion.** Can the product name alone establish legal risk?

No. Examine the intended purpose, actual workflow, affected people and statutory conditions. The same underlying model can support very different applications.

## 15. How does the intended use affect the rules?

Avoid treating these rows as four mutually exclusive legal boxes. A system may involve more than one obligation. For the prohibited example, the relevant practice involves inferring emotions from biometric data. Ordinary written feedback surveys are different.

| Type of use | Meaning | Illustrative example |
|---|---|---|
| Prohibited practices | Specific uses are forbidden when legal conditions are met. | An employer uses AI to infer emotions from facial expressions at work outside medical or safety exceptions. |
| High-risk uses | Specified uses carry enhanced safeguards. | AI ranks job applicants for selection and materially influences who advances. |
| Transparency duties | Certain interactions or outputs require disclosure. | A person chats with AI and its artificial nature is not obvious. |
| Minimal or low risk | Many ordinary uses have few AI Act duties specific to that use. | A filter sorts unwanted promotional email. |

**This is an introductory map. Transparency duties can overlap with other requirements.**

**Discussion.** Is every use of AI by an employer high risk?

No. Correcting spelling in a vacancy notice differs from scoring applicants. Classification depends on the function and relevant legal conditions.

## 16. What safeguards support high-risk uses?

Providers generally handle system design, technical documentation and applicable conformity procedures. Deployers have duties relating to use, oversight and monitoring. This summary introduces the purpose of safeguards. Detailed requirements depend on the role and system.

- **Risk and data quality** — Identify likely harms. Examine whether data are suitable for the intended population.
- **Documentation and records** — Describe intended use, limitations and tests. Keep logs that enable investigation.
- **Human oversight** — Give trained people enough information and authority to intervene.
- **Performance and security** — Check accuracy, resilience and cybersecurity. Monitor problems after deployment.

**Agent example — A reviewer must be able to challenge a ranking before an agent sends rejection messages.**

**Discussion.** Why should a deployer review a provider’s test population?

A model tested on one population may encounter different qualifications or languages locally. The local team needs evidence that the intended use fits the conditions of deployment.

## 17. Who provides a system and who uses it?

A general-purpose model is a component. A deployed system includes workflow, interface, data and permissions. Roles can overlap. Rebranding, substantial modifications or changes in intended purpose can affect legal responsibilities under specified conditions.

| Role | What the role involves | Example |
|---|---|---|
| Provider | Develops or commissions a system and supplies it or puts it into service under its own name. | A software firm supplies a recruitment ranking tool under its brand. |
| Deployer | Uses an AI system under its authority in a professional setting. | An employer uses the ranking tool to select candidates for interviews. |
| General-purpose model provider | Supplies a model capable of supporting many different tasks. | A model developer supplies the language model used in several products. |

**Agent example — The agent developer, model supplier and organization using the agent may be different parties.**

**Discussion.** Who knows whether a recommendation effectively determines the outcome?

The deploying organization can inspect its actual process. It should check whether reviewers consider other evidence and can disagree with the recommendation.

## 18. Why does a 2016 privacy law matter for AI?

The GDPR replaced the EU’s 1995 Data Protection Directive. It addressed personal data processing broadly. Consider a language platform that keeps recordings to give feedback to learners. Reusing those recordings to develop a commercial speech model raises a new question about purpose, lawful basis and what learners were told.

- **Who and when?** — The EU adopted the General Data Protection Regulation on 27 April 2016. It began applying on 25 May 2018.
- **What problem arose?** — Online services made it easier to collect and reuse personal information across borders under differing national rules.
- **What was the central idea?** — Strengthen individual rights and give organizations common rules for handling personal data across the EU.
- **Where does AI enter?** — Records collected to provide a service might later be used to train a model or predict someone’s behavior.

**An organization that holds personal data must still justify how it uses them.**

**Discussion.** Why distinguish adoption in 2016 from application in 2018?

Adoption established the text of the law. The intervening period allowed organizations to prepare before the regulation became applicable.

## 19. What does data protection add?

Personal data concern an identified or identifiable person. A name, location trail or combination of indirect identifiers may qualify. GDPR can apply to ordinary databases as well as AI. Consent is one possible legal basis among several. Accuracy, fairness, transparency and accountability also matter.

The General Data Protection Regulation governs processing of personal data within its scope.

- **Purpose and lawful basis** — State why information is needed and identify a valid legal basis.
- **Data minimization** — Collect only relevant information needed for that purpose.
- **Retention and security** — Limit storage, protect records and support applicable individual rights.

**Agent example — A public timetable agent needs a route and date. It rarely needs a passport number.**

**Discussion.** Does replacing a name with an ID always make information anonymous?

No. If someone can reasonably reconnect the ID to a person, the data may remain personal. Consider what other information is available.

## 20. When does automated decision-making need scrutiny?

GDPR generally restricts solely automated decisions with legal or similarly significant effects. Limited exceptions involve contractual necessity, authorization by law or explicit consent, subject to conditions and safeguards. A routine rubber stamp may leave the decision effectively automated. Other data protection duties still apply when this restriction does not.

Examine the actual effect of the decision and the role of human judgment.

- **Automation** — Does a person genuinely evaluate the evidence before the decision takes effect?
- **Significance** — Does the outcome have legal or similarly significant effects on the person?
- **Safeguards** — Check the legal conditions, exceptions and applicable rights to review and challenge.

**Agent example — Automatically declining a job application differs from suggesting a meeting time.**

**Discussion.** Would a reviewer who approves every suggestion in two seconds establish meaningful review?

That pattern raises doubts. Look for access to relevant evidence, adequate time, competence and authority to change the result.

## 21. Why create an AI management standard?

ISO and IEC published the first international AI management system standard. Compare two departments using the same model. One documents its decisions and the other relies on memory. A management system establishes common expectations while allowing controls to reflect each use.

- **Who and when?** — The International Organization for Standardization and the International Electrotechnical Commission published ISO/IEC 42001 in December 2023.
- **What problem arose?** — Different teams could adopt AI independently, with inconsistent approvals, records and follow-up after failures.
- **What was the central idea?** — Make AI oversight part of routine management through assigned roles, documented processes and continual improvement.
- **How is it used?** — Organizations can assess their practices against the standard and seek certification within a defined scope.

**A successful model test tells us little about who will investigate a failure six months later.**

**Discussion.** Does a management system certificate guarantee a correct prediction?

No. Certification concerns the organization’s management system within its stated scope. The quality of a particular prediction requires separate evidence.

## 22. What is an AI management system?

ISO/IEC 42001 specifies requirements for an AI management system. The plan, do, check and act cycle is a way to explain continual improvement. Certification concerns a defined management system scope. It cannot guarantee every output is accurate or every legal duty is satisfied.

An AI management system organizes how an organization sets policy and improves its AI practices.

- **Plan** — Define scope, objectives, responsibilities and risks.
- **Do** — Implement procedures, train staff and operate controls.
- **Check** — Review performance, incidents and audit findings.
- **Act** — Correct weaknesses and verify improvement.

**Agent example — Review agent permissions periodically and remove tools that are no longer needed.**

**Discussion.** What evidence would show that an incident led to improvement?

A record of the cause, an assigned corrective action, a changed procedure and a follow-up test showing the failure is less likely to recur.

## 23. What would an auditor look for?

An auditor examines evidence against criteria. Reading a policy establishes what the organization intended. Sampling records and interviewing staff helps establish what happened. One successful example cannot establish consistent operation across all uses.

| Question | Evidence | What to verify |
|---|---|---|
| Who is responsible? | Approved policy and role assignments. | Staff can identify who has authority to suspend a system. |
| What risks were considered? | Assessment and treatment decisions. | Controls address actual uses and affected groups. |
| Do safeguards operate? | A sample of review records and logs. | Required checks occurred before action was taken. |
| Did the organization learn? | Corrective actions and follow-up tests. | The same issue is less likely to recur. |

**Agent example — Compare the tools an agent can actually access with its approved permissions.**

**Discussion.** What would you do if a policy required approval but the logs showed none?

Investigate whether approvals occurred elsewhere, whether logging failed or whether staff bypassed review. The missing record warrants investigation before drawing a conclusion.

## 24. Why create a framework for AI risk?

NIST developed the framework with input from industry, academia, government and civil society under the US National AI Initiative Act of 2020. A common vocabulary lets technical staff, service owners and people affected by a system discuss the same potential harm. The framework does not prescribe one acceptable error rate for every use.

- **Who and when?** — The US National Institute of Standards and Technology released the AI Risk Management Framework 1.0 in January 2023.
- **What problem arose?** — Teams could measure technical accuracy yet overlook harms to people, organizations and communities.
- **What was the central idea?** — Give teams a shared way to describe risks, evaluate evidence and choose how to respond throughout the AI lifecycle.
- **How is it used?** — Organizations adapt the voluntary framework to their goals, resources and the consequences of errors.

**A captioning system may score highly while omitting one word that reverses a safety warning.**

**Discussion.** Why would the same error rate matter differently in two applications?

A typo in a film subtitle may cause brief confusion. Omitting a warning in a safety demonstration could lead to injury. Context changes the response that is justified.

## 25. How can teams manage AI risk?

These functions organize work and can be revisited in any order as context changes. A new complaint can reveal a previously missed harm. The team then updates its understanding, measures frequency and decides what action is justified.

The US National Institute of Standards and Technology offers a voluntary AI Risk Management Framework.

- **Govern** — Set responsibilities, policies and acceptable risk limits.
- **Map** — Identify the context, affected people and potential harms.
- **Measure** — Evaluate risk using tests, observations and feedback.
- **Manage** — Prioritize responses, act and check remaining risk.

**Govern applies across the other functions. Teams revisit them as evidence changes.**

**Discussion.** What is the difference between measuring risk and managing it?

Measuring estimates the problem. Managing involves choosing and implementing a response, such as limiting use until performance improves.

## 26. What makes AI trustworthy?

The table groups NIST characteristics for discussion. Explainability and interpretability concern how a system works and how people make sense of its outputs. Properties may conflict. Detailed records can help accountability while increasing exposure of personal information.

| Quality | Question to investigate | Possible evidence |
|---|---|---|
| Validity and reliability | Does it perform the intended task consistently? | Representative test results across different conditions. |
| Safety, security and resilience | Can it limit harm and recover from disruption? | Failure simulations and recovery tests. |
| Accountability, transparency and explainability | Can people understand results and identify responsibility? | User explanations, decision records and assigned owners. |
| Privacy and fairness | Does it protect data and address harmful bias? | Data reviews and error comparisons across affected groups. |

**Agent example — Check whether the agent cites a valid source and respects access permissions.**

**Discussion.** How might a team balance accountability and privacy?

Record the decision, justification and minimum necessary identifiers. Restrict access, set retention limits and check that reviewers can reconstruct the event.

## 27. What if automatic captions omit safety warnings?

Average word accuracy may hide the loss of a single critical word such as “never.” Evaluate the preservation of safety instructions and include users who depend on captions. Review whether the response actually reduces missed warnings.

| Function | Action | Evidence or decision |
|---|---|---|
| Govern | Assign a publication owner and require verification of warnings. | A written release rule and authority to pause publication. |
| Map | Identify viewers who depend on captions and the harm from missing a warning. | Examples of omitted warnings in noisy recordings. |
| Measure | Compare captions with verified transcripts across recording conditions. | A count of missing or altered warnings by condition. |
| Manage | Require manual checks for affected recordings and retest after changes. | Documented corrections and a decision about resuming automation. |

**Agent example — A publishing agent holds a video until a reviewer confirms the warning is present.**

**Discussion.** If 99% of words are correct, what remains unknown?

Which words were missed, how the meaning changed and who was affected. A high aggregate score can coexist with serious harm.

## 28. Which source helps answer each question?

An organization may consult several sources at once. Start by describing the activity, location, affected people, data and decision. Identify applicable obligations, then choose an appropriate way to organize and test safeguards. Module 9 explores management systems in greater depth.

| Question | Source | Reason |
|---|---|---|
| What values should guide AI? | OECD AI Principles | Describe goals and public policy directions. |
| Which laws may apply? | EU AI Act and GDPR | Address AI uses and personal data processing respectively. |
| How do we organize ongoing oversight? | ISO/IEC 42001 | Specifies requirements for a management system. |
| How do we investigate a concrete risk? | NIST AI RMF | Organizes risk identification, evaluation and response. |

**Agent example — A single agent may raise questions about rights, lawful use, oversight and risk.**

**Discussion.** What should you remember if the names are confusing?

Ask what question you need to answer. Values, legal duties, organizational arrangements and risk analysis serve distinct purposes.

## References

- [OECD AI Principles](https://www.oecd.org/en/topics/sub-issues/ai-principles.html)

- [EU AI Act](https://eur-lex.europa.eu/eli/reg/2024/1689/oj)

- [General Data Protection Regulation (GDPR)](https://eur-lex.europa.eu/eli/reg/2016/679/oj)

- [ISO/IEC 42001](https://www.iso.org/standard/42001)

- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)
