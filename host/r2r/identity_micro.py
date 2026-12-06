"""Source-only loading of a narrow G-P2-A6 cross-visit identity bound.

This nominates guidance, not a semantic verdict or an output transformation.
"""
from pathlib import Path
import re
from host.r2r.quantity import _quantitative_repair_risk
from host.r2r.reference_frame import source_scope,remaining_relative_scope
ROOT=Path(__file__).resolve().parents[2]
HISTORY=re.compile(r'\b(?:return|re-enter|reenter|retrace|same|another|other|different|original|previous|previously|earlier|prior|former|again|back)\b',re.I)
NUMBER=re.compile(r'\b(?:\d+(?:st|nd|rd|th)?|one|two|three|four|five|six|seven|eight|nine|ten|first|second|third|fourth|fifth|sixth|seventh|eighth|ninth|tenth|couple|few|several|each|both|either)\b',re.I)
REGION=r'living room|dining room|bedroom|bathroom|kitchen|hallway|corridor|office|room'
DEPARTURE=re.compile(r'\b(?:exit|leave|(?:walk|go|step|head|move)(?:\s+straight)?\s+out(?:\s+of)?)\s+(?:(?:the|a|that|this)\s+)?(?P<region>'+REGION+r')\b',re.I)
NEGATED=re.compile(r"(?:do not|don't|never|without)\s*$",re.I)

def eligible(source):
    if source is None:return False
    if not isinstance(source,str):raise TypeError('Source must be a string or None')
    if HISTORY.search(source) or NUMBER.search(source) or _quantitative_repair_risk(source):return False
    # Preserve the already accepted C3/C4 source-specialist loading branches.
    if source_scope(source)['eligible'] or remaining_relative_scope(source)['eligible']:return False
    for departure in DEPARTURE.finditer(source):
        if NEGATED.search(source[max(0,departure.start()-32):departure.start()]):continue
        entry=re.compile(r'\b(?:enter(?:\s+into)?|(?:walk|go|step|head|move)(?:\s+(?:straight|ahead))?\s+into)\s+(?:(?:the|a|that|this)\s+)?'+re.escape(departure['region'])+r'\b',re.I)
        for arrival in entry.finditer(source,departure.end()):
            if not NEGATED.search(source[max(0,arrival.start()-32):arrival.start()]):return True
    return False

def bare_entry_needed(source):
    if not eligible(source):return False
    for departure in DEPARTURE.finditer(source):
        if NEGATED.search(source[max(0,departure.start()-32):departure.start()]):continue
        entry=re.compile(r'\b(?:enter(?:\s+into)?|(?:walk|go|step|head|move)(?:\s+(?:straight|ahead))?\s+into)\s+'+re.escape(departure['region'])+r'\b(?!\s+(?:door|doorway|entrance|window|wall)\b)',re.I)
        for arrival in entry.finditer(source,departure.end()):
            if not NEGATED.search(source[max(0,arrival.start()-32):arrival.start()]):return True
    return False

def guidance(source):
    if not eligible(source):return ''
    raw=(ROOT/'generator/dataset_rules/r2r_identity_micro.md').read_text(encoding='utf8')
    begin,end='<!-- MODEL_RULE_BEGIN -->','<!-- MODEL_RULE_END -->'
    if raw.count(begin)!=1 or raw.count(end)!=1:raise ValueError('Identity-micro marker drift')
    body=raw.split(begin,1)[1].split(end,1)[0].strip()
    if bare_entry_needed(source):
        a,b='<!-- BARE_ENTRY_BEGIN -->','<!-- BARE_ENTRY_END -->'
        if raw.count(a)!=1 or raw.count(b)!=1:raise ValueError('Bare-entry grammar marker drift')
        body+='\n\n'+raw.split(a,1)[1].split(b,1)[0].strip()
    return body
