# Beyond a usable interface: An introduction to the draft LGIR+S Agentic Experience Principles

**Double FW Ltd · Discussion paper · 6 December 2026**  
**Source edition:** LGIR+S Editor’s Draft 0.2.0, 3 December 2026

## Why agentic experiences need design principles

Imagine joining a workshop where the decision is made on a shared canvas. An assistant gives you a readable summary and helps you draft a contribution. You can navigate the interface and operate the controls. Then you discover the group agreed the design before your contribution arrived. The assistant has helped you read the meeting. You still missed your chance to shape it.

That distinction matters because an agent can do more than present information. It can interpret a goal, use remembered context, make a recommendation, act across services or carry on after a person leaves. Other people may receive its outputs or be affected by actions they never asked it to take. The experience includes deciding whether to delegate, keeping track of what has happened, intervening in time and putting things right. Those activities can be spread across interfaces, organisations and people.

Perceivable, Operable, Understandable and Robust, or **POUR**, are the organising principles of the Web Content Accessibility Guidelines. In practice they give designers and engineers a functional and technical foundation for accessible web content and interaction. They matter to people using assistive technology and to people who need clarity, predictability or help recovering from mistakes. WCAG focuses on evaluating a mostly technical approach to delivering HTML web pages rather than the effectiveness of designed outcomes. It includes some design-relevant guidance, and W3C recognises that conformance cannot guarantee usability for everyone. The limitation is the job we ask POUR to do. It can organise a testable web accessibility baseline. It cannot, on its own, tell us what the person valued in an experience, whether delegation left them in control or whether they received a fair outcome. [WCAG 2.2][wcag] · [W3C’s introduction to Understanding WCAG][wcag-understanding].

An accessible confirmation button still matters. So do the information and time available before someone presses it, the authority behind the proposed action, its actual effects and who they can turn to afterwards. Those are design questions about a service and the people in it. If the team starts and ends with conformance, it can miss the chance to design the experience the person came for.

**Start with what a person wants to do, take part in or enjoy.** Someone may want to negotiate a decision, discover a story, ask for help in private or choose when to do something themselves. A satisfactory experience gives them a fair opportunity to do those things with comparable quality, dignity and choice. Compliance helps establish protections. Designing for satisfactory outcomes gives the work a purpose.

## Two lenses on the experience

### Dieter Rams and the quality of the design

Dieter Rams’s ten principles of good design offer a way to discuss quality that applies to everyone using or affected by an agent. The principles arose in product design in the 1970s and are still at the core of many design philosophies such as used by Apple. Applying them to agents prompt us to ask whether the innovation is useful, whether the interaction suits its purpose, how much attention it demands and whether it remains dependable over time. None of those questions depends on whether a person identifies as disabled.

| Rams’s design principle, paraphrased | Application to agentic experience | Illustrative LGIR+S anchors |
| --- | --- | --- |
| Purposeful innovation | Ask what new choice or capability the agent provides and compare it with a simpler or direct route. | 5.6, 5.7, 2.9 |
| Usefulness | Define useful results with people and verify that the service delivered them. | 5.6 |
| Aesthetic quality | Design the tone, rhythm, presentation and feel of the interaction for its purpose. | 5.8 |
| Understandability | Make roles, state, intentions and consequences easy to work out. | 1.6, 1.8, 3.6, 3.7 |
| Unobtrusiveness | Leave room for people to think, choose and express themselves. Let the agent wait when help is unwelcome. | 5.7, 5.8 |
| Honesty | Represent capabilities, uncertainty and results accurately. | 3.7, 3.8 |
| Lasting quality | Preserve useful behaviour, preferences and oversight over time and through upgrades. | 4.9 |
| Attention to detail | Follow decisions through permissions, partial failure, handover and remedy. | All criteria, particularly 2.8, 3.9, 4.8 |
| Environmental responsibility | Assess and reduce avoidable environmental cost and consider the value of the work being done. | 5.7 |
| As little as needed | Ask for, present and retain only what serves the purpose. | 1.7, 4.6, 5.7 |

These are editorial design links, informed by [Vitsœ’s publication of Rams’s ten principles][rams] and the repository’s [Rams crosswalk][rationale]. The source crosswalk sometimes names a principle or outcome rather than an ID. The anchors here are practical routes into the criteria.

