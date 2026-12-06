from pathlib import Path
import re
ROOT=Path(__file__).resolve().parents[2]
PORTAL=re.compile(r'\bthrough\s+(?:(?:the|a|an|another|same|wooden|open|arched|first|second|next|last|closest|nearest|rightmost|leftmost)\s+){0,4}(?:doorways?|doors?|archways?|arch(?:ed)?\s+openings?)\b',re.I)
ORDINAL_PORTAL=re.compile(r'\b(?:first|second|third|fourth|fifth|sixth|seventh|eighth|ninth|tenth|\d+(?:st|nd|rd|th))\s+(?:(?:open|closed|wooden|arched)\s+)?(?:doorways?|doors?|archways?|arch(?:ed)?\s+openings?)\b',re.I)
from host.r2r.quantity import _quantitative_repair_risk
from host.r2r.reference_frame import source_scope,remaining_relative_scope
from host.r2r.placement_owner import guidance as placement_guidance
from host.r2r.identity_micro import eligible as identity_micro_eligible

# Applicability nomination only; adjectives/pronouns are not entity identities.
from host.r2r.identity_micro import NUMBER
PORTAL_NOUN=r'(?:door\s*ways?|doors?|archways?|(?:arched\s+)?(?:openings?|entryways?))\b'
NP_WORD=r'(?!(?:through|into|out|past|toward|towards|across|along|to|from|and|then|until|when|while|before|after)\b)[a-z][a-z\x27-]*'
PORTAL_NP=r'(?:'+NP_WORD+r'\s+){0,6}'+PORTAL_NOUN
COVERED_PORTAL=re.compile(r'\bthrough\s+'+PORTAL_NP,re.I)
PORTAL_APPROACH=re.compile(r'\b(?:(?:go|walk|step|move|head|proceed)(?:\s+(?:straight|forward|ahead|up|over))?\s+(?:to|toward|towards)|(?:reach|approach))\s+'+PORTAL_NP,re.I)
EXTENDED_ORDINAL=re.compile(r'\b(?:next|last|rightmost|leftmost)\b',re.I)
COUNTED_STEP=re.compile(r'\b(?:take|walk|go|move|step)\s+(?:a|one)\s+step\b',re.I)

def extended_source_risk(source):
    # Additional contexts yield to quantity/ordinal work; legacy scope is unchanged.
    if NUMBER.search(source) or EXTENDED_ORDINAL.search(source) or COUNTED_STEP.search(source):return False
    mentions=list(COVERED_PORTAL.finditer(source))
    if len(mentions)>=2:return True
    if len(mentions)==1:
        return any(m.start()>mentions[0].end() for m in PORTAL_APPROACH.finditer(source))
    return False

def eligible(source):
    if source is None:return False
    if not isinstance(source,str):raise TypeError('Source must be a string or None')
    if ORDINAL_PORTAL.search(source):return False
    if len(list(PORTAL.finditer(source)))<2 and not extended_source_risk(source):return False
    # Loading is a source-risk nomination, never an inferred count of commands.
    if _quantitative_repair_risk(source) or identity_micro_eligible(source):return False
    if source_scope(source)['eligible'] or remaining_relative_scope(source)['eligible'] or placement_guidance(source):return False
    return True

def guidance(source):
    if not eligible(source):return ''
    raw=(ROOT/'generator/dataset_rules/r2r_event_identity.md').read_text(encoding='utf8')
    a,b='<!-- MODEL_RULE_BEGIN -->','<!-- MODEL_RULE_END -->'
    if raw.count(a)!=1 or raw.count(b)!=1:raise ValueError('Event-identity rule marker drift')
    return raw.split(a,1)[1].split(b,1)[0].strip()
