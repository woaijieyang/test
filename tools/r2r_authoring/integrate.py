"""Auditable parent-based integration of the R2R-only runtime hooks.

Accept only the immutable parent, the preceding reviewed integration, or the
exact expected result. Unrecognized concurrent runtime changes are refused.
"""
from pathlib import Path
import argparse,json,subprocess
ROOT=Path(__file__).resolve().parents[2]
PARENT='081db4b9ea0712ff720c137fe96c240c26f7b15c'
PREVIOUS='d07674e382318cdfc832b6ecd7bf96424fc58d7d'

def base(path):return subprocess.check_output(['git','show',PARENT+':'+path],cwd=ROOT).decode()
def replace(text,old,new):
    if text.count(old)!=1:raise ValueError('Integration anchor not unique: '+old[:120])
    return text.replace(old,new,1)

def expected():
    out={}
    p='host/compile.py';s=base(p)
    s=replace(s,'    notes = example["teaching_notes"]\n','    if example.get("dataset_scope") == "R2R":\n        from host.r2r.teaching import card\n        return card(example, role, detailed)\n    notes = example["teaching_notes"]\n')
    anchor="        if any(x not in byid for x in chosen):raise ValueError('Selected dynamic template ID not in this dataset/role library')"
    s=replace(s,anchor,anchor+"\n        if profile == 'r2r-en':\n            from host.r2r.selection import validate_selection\n            validate_selection(role, chosen, selection_mode, source_text=original_instruction or '')")
    old='            parts.append(canonical(teaching_card(example, role, detailed=(position == 0))))'
    new='''            if profile == 'r2r-en':
                from host.r2r.teaching import dynamic_is_detailed
                detailed = dynamic_is_detailed(role, chosen, position)
            else:
                detailed = (position == 0)
            parts.append(canonical(teaching_card(example, role, detailed=detailed)))'''
    s=replace(s,old,new)
    out[p]=s
    p='host/template_selector.py';s=base(p)
    s=replace(s,"('R2R', 'generator'): 25, ('R2R', 'reviewer'): 52,","('R2R', 'generator'): 25, ('R2R', 'reviewer'): 55,")
    s=replace(s,"expected_diagnostics = 23 if dataset == 'R2R' else 37","expected_diagnostics = 26 if dataset == 'R2R' else 37")
    anchor='    if mode != "adaptive":\n        raise ValueError("Unknown example selection mode")\n'
    s=replace(s,anchor,anchor+'    if profile == "r2r-en":\n        from host.r2r.selection import select_bundle\n        return select_bundle(source_text, count=count)[role]\n')
    s=s.replace('R2R 6-8; RxR 2-4','R2R 4-6; RxR 2-4')
    out[p]=s
    p='host/run.py';s=base(p)
    s=replace(s,'def request(role, phase, payload, pin, profile, selected_ids):','def request(role, phase, payload, pin, profile, selected_ids, *, selection_mode="adaptive"):')
    s=replace(s,'original_instruction=payload.get("original_instruction")','original_instruction=payload.get("original_instruction"), selection_mode=selection_mode')
    s=replace(s,'req = request(role, phase, payload, pins[role], src.profile, selections[role])','req = request(role, phase, payload, pins[role], src.profile, selections[role], selection_mode=selection_mode)')
    anchor='''        paths.extend([
            root/"shared/dataset_rules/r2r_en.md",
            root/role/"dataset_rules/r2r_en.md",
        ])'''
    s=replace(s,anchor,anchor+'''
        paths.extend([root/"host/r2r/selection.py", root/"host/r2r/teaching.py", root/"host/r2r/relations.py",
                      root/"host/r2r/teaching_index.json",
                      root/"generator/templates_manifest.json", root/"reviewer/templates_manifest.json"])
        if phase in ("repair", "recheck"):
            paths.append(root/"host/r2r/phase_teaching.py")
        if role == "generator" and phase == "repair":
            paths.append(root/"generator/dataset_rules/r2r_repair_examples.json")
        if role == "reviewer" and phase == "recheck":
            paths.append(root/"reviewer/dataset_rules/r2r_recheck_examples.json")''')
    old='''        selections = {
            role: select_examples(role, src.profile, src.raw,
                                  count=example_count, mode=selection_mode)
            for role in ("generator", "reviewer")
        }
        retrieval_evidence = {role: selection_evidence(role, src.profile, src.raw, ids)
                              for role, ids in selections.items()}'''
    new='''        if src.profile == "r2r-en" and selection_mode == "adaptive":
            from host.r2r.selection import select_bundle
            from host.r2r.relations import route_family
            plan = select_bundle(src.raw, count=example_count, source_family=route_family(src.provenance, src.split))
            selections = {role: plan[role] for role in ("generator", "reviewer")}
            retrieval_evidence = plan["evidence"]
        else:
            selections = {
                role: select_examples(role, src.profile, src.raw,
                                      count=example_count, mode=selection_mode)
                for role in ("generator", "reviewer")
            }
            retrieval_evidence = {role: selection_evidence(role, src.profile, src.raw, ids)
                                  for role, ids in selections.items()}'''
    s=replace(s,old,new)
    anchor='        source_payload = {"original_instruction": src.raw}'
    s=replace(s,anchor,'''        if src.profile == "r2r-en":
            from host.r2r.selection import validate_bundle
            from host.r2r.relations import route_family
            from host.r2r.phase_teaching import validate_phase_pairs
            validate_bundle(src.raw, selections, selection_mode, source_family=route_family(src.provenance, src.split))
            validate_phase_pairs()
'''+anchor)
    out[p]=s
    for role in ('generator','reviewer'):
        p=role+'/templates_manifest.json';m=json.loads(base(p));policy=m['runtime_policy']['r2r-en']
        if role=='generator':policy['dynamic_generator_examples']=[4,6]
        else:
            policy.update(paired_dynamic_examples=[4,6],diagnostic_dynamic_examples=[2,3])
            m['dataset_profiles']['r2r-en'].update(diagnostics_count=29,runtime_diagnostics_count=26,runtime_dynamic_count=55)
        out[p]=json.dumps(m,ensure_ascii=False,indent=2)+'\n'
    p='.github/workflows/rxr-development.yml';s=base(p)
    s=replace(s,"      - 'tools/**'\n      - 'host/**'", "      - 'tools/rxr*'\n      - 'tools/build_rxr*'\n      - 'host/rxr*'")
    s=replace(s,"      - 'tests/**'", "      - 'tests/test_rxr*'")
    s=s.replace('verify_package.py','tools/verify_package.py')
    # Normalize the legacy trigger before adding the managed read-only policy.
    # R2R-managed trees verify RxR without rewriting or publishing its assets.
    s=s.replace("      - '.github/workflows/rxr-development.yml'\n", '')
    from tools.r2r_authoring.workflow_policy import rxr_workflow
    out[p]=rxr_workflow(s)
    # README and documentation are human-maintained, never reconstructed from history.
    from tools.r2r_authoring.runtime_layout import extend
    out = extend(out)
    # Quantity guidance is source-scoped and implemented solely in host.r2r.
    # Reconstruct both runtime hooks exactly; unregistered compiler drift still fails.
    out['host/compile.py'] = replace(out['host/compile.py'],
        "(d/'dataset_rules/r2r_en.md').read_text(encoding='utf-8')",
        '_r2r_role_guidance(role, original_instruction)')
    out['host/compile.py'] = replace(out['host/compile.py'],
        "        parts.append(f'R2R ROLE GUIDANCE [{role}/dataset_rules/r2r_en.md]:\\n' +",
        "        from host.r2r.quantity import _r2r_role_guidance\n" +
        "        parts.append(f'R2R ROLE GUIDANCE [{role}/dataset_rules/r2r_en.md]:\\n' +")
    out['host/run.py'] = replace(out['host/run.py'],
        '        paths.extend([root/"host/r2r/selection.py",',
        '        paths.append(root/"host/r2r/quantity.py")\n' +
        '        paths.extend([root/"host/r2r/selection.py",')
    # H51 continuity: original reference-frame hooks; no other C3 trial guidance.
    out['host/compile.py'] = replace(out['host/compile.py'],
        "        parts.append(f'R2R ROLE GUIDANCE [{role}/dataset_rules/r2r_en.md]:\\n' +\n                     _r2r_role_guidance(role, original_instruction))\n",
        "        role_guidance = _r2r_role_guidance(role, original_instruction)\n        if role == 'generator':\n            from host.r2r.reference_frame import source_scoped_guidance\n            role_guidance = source_scoped_guidance(role_guidance, original_instruction)\n        parts.append(f'R2R ROLE GUIDANCE [{role}/dataset_rules/r2r_en.md]:\\n' + role_guidance)\n")
    out['host/run.py'] = replace(out['host/run.py'],
        '        paths.append(root/"host/r2r/quantity.py")\n',
        '        paths.append(root/"host/r2r/quantity.py")\n        if role == "generator":\n            paths.extend([root/"host/r2r/reference_frame.py",\n                          root/"generator/dataset_rules/r2r_reference_frame.md",\n                          root/"generator/dataset_rules/r2r_exit_relative_frame.md"])\n')
    out['host/compile.py'] = replace(out['host/compile.py'], "    if profile == 'r2r-en':\n        parts.append('ACTIVE OUTPUT SCHEMA for this phase (JSON only):\\n'+canonical(schema))", "    if profile == 'r2r-en' and role == 'generator':\n        from host.r2r.placement_owner import guidance as placement_guidance\n        placement_owner = placement_guidance(original_instruction)\n        if placement_owner:\n            parts.append('R2R GENERATOR PLACEMENT RELATION OWNERSHIP:\\n' + placement_owner)\n    if profile == 'r2r-en':\n        parts.append('ACTIVE OUTPUT SCHEMA for this phase (JSON only):\\n'+canonical(schema))")
    out['host/run.py'] = replace(out['host/run.py'], '        paths.append(root/"host/r2r/quantity.py")', '        paths.append(root/"host/r2r/quantity.py")\n        if role == "generator":\n            paths.extend([root/"host/r2r/placement_owner.py", root/role/"dataset_rules/r2r_placement_owner.md"])')
    out['host/compile.py'] = replace(out['host/compile.py'], "    if profile == 'r2r-en':\n        parts.append('ACTIVE OUTPUT SCHEMA for this phase (JSON only):\\n'+canonical(schema))", "    if profile == 'r2r-en' and role == 'reviewer':\n        from host.r2r.identity_source_facts import guidance\n        identity_facts = guidance(original_instruction)\n        if identity_facts:\n            parts.append('R2R REVIEWER SOURCE IDENTITY FACTS:\\n' + identity_facts)\n    if profile == 'r2r-en':\n        parts.append('ACTIVE OUTPUT SCHEMA for this phase (JSON only):\\n'+canonical(schema))")
    out['host/run.py'] = replace(out['host/run.py'], '        paths.append(root/"host/r2r/quantity.py")', '        paths.append(root/"host/r2r/quantity.py")\n        if role == "reviewer":\n            paths.extend([root/"host/r2r/identity_source_facts.py", root/"reviewer/dataset_rules/r2r_identity_source_facts.md"])')
    # Reconstruct the registered Generator-only identity-micro hooks.
    out['host/compile.py'] = replace(out['host/compile.py'], "    if profile == 'r2r-en' and role == 'reviewer':\n        from host.r2r.identity_source_facts import guidance\n", "    if profile == 'r2r-en' and role == 'generator':\n        from host.r2r.identity_micro import guidance as identity_micro_guidance\n        identity_micro = identity_micro_guidance(original_instruction)\n        if identity_micro:\n            parts.append('R2R GENERATOR CROSS-VISIT IDENTITY BOUND:\\n' + identity_micro)\n    if profile == 'r2r-en' and role == 'reviewer':\n        from host.r2r.identity_source_facts import guidance\n")
    out['host/run.py'] = replace(out['host/run.py'], '        paths.extend([root/"host/r2r/selection.py", root/"host/r2r/teaching.py", root/"host/r2r/relations.py",\n', '        if role == "generator":\n            paths.extend([root/"host/r2r/identity_micro.py", root/"generator/dataset_rules/r2r_identity_micro.md"])\n        paths.extend([root/"host/r2r/selection.py", root/"host/r2r/teaching.py", root/"host/r2r/relations.py",\n')
    # Reconstruct the Generator-only event-identity source loading.
    out['host/compile.py'] = replace(out['host/compile.py'], "    if profile == 'r2r-en' and role == 'reviewer':\n        from host.r2r.identity_source_facts import guidance\n", "    if profile == 'r2r-en' and role == 'generator':\n        from host.r2r.event_identity import guidance as event_identity_guidance\n        event_identity = event_identity_guidance(original_instruction)\n        if event_identity:\n            parts.append('R2R GENERATOR CROSSING EVENT AUTHORITY:\\n' + event_identity)\n    if profile == 'r2r-en' and role == 'reviewer':\n        from host.r2r.identity_source_facts import guidance\n")
    out['host/run.py'] = replace(out['host/run.py'], '        paths.extend([root/"host/r2r/selection.py", root/"host/r2r/teaching.py", root/"host/r2r/relations.py",\n', '        if role == "generator":\n            paths.extend([root/"host/r2r/event_identity.py", root/"generator/dataset_rules/r2r_event_identity.md"])\n        paths.extend([root/"host/r2r/selection.py", root/"host/r2r/teaching.py", root/"host/r2r/relations.py",\n')
    return out

def main():
    p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');args=p.parse_args();changed=[]
    for rel,text in expected().items():
        path=ROOT/rel;current=path.read_text()
        if current==text:continue
        previous=subprocess.check_output(['git','show',PREVIOUS+':'+rel],cwd=ROOT).decode()
        if current not in (base(rel),previous):raise ValueError('Unexpected concurrent content: '+rel)
        changed.append(rel)
        if args.write:path.write_text(text)
    print(json.dumps({'integration_changed':changed,'write':args.write}))
    if changed and not args.write:raise SystemExit(1)
if __name__=='__main__':main()
