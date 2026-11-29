"""Source-only quantity guidance routing; no output rewriting or ID lookup.

Core guidance and predicates follow measured QOT-R2. The documented terminal-motion
ordinal-step gate adds source coverage without changing its original 98 prompts.
"""
import re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]

ORDINAL_STAIR_SPECIALIST = '<!-- ORDINAL_STAIR_SOURCE_SPECIALIST -->'
ORDINAL_STAIR_PATTERN = '\\b(?:stop|wait|stand|stay)\\b[^.!?]{0,60}\\b(?:on|at|in (?:the )?middle of)\\s+(?:the\\s+)?(?:first|second|third|fourth|fifth|sixth|seventh|eighth|ninth|tenth|\\d+(?:st|nd|rd|th))\\s+(?:step|stair)s?\\b'

QUANTITATIVE_REPAIR_SPECIALIST = '<!-- QUANTITATIVE_REPAIR_SOURCE_SPECIALIST -->'
QUANTITATIVE_REPAIR_PATTERNS = ['\\b(?:past|passed|pass)\\s+(?:to|too)\\s+(?:the\\s+)?[a-z]+s\\b', '\\b(?:one|two|three|four|five|six|\\d+)\\s+(?:[a-z]+\\s+){0,6}(?:on|at|by)\\s+(?:on|at|by)\\s+(?:each|either|both)\\s+sides?\\b', '\\b\\d+\\s+\\d+\\s+(?:steps?|stairs?|doors?|flights?|rooms?|paces?|feet|meters?)\\b']

def _quantitative_repair_risk(text):
    return any(re.search(pattern, text or '', re.I) for pattern in QUANTITATIVE_REPAIR_PATTERNS)

ORDINAL_OBJECT_SPECIALIST = '<!-- ORDINAL_OBJECT_SELECTION_SOURCE_SPECIALIST -->'
ORDINAL_OBJECT_TOKEN = '\\b(?:first|second|third|fourth|fifth|sixth|seventh|eighth|ninth|tenth|\\d+(?:st|nd|rd|th))\\b'
ORDINAL_OBJECT_PATTERN = '\\b(?:first|second|third|fourth|fifth|sixth|seventh|eighth|ninth|tenth|\\d+(?:st|nd|rd|th))\\s+(?:(?:open|closed|left|right|wooden|large|small|arched|glass)\\s+){0,2}(doorways?|doors?|rooms?|archways?|arches?|openings?|windows?|chairs?)\\b'

def _single_ordinal_source(text):
    text = text or ''
    if _quantitative_repair_risk(text) or re.search(r'\b(?:if|otherwise|return|back)\b', text, re.I):
        return False
    if len(list(re.finditer(ORDINAL_OBJECT_TOKEN, text, re.I))) != 1 or len(list(re.finditer(ORDINAL_OBJECT_PATTERN, text, re.I))) != 1:
        return False
    stops = list(re.finditer(r'\b(?:stop|wait|stand|stay)\b', text, re.I))
    return len(stops) == 1


ORDINAL_EVENT_ROLE_SPECIALIST = '<!-- ORDINAL_COUNT_EVENT_ROLE_SPECIALIST -->'
ORDINAL_ROOM_PATTERN = '\\b(?:first|second|third|fourth|fifth|sixth|seventh|eighth|ninth|tenth|\\d+(?:st|nd|rd|th))\\b\\s+(?:open\\s+|closed\\s+)?rooms?\\b'
STAIR_MOTION_PATTERN = '\\b(?:walk|go|head|climb|continue)\\s+(?:straight\\s+)?(?:up|down)\\s+(?:all(?:\\s+of)?\\s+)?(?:the\\s+)?(?:next\\s+)?(?:set\\s+of\\s+)?(?:stairs?|staircase)\\b|\\b(?:walk|go|head|continue)\\b[^.!?]{0,70}\\band\\s+(?:up|down)\\s+(?:all(?:\\s+of)?\\s+)?(?:the\\s+)?(?:next\\s+)?(?:set\\s+of\\s+)?(?:stairs?|staircase)\\b|\\b(?:climb|ascend|descend)\\s+(?:the\\s+)?(?:stairs?|staircase)\\b|\\b(?:walk|go|head)\\s+(?:upstairs|downstairs)\\b'
COUNTED_PASS_PATTERN = '\\b(?:pass|past)\\s+(?:the\\s+)?(?:(?:one|two|three|four|five|six|seven|eight|nine|ten|first|second|third|fourth|fifth|sixth|seventh|eighth|ninth|tenth|\\d+(?:st|nd|rd|th)?)\\s+){1,2}(?:[a-z]+\\s+){0,2}(?:chairs?|doors?|doorways?|windows?|rooms?|archways?)\\b'

