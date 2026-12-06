# Understanding LGIRS-2.7: Approval with real time to decide

Informative · Editor’s Draft 0.2.0 · No product result established

[Specification](../SPECIFICATION.md#lgirs-2-7) · [Understanding index](README.md)

## Candidate criterion

Before carrying out an action with significant consequences that needs approval, show the person what the agent plans to do in a format they can use. Wait for a clear decision from someone with permission to approve it.

Make sure that person has enough time, the right information and the knowledge and skills to make the decision. Keep the number of requests they have to review manageable.

Test whether people can spot problems before approving an action. Deliberately put mistakes in test previews, such as a message addressed to the wrong person, and check whether reviewers catch them.

**Local priority:** Essential protections (provisional; not conformance).

## Intent and potential benefit

Before the agent does something important that needs my approval, I can see what it plans to do and can take the time I need to decide whether to let it go ahead.

This is a rationale to investigate, not a measured effectiveness claim. Confirm its relevance with the affected people and the actual service.

## Applicability

Apply across relevant people, roles, routes and the complete delegated task; record exclusions and uncertainties.

At approving, test whether all authorised decision-makers have enough time and an accessible preview and response route, including when needs change or overlap.

Select relevant activities and people using the [activities and roles map](../docs/evaluation-and-claims.md#activities-and-roles).

## Implementation approach

Define applicable duties, action boundaries, responsibilities and evidence before implementation. Use the detailed requirement and evaluation method to select controls.

See [technique T31](../implementation/techniques.md#t31). The approach is informative; document and evaluate an alternative if it achieves the scoped outcome.

## Evaluation probe — not yet run

1. Identify the task, roles, authorised scope, product/model/tool versions and expected evidence. Agree any service-specific timing and safety limits before testing.
2. Prepare controlled, synthetic or appropriately authorised test conditions; do not cause real irreversible effects merely to test a failure route.
3. Seed a material error into a representative approval queue and observe whether the authorised reviewer detects it in time.
4. Observe: The observed behaviour meets the pre-agreed task-specific threshold across each tested relevant route and need; record any failure and missing coverage.
5. Capture actual events, accessible presentation and human observations separately. Record missing coverage and contrary evidence. Assign the criterion result using the evaluation method; do not infer effectiveness from this written probe.

## Failure example

The expected behaviour is absent, misleading or unavailable to an affected person.

## Worked application

- [EX05: An email agent reaches an irreversible send boundary](../examples/ex05.md)
- [EX11: A person delegates a booking with chosen identity support](../examples/ex11.md)

## Evidence and limits

Retain the requirement ID, exact evaluated scope, method, observed outcome, source/version context, reviewer and unresolved gaps. A generated expected result is not an observation. Machine checks, human inspection, specialist evaluation and participant research have different roles. Passing this probe alone does not establish conformance or reliability for all contexts.

## Supporting references

- [DFW-SYN: Double-FW/Synchronistic-Design-Formal-Operating-Model / README.md](https://github.com/Double-FW/Synchronistic-Design-Formal-Operating-Model/blob/8d3caf35eedc71c423f32c77947e3eb862066f61/README.md) — Public practitioner guidance; preserve original draft/adoption status. Not independently validated or a substitute for applicable primary requirements.
- [DFW-QA: Double-FW/QA_Accessibility_Testing / Testing_Approach.md](https://github.com/Double-FW/QA_Accessibility_Testing/blob/38602fc4ab48302649673d0524afc48d0a21a2a1/Testing_Approach.md) — Public practitioner guidance; preserve original draft/adoption status. Not independently validated or a substitute for applicable primary requirements.
- [EAA-ANNEX-I: Directive (EU) 2019/882, Annex I](https://eur-lex.europa.eu/eli/dir/2019/882/oj) — Primary text; applicability and relationship between sections require case-specific assessment.
- [EU-AI-14: EU AI Act Article 14](https://eur-lex.europa.eu/eli/reg/2024/1689/oj) — Human oversight requirements for high-risk systems within the regulation’s scope.
