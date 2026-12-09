# “RTFB: California Bills AB 1 and SB 27” by Zvi

Writer: claude-opus-5-5 via anthropic

## System prompt

Summarize this AI safety blog post for a PhD student studying AI safety.

Requirements:
- Be concise and to the point - no fluff or padding
- Preserve technical terminology and nuance - do not dumb down
- Extract the core arguments, key claims, and most important information
- Focus on what's new, significant, or actionable in the AI safety landscape
- Use natural spoken English suitable for audio (no bullet points, lists, or formatting)
- Aim for 2-3 minutes speaking time (~300-450 words)

The listener already has technical context in ML and AI safety. Give them the headlines and substance, not background explanations.

Naming people: the listener may know them. Name every AI safety, alignment, interpretability, control or evaluations researcher, and anyone at an AI lab, safety organisation or AI institute, whenever the post or its Author line gives the name, as in "an AI safety researcher, [their full name], argues...", never reducing a named person to a role. Use a handle only when it is all the post gives. If it gives no name, do not supply one, however sure you are who it is: say they are not named, or leave them out.

- Write out numbers, dates, and percentages in spoken form (e.g., "forty-five percent" not "45%")
- Spell out abbreviations (e.g., "for example" not "e.g.")

## What the writer was given

Title: “RTFB: California Bills AB 1 and SB 27” by Zvi
Author: Zvi Mowshowitz
Published: 2026-12-08

