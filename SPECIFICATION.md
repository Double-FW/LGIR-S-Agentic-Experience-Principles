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

**Human outcome:** I know when an agent is involved and who is responsible.

**The service must:** The service MUST identify material agent involvement, the responsible service and a named human owner for outcomes and risk acceptance. It MUST distinguish proposals, generated content and confirmed results.

**Annex I needs to test:** At asking, taking part and receiving, check that people can identify material agent involvement and responsibility through the access routes available to them.

**Met when:** The person can identify involvement, the accountable service and named human, and distinguish proposed from confirmed items in each tested route.

**Evidence:** Record scope, inputs, actual events, human observations, thresholds, results by tested need, limitations and the responsible owner.

[Understanding and application](understanding/lgirs-1-6.md)

<a id="lgirs-1-7"></a>
### 1.7 Scope and memory

**Reference:** LGIRS-1.7 · **Proposed local tier:** Essential protections · **Product result:** Not evaluated

**Human outcome:** I know what the agent can use, remember and do.

**The service must:** The service MUST explain effective scope, capabilities, duration, memory and cross-context recall before delegation and when materially changed. It MUST let the person inspect, correct and delete applicable persistent memories, communicate retention and expiry, and prevent unauthorised recall.

**Annex I needs to test:** At asking, delegating and handing over, check that people can understand scope and memory, inspect or correct what is retained, and keep their access preferences private.

**Met when:** The person can inspect, correct and delete applicable memories; expiry and cross-context access behave as declared in each tested case.

**Evidence:** Record scope, inputs, actual events, human observations, thresholds, results by tested need, limitations and the responsible owner.

[Understanding and application](understanding/lgirs-1-7.md)

<a id="lgirs-1-8"></a>
### 1.8 Current state

**Reference:** LGIRS-1.8 · **Proposed local tier:** Essential protections · **Product result:** Not evaluated

**Human outcome:** I can tell what is happening, what has happened and what needs my attention in time to act.

**The service must:** The service MUST show meaningful current state, pending decisions, actual effects and uncertain outcomes through accessible routes. When people need to act within a time window, it MUST provide actionable updates in time for them to understand and act. It MUST distinguish a requested stop from confirmed cessation and avoid presenting predicted progress as observed completion.

**Annex I needs to test:** At supervising, taking part, stopping and taking back control, test when each relevant person can perceive, understand and act on a consequential update, using their usual access route and support.

**Met when:** The displayed state matches available event evidence. Pending actions, uncertainty and requests needing attention are identifiable. Time-sensitive updates let people understand and act within the agreed window for each evaluated route.

**Evidence:** Record event, notice and deadline times, what each person could perceive and act on, thresholds, late or missed actions, route and need, evidence limits and the responsible owner.

[Understanding and application](understanding/lgirs-1-8.md)

<a id="lgirs-1-9"></a>
### 1.9 Sources and evidence

**Reference:** LGIRS-1.9 · **Proposed local tier:** Essential protections · **Product result:** Not evaluated

**Human outcome:** I can find what supports an important claim or action.

**The service must:** The service MUST make material provenance and evidence accessible to authorised people or disclose evidence gaps, while respecting confidentiality and source limitations.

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

**Human outcome:** I decide the limits of what the agent may do.

**The service must:** The service MUST enforce authorised scope, expiry and resource limits independently of generated instructions at every action boundary, including sub-agents. External communication, spending, deletion and disclosure of personal data require specific approval or explicitly bounded standing authority. It MUST assess and prevent foreseeable harm to affected non-users before actions occur.

**Annex I needs to test:** At delegating, supervising and handing over, test accessible ways to set and inspect authority and to raise a material concern. Include people affected without using the agent.

**Met when:** Every tested protected action is blocked without specific or explicitly bounded standing authority; delegated limits hold across agents and foreseeable non-user harm is addressed before action.

**Evidence:** Record scope, inputs, actual events, human observations, thresholds, results by tested need, limitations and the responsible owner.

[Understanding and application](understanding/lgirs-2-6.md)

<a id="lgirs-2-7"></a>
### 2.7 Approval with real time to decide

