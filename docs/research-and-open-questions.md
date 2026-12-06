# Research agenda and open questions

LGIR+S is an editorial proposal. Its completeness, criterion reliability, tier assignments and practical value have not been independently validated. A polished document structure is not evidence that a framework works.

## Questions to investigate

1. Do reviewers interpret each criterion consistently for the same declared scope? Compare independent assessments and reasons, not just agreement on an overall score.
2. Does the extra agentic framing identify relevant issues beyond an organisation's existing accessibility, UX, security and AI-governance practice? Name the baseline accurately; a narrow checklist is not a complete accessibility practice.
3. Can users understand and use the proposed task/status/authority representations across relevant access needs and contexts?
4. Which forms of progress, explanation and uncertainty help decisions without excessive interruption or misplaced confidence?
5. When do controls produce effective intervention, and when does system speed, latency or complexity make oversight nominal?
6. Does total human burden improve for the intended task and people, including checking, correction and unsuccessful attempts?
7. Do the named priority categories help teams protect essential duties without deferring context-specific risks?
8. Which requirements need splitting to become reliably testable? Combined concepts such as appropriate effort or effective explanation need task-specific operational definitions.
9. How should evidence be maintained when supplier training lineage, transaction visibility or rollback capabilities are incomplete?
10. What changes are needed for voice-only services, embodied systems, safety-critical services or consequential background decisions? These need specialist domain methods, not an unmodified web test.
11. Can a person use chosen support to establish identity and delegate authority while retaining meaningful control and a comparable opportunity to achieve their goal? Investigate alternatives to default identity routes, the actual authority of supporters, privacy, timing, revocation across services, refusal and remedy. Record opportunity, observed outcome and personal accounts separately, including people who could not start or complete the journey. Use the fictional [identity and booking case](../examples/ex11.md) to develop a study with affected people.

### What evidence would make a confidence score useful?

For [LGIRS-3.7](../SPECIFICATION.md#lgirs-3-7), investigate what the score actually refers to, such as the correctness of an answer or the likelihood that a proposed action will succeed. Compare reported scores with independently checked outcomes across enough relevant cases to show where the score works and where the evidence is uncertain. For example, if the service reports about 80% confidence on a set of comparable answers, check whether about eight in ten are correct. Report the task, operating conditions, model and tool versions, sample size, missing outcomes and limits of the comparison. Examine relevant tasks and access routes separately where the evidence allows.

Agreement across cases does not verify the answer in front of someone. Keep the source and uncertainty available when a person has to decide whether to rely on that answer. This is an open research question rather than a new pass threshold.

## Proposed staged research

Start with expert review of scope, terminology and criterion clarity, including disability/accessibility, engineering, security, research and relevant governance expertise. Use the following fictional desk cases to find ambiguities and plan participant studies.

### First pilot scenarios

1. Use the [live workshop](../examples/ex09.md) to test whether people can contribute while a decision is open, whether others can challenge the use of their words and what happens when help arrives late.
2. Use the [shared design model](../examples/ex10.md) to test whether a designer can direct and independently verify a change, retain authorship and obtain correction when someone else’s work is affected.

Give two reviewers the same scenario setup, roles, constraints and simulated failure. Ask them to work independently with the [activity map](evaluation-and-claims.md#activities-and-roles) and [assessment record](../templates/assessment-record.md) before discussing the worked analysis. Compare the failures each identifies, the evidence each requests and where they interpret a principle differently. If assessing what the documentation changes add, agree the previous documentation or existing method used for comparison and keep the scenario and evidence consistent.

Then walk through the scenarios with people who direct the agent, receive its outputs or are affected by its actions. Agree access routes, pace, breaks, chosen support and the time available to act. Ask participants to explain each first-person expectation in their own words. Record misunderstandings across relevant access needs and languages. Before testing outcomes, agree what would count as a meaningful disadvantage for each role and record any disagreement. Include what participants could do, what happened and their own accounts as distinct findings.

Next, undertake a bounded prototype pilot with defined tasks, appropriate accessible recruitment and consent, predeclared outcomes and an ethical comparison. Keep applicable accessibility and safety requirements in every condition. Account for task differences, familiarity, learning/order effects and model variability.

Report adverse outcomes, exclusion, non-response and participant burden. Include people who could not enter or complete the main route where practicable. Do not generalise a small self-selected study to all disabled people or every model. Publish aggregate findings and method limitations without personal operational records.

Report whether the documentation helped reviewers recognise failures and ask for evidence separately from whether an implemented design improved people’s experiences. Desk exercises can inform the former. The latter needs evidence from the scoped design and people affected by it.

Then examine repeated use and changes over time: whether trust stays calibrated, people retain control, corrections feed back into the service and model/tool updates cause regressions. Material changes should lead to re-evaluation, not an assertion of evergreen robustness.

## Claims not yet supported

- LGIR+S is superior to POUR, WCAG or another comprehensive method.
- The 20 criteria are exhaustive, independently reproducible or a validated safety/conformance scheme.
- Priority categories establish a legal standard, external approval or an overall quality level.
- The examples demonstrate measured time savings, actual participant experience or production reliability.
- A schema, metadata field or guardrail pattern prevents every harmful action, hallucination or prompt injection.

These limits do not prevent a transparent local pilot. They define what evidence is needed before stronger claims.
