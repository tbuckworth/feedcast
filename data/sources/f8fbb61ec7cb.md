# Reacting to Dario’s “We Must Pace the Frontier, Part 2”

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

Title: Reacting to Dario’s “We Must Pace the Frontier, Part 2”
Author: Eli Lifland
Published: 2026-12-01

Content:
Yesterday, Dario published a blog post titled
We Must Pace the Frontier, Part 2
. We commend Dario for writing up his thoughts publicly.
In this post, we’ll share our reaction to Dario’s post, informed by the work we’ve been doing on pacing over the last few months. As a whole, while we think the post is a step in the right direction, we have some serious disagreements.
Two important high level disagreements:
Dario appears to think that we can make the risks “very small” “with the right choices” without relying on international coordination. He doesn’t explicitly say this, but he mentions international coordination sparingly during the essay, seemingly implying that achieving very small risk is likely feasible with just domestic slowdown.
Our view is that in order to get risk very small, many years of slowdown are required; since the US lead over China is nowhere near that long, international coordination is likely required. We do not think that we are just a year or two away from figuring out with high confidence how to make superintelligent AI aligned, even taking into account the nebulous plans the AI companies have of using AI to accelerate the safety research.
Dario says: “I continue to think that stopping or pausing AI development is both infeasible and undesirable — we must not allow authoritarian states to build AI first, there are great benefits to AI, and I believe it is possible to build AI safely (if we ever came to believe differently, we would stop).”
Our view is that the best course of action is to pause AI R&D as soon as possible in order to buy time and signal seriousness to China,
1
then try very hard to negotiate an international slowdown deal (e.g.,
Plan A
or
Plan S
). If, and only if, the deal negotiation doesn’t work and the CCP seems determined to race to superintelligence come what may, then we should resume development as slowly as possible without losing to China, while pursuing various strategies to slow down China in order to buy time (
Plan B
). Our overall primary goal should be to prevent the development of existentially dangerous AIs until we know with high confidence how to build those AIs safely. More details in a footnote.
2
A summary of the rest of our reactions:
We disagree with Dario on the promise of
AI R&D compute caps
vs. “blocking the training or deployment of models that reach certain capability thresholds without corresponding improvements in safety and security”. See our recent post,
Safety-case-based pacing is not the right way to pace right now
.
We’re excited about what Dario calls “waiting periods” between models being developed and models being used for AI R&D. We project that the recommended 60-90 day period would push back the development of AIs capable of fully automating AI R&D by a median of about 2 months, and the development of AIs capable of automating nearly all white-collar work by about 3.5-5 months; this is helpful, but we’d recommend making the period longer. Dario’s commitment to adopt, as an experiment, a 14 day waiting period is non-negligible: we predict that adopting it throughout takeoff would push these milestones back by a median of about 2 and 4 weeks respectively. It also seems good from the perspective of practicing this pacing technique.
From a capabilities delay perspective, delaying a pretraining run by 6 weeks (while not stopping R&D) seems like less of a big deal than the 14 day waiting period would be if adopted throughout takeoff. Our modeling says that the pretraining pause pushes the arrival of dangerous capabilities back by a median of only 2-3 days, though we think it’s underestimating the delay by a small amount.
Reactions to proposed principles for AI Legislation
Dario: Risk Assessment Requirements: […] Companies should be required to complete risk assessments (including for alignment, monitoring, and security risks) each time they commence training or internal deployment of a new frontier model, and publicly disclose serious incidents attributed to that model.
Testing and Auditing. In addition to risk assessments by the company itself, frontier AI models should go through rigorous, mandatory testing by government agencies and/or third-party organizations they license.
Embedded Evaluators with Employee-Like Access.
All frontier AI companies should be required to grant roughly employee-like access to embedded evaluators who can independently assess whether the company’s safety practices and risk controls are adequate, and verify that they operate as described.
We support all three of these.
Dario: The government should have the ability to block both commercial model releases and internal frontier training/deployments if they present an unacceptable risk to the public, although such decisions should be subject to a well-defined administrative process to avoid arbitrary, secretive judgement calls.
Contested judgment calls relating to blocking model releases and internal training/deployments seem intractable to avoid, given the current state of the science of risk assessment. That said, we agree that the government should have this ability; while there are many huge problems with this, it’s better than trusting the companies to accurately weigh the risks and benefits of their own activities in the interest of the public.
Dario: A Speed Limit to Prevent Full RSI. Recursive self-improvement (RSI) — the process of using AI models to improve the next generation of AI models — has quickly gained attention in AI policy. However, it is often treated as a binary when in fact it is a broad spectrum of activities. At one end, Anthropic and other AI companies have for years used AI models to improve the efficiency of mathematical operations performed by our chips, to write code for filtering data, and for many other mundane and unremarkable activities within our companies. At the other extreme, one could imagine future AI models that autonomously build their successor, which in turn builds its successor, all without any human intervention and understanding. AI isn’t yet capable of this latter feat (which we might call “full RSI”), but it may be capable of it in the near future, and I believe it would be dangerous and ill-advised for any AI company to do it. What we need is a principled way to draw a line somewhere between these extremes. A promising proposal for doing so is to impose a “waiting period” — set at perhaps 60 to 90 days initially, with discretion for a qualified agency (see below) to increase it substantially — during which a frontier AI model with significantly greater capabilities cannot be used to enhance the capabilities of future frontier AI models.
We think this “waiting period” style of pacing is promising. For example, we’ve written about it previously
here
and under the name of “deployment lags”
here
. A 60-90 day waiting period is a good first step, but it alone wouldn’t slow down the intelligence explosion by nearly as much as we’d want: our modeling predicts that generously assuming this waiting period was implemented in January 2027 and applied to every incremental model improvement,
3
this would push back the arrival of Superhuman AI Researcher (SAR) by about 2 months and the arrival of Top-Expert-Dominating AI (TED-AI) by about 3.5-5 months (a SAR is top-human-level at AI research, fully automating AI R&D; a TED-AI can automate nearly all white-collar work).
4
Both of these numbers have high uncertainty and represent the median across wide distributions; you can explore an example trajectory
here
.
5
We support an agency having discretion to increase this number, but we also think it should start out higher.
We’re also worried that framing a modest waiting period as a method of preventing full RSI seems off; it pushes back the date of full RSI a bit, which is good, but on its own it doesn’t come close to avoiding what Dario calls full RSI: “AI models that autonomously build their successor, which in turn builds its successor, all without any human intervention and understanding.” In our modeling, a 90 day waiting period makes the time from SAR to TED-AI a median of 1.6x longer. With the waiting period, there is still competitive pressure to move toward full RSI. Conditional on humans not understanding what’s going on, it seems of less comfort to have a modest waiting period within the fully automated research organization.
Dario: Pacing the Frontier. In my September essay on pacing the frontier, I suggested that legislation should moderate the rate at which AI capabilities advance across the industry.
We strongly support pacing legislation.
Dario: The methods I mentioned include (a) limiting the amount of compute that can be used for AI capabilities R&D and (b) blocking the training or deployment of models that reach certain capability thresholds without corresponding improvements in safety and security. Although I remain open to both, I am currently more enthusiastic about (b), because it more directly incentivizes making models safer, rather than merely slowing the development of models that may or may not be safe. To implement (b), legislation could direct a qualified agency (such as CAISSI) to implement a set of capability thresholds and safety/security requirements, and block the training or deployment of models which don’t meet these requirements.
We disagree with this: (a), i.e. an AI R&D compute cap, is one of our two favorite pacing methods along with the “waiting period” discussed above. We’ve written about it at
pacing-ai.com
.
We are wary of methods that condition pacing on safety/security interventions. These safety-case-style methods are more precise and good to aim for in the long term, but given the current state of risk assessment we are worried that they are all too easily corrupted by the AI companies and more generally by the incentives of the race, leading to safetywashing. That said, we think they’re better than nothing. We think that if this sort of regime is implemented, it should include restrictions on R&D rather than just blocking training runs; if you allow a buildup of AI research progress that’s not implemented in training, it can diffuse and be stolen by other actors. One way to frame this is that there should be risk assessments attached to doing AI R&D, not just to training or deployments. See also our recent post,
Safety-case-based pacing is not the right way to pace right now
.
Reactions to voluntary actions
Dario: Risk Assessment Requirements. [...] As a further step in this direction, we recently began doing risk assessments for internal training and internal deployment, and we will continue to do so for frontier runs going forward
As suggested above, we think that risk assessments should happen for AI R&D, not just training or internal deployment, given that research progress can diffuse or be stolen. Perhaps the risk assessment for internal deployment is meant to cover this, but progress can be unsafe without requiring an internal deployment of a smarter model.
Dario: Testing and Auditing. We have long done testing of our AI models before release, both internally and with third-party organizations and governments (including METR, UK AISI, and CAISSI). But as the capabilities of our models have continued to advance, we’ve been raising our safety standards for model release and for internal deployment. Our approach has led us to accept costly delays to both commercial release and internal deployment. For example, we recently paused the general release of new frontier models (pushing back some model launches) until we can improve our misuse classifiers — we found they were not yet at the standard that we believe more capable models require. We also delayed full internal deployment of a frontier model, limiting its use while we continued testing and strengthened our monitoring and controls.
It’s of course hard to verify from the outside, but to the extent Anthropic has substantially delayed deployments for safety reasons, we applaud Anthropic’s willingness to eat some cost to do what they think is best for safety. That said, we think delaying public/external deployment was more likely than not net negative due to decreasing societal awareness; see more
here
.
Dario: Embedded Evaluators with Employee-Like Access
We’re strongly in favor of this.
Dario: A Speed Limit to Prevent Full RSI. As a first small step towards a speed limit to prevent full RSI, Anthropic will adopt, as an experiment, a short waiting period of the type we proposed in the previous section. For the first 14 days after training each model that advances the frontier of capabilities, we will not apply that model to research aimed at improving the capabilities of future AI models. This is much shorter than the 60+ day period I refer to above. But even a limited delay is enough to prevent the tightest version of the RSI loop (where a new model immediately starts improving the next) and give human researchers more time to study a new model before it contributes to the next one. We may increase the number of days over time.
Taking this concrete step seems great from the perspective of practicing this pacing technique to see how well it goes and improve its application. The 14 day waiting period itself is non-negligible from a slowdown perspective but pretty low; our modeling predicts that it results in a median delay of roughly 2 weeks to Anthropic developing a Superhuman AI Researcher, and 4 weeks to Top-Expert-Dominating-AI (see
here
for an example trajectory).
6
This might be an overestimate in a few ways: it assumes that there is currently no gap between a model finishing training and its use for AI R&D, and that the waiting period applies to every capability incremental improvement (even if minor).
Dario: Pacing the Frontier. We recently decided that, to train the next generation of models, we would require a higher standard of alignment and security than we had at that time. We therefore delayed the pretraining of our next model by at least six weeks, from November to January, primarily in order to give us time to improve the security guarding its model weights and the quality of its alignment. A six-week delay is very substantial [fn: We have not paused smaller-scale internal R&D, which will allow us to make up some (but far from all) of the delay. For future levels of capability and future required levels of security, it could make sense to pause all internal R&D rather than just frontier training, in order to avoid an overhang of compute multipliers.] in a race where US frontier AI companies are rarely more than a few months apart (and rarely more than 6-12 months ahead of Chinese models). This delay was not due to any safety or security incidents or a credible concern that such an incident had occurred — we undertook it proactively, to hold ourselves to a higher standard of safety. We will extend the delay if we are not satisfied with our safety and security progress by January.
Our view is that this 6-week delay in a pretraining run is less of a big deal from a slowdown perspective than the 14 day waiting period would be if followed throughout takeoff. As Dario clarified in a footnote, they didn’t pause smaller-scale internal R&D, only the pretraining run itself. This means that research progress continues to be built up and can simply be included in the later training run.
7
While there is nonzero AI progress delay due to (a) not getting to work out issues specific to large-scale pretraining runs during the delay and (b) a delay in upgrading the models used for AI R&D, the delay seems plausibly quite small. Naively plugging a 6 week pretraining pause into our modeling yields a median Superhuman AI Researcher delay of ~2.5 days assuming the freed-up compute is spent on non-capabilities-increasing activities, and ~2 days assuming it goes to R&D (see
here
for an example 2-month pause trajectory).
8
The delay is slightly smaller at later capability milestones, unlike with the waiting period. In practice, the delay might be a little longer because the modeling doesn’t take into account the effect of not getting to work out issues specific to large-scale pretraining runs. Still, the delay seems likely to be smaller than that resulting from a 14 day waiting period (which, if adopted throughout takeoff, pushes back SAR/TED-AI by a median of 2/4 weeks).
Dario’s footnote says that continued R&D will make up “some (but far from all)” of the delay. That is right for the next model, which arrives weeks late. But the delay to key capability milestones, closer to what we actually care about, is likely only a few days, and much lower than 6 weeks. This paragraph substantially oversells the magnitude of the consequences of this pretraining delay.
Dario: The delay allows us time to advance the following goals in the period before we train a new and more powerful class of models:
In recent months we moved dozens of technical employees, primarily from RL, pretraining, and inference (the key capability teams) to alignment, security, monitoring, and safeguards projects for the indefinite future, and we are now moving over 100 more. This constitutes a substantial fraction of those teams and includes several of our most senior capabilities team leads.
We’re especially excited to hear this.
Dario: We have set up highly restricted computing clusters, and begun requiring them for inference and training of our most sensitive frontier models. They are designed to make model weights much harder to steal. This is an early stage of a larger weight-security program, which we will keep strengthening before we train our next model. We are also planning to move research to similar environments, to make algorithmic secrets harder to steal.
We have found and fixed over 18,000 security issues in Anthropic’s internal systems. This may sound like a lot, or like we were unusually insecure before, but this is in fact representative of what AI-driven vulnerability discovery is finding across the industry, and we are determined to rapidly use our best models to find and fix vulnerabilities.
We are currently working to replace as many third-party dependencies as we can with internally built software, the secure construction of which has been sped up by Claude.
We have a rapidly growing effort dedicated to cleaning up our RL environments and pretraining data to improve the resulting models’ alignment.
We have started efforts to make alignment and monitorability safety assessments of every new significant algorithmic advance before including it in model training.
All of these uses of the delay seem reasonable. We are worried that Anthropic is much more optimistic about alignment than us. We think that current alignment evaluations or anything like them can show that a model is unsafe but cannot show that it is safe, or at least not confidently.
Zooming out
While we appreciate Dario’s transparency and agree with some of the steps Anthropic is taking, we are on the whole extremely concerned about AI’s effects in the near term (e.g., the next 1-2 years). We think there’s a wildly unacceptable level of risk of AI takeover and human extinction, and because Anthropic seems to be in the lead, we think much of the risk comes from Claude. As we outlined at the start of this post, we have serious disagreements with Anthropic about the likelihood that they will be able to reach very low levels of risk without years-long slowdowns. We hope that the US government decides delaying the development of existentially dangerous AI is a top priority and regulates AI domestically while attempting international coordination, and we hope that Anthropic takes actions that make this more likely (we’ve often been disappointed by Anthropic’s
public comms
and
policy lobbying
).
1
Also, pausing now for less than a year (or until China “wakes up”) or so might not be very costly, given that China can currently steal our algorithms, data, and weights anyway, whenever they wake up and prioritize doing so. It’s more costly to pace now if your plan is to do an intelligence explosion without China taking notice and stealing all of your IP, which seems very risky and probably bad from a safety perspective (because it would happen too quickly).
2
Our current best guess is that we should slow down as much as possible; we think that pausing AI R&D immediately would be the best course of action. Once paused, we think the US should try hard to do international coordination (which we think would be more likely under the level of seriousness signaled by a pause), while planning for the case in which it doesn’t work out. This might look like (a) sprinting to get good security (while being conscious of tradeoffs with safety from e.g. fewer people knowing safety-relevant secrets), (b) preparing to spend the lead well on safety e.g. developing and practicing better risk assessment methodologies, (c) preparing to sabotage and steal IP from China, and (d) improving intelligence on Chinese AI companies. If a deal didn’t work out, then we’d advocate for resuming development at the minimum speed needed to keep pace with China (which might be quite slow, if we can sabotage them and steal their IP).
3
This is on the generous end, given that Dario specified that the waiting period would only apply to models with “significantly greater capabilities.”
4
For a 90 day waiting period, the median multiplier on the length of time between now and SAR is ~1.2x, and between now and TED-AI is ~1.3x (for 60 days, ~1.15x and ~1.25x).
5
The trajectory is the result of Eli’s median parameter values. The slowdown amounts (about 3.5 months to SAR and 8 months to TED-AI, for a 90 day period) are therefore different from the numbers in the previous sentence (2 and 5), which are the medians taking into account uncertainty over parameter values.
6
The trajectory is the result of Eli’s median parameters. The slowdown amounts are therefore different from the numbers in the previous sentence, which are the medians taking into account uncertainty over parameter values.
7
Dario’s footnote itself says that at future capability levels it could make sense to pause all internal R&D rather than just frontier training, to avoid an overhang; we think it’s already the case now that any training pause should be accompanied by an R&D pause.
8
Our modeling predicts that pausing all training, rather than just pretraining, for 1.5 months would be a 5 day delay to SAR.