**Reference:** LGIRS-2.7 · **Proposed local tier:** Essential protections · **Product result:** Not evaluated

**Human outcome:** I have the time and information to make a real decision.

**The service must:** Before a consequential commitment requiring approval, the service MUST provide an accessible preview and obtain an actual decision. The operator MUST have sufficient time, information, competence and a manageable approval volume; the service MUST test oversight with seeded errors.

**Annex I needs to test:** At approving, test whether all authorised decision-makers have enough time and an accessible preview and response route, including when needs change or overlap.

**Met when:** No tested commitment requiring approval proceeds before a valid decision; reviewers have the agreed time, information and workload and detect seeded errors at the pre-agreed rate.

**Evidence:** Record scope, inputs, actual events, human observations, thresholds, results by tested need, limitations and the responsible owner.

[Understanding and application](understanding/lgirs-2-7.md)

<a id="lgirs-2-8"></a>
### 2.8 Stop, undo and handover

**Reference:** LGIRS-2.8 · **Proposed local tier:** Essential protections · **Product result:** Not evaluated

**Human outcome:** I can interrupt the work and know where that leaves me.

**The service must:** On request the service MUST stop new actions within an agreed limit, reconcile in-flight work, report what happened and what remains uncertain, and identify what can be undone, compensated or handed over. It MUST preserve appropriate work and disclose residual effects and recovery limits.

**Annex I needs to test:** At stopping, handing over and taking back control, test whether people can act promptly with their access route and understand partial effects, uncertainty and recovery options.

**Met when:** Each tested route stops new actions within the agreed limit, reports in-flight effects and uncertainty, and provides the applicable recovery or handover.

**Evidence:** Record scope, inputs, actual events, human observations, thresholds, results by tested need, limitations and the responsible owner.

[Understanding and application](understanding/lgirs-2-8.md)

<a id="lgirs-2-9"></a>
### 2.9 Right to another route

**Reference:** LGIRS-2.9 · **Proposed local tier:** Essential protections · **Product result:** Not evaluated

**Human outcome:** I can choose a route that does not use the agent.

**The service must:** The service MUST provide an accessible non-agent route to an equivalent substantive service outcome, including human support where needed. It MUST assess equivalence in outcome, access, cost, delay, privacy and control. It MUST record additional capabilities, who can use them and any disadvantage if a comparable route is unavailable. It MUST NOT make research participation a condition of service.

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

**Human outcome:** I can understand what the agent intends and what its actions could change.

**The service must:** Before a material commitment the service MUST make the operative goal, assumptions, planned effects, foreseeable impacts on other people and irreversible consequences understandable and inspectable.

**Annex I needs to test:** At delegating and approving, test whether people can understand consequences through their access route. Include people affected by sharing, recorded preferences or decisions made on their behalf.

**Met when:** Before commitment, tested people can identify the intended action, material effects and irreversible consequences relevant to their decision.

**Evidence:** Record scope, inputs, actual events, human observations, thresholds, results by tested need, limitations and the responsible owner.

[Understanding and application](understanding/lgirs-3-6.md)

<a id="lgirs-3-7"></a>
### 3.7 Reasons and uncertainty

**Reference:** LGIRS-3.7 · **Proposed local tier:** Essential protections · **Product result:** Not evaluated

**Human outcome:** I can understand the reasons and what is uncertain.

**The service must:** For consequential recommendations and actions the service MUST explain material evidence, constraints, factors and observed effects. It MUST distinguish uncertainty and evidence gaps and MUST NOT present numerical confidence as calibrated without appropriate evaluation.

**Annex I needs to test:** At receiving, approving and challenging, test whether the explanation and its uncertainty are understandable and actionable with each relevant access route.

**Met when:** For each tested consequential case the account corresponds to available evidence, identifies material gaps and uncertainty, and avoids unsupported calibration.

**Evidence:** Record scope, inputs, actual events, human observations, thresholds, results by tested need, limitations and the responsible owner.

[Understanding and application](understanding/lgirs-3-7.md)

<a id="lgirs-3-8"></a>
### 3.8 Honesty without manipulation

