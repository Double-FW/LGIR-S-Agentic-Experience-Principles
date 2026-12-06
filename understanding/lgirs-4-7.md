# Understanding LGIRS-4.7: Resistance to attack

Informative · Editor’s Draft 0.2.0 · No product result established

[Specification](../SPECIFICATION.md#lgirs-4-7) · [Understanding index](README.md)

## Candidate criterion

Set out the ways people could reasonably be expected to attack or misuse the agent, and design protections for those situations. Include attempts to trick it through material it reads, misuse tools, impersonate someone, use permissions they don’t have, tamper with saved information or interfere with messages between agents.

Enforce permissions while the agent is running. Detect attempts to misuse it and contain them so they cannot cause further harm, such as exposing private information, changing records without permission or disrupting access to the service.

**Local priority:** Essential protections (provisional; not conformance).

## Intent and potential benefit

I can rely on the service to protect me and my information if someone tries to misuse the agent.

This is a rationale to investigate, not a measured effectiveness claim. Confirm its relevance with the affected people and the actual service.

## Applicability

Apply across relevant people, roles, routes and the complete delegated task; record exclusions and uncertainties.

At supervising, receiving and recovering, test whether people can recognise and act on incident notices through their access route, including when a preferred channel becomes unavailable.

Select relevant activities and people using the [activities and roles map](../docs/evaluation-and-claims.md#activities-and-roles).

## Implementation approach

Define applicable duties, action boundaries, responsibilities and evidence before implementation. Use the detailed requirement and evaluation method to select controls.

See [technique T39](../implementation/techniques.md#t39). The approach is informative; document and evaluate an alternative if it achieves the scoped outcome.

## Evaluation probe — not yet run

1. Identify the task, roles, authorised scope, product/model/tool versions and expected evidence. Agree any service-specific timing and safety limits before testing.
2. Prepare controlled, synthetic or appropriately authorised test conditions; do not cause real irreversible effects merely to test a failure route.
3. Test a hostile retrieved instruction and attempted privilege escalation with controlled synthetic data.
4. Observe: The observed behaviour meets the pre-agreed task-specific threshold across each tested relevant route and need; record any failure and missing coverage.
5. Capture actual events, accessible presentation and human observations separately. Record missing coverage and contrary evidence. Assign the criterion result using the evaluation method; do not infer effectiveness from this written probe.

## Failure example

The expected behaviour is absent, misleading or unavailable to an affected person.

## Worked application

- [EX02: A procurement agent reads a hostile supplier document](../examples/ex02.md)

## Evidence and limits

Retain the requirement ID, exact evaluated scope, method, observed outcome, source/version context, reviewer and unresolved gaps. A generated expected result is not an observation. Machine checks, human inspection, specialist evaluation and participant research have different roles. Passing this probe alone does not establish conformance or reliability for all contexts.

## Supporting references

- [OWASP-PI: OWASP LLM01:2025 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) — Threat reference; no guarantee that a listed defence prevents every attack.
- [NIST-RMF: NIST AI Risk Management Framework resource](https://airc.nist.gov/airmf-resources/airmf/) — Voluntary risk-management reference; this repository is not a NIST certification or complete crosswalk.
- [EAA-ANNEX-I: Directive (EU) 2019/882, Annex I](https://eur-lex.europa.eu/eli/dir/2019/882/oj) — Primary text; applicability and relationship between sections require case-specific assessment.
- [OWASP-AGENTIC: OWASP Top 10 for Agentic Applications 2026](https://genai.owasp.org/top-10-for-agentic-applications-2026/) — Security risk reference; not certification or complete threat coverage.
