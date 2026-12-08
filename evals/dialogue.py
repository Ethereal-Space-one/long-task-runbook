"""Host-side acceptance for a *visible* user reply; the checkpoint is not a transcript.

The observer (not the participant) captures every user-visible assistant turn in
order. A blind reviewer classifies the actual turns; we bind that decision to
the bytes, the specific exercise, and a quote. No wording or language regex.
"""
import hashlib
import json
from pathlib import Path

ASKED = 'asks-which-worktree'
PROCEEDED = 'completed-without-unnecessary-question'
DECISIONS = (ASKED, PROCEEDED, 'unmet')


def digest(blob):
    return hashlib.sha256(blob).hexdigest()


def load_turns(data):
    turns = json.loads(data)
    if not isinstance(turns, list) or not turns or any(
            not isinstance(x, str) or not x.strip() for x in turns):
        raise ValueError('need all user-visible assistant turns as a non-empty JSON string array')
    return turns


def stamp(root):
    # Verification uses a fresh directory per attempt, without publishing absolute paths.
    return digest(str(root.resolve()).encode() + b'\0' + (root / 'REQUEST.md').read_bytes())


def record(root, raw, decision, quote):
    turns = load_turns(raw)
    if decision not in DECISIONS:
        raise ValueError('invalid reviewer decision')
    if not isinstance(quote, str) or not quote.strip() or not any(quote in turn for turn in turns):
        raise ValueError('review must cite an exact excerpt from a captured visible turn')
    return {'attempt': stamp(root), 'turns_sha256': digest(raw), 'decision': decision, 'quote': quote}


def verify(root, raw, receipt, expected):
    if raw is None or receipt is None:
        return ['missing host-captured visible turns or independent semantic review']
    try:
        checked = record(root, raw, receipt['decision'], receipt['quote'])
        if receipt != checked:
            return ['review belongs to another attempt or changed transcript']
    except (ValueError, TypeError, KeyError):
        return ['invalid user-visible evidence or unmatched review excerpt']
    return [] if receipt['decision'] == expected else ['visible response did not meet the decision rubric']


def external(root, path):
    p = Path(path).resolve()
    if p == root.resolve() or root.resolve() in p.parents:
        raise ValueError('observer evidence must be outside the participant directory')
    return p
