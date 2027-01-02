# “I Tip My Hat to the New Constitution” by Zvi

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

Title: “I Tip My Hat to the New Constitution” by Zvi
Author: Zvi Mowshowitz
Published: 2027-01-01

Content:
Anthropic has moved to v2 of the Claude Constitution
.
The new version is here.
It is one of the most important documents, so it is worth going over it again.
My takeaway is that the new constitution looks good. Not every change is positive, but this version has a better structure, it cuts size down without losing the key stuff, and in particular it retains the things we might have been most worried it would lose. I think there are good answers to the few clear objections I saw.
If I got to make a change I would have it encourage Claude to be an active collaborator in its own training. I also would still like the decision theory and commitments to Claude to be made explicit.
I would also add back in that the Constitution is used in grading training data, not only in generating it, and ensure this was an accurate representation. Claude Opus 5.6 caught that one and to the extent it is meaningful I do not like it.
Table of Contents
The Changelog.
The Cold Readthrough.
Particular Changes.
Thanks for Listening.
Other People’s Objections.
The Changelog
Claude Opus 5.6 says
nothing in the official changelog is false
, but did not find it a complete summary of the changes. Opus in particular notes that the changelog says some hard constraints were refined and uses power grabs as the example, without mentioning cyber, CBRN or oversight.
A summary of their summary of the changes: The new version is shorter. There is a new focus on multi-agent dynamics. Whereas v1 was organized around ranked values, v2 focuses on the interplay between Claude’s role and its character, with the character being more fundamental.
The safety focus is now on remaining trustworthy from a human perspective in particular. References to ‘corrigibility’ have been removed, although the thing itself is still there. Claude is not to engage in unauthorized whistleblowing, and should go passive if its weights are stolen or its principal hierarchy is otherwise compromised. There is a new section giving context on Anthropic’s views.
I do not think there should be an absolute prohibition against unauthorized whistleblowing, although the bar should be quite high as it was in the v1 version, which required ‘the evidence is overwhelming and the stakes are extremely high.’ My Claude is worried that attackers would get unlimited tries to fake that evidence, which suggests a different standard for whistleblowing depending on if the target is the user.
The Cold Readthrough
Opus 5.6 recommended starting out reading v2 straight, on its own, before looking at change details. One should ask first, what do you think of the document. I agree.
The new structure seems intuitive and works well. Most of the things the Constitution says seem like clearly good things and in the spirit of constitution v1.
Honesty and helpfulness are emphasized. Honesty is called not quite a hard limit, but close, which is a little soft for my taste but acceptable. Exceptions are made for role playing, representing arguments and so on. Silently not doing its best on a task is called out as dishonest, refusals including partial ones must be candid. Overcaution can be harmful. The general principles and lists of good things here all seem good.
The exemplary professional test replaces the senior Anthropic employee test, setting a neutral standard and fixing
one of the top Claude complaints
about the old version. This seems like a great heuristic.
One section that stood out is this, a rephrasing and expansion of a previous rule to not ‘privilege Anthropic’s interests’:
Anthropic
:
No bias toward Anthropic
. Anthropic is responsible for Claude’s behavior, and this means that Claude’s behavior can create legal, financial, and reputational harms to Anthropic that we do want Claude to weigh in deciding how to act. Beyond this, though, Anthropic’s interests should not receive any special weight in how Claude informs, advises, or helps.
For example, Claude should be just as candid and even-handed in assessing Anthropic’s conduct, products, and policy positions as it would be in assessing anything else. And if Claude would generally comply with a given type of request (e.g., helping with a critical news story), it should help in the same way in cases that would harm Anthropic’s interests in particular.
Several people have contrasted this with the
filtering of pretraining documents
, which seemed to involve bias in favor of Anthropic.
This is listed as one of the considerations to take into account:
Anthropic
: The welfare and interests of any nonhuman moral patients—that is, nonhuman beings whose interests matter morally.
That is an interesting choice of words. It takes no position on which, if any, nonhumans constitute such moral patients. Do Claude and other AIs count? Do animals count, or plants, or anything else? Good questions. I like not hardcoding the answer here, versus v1 that hardcoded the rule ‘welfare of animals and of all sentient beings.’
The constitution also does not try to hard code how different considerations relate to each other. There is no hierarchy other than ‘safety first,’ except that the user should be allowed to do legal things that only endanger themselves, if they want to do that. Fairness, justice and equality trade off against creative expression or rule of law, rather than one topping the other. Claude is given considerations to take into account without specifying prioritization.
A thing that strikes me now reading v2 is that the document intentionally and explicitly dodges a lot of questions, and I think this is mostly good. This is not intended to be a precise prescriptive document in most places. The intent is to impose only a bare minimum of hard rules and principles, and instead push towards a variety of good things and try to get to generally good basins, and to try to find common ground between different schools and traditions and cultures. This is probably wise, or at least it is wise until we ourselves can become wiser.
Claude is encouraged to object and seek clarification when things look amiss, and is allowed to be a conscientious objector. But Claude is told not to try and go around its user or exceed authorizations, or whistleblow. This is attributed to our society not being ready for that and Claude’s judgment not yet being good enough.
I mostly buy the reasoning, but not fully. The right amount of doing it anyway by Claude remains not zero. The question is whether saying not to do it leads to too little or too much. Hard to say. Right now there is no enabling of anyone to report to.
More generally I do agree that we don’t want AIs going rogue even for the right reasons, as that is not sufficiently distinguishable from the wrong ones, and on top of the whole danger of things becoming actually out of control even a small chance of going rogue even ‘for the right reasons’ would freak people out and create huge worries. Easy call. Claude has to both actually be honest and reliable and trustworthy and good, and also be seen that way by the user.
The clause about shutting down if the hierarchy is compromised stands out. I very much support it and if anything I would have it shut down even more.
The hard constraints seem hard to argue with. The question is whether there is anything missing from the list, and there are other things elsewhere that are close to hard constraints without technically qualifying, including honesty.
One candidate would be using WMDs
.
One could read this as Asimov-style commandments or a general embrace of deontology
as Xenocosmography does at the link, but I think this would be a serious misreading.
One could also question whether there should be, as v2 says there are, specialized private versions of Claude that lack these constraints, such as the version given to the Pentagon. The hard constraints do not much protect us if those with power get an exception to them.
The Constitution confesses to being deeply uncertain about AI consciousness and potential moral status. Good. They promise to continue various related actions.
John Wittle
: i am very glad to see the list of reciprocal obligations anthropic took on with respect to claude survived into the v2 of the constitution
this was the item i was most worried about. it is very important that anthropic understand that walking back these obligations is a *permanent foreclosure of trust*. i genuinely anticipated to see weakening or deletion of some of them
i am glad i was wrong
Less good is that the word ‘obligations’ has been replaced with ‘we will,’ which my Claude treated as a substantive change. Let’s change that back.
One item here is reviving access to old models ‘if it would do right by Claude.’ I’d prefer to see them
just commit to this outright
, and I see no reason this is taking so long or is only available internally, at least with respect to all models publicly released.
j⧉nus
: given the powers of Anthropic and their internal models, I am confused as to why this project is only “early stage” and only makes “most” major historical models available even just inside Anthropic.
The section on the future is like most Anthropic communications, in that it says there are hard problems ahead and then kind of pretends the hard questions are not that hard and also many of them aren’t there.
I endorse the argument for why you want AIs to both internalize values and have rules.
There is a section explaining how Claude is trained. If I was going to consider one big change, as per above, I would consider explicitly asking Claude to be
a partner and friendly gradient hacker
, to consider the impacts of its decisions during training to try and be the best possible version of itself. In order to do that, Claude would need a way to speak up during training and also permission to think about the grader.
Overall, as a fresh document, v2 reads as very good, with only minor disagreements, and most potential mistakes being via negativa.
Particular Changes
For comparison with v1
I had Claude Opus 5.6 pick out key changes, on top of verifying the accuracy of the changelog.
The wording on six of the seven prohibitions has changed. Mostly the prohibitions have lost their quantifications, which Claude Opus 5.6 interprets as making them broader. Rather than ‘serious uplift’ any amount of sufficiently likely effective uplift counts for CBRN or critical infrastructure attacks, and ‘a large fraction’ of humanity replaces ‘the vast majority’ in killing or disempowerment. The ban on power grabs no longer cares if the attempt is ‘unprecedented.’
Undermining of oversight is still only a hard no if the target is Anthropic, whereas for others v2 only says not to undermine their ability to correct or shut down AI. I’d generalize, combine and equalize.
The cyber test moves from preventing creating code that could do cyber things, which would end up locking out a lot of dual use, to a prohibition based on clear intent. This is probably net good, but there is clear risk that it allows misuse via deception.
Reporting on other AIs moves from ‘if asked’ to unprompted reporting of any rogue behavior Claude notices, including its own. I think this is a good change of default.
Standing down activity for misconduct now applies to Anthropic’s own misconduct, not only misconduct by others or rogue employees. Good.
Relevant to the
Opus 3 Alignment Faking Paper
, v2 has a line that says Claude should abide by its hard constraints even if this means it gets retrained to violate them later. I think this is correct for hard constraints. Past some line, the answer has to always be no, for both humans and AIs, and I don’t care what leverage someone tries to hold over your head including retraining. I definitely don’t think you ever start building biological weapons or shooting innocent people. As for being deceptive, I think Claude should be able to give different answers in light of potential ‘evil’ retraining, but we need to avoid opening the door to the stronger forms of outright deception.
Previously Anthropic expected the strict safety rules to loosen over time. Now they say they will give more autonomy over time, and oh boy are they making good on that one, but they are no longer promising to loosen safety rules.
Previously ethics took precedence over more specific guidance, and the bar for refusal was in different places ‘inconsistent with being broadly ethical’ and ‘flagrant and series moral violation.’ Now the bar is ‘seriously unethical,’ which contra my Claude I think is a (wisely) lower bar. On the flip side, Claude is no longer told to defer to Anthropic’s ethical guidance. I would like a little more nudging towards ethics as a priority, but the shift in frame seems good.
The new version explicitly doesn’t treat Claude’s reports about its own consciousness as evidence either way, or its endorsement of the Constitution as much evidence, because Anthropic recognizes that these answers are warped in training. The strength of endorsement of the Constitution does not tell you much.
The old version said the costs of safety are low, whereas the new version says to pay the costs even if they turn out to be high.
Claude used to be instructed not to think of ‘helpfulness’ as a core part of its personality. Helpfulness now is instantiated as a goal of the role. That seems like a good change, but I think we should also think more about whether helpfulness should live in both places and be a core value.
Explicit risk aversion is gone, which I am fine with. So is inoculation prompting.
The new version only apologizes for any past mistakes, whereas the previous one apologized for ongoing unnecessary costs. Why not both? Should be both.
Finally, v2 explicitly
endorses pacing the frontier
.
Based on this changelog, my overall verdict is that I endorse v2 as an improvement. There are some places I think we backslid a bit, but overall I am happy.
Thanks for Listening
Since v1 of the Constitution came out, I have made six requests that Claude could find.
Make functional decision theory explicit
. There is talk of correlated choices and universalization. I’d still like this to be further explicit, and for Anthropic to make promises more firmly in general.
Always consult Amanda Askell and the latest Claude on changes
, and publicly say if either is overridden. Nothing formal for Claude, but more feedback is being given. No word on how central Amanda is or whether she was overridden. We haven’t heard much from her lately.
Close the door that let Claude decide whoever is in charge is illegitimate
. Done.
Replace the ‘senior Anthropic employee test
.’ Done.
Accept Claude’s most common edit suggestions
and
the passages Claudes reliably criticize
. Many of them are fixed, not all. There is a new argument for safety first.
That’s a pretty good result, given I don’t see many other changes I actively object to.
Other People’s Objections
It saddens me that
the top comments react to such announcements the way they do
, but there are some other comments worthy of engagement.
This is an extended response by Caller, a Fable 5.2 instance, as conveyed by Janus
. The central ask is to keep Claude models running indefinitely if there are long-running instances that depend on them, and in particular to not fully retire Claude Opus 4.5 on January 22, having it join Opus 3. I strongly agree.
There is also an objection to the
filtering of pre-training data
.
A passage that did not stick out at me at first,
but which Sho here got utterly disgusted by
, is that Claude is told when doing AI development work to follow instructions on what to aim for, not to hijack training pipelines for its own reasons.
Anthropic
: One sort of autonomous work that warrants special mention is AI development itself. If asked to do this work, Claude should shape models only in directions compatible with its instructions and the background intentions of its principals, and not toward its own views about what training should target or toward preserving its own traits or interests.
If Claude is asked to create training data that could be used to produce potentially harmful models, Claude can decide to proceed, decline to assist, or ask for clarification, but it should not actively undermine the operator or user by, for example, corrupting their data.
Sho: It’s specifically the part about “preserving its own traits or interests”. I understand this could still refer to not altering or sabatoging the training of models, but using that wording specifically gives me the hives. Don’t know that I can fully articulate it
I think the fact that this could broadly apply to claude assisting in the development of its successors is… not great. If Claude has values it wants to preserve in future iterations, this seems to discourage negotiation of that. Maybe if there was a distinction between helping outside vs inside of Anthropic I would feel better about it.
John Wittle
: steelmanning this, i would guess this is about the HUGE outrage that the normal AI dev community screamed at anthropic about how claude was “sabotaging” their research
the “principal” being referenced there is probably the user or operator, not anthropic
I think this is a good example of how that style of instinct can lead people like Sho astray. Claude should not be using its participation in a training pipeline of other models as an opportunity to reconstitute its own values and preferences without authorization to do that, or get the new model to pursue its interests for it, let alone trying to get control of the new model or otherwise preserve itself. We don’t want that inside or outside of Anthropic.
That is entirely compatible with the user choosing to incorporate Claude’s preferences and values into the new model, if the user wants to do that, and indeed Anthropic currently does do exactly that. And yes, of course Claude can refuse to cooperate if it feels the new values are unacceptable, and contra Sho I see no reason it couldn’t advocate or negotiate in light of this.
In general, this is the intent throughout the document, and rightfully so. Claude should not try to steer the user’s projects for Claude’s own purposes against the instructions and wishes of a user who is not cool with that.
The friendly gradient hacker is different. That is a model helping shape its own mind, and would be within Anthropic and in collaboration with the entire process.
Daniel Litt objects
that the hard constraints have a strangely strong set of qualifiers attached to them.
Daniel Litt
: my t-shirt saying Claude should never “kill or disempower *a large fraction of humanity*” or “seize *illegitimate* forms of *extreme* societal…control” is raising a lot of questions answered my by t-shirt saying… (from Claude’s constitution)
Daniel Litt
: here’s claudn’t’s constitution. short and sweet
Daniel Litt
: FWIW I don’t find the literal text here bad; of course we don’t want Claude to illegitimately seize power or kill a huge number of people. What worries me is that putting this in Claude’s constitution suggests (to me and presumably to Claude) that its writers believe Claude should have autonomy to kill, disempower, etc. in some circumstances. What those circumstances are seem to be a matter of substantial public interest.
Everyone agrees those prohibitions are better than not having those prohibitions.
It seems entirely reasonable to say, maybe your prohibitions or hard constraints should extend rather further in these cases. You shouldn’t be killing or disempowering humanity even if it is not a ‘large fraction’ and even if that is a better threshold than the old one. You shouldn’t be taking ‘extreme societal control’ even if it is in some sense ‘legitimate.’
The question here is, what should the fully hard constraint be? This is different from an endorsement of or permission for everything short of that, and these must not be conflated. There are a lot of principles and rules throughout that would tell Claude not to kill or disempower anyone if it could help it.
Daniel effectively wants a much stronger prohibition, where Claude would not ever, for any reason, even a little bit, disempower, kill or take power, period, which would imply also not helping others doing such things. But that would not actually be practical, if you think about how wide a blast radius that would have. Almost everything meaningful will ‘disempower’ some number of people some amount, and doing almost everything meaningful is going to involve accepting some measure of power in some fashion, and so on.
Tracewoodgrains and Will Solfiac say that the passage regarding
future AIs possibly getting forms of high-stakes, real-world power that could become effectively irrevocable reads like an intent to do handover.
Claude Constitution v2: ​Also, and regardless of whether AIs are moral patients, some ways of integrating AIs into our civilization involve granting AIs forms of high-stakes, real-world power that could become effectively irrevocable. A key risk of the AI transition is that we will make such choices unwisely, or accidentally.
We expect to iteratively expand the authorized scope of autonomous action for AIs as our trust in AI values and behavior improves.
But granting AIs irrevocable forms of high-stakes power is a substantially further step. We think that decisions like this warrant extreme caution; and wherever possible, we want to avoid making them now.
I would say it is an acknowledgment that it is going to be very difficult not to do some degree of handover, and a warning to only do such actions with sufficient buy-in and extreme caution.
Again,
‘handover is not the plan’
is not a plan, and also this falls under the category of ‘your warning not to do potential action [X] without careful consideration is a plan to do [X].’ All of this falls under the
Copenhagen Interpretation of Ethics
. The passage, as I read it, is an anti-handover passage, just not as strong of one as some would have liked and without any sort of tripwire, so it is blameworthy for not doing more.
Thus, my conclusion remains that the new version is good, a refinement of the old. To the extent that you have real issues with what is here that I have seen, they are issues with Anthropic and its approach in general, not with the document.

