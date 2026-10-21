import os
import sys
import random
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils import is_correct, is_exact_ru, load_json, save_json
from frases import FRASES

_DIR = os.path.dirname(os.path.abspath(__file__))
SAVE_FILE = os.path.join(_DIR, 'saludos_progress.json')

_BY_RU = {f['ru']: f for f in FRASES}
_KEYS  = [f['ru'] for f in FRASES]


# ── Progress ──────────────────────────────────────────────────────────────────

def _empty():
    return {k: 0 for k in _KEYS}

def _load():
    saved = load_json(SAVE_FILE, {})
    for k in _KEYS:
        if k not in saved:
            saved[k] = 0
    return saved

_progress = _load()


# ── Selección ponderada ───────────────────────────────────────────────────────

def _pick():
    sorted_keys = sorted(_KEYS, key=lambda k: _progress[k])
    pool = sorted_keys[:max(4, len(sorted_keys) // 2)]
    weights = [max(1, 3 - _progress[k]) for k in pool]
    return random.choices(pool, weights=weights, k=1)[0]


# ── API ───────────────────────────────────────────────────────────────────────

def next_question(mode='ru-es'):
    """
    mode 'ru-es': mostrar ruso, escribir español
    mode 'es-ru': mostrar español, escribir ruso
    """
    key = _pick()
    f = _BY_RU[key]
    if mode == 'ru-es':
        return {
            'key':    key,
            'mode':   mode,
            'prompt': f['ru'],
            'nota':   f['nota'],
            'audio':  f['audio'],
            'score':  _progress[key],
        }
    else:
        display = random.choice(f['trans'])
        return {
            'key':    key,
            'mode':   mode,
            'prompt': display,
            'nota':   f['nota'],
            'audio':  f['audio'],
            'score':  _progress[key],
        }


def check_answer(key, answer, mode='ru-es'):
    f = _BY_RU.get(key)
    if not f:
        return {'correct': False, 'correct_answer': '?', 'score': 0}

    if mode == 'ru-es':
        ok = is_correct(answer, f['trans'])
        correct_str = ' / '.join(f['trans'])
    else:
        ok = is_exact_ru(answer, [f['ru']])
        correct_str = f['ru']

    _progress[key] += 1 if ok else -1
    save_json(SAVE_FILE, _progress)
    return {
        'correct':        ok,
        'correct_answer': correct_str,
        'ru':             f['ru'],
        'nota':           f['nota'],
        'score':          _progress[key],
    }


def give_up(key, mode='ru-es'):
    f = _BY_RU.get(key)
    if not f:
        return {'correct_answer': '?', 'score': 0}

    correct_str = ' / '.join(f['trans']) if mode == 'ru-es' else f['ru']
    _progress[key] -= 1
    save_json(SAVE_FILE, _progress)
    return {
        'correct_answer': correct_str,
        'ru': f['ru'],
        'nota': f['nota'],
        'score': _progress[key],
    }


def get_progress():
    return dict(_progress)