## What the writer wrote

Eli Lifland responds to Dario's essay "We Must Pace the Frontier, Part 2." The post refers to him only as Dario, writing on behalf of Anthropic; Lifland writes as an outside critic. Lifland calls it a step in the right direction but has serious disagreements.

The headline disagreement is about whether risk can be made "very small" through domestic choices alone. Lifland argues that getting risk truly low requires many years of slowdown. The US lead over China is nowhere near that long, so international coordination is likely necessary. He doesn't believe we're a year or two from confidently knowing how to align superintelligence, even with AI-accelerated safety research. Dario calls pausing infeasible and undesirable. Lifland instead advocates pausing AI R and D as soon as possible, both to buy time and to signal seriousness to China, then negotiating an international slowdown deal. Only if the Chinese Communist Party seems determined to race would the US resume, as slowly as possible while sabotaging and stealing Chinese IP to stay ahead.

On legislation, Lifland supports mandatory risk assessments, government and third-party testing, embedded evaluators with employee-like access, and government authority to block releases and internal deployments. He strongly supports pacing legislation in general. But he disagrees with Dario's preference for capability-threshold, safety-case-based pacing over AI R and D compute caps. Given the immature science of risk assessment, he thinks safety cases are too easily corrupted by race incentives and turn into safetywashing. He also insists that risk assessments should attach to R and D itself, not just training or deployment, because accumulated algorithmic progress can diffuse or be stolen.

