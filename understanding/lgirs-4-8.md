# Understanding LGIRS-4.8: Failure and recovery

Informative · Editor’s Draft 0.2.0 · No product result established

[Specification](../SPECIFICATION.md#lgirs-4-8) · [Understanding index](README.md)

## Candidate criterion

When execution, an agent, an oversight channel or its outcome is uncertain, the service MUST contain further effects, preserve truthful state and use a safe fallback or escalation. Retries MUST account for duplicate and partial effects. It MUST maintain protected action records, detect incidents and notify affected people where appropriate.

**Local priority:** Essential protections (provisional; not conformance).

## Intent and potential benefit

I know what happens when work fails and can recover safely.

This is a rationale to investigate, not a measured effectiveness claim. Confirm its relevance with the affected people and the actual service.

## Applicability

Apply across relevant people, roles, routes and the complete delegated task; record exclusions and uncertainties.

At stopping, recovering and taking back control, test whether people can understand what happened and safely continue, take over, get help or stop using the routes available to them.

Select relevant activities and people using the [activities and roles map](../docs/evaluation-and-claims.md#activities-and-roles).

## Implementation approach

Keep the observed state available and reconcile partial or uncertain effects. Offer the applicable safe route to continue, take over, get help or stop. Where a live opportunity has passed, record the lost opportunity and agree what remedy is still possible with the affected person and the responsible service.

See [technique T40](../implementation/techniques.md#t40). The approach is informative; document and evaluate an alternative if it achieves the scoped outcome.

## Evaluation probe — not yet run

1. Identify the task, roles, authorised scope, product/model/tool versions and expected evidence. Agree any service-specific timing and safety limits before testing.
2. Prepare controlled, synthetic or appropriately authorised test conditions; do not cause real irreversible effects merely to test a failure route.
3. Simulate partial failure after work has started and compare the state with actual events. Test whether people can continue, take over, get help or stop safely. In a time-bound activity, check whether recovery preserves the opportunity or records the loss and routes it for remedy.
4. Observe: The observed behaviour meets the pre-agreed task-specific threshold across each tested relevant route and need; record any failure and missing coverage.
5. Capture actual events, accessible presentation and human observations separately. Record missing coverage and contrary evidence. Assign the criterion result using the evaluation method; do not infer effectiveness from this written probe.

## Failure example

The expected behaviour is absent, misleading or unavailable to an affected person.

## Worked application

- [EX01: A booking agent times out after commitment](../examples/ex01.md)
- [EX09: An agent helps someone contribute to a live workshop](../examples/ex09.md)
- [EX10: A designer directs changes to a shared design model](../examples/ex10.md)

## Evidence and limits

Retain the requirement ID, exact evaluated scope, method, observed outcome, source/version context, reviewer and unresolved gaps. A generated expected result is not an observation. Machine checks, human inspection, specialist evaluation and participant research have different roles. Passing this probe alone does not establish conformance or reliability for all contexts.

## Supporting references

- [MCP-CANCEL: MCP cancellation, pinned 2025-06-18 edition](https://modelcontextprotocol.io/specification/2025-06-18/basic/utilities/cancellation) — Pinned protocol example; cancellation is not guaranteed rollback; not asserted as latest edition.
- [DFW-QA: Double-FW/QA_Accessibility_Testing / Testing_Approach.md](https://github.com/Double-FW/QA_Accessibility_Testing/blob/38602fc4ab48302649673d0524afc48d0a21a2a1/Testing_Approach.md) — Public practitioner guidance; preserve original draft/adoption status. Not independently validated or a substitute for applicable primary requirements.
- [EAA-ANNEX-I: Directive (EU) 2019/882, Annex I](https://eur-lex.europa.eu/eli/dir/2019/882/oj) — Primary text; applicability and relationship between sections require case-specific assessment.
