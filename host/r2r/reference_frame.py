"""Source-only applicability for the experimental G-P2-B2 supplement.

Cues control loading only; they are not semantic findings or observed events.
No task ID, score, existing draft, map, or executed state enters this decision.
"""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2]
OLD = 'If they do, inherit them.'
RULE = ROOT / 'generator/dataset_rules/r2r_reference_frame.md'
REGION = r'(?:bedroom|bathroom|room|kitchen|hallway|house|building|dining room|living room|sitting room|closet|entryway|exercise room|laundry room|sitting area|living area)'
DEPARTURE = re.compile(r'\b(?:exit|leave)\s+(?:(?:the|a|this|that)\s+)?' + REGION +
    r'\b|\b(?:walk|go|head|move)\s+out(?:\s+of)?\s+(?:(?:the|a|this|that)\s+)?' + REGION + r'\b', re.I)
# Function words and source angle adjectives retain the same relative action.
# A landmark-owned 'left/right of' phrase is not a new egocentric turn.
TURN = re.compile(r'\b(?:turn|take|make)\s+(?:(?:a|the|another|your|to|sharp|sharply|slight|slightly)\s+){0,3}(?:left|right)\b(?!\s+of\b)', re.I)
AROUND = re.compile(r'\bturn\s+around\b', re.I)


def source_scope(text):
    """Expose the literal source cues used by this limited, auditable gate."""
    if text is None:
        text = ''
    if not isinstance(text, str):
        raise TypeError('Source must be a string or None')
    headings = sorted([dict(start=m.start(), end=m.end(), quote=m.group())
        for pattern in (TURN, AROUND) for m in pattern.finditer(text)], key=lambda m: m['start'])
    departures = []
    for m in DEPARTURE.finditer(text):
        if re.search(r"(?:do not|don't|never|without)\s*$", text[max(0, m.start()-32):m.start()], re.I):
            continue
        if TURN.search(text, m.end()):
            departures.append(dict(start=m.start(), end=m.end(), quote=m.group()))
    return dict(eligible=len(headings) >= 2 and bool(departures),
        heading_cues=headings, departure_with_later_relative_action=departures)


EXIT_RELATIVE_RULE = ROOT / 'generator/dataset_rules/r2r_exit_relative_frame.md'
RELATIVE_MOTION = re.compile(r'\b(?:go|head|walk|move|proceed|continue)\s+(?:(?:a|the|to|your|straight|slightly|slight|sharp|sharply)\s+){0,3}(?:left|right)\b(?!\s+of\b)', re.I)


def remaining_relative_scope(text):
    """Source cues only, excluding the already measured multi-turn branch.

    Includes turn/take/make and directional motion. Do not claim these are
    all single physical turns: source motion and landmark selectors differ.
    No existing draft, task identifier, score or executed state is consulted.
    """
    established = source_scope(text)  # also retains the existing type check
    if established['eligible']:
        return dict(eligible=False, departure_cues=[], relative_cues=[])
    text = text or ''
    departures = [m for m in DEPARTURE.finditer(text)
                  if not re.search(r"(?:do not|don't|never|without)\s*$",
                                   text[max(0, m.start()-32):m.start()], re.I)]
    relative = sorted([m for pattern in (TURN, RELATIVE_MOTION)
                       for m in pattern.finditer(text)
                       if any(d.end() <= m.start() for d in departures)],
                      key=lambda m: m.start())
    return dict(eligible=bool(relative),
                departure_cues=[dict(text=m.group(), span=[m.start(), m.end()]) for m in departures],
                relative_cues=[dict(text=m.group(), span=[m.start(), m.end()]) for m in relative])


_ACTION_SCOPE_REGION=r'(?:bedroom|bathroom|washroom|restroom|room|kitchen|hallway|corridor|hall|dining room|living room|sitting room|closet|entryway|exercise room|laundry room|sitting area|living area)'
_ACTION_SCOPE_DET=r'(?:(?:the|a|an|this|that|another)\s+)?'
_ACTION_SCOPE_EVENT=re.compile(
 r'(?P<exit>\b(?:exit|leave)\b|\b(?:walk|go|head|move)\s+out\b)'
 r'|(?P<entry>\benter\b(?:\s+'+_ACTION_SCOPE_DET+_ACTION_SCOPE_REGION+r'\b)?|\binto\s+'+_ACTION_SCOPE_DET+_ACTION_SCOPE_REGION+r'\b|\b(?:walk|go|head|step|move)\s+inside\b)'
 r'|(?P<travel>\b(?:walk|go|head|move|continue|proceed)\s+(?:straight\s+)?(?:down|up|along|through|across)\s+'+_ACTION_SCOPE_DET+r'(?:'+_ACTION_SCOPE_REGION+r'|doorway|door|opening|arch|stairs|staircase|stairway)\b)',re.I)
