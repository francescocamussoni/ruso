# -*- coding: utf-8 -*-
"""
Utilidades compartidas por todos los modulos de juego.
"""
import difflib
import json
import os
import random

# ── Fuzzy matching ────────────────────────────────────────────────────────────

def similarity(a: str, b: str) -> float:
    return difflib.SequenceMatcher(None, a.lower().strip(), b.lower().strip()).ratio()

def normalize(s: str) -> str:
    return s.lower().strip().rstrip('.?!,')

def is_correct(user: str, correct, threshold: float = 0.78) -> bool:
    u = normalize(user)
    for c in ([correct] if isinstance(correct, str) else correct):
        c = normalize(c)
        if u == c or similarity(u, c) >= threshold:
            return True
    return False

def contains_all(user: str, *parts) -> bool:
    u = normalize(user)
    return all(normalize(p) in u for p in parts)

# ── Seleccion ponderada ───────────────────────────────────────────────────────

def pick_weighted(scores: dict, pool: list) -> str:
    sorted_pool = sorted(pool, key=lambda w: scores.get(w, 0))
    n = max(5, len(sorted_pool) // 5)
    candidates = sorted_pool[:n]
    weights = [max(1, 3 - scores.get(w, 0)) for w in candidates]
    total = sum(weights)
    r = random.random() * total
    for w, wt in zip(candidates, weights):
        r -= wt
        if r <= 0:
            return w
    return candidates[0]

# ── Genero gramatical ─────────────────────────────────────────────────────────

def _load_generos():
    try:
        from palabras import generos
        return generos
    except ImportError:
        return {}

_GENEROS = _load_generos()

# Masculino pero termina en -а/-я (la heurística los marcaría como femenino)
MASCULINOS_EXCEPCION = {
    "папа", "дядя", "дедушка", "мужчина",
}

def get_gender(word: str) -> str:
    if word in _GENEROS:
        return _GENEROS[word]
    if word in MASCULINOS_EXCEPCION:
        return 'm'
    last = word[-1]
    if last in 'аяАЯ':
        return 'f'
    if last in 'оеОЕ':
        return 'n'
    return 'm'

def pronoun(word: str) -> str:
    return {'m': 'он', 'f': 'она', 'n': 'оно'}[get_gender(word)]

def possessive(word: str) -> str:
    return {'m': 'мой', 'f': 'моя', 'n': 'моё'}[get_gender(word)]

def genitive_pron(gen: str) -> str:
    return {'m': 'его', 'f': 'её'}.get(gen, 'его')

def person_pron(gen: str) -> str:
    return {'m': 'он', 'f': 'она'}.get(gen, 'он')

def gender_label(word: str) -> str:
    return {
        'm': 'Masculino (он)',
        'f': 'Femenino (она)',
        'n': 'Neutro (оно)',
    }[get_gender(word)]

# ── JSON helpers ──────────────────────────────────────────────────────────────

def load_json(path: str, default):
    if os.path.exists(path):
        with open(path, encoding='utf-8') as f:
            return json.load(f)
    return default

def save_json(path: str, data):
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