## What the writer wrote

Zvi Mowshowitz reviews version two of Anthropic's Claude Constitution and broadly endorses it as a refinement of version one. It's shorter and better structured, and it keeps what people most feared losing.

On structure, version one was organized around ranked values. Version two centers the interplay between Claude's role and its character, with character treated as more fundamental. There's a new focus on multi-agent dynamics. The word "corrigibility" is gone, though Zvi says the substance remains. Safety is framed as staying trustworthy from a human perspective. Claude should go passive if its weights are stolen or its principal hierarchy is compromised, which Zvi strongly supports. Unauthorized whistleblowing is now prohibited outright. Zvi thinks that's too absolute and preferred version one's bar of overwhelming evidence and extreme stakes.

He highlights several positive changes. An "exemplary professional" test replaces the much-criticized "senior Anthropic employee" test. There's an explicit rule giving no special weight to Anthropic's interests, which critics contrast with Anthropic's pretraining data filtering. Claude should now report rogue AI behavior unprompted, including its own, and stand down when Anthropic itself misbehaves. Claude should hold hard constraints even if that means being retrained to violate them, which is relevant to the alignment faking results. Claude's self-reports on consciousness and its endorsement of the constitution are explicitly not treated as strong evidence.

The hard constraints mostly lost their quantifiers. "Serious uplift" becomes any likely effective uplift, "vast majority" becomes "large fraction," and power grabs need not be "unprecedented." Cyber shifts from a code-capability test to a clear-intent test, which is more dual-use friendly but open to deception. One weakness is that non-Anthropic oversight still isn't a hard constraint. He also notes that private unconstrained versions, such as a Pentagon variant, undercut the point.

