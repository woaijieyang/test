"""Keep measured R2R frame rules isolated from quantities, Reviewer and RxR."""
import hashlib
import unittest
from host.compile import ROOT, compile_prompt
from host.run import prompt_components_metadata
from host.r2r.reference_frame import source_scope, remaining_relative_scope
from host.r2r.placement_owner import guidance as placement_guidance
from tools.r2r_authoring.publish import EXACT, PREFIX


def body(name):
    text = (ROOT/'generator/dataset_rules'/name).read_text(encoding='utf-8')
    return text.split('<!-- MODEL_RULE_BEGIN -->',1)[1].split('<!-- MODEL_RULE_END -->',1)[0].strip()


class FrozenFrameRules(unittest.TestCase):
    def test_measured_multi_turn_body_and_priority_are_frozen(self):
        main=body('r2r_reference_frame.md');extra=body('r2r_exit_relative_frame.md')
        self.assertEqual(hashlib.sha256(main.encode()).hexdigest(),'d5990f3e0cdb942a75e60841cf5aefb6ec4d4f1016a352b4378eabd9edbe54c0')
        source='Exit the bedroom. Turn right, walk into the hall, then turn left and stop by the lamp.'
        self.assertTrue(source_scope(source)['eligible']);self.assertFalse(remaining_relative_scope(source)['eligible'])
        system,_=compile_prompt('generator','initial',profile='r2r-en',original_instruction=source)
        self.assertEqual(system.count(main),1);self.assertNotIn(extra,system)

    def test_uncovered_exit_rule_reaches_initial_and_repair_only(self):
        source='Exit the bedroom. Walk down the hallway. Turn right at the end of the hallway and wait by the chair.'
        extra=body('r2r_exit_relative_frame.md')
        self.assertTrue(remaining_relative_scope(source)['eligible'])
        for role,phases in [('generator',('initial','repair')),('reviewer',('review','recheck'))]:
            for phase in phases:
                with self.subTest(role=role,phase=phase):
                    system,_=compile_prompt(role,phase,profile='r2r-en',original_instruction=source)
                    self.assertEqual(system.count(extra),int(role=='generator'))

    def test_directional_motion_does_not_require_a_turn_verb(self):
        source='Exit the kitchen, walk through the pantry, walk slightly right down the hallway and enter the bedroom.'
        self.assertTrue(remaining_relative_scope(source)['eligible'])

    def test_future_exit_and_landmark_owned_side_do_not_establish_frame(self):
        sources=['Turn right and then exit the bedroom.','Enter the hallway and turn right.',
                 'Do not exit the bedroom. Turn left.',
                 'Exit the bedroom. Walk to the right of the cabinet and wait.']
        for source in sources:
            with self.subTest(source=source):self.assertFalse(remaining_relative_scope(source)['eligible'])

    def test_quantity_specialist_remains_ahead_of_frame_preference(self):
        source='Exit the room. Enter the second room on the left and turn right. Stop near the bed.'
        system,_=compile_prompt('generator','initial',profile='r2r-en',original_instruction=source)
        self.assertNotIn(body('r2r_reference_frame.md'),system)
        self.assertNotIn(body('r2r_exit_relative_frame.md'),system)

    def test_role_provenance_registers_all_three_generator_leaves(self):
        paths={'generator/dataset_rules/'+name for name in ('r2r_reference_frame.md','r2r_exit_relative_frame.md','r2r_placement_owner.md')}
        for phase in ('initial','repair'):
            self.assertTrue(paths <= {r['path'] for r in prompt_components_metadata('generator',phase,'r2r-en')['files']})
        for role,phase,profile in [('reviewer','review','r2r-en'),('generator','initial','rxr-en-us')]:
            self.assertFalse(paths & {r['path'] for r in prompt_components_metadata(role,phase,profile)['files']})

    def test_placement_ownership_still_has_its_own_source_gate(self):
        source='Stand in the doorway. Wait near the sink.'
        self.assertEqual(placement_guidance(source),body('r2r_placement_owner.md'))
        self.assertFalse(remaining_relative_scope(source)['eligible'])
        system,_=compile_prompt('generator','initial',profile='r2r-en',original_instruction=source)
        self.assertIn(body('r2r_placement_owner.md'),system)

    def test_publication_allows_only_the_registered_new_rule_leaves(self):
        paths={'generator/dataset_rules/'+name for name in ('r2r_reference_frame.md','r2r_exit_relative_frame.md','r2r_placement_owner.md')}
        self.assertTrue(paths <= EXACT)
        self.assertFalse('generator/dataset_rules/' in PREFIX)

    def test_repository_smoke_ignores_external_examples_package(self):
        # An installed regular `examples` package must not shadow this
        # repository's namespace directory. This demo uses only offline fixtures.
        import importlib.util
        import sys
        from types import ModuleType
        from unittest.mock import patch
        with patch.dict(sys.modules, {'examples': ModuleType('examples'), 'examples.demo': None}):
            spec=importlib.util.spec_from_file_location('isolated_r2r_smoke',ROOT/'tools/r2r_authoring/smoke.py')
            module=importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            result=module.demo()
            self.assertEqual(result['disposition'],'accepted_candidate')
            self.assertEqual(len(result['calls']),4)
            self.assertFalse(result['navigation_evaluated'])

    def test_no_source_and_invalid_types_remain_explicit(self):
        self.assertFalse(remaining_relative_scope(None)['eligible'])
        with self.assertRaises(TypeError):remaining_relative_scope(7)


if __name__=='__main__':unittest.main()
