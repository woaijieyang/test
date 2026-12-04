"""Source-only unqualified-reentry cue. No IDs, old candidates, scores or map."""
from pathlib import Path
import re
ROOT=Path(__file__).resolve().parents[2]
EXIT=re.compile('\\b(?:exit|leave|out\\s+of)\\s+(?:(?:the|this|a|your)\\s+)?((?:bedroom|bathroom|washroom|restroom|room|kitchen|hallway|corridor|living room|dining room|sitting room|closet|office|pantry))\\b',re.I)
ENTRY=re.compile('\\b(?:enter|into|(?:walk|go|step)\\s+inside)\\s+(?:(?:the|a|an)\\s+)?((?:bedroom|bathroom|washroom|restroom|room|kitchen|hallway|corridor|living room|dining room|sitting room|closet|office|pantry))\\b',re.I)
EXCLUSION=re.compile('\\b(?:return|reenter|re-enter|retrace|same|another|different|original|previous)\\b|\\b(?:go|walk|head|come|get)\\s+back\\b|\\bback\\s+(?:into|to|through|out)\\b',re.I)
DESCRIBED_ENTRY=re.compile(r'\s+(?:on|with|that|which|next|straight|directly|to|ahead|at|past|near)\b',re.I)
def source_scope(text):
    if text is None:text=''
    if not isinstance(text,str):raise TypeError('Source must be a string or None')
    pairs=[]
    if not EXCLUSION.search(text):
        for a in EXIT.finditer(text):
            for b in ENTRY.finditer(text):
                if DESCRIBED_ENTRY.match(text[b.end():]):continue
                if b.start()>a.end() and a.group(1).lower()==b.group(1).lower():
                    pairs.append({'exit_quote':a.group(),'entry_quote':b.group(),'exit_start':a.start(),'entry_start':b.start()})
    return {'eligible':bool(pairs),'source_pairs':pairs}
def guidance(source):
    if not source_scope(source)['eligible']:return ''
    raw=(ROOT/'reviewer/dataset_rules/r2r_identity_source_facts.md').read_text(encoding='utf-8')
    a,b='<!-- MODEL_RULE_BEGIN -->','<!-- MODEL_RULE_END -->'
    if raw.count(a)!=1 or raw.count(b)!=1:raise ValueError('Reviewer source-facts marker drift')
    return raw.split(a,1)[1].split(b,1)[0].strip()
