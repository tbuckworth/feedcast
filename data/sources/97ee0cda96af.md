# Notes on Dwarkesh’s Pacing Proposal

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

Title: Notes on Dwarkesh’s Pacing Proposal
Author: Anton Leicht
Published: 2026-12-04

Content:
Welcome to a new thing I’m trying on this blog: a quicker, more informal and reactive comment on an ongoing debate. I sometimes send notes like this to colleagues or post them to
X
. I figured they might be interesting to some readers of this blog, so I’ll start sometimes posting them here as well. Even more than with my usual pieces, this is a work in progress and I’d love to hear your thoughts.
Today’s piece is in response to
’s new
catch-all solution
to pacing the frontier.
1
What I’ll call the ‘Dwarkesh Rule’ would require AI developers to publicly deploy a model for some time before that same model is used internally to accelerate AI development. That slows down RSI, gives the public visibility into what the models do, and the rest of the economy access to similar capabilities—reducing asymmetries of power and information.
I think the Dwarkesh Rule is a decent idea for an ad hoc voluntary commitment. But it strikes me as a fairly janky and ineffective approach for public policy: the pacing part is shaky, plus there’s a misuse problem, a China problem, and no strong political constituency.
(1) On the face of it, the mechanism works
: it makes deployment for internal AI R&D slower (a pacing mechanism) and the outside debate faster (a transparency mechanism).
The Dwarkesh Rule is charming and novel in that it combines these two things into one simple proviso, and I think that’s worth a lot: a one-sentence commitment is usually easier to agree to than a range of measures. That makes me optimistic that this could be a thing you could make CEOs agree to when you put them in a room.
However, I think it shouldn’t be more than that: the attempt to wrap pacing, transparency, and power distribution into one rule also creates some tensions that seem fundamentally hard to resolve within one instrument.
(2) The slowdown mechanism is gameable and could backfire.
Gameable, because you can just release your RSI-capable models at ridiculously low rate limits and extremely high prices while using them at cost internally.
And it could backfire, because if you’re forced to release every new model you want to use internally, you have to move even faster than before. Why? Because you keep leveling up your competitors with every release. Right now, Anthropic can pull away from the field with its internal models and pace a little bit by itself: if Anthropic thinks its internal models are three months ahead, it can take a breath - or in fact, be forced to take a breath.
But under the Dwarkesh Rule, Anthropic can’t do that and will resist force even harder, because its competitors always get to see and use and feel the internal frontier at any point. There’s no respite in the lead, your competitors always know exactly where you are, and you’re never ahead by many secrets. That sort of visibility of progress always makes a race tighter, because it allows the laggards to figure out what they’re missing and what they need to do much more easily.
What remains, then, is the delay baked into the rule: if the models have to be public for, say, 90 days, before you use the successor for RSI, this is still an effective slowdown. That, in itself, might or might not be a good idea; but I struggle to see why you’d need the public element for that.
(3) The transparency mechanism works under specific circumstances
: when
capabilities emerge largely from pretraining progress and generalisation. It’s much messier when models become more and more spiky; if the model just keeps getting better at AI R&D and nothing else, there’s no big salience uptick that comes from public releases.
Even worse: if the models keep getting better at AI R&D, but the labs deploy them only with safeguards and classifiers that make their AI R&D uses inaccessible to the public, then things are quietly speeding up, no one can tell, but everyone thinks there’s a transparency mechanism in place.
If the models aren’t spiky, however, but just generally more capable, where exactly does the transparency effect come from? The most likely vector is harmful misuse, because that’s very visible even at small sample sizes and tail effects. But we’ll presumably try to mitigate and limit that. So what exactly is a capability that is (a) not particularly harmful and disruptive to release, but (b) likely to create much greater public and political awareness than evals, demos and benchmarks? I genuinely struggle to find a good example, given how relatively little awareness productivity-increasing capabilities seem to have created.
(4) You might want certain models to remain internal
- e.g. Mythos, with its outsized cyber capabilities and resulting disruptive potential. Keeping these models internal-only is already a difficult commercial decision today. If a lab finds a dangerously-misusable model quality tomorrow, you don’t want to compel the lab to release this dangerous model so that it can keep deploying it internally.
If you give labs the option to partially lobotomise their models for public release (as Fable was to Mythos), you can get around some of this problem. But that requires very sophisticated classifiers—which barely work on cyber tasks, but will get progressively more difficult to implement as we try to discriminate between more and more types of illicit and productive model use. And then we’re back to the previous problem: if all the dangerous capabilities that would create public awareness are guardrailed out, that diminishes the intended transparency effect.
(5) There’s a China problem
,
too
. You might want models that are useful for AI R&D in particular to remain very restricted! This can very quickly turn into a subsidy program for Chinese AI development in two ways.
First, publicly servicing a model exposes the weights to greater risk of theft because they need to be hosted on more and less secure infrastructure. And second, offering the model means adversaries might straight up use the models to help their AI development, too. Now, again, you can constrain that through restricting the models’ use for AI R&D in particular. But that requires the classifiers to be on point (which they likely aren’t right now!).
There’s just a fundamental tension here: if you want capability progress on AI R&D to be visible from the outside, you can’t nerf the publicly released models too much—but then you accelerate everyone else’s model development. I think allowing for a little bit of sophon-locking is probably good. But under this regime, you basically have to stop it entirely.
(6) The Dwarkesh Rule doesn’t seem politically feasible
in the current environment. Very roughly, I think there are only two political constituencies that would actually drive decisive action on pacing-shaped solutions: the NatSec community through the SI force and the general executive branch; or the next, Democratic, Congress.
For a Democratic Congress, I think this idea isn’t sufficiently oversight-shaped. It compels labs to do something that, on the face of it, sounds like it’s good for their business - why wouldn’t they want to sell more tokens? You need the electorate to buy a lot of very specific in-the-weeds claims about vertical integration and RSI for this to look like a hit to tech at all, and so it’s much less politically attractive than basically any other intervention.
And for the NatSec community, this is too libertarian and permissive: on the margins, this accelerates China and misuse risks. On the merits, that might be justifiable, and I’m personally sympathetic to that trade-off. But while NatSec people are getting there on taking RSI seriously, misuse and China are still extremely salient to them. I’m fairly sure they’d pick an RSI solution that’s more neutral on these issues, if they were to pick one at all.
(7) I like that the Dwarkesh Rule puts a dent in power concentration
and RSI risks at the same time, but I actually suspect these issues need to be dealt with at different time scales and through different processes.
Preventing the world described in the SALP letter is extremely important, but I think it’ll need substantially more surgical policy. Stopping near-term RSI risks is a space where we get to come up with janky rules like this, because it’s not an infinite game and we need a response very fast.
Setting the game rules for a new economy with countries of geniuses in a datacenter is a lot trickier: minimal external deployment is clearly bad for power concentration reasons, maximal external deployment is bad for misuse and moat-building reasons. There are many more players with important equities here—legacy businesses, foreign governments, financial institutions, and so on. I ultimately think the equilibrium here is a multi-tiered trusted access scheme enforced on antitrust grounds - but I’ll have more thoughts on that in a longer essay very soon.
For now, I’ll just say ‘setting the rules for a new kind of economy’ involves a great deal more complexity and many more national and international players than ‘stopping RSI’, and it’s probably a mistake to try to solve both problems with the same small cast of American decisionmakers in the same fleeting policy window.
I’d still be happy if labs agreed to this tomorrow
. But I think it’s a sub-par mechanism for a more substantial industry standard compared to compute limits or safety gates. I think it would be a mistake to spend much executive or legislative attention on implementing this approach.
1
I’ve wrote up my own ideas on how to pace a few weeks ago:

## What the writer wrote

Anton Leicht, in a quick reactive post, critiques what he calls the "Dwarkesh Rule," a proposal from Dwarkesh (only his first name is given) for pacing the frontier. The rule would require AI developers to publicly deploy a model for some period before using that same model internally to accelerate AI development. The pitch is that one sentence does three jobs: it slows recursive self-improvement, gives the public visibility into frontier capabilities, and spreads comparable capabilities across the economy to reduce power and information asymmetries.

Leicht's verdict is that it's a decent ad hoc voluntary commitment, attractive precisely because a one-line pledge is easy to get CEOs to sign, but a weak basis for public policy. His objections run as follows.

First, the pacing mechanism is gameable and could backfire. Labs could release models with tiny rate limits and extreme prices while using them at cost internally. Worse, forced release removes a lab's private lead. Leicht notes Anthropic can currently take a breath if it's months ahead, but if competitors always see the internal frontier, the race tightens. The only real slowdown is the mandated delay, say ninety days, and that doesn't require the public-deployment element at all.

Second, transparency only works if capabilities come from general pretraining progress. If models get spiky, improving mainly at AI R and D, public releases create no salience. And if labs guardrail AI R and D uses out of public versions, things quietly accelerate while everyone believes a transparency mechanism exists. He struggles to name a capability that is benign to release yet more politically salient than evals and demos.