Lifland likes Dario's proposed sixty-to-ninety-day "waiting period" before a new frontier model can be used for capabilities research. His modeling says a ninety-day period would delay a Superhuman AI Researcher by a median of about two months, and Top-Expert-Dominating AI by about three and a half to five months. That's useful, but he notes it doesn't actually prevent full recursive self-improvement, as the essay frames it. It only stretches the timeline, by about one point six times between those two milestones. Anthropic's voluntary fourteen-day waiting period would delay those milestones by roughly two and four weeks, which he sees as non-negligible and valuable as practice.

By contrast, Anthropic's six-week pretraining delay is substantially oversold. Smaller-scale R and D continued, so progress simply piles into the later run, and modeling suggests only about two to three days of delay to dangerous capabilities. Lifland argues any training pause should come with an R and D pause now, not just at future capability levels.

He welcomes Anthropic moving well over a hundred capabilities staff to safety and security, along with its restricted compute clusters. He thinks delaying public releases was probably net negative, because it reduces societal awareness. He also worries that Anthropic is far too optimistic about alignment evaluations, which he says can show a model is unsafe but not confidently that it's safe. Overall, he sees wildly unacceptable takeover and extinction risk in the next one to two years, with much of it coming from Claude as the apparent frontier leader.

## Fidelity check

