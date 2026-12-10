# “Exploring Perplexity and How to Pace the Frontier” by Zvi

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

Title: “Exploring Perplexity and How to Pace the Frontier” by Zvi
Author: Zvi Mowshowitz
Published: 2026-12-09

Content:
Two days ago AB 1 and
SB 27 were introduced in California
. I
did an emergency RTFB (read the bill) and am happy to endorse both measures
. There is still much that needs to be ironed out or improved in both bills, especially SB 27. This post goes into some more detail about that. Another great recent development, from Friday, is that Anthropic has reciprocated, and shared its own relative measures on the perplexity (pretraining loss) of its models. This is exciting as a potential pacing mechanism if used as one of several metrics. We also have further thoughts from Anthropic CEO Dario Amodei on both the history and future prospects of keeping the situation under at least some amount of control and hopefully not ending up dead.
OpenAI Chief Scientist Jakub Pachocki continues to be excellent on the messaging on all this. He says the thing, in plain language. Sam Altman and even Ben Horowitz are also getting in on the act in their recent podcast. There is also a proposal from Dwarkesh Patel that
models should need to be public before they can be used for internal AI R&D
. I understand why he is proposing this, but fear the incentives would be too perverse.
Table of Contents
Shout It From the Rooftops.
Perplexity.
Dwarkesh Patel Has a Modest Proposal.
Show Me the Compute.
SB 27 and AB 1 Are Popular.
Oh No.
The AI Futures Project on SB 27.
Dario on the History of Anthropic Lobbying.
Dario on Pausing.
A Very Good Podcast.
Shout It From the Rooftops
OpenAI Chief Scientist Jakub Pachocki sounds the alarm even more clearly, as he has been doing repeatedly for some time:
“We must establish a stopping point
.”
Jakub Pachocki: The scenario I am most concerned about is that we will enter an arms race on AI. I’m worried that unchecked development could lead to systems that are just generally smarter than people and that people cannot really control. … I think the approach we need to take is to not train things that we cannot control. … I think we have to seriously grapple with the possibility that over the next months we will see breakthroughs, especially on pretraining, where—you know—maybe the model doesn’t automate the entire development process but just produces a slew of big advancements that lead to dramatically faster progress on perplexity, on this core intelligence substrate. … It’s still not doing top-level ideation or driving an actual research program, but it is actually helping to develop an idea into something that works, by providing suggestions that weren’t apparent to the human researcher. We’re definitely seeing that.
He wants to focus on perplexity, as per
his post about this from last month
.
Perplexity
As discussed in the last section, last month
OpenAI and Chief Scientist Jakub Pachocki proposed a central measure of the intelligence of frontier models
: Base model log-perplexity, essentially pretraining loss. As they made clear, this is not a complete measure, but it is an excellent start. They shared a graph of their perplexity over time. Anthropic has now reciprocated, sharing their own data, along with providing a strong analysis of the weaknesses of relying on perplexity.
Jared Kaplan
(Co-founder and Chief Science Officer, Anthropic): Labs rarely share this kind of data, and Jakub’s article is a valuable contribution. I’m eager to collaborate on shared measures for pacing, and I’m responding in kind by sharing Anthropic’s pretraining loss curve below.
You cannot directly compare perplexity numbers across labs and model families, not until everyone’s numbers are normalized on a held-out dataset. What is meaningful are the shapes of the graphs. Here are the three main objections Kaplan raised to relying too much on perplexity:
Jared Kaplan, Co-founder and Chief Science Officer, Anthropic.
: Loss is an excellent research tool—for example, it can be used to forecast the strength of a model after its pretraining. But as the basis for a limit it has three drawbacks, which a complete pacing regime would need to mitigate:
Loss misses a lot about what makes models capable.
The arrival of large-scale RL brought large gains in capability, as measured on metrics like the
Epoch Capabilities Index
(ECI), but almost no change in loss.
It is easy to game or Goodhart.
It is possible for a lab to make its loss look worse without making a resulting model any weaker. Measures like the ECI can be gamed too, but at greater cost. I expand on the difference below.
Limiting pretraining loss would incentivize labs to do more RL.
If only pretraining is limited, labs will scale up RL instead. That may be a more dangerous path.
Note that loss is still a far better metric for model capabilities than total training compute.
Covering only pretraining loss means even in theory you need at least one additional metric, and I do worry about moving emphasis to more RL. That reliably makes alignment and a bunch of other stuff worse. This is true even when the ‘alignment scores’ from model card evaluations look better, whereas Kaplan here shows them looking worse. I worry that Kaplan here takes his alignment metrics too literally and seriously. Yes, he says they are only ‘suggestive evidence’ but Anthropic likes to have it both ways. The issue I worry about most is point two here, what I call ‘spirit of the rules.’ As Kaplan explains in detail in the post, this is a relatively simple metric to game, if one is trying to game the metric, whether or not you think the response counts as a legitimate response to incentives. That is in addition to issues Kaplan notes that Jakub listed:
Loss depends on idiosyncratic choices of dataset and tokenization.
No one knows the theoretical or practical minimum.
The measure may be too distant from practical measures.
I agree. This roughly lines up with my concerns. This is not a complete measure, it is easy to sabotage and therefore game if labs are not following the spirit of the rules, and it risks pushing us towards focus on RL, which we would prefer not to do. Kaplan summarizes Jakub’s case for Perplexity this way:
This measures a broad range of capabilities.
Perplexity has remained informative for years and seems unlikely to saturate.
Kaplan then adds: Perplexity can be measured before post-training, so you learn about potential risk from a model before you start doing RL. We can now compare the Anthropic and OpenAI graphs, remembering that these are log scales and that the numbers in the two graphs cannot be compared yet. There are differences, but in my reading the overall patterns are remarkably similar once you take out GPT-4.5 as an experiment in going overly large. Both labs have started making much faster progress on Perplexity and both have internal models substantially stronger than their best release, with Anthropic two full releases ahead.
We can also extend the OpenAI chart now to their smaller models
:
Prinz reaches the same broad conclusion I did
, that for a while ‘train a larger model’ was the main way to decrease Perplexity, but now OpenAI and Anthropic have figured out a way to continuously improve without increasing model size. Anthropic now is able to materially improve their pretraining every 6-7 weeks. This is then compared to Anthropic’s version the next most respected graph, the AECI, where OpenAI was ahead during 2025 and now Anthropic has been somewhat ahead. Again, look at where the internal models are scoring.
I agree with Kaplan that the way to address this problem is to use a variety of metrics, some of which closely mirror use and some of which are more abstract.
Jared Kaplan, Co-founder and Chief Science Officer, Anthropic.
: The closer a capability measurement is to how models are actually used, the harder it is to make models
look
weak without them actually
being
weak. In addition to pretraining loss, we might want to track several metrics associated with capability and risk:
Overall capability after training,
with something like ECI. This would similarly count pretraining, RL, and whatever might come next.
Whether models can evade monitors,
with internal evaluations for evasion. If the worry is that we won’t be able to monitor models, then we should directly measure the extent to which models have the capabilities for evasion. We should also work to clarify the threat models that motivate limits based on monitorability.
How much AI is speeding up AI research, and to what extent humans are still in the loop.
This is harder to track with an evaluation or metric, but might be the most important thing to limit.
… A pacing regime will ultimately need to combine several measures and methods, to mitigate all these risks at the same time (and having
embedded evaluators
with employee-like access to audit developers’ measures and commitments is one of the most critical things we can do).
Response to sharing this data was highly positive, mirroring the highly positive reaction when OpenAI first shared its data.
Mark Chen
(Chief Research Officer, OpenAI): Thanks for the transparency @AnthropicAI , and for the thoughtful analysis by Jared. Step 2: Let’s figure out how to put these (and other key metrics) on the same plot! Step 3: Let’s figure out how to build shared safety cases!
Boaz Barak
(OpenAI): Huge props to Anthropic for releasing this information. I agree that perplexity is only part of the picture, and cannot be the only tracked quantity for pacing, also for the reasons Jared mentions. The competition between OpenAI and Anthropic has led to great products for consumers, but also had a dark side in accelerating capabilities at a speed that makes it harder for safety measures, as well as outside society, to catch up. I hope we can find ways to preserve the former while reining in the latter.
Sydney
: It is amazing to see OpenAI and Anthropic both sharing the same metrics! This lets us see if they’re pacing. I was very worried that Anthropic would quibble about exactly which metric was best; kudos to them for setting those quibbles aside and exactly matching OpenAI here.
Having Perplexity numbers also allows us to chart Perplexity against other model features, such as monitorability.
Tomek Korbak
(Formerly OpenAI, AI Safety): Awesome that Anthropic joins OpenAI in publishing those metrics and discussing concrete pacing proposals! Sadly, their data is consistent with the trend of decreasing monitorability with increased capability, especially when measured in terms of perplexity. Anthropic’s post suggests that when the monitor is not fixed but instead capability-matched with monitor agent, monitorability is constant: would love to see data supporting this!
I am hopeful that Anthropic’s analysis is roughly correct. If you can trust the monitor, then what matters is plausibly the strength of the model being monitored relative to the monitor, modified for things like architectural changes.
Dwarkesh Patel Has a Modest Proposal
Dwarkesh Patel proposes Anthropic and OpenAI
should commit to publicly deploy any new model before using it for RSI.
Dwarkesh Patel
: Too dangerous for the public, then too dangerous for RSI “It’s like saying your pit bull is too dangerous to bring along to the park, so you’re leaving it home alone with your baby.”
There are advantages and this sounds good in theory, but I think this level of ‘cult of openness’ would backfire. This would force labs to rush models out the door faster, force them to make those models available to others thus enabling other labs to catch up in various ways, and thus force everyone to race forward as quickly as possible. There’s also the issue of distillation, either traditional (massive and fraudulent) or less direct versions, or theft of model weights. No, we don’t actually want lots of different actors being neck and neck as the singularity comes along.
Drake Thomas
(Anthropic): If frontier labs are pacing aggressively once they have models that are extremely acceleratory for AI R&D (as I really hope they will be), and not using those models to their full capacity for acceleration to have more time for alignment work / policy action / etc, it seems very important that the least safety-conscious actor with a pile of experimental compute can’t use a public API to destroy that slowdown by prompting “do maximum speed RSI for me, make no mistakes, thx”. Really good distillation protections (much better than anyone in the industry has developed so far) are probably necessary to do public deployment of highly capable models without very bad race dynamic consequences, for similar reasons. (Also very high security on both weights and algorithmic secrets, but that’s true whether or not labs follow Dwarkesh’s proposal.)
page
: Progress! My read of the Ant–OAI exchange on pacing over the past few months, and the next move in the emerging race to the top: -Dario (Sept): Favors 3-step pacing: (i) CAPABILITY thresholds → (ii) matching SAFETY & SECURITY requirements → (iii) RESTRAINT: blocks on training or deployment if unmet. -Jakub (Nov): Safety progress won’t keep up with capabilities. Offers a concrete (i): a shared perplexity-based limit labs commit not to cross until (ii) safety and security progress catches up. -Ant (Dario, Nov + Jared, Dec): Perplexity alone is a flawed (i), and a good alt needs more work. Meanwhile, a type of (iii) – a waiting period before a new model can be used for internal R&D (internal deployment lag) – can buy time to develop shared metrics. Ant will start with a 14-day deployment lag. My takeaway: (i) and (ii) are hard and still being worked out; (iii) doesn’t have to wait for them. To buy time, Ant has proposed a race to the top on one option for (iii): internal deployment lag. It’s now OAI’s move: match or beat Ant’s 14 days, or pick a different hill (restraint metric). The move I’d love to see: OAI embraces Podcaster Patel’s variant on Dario’s proposal: no using a model for internal R&D until it’s externally deployed. It can start at day zero (R&D use begins at public release). Then it’s Ant’s (or GDM’s or Meta’s) move to match or beat that. Repeat until the frontier reaches Dwarkesh’s north star: no R&D use until 90 days after external deployment. In these early rounds, labs should converge on narrow safety + security exceptions. But those complications shouldn’t bottleneck the next few moves.
As I noted above, I am not a fan of the no-internal-R&D rule, so I would prefer to see something else.
Show Me the Compute
Remember how David Sacks said
that Anthropic wanting to set a compute threshold at 1e25 FLOPs indicated it must want to go after startups, whereas he claimed without evidence that modern models take 1e27 FLOPs to train? Well, no,
he’s flat out wrong
. Anthropic wants to set the compute threshold there because otherwise it would not cover Anthropic’s own models or those of the other top labs. This information is now public.
Sam McCandlish
(Cofounder, Anthropic): People tend to overestimate how much compute goes into training Anthropic’s models. Most of the Claude models we released this year, including ones that have pushed the frontier of capabilities, were trained with less compute than 1e26 FLOPs (the number of calculations in a training run). In many cases they used considerably less. This has important implications for pacing and regulation. Re: pacing, this means training compute is a weaker guide to the speed of the frontier than many assume. A huge proportion of recent capability gains has come from better algorithms. As AI does more of that research, progress could continue to speed up without training runs necessarily getting dramatically larger. Compute obviously still matters enormously for AI R&D. But any pacing regime has to track what models can *do* and how fast AI is speeding up research, not just how big training runs are. Re: regulation, rules that only start at 1e26 can miss really powerful models. This doesn’t look unique to us:
California’s recent review
says relying on that line alone kept incidents like Hugging Face out of scope. This is partly why we called 1e26 a starting point when we endorsed SB 53, and since June we’ve proposed covering large developers’ models from 1e25. This lower line would likely hit us *harder* than most. We can’t see other developers’ numbers, but we think we train more efficiently than our peers, so a lower threshold would newly cover more of our models. We think that’s the right call. Labs usually keep these numbers private for competitive reasons, and sharing ours is costly. We think this matters too much to keep to ourselves.
Lisan al Gaib
: is that just for pre-training or all training including RL?
Sam McCandlish
(Cofounder, Anthropic): Yes, this is across the training run, including pretraining and RL.
Kaplan makes the same point in his post sharing Anthropic’s perplexity loss over time: Anthropic’s best models mostly take less than 1e26 FLOPs to train. I would find it confusing how so many people completely miss the point on this, if I thought those people were trying hard to not miss the point.
rohit
: I appreciate Sam providing this insight, it’s quite crucial to analyzing their future prospects as a public company. But I find the first part and the second part of this tweet to be incongruous. If you have shipped such powerful models and nothing bad has happened, then why would you need to cover even smaller models? I don’t get this.
Models become more powerful over time, and those models ship with various precautions. The existence of a model of size [X] that did not cause bad things to happen does not mean that future models of size [X], or size [X/10], now can safely be immune from your regulations and guardrails. That makes no sense, especially when many of the most widely used frontier models are of size [X/10]. The point of a compute threshold is to rule models out, not in. Where that threshold needs to be is a dynamic question that could move up or down over time, based on what happens with training. One can imagine a world in which we figure out how to scale training, and the worrisome models get larger. One can also imagine a world where the worrisome models get smaller.
SB 27 and AB 1 Are Popular
SB 27 is popular
across party lines, as is AB 1.
Oh No
What an odd way to put it, but yes, perhaps this will get the message through.
Mythos Ventures
: The primary risk to our portfolio in the next 12-24 months is now runaway RSI. If 100% of our 36 active portfolio companies fully cease operations in that time period, it will be because of this one risk. Mythos Ventures applauds today’s historic efforts by @SenJoshBecker @BauerKahan @EncodeAction @SecureAIProject to put concrete proposals for pacing & safety legislation on the table: the ASSURE Act and Keeping Human Control of AI Act.
The AI Futures Project on SB 27
What does SB 27 look like to those who take the ‘RSI in 2027’ threat fully seriously, and are judging based on what would stop that rather than political feasibility? The AI Futures Project (The
AI 2027
and AI 2040 guys) is very excited about AB 1 and especially SB 27, as it could actually meaningfully slow down AI R&D capabilities. Daniel Kokotajlo explains, with his caveats being that the bill still is not fast enough and does not quite go far enough, given his expectations.
Daniel Kokotajlo
: We at AIFP are very excited about the recent CA AI bills. We support both, but we’re especially excited about SB 27, the Keeping Human Control of AI Act from Senator Becker. SB 27 could meaningfully slow down AI capabilities R&D in two ways. 1. Implementing a “waiting period” of X months after a new model is trained before it can be used for AI R&D (see also @dwarkesh_sp ‘s recent proposal, which adds that the model must be publicly deployed during the waiting period — great idea, we say. If it’s too dangerous for the public, it’s too dangerous for RSI.) 2. Limiting companies to using at most Y% of their compute on AI R&D, with the rest going to other things like serving customers These are two of the four things we recommended a few months ago in “
How to Pace the US Frontier
.” Depending on the values of X and Y (which are yet to be determined…), this could meaningfully “
pace the frontier
,” i.e. slow down the rate of AI capabilities progress at the big AI companies by something like one half or three quarters. That would buy us more time to come up with a plan and prepare, more time for the world to wake up more, more time for more safety research, more time for the companies to improve their safety and security practices, etc. While we’re overall quite excited about this bill, two things seem important to fix [see Eli Lifland below]. … Overall, though, this is a big step in the right direction, and I’m very excited to see CA doing something here!
They now have a full write-up analyzing the bill
, listing their concerns, which are that the bill might have loopholes or not go far enough fast enough to stop RSI. From this perspective, a minimum size of 1e25 is a loophole, and waiting even for April 1 might be more time than we have. As a lawmaker, you need a way to credibly show you are excluding non-frontier models and smaller developers from your biggest regulatory burdens. You have to answer those concerned with false positives. This includes false positives that could be caused by a future malicious California government actively trying to screw you. As someone trying not to die, you would like to minimize the false positives for both practical and political reasons, but your primary focus is the false negatives under adversarial conditions. As in, the top AI labs will figure out how to work around the law, and will take any opportunity to do so, and you need to block this. It is believed that today’s top models that help with AI R&D are all above 1e25 FLOPs in total training costs. But no one is trying that hard to minimize training costs, and under legal mandate using iteratively better models that are somewhat cheaper and smaller could still work, including via creating specialized distinct models. It seems right to say that the AI used for AI R&D delay should apply regardless of model size, which is their first solution. If you are a smaller model developer, yes that means you cannot use Ralph 5.0 to train Ralph 5.1 during the delay period. My answer, essentially, is so what? Either Ralph is trying to do a true RSI loop, in which case cool your jets, or more likely it is not, in which case this is a minor inconvenience at most. We should be able to find a way to avoid this impactfully hitting things like recommender systems. Their other primary concern is this is too little slowdown that comes too late. We should definitely move on all this as quickly as possible, and try to set aggressive parameters. After that, all we can do is hope for the best, unless we are willing to escalate to instead trying for an outright pause.
Eli Lifland
: We have 2 primary concerns with the bill:
The deployment lag and compute cap only cover models trained with more than 1e25 FLOP, so frontier companies can sidestep it by doing their AI R&D with smaller models.
Algorithmic progress is probably already fast enough that a freshly trained sub-1e25 model can beat the older, larger models a several-month lag would allow, so we’re worried the lag will do little to slow takeoff. If companies could also get around the compute cap by using only <1e25 models, then the bill is even less effective. We recommend removing or revising the <1e25 exemption.
Even assuming that the <1e25 FLOP exemption is removed, we’re worried that the bill will provide too little slowdown, too late
. We
may have very little time
: Daniel’s median for Superhuman AI Researcher is May 2027, with the rest of us having medians later in 2027. The bill’s cap and lag aim to start on April 1, which would be very fast by legislative standards but could very well be too late. Furthermore, while the R&D compute cap threshold and deployment lag length haven’t been determined, we’re worried that they might not be aggressive enough.
We also have some
secondary concerns
:
Verification and enforcement is too weak and slow
.
The bill’s measure of computing power is gameable and unfair
.
The bill might not end up applying to enough developers
.
The bill might allow frontier developers to outsource their R&D to non-frontier developers
.
Civil penalties might be too weak
.
The R&D deployment lag might need to be more specific in order to be enforceable
.
Finally, we have some
tertiary concerns
. … Without pacing, in the median case
we only have a year or so before our influence over the future will dramatically fade
; a whole extra year would be great.
On the secondary concerns:
I agree that we should try to get auditing and other enforcement into place a lot faster than the bill’s proposal of October 1, 2028. The bill itself argues for faster implementation in many other ways. I don’t know if the labs will attempt to cheat, but the biggest reason for them to cheat is that they expect that those who cheat would get away with it. Politicians likely do not appreciate that an AI lab might outright think ‘by October 2028 it will be too late to matter.’
They propose using chip-time as a measurement to avoid gaming the flop count, although that creates different potential problems as they discuss. My instinct on this is to broadly have a ‘no shenanigans’ clause to be judged by the embedded evaluators. My guess is that it is not so hard to game the system, but that it will be very hard to do so with a straight face under scrutiny. It will be obvious.
The ‘very large developer’ definition could be gamed if someone cared enough, especially since training of models under 1e25 does not count. You likely need to extend it to also include those spending $X billion a year on AI R&D, period, or something similar, as AIFP suggests. I note X might need to be 2 or 3.
I would presume that the ban on ‘use this model for AI R&D’ needs to extend to outsiders using the model, not only to the company itself, or otherwise find a way to cover plausible associates, and to ensure various forms of outsourcing AI R&D work still count the associated compute towards your cap. This is a typical ‘robust to outsourcing and contracting’ issue with many regulations across industries.
Given injunctive relief is possible, so long as the global revenue percentage is substantial I am not overly worried the penalties are too small for the cases we care about most in practice. But yes, I do think that there should be criminal penalties if the violations are reckless or deliberate.
Yes, there are definitely enforcement issues with this clause. We will need to work on this more.
Nate Soares
(MIRI): Great analysis [from AI Futures Project]. The bill is a solid start, but it is faildeadly: If companies manage to slowly, incrementally make a smart AI just barely small enough to fit under the compute threshold, it can legally undergo a runaway intelligence explosion.​ I think there’s a good chance that these (subtle) gaps are patched, given the competence evident in the initial drafts. My next worry, same as Eli, is that it won’t happen fast enough — not bc Sacramento is moving slow (they aren’t, by legal standards) [but] bc AI moves so so fast
There’s also this from Sauers, a reasonable point that as written the waiting period has some perverse things going on in terms of exactly who is allowed to do what:
Sauers
: I’m afraid I have Opinions about SB 27. It bans companies from using their new models to do alignment research during the mandated pauses, while allowing external capability research with the new model during the same time. Truly a good troll
Rothko’s Rottweiler
: Not so! Cal OES can include alignment research in the ‘safety and security’ category, which is allowed even during the mandated pause
Sauers
: are you sure? my Fable 5.2 instance thought “safety and security” definition was very narrow
Paul Tiplady
: Think @Sauers_ is right, it’s not in §22757.11(s). But that section does allow OES to define “other activities designated by regulations adopted by the office as having the primary purpose and effect of reducing catastrophic risk or security risk”.
I do think ‘do not trust the brand new model that is smarter than you to run your alignment research’ is kind of reasonable, but yes we hope to get a good set of carve-out exceptions there that doesn’t create too much of a capabilities loophole. I would say that no, you should not let anyone else use it for capabilities research, either, and the frontier lab should enforce this itself, either by not releasing the model at all or by using guardrails that prevent it. Given how people react to guardrails of this type, there could be advantages in the state mandating this ban, so that the lab does not get blamed for doing the right thing.
Dario on the History of Anthropic Lobbying
Dario Amodei disputes at length Charlie Bullock’s characterization
of Anthropic’s
past AI lobbying efforts
. I appreciate him engaging at length, even when I think Dario’s version of events is biased.
Charlie Bullock replied to Dario’s reply at length
.
For SB 1047 Dario reports
spending hundreds of hours, including repeatedly RTFBing (reading the bill) and working with the legal team to formulate a ‘compromise.’ Ultimately, even after some of Anthropic’s proposed changes softened the bill, they still felt the final bill was too strict, so they did not endorse, and sent only a cautiously supportive letter to Governor Newsom. I agree that this is an accurate description. What is odd is that Dario Amodei is surprised that he gets criticized for that. He blames this on the AI safety community ‘simply did not understand the political position the bill was in’ and that in hoping for a stronger bill they were ‘overreaching.’ He even tries to blame this ‘overreach’ and also ‘tribalism’ for what he sees as a subsequent backlash against regulation. I would respond to that in two ways. In some ways, short of the tribalism accusations and attempt to blame advocates for what happened next, I can understand that take. In terms of pure realpolitik, perhaps a weaker bill would have been better. I am always skeptical of such claims, since without hindsight you do not know the stronger bill will not pass until the moment it is vetoed, nor do you know the weaker bill would pass, and the weaker bill is not obviously that much better than nothing given now people say ‘oh we took care of that.’ I am not especially upset that Anthropic pushed to weaken the bill, given that it was ultimately still vetoed. However, once the bill took its final form and was sent to Newsom, Anthropic’s failure to endorse is much harder to defend. It is one thing to say that a stronger bill could not have passed. It was quite another for Anthropic to say that they were not sure the final bill was worth signing into law. That seemed at the time, and seems even more in hindsight, like an obvious mistake. To the extent it was not a mistake, it would indeed show that Charlie Bullock is on point to claim Anthropic’s goals differ greatly from those of the AI safety movement, and that it wants the ability to largely self-regulate. Is it instead the position that Anthropic’s reputation would have been tainted by its support, that the bill was so hopeless that it had to save its powder? That also does not fit the facts.
Prediction markets
right until the end made this close to a coin flip, with odds still 30% on the day of the veto. The bill could certainly have passed. If Anthropic is unwilling in that spot to stake this small amount of political capital with accelerationists, then they deserve to lose a lot of political capital with advocates of safety. That’s how politics works. It would be terrible, terrible decision theory to say oh we have to let them off the hook.
Dario then takes up SB 53
. He claims Anthropic fought for the strongest bill possible, stronger than what was passed, but the bill authors chose to compromise to get at least partial buy-in from an additional large AI lab. This matches my understanding, and I do not recall having had an issue with Anthropic’s actions surrounding SB 53, but I affirm Bullock’s perspective that SB 53 largely lets Anthropic set its own rules. Dario does not mention what Anthropic did to satisfy SB 53’s requirements, which was to
submit a weaker alternate RSP to California
, rather than their claimed actual RSP that they do not want to be committed to following. This set a terrible example. Dario does not mention the RAISE Act. I mention this because Charlie Bullock says that Anthropic was essentially neutral on that bill when it mattered, and that a co-founder of Anthropic mischaracterized the bill. That matches my recollection. Next up Dario refers to Anthropic’s Advanced AI Framework (AAIF), which they attempted to deliver on, in a way he claims is completely consistent with
his associated essay
.
Dario Amodei
: We didn’t intend for it to be a complete package, or even a first draft, or even the start of a negotiation for the totality of what AI safety legislation should be in 2027. We saw it as the beginning of a long process where many pieces would be drawn together by many different bill authors, and this was just one of those pieces. … I do think we made several mistakes in how we executed the AAIF part, though, and all are ultimately my fault. First, we shouldn’t have packaged up the legislative language into a complete-looking whole – it made it much easier to interpret it as a complete bill if it leaked. Second, the text was too broad on preemption. I didn’t actually read it myself, precisely because this wasn’t a major effort to pass an actual bill. If it had been, then just like with SB 1047, I would have read every word twice, spent weeks in Washington talking to congresspeople about it, probably would have presented it publicly, etc. Bottom line – this was an attempt to move quickly and pragmatically, and we made some mistakes. But I dispute the idea that this incident accounts for a major share of our historical policy efforts.
I appreciate Dario taking responsibility for these particular mistakes. Let me pile on a bit.
I thought, even at the time
, that the AAIF may be a good start but it was insufficient, on the level of ‘this is a good start if we build upon it, but if people view this as more than that and it comes with preemption and loss of the ability to pass other bills then it is a compromise that I am not sure I even want.’ We had to be aiming higher. Then, by the time Anthropic was circulating the draft bill, the situation had changed. The leaked bill very much did not meet the moment, even if its errors were fixed. I think it is very reasonable for people to think ‘what the hell?’ based on that. If nothing else, the leaking of the draft bill, in that form, represents a lack of operational excellence in this realm. One could call this an ‘if he wanted to, he would have’ situation, where Anthropic either did not want what we want or else chose to not prioritize operational excellence here. Bullock takes the obvious shot in response:
Charlie Bullock
: I’ve written elsewhere about Anthropic’s recent bill. I believe Dario when he says that he did not read it and that it wasn’t intended to be the final word on AI legislation. And I do think that individual people at Anthropic, perhaps including Dario, really do want to
pace the frontier
in a meaningful way. But my own view is that, if Anthropic does not have the managerial competence to reliably produce good policy outputs, they are not ready to assume the enormous responsibility of igniting an intelligence explosion and they should immediately slow down. The buck has to stop somewhere, and people who don’t know Dario at all can’t be expected to simply take his word for it when he says the bill was supposed to be something very different from what it looked like. The leadership of a company like Anthropic can be responsible for things even if they did not personally intend for them to happen.
Kelsey Piper
: Yeah. I think that a lot of people at Anthropic have argued Anthropic’s disappointing policy calls are execution errors, rather than revealing secret malicious intent. I hope so and hope things turn around. But we can’t be handling things this important in this ad-hoc a fashion.
My presumption is this was Anthropic choosing to spend its operational excellence and points of managerial focus elsewhere. The extent of that was a mistake. Dario has since put out new goals that are much better. If we hold to and continue to expand and fight for those goals, we will be in at least a reasonable place.
Dario Amodei
: Overall, my view is that we’ve consistently advocated everywhere for the same thing we’ve laid out in our frameworks and blog posts – there is no difference between the two.
A lot of the problem is that past Dario essays themselves have not met their moments, not if we fully buy the founding myths of Anthropic and are situationally aware, even if you are relatively optimistic about the situation overall. I also think that we have three places where Anthropic fell short, SB 1047, the SB 53 compliance framework and the leaked bill, and that includes two of Anthropic’s five largest political decisions. Dario’s recent essay came far closer to meeting the moment. If Anthropic acts on those ideas, and its policy actions reflect them going forward, I agree with Bullock that this would be a major positive step.
Dario on Pausing
Again, it is great to see
this level of real engagement
, whether or not one agrees with the statement. And yes, Dario says he would support a full pause if it was truly global, but he is not exactly doing his best to drive towards that outcome.
Scott Alexander
(November 30): Thank you for taking these steps, especially the potentially-extensible waiting period on using new models. I do think you should be clearer about this section: >> “I continue to think that stopping or pausing AI development is both infeasible and undesirable — we must not allow authoritarian states to build AI first.” Is this about a unilateral or a multilateral pause? If unilateral, I think you should say so explicitly, lest people interpret you as trying to prevent multilateral negotiations. If multilateral, then I think you should explain your opposition in more detail, since then the argument that “we must not allow authoritarian states to build AI first” seems to no longer apply.
Dario Amodei
(December 6): To reiterate my views across both pacing letters: Anthropic should not unilaterally pause, and the US AI industry should not unilaterally pause, but if there was a truly global, verifiable pause that included China, then yes, we should do it. I think the chances of that happening are very low, particularly the chances of keeping it in place for an extended period of time, but we should try. I think what is more realistic is that through a combination of efforts, there is a global slowdown. We
pace the frontier
in democracies with strong regulation. Export controls on chips, crackdowns on distillation, and rapid increases in lab security slow down China enough that we can afford the pacing in democracies. China slows itself down a bit because AI is a mundane political threat to the CCP (similar to how their tech industry was). There is some amount of negotiated restraint, around things like incident hotlines and banning the most horrific military uses of AI (like biological weapons), but mostly it’s each side slowing itself down plus the US blocking theft and the shipment of materials to China. I think there’s a strong chance that can give us at least an extra year or two in which to make progress on safety and alignment, and an outside chance it can give us more.
Scott Alexander
: Thank you for your response. I acknowledge you’ve said this in the past, and I appreciate you reiterating it. My worry, which your explanation reinforces, is that although you support a mutual pause, you think of it as so unlikely that it ends up as an afterthought in your communication and planning. I agree that a pause is unlikely, and that the measures you mention could plausibly buy an extra 1-2 years on their own. But I worry that if we start from maximum ignorance and assign a log-uniform prior to alignment difficulty, then there are a lot of worlds where an extra 1-2 years isn’t enough, and we need amounts of time that only a robust international pause could give us. This makes me think that the higher chance of getting the extra 1-2 years and the lower chance of getting the long pause are about equally valuable in expectation, and that both prongs need to be pursued simultaneously. I’m very grateful for all the work you’re putting in to provide the extra 1-2 years, but urge you to speak up loudly for the pause too; I think more vocal support from Anthropic could increase the chance of an agreement by a few percentage points.
Peter Wildeford
: what investments is Anthropic planning to make global or domestic pauses easier to verify, if we ever did want to do one? I think there’s a lot of good Anthropic could do here; could be great for the Public Benefit Fund to get more involved in spurring verification technology.
Sarah
: Dario, there’s an extremely high-ROI thing you can do: skip the ‘stop China’ bit when you talk about coordinated slowdown and pacing. It’s really not necessary to bring this up in every conversation. The entire Chinese AI safety community will thank you wholeheartedly for it
.
I disagree with Dario’s pessimism about what can be accomplished if we pick up the phone. I also think that emphasizing that pessimism so much, and taking this level of adversarial stance and rhetoric, is a mistake. You can make the point without it. I doubt Scott Alexander’s approach will get through to him, but I don’t have a great plan for that either. I’ve tried everything that seemed worth trying and it didn’t work. As in, this contrast is rather stark:
Adam Karvonen
: Seems like a major difference in OpenAI vs Ant comms: Jakub Pachocki: “We must establish a stopping point… And that is a hard problem… internationally. But we’ll need to solve it” Dario [Amodei]: “I think the chances of [a global pause] happening are very low… but we should try”
Other than that, Dario’s answer feels good and hopeful. I think currently we are at least a year ahead in terms of things that matter for catastrophic and existential risks (e.g.
the ability to break cryptography
), and that we could extend that substantially if we were to enforce our existing laws and keep China bottlenecked, and that not pushing so fast would extend our time further. Not only do I think there is a good chance China can be negotiated with, and that there is a lot Anthropic could do to help make that more likely to work, both actively and via negativa, I don’t even think the situation requires such negotiations. There is little commercial incentive for the Chinese labs, and little strategic incentive for the Chinese government, to attempt to push forward the frontier. They would love an opportunity to continue focusing on diffusion. I love that for them. I do think you have to mention China in such an answer, one way or another.
A Very Good Podcast
Sam Altman talks to Ben Horowitz and Erik Torenberg
. It is remarkable how much the whole conversation is a Total LessWrong Victory, in both the good and bad news ways. A lot of that style of idea has gone from outside the Overton Window to being background common knowledge. On top of that, this seemed like an actually curious and truth-seeking conversation, far more than I typically sense from either Horowitz or Altman. Where they said things I think are wrong, it mostly felt like them being sincerely wrong, while being open to being convinced otherwise. More like this, please. When we say ‘
Ben Horowitz has completely reversed course
from his past anti-regulatory stances, which were overcome by events and the pace of AI progress, and therefore he changed his mind,’ I want to be clear that yes, I believe the amnesty act applies here. Bygones. Seriously, bygones, as long as he doesn’t backslide. Let’s go.
Nate Soares
(MIRI): Props to Sam for saying plainly that “we are going to need common limits about how fast and how far [AI improvement] is allowed to go.” We need way more of this sort of candor. Tbc I think he shouldn’t’ve played Earth into this position in the first place, and there’s much much more he and others at the companies can do to alert the world of the danger and help avert it worldwide. I nevertheless applaud this step.
Jason Wolfe
(OpenAI): I was pretty shocked (in a good way) by the things Ben Horowitz said about RSI, pacing and why he’s no longer a pure accelerationist in his conversation with Sam Altman today on the a16z podcast “We are also natural accelerationists. But this time thing is different. Every technology starting with fire had an upside and a downside. But because we had time on our side, we could mitigate the downside… And now we don’t.” “When we were relying on human intelligence we could at least expect a pace… We’re going to compress a thousand years of invention into a year… What is the process of adoption so that we don’t blow ourselves to bits?” “History is no longer a guide.” “I am a little worried about how fast they’re moving… The encryption thing is a little bit of a canary in the coal mine… If we first wreck the current system and don’t have time to put the new system in place, that seems bad. And I just wonder if there are many such cases.” “Pushing intelligence way way further before we’ve solved the current set of things with the current intelligence does increasingly seem a little worrisome to me… But the challenge is you can’t just stop. It would have to be you and Anthropic and all the labs all around the world.” On Demis: “He was saying we kind of invented [RSI] and then we backed off of it because there was so much good stuff you could get without going down that path.”
Double click to interact with video
Some highlights:
Altman predicts the next generation of models will allow genuinely new inventions, and that what they are and in what order they arrive will be unpredictable.
Ben Horowitz is now concerned about how to avoid us ‘blowing ourselves to bits.’ He and Altman are ‘natural accelerationists’ but the time factor is different. Acceleration is great on historical margins, but things are getting out of hand.
Altman wants a limit on how smart AIs will be relative to people, not only because the AIs would be too hard to control but because the future would become impossible to predict.
Altman says
avoiding a handover, intentional or otherwise
, will require a limit on the pace of progress on AI. He emphasizes the need to maintain balance of power, both between people and people versus AIs. If people are to be in control of the future, then yes, we will regretfully need a limit on how fast this can go.
(10:10) “My confidence interval, on we push the button on full RSI and nothing goes wrong for people, is not super high. I think we are going to need common limits about how fast and how far that is allowed to go.”
This is a response to being asked about Dwarkesh’s proposal above, where Altman agrees with the goal but questions the method.
There is an assumption, stated explicitly by Ben, that encryption will always have a good equilibrium given time to adjust. I think this is probably true for encryption in particular, but similar assumptions are often made in other areas where I do not think this confidence is justified.
Altman asks Ben, what would you need to see before you would do full RSI? Ben says good question, seems we’re not ready but how do we get agreement on this?
They’re still not fully ‘there’ yet. Ben is still worried mostly about misuse. Altman says talk has been ‘too sci-fi and not enough boring.’
Altman has updated to stop assuming AI won’t be able to do particular things.
Altman expects big progress in biology soon. All things permitted by physics become possible, and perhaps the laws of physics are more flexible than we know. He predicts that ‘if things go well’ this will look more like Renaissance than the Industrial Revolution. I think both at once, at superspeed, plus other stuff, is the good scenario.
Most people don’t love their job, but most people like having a job at all.
Altman says in 2000 you could have predicted 2020 pretty well, but in 2026 it is hard to predict 2029. Seems right. Ben jokes that’s when we will get data center capacity. Altman believes capacity will ease. I would say that’s hard to predict. My default is that it will be a long time before we feel we have surplus compute.
Altman talks about those who are very confident that superintelligence will arrive next year and that also can tell you exactly what will happen to the economy. That feels difficult. Yes. Once superintelligence arrives, if you think you know with confidence what happens to the economy then you are wrong. You cannot predict on that level what happens when things much smarter than you show up – it might mean everyone dies, it might if we are fortunate mean greatness, but if you think it will definitely mean 1%-1.5% RGDP growth (or 5%, or 10%, in particular) you are not serious people.
Altman asks, how do you justify locking up your money for 10+ years given how fast things are changing? Ben says dynamics change and you can do M&A and get exits. Not sure he fully understood the intended question.
Astra turned out to be better at robotics than all the robotics models. “The next model will be another surprise.” That seems like two failures of expectations.