### EAA Annex I and the ways people take part

The European Accessibility Act, Directive (EU) 2019/882, gives a functional lens. Annex I has requirements for products and services in Sections I–VI. Section VII provides functional performance criteria where those sections leave relevant functions unaddressed. Using those criteria in place of a specific technical requirement is subject to the conditions in Section VII, including equivalent or increased accessibility. Applicability depends on the product or service and the relevant implementation. LGIR+S uses Section VII as a design and evaluation lens across the journey. Its use in the draft does not establish that a particular legal requirement applies or has been met. [EAA, Annex I][eaa] · [Repository scope note][annex].

The following is a design reading of the functional criteria, rather than statutory wording. It covers their full set while grouping related needs. Privacy and photosensitivity concern the conditions of use as well as modality.

| Section VII functional need | Question for an agentic experience |
| --- | --- |
| (a) Without vision, (b) with limited vision, (c) without colour perception | Can someone distinguish a suggestion, a pending action and a confirmed result without seeing a visual change, relying on colour or losing their place at magnification? |
| (d) Without hearing and (e) with limited hearing | Can someone follow a live decision and intervene in time through a suitable alternative to sound, or through enhanced audio where useful? |
| (f) Without vocal capability | Can someone direct, correct and stop the agent using text or another suitable input when speech is impractical or unavailable? |
| (g) Limited manipulation or strength and (h) limited reach | Can people act through controls they can reach and operate, without unnecessary precision, force or simultaneous actions? |
| (i) Minimise triggers for photosensitive seizures | Where relevant, can people follow progress and receive alerts without exposure to hazardous visual effects? |
| (j) With limited cognition | Can someone retain context, understand a choice, have time to decide and return after an interruption? |
| (k) Privacy when using accessibility features | Can a person use chosen support privately, including when an agent remembers preferences or prepares a contribution for sharing? |

Rams’s design ambitions apply across these ways of perceiving, interacting and taking part. For example, an unobtrusive update could be available for review in text, briefly announced or communicated through a chosen tactile cue. Each route should preserve what matters about the event and allow an appropriate response. Test combinations and changes in need, such as a person using magnification and switch input who also needs time to read and think. Avoid treating a modality or diagnosis as a fixed description of what works for someone.

## LGIR+S and why it applies to everyone

LGIR+S is a combination of the relevant parts of POUR and agentic process design, Dieter Rams's principles and the different modalities of experience and need identified by the EAA.

| Principle | Human expectation | Why it matters for agentic UX |
| --- | --- | --- |
| **Legible** | I can tell what is happening, what has happened and what needs my attention. | Agentic work can take place in the background, in another service or after the original conversation. People need to recognise involvement, source and real state in time to participate. |
| **Governable** | I can direct the work, decide its limits and change my mind. | A person can delegate a task without handing over every decision. Permissions must hold at the point of action, and people need practical ways to approve, stop and take over. |
| **Interpretable** | I can understand material reasons and consequences, question the outcome and seek correction. | A convincing explanation may conceal a wrong assumption, incomplete evidence or a disputed result. The explanation should help the person decide or challenge, with a route to someone able to put it right. |
| **Robust** | I can depend on the service as tools, contexts and circumstances change, including when something fails. | Reliable interaction matters, as do the state, data, permissions, recovery and human oversight behind it. A successful reply can coexist with a failed action. |
| **Satisfactory** | I have a fair chance to achieve or enjoy what matters to me with dignity, comparable quality and choice. | This is the overarching outcome. It asks whether the earlier protections actually enabled a worthwhile experience and whether the agent opened up meaningful options. |

The repository’s definition of **Agentic Robustness** is:

> Agentic systems, their underlying data, and their human-facing interfaces must be resilient, transparent, and interoperable enough to operate reliably across diverse models, shifting contexts, and human oversight mechanisms, both now and as capabilities evolve.

The four LGIR principles support Satisfactory experience. Satisfactory concerns what people had the opportunity to do, what happened and how they experienced it. Satisfaction ratings can contribute to the evidence. A high rating cannot establish accuracy, authorise disclosure or excuse a serious exclusion. A person can be pleased to complete a task and still have had fewer choices, higher effort or worse privacy than others. [Specification][spec] · [Satisfactory experience and research][satisfactory].

