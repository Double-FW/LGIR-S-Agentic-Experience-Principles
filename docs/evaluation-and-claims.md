# Evaluation, evidence and claims

Informative assessment method · No validated LGIR+S conformance scheme is defined

## Establish the assessment boundary

Record the purpose and decision; service/journey; affected people and roles; channels and supported access modes; model/prompt/retrieval/tool versions; operating environment; actual authorisation; data classes; relevant external requirements; and period. State exclusions and their consequences. A result for one assistant is not an organisation-wide maturity result.

Select relevant candidate criteria with reasons. Give each a documented evaluation route. Use automation for reliable observable properties, manual/AT inspection for interaction, appropriate specialists for security/data/sector questions, and participation for actual experience. A source prompt, expected result or synthetic fixture is not an executed test.

For a journey involving EU AI Act governance, the [EU AI Act governance runbook](https://github.com/Double-FW/EU-AI-Act-accessibility-disability-rights-and-delivery/blob/main/docs/governance-runbook.md) maps its workflows to relevant LGIR+S criteria. Use it to plan shared questions and evidence. Record the actual legal scope and role through the source and applicability workflows, and keep those decisions separate from candidate criteria and product or participant findings.

## Use distinct result states

| State | Meaning |
| --- | --- |
| Not evaluated | The needed evaluation has not been performed |
| Met in evaluated scope | Evidence supports the selected criterion within its declared scope and limits |
| Not met | Evidence shows an unmet criterion in the evaluated scope |
| Inconclusive | Evaluation occurred but evidence is insufficient or conflicting |
| Not applicable | A reasoned applicability decision is recorded, with its scope and reviewer |

All 20 criterion records in this repository initially have product_evaluation_status: not_evaluated. They describe the proposal, not a product assessment. Store actual sensitive evidence in controlled organisational systems, with appropriate references in a public report.

## Evaluate the complete task and its boundaries

Begin with what people want to do, take part in or enjoy, what quality means for that experience, and what the agent could make possible. Examine start, delegation, ordinary work, material decisions, external effects, handovers, completion and remedy. Include interrupted and partial paths. Relevant stress cases include stale or conflicting evidence, hostile retrieval, permission revocation, unfamiliar benign inputs, timeout after commit, late replies, duplicates, concurrent edits, model change and unavailable oversight.

### Activities and roles

Map people who **direct** the agent, **receive** its outputs and are **affected** by its actions. A person can occupy several roles or change roles as the journey progresses. For each relevant activity and role, note what the person needs to know or do, who has authority, when the opportunity closes and what would show a failure. Apply the [Annex I functional needs](annex-i-scope.md) to the relevant activities, including overlapping or changing needs and chosen support. Use the [assessment record](../templates/assessment-record.md) to capture the evidence. Record why an activity or role is outside the scope when it matters to the assessment.

| Activity | What to check | Failure to look for |
| --- | --- | --- |
| Asking | People can express, inspect and revise the goal in their own way. | A polished answer addresses the wrong goal. |
| Delegating | The authorised person understands what is handed over, how long for and what the agent may remember or do. | Authority quietly expands during the task. |
| Taking part | People can follow, respond and influence the activity while their contribution still matters. | Access arrives after the decision or shared moment. |
| Supervising | People can find out when to act with enough time to do so and without watching continuously. | Monitoring the agent becomes the main work. |
| Approving | People can inspect the actual commitment and its consequences before deciding. | A single approval covers effects they had no opportunity to consider. |
| Stopping | People can use an accessible intervention route and learn what will still happen. | Linked actions continue after the person believes they have stopped. |
| Handing over | The receiving party gets the goal, effective limits, known state and necessary context. | A handover loses progress, expands disclosure or requires repeated explanation. |
| Taking back control | People can understand the state and resume, seek help or stop safely. | The person inherits unresolved actions without enough information to act. |
| Receiving | People can recognise material agent involvement, use the output and respond in their own way. | A generated summary passes as a person's own account. |
| Recovering | People can reach someone able to help and learn what can still be repaired. | People have to chase several services or lose the moment even after recovery. |
| Challenging | Affected people can raise an objection through an accessible route and get review or remedy. | The only route is inside an agent session they cannot access. |

For each probe, record setup, actual inputs, expected observations, actual events, human observations, environment and limitations. Predefine relevant response tolerances and safe test conditions. Use a sandbox or simulation for consequential failures; do not cause real harm to demonstrate an incident. If a simulated path has not been checked in the real integration, say so.

Repeat trials where generation varies and retain distributions and negative cases. A single successful response is not a reliability estimate. Do not invent a universal sample size or confidence threshold. Set the study and statistical method for the decision, including uncertainty and coverage.

## Preserve different evidence roles

Keep interface access, source integrity, tool/action correctness, authority, fair treatment and human experience visible as separate findings. Record access barriers, unmet intent and losses of dignity even when an action completes successfully. Record serious harm, coercion, privacy breaches and unauthorised effects regardless of satisfaction. Seek evidence from people affected by the agent’s actions and check whether they could understand and challenge what happened.

Do not produce an overall percentage accessible, an LGIR certificate or a maturity score from the provisional tiers. An adopting organisation can define a transparent pilot profile, but must name it as its local decision and disclose deviations. Unmet actual legal or contractual duties require their own response; this draft cannot waive them.

## Report and improve

Use the [assessment record](../templates/assessment-record.md). Report scope, methods, evidence dates, results, serious failures, untested areas, uncertainty, owners and review triggers. Distinguish a proposed mitigation from an implemented and retested correction. Record the actual person authorised to release or accept residual consequences; a generated approval line has no such authority.

An accurate statement might be: “We evaluated criteria LGIRS-1.8 and LGIRS-4.8 in the defined booking sandbox on the stated versions. The tested late-response cases reconciled without duplicate booking; live provider recovery and additional AT combinations remain untested.” It should not become “LGIR+S compliant and safe across all models.”

Local repository checks are described in [validation](../VALIDATION.md). They do not perform this product assessment or independently validate the framework.

## Comparable experience and release decisions

Before testing agree a task, accessible routes, relevant needs and intersections, independent minimum standards, a representative best-served reference, thresholds, serious-shortfall rule and decision owner. An outlier is not automatically the best-served reference; a poor best-served experience does not make a poor alternative acceptable. Differences need not mean identical interactions or timing.

For every tested need, role and route, record the **opportunity** the person had, the **actual outcome** and **their account of the experience** as distinct findings. For example, check whether the person could contribute while a decision was open, whether the contribution reached the group in time to inform the decision, and whether the person felt able to participate on their own terms. A deadline, an event record and a participant account answer different questions.

Compare quality, total effort, control, justified confidence, dignity, privacy and choice across routes. Ask what became newly possible and whether it brought extra effort, disclosure or dependency. Where relevant, include enjoyment, creative expression and the qualities people came for. Retain evidence from people who could not start or complete the experience. Record missing accounts, coverage and uncertainty alongside the results.

### Identity, delegation and chosen support

When a journey depends on identity or verification of an agent's authority, compare the actual default and available alternative routes. Agree the substantive outcome and verification conditions for the specific service. Record who can enter, what information each party receives, available support, timing, cost, privacy, decisions and the result. Investigate whether someone can understand and challenge a refusal without the original route. A route that is advertised but unavailable to the person is a coverage gap or shortfall in the evaluated scope.

Include people who choose support. Ask whether they could express their wishes and grant, inspect, change or withdraw authority in their preferred way. Check the authority each participant actually holds, whether changes reached the receiving service, and what happened to in-flight actions. Test withdrawal, refusals and failures with synthetic accounts and appropriately controlled conditions. Do not assume that different identity methods provide the same assurance; ask the responsible provider for evidence and record unknowns. [EX11](../examples/ex11.md) provides a fictional investigation.

A serious shortfall for any tested group is **Not met** whatever the aggregate. Evaluation of a poor result does not satisfy the criterion. Record a named owner's decision to remedy, restrict or not release; retest after changes. Untested needs remain Not evaluated, and insufficient or conflicting evidence remains Inconclusive. Do not infer equality from a small or unrepresentative sample. Include monitoring of skill, roles, repeated use and environmental cost over an appropriate period.
