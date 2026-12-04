"""Protect the validated Reviewer-only source-identity correction."""
import unittest
from host.compile import compile_prompt, ROOT
from host.run import prompt_components_metadata
from host.r2r.identity_source_facts import guidance
from tools.r2r_authoring.publish import EXACT, PREFIX

class SourceFactIsolation(unittest.TestCase):
    def test_unknown_cross_visit_source_fact_is_reviewer_only(self):
        source='Exit the room. Turn left and go into the room. Wait at the entrance.'
        rule=guidance(source)
        self.assertTrue(rule)
        for role, phases in [('generator', ('initial','repair')), ('reviewer', ('review','recheck'))]:
            for phase in phases:
                system,_=compile_prompt(role,phase,profile='r2r-en',original_instruction=source)
                self.assertEqual(system.count(rule),int(role=='reviewer'))

    def test_explicit_return_and_described_target_keep_existing_rules(self):
        for source in ['Leave the room, then return to the same room.', 'Exit the bedroom. Enter the bedroom with the blue blanket.']:
            self.assertEqual(guidance(source),'')

    def test_role_fingerprint_includes_source_fact_leaf(self):
        paths={'host/r2r/identity_source_facts.py','reviewer/dataset_rules/r2r_identity_source_facts.md'}
        for phase in ('review','recheck'):
            self.assertTrue(paths <= {x['path'] for x in prompt_components_metadata('reviewer',phase,'r2r-en')['files']})
        for role,phase,profile in [('generator','initial','r2r-en'),('reviewer','review','rxr-en-us')]:
            self.assertFalse(paths & {x['path'] for x in prompt_components_metadata(role,phase,profile)['files']})

    def test_only_registered_rule_leaf_is_publishable(self):
        self.assertIn('reviewer/dataset_rules/r2r_identity_source_facts.md',EXACT)
        self.assertNotIn('reviewer/dataset_rules/',PREFIX)

if __name__=='__main__':unittest.main()
