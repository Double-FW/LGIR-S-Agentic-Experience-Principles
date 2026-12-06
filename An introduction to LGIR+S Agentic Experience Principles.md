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

People need to know when an agent has materially contributed and who is responsible for the result. In a workshop, label an AI summary, a person's draft and the group's confirmed decision distinctly. Give people a usable route to the responsible service and named human owner, including when they receive only an exported output.

**Activity and evidence.** At asking, taking part and receiving, check whether people can identify the origin and owner through each relevant route. Test a screen-reader or text-only export that loses its original interface.

[Criterion](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/SPECIFICATION.md#lgirs-1-6) · [Technique T26](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/implementation/techniques.md#t26) · Worked examples [EX01](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex01.md), [EX09](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex09.md)

#### LGIRS-1.7 · Scope and memory

Describe what the agent can use and do, for how long, and what memory can travel between contexts. Separate a session instruction from a saved preference and a retained service record. Let people inspect, correct and delete applicable persistent memories and explain expiry and retention when authority is first given or materially changes.

**Activity and evidence.** At asking, delegating and handing over, test whether a person can change a saved preference privately, and whether expired or unauthorised cross-context recall is prevented.

[Criterion](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/SPECIFICATION.md#lgirs-1-7) · [Technique T27](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/implementation/techniques.md#t27) · Worked examples [EX02](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex02.md)

#### LGIRS-1.8 · Current state

Give people a usable account of what is pending, confirmed or uncertain and what requires their attention. A progress message should distinguish requesting a stop from work actually ceasing. Timing is part of the design. Status available after a decision window closes cannot help someone act within it.

**Activity and evidence.** At supervising, taking part, stopping and taking back control, measure when people perceive and understand a consequential update and whether they can act in time. Retain state in a form people can revisit.

[Criterion](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/SPECIFICATION.md#lgirs-1-8) · [Technique T28](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/implementation/techniques.md#t28) · Worked examples [EX01](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex01.md), [EX09](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex09.md), [EX10](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex10.md)

#### LGIRS-1.9 · Sources and evidence

Connect consequential claims and actions to evidence that authorised people can inspect. Show what source was used and where evidence is missing. In a service recommendation, distinguish an official policy from the agent's summary. Protect information the person is not entitled to see, including material about other people.

**Activity and evidence.** At receiving, approving and challenging, check that evidence or its limitations are discoverable through the chosen route and that confidentiality holds in explanations and exports.

[Criterion](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/SPECIFICATION.md#lgirs-1-9) · [Technique T29](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/implementation/techniques.md#t29) · Worked examples [EX03](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex03.md), [EX10](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex10.md)

### Governable

#### LGIRS-2.6 · Bounded authority

Define what the agent can do, on whose behalf, with what limits and for how long. Enforce authority at every action boundary, including when work passes to another agent. Communication, spending, deletion and disclosure of personal data need specific approval or appropriately bounded standing authority. Consider foreseeable effects on people who did not delegate anything.

**Activity and evidence.** At delegating, supervising and handing over, check that people can set and inspect limits and raise a concern. Verify that an action outside scope cannot proceed even if the interface describes it as possible.

[Criterion](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/SPECIFICATION.md#lgirs-2-6) · [Technique T30](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/implementation/techniques.md#t30) · Worked examples [EX02](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex02.md), [EX09](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex09.md), [EX10](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex10.md)

#### LGIRS-2.7 · Approval with real time to decide

An approval is a decision with enough time and information to understand a commitment. Show the actual target, scope and material consequences in an accessible preview. Keep the number of approvals manageable and ensure the authorised person can inspect, amend or decline. Repeated prompts or a timer can make approval nominal.

**Activity and evidence.** At approving, test access, decision time and workload across relevant needs. Use seeded errors, such as a wrong recipient, to check that people can spot problems and that no model assumption substitutes for approval.

[Criterion](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/SPECIFICATION.md#lgirs-2-7) · [Technique T31](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/implementation/techniques.md#t31) · Worked examples [EX05](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex05.md)

#### LGIRS-2.8 · Stop, undo and handover

Give people a usable stop and a truthful account of work already in motion. Some actions can be undone, some require remedy and some have lasting effects. Preserve appropriate progress and make transfer back to the person or to a responsible service possible. For example, closing a panel cannot silently be treated as cancelling a submitted request.

**Activity and evidence.** At stopping, handing over and taking back control, check that new actions stop within the agreed bound and that the accessible account matches partial effects, unresolved state and recovery options.

[Criterion](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/SPECIFICATION.md#lgirs-2-8) · [Technique T32](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/implementation/techniques.md#t32) · Worked examples [EX01](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex01.md), [EX10](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex10.md)

#### LGIRS-2.9 · Right to another route

Provide an accessible non-agent way to achieve the substantive outcome, including human support where required. Compare access, cost, delay, privacy and control. If a conversational assistant adds a capability that alternatives cannot reproduce, document who benefits and who loses the opportunity. Access must not depend on participating in research.

**Activity and evidence.** At asking, taking part and recovering, run the same substantive task with each relevant access route and chosen support. A telephone alternative is inadequate for someone who cannot use it to obtain a comparable result.

[Criterion](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/SPECIFICATION.md#lgirs-2-9) · [Technique T33](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/implementation/techniques.md#t33) · Worked examples [EX04](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex04.md), [EX09](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex09.md)

### Interpretable

#### LGIRS-3.6 · Intent and effects

Before a material commitment, show what the agent understands the goal to be, which assumptions it is using, what it plans to change and who else may be affected. Distinguish a private edit from publishing to a group. Explain what cannot be reversed. This describes the proposed effects, while approval asks whether the person has actually authorised them.

**Activity and evidence.** At delegating and approving, ask people to predict the effects through their access route. Include people affected by sharing, persistent preferences or an action taken on their behalf.

[Criterion](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/SPECIFICATION.md#lgirs-3-6) · [Technique T34](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/implementation/techniques.md#t34) · Worked examples [EX06](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex06.md)

#### LGIRS-3.7 · Reasons and uncertainty

Give a usable explanation grounded in the evidence, constraints and material factors that shaped a recommendation or action. Separate verified facts, assumptions and gaps. Plain language helps only if it preserves the uncertainty that matters to the choice. A numerical confidence claim needs appropriate calibration evidence.

**Activity and evidence.** At receiving, approving and challenging, test whether people can use the explanation to verify a claim, correct an assumption or choose a different route, including when a source is missing.

[Criterion](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/SPECIFICATION.md#lgirs-3-7) · [Technique T35](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/implementation/techniques.md#t35) · Worked examples [EX03](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex03.md), [EX10](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex10.md)

#### LGIRS-3.8 · Honesty without manipulation

Describe identity, capability, certainty and limitations accurately. Design the voice and presentation to support informed choice. Warmth can be welcome, but a friendly tone must not imply a person checked the result, a booking is guaranteed or declining help has a penalty. Avoid pressuring or flattering people into reliance.

**Activity and evidence.** At asking, taking part and approving, check what people believe the agent is, what it knows and what happens if they say no. Include scenarios where declining or stopping is the person's preferred outcome.

[Criterion](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/SPECIFICATION.md#lgirs-3-8) · [Technique T36](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/implementation/techniques.md#t36) · Worked examples [EX03](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex03.md)

#### LGIRS-3.9 · Challenge and remedy

People need an accessible way to challenge material information or an outcome, including people who never used the agent. A person misquoted by a meeting assistant should be able to seek correction outside the original session or account. Someone with responsibility needs to respond and provide an effective remedy or explain its limits.

**Activity and evidence.** At challenging and recovering, test private, supported and non-speaking routes. Verify that an objection can be tracked and that the corrected record or remedy reaches the people who need it.

[Criterion](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/SPECIFICATION.md#lgirs-3-9) · [Technique T37](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/implementation/techniques.md#t37) · Worked examples [EX07](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex07.md), [EX09](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex09.md), [EX10](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex10.md)

### Robust

#### LGIRS-4.6 · Context and data integrity

Keep the right context attached to information as it moves. Carry provenance, versions, transformations and qualifications through retrieval, summary and export. Limit personal data to stated purposes, with controls on retention and onward disclosure. Keep memory and access settings from leaking into unrelated contexts.

**Activity and evidence.** At delegating, receiving and handing over, test whether permissions, preferences and caveats survive a transfer. A summary of last month's terms must not appear as a verified account of today's offer.

[Criterion](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/SPECIFICATION.md#lgirs-4-6) · [Technique T38](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/implementation/techniques.md#t38) · Worked examples [EX03](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex03.md)

#### LGIRS-4.7 · Resistance to attack

Protect the service against foreseeable misuse within a declared threat model. Enforce permissions and detect and contain attempts to misuse tools, identity, data or memory. A message or document the agent reads can supply evidence without granting permission to act. Investigation and containment should preserve usable oversight.

**Activity and evidence.** At supervising, receiving and recovering, use controlled defensive checks to verify enforcement and containment. Check whether affected people can recognise an incident notice and act if their preferred route is unavailable.

[Criterion](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/SPECIFICATION.md#lgirs-4-7) · [Technique T39](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/implementation/techniques.md#t39) · Worked examples [EX02](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex02.md)

#### LGIRS-4.8 · Failure and recovery

When execution fails or the outcome is uncertain, contain further effects and preserve the actual state. Reconcile partial work before retrying. If a booking response is lost after submission, check the official record rather than assuming it failed. Provide a safe fallback or route to a responsible person and protect the records needed to investigate.

**Activity and evidence.** At stopping, recovering and taking back control, observe whether people can find out what happened and continue, take over, get help or stop. Check for duplicate actions and misleading completion claims.

[Criterion](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/SPECIFICATION.md#lgirs-4-8) · [Technique T40](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/implementation/techniques.md#t40) · Worked examples [EX01](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex01.md), [EX09](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex09.md), [EX10](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex10.md)

#### LGIRS-4.9 · Change and oversight continuity

Test material changes to models, prompts, tools, integrations and oversight before affected release. Maintain versioned expectations about capability, intent and state, named human ownership and a working rollback or alternative. Over time, ask how updates alter who does the work and which skills people retain.

**Activity and evidence.** At taking part, handing over and taking back control, compare behaviour before and after a change. Check combined access needs, saved preferences, working oversight and the ability to restore or continue the task.

[Criterion](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/SPECIFICATION.md#lgirs-4-9) · [Technique T41](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/implementation/techniques.md#t41) · Worked examples [EX08](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex08.md)

### Satisfactory

#### LGIRS-5.6 · Useful outcome

Establish what the person wants to achieve or enjoy and any material constraints. Verify usefulness against that purpose. A journey recommendation may be accurate as a timetable entry yet fail the person if an essential transfer is unavailable. Make it clear if the intended outcome is unmet or cannot be checked.

**Activity and evidence.** At asking, taking part and receiving, compare the substantive result with the person's stated goal and the agreed quality threshold. Completion flags, fluent responses and positive ratings are separate evidence.

[Criterion](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/SPECIFICATION.md#lgirs-5-6) · [Technique T42](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/implementation/techniques.md#t42) · Worked examples [EX06](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex06.md), [EX10](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex10.md)

#### LGIRS-5.7 · Proportionate effort and restraint

Count all the work the experience leaves behind, including waiting, supervising, checking, correcting and repeated explanation. Also assess avoidable resource use and environmental cost. A useful intervention may be a small cue at the right moment or silence while the person works. Compare with a credible non-agent route.

**Activity and evidence.** At delegating, supervising, handing over and recovering, compare effort, delay and resource use at the same task quality. Include abandoned attempts and the work required to check the agent's output.

[Criterion](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/SPECIFICATION.md#lgirs-5-7) · [Technique T43](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/implementation/techniques.md#t43) · Worked examples [EX03](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex03.md)

#### LGIRS-5.8 · Choice and quality of interaction

Let people choose relevant pace, language, presentation, assistance and delegation. Preserve judgement, expression and authorship. A person might ask an agent to carry out a physically demanding action while keeping the creative choice. Allow adjustments throughout the experience and make transfers between routes understandable.

**Activity and evidence.** At taking part and taking back control, check that people can change support or presentation, keep appropriate progress and continue in the way they intended.

[Criterion](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/SPECIFICATION.md#lgirs-5-8) · [Technique T44](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/implementation/techniques.md#t44) · Worked examples [EX04](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex04.md), [EX10](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex10.md)

#### LGIRS-5.9 · Dignity and comparable experience

Assess dignity through real opportunity, privacy, control and quality across needs and routes. Someone attending a workshop should be able to contribute without publicly announcing their access requirements or accepting a role with less influence. Include people affected by the agent and those unable to participate in the first place.

**Activity and evidence.** At taking part, receiving and challenging, compare actual opportunity and experienced quality across routes and combinations of needs. Treat serious disadvantage for a tested group as a shortfall whatever the overall rating.

[Criterion](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/SPECIFICATION.md#lgirs-5-9) · [Technique T45](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/implementation/techniques.md#t45) · Worked examples [EX07](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex07.md), [EX09](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex09.md), [EX10](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/examples/ex10.md)

## Using the draft responsibly

Start a review by agreeing what matters to the people involved, which activities and access routes are in scope, who has authority, and what would count as an unacceptable shortfall. Include people who receive outputs or bear the consequences. Apply the relevant criteria across the whole task, including interruption, handover and remedy. Use controlled conditions for consequential failures. Check technical behaviour, permissions and actual effects alongside accessibility testing and research with affected people.

Report **opportunity**, **actual outcome** and **experienced quality** as distinct findings. Compare the agent route and a credible accessible non-agent route using pre-agreed minimums. Record serious harm, coercion, privacy breaches and unauthorised effects even when people report satisfaction. A serious shortfall for a tested group remains **Not met** regardless of the aggregate. Unperformed evaluation stays **Not evaluated**. Evaluation with insufficient or conflicting evidence stays **Inconclusive**. [Evaluation and claims][evaluation].

LGIR+S is an editorial draft for review and bounded pilots. These examples and mappings make design decisions easier to discuss and test. The framework has no validated conformance scheme, product results or legal status. Use relevant standards and obligations alongside it. The practical question remains the one the workshop exposes: **could people take part while their contribution still mattered, and could they do so in a way they chose?**

[wcag-understanding]: https://www.w3.org/WAI/WCAG22/Understanding/intro.html
[rams]: https://www.vitsoe.com/gb/about/good-design
[eaa]: https://eur-lex.europa.eu/eli/dir/2019/882/oj/eng
[spec]: https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/SPECIFICATION.md
[rationale]: https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/docs/web-wcag-vs-agentic-ai.md#rams-crosswalk
[annex]: https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/docs/annex-i-scope.md
[satisfactory]: https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/implementation/satisfactory-experience-and-research.md
[evaluation]: https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/7ba712d47ed21af42bee941f26856a3bbf2186d2/docs/evaluation-and-claims.md
[wcag]: https://www.w3.org/TR/WCAG22/