def _ordinal_count_event_roles(text):
    text = text or ''
    if not _single_ordinal_source(text):
        return []
    roles = []
    room = re.search(ORDINAL_ROOM_PATTERN, text, re.I)
    if room and any(m.end() < room.start() for m in re.finditer(STAIR_MOTION_PATTERN, text, re.I)):
        roles.append('room_after_stairs')
    if re.search(COUNTED_PASS_PATTERN, text, re.I):
        roles.append('counted_pass_by')
    return roles


ORDINAL_STAIR_MOTION_GOAL_PATTERN = re.compile('\\b(?:walk|go|step|climb|head|move|reach)\\b[^.!?]{0,45}\\b(?:first|second|third|fourth|fifth|sixth|seventh|eighth|ninth|tenth|\\d+(?:st|nd|rd|th))\\s+(?:step|stair)s?\\b', re.I)
ORDINAL_STAIR_MOTION_GOAL_TAIL = re.compile('(?:\\s+(?:up|down|going\\s+up|going\\s+down))?\n    (?:\\s+from\\s+(?:the\\s+)?(?:top|bottom|landing))?\n    [\\s,;]*(?:(?:and\\s+)?(?:then\\s+)?(?:stop|wait)(?:\\s+(?:here|there))?\n    |stick\\s+around\\s+here\\s+and\\s+wait)?[\\s.!?]*$', re.I | re.X)

def _ordinal_stair_motion_goal(text):
    """Terminal motion to one ordinal step; before/between and later goals excluded."""
    if re.search(r'\b(?:if|otherwise)\b', text, re.I):
        return False
    for match in ORDINAL_STAIR_MOTION_GOAL_PATTERN.finditer(text):
        prefix=text[:match.start()]
        if re.search(r'\b(?:stop|wait|stand|stay)\b', prefix, re.I):
            continue
        if re.search(r'\b(?:before|between|without|not|never|stop|wait|stand|stay)\b',match.group(),re.I):
            continue
        if ORDINAL_STAIR_MOTION_GOAL_TAIL.fullmatch(text[match.end():]):
            return True
    return False

def _r2r_role_guidance(role, text):
    guide = (ROOT/role/'dataset_rules/r2r_en.md').read_text(encoding='utf-8')
    count_event = ''
    if ORDINAL_EVENT_ROLE_SPECIALIST in guide:
        guide, count_event = guide.split(ORDINAL_EVENT_ROLE_SPECIALIST, 1)
    ordinal_object = ''
    if ORDINAL_OBJECT_SPECIALIST in guide:
        guide, ordinal_object = guide.split(ORDINAL_OBJECT_SPECIALIST, 1)
    quantity = ''
    if QUANTITATIVE_REPAIR_SPECIALIST in guide:
        guide, quantity = guide.split(QUANTITATIVE_REPAIR_SPECIALIST, 1)
    if role == 'generator' and ORDINAL_STAIR_SPECIALIST in guide:
        base, specialist = guide.split(ORDINAL_STAIR_SPECIALIST, 1)
        match = re.search(ORDINAL_STAIR_PATTERN, text or '', re.I)
        if (not match or re.search(r'\b(?:stop|wait|stand|stay|if|otherwise)\b', (text or '')[:match.start()], re.I) or re.search(r'\b(?:go|walk|continue|turn|enter|leave|exit|climb|descend|return|if|otherwise)\b', (text or '')[match.end():], re.I)) and not _ordinal_stair_motion_goal(text or ''):
            guide = base
        else:
            guide = base + specialist
    if quantity and _quantitative_repair_risk(text):
        guide += quantity
    if role == 'generator' and ordinal_object and _single_ordinal_source(text):
        guide += ordinal_object
    if role == 'generator' and count_event and _ordinal_count_event_roles(text):
        guide += count_event
    return guide
