# LGIR+S: Agentic Experience Principles

**Legible · Governable · Interpretable · Robust + Satisfactory**

Double FW Ltd · Editor's Draft 0.2.0 · 3 December 2026 · MIT

Start with the person. What are they trying to do, take part in or enjoy? What matters to them? What could the agent make possible, and what could happen to them or to others?

LGIR+S is a draft for designing and evaluating the complete experience of using, directing or being affected by an agent. Consider asking, delegating, supervising, approving, stopping, recovering and challenging, including when an agent works in the background or moves between services.

## The one-page model

| Principle | What I should be able to expect |
| --- | --- |
| Legible | I can tell what's happening, what has happened and what needs my attention. |
| Governable | I decide what the agent may do on my behalf. I can change my mind and know what can still be stopped or undone. |
| Interpretable | I can understand why the agent acted as it did, question the outcome and get it put right. |
| Robust | I can depend on it when things change or go wrong. |
| Satisfactory | I have a fair chance to achieve or enjoy what matters to me, on my own terms, with dignity and comparable choice and quality. |

- **EAA Annex I, Section VII** helps identify whose ways of taking part the design needs to consider and where barriers might arise. Consider overlapping and changing needs across the journey. See [Annex I scope](docs/annex-i-scope.md).
- **LGIR** describes what people need to understand, direct, challenge and depend on agentic behaviour.
- **Dieter Rams's ten principles** inform design quality. An agent can adapt how someone takes part and preserve what they value, such as suspense in a game or the character of a service. See the [design rationale](docs/web-wcag-vs-agentic-ai.md#rams-crosswalk).
- **Satisfactory** is the overarching outcome. Compare what people can achieve, how they experience it, what it takes and what new options the agent opens up. See [Satisfactory experience](implementation/satisfactory-experience-and-research.md).

Serious harm, coercion and breaches of privacy require action even when the person directing the agent is satisfied. People affected by an agent should also be able to understand and challenge what it did.

In a live workshop, an agent might help someone follow the discussion privately and prepare a contribution. LGIR asks whether they know when the contribution will be shared, can control it, can correct the agent's interpretation and can keep taking part if the tool fails. Satisfactory asks whether they can influence the decision while it is still open and feel able to participate on their own terms.

Agree the intended outcome, access needs, thresholds, evidence and responsible human before testing. Provide a non-agent route to an equivalent service outcome. A serious shortfall for any tested group is Not met; missing evidence is Not evaluated or Inconclusive. See the [evaluation method](docs/evaluation-and-claims.md).

The owner-supplied Robust definition is preserved exactly in the [Specification](SPECIFICATION.md). This is an editorial draft, not a validated scheme or evidence of legal compliance. No real agent or participant study has been conducted.

## Start with your task

| Task | Read |
| --- | --- |
| Understand the project without technical knowledge | [Start here](START_HERE.md) |
| Read the five principles and candidate requirements | [Specification](SPECIFICATION.md) |
| Question compliance-led design | [Summary mapping and rationale](docs/web-wcag-vs-agentic-ai.md) |
| Compare candidate human outcomes, scoped thresholds and evidence routes | [Understanding catalogue](understanding/README.md) |
| Design data and context handling | [Epistemic & Data Integrity](implementation/epistemic-and-data-integrity.md) |
| Design execution and recovery | [Execution & Architectural Compatibility](implementation/execution-and-architectural-compatibility.md) |
| Design human oversight and interaction | [Human-Agent Legibility & Co-Agency](implementation/human-agent-legibility-and-co-agency.md) |
| Evaluate useful outcomes and human effort | [Satisfactory experience](implementation/satisfactory-experience-and-research.md) |
| Apply the framework to an actual project | [Applications](docs/applications.md), [worked examples](examples/README.md), [adoption runbook](docs/adoption-runbook.md) |
| Connect agentic experience with EU AI governance | [EU AI Act governance runbook](https://github.com/Double-FW/EU-AI-Act-accessibility-disability-rights-and-delivery/blob/main/docs/governance-runbook.md) and its LGIR+S workflow mapping |
| Plan assessment and report limitations | [Evaluation and claims](docs/evaluation-and-claims.md), [activities and roles](docs/evaluation-and-claims.md#activities-and-roles), [templates](templates/README.md) |
| Try the pilot scenarios | [Live workshop](examples/ex09.md), [shared design model](examples/ex10.md), [research plan](docs/research-and-open-questions.md#first-pilot-scenarios) |
| Explore identity and chosen support | [Identity and booking example](examples/ex11.md), [delegation record](templates/delegation-record.md) |
| Work with an AI assistant | [AGENTS.md](AGENTS.md) |

## What this edition contains

Five principles, 20 candidate criteria with Understanding pages, implementation techniques, eleven fictional worked applications, assessment templates, machine-readable criterion and source records, and illustrative operation records with local integrity checks. The fictional cases and proposed probes support pilot planning.

Use applicable accessibility, privacy and security requirements alongside this framework and involve affected people.

## Status and publication

Read [Status](STATUS.md), [sources](docs/references.md) and [known limitations](docs/research-and-open-questions.md). The framework is prepared for review and a bounded pilot; no operational agent, monitoring service, credential handling or Hugging Face sync is deployed by this repository.

Repository: [Double-FW/LGIR-S-Agentic-Experience-Principles](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles). This is an editor’s draft prepared for review and a bounded pilot, not a deployed product or validated conformance scheme.

Original material is copyright 2026 Double FW Ltd under [LICENSE](LICENSE). External material retains its own terms; see [NOTICE](NOTICE.md).

## Hugging Face export

The weekly publisher and its [setup instructions](huggingface/SETUP.md) preserve canonical records, source identity, draft qualifications and fictional-example status. Publish only the approved public snapshot and fixed destination. A passing structural check does not demonstrate agent performance. Verify actual workflow and destination results before reporting a completed sync.

## About the author

Gareth Ford Williams is a senior leader in accessibility and inclusive design and co-founder of Double FW Ltd. His work spans accessibility, UX, technical standards, assistive technology and inclusive media. At the BBC, he led accessibility and UX work and chaired standards governance, translating research and policy into practical guidance.

## About Double FW Ltd

Double FW Ltd is a UK accessibility and inclusive design consultancy. It helps organisations build accessibility into strategy, governance, brands, products, content and services. Its public repositories provide practical guidance for people and AI-assisted workflows.

## RAG and MCP review package

Use the [RAG review package](RAG%20Server%20Documentation/README.md) for pinned source selection, a chunk manifest, task routing and retrieval checks. Default production retrieval is empty until authorised. Cite original committed sources and applicable IDs; preserve evidence roles and follow the existing instructions above. This package does not deploy a server or certify a service.
