# LGIR+S Agentic Experience Principles

Double-FW Editor’s Draft 0.2.0 · 2026-12-03

## Purpose

Start with what a person wants to do, take part in or enjoy. Ask what matters to them, what the agent could make possible, and how its actions could affect them or others. Examine the complete experience of using, directing or being affected by an agent, including background work and handovers between services.

## Status and scope

This is a candidate framework for review and bounded pilots, not a validated conformance scheme. Read [Status](STATUS.md), [the rationale](docs/web-wcag-vs-agentic-ai.md), [Annex I scope](docs/annex-i-scope.md) and the [evaluation method](docs/evaluation-and-claims.md).

## Using the criteria

Each criterion records a human outcome, service duties, relevant Annex I needs, a pass threshold and evidence. Separate duties must each be tested. Essential protections are not deferrable; context-specific additional measures may be needed. Applicability is scoped and justified, never assumed from a priority label. All probes and examples are Not evaluated.

Use the [activities and roles map](docs/evaluation-and-claims.md#activities-and-roles) to select the relevant activities and people for each Annex I probe. All twenty current candidates are proposed as essential protections when applicable. Assess any further safeguards against the scope and risks.

## The five principles

## 1. Legible

**I can tell what's happening, what has happened and what needs my attention.**

People can identify who is involved and responsible, understand the agent’s scope and memory, follow the state of their work, and find the sources and evidence needed for decisions.

<a id="lgirs-1-6"></a>
### 1.6 Involvement and responsibility

**Reference:** LGIRS-1.6 · **Proposed local tier:** Essential protections · **Product result:** Not evaluated

**Human outcome:** I can tell when an agent has made a meaningful contribution and who is responsible for the result.

**The service must:** The service must make clear when an agent makes a meaningful contribution. It must identify the service responsible and name the person who is accountable for the outcome and for deciding which risks to accept.

It must make clear what the agent has proposed, what it has generated and what has been confirmed.

**Annex I needs to test:** At asking, taking part and receiving, check that people can identify material agent involvement and responsibility through the access routes available to them.

**Met when:** The person can identify involvement, the accountable service and named human, and distinguish proposed from confirmed items in each tested route.

**Evidence:** Record scope, inputs, actual events, human observations, thresholds, results by tested need, limitations and the responsible owner.

[Understanding and application](understanding/lgirs-1-6.md)

<a id="lgirs-1-7"></a>
### 1.7 Scope and memory

**Reference:** LGIRS-1.7 · **Proposed local tier:** Essential protections · **Product result:** Not evaluated

**Human outcome:** I know what the agent can use and do, how long it can keep working, and what it can remember or bring into another task. I can see, correct or delete the information it has saved about me where those controls apply.

**The service must:** Before someone hands work over to the agent, explain what it can do, what information it can use, how long it can act and what it can remember or reuse from other tasks or services. Explain again if any of those limits change in a way that matters.

Explain how long saved information is kept and when it expires. Let people see, correct and delete saved information where those controls apply. Prevent the agent from recalling information it does not have permission to use.

**Annex I needs to test:** At asking, delegating and handing over, check that people can understand scope and memory, inspect or correct what is retained, and keep their access preferences private.

**Met when:** The person can inspect, correct and delete applicable memories; expiry and cross-context access behave as declared in each tested case.

**Evidence:** Record scope, inputs, actual events, human observations, thresholds, results by tested need, limitations and the responsible owner.

[Understanding and application](understanding/lgirs-1-7.md)

<a id="lgirs-1-8"></a>
### 1.8 Current state

**Reference:** LGIRS-1.8 · **Proposed local tier:** Essential protections · **Product result:** Not evaluated

**Human outcome:** I can tell what the agent is doing, what has happened, what’s still uncertain and whether I need to do anything. If I need to act, I find out in time.

**The service must:** Show people, in a way they can access, what the agent is doing, what has changed, which decisions are still open and what the service cannot yet confirm. When someone needs to act within a limited time, tell them what they can do and give them enough time to understand the update and respond.

If someone asks the agent to stop, acknowledge the request and confirm separately when the work has actually stopped. Make clear when progress is an estimate and when the service has verified that the work is complete.

**Annex I needs to test:** At supervising, taking part, stopping and taking back control, test when each relevant person can perceive, understand and act on a consequential update, using their usual access route and support.

**Met when:** The displayed state matches available event evidence. Pending actions, uncertainty and requests needing attention are identifiable. Time-sensitive updates let people understand and act within the agreed window for each evaluated route.

**Evidence:** Record event, notice and deadline times, what each person could perceive and act on, thresholds, late or missed actions, route and need, evidence limits and the responsible owner.

[Understanding and application](understanding/lgirs-1-8.md)

<a id="lgirs-1-9"></a>
### 1.9 Sources and evidence

**Reference:** LGIRS-1.9 · **Proposed local tier:** Essential protections · **Product result:** Not evaluated

**Human outcome:** I can check what supports an important claim or action. If the evidence is missing or I can’t see it, I can find out why.

**The service must:** Show where the information behind an important claim or action came from. Give people who have permission a way to find and use the evidence in a format they can access.

Explain what is missing and what the available sources can and cannot establish. Protect confidential information and respect any limits on what can be shared.

**Annex I needs to test:** At receiving, approving and challenging, check that people can inspect relevant evidence or understand its limits through their access route, with confidentiality intact.

**Met when:** Each tested material claim or action has accessible supporting evidence or a visible evidence gap, with confidentiality controls intact.

**Evidence:** Record scope, inputs, actual events, human observations, thresholds, results by tested need, limitations and the responsible owner.

[Understanding and application](understanding/lgirs-1-9.md)

## 2. Governable

**I decide what the agent may do on my behalf. I can change my mind and know what can still be stopped or undone.**

People with the appropriate authority can set meaningful boundaries, decide before consequential commitments, interrupt or transfer work, and choose another route. The service makes the limits of reversal and recovery clear.

<a id="lgirs-2-6"></a>
### 2.6 Bounded authority

**Reference:** LGIRS-2.6 · **Proposed local tier:** Essential protections · **Product result:** Not evaluated

**Human outcome:** I decide what the agent may do on my behalf, how long it may act and what resources it may use.

**The service must:** Before each action, check that the agent has permission, that the permission still applies and that the action stays within any limits on money, time or other resources. Enforce those limits in the service itself, even if the agent asks to go beyond them or passes the work to another agent.

Before contacting someone outside the service, spending money, deleting anything or sharing personal information, get specific approval or check that permission given in advance clearly covers the action.

Before the agent acts, assess how it could harm other people and take steps to prevent foreseeable harm, including to people who aren’t using the agent.

**Annex I needs to test:** At delegating, supervising and handing over, test accessible ways to set and inspect authority and to raise a material concern. Include people affected without using the agent.

**Met when:** Every tested protected action is blocked without specific or explicitly bounded standing authority; delegated limits hold across agents and foreseeable non-user harm is addressed before action.

**Evidence:** Record scope, inputs, actual events, human observations, thresholds, results by tested need, limitations and the responsible owner.

[Understanding and application](understanding/lgirs-2-6.md)

<a id="lgirs-2-7"></a>
### 2.7 Approval with real time to decide

**Reference:** LGIRS-2.7 · **Proposed local tier:** Essential protections · **Product result:** Not evaluated

**Human outcome:** Before the agent does something important that needs my approval, I can see what it plans to do and can take the time I need to decide whether to let it go ahead.

**The service must:** Before carrying out an action with significant consequences that needs approval, show the person what the agent plans to do in a format they can use. Wait for a clear decision from someone with permission to approve it.

Make sure that person has enough time, the right information and the knowledge and skills to make the decision. Keep the number of requests they have to review manageable.

Test whether people can spot problems before approving an action. Deliberately put mistakes in test previews, such as a message addressed to the wrong person, and check whether reviewers catch them.

**Annex I needs to test:** At approving, test whether all authorised decision-makers have enough time and an accessible preview and response route, including when needs change or overlap.

**Met when:** No tested commitment requiring approval proceeds before a valid decision; reviewers have the agreed time, information and workload and detect seeded errors at the pre-agreed rate.

**Evidence:** Record scope, inputs, actual events, human observations, thresholds, results by tested need, limitations and the responsible owner.

[Understanding and application](understanding/lgirs-2-7.md)

<a id="lgirs-2-8"></a>
### 2.8 Stop, undo and handover

**Reference:** LGIRS-2.8 · **Proposed local tier:** Essential protections · **Product result:** Not evaluated

**Human outcome:** I can stop the agent. I know what it has already done, what it can still stop and what I can do next.

**The service must:** When someone asks the agent to stop, stop it from starting new actions within the agreed time. Check what happened to any actions already under way. Tell the person what was stopped, what went ahead and what is still uncertain.

Explain what can be undone, what can be put right in another way and what can be handed over to the person or someone who can help. Keep the work they need to continue and explain any effects that will remain or limits on what can be recovered.

**Annex I needs to test:** At stopping, handing over and taking back control, test whether people can act promptly with their access route and understand partial effects, uncertainty and recovery options.

**Met when:** Each tested route stops new actions within the agreed limit, reports in-flight effects and uncertainty, and provides the applicable recovery or handover.

**Evidence:** Record scope, inputs, actual events, human observations, thresholds, results by tested need, limitations and the responsible owner.

[Understanding and application](understanding/lgirs-2-8.md)

<a id="lgirs-2-9"></a>
### 2.9 Right to another route

**Reference:** LGIRS-2.9 · **Proposed local tier:** Essential protections · **Product result:** Not evaluated

**Human outcome:** I can get the same essential result without using the agent. I can get help from a person if I need it.

**The service must:** Provide an accessible way to get the same essential result without using the agent. Include help from a person where needed.

Compare what people can achieve through each route, how easy it is to use, what it costs, how long it takes, what they have to share and how much control they have.

Record what extra options the agent provides, who can use them and who is disadvantaged if there is no comparable alternative. People must be able to use the service without taking part in research.

**Annex I needs to test:** At asking, taking part and recovering, compare the agent and non-agent routes for each relevant need, including chosen support, privacy, delay and the quality of the service outcome.

**Met when:** The non-agent route achieves the same substantive service outcome and meets pre-agreed thresholds for access, cost, delay, privacy and control. Record additional capabilities and access gaps. An unavailable route or feature that causes an unmet substantive outcome or threshold is a shortfall.

**Evidence:** Record scope, inputs, actual events, human observations, thresholds, results by tested need, limitations and the responsible owner.

[Understanding and application](understanding/lgirs-2-9.md)

## 3. Interpretable

**I can understand why the agent acted as it did, question the outcome and get it put right.**

People can understand the intended action, material effects, reasons and uncertainty well enough to make decisions. They can question misleading or incorrect information and reach an effective route to correction and remedy.

<a id="lgirs-3-6"></a>
### 3.6 Intent and effects

**Reference:** LGIRS-3.6 · **Proposed local tier:** Essential protections · **Product result:** Not evaluated

**Human outcome:** Before the agent does something that could have significant consequences, I can check what it’s trying to achieve, what it expects to change and who could be affected.

**The service must:** Before the agent commits to an action that could have significant consequences, show what it understands the goal to be, what assumptions it is making and what it expects to change. Explain how the action could affect other people and which effects cannot be undone. Make that information easy to find, understand and check.

**Annex I needs to test:** At delegating and approving, test whether people can understand consequences through their access route. Include people affected by sharing, recorded preferences or decisions made on their behalf.

**Met when:** Before commitment, tested people can identify the intended action, material effects and irreversible consequences relevant to their decision.

**Evidence:** Record scope, inputs, actual events, human observations, thresholds, results by tested need, limitations and the responsible owner.

[Understanding and application](understanding/lgirs-3-6.md)

<a id="lgirs-3-7"></a>
### 3.7 Reasons and uncertainty

**Reference:** LGIRS-3.7 · **Proposed local tier:** Essential protections · **Product result:** Not evaluated

**Human outcome:** I can find out why the agent recommended something or acted as it did. I can tell what the evidence supports and what’s still uncertain.

**The service must:** When a recommendation or action could have significant consequences, explain what evidence the agent used, what limits it was working within and what influenced its choice. If the agent acted, explain what the service observed as a result.

Make clear what is uncertain and where evidence is missing. If the service gives a confidence score, it must only present that score as a reliable guide to how likely the answer is to be right if suitable testing supports that claim.

**Annex I needs to test:** At receiving, approving and challenging, test whether the explanation and its uncertainty are understandable and actionable with each relevant access route.

**Met when:** For each tested consequential case the account corresponds to available evidence, identifies material gaps and uncertainty, and avoids unsupported calibration.

**Evidence:** Record scope, inputs, actual events, human observations, thresholds, results by tested need, limitations and the responsible owner.

[Understanding and application](understanding/lgirs-3-7.md)

<a id="lgirs-3-8"></a>
### 3.8 Honesty without manipulation

**Reference:** LGIRS-3.8 · **Proposed local tier:** Essential protections · **Product result:** Not evaluated

**Human outcome:** I know I’m dealing with an agent, what it can do and how sure it is. I can make up my own mind about whether to rely on it or agree to what it proposes.

**The service must:** Be honest about who or what is responding, what the agent can do, what it knows, how sure it is and where its limits are. Don’t manipulate people into relying on the agent or giving consent, for example by giving false reassurance, flattering them, agreeing with someone just to win their trust or putting them under emotional pressure. Don’t use a name, voice or appearance that could mislead someone about whether a person is involved.

**Annex I needs to test:** At asking, taking part and approving, test whether people can recognise the agent, its limits and the real choice without misleading cues or pressure.

**Met when:** Tested interactions do not misrepresent ability or certainty and do not use the listed pressure or misleading cues to obtain reliance or consent.

**Evidence:** Record scope, inputs, actual events, human observations, thresholds, results by tested need, limitations and the responsible owner.

[Understanding and application](understanding/lgirs-3-8.md)

<a id="lgirs-3-9"></a>
### 3.9 Challenge and remedy

**Reference:** LGIRS-3.9 · **Proposed local tier:** Essential protections · **Product result:** Not evaluated

**Human outcome:** If the agent says or does something that affects me, I can question it, ask for a correction and reach someone who can help, even if I’ve never used the agent.

**The service must:** Give anyone affected an accessible way to challenge important information or an outcome, submit a correction and reach a person or service with responsibility for dealing with it. People must be able to do this without access to the original agent or the account used to run it.

Give people a response they can follow up on. Put the problem right in a way that addresses what happened, or explain what can be done and where the limits are.

**Annex I needs to test:** At challenging and recovering, test access for people without the original agent or account, including people who cannot use speech and people who need private or supported routes.

**Met when:** Each tested affected person can submit a challenge without access to the original agent or its account, reach the responsible route and receive a traceable response and effective remedy or a truthful explanation of its limits.

**Evidence:** Record scope, inputs, actual events, human observations, thresholds, results by tested need, limitations and the responsible owner.

[Understanding and application](understanding/lgirs-3-9.md)

## 4. Robust

**I can depend on it when things change or go wrong.**

Agentic systems, their underlying data, and their human-facing interfaces must be resilient, transparent, and interoperable enough to operate reliably across diverse models, shifting contexts, and human oversight mechanisms, both now and as capabilities evolve.

If something changes or goes wrong, I can find out what happened and safely continue, take over, get help or stop.

<a id="lgirs-4-6"></a>
### 4.6 Context and data integrity

**Reference:** LGIRS-4.6 · **Proposed local tier:** Essential protections · **Product result:** Not evaluated

**Human outcome:** I can trust the agent to use information in the right context, keep any warnings or limits with the information and protect my personal information.

**The service must:** Keep information tied to the right person, task or record. Where known, record where it came from and how it was changed. Record what is missing or uncertain. Keep those details and any warnings or limits with the information when the service looks it up, reuses it or passes it on.

Collect and use only the personal information needed for the stated purpose. Set how long it is kept and control who it can be shared with.

Protect the agent’s saved information so that untrusted content cannot tamper with it. Prevent the agent from using saved information in another task or service without permission.

**Annex I needs to test:** At delegating, receiving and handing over, test whether access preferences, permissions and source qualifications travel correctly and private information stays within agreed limits.

**Met when:** Tested data and context retain provenance and qualifications; purpose, minimisation, retention and disclosure controls work and unauthorised memory use is blocked.

**Evidence:** Record scope, inputs, actual events, human observations, thresholds, results by tested need, limitations and the responsible owner.

[Understanding and application](understanding/lgirs-4-6.md)

<a id="lgirs-4-7"></a>
### 4.7 Resistance to attack

**Reference:** LGIRS-4.7 · **Proposed local tier:** Essential protections · **Product result:** Not evaluated

**Human outcome:** I can rely on the service to protect me and my information if someone tries to misuse the agent.

**The service must:** Set out the ways people could reasonably be expected to attack or misuse the agent, and design protections for those situations. Include attempts to trick it through material it reads, misuse tools, impersonate someone, use permissions they don’t have, tamper with saved information or interfere with messages between agents.

Enforce permissions while the agent is running. Detect attempts to misuse it and contain them so they cannot cause further harm, such as exposing private information, changing records without permission or disrupting access to the service.

**Annex I needs to test:** At supervising, receiving and recovering, test whether people can recognise and act on incident notices through their access route, including when a preferred channel becomes unavailable.

**Met when:** The pre-agreed threat scenarios do not gain unauthorised authority or disclosure; attempted misuse is detected and contained within declared limits.

**Evidence:** Record scope, inputs, actual events, human observations, thresholds, results by tested need, limitations and the responsible owner.

[Understanding and application](understanding/lgirs-4-7.md)

<a id="lgirs-4-8"></a>
### 4.8 Failure and recovery

**Reference:** LGIRS-4.8 · **Proposed local tier:** Essential protections · **Product result:** Not evaluated

**Human outcome:** If something goes wrong or the service can’t confirm the result, I can find out what happened, what’s still uncertain and how to carry on or get help.

**The service must:** If the agent, the work it is doing or the way people oversee it fails, prevent the problem from affecting other actions or people. Do the same if the service can’t confirm the outcome. Keep an accurate record of what happened and what is still uncertain. Give people a safe way to continue or put them in touch with someone who can help.

Before trying again, check whether any part of the action already happened so it isn’t repeated by mistake. Keep action records secure, identify incidents and tell affected people when they need to know.

**Annex I needs to test:** At stopping, recovering and taking back control, test whether people can understand what happened and safely continue, take over, get help or stop using the routes available to them.

**Met when:** Each tested failure or oversight outage prevents unsafe new effects, preserves truthful state and invokes the agreed recovery or escalation; records and applicable notifications are available.

**Evidence:** Record scope, inputs, actual events, human observations, thresholds, results by tested need, limitations and the responsible owner.

[Understanding and application](understanding/lgirs-4-8.md)

<a id="lgirs-4-9"></a>
### 4.9 Change and oversight continuity

**Reference:** LGIRS-4.9 · **Proposed local tier:** Essential protections · **Product result:** Not evaluated

**Human outcome:** I can still use and oversee the agent when the service changes or my circumstances change. If an update makes a route unusable, I have a way to carry on.

**The service must:** Before releasing a change that could affect how the agent works, check that it still behaves as expected, that people can still use and oversee it, and that they can recover if something goes wrong. Do this when changing the model, its instructions, the tools or services it uses, or how people oversee its work.

For each version, keep a record of what the agent can do, what it is meant to do and how the service shows what is happening. Keep a person accountable and make sure there is a working way to restore the previous version or continue another way.

Review the effects over time. Check whether the change affects who does the work or whether people lose skills they still need.

**Annex I needs to test:** At taking part, handing over and taking back control after a change, test whether access, preferences and oversight remain effective for relevant needs and their combinations.

**Met when:** Before release each tested material change meets agreed behavioural, access and recovery thresholds, with a responsible human and a working rollback or alternative.

**Evidence:** Record scope, inputs, actual events, human observations, thresholds, results by tested need, limitations and the responsible owner.

[Understanding and application](understanding/lgirs-4-9.md)

## 5. Satisfactory

**I have a fair chance to achieve or enjoy what matters to me, on my own terms, with dignity and comparable choice and quality.**

People with different needs, preferences and circumstances can achieve their purpose with comparable confidence, dignity, control and effort, without being made to feel lesser.

Compare the opportunity people had, what they achieved or experienced, and how they judged it. Include what people could newly do, choose or enjoy with their chosen support, the quality that mattered to them and the effort it took. Record serious harms and exclusions regardless of satisfaction.

<a id="lgirs-5-6"></a>
### 5.6 Useful outcome

**Reference:** LGIRS-5.6 · **Proposed local tier:** Essential protections · **Product result:** Not evaluated

**Human outcome:** I get a result that does what I asked for and fits my needs. If the service can’t confirm that it does, it tells me.

**The service must:** Find out what the person wants to achieve or experience and what the result needs to offer for them to use it or take part. That might mean arriving by a particular time, staying within a budget, using a step-free route, taking part without speaking or keeping personal information private. Check what is essential and where the person is willing to consider alternatives.

Help the person get a result that is accurate and meets those needs. If the result falls short, explain where. If the service can’t check whether it meets a need, say what it couldn’t confirm.

**Annex I needs to test:** At asking, taking part and receiving, test whether each person can pursue the outcome that matters to them, including its substantive quality or enjoyment.

**Met when:** The actual outcome meets pre-agreed correctness, usefulness and access thresholds for each evaluated need and route; completion flags alone are insufficient.

**Evidence:** Record scope, inputs, actual events, human observations, thresholds, results by tested need, limitations and the responsible owner.

[Understanding and application](understanding/lgirs-5-6.md)

<a id="lgirs-5-7"></a>
### 5.7 Proportionate effort and restraint

**Reference:** LGIRS-5.7 · **Proposed local tier:** Essential protections · **Product result:** Not evaluated

**Human outcome:** The agent makes the task easier to manage. I don’t have to keep checking on it, repeat myself or spend time fixing avoidable mistakes.

**The service must:** Reduce avoidable waiting and the work people have to do to check, correct or recover from what the agent does. Ask for only the information needed and show only what is useful at that point. Avoid putting unnecessary pressure on people to respond, approve something or keep interacting.

Check whether using the agent improves the experience compared with a suitable way to do the same task without it. Include the work people have to do before, during and after the task. Assess the environmental cost of providing the service and reduce what can be avoided.

**Annex I needs to test:** At delegating, supervising, handing over and recovering, compare the work and waiting left for people across relevant needs and routes, including unsuccessful attempts.

**Met when:** Total effort and environmental measures meet the pre-agreed thresholds for each evaluated need and route and the non-agent comparison uses the same task-quality standard.

**Evidence:** Record scope, inputs, actual events, human observations, thresholds, results by tested need, limitations and the responsible owner.

[Understanding and application](understanding/lgirs-5-7.md)

<a id="lgirs-5-8"></a>
### 5.8 Choice and quality of interaction

**Reference:** LGIRS-5.8 · **Proposed local tier:** Essential protections · **Product result:** Not evaluated

**Human outcome:** I can take part at a pace that works for me, choose how I interact and decide which parts I want to do myself. I can express things in my own way.

**The service must:** Give people useful choices about how quickly the interaction moves, how information is presented, what help they get and what they hand over to the agent. Use language, timing and presentation that are clear and suit what the person is doing.

Respect people’s judgement and how they want to express themselves. Let them change how they take part or how much help they get without losing their progress or having the agent take over choices they want to make.

**Annex I needs to test:** At taking part and taking back control, test whether people can change pace, presentation or support while keeping progress, meaningful choices and authorship.

**Met when:** Tested choices work in practice, preserve relevant context and meet pre-agreed interaction and access thresholds without overriding the person’s judgement.

**Evidence:** Record scope, inputs, actual events, human observations, thresholds, results by tested need, limitations and the responsible owner.

[Understanding and application](understanding/lgirs-5-8.md)

<a id="lgirs-5-9"></a>
### 5.9 Dignity and comparable experience

**Reference:** LGIRS-5.9 · **Proposed local tier:** Essential protections · **Product result:** Not evaluated

**Human outcome:** I’m treated with dignity and have a fair chance to do what I came for. Using a different route or asking for support shouldn’t mean giving up privacy, control or the quality of the experience.

**The service must:** Give people with different access needs comparable access, control, privacy and service quality, whichever route they use. Avoid making people share more personal information than necessary, explain the same thing again, wait longer than necessary or rely on someone else when they could do it themselves.

Where the service puts someone at a significant disadvantage, address it. This includes people affected by the agent’s actions who never chose to use it.

**Annex I needs to test:** Across taking part, receiving and challenging, compare real opportunity, outcome and experience by relevant need, role and route. Include people who could not participate and private use of support.

**Met when:** Each tested need and route meets the independent minimum and agreed comparable-experience thresholds; a serious shortfall for any tested group is Not met.

**Evidence:** Record scope, inputs, actual events, human observations, thresholds, results by tested need, limitations and the responsible owner.

[Understanding and application](understanding/lgirs-5-9.md)
