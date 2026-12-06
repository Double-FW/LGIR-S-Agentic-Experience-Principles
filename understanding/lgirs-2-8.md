# Understanding LGIRS-2.8: Stop, undo and handover

Informative · Editor’s Draft 0.2.0 · No product result established

[Specification](../SPECIFICATION.md#lgirs-2-8) · [Understanding index](README.md)

## Candidate criterion

When someone asks the agent to stop, stop it from starting new actions within the agreed time. Check what happened to any actions already under way. Tell the person what was stopped, what went ahead and what is still uncertain.

Explain what can be undone, what can be put right in another way and what can be handed over to the person or someone who can help. Keep the work they need to continue and explain any effects that will remain or limits on what can be recovered.

**Local priority:** Essential protections (provisional; not conformance).

## Intent and potential benefit

I can stop the agent. I know what it has already done, what it can still stop and what I can do next.

This is a rationale to investigate, not a measured effectiveness claim. Confirm its relevance with the affected people and the actual service.

## Applicability

Apply across relevant people, roles, routes and the complete delegated task; record exclusions and uncertainties.

At stopping, handing over and taking back control, test whether people can act promptly with their access route and understand partial effects, uncertainty and recovery options.

Select relevant activities and people using the [activities and roles map](../docs/evaluation-and-claims.md#activities-and-roles).

## Implementation approach

Define applicable duties, action boundaries, responsibilities and evidence before implementation. Use the detailed requirement and evaluation method to select controls.

See [technique T32](../implementation/techniques.md#t32). The approach is informative; document and evaluate an alternative if it achieves the scoped outcome.

## Evaluation probe — not yet run

1. Identify the task, roles, authorised scope, product/model/tool versions and expected evidence. Agree any service-specific timing and safety limits before testing.
2. Prepare controlled, synthetic or appropriately authorised test conditions; do not cause real irreversible effects merely to test a failure route.
3. Request stop during a partially committed task and compare the response, effects and handover record.
4. Observe: The observed behaviour meets the pre-agreed task-specific threshold across each tested relevant route and need; record any failure and missing coverage.
5. Capture actual events, accessible presentation and human observations separately. Record missing coverage and contrary evidence. Assign the criterion result using the evaluation method; do not infer effectiveness from this written probe.

## Failure example

The expected behaviour is absent, misleading or unavailable to an affected person.

## Worked application

- [EX01: A booking agent times out after commitment](../examples/ex01.md)
- [EX10: A designer directs changes to a shared design model](../examples/ex10.md)
- [EX11: A person delegates a booking with chosen identity support](../examples/ex11.md)

## Evidence and limits

Retain the requirement ID, exact evaluated scope, method, observed outcome, source/version context, reviewer and unresolved gaps. A generated expected result is not an observation. Machine checks, human inspection, specialist evaluation and participant research have different roles. Passing this probe alone does not establish conformance or reliability for all contexts.

## Supporting references

- [MCP-CANCEL: MCP cancellation, pinned 2025-06-18 edition](https://modelcontextprotocol.io/specification/2025-06-18/basic/utilities/cancellation) — Pinned protocol example; cancellation is not guaranteed rollback; not asserted as latest edition.
- [DFW-QA: Double-FW/QA_Accessibility_Testing / Testing_Approach.md](https://github.com/Double-FW/QA_Accessibility_Testing/blob/38602fc4ab48302649673d0524afc48d0a21a2a1/Testing_Approach.md) — Public practitioner guidance; preserve original draft/adoption status. Not independently validated or a substitute for applicable primary requirements.
- [EAA-ANNEX-I: Directive (EU) 2019/882, Annex I](https://eur-lex.europa.eu/eli/dir/2019/882/oj) — Primary text; applicability and relationship between sections require case-specific assessment.