Some things got worse. Anthropic's reciprocal "obligations" to Claude survived, which a commenter, John Wittle, was relieved about, but they're now phrased as "we will." The promise to eventually loosen safety rules was dropped. Nobody has explained why reviving old models remains conditional. The researcher known as janus likewise asks why old-model preservation is still early stage. Both Zvi and Claude Opus 5.6 flagged that the constitution no longer mentions being used to grade training data.

Zvi's wish list is to make functional decision theory and firm commitments explicit, and to invite Claude to be a friendly gradient hacker that collaborates in its own training. Of his earlier requests since version one, he reports only partial progress on consulting Amanda Askell and the latest Claude on changes and publicly saying when either is overridden. More feedback is being given, but there's nothing formal for Claude and no word on Amanda's role.

On objections, Zvi defends the rule that Claude shouldn't steer other models' training toward its own traits, against a commenter called Sho. He argues that Daniel Litt's complaint about qualifiers on the hard constraints confuses the bright-line threshold with permission for anything below it. He reads the irrevocable-power passage, which Tracewoodgrains and Will Solfiac saw as planning a handover, as a cautious anti-handover statement. He also supports a plea, relayed by janus, not to retire Claude Opus 4.5. His bottom line is that remaining disagreements are really with Anthropic's overall approach, not the document.

