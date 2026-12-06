# Understanding LGIRS-1.8: Current state

Informative · Editor’s Draft 0.2.0 · No product result established

[Specification](../SPECIFICATION.md#lgirs-1-8) · [Understanding index](README.md)

## Candidate criterion

Show people, in a way they can access, what the agent is doing, what has changed, which decisions are still open and what the service cannot yet confirm. When someone needs to act within a limited time, tell them what they can do and give them enough time to understand the update and respond.

If someone asks the agent to stop, acknowledge the request and confirm separately when the work has actually stopped. Make clear when progress is an estimate and when the service has verified that the work is complete.

**Local priority:** Essential protections (provisional; not conformance).

## Intent and potential benefit

I can tell what the agent is doing, what has happened, what’s still uncertain and whether I need to do anything. If I need to act, I find out in time.

This is a rationale to investigate, not a measured effectiveness claim. Confirm its relevance with the affected people and the actual service.

## Applicability

Apply across relevant people, roles, routes and the complete delegated task; record exclusions and uncertainties.

At supervising, taking part, stopping and taking back control, test when each relevant person can perceive, understand and act on a consequential update, using their usual access route and support.

Select relevant activities and people using the [activities and roles map](../docs/evaluation-and-claims.md#activities-and-roles).

## Implementation approach

Agree when the opportunity to act closes and how much time people need to perceive, understand and respond through their access routes. Use accessible, actionable notices for consequential events and retain their context in the task state. Let people review routine progress without demanding constant supervision.

See [technique T28](../implementation/techniques.md#t28). The approach is informative; document and evaluate an alternative if it achieves the scoped outcome.

## Evaluation probe — not yet run

1. Identify the task, roles, authorised scope, product/model/tool versions and expected evidence. Agree any service-specific timing and safety limits before testing.
2. Prepare controlled, synthetic or appropriately authorised test conditions; do not cause real irreversible effects merely to test a failure route.
3. Interrupt a queued task or introduce a time-limited decision. Record when the event occurs and when the opportunity closes. Compare the accessible state with actual events and observe whether each person can find, understand and act on the update before the opportunity closes.
4. Observe: The status accurately shows the event, uncertainty and available action. People using each evaluated route can understand and act within the agreed decision window.
5. Capture actual events, accessible presentation and human observations separately. Record missing coverage and contrary evidence. Assign the criterion result using the evaluation method; do not infer effectiveness from this written probe.

## Failure example

A participant receives an accurate decision notice through their access route after the group closes the decision. They can read the notice and have lost the chance to act on it.

## Worked application

- [EX01: A booking agent times out after commitment](../examples/ex01.md)
- [EX09: An agent helps someone contribute to a live workshop](../examples/ex09.md)
- [EX10: A designer directs changes to a shared design model](../examples/ex10.md)
- [EX11: A person delegates a booking with chosen identity support](../examples/ex11.md)

## Evidence and limits

Retain the requirement ID, exact evaluated scope, method, observed outcome, source/version context, reviewer and unresolved gaps. A generated expected result is not an observation. Machine checks, human inspection, specialist evaluation and participant research have different roles. Passing this probe alone does not establish conformance or reliability for all contexts.

## Supporting references

- [MCP-CANCEL: MCP cancellation, pinned 2025-06-18 edition](https://modelcontextprotocol.io/specification/2025-06-18/basic/utilities/cancellation) — Pinned protocol example; cancellation is not guaranteed rollback; not asserted as latest edition.
- [EAA-ANNEX-I: Directive (EU) 2019/882, Annex I](https://eur-lex.europa.eu/eli/dir/2019/882/oj) — Primary text; applicability and relationship between sections require case-specific assessment.