_ACTION_SCOPE_TURN=re.compile(r'\b(?:turn|take|make)\s+(?:(?:a|the|another|your|to|sharp|sharply|slight|slightly)\s+){0,3}(?:left|right)\b(?!\s+of\b)|\bturn\s+around\b',re.I)
_ACTION_SCOPE_BLOCKED=re.compile(r"(?:\b(?:before|until|without)|\bdo not|\bdon't|\bnever)\s+(?:you\s+)?$",re.I)
_ACTION_SCOPE_CONDITION=re.compile(r'\b(?:once|when|after)\b',re.I)
_ACTION_SCOPE_FRONTED_POSITION=re.compile(r'\b(?:at|in|inside|near|between|past|before)\b|\b(?:walk|go|head|move|proceed|continue)\s+(?:straight\s+)?to\b',re.I)

def action_scope_needed(text):
 if text is None:return False
 if not isinstance(text,str):raise TypeError('Source must be a string or None')
 events=[]
 for event in _ACTION_SCOPE_EVENT.finditer(text):
  kind=event.lastgroup
  clause=max(text.rfind(c,0,event.start()) for c in '.!?;')+1
  prefix=text[clause:event.start()]
  if _ACTION_SCOPE_BLOCKED.search(prefix):continue
  if kind=='entry' and re.search(r'\b(?:leading|leads|looking|look|seeing|see)\s*$',prefix,re.I):continue
  events.append((event,kind,bool(_ACTION_SCOPE_CONDITION.search(prefix))))
 for turn in _ACTION_SCOPE_TURN.finditer(text):
  prior=[e for e in events if e[0].end()<=turn.start()]
  if not prior:continue
  event,kind,already_conditioned=prior[-1]
  if kind=='exit' or already_conditioned:continue
  between=text[event.end():turn.start()]
  # A later named arrival or fronted state already supplies the turn reference.
  if _ACTION_SCOPE_FRONTED_POSITION.search(between) or _ACTION_SCOPE_CONDITION.search(between):continue
  return True
 return False


def source_scoped_guidance(guide, text):
    """Unmatched guidance is returned byte-for-byte; matched text is unchanged C3."""
    if any(marker in guide for marker in ('G-P2-A3-OS', 'G-P2-A3-OT',
                                             'G-P2-A3-OT-R', 'G-P2-A2-QR')):
        return guide
    if source_scope(text)['eligible']:
        rule = RULE
    elif remaining_relative_scope(text)['eligible']:
        rule = EXIT_RELATIVE_RULE
    else:
        return guide
    if guide.count(OLD) != 1:
        raise ValueError('G-P2-B2 base sentence drift')
    raw = rule.read_text(encoding='utf-8')
    begin, end = '<!-- MODEL_RULE_BEGIN -->', '<!-- MODEL_RULE_END -->'
    if raw.count(begin) != 1 or raw.count(end) != 1:
        raise ValueError('G-P2-B2 supplement markers drift')
    supplement = raw.split(begin, 1)[1].split(end, 1)[0].strip()
    if not supplement:
        raise ValueError('Empty G-P2-B2 supplement')
    if rule == RULE and action_scope_needed(text):
        a, b = '<!-- ACTION_SCOPE_BEGIN -->', '<!-- ACTION_SCOPE_END -->'
        if raw.count(a) != 1 or raw.count(b) != 1:
            raise ValueError('H51 action-scope markers drift')
        scope = raw.split(a, 1)[1].split(b, 1)[0].strip()
        if not scope:
            raise ValueError('Empty H51 action-scope clarification')
        supplement += '\n\n' + scope
    return guide.replace(OLD, supplement, 1)