Third, there's misuse. Some models, like Mythos with its outsized cyber capabilities, should stay internal. Releasing lobotomized versions, as Fable was to Mythos, depends on classifiers that barely work for cyber and get harder as distinctions multiply, which again erodes transparency.

Fourth, a China problem: public serving raises weight-theft risk and lets adversaries use the models for their own AI development. There's a fundamental tension between visible AI R and D progress and not accelerating competitors.

Fifth, political feasibility. A Democratic Congress wouldn't see it as oversight, since it looks good for labs' business. The national security community would find it too permissive on China and misuse.

Finally, Leicht argues power concentration and near-term recursive self-improvement risk need different timescales and processes. Stopping RSI tolerates janky fast rules. Governing an economy of "countries of geniuses in a datacenter" involves many more stakeholders. He previews a multi-tiered trusted access scheme enforced on antitrust grounds. He calls the rule a sub-par mechanism for a more substantial industry standard compared to compute limits or safety gates, and says it would be a mistake to spend much executive or legislative attention implementing it.

## Fidelity check

Status: revised
Claims: 22; flags: 3; material: 1

Flags on the draft:
- [distorted, medium] "says compute limits or safety gates are better uses of executive and legislative attention." — The source compares the rule with compute limits and safety gates as industry standards. It separately says spending attention on this rule is a mistake. It never says compute limits or safety gates are better uses of government attention. (source: "I think it’s a sub-par mechanism for a more substantial industry standard compared to compute limits or safety gates. I think it would be a mistake to spend much executive or legislative attention on implementing this approach.")
- [distorted, low] "Some models, like Mythos with its outsized cyber capabilities, should stay internal." — The source hedges with 'you might want'. The script turns this into a flat statement that such models should stay internal. (source: "You might want certain models to remain internal")
- [distorted, low] "and that doesn't require the public-deployment element at all." — The author expresses personal puzzlement ('I struggle to see'). The script states it as a definite claim. (source: "but I struggle to see why you’d need the public element for that.")

Remaining after revision:
- [distorted, medium] "Some models, like Mythos with its outsized cyber capabilities, should stay internal." — The source hedges: you might want some models to stay internal, and Mythos is an example. The script turns this into a flat claim that such models should stay internal. (source: "You might want certain models to remain internal")

### Draft before revision

Anton Leicht, in a quick reactive post, critiques what he calls the "Dwarkesh Rule," a proposal from Dwarkesh (only his first name is given) for pacing the frontier. The rule would require AI developers to publicly deploy a model for some period before using that same model internally to accelerate AI development. The pitch is that one sentence does three jobs: it slows recursive self-improvement, gives the public visibility into frontier capabilities, and spreads comparable capabilities across the economy to reduce power and information asymmetries.

Leicht's verdict is that it's a decent ad hoc voluntary commitment, attractive precisely because a one-line pledge is easy to get CEOs to sign, but a weak basis for public policy. His objections run as follows.

First, the pacing mechanism is gameable and could backfire. Labs could release models with tiny rate limits and extreme prices while using them at cost internally. Worse, forced release removes a lab's private lead. Leicht notes Anthropic can currently take a breath if it's months ahead, but if competitors always see the internal frontier, the race tightens. The only real slowdown is the mandated delay, say ninety days, and that doesn't require the public-deployment element at all.

Second, transparency only works if capabilities come from general pretraining progress. If models get spiky, improving mainly at AI R and D, public releases create no salience. And if labs guardrail AI R and D uses out of public versions, things quietly accelerate while everyone believes a transparency mechanism exists. He struggles to name a capability that is benign to release yet more politically salient than evals and demos.

Third, there's misuse. Some models, like Mythos with its outsized cyber capabilities, should stay internal. Releasing lobotomized versions, as Fable was to Mythos, depends on classifiers that barely work for cyber and get harder as distinctions multiply, which again erodes transparency.

Fourth, a China problem: public serving raises weight-theft risk and lets adversaries use the models for their own AI development. There's a fundamental tension between visible AI R and D progress and not accelerating competitors.

Fifth, political feasibility. A Democratic Congress wouldn't see it as oversight, since it looks good for labs' business. The national security community would find it too permissive on China and misuse.

Finally, Leicht argues power concentration and near-term recursive self-improvement risk need different timescales and processes. Stopping RSI tolerates janky fast rules. Governing an economy of "countries of geniuses in a datacenter" involves many more stakeholders. He previews a multi-tiered trusted access scheme enforced on antitrust grounds, and says compute limits or safety gates are better uses of executive and legislative attention.