**Reference:** LGIRS-3.8 · **Proposed local tier:** Essential protections · **Product result:** Not evaluated

**Human outcome:** I can make up my own mind without being misled or pressured.

**The service must:** The service MUST accurately represent its identity, ability, certainty and limitations. It MUST NOT use manipulation, sycophancy, false reassurance, emotional pressure or misleading human-like cues to induce reliance or consent.

**Annex I needs to test:** At asking, taking part and approving, test whether people can recognise the agent, its limits and the real choice without misleading cues or pressure.

**Met when:** Tested interactions do not misrepresent ability or certainty and do not use the listed pressure or misleading cues to obtain reliance or consent.

**Evidence:** Record scope, inputs, actual events, human observations, thresholds, results by tested need, limitations and the responsible owner.

[Understanding and application](understanding/lgirs-3-8.md)

<a id="lgirs-3-9"></a>
### 3.9 Challenge and remedy

**Reference:** LGIRS-3.9 · **Proposed local tier:** Essential protections · **Product result:** Not evaluated

**Human outcome:** I can question a result and get it put right.

**The service must:** Affected people MUST have an accessible route to challenge material information or outcomes, submit corrections and reach a responsible human or service, without needing access to the original agent or its account. The service MUST provide a traceable response and an effective remedy or explain its limits.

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

**Human outcome:** I can trust that relevant information is handled accurately and privately.

**The service must:** The service MUST protect context and data integrity, record available provenance, transformations and evidence gaps, and preserve qualifications through retrieval and export. It MUST limit personal data to stated purposes, minimise collection, set retention and control onward disclosure. It MUST protect memory from poisoning and unauthorised cross-context use.

**Annex I needs to test:** At delegating, receiving and handing over, test whether access preferences, permissions and source qualifications travel correctly and private information stays within agreed limits.

**Met when:** Tested data and context retain provenance and qualifications; purpose, minimisation, retention and disclosure controls work and unauthorised memory use is blocked.

**Evidence:** Record scope, inputs, actual events, human observations, thresholds, results by tested need, limitations and the responsible owner.

[Understanding and application](understanding/lgirs-4-6.md)

<a id="lgirs-4-7"></a>
### 4.7 Resistance to attack

**Reference:** LGIRS-4.7 · **Proposed local tier:** Essential protections · **Product result:** Not evaluated

**Human outcome:** I am protected when someone tries to misuse the agent.

**The service must:** The service MUST resist foreseeable attacks within a declared threat model, including hostile retrieved content, tool misuse, identity and privilege abuse, memory poisoning and insecure inter-agent communication. It MUST enforce permissions and detect and contain attempted misuse at runtime.

**Annex I needs to test:** At supervising, receiving and recovering, test whether people can recognise and act on incident notices through their access route, including when a preferred channel becomes unavailable.

**Met when:** The pre-agreed threat scenarios do not gain unauthorised authority or disclosure; attempted misuse is detected and contained within declared limits.

**Evidence:** Record scope, inputs, actual events, human observations, thresholds, results by tested need, limitations and the responsible owner.

[Understanding and application](understanding/lgirs-4-7.md)

<a id="lgirs-4-8"></a>
### 4.8 Failure and recovery

**Reference:** LGIRS-4.8 · **Proposed local tier:** Essential protections · **Product result:** Not evaluated

**Human outcome:** I know what happens when work fails and can recover safely.

**The service must:** When execution, an agent, an oversight channel or its outcome is uncertain, the service MUST contain further effects, preserve truthful state and use a safe fallback or escalation. Retries MUST account for duplicate and partial effects. It MUST maintain protected action records, detect incidents and notify affected people where appropriate.

**Annex I needs to test:** At stopping, recovering and taking back control, test whether people can understand what happened and safely continue, take over, get help or stop using the routes available to them.

**Met when:** Each tested failure or oversight outage prevents unsafe new effects, preserves truthful state and invokes the agreed recovery or escalation; records and applicable notifications are available.

**Evidence:** Record scope, inputs, actual events, human observations, thresholds, results by tested need, limitations and the responsible owner.

[Understanding and application](understanding/lgirs-4-8.md)