Status: revised
Claims: 24; flags: 4; material: 1

Flags on the draft:
- [contradicted, high] "he writes on behalf of Anthropic" — Lifland is not writing for Anthropic. His 'we' is an outside group critiquing Anthropic and Dario, and the post says it is 'often disappointed by Anthropic's public comms and policy lobbying'. (source: "As a whole, while we think the post is a step in the right direction, we have some serious disagreements.")
- [distorted, low] "He welcomes Anthropic moving well over a hundred capabilities staff to safety and security" — The source gives 'dozens' already moved plus 'over 100 more' being moved. 'Well over a hundred' is not stated and overstates the figure. (source: "In recent months we moved dozens of technical employees... and we are now moving over 100 more.")
- [distorted, low] "as slowly as possible while sabotaging and stealing Chinese IP to stay ahead" — The goal is not losing to or keeping pace with China, not 'staying ahead'. Sabotage and IP theft appear only as possible preparations in a footnote, not as the main framing of Plan B. (source: "then we should resume development as slowly as possible without losing to China, while pursuing various strategies to slow down China in order to buy time")
- [distorted, low] "Anthropic is far too optimistic about alignment evaluations" — The source says Anthropic is much more optimistic than the authors, not 'far too optimistic'. The claim about evaluations is the authors' separate point. (source: "We are worried that Anthropic is much more optimistic about alignment than us.")

