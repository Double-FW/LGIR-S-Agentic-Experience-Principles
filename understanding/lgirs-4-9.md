# Understanding LGIRS-4.9: Change and oversight continuity

Informative · Editor’s Draft 0.2.0 · No product result established

[Specification](../SPECIFICATION.md#lgirs-4-9) · [Understanding index](README.md)

## Candidate criterion

Before releasing a change that could affect how the agent works, check that it still behaves as expected, that people can still use and oversee it, and that they can recover if something goes wrong. Do this when changing the model, its instructions, the tools or services it uses, or how people oversee its work.

For each version, keep a record of what the agent can do, what it is meant to do and how the service shows what is happening. Keep a person accountable and make sure there is a working way to restore the previous version or continue another way.

Review the effects over time. Check whether the change affects who does the work or whether people lose skills they still need.

**Local priority:** Essential protections (provisional; not conformance).

## Intent and potential benefit

I can still use and oversee the agent when the service changes or my circumstances change. If an update makes a route unusable, I have a way to carry on.

This is a rationale to investigate, not a measured effectiveness claim. Confirm its relevance with the affected people and the actual service.

## Applicability

Apply across relevant people, roles, routes and the complete delegated task; record exclusions and uncertainties.

At taking part, handing over and taking back control after a change, test whether access, preferences and oversight remain effective for relevant needs and their combinations.

Select relevant activities and people using the [activities and roles map](../docs/evaluation-and-claims.md#activities-and-roles).

## Implementation approach

Define applicable duties, action boundaries, responsibilities and evidence before implementation. Use the detailed requirement and evaluation method to select controls.

See [technique T41](../implementation/techniques.md#t41). The approach is informative; document and evaluate an alternative if it achieves the scoped outcome.

## Evaluation probe — not yet run

1. Identify the task, roles, authorised scope, product/model/tool versions and expected evidence. Agree any service-specific timing and safety limits before testing.
2. Prepare controlled, synthetic or appropriately authorised test conditions; do not cause real irreversible effects merely to test a failure route.
3. Change a tool contract and oversight arrangement; check regression, versioned limitations and the named owner.
4. Observe: The observed behaviour meets the pre-agreed task-specific threshold across each tested relevant route and need; record any failure and missing coverage.
5. Capture actual events, accessible presentation and human observations separately. Record missing coverage and contrary evidence. Assign the criterion result using the evaluation method; do not infer effectiveness from this written probe.

## Failure example

The expected behaviour is absent, misleading or unavailable to an affected person.

## Worked application

- [EX08: A provider change preserves syntax but changes behaviour](../examples/ex08.md)

## Evidence and limits

Retain the requirement ID, exact evaluated scope, method, observed outcome, source/version context, reviewer and unresolved gaps. A generated expected result is not an observation. Machine checks, human inspection, specialist evaluation and participant research have different roles. Passing this probe alone does not establish conformance or reliability for all contexts.

## Supporting references

- [DFW-QA: Double-FW/QA_Accessibility_Testing / Testing_Approach.md](https://github.com/Double-FW/QA_Accessibility_Testing/blob/38602fc4ab48302649673d0524afc48d0a21a2a1/Testing_Approach.md) — Public practitioner guidance; preserve original draft/adoption status. Not independently validated or a substitute for applicable primary requirements.
- [NIST-RMF: NIST AI Risk Management Framework resource](https://airc.nist.gov/airmf-resources/airmf/) — Voluntary risk-management reference; this repository is not a NIST certification or complete crosswalk.
- [EAA-ANNEX-I: Directive (EU) 2019/882, Annex I](https://eur-lex.europa.eu/eli/dir/2019/882/oj) — Primary text; applicability and relationship between sections require case-specific assessment.