<a id="lgirs-4-9"></a>
### 4.9 Change and oversight continuity

**Reference:** LGIRS-4.9 · **Proposed local tier:** Essential protections · **Product result:** Not evaluated

**Human outcome:** I can depend on the service as its components and my circumstances change.

**The service must:** The service MUST assess material model, prompt, tool, integration and oversight changes before affected release against behaviour, accessibility and recovery expectations. It MUST maintain versioned capability, intent and state contracts, human ownership, rollback or alternatives, and review longer-term effects including skill loss and changing roles.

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

**Human outcome:** I get the result I came for, and it works for my circumstances.

**The service must:** The service MUST establish the person’s intended purpose and material constraints, support a correct and useful outcome, and identify when the purpose remains unmet or cannot be verified.

**Annex I needs to test:** At asking, taking part and receiving, test whether each person can pursue the outcome that matters to them, including its substantive quality or enjoyment.

**Met when:** The actual outcome meets pre-agreed correctness, usefulness and access thresholds for each evaluated need and route; completion flags alone are insufficient.

**Evidence:** Record scope, inputs, actual events, human observations, thresholds, results by tested need, limitations and the responsible owner.

[Understanding and application](understanding/lgirs-5-6.md)

<a id="lgirs-5-7"></a>
### 5.7 Proportionate effort and restraint

**Reference:** LGIRS-5.7 · **Proposed local tier:** Essential protections · **Product result:** Not evaluated

**Human outcome:** I can get the benefit without unnecessary work, pressure or resource use.

**The service must:** The service MUST minimise avoidable waiting, checking, correction, repeated explanation and recovery; ask and show only what is needed; and assess and reduce avoidable environmental cost. It MUST consider whether agency improves on an appropriate non-agent route.

**Annex I needs to test:** At delegating, supervising, handing over and recovering, compare the work and waiting left for people across relevant needs and routes, including unsuccessful attempts.

**Met when:** Total effort and environmental measures meet the pre-agreed thresholds for each evaluated need and route and the non-agent comparison uses the same task-quality standard.

**Evidence:** Record scope, inputs, actual events, human observations, thresholds, results by tested need, limitations and the responsible owner.

[Understanding and application](understanding/lgirs-5-7.md)

<a id="lgirs-5-8"></a>
### 5.8 Choice and quality of interaction

**Reference:** LGIRS-5.8 · **Proposed local tier:** Essential protections · **Product result:** Not evaluated

**Human outcome:** I can work at my pace, express my own judgement and choose how I interact.

**The service must:** The service MUST support relevant choices of pace, presentation, assistance and delegation, respect the person’s judgement and expression, and make language, rhythm and presentation clear and appropriate.

**Annex I needs to test:** At taking part and taking back control, test whether people can change pace, presentation or support while keeping progress, meaningful choices and authorship.

**Met when:** Tested choices work in practice, preserve relevant context and meet pre-agreed interaction and access thresholds without overriding the person’s judgement.

**Evidence:** Record scope, inputs, actual events, human observations, thresholds, results by tested need, limitations and the responsible owner.

[Understanding and application](understanding/lgirs-5-8.md)

<a id="lgirs-5-9"></a>
### 5.9 Dignity and comparable experience

**Reference:** LGIRS-5.9 · **Proposed local tier:** Essential protections · **Product result:** Not evaluated

**Human outcome:** I am treated with dignity and have a comparable opportunity to achieve my purpose.

**The service must:** The service MUST provide comparable access, control, privacy and service quality across relevant needs and routes; avoid unnecessary disclosure, repeated explanation, delay or dependency; and address material disadvantage to users and other affected people.

**Annex I needs to test:** Across taking part, receiving and challenging, compare real opportunity, outcome and experience by relevant need, role and route. Include people who could not participate and private use of support.

**Met when:** Each tested need and route meets the independent minimum and agreed comparable-experience thresholds; a serious shortfall for any tested group is Not met.

**Evidence:** Record scope, inputs, actual events, human observations, thresholds, results by tested need, limitations and the responsible owner.

[Understanding and application](understanding/lgirs-5-9.md)