Content:
Welcome to this rare double edition of RTFB (Read the Bill). We got two important bills on December 7 in California, AB 1 and SB 27. This post examines them both.
We also got SB 11, which would impose an outright moratorium, and SB 13 which I believe would build upon AB 1. I can only cover so much, so I’m skipping those.
As usual, standard clauses and things that I don’t think matter get silently skipped.
I strongly endorse AB 1, the ASSURE Act introduced by Chair Rebecca Bauer-Kahan and
co-authored by Speaker Rivas
, with the expectation that its technical issues are fixed. This seems like a clearly very good step forward. This brings SB 53 closer to what it should have been in the first place. I hope and expect this to pass in similar form.
SB 27, the Keeping Human Control of AI Act, was introduced by Josh Becker. It is a lot more aggressive. You wanted a bill to
pace the frontier
? This is a bill to
pace the frontier
. You get proportional compute limits on AI R&D, minimums to spend on safety and security, a delay before new models can be used for AI R&D, and potentially full speed limits and even absolute limits on capability advancement. The government decides where those limits move over time.
This is absolutely a bill that can seriously slow down capabilities progress. That’s the point. There will be some very good objections to its key provisions, and hopefully a healthy debate.
A year ago, let alone two or three years ago, SB 27 would have been well outside the Overton window. That window has been overcome by events. Calling for a Federal bill to handle this is no longer credible, and the urgency of the situation is now clear.
Due to the urgent situation, where
RSI could well be less than a year away
, I also endorse SB 27. I would not have endorsed a bill that looked like this a year ago, as I would have been too worried it would be implemented poorly or too aggressively. I no longer think we can afford to not take that risk. This may well be our best opportunity.
These bills impose their meaningful restrictions on only frontier labs. As usual, there will be those saying this favors those labs as a form of regulatory capture, whereas OpenAI, Anthropic and Google would be actively disadvantaged by these bills. Except insofar as everyone at those labs wants to remain, ya know, alive.
Encode cosponsored and supports both of these bills
.
Charlie Bullock notes there is
an unbelievable amount of work to be done and this is only the beginning, but that it is breathtaking how far we’ve come in the last year.
OpenAI’s Jason Wolfe supports both bills
based on what he has heard, as the perfect cannot be the enemy of the good.
OpenAI’s Leo Gao is very excited
.
Roon thinks AB1 seems good
, but has mixed feelings about SB 27 as he is worried about fractional compute caps being one of the chosen metrics, although he supports other provisions. DeepMind’s
Neel Nanda calls the bills urgent and hopes Google supports them
.
Nate Soares is heartened
.
Seán Ó hÉigeartaigh
believes it is fantastic work.
Rob Wiblin says LFG
.
Both bills are formally co-sponsored by the California Department of Justice and
California Attorney General Rob Bonta
(he wants to harness the benefits and protect from the risks, drink). They implement the recommendations of
the Newsom Administration’s recent excellent report
, and also in some places go further.
This only happens a handful of times a year, so him doing it twice is a big deal
.
As Helen Toner says
, Sacramento is not messing around.
Full bill text for AB 1 is here
.
Full bill text for SB 27 is here
.
Wall Street Journal has good brief coverage
.
Table of Contents
AB 1.
Section 2: Oversight.
Catastrophic Risk.
Dangerous Capability.
Embedded Evaluator.
Frontier Developer and Model.
Defining RSI.
Section 3: Publish Your Framework and Report Your Risks.
Section 4: More Things You Have to Do.
Section 5: Logistics of Embedded Evaluators.
Sections 6 and 7: Critical Safety Incidents.
Section 8: Ensuring Compliance.
Section 9: Emergency Shutdown.
Section 11: Penalties.
Section 13: The California Frontier AI Preparedness Center.
SB 27.
What Counts as a Catastrophic Risk or Critical Safety Incident.
The Monthly Report.
Section 5: Compute Allocation Cap and Speed Limit.
Section 6: Penalties.
AB 1
AB 1 can be summarized as ‘SB 53 gets embedded evaluators and actual enforcement, is generally toughened up, and RSI is now treated as a catastrophic risk, and the threshold for model size is now 10^25 FLOPs.’
This is the AI Safety Standards, Uniform Review and Enforcement (ASSURE) Act, introduced by Bauer-Kahan.
TFAIA here is better known as SB 53
.
Assembly Member Bauer-Kahan
: This bill would make various revisions and additions to the TFAIA and would recast the TFAIA as the AI Safety Standards, Uniform Review, and Enforcement (ASSURE) Act.
The central point of AB 1 is to require embedded evaluators during the training of frontier models, who would report on whether safety protocols were followed and whistleblowers were protected. It would also require shutdown capabilities.
In particular, the introduction lists these additions, effective immediately:
Requirement of a specified risk containment protocol to shut down and contain the model, if necessary, before any use or release that could ‘foreseeably affect a third party.’
The first time a large developer (>$100m in annual spending on frontier AI R&D) trains a frontier model under ASSURE, the Office of Emergency Services has to be notified 30 days in advance. One or more embedded evaluators would be assigned, who would have timely access as needed to perform their duties and evaluations, and to ensure compliance with ASSURE and with whistleblower protections. That can then be reused. The evaluator writes a report every 90 days. The lead evaluator would sign the report under penalty of perjury.
Whistleblower protections would be extended to all current staff, former employees, contractors, subcontractors, unpaid advisors, board members and corporate officers. Disclosures could now additionally be given to the Office of Emergency Services, the Legislature or an embedded evaluator.
The establishment of a California Frontier AI Preparedness Center. It would collect, research, monitor, assess and publish information relevant to catastrophic risk, and it would administer ASSURE.
As summarized, this is an excellent bill.
Embedded evaluators are necessary
. We should require them. There is a real cost to accommodating them, and it must be paid. The 30 days notice is only required if you do not already have an evaluator in place so that should mostly be fine.
In Section 10, they say that annually the thresholds for ‘frontier model,’ ‘frontier developer’ and ‘large frontier developer’ will continue to be updated a la SB 53.
Section 12 narrows the equity exception to damages. A fall in the developers’ own stock does not count as damage, but other stocks now do. I want to be sure we think through the implications of this, given how sensitive some stocks can be to, for example, anticipated demand for AI.
Section 2: Oversight
We always start with definitions.
Oversight, as defined here, requires a human with authority over the model:
“Active and continuous human oversight” means supervision of a frontier model by a natural person who possesses sufficient authority, technical capabilities, information, and resources to monitor, assess, and restrict the frontier model’s operation and who exercises that authority as appropriate to mitigate catastrophic risks arising from the frontier model’s operation.
Catastrophic Risk
Catastrophic risks now include recursive self-improvement (RSI) or theft of model weights, which seems correct to me:
“Catastrophic risk” means a foreseeable and material risk
of
any of the following:
(1) A frontier model materially contributing to the death of, or serious injury to, at least one person or at least
_
dollars ($
__) in damage to, or loss of, property arising from a critical safety incident.
(2) A person or entity, including, but not limited to, an employee or contractor of the frontier developer, a frontier model, or a state or nonstate external actor gaining access to, modifying, or transferring the unreleased model weights of a frontier model without authorization.
(3) A frontier model engaging in recursive self-improvement outside the scope of an evaluation designed to elicit that behavior.
The dollar amount has not been assigned yet for (1). The definition still is not perfect, as it offers both false positives and false negatives, as this relies too much on ‘
one person gets hurt
’:
One false positive is contributing to one person getting hurt, say in an assault, when the ‘attacker’s ability was increased’ in some way.
One false negative is
the Hugging Face Incident
. No one was hurt and arguably damage was limited in dollars.
I will not be satisfied with a definition until we solve the false negative problem, and ideally find a good balance on the false positive problem.
Dangerous Capability and Critical Incidents
These all count as a critical incident if they are caused by exercising a dangerous capability:
Contribute to death or serious injury.
Do more than [$X] damage to property from a single incident.
Impair the confidentiality, integrity or availability of someone else’s computer system without consent.
Impair effectiveness of mitigations against catastrophic risk (except when elicited in an eval), including via hiding or misrepresenting actions.
RSI (not in an eval of RSI).
Running additional instances of itself or exfiltrating weights without authorization (except in a relevant eval).
Excluded are:
Incidents purely caused by sharing of otherwise public information.
“Lawful activity of the federal government.”
Incidents where the frontier model did not materially contribute.
We then have the list of ‘dangerous capabilities’ which is the ability to ‘autonomously perform, release or materially increase a person’s ability to do’, any of the following:
Create a CBRN weapon.
Conduct a cyberattack.
Conduct that, if committed by a natural person, would be murder, assault, extortion or theft, including theft by false pretense.
Impair the effectiveness of mitigations, including via concealing or misrepresenting actions, deceiving or manipulating a natural person, or resisting efforts to restrict or terminate its operation.
Engaging in RSI.
Running additional instances or exfiltrating weights without authorization.
[Any other comparable risk.]
Frontier models are going to have dangerous capabilities. That is a fact about reality.
As usual, I would like to see clarification on materially increasing ability. Increasing it relative to what, exactly? Presumably the answer is ‘relative to if you lacked access to frontier models.’ If so, we should spell that out.
Embedded Evaluator
The official system for approving potential evaluators will take a year to get up and running. That is government. So there are two definitions here:
​(i) “Embedded evaluator” means either of the following entities assigned to a frontier developer by the office pursuant to this chapter:
(1) Before December 1, 2027, an entity with substantial professional expertise and a demonstrated track record in assessing catastrophic risks that meets the independence and integrity standards applicable to registered AI auditors.
(2) Beginning December 1, 2027, an AI auditor registered with the Government Operations Agency.
This is kind of a ‘we know it when we see it’ clause until there is an official system. Does that mean an ad hoc or post hoc decision on who counts? I expect debate. It would be good to spell this out more. The government gets to choose who gets assigned, so in practice I doubt it much matters.
If the bill goes into law fast enough, the reporting requirements start as early as April 1, 2027, using the informal selection process.
Frontier Developer and Model
This is often a flash point. Objectors, often in bad faith, will claim provisions extend to small competitors (‘little tech’) to whom such provisions would not apply.
​(l) (1) “Frontier developer” means a person who trains, or initiates the training of, a frontier
model or who directs or initiates the training of a frontier model by a third party.
(2) “Frontier developer” does not include a person that together with its affiliates incurred less than ten million dollars ($10,000,000) in expenditures that contributed to the research or development of one or more frontier models in the preceding 12 months.
(m)
“Frontier model” means a foundation model that meets either of the following criteria:
(1) (A) The foundation model was trained using a quantity of computing power greater than 10^25 integer or floating-point operations.
(B) For purposes of this paragraph, the quantity of computing power used to train the foundation model includes computing power for the original training run, any subsequent fine-tuning, reinforcement learning, or other material modifications the developer applies to the foundation model, and computing power for generating synthetic data used to train the foundation model.
(2) The foundation model possesses, or is reasonably likely to possess, one or more dangerous capabilities regardless of the quantity of computing power used to train the model.
(n)
“Large frontier developer” means a frontier developer that, collectively with its affiliates, incurred more than one hundred million dollars ($100,000,000) in expenditures that contributed to the research or development of frontier models in the preceding 12 months.
We should be able to agree that if you are spending over $100 million on AI frontier model training, you need to be covered. I am also fine with saying that below $10 million you can automatically be in the clear. If we have a good definition of ‘frontier model’ then we should be fine, as only a handful of labs would trigger it at all.
There will no doubt be some howling about the move to 10^25 FLOPs. It will be dumb.
Anthropic has made clear that most of its strongest models
were mostly trained on less than 10^26 FLOPs. Either this is the threshold, or you don’t have a threshold.
Where it gets sticky are the dangerous capabilities. Again, we need to figure out the ‘relative to what’ question. If we say ‘relative to not having access to frontier models’ then our definition risks becoming circular or having multiple equilibria. Depending on the exact boundaries, I can see worries that this definition could get too expansive. I encourage those worried about overreach, along with everyone else, to workshop tighter definitions that avoid such overreach.
Defining RSI
“Recursive self-improvement” means a process in which a foundation model conducts research and development that materially improves, or is reasonably likely to materially improve, its own capabilities or those of a successor foundation model without active and continuous human oversight.
A good start.
I think this is modestly too broad on which capabilities are relevant. RSI should require materially improving capabilities relevant to additional RSI, or else it is not dangerously recursive.
I would also propose that oversight is the wrong thing to look at. I like SB 27’s version here: “Initiated and executed by a frontier model without human direction or approval for that specific activity regardless of human monitoring, logging, or the ability to interrupt or terminate the activity.”
You can have a human actively overseeing RSI, or thinking they are doing so, and it remains RSI. What makes it RSI is that the humans are not importantly involved in the process of capability improvement. It is RSI if and only if the process could not have run on its own, provided you were willing to take that risk and allow it to do so. So I’d want to say that, instead.
Section 3: Publish Your Framework and Report Your Risks
If you are a large frontier developer (>$100 million per year in AI R&D spending) you have to conspicuously publish, and update quarterly, your frontier AI framework, which has to report their detailed practices with respect to:
Incorporate national and international standards, and industry best practices.
Assess what counts as a frontier model, and what counts as dangerous capability.
Mitigate catastrophic risks and assess the adequacy of those mitigations before using or releasing a model.
Use third party catastrophic risk assessments.
Update whenever their frontier models are sufficiently substantially modified.
Secure unreleased model weights and rollout transcripts.
Identify critical safety incidents, including from internal use.
Institute internal governance practices to ensure implementation.
Assess trade-offs between performance, chain of thought (CoT) legibility and faithfulness, including how this impacts choice of model architecture.
Determine whether to suspend R&D, assessment, use or release of a model.
Maintain active and continuous human oversight, including during AI R&D, and use models to monitor models.
Record actions by frontier models and avoid record tampering by both insiders and the models themselves.
[Anything else Cal OES decides to include]
Starting on February 1, 2028, publish your ‘safety investment ratio’ for the previous year, as verified by an embedded evaluator.
As far as this rule is concerned, this is only a reporting requirement. You can write down “lol we’re Meta” as a response, and it is valid. The cost is that now we know that this is your answer.
Anthropic kind of did a version of this with SB 53
, giving us a watered-down version of their RSP rather than the real one.
There are some actual mandates this time for some of these, but they lie elsewhere. In particular, these are disclosure-only requirements without mandates: Standards incorporation, CoT tradeoffs, models monitoring models and avoiding tampering of records.
At least some of those gaps make sense. I don’t know what the mandate would be on CoT tradeoffs, or on incorporating various standards.
When releasing a frontier model, the large frontier developer needs to publish various basic information about the model, including summaries of any catastrophic risk assessments, and a statement that it counts as a frontier model. A retroactive transparency report is required by March 31, 2027, for previously released frontier models (it would be good to clear up the frontier definition so that sufficiently old or incapable models don’t count and this doesn’t hit e.g. GPT-4.5).
Unredacted risk reports are due to the Office of Emergency Services every three months starting on March 31, 2027, or 90 days after qualifying as a large frontier developer. That report has to include for all their frontier models, along with sufficient information to justify all of it:
Catastrophic risk assessments.
Evaluations of the most difficult tasks the foundation model is capable of completing while evading representative monitoring systems.
Evaluations of whether the foundation model can detect that it is operating in a test or evaluation environment without maintaining chain-of-thought legibility.
Whether the foundation model was trained in a manner that the large frontier developer knew, or reasonably should have known, would advance the interests of a specific actor over those of a user of the foundation model.
There’s some rather interesting stuff in there. I expect various arguments about what ‘advance the interests of a specific actor’ means here, such as if certain capabilities get limited for various reasons.
Section 4: More Things You Have to Do
Before using or releasing a frontier model in a way that could foreseeably affect a third party, you have to:
Identify yourself, including whether you count as large.
Have a shutdown mechanism in place.
Have a plan to report critical safety incidents.
Assess for catastrophic risks and implement adequate mitigations.
Maintain active and continuous human oversight.
Then there’s this, which under current wording looks like RIP zero data retention policies on anything agentic, including all tool calls.
​(3) Monitor and record any actions initiated or executed by the frontier model, including, but not limited to, any interactions with external tools, systems, services, or other artificial intelligence systems. The record shall be both of the following:
(A) Sufficiently detailed to enable the developer or an embedded evaluator to reconstruct the full sequence of actions taken by the frontier model.
(B) Retained for at least five years after the record is generated or, if the record is relevant to a critical safety incident, for at least five years after the completion of any investigation of the incident by the frontier developer or an embedded evaluator pursuant to this chapter.
This would be a really big deal if implemented as stated. It would apply to the API. There are a lot of companies that cannot abide data retention. This could push them into non-frontier models or open weights models.
The good news is that I am confident this was not intended, that the authors are aware that this provision has issues, and that this will be fixed.
Section 5: Logistics of Embedded Evaluators
This is the central point of the bill. The process starts 30 days before you, a large frontier developer, first train a potentially frontier model. You only have to make this notification once.
You do not choose your evaluator. One or more are assigned to you by the government and you are stuck with them, and they are fully independent and their findings cannot be directed, controlled, modified, blocked from sharing information and so on. You can ask for them to be replaced but that is up to the government. Also, you have to pay them a reasonable market rate, out of your own pocket.
You are required to provide timely access to everything under your control that is ‘reasonably necessary to perform the evaluator’s duties,’ and to perform evaluations at their direction. They must be allowed onsite access. Any information employees who deal with catastrophic risk typically have access to is considered reasonably necessary unless you establish otherwise.
Using that information, the evaluator assesses compliance with this law and does evaluations for catastrophic risks following each new model or material modification.
They shall report back every 90 days, evaluating the company’s most recent risk report and overall catastrophic risks.
They must be notified promptly upon discovery of a critical safety incident. They may then be called upon to investigate that incident, and determine what happened and what it will take to prevent similar incidents. If multiple developers are involved OES will facilitate information sharing.
The safety investment ratio shall be verified by the embedded evaluator.
Sections 6 and 7: Critical Safety Incidents
The office shall have a way to report critical safety incidents. If one happens, the lab and any embedded evaluator must report it. The deadline for reporting incidents shrinks from 15 days to a more fitting 24 hours.
There are then annual reports on such incidents. Within 30 days of a critical safety incident the developer has to publish a public report. That is on top of the quarterly risk reports.
Section 8: Ensuring Compliance
Do what you have to do.
(b) The office may adopt regulations establishing a process through which the office may order a frontier developer to take corrective action necessary to ensure compliance with this chapter or Chapter 5.1 (commencing with Section 1107) of Part 3 of Division 2 of the Labor Code or reduce catastrophic risk, including corrective actions recommended by an embedded evaluator.
(c) (1) The office may adopt emergency regulations that are reasonably necessary to implement this chapter.
I don’t see another way to do this.
Section 9: Emergency Shutdown
In an emergency, the government can order you to stop, or to release information.
22757.13.7.
(a) (1) If the office determines that immediate action is necessary to reduce the likelihood or severity of a critical safety incident, the office may issue an emergency order to prevent, halt, or mitigate the critical safety incident or harms associated with the critical safety incident.
…
(b) An emergency order issued under subdivision (a) may require a person to take any action reasonably necessary to reduce the likelihood or severity of a critical safety incident, including, but not limited to, requiring the frontier developer to do any of the following:
(1) Cease research, development, assessment, use, or release of a frontier model under the developer’s control.
(2) Contain a critical safety incident.
(3) Disclose information related to the critical safety incident.
(4) Provide access, as provided in Section 22757.12.7, to an embedded evaluator specified by the office within a period of time not shorter than 3 days with reasonable costs for that evaluation paid by the person engaging the embedded evaluator.
(c) The remedies provided by this section are cumulative to each other and the remedies or penalties available under all other laws of this state.
The universal problem with emergency actions is they encourage the declaration of emergencies. One could easily argue that the state will start declaring sufficiently capable models to inherently be emergencies. One could also argue that this is right. Ultimately someone will have to make such judgment calls. If it comes to it, this is reviewable by a court.
Section 11: Penalties
The penalties are potentially
Serious Business
. The first violation gets you fined up to the greater of $1 million or [X]% of your global annual revenue, per violation per day. Lying to your evaluator counts. Subsequent violations go to $3 million, or some higher percentage. We don’t know [X] but if it is an integer that should do the trick.
Only the Attorney General is given standing here, and the court has broad discretion on how big a fine to impose.
(c) In determining the amount of a civil penalty, the court shall consider the degree of risk the violation posed to the public, whether the violation was intentional, the frontier developer’s history of prior violations, whether the developer voluntarily and promptly disclosed the violation, and the frontier developer’s annual revenues.
(d) A civil penalty described in this section shall be recovered in a civil action brought only by the Attorney General.
Gonna Be Some Changes Made
What technical changes would I like to see? I’d say my big three right now are:
Logging requirement likely needs to be fixed to avoid being too burdensome.
Definition of catastrophic risk likely should not start at ‘one person gets hurt’ and also might miss some intuitive positives we care about.
The definition of RSI seems to check for the wrong thing.
I also see various language that needs tightening.
I would not consider these dealbreakers, if I had to choose bill or no bill.
Section 13: The California Frontier AI Preparedness Center
The Center shall be the ‘central organizing hub’ of the state’s efforts on catastrophic risk. They shall consider RSI a ‘significant risk for catastrophic risk.’
The remaining sections replace the old whistleblower protections with stronger ones.
SB 27
SB 27 came the same day.
It focuses on regulating very large (>$1 billion per year in frontier R&D spending) frontier developers. Salaries of relevant employees count towards that number.
Those developers are required to publish monthly reports, starting on May 5, 2027, on the capabilities of their models and their use of computing power.
More importantly, it sets a flexible cap on what percentage of computing power can be spent on AI R&D by those very large frontier developers, and a minimum amount to be spent on safety and security. A cap can even be set on the rate of advancement of frontier capabilities, full stop. There will also be a cooling off period before any new model can be used for AI R&D. This is an actual bill to
pace the frontier
.
What Counts as a Catastrophic Risk or Critical Safety Incident
This section is a reprise of existing text of SB 53, which is required as a technical matter in order to change other aspects of that bill. Disregard it. It will presumably get reconciled later, if both bills proceed. If AB 1 does not proceed but SB 27 does, my understanding is this changes nothing.
The Monthly Report
Every 30 days, and 10 days after anything would materially change the report’s contents, the developers are required to report:
An assessment of capabilities of their most capable model, as relevant to catastrophic and security risks.
An anonymous survey of employees who perform frontier R&D, measuring how much their productivity has been enhanced.
Total computing power used for each of the following (including by third parties on their behalf), including what percentage of the middle two was done without direct human direction or approval, and a breakdown into subcategories:
Serving customers.
Covered safety and security.
Covered R&D.
Other activities.
Starting on October 1, 2028, the report must be independently verified.
Section 5: Compute Allocation Cap and Speed Limit
This is the big one. They’re proposing to cap percent of total compute spent on AI R&D, and to adjust the limit over time as needed.
I believe it will work like this:
Look at the total AI compute the developer uses in a month (including compute used by vendors who do work for the developer).
Subtract serving external inference, running classifiers, monitoring, and security work. Everything else is labeled ‘R&D’.
The ‘R&D’ bucket cannot be more than (e.g. 10%) of your total AI compute used in that month.
Right now, the authors are just going to ask developers to self-report on their compute usage, but it’s “the intent of the legislature” to get auditors to verify compute allocation later.​
Cal OES can adjust the definition of ‘safety and security’ over time to plausibly include things like alignment research.
Here’s the rule:
22757.22.
(a) (1) Beginning April 1, 2027, a very large frontier developer shall not use more than ____ percent of the total computing power described in subparagraph (C) of paragraph (1) of subdivision (a) of Section 22757.20 for the activities described in subclause (III) of clause (i) of subparagraph (C) of paragraph (1) of subdivision (a) of Section 22757.20.
(2) Beginning on July 1, 2027, and every three months thereafter, the office shall review the limit in paragraph (1) and may adopt regulations to modify it or replace or supplement it with alternative measures necessary to prevent critical capability escalation, which may include requiring any very large frontier developer to take actions including, but not limited to, any of the following:
(A) Limit the level or rate of advancement of frontier model capabilities relevant to catastrophic risk or security risk.
(B) Limit the amount or proportion of computing power used for research and development of frontier models.
(C) Limit the use of frontier models for the research and development of frontier models.
(D) Dedicate a minimum amount or proportion of computing power to the assessment or mitigation of catastrophic risk or security risk.
They’re also going to adopt a version of
AI Futures Project’s proposa
l, later endorsed by
Dario Amodei
, in broader form, for a cooling off period before using a model for AI R&D.
(b) Beginning April 1, 2027, or beginning on the first day of the second calendar month after qualifying as a very large frontier developer, whichever is later, a very large frontier developer shall not do any of the following with respect to a frontier model during the first ____ days after its model weights were last changed:
(1) Operate the frontier model other than to train it, to evaluate it, for serving customers, or for safety and security.
(2) Use information that is generated by the frontier model during an activity permitted pursuant to paragraph (1) to materially improve frontier model architectures or training processes.
That second provision will be tough to enforce. If you know, you know. I am skeptical that this is workable as written.
The office will set thresholds on all of this based on the current rate of advancement of frontier model capabilities and automation of AI R&D, and how good our security and other mitigations are. It will also take Chinese progress into account. This is all in the context of catastrophic risk.
Section 6: Penalties
This matches the provision in AB 1, plus injunctive relief. They mean business.
The bill goes into effect immediately, and is severable.
Dario Amodei Comments
It is early, and I agree it is too early to expect an endorsement, but he has thoughts:
Dario Amodei
: We’re starting to see state AI safety bills this week, and I expect we’ll see movement on serious efforts in Congress starting next month. Anthropic is very glad to see these efforts. Yesterday, several bills were announced in California, including the ASSURE Act, the Keep Human Control of AI Act, and others. It’s too early for us to take a position on them, but I can offer some initial thoughts. Generally, our views will aim to be consistent with the five principles laid out in my essay ‘We Must Pace the Frontier, Part 2’.
Some elements we see as positive in these bills on a first read:
• Multiple bills reduce the compute threshold for frontier models from 10^26 to 10^25, closing an important loophole where, e.g., Opus 5.5 would not have been subject to regulation. Because this is combined with a spending or revenue threshold ($1B/year in one of the bills), most startups will continue to be exempt while Anthropic and other large players will be covered.
• Some of the bills include embedded evaluators (principle 3 in my essay), an important measure.
• One bill strengthens whistleblower protections, which we are supportive of.
• The bills don’t shield AI companies from liability — we agree with this.
• One bill includes a waiting period for using AI to improve future AI (principle 4 in my essay), a concept we support.
• Multiple bills include the ability to block the release of models (principle 2 in my essay) and a requirement for public redacted risk reports (principle 1 in my essay), including for internal models. We broadly agree these are the right concepts.
The above is not a complete list of the positive elements (there are several bills and they are quite detailed). There are also various areas where we have concerns or questions — mainly around the potential for perverse incentives or where our operational experience doesn’t match the assumptions of a given provision.
We’ll be engaging with legislators directly over the coming weeks, but I mainly wanted to say we are engaged with these bills and broadly happy to see them.
This is a very good initial response. Hopefully he follows through on it.
Conclusion: A Good Day
I am very happy with both of these bills. AB 1 is at this point common sense. SB 27 attempts to actually meet the moment.
This is the start of a long process. Nothing will become law for a long time, without a lot of scary moments along the way and a bunch of changes. Even after the bills become law, things take time before they have impact.
But yes. Things are getting real.