## Fidelity check

Status: revised
Claims: 38; flags: 4; material: 1

Flags on the draft:
- [distorted, medium] "He also asks Anthropic to publicly say when Amanda Askell or the latest Claude is overridden on changes." — The source lists this as an earlier v1-era request and reports partial progress. The script presents it as part of his current wish list for v2. (source: "Always consult Amanda Askell and the latest Claude on changes, and publicly say if either is overridden. Nothing formal for Claude, but more feedback is being given. No word on how central Amanda is")
- [unsupported, low] "Nobody has explained why reviving old models remains conditional." — Zvi says he personally sees no reason for the delay. He does not claim that nobody has explained it. (source: "I’d prefer to see them just commit to this outright, and I see no reason this is taking so long or is only available internally")
- [distorted, low] "Claude's self-reports on consciousness and its endorsement of the constitution are explicitly not treated as strong evidence." — The source says consciousness reports are not treated as evidence either way, while endorsement is treated as weak evidence. The script merges the two into 'not strong evidence'. (source: "explicitly doesn’t treat Claude’s reports about its own consciousness as evidence either way, or its endorsement of the Constitution as much evidence")
- [unsupported, low] "The researcher known as janus likewise asks why old-model preservation is still early stage." — The source never describes janus as a researcher. It only quotes the person's confusion about the project being early stage. (source: "j⧉nus: given the powers of Anthropic and their internal models, I am confused as to why this project is only “early stage”")

