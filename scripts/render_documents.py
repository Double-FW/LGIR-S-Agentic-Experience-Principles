"""Render the specification, Understanding pages and examples from canonical data."""
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]

def write(path,text):
    p=ROOT/path;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(text.rstrip()+'\n')

def render():
    framework=json.loads((ROOT/'data/framework.json').read_text())
    criteria=json.loads((ROOT/'data/criteria.json').read_text())['criteria']
    sources={s['id']:s for s in json.loads((ROOT/'data/sources.json').read_text())}
    examples=json.loads((ROOT/'data/examples.json').read_text())
    paths={c['id']:f"understanding/{c['id'].lower().replace('.','-')}.md" for c in criteria}
    spec=['# LGIR+S Agentic Experience Principles','','Double-FW Editor’s Draft '+framework['version']+' · '+framework['date'],'','## Purpose','',framework['purpose'],'','## Status and scope','','This is a candidate framework for review and bounded pilots, not a validated conformance scheme. Read [Status](STATUS.md), [the rationale](docs/web-wcag-vs-agentic-ai.md), [Annex I scope](docs/annex-i-scope.md) and the [evaluation method](docs/evaluation-and-claims.md).','','## Using the criteria','','Each criterion records a human outcome, service duties, relevant Annex I needs, a pass threshold and evidence. Separate duties must each be tested. Essential protections are not deferrable; context-specific additional measures may be needed. Applicability is scoped and justified, never assumed from a priority label. All probes and examples are Not evaluated.','','Use the [activities and roles map](docs/evaluation-and-claims.md#activities-and-roles) to select the relevant activities and people for each Annex I probe. All twenty current candidates are proposed as essential protections when applicable. Assess any further safeguards against the scope and risks.','','## The five principles','']
    index=['# Understanding LGIR+S','','Informative catalogue of the twenty candidate criteria. No product evaluation is recorded. Read [the specification](../SPECIFICATION.md), [status](../STATUS.md) and [evaluation and claims](../docs/evaluation-and-claims.md) first. The human outcomes and scoped pass thresholds below are derived from the canonical candidate records, not observations. All twenty are proposed essential protections when applicable; local priority is provisional, not a conformance tier. Confirm the actual task, roles, scope and relevant functional needs, test every separate applicable duty, and record evidence, contrary findings, missing coverage and limitations. The complete criterion and its Understanding page own the detail.','','## Contents','']
    index.extend(f"- [{p['name']}](#{p['name'].lower()})" for p in framework['principles'])
    index.append('')
    def cell(value):
        return value.replace('|',r'\|').replace('\n',' ')
    for p in framework['principles']:
        spec.extend([f"## {p['number']}. {p['name']}",'', '**'+p['headline']+'**', '',p['definition'],''])
        if 'experience_note' in p:
            spec.extend([p['experience_note'], ''])
        index.extend([f"## {p['name']}",'', '| Criterion and topic | Intended human outcome | Proposed scoped pass threshold | Evidence guidance |','| --- | --- | --- | --- |'])
        for c in [x for x in criteria if x['principle']==p['name']]:
            slug=c['id'].lower().replace('.','-')
            spec.extend([f'<a id="{slug}"></a>',f"### {c['number']} {c['title']}",'',f"**Reference:** {c['id']} · **Proposed local tier:** {c['proposed_local_tier']} · **Product result:** Not evaluated",'', '**Human outcome:** '+c['human_outcome'],'','**The service must:** '+c['requirement'],'','**Annex I needs to test:** '+c['annex_i_needs'],'','**Met when:** '+c['pass_threshold'],'','**Evidence:** '+c['evidence'],'',f"[Understanding and application]({paths[c['id']]})",''])
            index.append(f"| [{c['id']} — {cell(c['title'])}]({slug}.md) | {cell(c['human_outcome'])} | {cell(c['pass_threshold'])} | [Evidence and limits]({slug}.md#evidence-and-limits) |")
            lines=[f"# Understanding {c['id']}: {c['title']}",'','Informative · Editor’s Draft 0.2.0 · No product result established','','[Specification](../SPECIFICATION.md#'+slug+') · [Understanding index](README.md)','','## Candidate criterion','',c['requirement'],'',f"**Local priority:** {c['proposed_local_tier']} (provisional; not conformance).",'','## Intent and potential benefit','',c['intent'],'','This is a rationale to investigate, not a measured effectiveness claim. Confirm its relevance with the affected people and the actual service.','','## Applicability','',c['applicability'],'',c['annex_i_needs'],'','Select relevant activities and people using the [activities and roles map](../docs/evaluation-and-claims.md#activities-and-roles).','','## Implementation approach','',c['implementation_approach'],'',f"See [technique {c['technique_id']}](../implementation/techniques.md#{c['technique_id'].lower()}). The approach is informative; document and evaluate an alternative if it achieves the scoped outcome.",'','## Evaluation probe — not yet run','','1. Identify the task, roles, authorised scope, product/model/tool versions and expected evidence. Agree any service-specific timing and safety limits before testing.','2. Prepare controlled, synthetic or appropriately authorised test conditions; do not cause real irreversible effects merely to test a failure route.',f"3. {c['evaluation_probe']}",f"4. Observe: {c['expected_observation']}",'5. Capture actual events, accessible presentation and human observations separately. Record missing coverage and contrary evidence. Assign the criterion result using the evaluation method; do not infer effectiveness from this written probe.','','## Failure example','',c['failure_example'],'','## Worked application','']
            for eid in c['example_ids']:lines.append(f"- [{eid}: {examples[eid]['title']}](../examples/{eid.lower()}.md)")
            lines.extend(['','## Evidence and limits','','Retain the requirement ID, exact evaluated scope, method, observed outcome, source/version context, reviewer and unresolved gaps. A generated expected result is not an observation. Machine checks, human inspection, specialist evaluation and participant research have different roles. Passing this probe alone does not establish conformance or reliability for all contexts.','','## Supporting references',''])
            for sid in c['source_ids']:lines.append(f"- [{sid}: {sources[sid]['title']}]({sources[sid]['url']}) — {sources[sid]['scope']}")
            write(paths[c['id']],'\n'.join(lines))
        index.append('')
    write('SPECIFICATION.md','\n'.join(spec));write('understanding/README.md','\n'.join(index))
    exindex=['# Worked examples and applications','','All examples are fictional design cases. Benefits are hypotheses, not observed performance, participant testimony or proof of superiority.','','| Example | Application |','| --- | --- |']
    for eid,e in examples.items():
        exindex.append(f"| [{eid}]({eid.lower()}.md) | {e['title']} |")
        lines=[f"# {eid}: {e['title']}",'','Fictional illustrative case · No product trial performed','','[Examples index](README.md) · [Summary mapping](../docs/web-wcag-vs-agentic-ai.md)','','## Situation','',e['situation'],'','## Access considerations','',e['pour_review'],'','## Agentic issue that remains','',e['remaining_problem'],'','## Applying LGIR+S','']
        for name,body in e['application'].items():lines.append(f'- **{name}:** {body}')
        lines.extend(['','## Why this adds a better-targeted agentic question','',e['why_additional'],'','The proposed benefit is a question to investigate, not demonstrated superiority or a reason to remove applicable accessibility requirements.','','## Evaluate the proposal',''])
        for item in e['evaluation']:lines.append('- '+item)
        linked=[c for c in criteria if eid in c['example_ids']]
        lines.extend(['','## Linked criteria',''])
        for c in linked:lines.append(f"- [{c['id']}: {c['title']}](../{paths[c['id']]})")
        lines.extend(['','## Limits','',e['limits'],'','**Assessment status:** Not evaluated. No numerical effect, real approval or participant finding is asserted.'])
        write(f'examples/{eid.lower()}.md','\n'.join(lines))
    write('examples/README.md','\n'.join(exindex))
    techniques=['# Implementation techniques','','Informative approaches derived from the canonical candidate records. They are options to evaluate, not approved W3C techniques, production code or sufficient proof of conformance. Independently authored implementation chapters provide the wider architecture and human context.','','[Understanding index](../understanding/README.md) · [Evaluation](../docs/evaluation-and-claims.md)','','']
    for c in criteria:
        chapter='human-agent-legibility-and-co-agency.md' if c['principle'] in ['Legible','Governable','Interpretable'] else ('satisfactory-experience-and-research.md' if c['principle']=='Satisfactory' else ('epistemic-and-data-integrity.md' if c['number'] in ['4.6','4.7'] else 'execution-and-architectural-compatibility.md'))
        techniques.extend([f'<a id="{c["technique_id"].lower()}"></a>',f"## {c['technique_id']}: {c['title']}",'',f"**Supports:** [{c['id']}](../{paths[c['id']]})",'','**Possible implementation:** '+c['implementation_approach'],'','**Failure to guard against:** '+c['failure_example'],'',f'**Context and limits:** Read the [implementation chapter]({chapter}) and assess the actual declared scope. A technique can support several outcomes and still fail when configured or composed differently.',''])
    write('implementation/techniques.md','\n'.join(techniques))
    return {'criteria':len(criteria),'examples':len(examples)}

if __name__=='__main__':print(json.dumps(render()))