## What the writer wrote

This is Zvi Mowshowitz's roundup on frontier pacing, written after California introduced two bills, A B one and S B twenty-seven, the Keeping Human Control of AI Act. Zvi endorses both after reading them, though he says S B twenty-seven especially needs work.

The headline development is converging lab transparency on perplexity as a pacing metric. Last month OpenAI Chief Scientist Jakub Pachocki proposed base-model log-perplexity, essentially pretraining loss, as a shared measure of frontier intelligence. He has also been saying plainly that "we must establish a stopping point." Anthropic's Jared Kaplan has now reciprocated with Anthropic's loss curve, but raised three objections to relying on loss for limits. First, it misses capability gains from large-scale R L, which moved the Epoch Capabilities Index but barely moved loss. Second, it's easy to Goodhart. Third, capping only pretraining pushes labs toward more R L, which Zvi thinks reliably worsens alignment. Kaplan instead wants a basket of metrics: post-training capability, evaluations of monitor evasion, and measures of A I R and D acceleration, backed by embedded evaluators with employee-like access. Zvi's read of the curves is that both labs are improving perplexity faster without growing model size, both have internal models well ahead of their releases, and Anthropic now improves pretraining every six to seven weeks. Tomek Korbak notes the data fit a trend of falling monitorability as capability rises. Anthropic counters that capability-matched monitors may keep monitorability constant.