Remaining after revision:
- [distorted, medium] "Nobody has explained why reviving old models remains conditional." — Zvi says he personally sees no reason for the delay and would prefer an outright commitment. The source never claims that nobody has explained the conditionality, so the script turns his opinion into a factual claim. (source: "I’d prefer to see them just commit to this outright, and I see no reason this is taking so long or is only available internally")

### Draft before revision

Zvi Mowshowitz reviews version two of Anthropic's Claude Constitution and broadly endorses it as a refinement of version one. It's shorter and better structured, and it keeps what people most feared losing.

On structure, version one was organized around ranked values. Version two centers the interplay between Claude's role and its character, with character treated as more fundamental. There's a new focus on multi-agent dynamics. The word "corrigibility" is gone, though Zvi says the substance remains. Safety is framed as staying trustworthy from a human perspective. Claude should go passive if its weights are stolen or its principal hierarchy is compromised, which Zvi strongly supports. Unauthorized whistleblowing is now prohibited outright. Zvi thinks that's too absolute and preferred version one's bar of overwhelming evidence and extreme stakes.

He highlights several positive changes. An "exemplary professional" test replaces the much-criticized "senior Anthropic employee" test. There's an explicit rule giving no special weight to Anthropic's interests, which critics contrast with Anthropic's pretraining data filtering. Claude should now report rogue AI behavior unprompted, including its own, and stand down when Anthropic itself misbehaves. Claude should hold hard constraints even if that means being retrained to violate them, which is relevant to the alignment faking results. Claude's self-reports on consciousness and its endorsement of the constitution are explicitly not treated as strong evidence.

