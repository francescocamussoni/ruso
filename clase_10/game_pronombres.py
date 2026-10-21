import random
import json
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils import is_correct, is_exact_ru

_DIR = os.path.dirname(os.path.abspath(__file__))
SAVE_FILE = os.path.join(_DIR, 'pronombres_progress.json')

# Pronombres personales: nominativo → traduccion + acusativo (declinación)
PRONOMBRES = [
    {
        'nom':    'я',
        'trans':  ['yo'],
        'acus':   ['меня'],
        'frase':  'Меня зовут Антон.',
        'frase_es': 'Me llamo ___',
    },
    {
        'nom':    'ты',
        'trans':  ['vos', 'tu', 'tú'],
        'acus':   ['тебя'],
        'frase':  'Тебя зовут Анна.',
        'frase_es': 'Te llaman ___',
    },
    {
        'nom':    'он',
        'trans':  ['él', 'el'],
        'acus':   ['его'],
        'frase':  'Его зовут Иван.',
        'frase_es': 'Él se llama ___',
    },
    {
        'nom':    'она',
        'trans':  ['ella'],
        'acus':   ['её', 'ее'],
        'frase':  'Её зовут Мария.',
        'frase_es': 'Ella se llama ___',
    },
    {
        'nom':    'оно',
        'trans':  ['ello'],
        'acus':   ['его'],
        'frase':  'Как его зовут?',
        'frase_es': 'Ello se llama ___',
    },
    {
        'nom':    'мы',
        'trans':  ['nosotros', 'nosotras'],
        'acus':   ['нас'],
        'frase':  'Нас зовут Антон и Иван.',
        'frase_es': 'Nos llamamos ___',
    },
    {
        'nom':    'вы',
        'trans':  ['ustedes', 'usted', 'vos'],
        'acus':   ['вас'],
        'frase':  'Как вас зовут?',
        'frase_es': 'Ustedes se llaman ___',
    },
    {
        'nom':    'они',
        'trans':  ['ellos', 'ellas'],
        'acus':   ['их'],
        'frase':  'Их зовут Антон и Анна.',
        'frase_es': 'Ellos se llaman ___',
    },
]

# Index por nominativo para búsqueda rápida
_BY_NOM = {p['nom']: p for p in PRONOMBRES}


# ── Progress ──────────────────────────────────────────────────────────────────

def _empty_scores():
    return {p['nom']: 0 for p in PRONOMBRES}

def _load():
    if not os.path.exists(SAVE_FILE):
        return {'nom': _empty_scores(), 'acus': _empty_scores()}
    with open(SAVE_FILE, 'r', encoding='utf-8') as f:
        saved = json.load(f)
    for key in ('nom', 'acus'):
        if key not in saved:
            saved[key] = {}
        for p in PRONOMBRES:
            if p['nom'] not in saved[key]:
                saved[key][p['nom']] = 0
    return saved

def _save(progress):
    with open(SAVE_FILE, 'w', encoding='utf-8') as f:
        json.dump(progress, f, ensure_ascii=False, indent=2)

_progress = _load()


# ── Selección ponderada ───────────────────────────────────────────────────────

def _pick(scores):
    noms = sorted(scores.keys(), key=lambda n: scores[n])
    pool = noms[:max(3, len(noms) // 2)]
    weights = [max(1, 3 - scores[n]) for n in pool]
    return random.choices(pool, weights=weights, k=1)[0]


# ── API ───────────────────────────────────────────────────────────────────────

def next_question():
    """Devuelve siempre un objeto de dos pasos: primero traduccion del nominativo,
    luego completar la forma acusativa."""
    # Elegir un pronombre con peso por peor score combinado
    combined = {
        p['nom']: (_progress['nom'].get(p['nom'], 0) + _progress['acus'].get(p['nom'], 0))
        for p in PRONOMBRES
    }
    nom = _pick(combined)
    p = _BY_NOM[nom]
    acus = p['acus'][0] if isinstance(p['acus'], list) else p['acus']
    return {
        'nom':       p['nom'],
        'acus':      acus,
        'frase':     p['frase'],
        'frase_es':  p['frase_es'],
        'trans':     p['trans'],
        'score_nom': _progress['nom'].get(nom, 0),
        'score_acus':_progress['acus'].get(nom, 0),
    }


def check_nom(nom, answer):
    """Chequea la traducción al español del pronombre nominativo."""
    p = _BY_NOM.get(nom)
    if not p:
        return {'correct': False, 'correct_answer': '?', 'score': 0}
    ok = is_correct(answer, p['trans'])
    _progress['nom'][nom] = _progress['nom'].get(nom, 0) + (1 if ok else -1)
    _save(_progress)
    return {
        'correct':        ok,
        'correct_answer': ', '.join(p['trans']),
        'score':          _progress['nom'][nom],
    }


def check_acus(nom, answer):
    """Chequea que el alumno escriba la forma acusativa correcta."""
    p = _BY_NOM.get(nom)
    if not p:
        return {'correct': False, 'correct_answer': '?', 'score': 0}
    acus = p['acus'] if isinstance(p['acus'], list) else [p['acus']]
    ok = is_exact_ru(answer, acus)
    _progress['acus'][nom] = _progress['acus'].get(nom, 0) + (1 if ok else -1)
    _save(_progress)
    return {
        'correct':        ok,
        'correct_answer': acus[0],
        'frase_completa': p['frase'],
        'score':          _progress['acus'][nom],
    }


def give_up_nom(nom):
    p = _BY_NOM.get(nom)
    if not p:
        return {'correct_answer': '?', 'score': 0}
    _progress['nom'][nom] = _progress['nom'].get(nom, 0) - 1
    _save(_progress)
    return {
        'correct_answer': ', '.join(p['trans']),
        'score': _progress['nom'][nom],
    }


def give_up_acus(nom):
    p = _BY_NOM.get(nom)
    if not p:
        return {'correct_answer': '?', 'score': 0}
    acus = p['acus'][0] if isinstance(p['acus'], list) else p['acus']
    _progress['acus'][nom] = _progress['acus'].get(nom, 0) - 1
    _save(_progress)
    return {
        'correct_answer': acus,
        'frase_completa': p['frase'],
        'score': _progress['acus'][nom],
    }


def get_progress():
    return {
        nom: (_progress['nom'].get(nom, 0) + _progress['acus'].get(nom, 0))
        for nom in [p['nom'] for p in PRONOMBRES]
    }
