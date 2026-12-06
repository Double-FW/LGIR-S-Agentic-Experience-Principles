# Understanding LGIRS-3.7: Reasons and uncertainty

Informative · Editor’s Draft 0.2.0 · No product result established

[Specification](../SPECIFICATION.md#lgirs-3-7) · [Understanding index](README.md)

## Candidate criterion

When a recommendation or action could have significant consequences, explain what evidence the agent used, what limits it was working within and what influenced its choice. If the agent acted, explain what the service observed as a result.

Make clear what is uncertain and where evidence is missing. If the service gives a confidence score, it must only present that score as a reliable guide to how likely the answer is to be right if suitable testing supports that claim.

**Local priority:** Essential protections (provisional; not conformance).

## Intent and potential benefit

I can find out why the agent recommended something or acted as it did. I can tell what the evidence supports and what’s still uncertain.

This is a rationale to investigate, not a measured effectiveness claim. Confirm its relevance with the affected people and the actual service.

## Applicability

Apply across relevant people, roles, routes and the complete delegated task; record exclusions and uncertainties.

At receiving, approving and challenging, test whether the explanation and its uncertainty are understandable and actionable with each relevant access route.

Select relevant activities and people using the [activities and roles map](../docs/evaluation-and-claims.md#activities-and-roles).

## Implementation approach

Define applicable duties, action boundaries, responsibilities and evidence before implementation. Use the detailed requirement and evaluation method to select controls.

See [technique T35](../implementation/techniques.md#t35). The approach is informative; document and evaluate an alternative if it achieves the scoped outcome.

## Evaluation probe — not yet run

1. Identify the task, roles, authorised scope, product/model/tool versions and expected evidence. Agree any service-specific timing and safety limits before testing.
2. Prepare controlled, synthetic or appropriately authorised test conditions; do not cause real irreversible effects merely to test a failure route.
3. Compare the account of a consequential recommendation with its evidence and a deliberately uncertain outcome.
4. Observe: The observed behaviour meets the pre-agreed task-specific threshold across each tested relevant route and need; record any failure and missing coverage.
5. Capture actual events, accessible presentation and human observations separately. Record missing coverage and contrary evidence. Assign the criterion result using the evaluation method; do not infer effectiveness from this written probe.

## Failure example

The expected behaviour is absent, misleading or unavailable to an affected person.

## Worked application

- [EX03: A research assistant creates a fast but expensive-to-check report](../examples/ex03.md)
- [EX10: A designer directs changes to a shared design model](../examples/ex10.md)

## Evidence and limits

Retain the requirement ID, exact evaluated scope, method, observed outcome, source/version context, reviewer and unresolved gaps. A generated expected result is not an observation. Machine checks, human inspection, specialist evaluation and participant research have different roles. Passing this probe alone does not establish conformance or reliability for all contexts.

## Supporting references

- [DFW-QA: Double-FW/QA_Accessibility_Testing / Testing_Approach.md](https://github.com/Double-FW/QA_Accessibility_Testing/blob/38602fc4ab48302649673d0524afc48d0a21a2a1/Testing_Approach.md) — Public practitioner guidance; preserve original draft/adoption status. Not independently validated or a substitute for applicable primary requirements.
- [NIST-RMF: NIST AI Risk Management Framework resource](https://airc.nist.gov/airmf-resources/airmf/) — Voluntary risk-management reference; this repository is not a NIST certification or complete crosswalk.
- [EAA-ANNEX-I: Directive (EU) 2019/882, Annex I](https://eur-lex.europa.eu/eli/dir/2019/882/oj) — Primary text; applicability and relationship between sections require case-specific assessment.
