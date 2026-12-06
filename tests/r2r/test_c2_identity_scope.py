"""Check C2 source-only applicability, role isolation and public authoring registration."""
from pathlib import Path
import unittest
from host.r2r.identity_micro import eligible as micro,guidance as micro_guidance
from host.r2r.event_identity import eligible as event,guidance as event_guidance,COVERED_PORTAL
from host.compile import compile_prompt
from host.run import prompt_components_metadata
from tools.r2r_authoring.publish import EXACT

class C2IdentityScope(unittest.TestCase):
    def test_micro_unknown_room_visit(self):
        self.assertTrue(micro('Exit the bedroom. Walk into the bedroom.'))
    def test_micro_explicit_return_preserved_by_common_rules(self):
        self.assertFalse(micro('Exit the bedroom and go back into the same bedroom.'))
    def test_micro_bare_entry_grammar(self):
        self.assertIn('ordinary grammatical indefinite reference',micro_guidance('Exit the bedroom. Walk into bedroom.'))
    def test_empty_source(self):
        self.assertFalse(micro(None));self.assertFalse(event(None));self.assertEqual(event_guidance(''),'')
    def test_wrong_source_type(self):
        with self.assertRaises(TypeError):event(2)
    def test_descriptor_and_deictic_mentions(self):
        self.assertTrue(event('Go through the white door. Walk through that doorway.'))
    def test_crossing_then_approach(self):
        self.assertTrue(event('Go through the doorway, turn left and go to the doorway and wait.'))
    def test_final_reach(self):
        self.assertTrue(event('Go through the doorway. Stop when you reach the door.'))
    def test_single_crossing_only(self):
        self.assertFalse(event('Go through the door and wait.'))
    def test_counted_step_extension_deferred(self):
        self.assertFalse(event('Step through the bathroom doors, take a step, then go through the bedroom door.'))
    def test_ordinal_portal_deferred(self):
        self.assertFalse(event('Go through the double doors, then go through the second door.'))
    def test_room_transit_not_a_portal_mention(self):
        self.assertFalse(event('Walk through the living room and into the kitchen. Go to the doorway.'))
    def test_no_greedy_capture(self):
        s='Go through the room and into the kitchen. Go through the white door. Walk through that doorway.'
        self.assertEqual([m.group() for m in COVERED_PORTAL.finditer(s)],['through the white door','through that doorway'])
    def test_role_isolation_and_complete_body(self):
        s='Go through the white door. Walk through that doorway.';body=event_guidance(s)
        self.assertIn('whole governing source clause',body);self.assertIn('terminal wording',body)
        for role,phases in [('generator',['initial','repair']),('reviewer',['review','recheck'])]:
            for phase in phases:
                prompt,_=compile_prompt(role,phase,profile='r2r-en',original_instruction=s)
                self.assertEqual(prompt.count(body),int(role=='generator'))
    def test_metadata_and_RxR_scope(self):
        files={'host/r2r/identity_micro.py','host/r2r/event_identity.py','generator/dataset_rules/r2r_identity_micro.md','generator/dataset_rules/r2r_event_identity.md'}
        self.assertTrue(files<={v['path'] for v in prompt_components_metadata('generator','initial','r2r-en')['files']})
        for role,phase,profile in [('reviewer','review','r2r-en'),('generator','initial','rxr-en-us')]:
            self.assertFalse(files&{v['path'] for v in prompt_components_metadata(role,phase,profile)['files']})
    def test_publication_registration_is_narrow(self):
        for p in ['generator/dataset_rules/r2r_identity_micro.md','generator/dataset_rules/r2r_event_identity.md']:self.assertIn(p,EXACT)
        self.assertNotIn('generator/dataset_rules/rxr_en_us.md',EXACT)
