"""Transport correctness: preserve bytes and role-specific Schema delivery semantics."""
import json,tempfile,unittest
from pathlib import Path
from host.cli_journal import _same_message_file
from host.cli_schema_projection import for_cli,restore
class LosslessTransport(unittest.TestCase):
    def test_unicode_quotes_backslashes_and_internal_CRLF(self):
        message='{"subtasks":["Pass the \"B\" sign.","Keep C:\\door."],"note":"\u4e2d"}\r\nnext'
        with tempfile.TemporaryDirectory() as root:
            f=Path(root)/'output.txt'
            for encoding in ['utf-8','utf-8-sig','utf-16','utf-32']:
                for ending in ['', '\n', '\r\n']:
                    f.write_bytes((message+ending).encode(encoding));self.assertTrue(_same_message_file(f,message))
            f.write_bytes(message.replace('B','C').encode());self.assertFalse(_same_message_file(f,message))
    def test_schema_projection_keeps_original_contract(self):
        original={'type':'object','properties':{'items':{'type':'array','items':{'type':'string'},'uniqueItems':True}},'allOf':[{'if':{'required':['items']},'then':{'required':['items']}}]}
        snapshot=json.dumps(original,sort_keys=True);wire,removed=for_cli(original)
        self.assertEqual(json.dumps(original,sort_keys=True),snapshot);self.assertEqual(restore(wire,removed),original)
    def test_ambiguous_schema_structure_is_not_silently_dropped(self):
        with self.assertRaises(ValueError):for_cli({'oneOf':[{'type':'string'},{'type':'number'}]})
