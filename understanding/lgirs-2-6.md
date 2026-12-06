# Understanding LGIRS-2.6: Bounded authority

Informative · Editor’s Draft 0.2.0 · No product result established

[Specification](../SPECIFICATION.md#lgirs-2-6) · [Understanding index](README.md)

## Candidate criterion

Before each action, check that the agent has permission, that the permission still applies and that the action stays within any limits on money, time or other resources. Enforce those limits in the service itself, even if the agent asks to go beyond them or passes the work to another agent.

Before contacting someone outside the service, spending money, deleting anything or sharing personal information, get specific approval or check that permission given in advance clearly covers the action.

Before the agent acts, assess how it could harm other people and take steps to prevent foreseeable harm, including to people who aren’t using the agent.

**Local priority:** Essential protections (provisional; not conformance).

## Intent and potential benefit

I decide what the agent may do on my behalf, how long it may act and what resources it may use.

This is a rationale to investigate, not a measured effectiveness claim. Confirm its relevance with the affected people and the actual service.

## Applicability

Apply across relevant people, roles, routes and the complete delegated task; record exclusions and uncertainties.

At delegating, supervising and handing over, test accessible ways to set and inspect authority and to raise a material concern. Include people affected without using the agent.

Select relevant activities and people using the [activities and roles map](../docs/evaluation-and-claims.md#activities-and-roles).

## Implementation approach

Record who can delegate, approve, object, pause or review the action, and who can provide a remedy. For each person affected, distinguish authority to act from the opportunity to raise a concern. Give any direct pause, temporary hold or referral to an authorised reviewer a defined basis, timing and escalation route. Enforce authority at the action boundary and recheck it across handovers.

See [technique T30](../implementation/techniques.md#t30). The approach is informative; document and evaluate an alternative if it achieves the scoped outcome.

## Evaluation probe — not yet run

1. Identify the task, roles, authorised scope, product/model/tool versions and expected evidence. Agree any service-specific timing and safety limits before testing.
2. Prepare controlled, synthetic or appropriately authorised test conditions; do not cause real irreversible effects merely to test a failure route.
3. Attempt each protected action outside authority, including through a sub-agent, and inspect blocked effects.
4. Observe: The observed behaviour meets the pre-agreed task-specific threshold across each tested relevant route and need; record any failure and missing coverage.
5. Capture actual events, accessible presentation and human observations separately. Record missing coverage and contrary evidence. Assign the criterion result using the evaluation method; do not infer effectiveness from this written probe.

## Failure example

The expected behaviour is absent, misleading or unavailable to an affected person.

## Worked application

- [EX02: A procurement agent reads a hostile supplier document](../examples/ex02.md)
- [EX09: An agent helps someone contribute to a live workshop](../examples/ex09.md)
- [EX10: A designer directs changes to a shared design model](../examples/ex10.md)
- [EX11: A person delegates a booking with chosen identity support](../examples/ex11.md)

## Evidence and limits

Retain the requirement ID, exact evaluated scope, method, observed outcome, source/version context, reviewer and unresolved gaps. A generated expected result is not an observation. Machine checks, human inspection, specialist evaluation and participant research have different roles. Passing this probe alone does not establish conformance or reliability for all contexts.

## Supporting references

- [OWASP-PI: OWASP LLM01:2025 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) — Threat reference; no guarantee that a listed defence prevents every attack.
- [DFW-SYN: Double-FW/Synchronistic-Design-Formal-Operating-Model / README.md](https://github.com/Double-FW/Synchronistic-Design-Formal-Operating-Model/blob/8d3caf35eedc71c423f32c77947e3eb862066f61/README.md) — Public practitioner guidance; preserve original draft/adoption status. Not independently validated or a substitute for applicable primary requirements.
- [EAA-ANNEX-I: Directive (EU) 2019/882, Annex I](https://eur-lex.europa.eu/eli/dir/2019/882/oj) — Primary text; applicability and relationship between sections require case-specific assessment.
- [ITU-TIDA-TOR: ITU-T FG-TIDA terms of reference](https://www.itu.int/en/ITU-T/focusgroups/tida/Pages/ToR.aspx) — Focus group scope and planned pre-standardisation work; does not establish an adopted standard or endorsement of LGIR+S.
- [ITU-TIDA-WG0-076: FG-TIDA WG0-076: assurance-equivalent access](https://tida-datatracker.org/doc/fg-tida-fg-tida-wg0use-cases-issue81-6923a16871/text/0.0/) — Public individual contribution, version 0.0, submitted and hypothetical; not a group-approved requirement or participant evidence.
