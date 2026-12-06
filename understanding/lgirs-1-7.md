# Understanding LGIRS-1.7: Scope and memory

Informative · Editor’s Draft 0.2.0 · No product result established

[Specification](../SPECIFICATION.md#lgirs-1-7) · [Understanding index](README.md)

## Candidate criterion

Before someone hands work over to the agent, explain what it can do, what information it can use, how long it can act and what it can remember or reuse from other tasks or services. Explain again if any of those limits change in a way that matters.

Explain how long saved information is kept and when it expires. Let people see, correct and delete saved information where those controls apply. Prevent the agent from recalling information it does not have permission to use.

**Local priority:** Essential protections (provisional; not conformance).

## Intent and potential benefit

I know what the agent can use and do, how long it can keep working, and what it can remember or bring into another task. I can see, correct or delete the information it has saved about me where those controls apply.

This is a rationale to investigate, not a measured effectiveness claim. Confirm its relevance with the affected people and the actual service.

## Applicability

Apply across relevant people, roles, routes and the complete delegated task; record exclusions and uncertainties.

At asking, delegating and handing over, check that people can understand scope and memory, inspect or correct what is retained, and keep their access preferences private.

Select relevant activities and people using the [activities and roles map](../docs/evaluation-and-claims.md#activities-and-roles).

## Implementation approach

Define applicable duties, action boundaries, responsibilities and evidence before implementation. Use the detailed requirement and evaluation method to select controls.

See [technique T27](../implementation/techniques.md#t27). The approach is informative; document and evaluate an alternative if it achieves the scoped outcome.

## Evaluation probe — not yet run

1. Identify the task, roles, authorised scope, product/model/tool versions and expected evidence. Agree any service-specific timing and safety limits before testing.
2. Prepare controlled, synthetic or appropriately authorised test conditions; do not cause real irreversible effects merely to test a failure route.
3. Inspect, correct and delete a stored preference; check expiry and cross-context recall.
4. Observe: The observed behaviour meets the pre-agreed task-specific threshold across each tested relevant route and need; record any failure and missing coverage.
5. Capture actual events, accessible presentation and human observations separately. Record missing coverage and contrary evidence. Assign the criterion result using the evaluation method; do not infer effectiveness from this written probe.

## Failure example

The expected behaviour is absent, misleading or unavailable to an affected person.

## Worked application

- [EX02: A procurement agent reads a hostile supplier document](../examples/ex02.md)
- [EX11: A person delegates a booking with chosen identity support](../examples/ex11.md)

## Evidence and limits

Retain the requirement ID, exact evaluated scope, method, observed outcome, source/version context, reviewer and unresolved gaps. A generated expected result is not an observation. Machine checks, human inspection, specialist evaluation and participant research have different roles. Passing this probe alone does not establish conformance or reliability for all contexts.

## Supporting references

- [DFW-SYN: Double-FW/Synchronistic-Design-Formal-Operating-Model / README.md](https://github.com/Double-FW/Synchronistic-Design-Formal-Operating-Model/blob/8d3caf35eedc71c423f32c77947e3eb862066f61/README.md) — Public practitioner guidance; preserve original draft/adoption status. Not independently validated or a substitute for applicable primary requirements.
- [MCP-TOOLS: MCP tools, pinned 2025-06-18 edition](https://modelcontextprotocol.io/specification/2025-06-18/server/tools) — Tool description/invocation reference; not a guarantee of safe behaviour or a universal UI.
- [EAA-ANNEX-I: Directive (EU) 2019/882, Annex I](https://eur-lex.europa.eu/eli/dir/2019/882/oj) — Primary text; applicability and relationship between sections require case-specific assessment.