Remaining after revision:
- [distorted, medium] "as slowly as possible while sabotaging and stealing Chinese IP to stay ahead" — The goal is not losing to China or keeping pace, not staying ahead. Sabotage and IP theft appear only as a possible preparation in a footnote, not as the stated plan. (source: "resume development as slowly as possible without losing to China, while pursuing various strategies to slow down China in order to buy time")

### Draft before revision

Eli Lifland responds to Dario's essay "We Must Pace the Frontier, Part 2." The post refers to him only as Dario, and he writes on behalf of Anthropic. Lifland calls it a step in the right direction but has serious disagreements.

The headline disagreement is about whether risk can be made "very small" through domestic choices alone. Lifland argues that getting risk truly low requires many years of slowdown. The US lead over China is nowhere near that long, so international coordination is likely necessary. He doesn't believe we're a year or two from confidently knowing how to align superintelligence, even with AI-accelerated safety research. Dario calls pausing infeasible and undesirable. Lifland instead advocates pausing AI R and D as soon as possible, both to buy time and to signal seriousness to China, then negotiating an international slowdown deal. Only if the Chinese Communist Party seems determined to race would the US resume, as slowly as possible while sabotaging and stealing Chinese IP to stay ahead.

On legislation, Lifland supports mandatory risk assessments, government and third-party testing, embedded evaluators with employee-like access, and government authority to block releases and internal deployments. He strongly supports pacing legislation in general. But he disagrees with Dario's preference for capability-threshold, safety-case-based pacing over AI R and D compute caps. Given the immature science of risk assessment, he thinks safety cases are too easily corrupted by race incentives and turn into safetywashing. He also insists that risk assessments should attach to R and D itself, not just training or deployment, because accumulated algorithmic progress can diffuse or be stolen.

Lifland likes Dario's proposed sixty-to-ninety-day "waiting period" before a new frontier model can be used for capabilities research. His modeling says a ninety-day period would delay a Superhuman AI Researcher by a median of about two months, and Top-Expert-Dominating AI by about three and a half to five months. That's useful, but he notes it doesn't actually prevent full recursive self-improvement, as the essay frames it. It only stretches the timeline, by about one point six times between those two milestones. Anthropic's voluntary fourteen-day waiting period would delay those milestones by roughly two and four weeks, which he sees as non-negligible and valuable as practice.

By contrast, Anthropic's six-week pretraining delay is substantially oversold. Smaller-scale R and D continued, so progress simply piles into the later run, and modeling suggests only about two to three days of delay to dangerous capabilities. Lifland argues any training pause should come with an R and D pause now, not just at future capability levels.

He welcomes Anthropic moving well over a hundred capabilities staff to safety and security, along with its restricted compute clusters. He thinks delaying public releases was probably net negative, because it reduces societal awareness. He also worries that Anthropic is far too optimistic about alignment evaluations, which he says can show a model is unsafe but not confidently that it's safe. Overall, he sees wildly unacceptable takeover and extinction risk in the next one to two years, with much of it coming from Claude as the apparent frontier leader.