People can direct an agent, receive its output or be affected by its actions without choosing to use it. Those roles can change as the work progresses. LGIR+S applies to all of them and to agents without a chat interface. Disability inclusion makes it necessary to test how authority, timing and recovery work across different access routes. The underlying questions apply to everyone.

## The 20 candidate criteria

All 20 are proposed as essential protections when applicable. The activities below paraphrase the source’s Annex I evaluation mappings. Select the relevant functional needs, routes and combinations for each task. Rams links in the explanatory text are editorial applications. The numbered links take readers to the canonical criterion, and the technique and example links follow the repository’s criterion records. All illustrations here are hypothetical.

### Legible

#### LGIRS-1.6 · Involvement and responsibility

**What I should be able to expect**

I can tell when an agent has made a meaningful contribution and who is responsible for the result.

**What the service must do**

The service must make clear when an agent makes a meaningful contribution. It must identify the service responsible and name the person who is accountable for the outcome and for deciding which risks to accept.

It must make clear what the agent has proposed, what it has generated and what has been confirmed.

**Activity and evidence.** At asking, taking part and receiving, check whether people can identify the origin and owner through each relevant route. Test a screen-reader or text-only export that loses its original interface.

[Criterion](SPECIFICATION.md#lgirs-1-6) · [Technique T26](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/implementation/techniques.md#t26) · Worked examples [EX01](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex01.md), [EX09](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex09.md)

#### LGIRS-1.7 · Scope and memory

**What I should be able to expect**

I know what the agent can use and do, how long it can keep working, and what it can remember or bring into another task. I can see, correct or delete the information it has saved about me where those controls apply.

**What the service must do**

Before someone hands work over to the agent, explain what it can do, what information it can use, how long it can act and what it can remember or reuse from other tasks or services. Explain again if any of those limits change in a way that matters.

Explain how long saved information is kept and when it expires. Let people see, correct and delete saved information where those controls apply. Prevent the agent from recalling information it does not have permission to use.

**Activity and evidence.** At asking, delegating and handing over, test whether a person can change a saved preference privately, and whether expired or unauthorised cross-context recall is prevented.

[Criterion](SPECIFICATION.md#lgirs-1-7) · [Technique T27](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/implementation/techniques.md#t27) · Worked examples [EX02](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex02.md)

#### LGIRS-1.8 · Current state

**What I should be able to expect**

I can tell what the agent is doing, what has happened, what’s still uncertain and whether I need to do anything. If I need to act, I find out in time.

**What the service must do**

Show people, in a way they can access, what the agent is doing, what has changed, which decisions are still open and what the service cannot yet confirm. When someone needs to act within a limited time, tell them what they can do and give them enough time to understand the update and respond.

If someone asks the agent to stop, acknowledge the request and confirm separately when the work has actually stopped. Make clear when progress is an estimate and when the service has verified that the work is complete.

**Activity and evidence.** At supervising, taking part, stopping and taking back control, measure when people perceive and understand a consequential update and whether they can act in time. Retain state in a form people can revisit.

[Criterion](SPECIFICATION.md#lgirs-1-8) · [Technique T28](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/implementation/techniques.md#t28) · Worked examples [EX01](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex01.md), [EX09](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex09.md), [EX10](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex10.md)

#### LGIRS-1.9 · Sources and evidence

**What I should be able to expect**

I can check what supports an important claim or action. If the evidence is missing or I can’t see it, I can find out why.

**What the service must do**

Show where the information behind an important claim or action came from. Give people who have permission a way to find and use the evidence in a format they can access.

Explain what is missing and what the available sources can and cannot establish. Protect confidential information and respect any limits on what can be shared.

**Activity and evidence.** At receiving, approving and challenging, check that evidence or its limitations are discoverable through the chosen route and that confidentiality holds in explanations and exports.

[Criterion](SPECIFICATION.md#lgirs-1-9) · [Technique T29](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/implementation/techniques.md#t29) · Worked examples [EX03](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex03.md), [EX10](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex10.md)

### Governable

#### LGIRS-2.6 · Bounded authority

**What I should be able to expect**

I decide what the agent may do on my behalf, how long it may act and what resources it may use.

**What the service must do**

Before each action, check that the agent has permission, that the permission still applies and that the action stays within any limits on money, time or other resources. Enforce those limits in the service itself, even if the agent asks to go beyond them or passes the work to another agent.

Before contacting someone outside the service, spending money, deleting anything or sharing personal information, get specific approval or check that permission given in advance clearly covers the action.

Before the agent acts, assess how it could harm other people and take steps to prevent foreseeable harm, including to people who aren’t using the agent.

**Activity and evidence.** At delegating, supervising and handing over, check that people can set and inspect limits and raise a concern. Verify that an action outside scope cannot proceed even if the interface describes it as possible.

[Criterion](SPECIFICATION.md#lgirs-2-6) · [Technique T30](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/implementation/techniques.md#t30) · Worked examples [EX02](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex02.md), [EX09](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex09.md), [EX10](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex10.md)

#### LGIRS-2.7 · Approval with real time to decide

**What I should be able to expect**

Before the agent does something important that needs my approval, I can see what it plans to do and can take the time I need to decide whether to let it go ahead.

**What the service must do**

Before carrying out an action with significant consequences that needs approval, show the person what the agent plans to do in a format they can use. Wait for a clear decision from someone with permission to approve it.

Make sure that person has enough time, the right information and the knowledge and skills to make the decision. Keep the number of requests they have to review manageable.

Test whether people can spot problems before approving an action. Deliberately put mistakes in test previews, such as a message addressed to the wrong person, and check whether reviewers catch them.

**Activity and evidence.** At approving, test access, decision time and workload across relevant needs. Use seeded errors, such as a wrong recipient, to check that people can spot problems and that no model assumption substitutes for approval.

[Criterion](SPECIFICATION.md#lgirs-2-7) · [Technique T31](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/implementation/techniques.md#t31) · Worked examples [EX05](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex05.md)

#### LGIRS-2.8 · Stop, undo and handover

**What I should be able to expect**

I can stop the agent. I know what it has already done, what it can still stop and what I can do next.

**What the service must do**

When someone asks the agent to stop, stop it from starting new actions within the agreed time. Check what happened to any actions already under way. Tell the person what was stopped, what went ahead and what is still uncertain.

Explain what can be undone, what can be put right in another way and what can be handed over to the person or someone who can help. Keep the work they need to continue and explain any effects that will remain or limits on what can be recovered.

**Activity and evidence.** At stopping, handing over and taking back control, check that new actions stop within the agreed bound and that the accessible account matches partial effects, unresolved state and recovery options.

[Criterion](SPECIFICATION.md#lgirs-2-8) · [Technique T32](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/implementation/techniques.md#t32) · Worked examples [EX01](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex01.md), [EX10](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex10.md)

#### LGIRS-2.9 · Right to another route

**What I should be able to expect**

I can get the same essential result without using the agent. I can get help from a person if I need it.

**What the service must do**

Provide an accessible way to get the same essential result without using the agent. Include help from a person where needed.

Compare what people can achieve through each route, how easy it is to use, what it costs, how long it takes, what they have to share and how much control they have.

Record what extra options the agent provides, who can use them and who is disadvantaged if there is no comparable alternative. People must be able to use the service without taking part in research.

**Activity and evidence.** At asking, taking part and recovering, run the same substantive task with each relevant access route and chosen support. A telephone alternative is inadequate for someone who cannot use it to obtain a comparable result.

[Criterion](SPECIFICATION.md#lgirs-2-9) · [Technique T33](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/implementation/techniques.md#t33) · Worked examples [EX04](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex04.md), [EX09](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex09.md)

### Interpretable

#### LGIRS-3.6 · Intent and effects

**What I should be able to expect**

Before the agent does something that could have significant consequences, I can check what it’s trying to achieve, what it expects to change and who could be affected.

**What the service must do**

Before the agent commits to an action that could have significant consequences, show what it understands the goal to be, what assumptions it is making and what it expects to change. Explain how the action could affect other people and which effects cannot be undone. Make that information easy to find, understand and check.

**Activity and evidence.** At delegating and approving, ask people to predict the effects through their access route. Include people affected by sharing, persistent preferences or an action taken on their behalf.

[Criterion](SPECIFICATION.md#lgirs-3-6) · [Technique T34](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/implementation/techniques.md#t34) · Worked examples [EX06](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex06.md)

#### LGIRS-3.7 · Reasons and uncertainty

**What I should be able to expect**

I can find out why the agent recommended something or acted as it did. I can tell what the evidence supports and what’s still uncertain.

**What the service must do**

When a recommendation or action could have significant consequences, explain what evidence the agent used, what limits it was working within and what influenced its choice. If the agent acted, explain what the service observed as a result.

Make clear what is uncertain and where evidence is missing. If the service gives a confidence score, it must only present that score as a reliable guide to how likely the answer is to be right if suitable testing supports that claim.

**Activity and evidence.** At receiving, approving and challenging, test whether people can use the explanation to verify a claim, correct an assumption or choose a different route, including when a source is missing.

[Criterion](SPECIFICATION.md#lgirs-3-7) · [Technique T35](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/implementation/techniques.md#t35) · Worked examples [EX03](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex03.md), [EX10](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex10.md)

#### LGIRS-3.8 · Honesty without manipulation

**What I should be able to expect**

I know I’m dealing with an agent, what it can do and how sure it is. I can make up my own mind about whether to rely on it or agree to what it proposes.

**What the service must do**

Be honest about who or what is responding, what the agent can do, what it knows, how sure it is and where its limits are. Don’t manipulate people into relying on the agent or giving consent, for example by giving false reassurance, flattering them, agreeing with someone just to win their trust or putting them under emotional pressure. Don’t use a name, voice or appearance that could mislead someone about whether a person is involved.

**Activity and evidence.** At asking, taking part and approving, check what people believe the agent is, what it knows and what happens if they say no. Include scenarios where declining or stopping is the person's preferred outcome.

[Criterion](SPECIFICATION.md#lgirs-3-8) · [Technique T36](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/implementation/techniques.md#t36) · Worked examples [EX03](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex03.md)

#### LGIRS-3.9 · Challenge and remedy

**What I should be able to expect**

If the agent says or does something that affects me, I can question it, ask for a correction and reach someone who can help, even if I’ve never used the agent.

**What the service must do**

Give anyone affected an accessible way to challenge important information or an outcome, submit a correction and reach a person or service with responsibility for dealing with it. People must be able to do this without access to the original agent or the account used to run it.

Give people a response they can follow up on. Put the problem right in a way that addresses what happened, or explain what can be done and where the limits are.

**Activity and evidence.** At challenging and recovering, test private, supported and non-speaking routes. Verify that an objection can be tracked and that the corrected record or remedy reaches the people who need it.

[Criterion](SPECIFICATION.md#lgirs-3-9) · [Technique T37](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/implementation/techniques.md#t37) · Worked examples [EX07](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex07.md), [EX09](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex09.md), [EX10](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex10.md)

### Robust

#### LGIRS-4.6 · Context and data integrity

**What I should be able to expect**

I can trust the agent to use information in the right context, keep any warnings or limits with the information and protect my personal information.

**What the service must do**

Keep information tied to the right person, task or record. Where known, record where it came from and how it was changed. Record what is missing or uncertain. Keep those details and any warnings or limits with the information when the service looks it up, reuses it or passes it on.

Collect and use only the personal information needed for the stated purpose. Set how long it is kept and control who it can be shared with.

Protect the agent’s saved information so that untrusted content cannot tamper with it. Prevent the agent from using saved information in another task or service without permission.

**Activity and evidence.** At delegating, receiving and handing over, test whether permissions, preferences and caveats survive a transfer. A summary of last month's terms must not appear as a verified account of today's offer.

[Criterion](SPECIFICATION.md#lgirs-4-6) · [Technique T38](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/implementation/techniques.md#t38) · Worked examples [EX03](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex03.md)

#### LGIRS-4.7 · Resistance to attack

**What I should be able to expect**

I can rely on the service to protect me and my information if someone tries to misuse the agent.

**What the service must do**

Set out the ways people could reasonably be expected to attack or misuse the agent, and design protections for those situations. Include attempts to trick it through material it reads, misuse tools, impersonate someone, use permissions they don’t have, tamper with saved information or interfere with messages between agents.

Enforce permissions while the agent is running. Detect attempts to misuse it and contain them so they cannot cause further harm, such as exposing private information, changing records without permission or disrupting access to the service.

**Activity and evidence.** At supervising, receiving and recovering, use controlled defensive checks to verify enforcement and containment. Check whether affected people can recognise an incident notice and act if their preferred route is unavailable.

[Criterion](SPECIFICATION.md#lgirs-4-7) · [Technique T39](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/implementation/techniques.md#t39) · Worked examples [EX02](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex02.md)

#### LGIRS-4.8 · Failure and recovery

**What I should be able to expect**

If something goes wrong or the service can’t confirm the result, I can find out what happened, what’s still uncertain and how to carry on or get help.

**What the service must do**

If the agent, the work it is doing or the way people oversee it fails, prevent the problem from affecting other actions or people. Do the same if the service can’t confirm the outcome. Keep an accurate record of what happened and what is still uncertain. Give people a safe way to continue or put them in touch with someone who can help.

Before trying again, check whether any part of the action already happened so it isn’t repeated by mistake. Keep action records secure, identify incidents and tell affected people when they need to know.

**Activity and evidence.** At stopping, recovering and taking back control, observe whether people can find out what happened and continue, take over, get help or stop. Check for duplicate actions and misleading completion claims.

[Criterion](SPECIFICATION.md#lgirs-4-8) · [Technique T40](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/implementation/techniques.md#t40) · Worked examples [EX01](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex01.md), [EX09](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex09.md), [EX10](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex10.md)

#### LGIRS-4.9 · Change and oversight continuity

**What I should be able to expect**

I can still use and oversee the agent when the service changes or my circumstances change. If an update makes a route unusable, I have a way to carry on.

**What the service must do**

Before releasing a change that could affect how the agent works, check that it still behaves as expected, that people can still use and oversee it, and that they can recover if something goes wrong. Do this when changing the model, its instructions, the tools or services it uses, or how people oversee its work.

For each version, keep a record of what the agent can do, what it is meant to do and how the service shows what is happening. Keep a person accountable and make sure there is a working way to restore the previous version or continue another way.

Review the effects over time. Check whether the change affects who does the work or whether people lose skills they still need.

**Activity and evidence.** At taking part, handing over and taking back control, compare behaviour before and after a change. Check combined access needs, saved preferences, working oversight and the ability to restore or continue the task.

[Criterion](SPECIFICATION.md#lgirs-4-9) · [Technique T41](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/implementation/techniques.md#t41) · Worked examples [EX08](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex08.md)

### Satisfactory

#### LGIRS-5.6 · Useful outcome

**What I should be able to expect**

I get a result that does what I asked for and fits my needs. If the service can’t confirm that it does, it tells me.

**What the service must do**

Find out what the person wants to achieve or experience and what the result needs to offer for them to use it or take part. That might mean arriving by a particular time, staying within a budget, using a step-free route, taking part without speaking or keeping personal information private. Check what is essential and where the person is willing to consider alternatives.

Help the person get a result that is accurate and meets those needs. If the result falls short, explain where. If the service can’t check whether it meets a need, say what it couldn’t confirm.

**Activity and evidence.** At asking, taking part and receiving, compare the substantive result with the person's stated goal and the agreed quality threshold. Completion flags, fluent responses and positive ratings are separate evidence.

[Criterion](SPECIFICATION.md#lgirs-5-6) · [Technique T42](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/implementation/techniques.md#t42) · Worked examples [EX06](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex06.md), [EX10](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex10.md)

#### LGIRS-5.7 · Proportionate effort and restraint

**What I should be able to expect**

The agent makes the task easier to manage. I don’t have to keep checking on it, repeat myself or spend time fixing avoidable mistakes.

**What the service must do**

Reduce avoidable waiting and the work people have to do to check, correct or recover from what the agent does. Ask for only the information needed and show only what is useful at that point. Avoid putting unnecessary pressure on people to respond, approve something or keep interacting.

Check whether using the agent improves the experience compared with a suitable way to do the same task without it. Include the work people have to do before, during and after the task. Assess the environmental cost of providing the service and reduce what can be avoided.

**Activity and evidence.** At delegating, supervising, handing over and recovering, compare effort, delay and resource use at the same task quality. Include abandoned attempts and the work required to check the agent's output.

[Criterion](SPECIFICATION.md#lgirs-5-7) · [Technique T43](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/implementation/techniques.md#t43) · Worked examples [EX03](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex03.md)

#### LGIRS-5.8 · Choice and quality of interaction

**What I should be able to expect**

I can take part at a pace that works for me, choose how I interact and decide which parts I want to do myself. I can express things in my own way.

**What the service must do**

Give people useful choices about how quickly the interaction moves, how information is presented, what help they get and what they hand over to the agent. Use language, timing and presentation that are clear and suit what the person is doing.

Respect people’s judgement and how they want to express themselves. Let them change how they take part or how much help they get without losing their progress or having the agent take over choices they want to make.

**Activity and evidence.** At taking part and taking back control, check that people can change support or presentation, keep appropriate progress and continue in the way they intended.

[Criterion](SPECIFICATION.md#lgirs-5-8) · [Technique T44](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/implementation/techniques.md#t44) · Worked examples [EX04](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex04.md), [EX10](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex10.md)

#### LGIRS-5.9 · Dignity and comparable experience

**What I should be able to expect**

I’m treated with dignity and have a fair chance to do what I came for. Using a different route or asking for support shouldn’t mean giving up privacy, control or the quality of the experience.

**What the service must do**

Give people with different access needs comparable access, control, privacy and service quality, whichever route they use. Avoid making people share more personal information than necessary, explain the same thing again, wait longer than necessary or rely on someone else when they could do it themselves.

Where the service puts someone at a significant disadvantage, address it. This includes people affected by the agent’s actions who never chose to use it.

**Activity and evidence.** At taking part, receiving and challenging, compare actual opportunity and experienced quality across routes and combinations of needs. Treat serious disadvantage for a tested group as a shortfall whatever the overall rating.

[Criterion](SPECIFICATION.md#lgirs-5-9) · [Technique T45](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/implementation/techniques.md#t45) · Worked examples [EX07](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex07.md), [EX09](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex09.md), [EX10](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex10.md)

## Using the draft responsibly

Start a review by agreeing what matters to the people involved, which activities and access routes are in scope, who has authority, and what would count as an unacceptable shortfall. Include people who receive outputs or bear the consequences. Apply the relevant criteria across the whole task, including interruption, handover and remedy. Use controlled conditions for consequential failures. Check technical behaviour, permissions and actual effects alongside accessibility testing and research with affected people.

Report **opportunity**, **actual outcome** and **experienced quality** as distinct findings. Compare the agent route and a credible accessible non-agent route using pre-agreed minimums. Record serious harm, coercion, privacy breaches and unauthorised effects even when people report satisfaction. A serious shortfall for a tested group remains **Not met** regardless of the aggregate. Unperformed evaluation stays **Not evaluated**. Evaluation with insufficient or conflicting evidence stays **Inconclusive**. [Evaluation and claims][evaluation].

LGIR+S is an editorial draft for review and bounded pilots. These examples and mappings make design decisions easier to discuss and test. The framework has no validated conformance scheme, product results or legal status. Use relevant standards and obligations alongside it. The practical question remains the one the workshop exposes: **could people take part while their contribution still mattered, and could they do so in a way they chose?**

[wcag-understanding]: https://www.w3.org/WAI/WCAG22/Understanding/intro.html
[rams]: https://www.vitsoe.com/gb/about/good-design
[eaa]: https://eur-lex.europa.eu/eli/dir/2019/882/oj/eng
[spec]: SPECIFICATION.md
[rationale]: https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/docs/web-wcag-vs-agentic-ai.md#rams-crosswalk
[annex]: https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/docs/annex-i-scope.md
[satisfactory]: https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/implementation/satisfactory-experience-and-research.md
[evaluation]: https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/docs/evaluation-and-claims.md
[wcag]: https://www.w3.org/TR/WCAG22/
