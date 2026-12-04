"""Source-only adjacent placement-clause scope; no IDs, candidates or navigation."""
from pathlib import Path
import re
ROOT=Path(__file__).resolve().parents[2]
PAIR=re.compile(r'\b(?:stand|stop|wait|pause)\b[^.!?]*\b(?:in|at|by|near|on|before|behind|beside|next to|in front of)\b[^.!?]*[.!?]\s*(?:(?:then|and then)\s+)?(?:wait|stop|stand|pause)\s+(?:in|at|by|near|on|before|behind|beside|next to|in front of)\b',re.I)
def eligible(source):
    if source is None:return False
    if not isinstance(source,str):raise TypeError('Source must be a string or None')
    return bool(PAIR.search(source))
def guidance(source):
    if not eligible(source):return ''
    raw=(ROOT/'generator/dataset_rules/r2r_placement_owner.md').read_text(encoding='utf-8')
    a,b='<!-- MODEL_RULE_BEGIN -->','<!-- MODEL_RULE_END -->'
    if raw.count(a)!=1 or raw.count(b)!=1:raise ValueError('Placement-owner marker drift')
    return raw.split(a,1)[1].split(b,1)[0].strip()