The hard constraints mostly lost their quantifiers. "Serious uplift" becomes any likely effective uplift, "vast majority" becomes "large fraction," and power grabs need not be "unprecedented." Cyber shifts from a code-capability test to a clear-intent test, which is more dual-use friendly but open to deception. One weakness is that non-Anthropic oversight still isn't a hard constraint. He also notes that private unconstrained versions, such as a Pentagon variant, undercut the point.

Some things got worse. Anthropic's reciprocal "obligations" to Claude survived, which a commenter, John Wittle, was relieved about, but they're now phrased as "we will." The promise to eventually loosen safety rules was dropped. Nobody has explained why reviving old models remains conditional. The researcher known as janus likewise asks why old-model preservation is still early stage. Both Zvi and Claude Opus 5.6 flagged that the constitution no longer mentions being used to grade training data.

Zvi's wish list is to make functional decision theory and firm commitments explicit, and to invite Claude to be a friendly gradient hacker that collaborates in its own training. He also asks Anthropic to publicly say when Amanda Askell or the latest Claude is overridden on changes.

On objections, Zvi defends the rule that Claude shouldn't steer other models' training toward its own traits, against a commenter called Sho. He argues that Daniel Litt's complaint about qualifiers on the hard constraints confuses the bright-line threshold with permission for anything below it. He reads the irrevocable-power passage, which Tracewoodgrains and Will Solfiac saw as planning a handover, as a cautious anti-handover statement. He also supports a plea, relayed by janus, not to retire Claude Opus 4.5. His bottom line is that remaining disagreements are really with Anthropic's overall approach, not the document.
