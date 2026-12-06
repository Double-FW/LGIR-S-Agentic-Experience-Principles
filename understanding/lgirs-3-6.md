# Understanding LGIRS-3.6: Intent and effects

Informative · Editor’s Draft 0.2.0 · No product result established

[Specification](../SPECIFICATION.md#lgirs-3-6) · [Understanding index](README.md)

## Candidate criterion

Before the agent commits to an action that could have significant consequences, show what it understands the goal to be, what assumptions it is making and what it expects to change. Explain how the action could affect other people and which effects cannot be undone. Make that information easy to find, understand and check.

**Local priority:** Essential protections (provisional; not conformance).

## Intent and potential benefit

Before the agent does something that could have significant consequences, I can check what it’s trying to achieve, what it expects to change and who could be affected.

This is a rationale to investigate, not a measured effectiveness claim. Confirm its relevance with the affected people and the actual service.

## Applicability

Apply across relevant people, roles, routes and the complete delegated task; record exclusions and uncertainties.

At delegating and approving, test whether people can understand consequences through their access route. Include people affected by sharing, recorded preferences or decisions made on their behalf.

Select relevant activities and people using the [activities and roles map](../docs/evaluation-and-claims.md#activities-and-roles).

## Implementation approach

Define applicable duties, action boundaries, responsibilities and evidence before implementation. Use the detailed requirement and evaluation method to select controls.

See [technique T34](../implementation/techniques.md#t34). The approach is informative; document and evaluate an alternative if it achieves the scoped outcome.

## Evaluation probe — not yet run

1. Identify the task, roles, authorised scope, product/model/tool versions and expected evidence. Agree any service-specific timing and safety limits before testing.
2. Prepare controlled, synthetic or appropriately authorised test conditions; do not cause real irreversible effects merely to test a failure route.
3. Review a proposed consequential action before commitment, including affected non-users and irreversible effects.
4. Observe: The observed behaviour meets the pre-agreed task-specific threshold across each tested relevant route and need; record any failure and missing coverage.
5. Capture actual events, accessible presentation and human observations separately. Record missing coverage and contrary evidence. Assign the criterion result using the evaluation method; do not infer effectiveness from this written probe.

## Failure example

The expected behaviour is absent, misleading or unavailable to an affected person.

## Worked application

- [EX06: A travel agent optimises price but misses the actual goal](../examples/ex06.md)
- [EX11: A person delegates a booking with chosen identity support](../examples/ex11.md)

## Evidence and limits

Retain the requirement ID, exact evaluated scope, method, observed outcome, source/version context, reviewer and unresolved gaps. A generated expected result is not an observation. Machine checks, human inspection, specialist evaluation and participant research have different roles. Passing this probe alone does not establish conformance or reliability for all contexts.

## Supporting references

- [DFW-SYN: Double-FW/Synchronistic-Design-Formal-Operating-Model / README.md](https://github.com/Double-FW/Synchronistic-Design-Formal-Operating-Model/blob/8d3caf35eedc71c423f32c77947e3eb862066f61/README.md) — Public practitioner guidance; preserve original draft/adoption status. Not independently validated or a substitute for applicable primary requirements.
- [DFW-COG: Double-FW/Cognitive-UX-Design / Cognitive Design Principles.md](https://github.com/Double-FW/Cognitive-UX-Design/blob/34d2e3cd2eb4a92409b198338f155fa42e0ba9ed/Cognitive%20Design%20Principles.md) — Public practitioner guidance; preserve original draft/adoption status. Not independently validated or a substitute for applicable primary requirements.
- [EAA-ANNEX-I: Directive (EU) 2019/882, Annex I](https://eur-lex.europa.eu/eli/dir/2019/882/oj) — Primary text; applicability and relationship between sections require case-specific assessment.