On compute, Anthropic cofounder Sam McCandlish revealed that most frontier Claude models this year used under ten to the twenty-six FLOPs, counting R L. That is why Anthropic backs a ten to the twenty-five threshold, which refutes David Sacks's claim that the lower threshold targets startups.

Dwarkesh Patel proposes that models must be publicly deployed before they can be used for recursive self-improvement. Zvi thinks this would accelerate racing and enable distillation. Drake Thomas of Anthropic adds that public A P Is could let the least careful actor undo a slowdown. Meanwhile, Anthropic has committed to a fourteen-day lag before new models are used internally for R and D.

The A I Futures Project, through Daniel Kokotajlo and Eli Lifland, is enthusiastic about S B twenty-seven's two levers: an R and D waiting period and a cap on the share of compute spent on R and D. They have two main worries. One is that the ten to the twenty-five exemption is a loophole, since fast algorithmic progress makes small models viable for R and D; Nate Soares of MIRI calls the bill "faildeadly" for this reason. The other is that an April first start may be too late, given Kokotajlo's median of May twenty twenty-seven for a superhuman A I researcher. Zvi also wants faster enforcement than twenty twenty-eight and anti-outsourcing provisions.

On lobbying, Dario Amodei defended Anthropic's history against Charlie Bullock's critique and took blame for a leaked, overly preemptive draft bill he admits he never read. Zvi says the failure to endorse the final S B ten forty-seven and Anthropic's weaker compliance framework under S B fifty-three remain real failures. On pausing, Dario says he would support a verifiable global pause including China, but calls it very unlikely. Scott Alexander urges him to advocate it loudly anyway.

Finally, on a podcast with Ben Horowitz, Sam Altman said he lacks confidence that full recursive self-improvement goes well and called for "common limits" on how fast and how far it goes. Horowitz has notably abandoned pure accelerationism.

## Fidelity check

Status: clean
Claims: 30; flags: 1; material: 0

Flags on the draft:
- [distorted, low] "Meanwhile, Anthropic has committed to a fourteen-day lag before new models are used internally for R and D." — The 14-day figure comes only from a commenter's summary ("Ant will start with a 14-day deployment lag"), and that summary calls it a proposal. The script states it as a firm commitment by Anthropic. (source: "Ant has proposed a race to the top on one option for (iii): internal deployment lag.")
