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
    return guide.replace(OLD, supplement, 1)