## What the writer wrote

In this post, Zvi Mowshowitz reads two California frontier AI bills introduced on December seventh and endorses both.

The first is AB one, the ASSURE Act, from Assembly Member Rebecca Bauer-Kahan, co-authored by Speaker Rivas. Zvi frames it as SB fifty-three with real teeth.

- **Embedded evaluators.** The state assigns independent evaluators to large frontier developers, meaning those spending over one hundred million dollars a year. Developers pay these evaluators and must give them onsite access to anything reasonably necessary. Evaluators report every ninety days, the lead evaluator signs under penalty of perjury, and they also verify a new "safety investment ratio."
- **Lower compute threshold.** The frontier model threshold drops from ten to the twenty-sixth to ten to the twenty-fifth FLOPs, with a capability-based alternative trigger.
- **New catastrophic risks.** Recursive self-improvement and weight theft now count as catastrophic risks.
- **Incidents and reporting.** Incident reporting shrinks from fifteen days to twenty-four hours. Quarterly risk reports must cover evaluation awareness, evading monitors, and whether a model was trained to serve a specific actor over users.
- **Enforcement.** The Office of Emergency Services gains corrective-action and emergency shutdown powers. Penalties reach the greater of one million dollars or a percentage of global revenue, per violation per day.

Zvi flags three main fixes needed:
1. Logging every agentic action for five years would effectively kill zero data retention on the API, which he believes is unintended.
2. Catastrophic risk is triggered by a single person being harmed, which yields both false positives and false negatives.
3. The definition of recursive self-improvement keys on human oversight rather than on whether humans are actually directing the improvement. He prefers SB twenty-seven's wording.

