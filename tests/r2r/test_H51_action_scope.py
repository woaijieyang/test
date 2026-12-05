"""Protect H51 scope without requiring any particular stage count or wording."""
import unittest
from host.compile import compile_prompt
from host.r2r.quantity import _r2r_role_guidance
from host.r2r.reference_frame import source_scoped_guidance, RULE

class H51ActionScopeIsolation(unittest.TestCase):
    @staticmethod
    def sentence():
        raw=RULE.read_text(encoding='utf-8')
        return raw.split('<!-- ACTION_SCOPE_BEGIN -->',1)[1].split('<!-- ACTION_SCOPE_END -->',1)[0].strip()

    def test_new_region_clarification_is_generator_only(self):
        source='Exit the room. Turn right into the kitchen, then turn left and wait by the table.'
        for role,phases in [('generator',('initial','repair')),('reviewer',('review','recheck'))]:
            for phase in phases:
                system,_=compile_prompt(role,phase,profile='r2r-en',original_instruction=source)
                self.assertEqual(system.count(self.sentence()),int(role=='generator'))

    def test_fronted_reference_and_exit_only_keep_existing_input(self):
        for source in ['Exit the room. Turn right into the kitchen. Inside the kitchen, turn left and wait.', 'Exit the room. Turn left and turn right. Wait by the table.']:
            system,_=compile_prompt('generator','initial',profile='r2r-en',original_instruction=source)
            self.assertNotIn(self.sentence(),system)

    def test_quantity_specialist_keeps_priority(self):
        source='Exit the room. Turn right into the kitchen and turn left. Wait at the second door.'
        original=_r2r_role_guidance('generator',source)
        self.assertIn('G-P2-A3-OT',original)
        self.assertEqual(source_scoped_guidance(original,source),original)

    def test_unperformed_entry_does_not_enable_clarification(self):
        source='Exit the room. Turn right toward the kitchen door. Before you enter the kitchen, turn left and wait.'
        system,_=compile_prompt('generator','initial',profile='r2r-en',original_instruction=source)
        self.assertNotIn(self.sentence(),system)

if __name__=='__main__':unittest.main()