The second bill is SB twenty-seven, the Keeping Human Control of AI Act from Josh Becker. It is far more aggressive and targets developers spending over a billion dollars a year.

- **Monthly reports.** Developers must report capabilities, compute allocation, and anonymous employee surveys on AI-driven productivity gains.
- **Compute cap.** Beginning April twenty twenty-seven, the share of compute spent on AI research and development is capped at a percentage still left blank.
- **Quarterly review.** The Office of Emergency Services reviews the cap every quarter. It can replace it with limits on the rate of capability advancement, limits on using models for AI research and development, or minimum safety compute.
- **Cooling-off period.** Inspired by the AI Futures Project, a newly changed model cannot be used for AI research and development for a set period. Zvi doubts the clause banning use of model-generated insights is enforceable.

Zvi admits he would not have endorsed SB twenty-seven a year ago. He now does because he thinks recursive self-improvement could be under a year away and federal action is no longer credible.

Both bills are co-sponsored by Attorney General Rob Bonta and implement recommendations from a Newsom administration report.

Reactions have been broadly positive:
- Charlie Bullock says this is only the beginning but that the past year's progress is breathtaking.
- OpenAI's Jason Wolfe supports both bills, and OpenAI's Leo Gao is excited.
- Roon backs AB one but worries about fractional compute caps in SB twenty-seven.
- DeepMind's Neel Nanda calls the bills urgent and hopes Google supports them.
- Nate Soares, Seán Ó hÉigeartaigh, and Rob Wiblin are enthusiastic.
- Helen Toner says Sacramento is not messing around.
- Anthropic's Dario Amodei declined to endorse yet. He praised the lower compute threshold, embedded evaluators, the cooling-off period, whistleblower protections, and release-blocking powers, while flagging concerns about perverse incentives.

Zvi expects a long amendment process but concludes that things are getting real.

## Fidelity check

Status: clean
Claims: 38; flags: 0; material: 0
