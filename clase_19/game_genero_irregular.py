# -*- coding: utf-8 -*-
"""Género de palabras que no siguen la regla de la terminación."""
import os, random, sys
from itertools import groupby
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils import heuristic_gender, is_plain_noun, load_json, save_json
from palabras import palabras as BASE_WORDS, generos as GENEROS

_DIR = os.path.dirname(os.path.abspath(__file__))
PROGRESS_FILE = os.path.join(_DIR, 'genero_irregular_progress.json')

GENDER_LABEL = {
    'm': 'masculino (он)',
    'f': 'femenino (она)',
    'n': 'neutro (оно)',
}

# Palabras puntuales cuyo género no se deduce de la terminación:
#  - excepciones a -а/-я (fem) y -о/-е (neu)
#  - todas las que terminan en ь (puede ser m o f)
WORDS = sorted({
    w for w, g in GENEROS.items()
    if is_plain_noun(w) and (heuristic_gender(w) != g or w.endswith('ь'))
})

POOL_SIZE = min(12, len(WORDS)) or 1


def _load() -> dict:
    saved = load_json(PROGRESS_FILE, {})
    return {w: saved.get(w, 0) for w in WORDS}


def _build_pool(scores: dict) -> list:
    sorted_words = sorted(WORDS, key=lambda w: scores.get(w, 0))
    pool = []
    for _sc, grp in groupby(sorted_words, key=lambda w: scores.get(w, 0)):
        grp = list(grp)
        needed = POOL_SIZE - len(pool)
        if len(grp) <= needed:
            pool.extend(grp)
        else:
            pool.extend(random.sample(grp, needed))
            break
        if len(pool) >= POOL_SIZE:
            break
    return pool


def _ending_note(word: str) -> str:
    last = word[-1]
    if last == 'ь':
        return 'Termina en «ь»: puede ser masculino o femenino, hay que memorizarlo.'
    looks = GENDER_LABEL[heuristic_gender(word)]
    return f'Termina en «{last}»: por la regla general parecería {looks}.'


def next_question() -> dict:
    scores = _load()
    pool = _build_pool(scores)
    pool_scores = [scores.get(w, 0) for w in pool]
    max_sc = max(pool_scores)
    weights = [max_sc - sc + 1 for sc in pool_scores]
    word = random.choices(pool, weights=weights, k=1)[0]
    return {
        'word':  word,
        'trans': random.choice(BASE_WORDS.get(word, [word])),
        'note':  _ending_note(word),
        'score': scores.get(word, 0),
    }


def check_answer(word: str, answer: str) -> dict:
    actual = GENEROS.get(word)
    scores = _load()
    ok = (answer or '').strip().lower()[:1] == actual
    scores[word] = scores.get(word, 0) + (1 if ok else -1)
    save_json(PROGRESS_FILE, scores)
    return {
        'correct':       ok,
        'correct_answer': actual,
        'gender_label':  GENDER_LABEL.get(actual, actual),
        'note':          _ending_note(word),
        'score':         scores[word],
    }


def give_up(word: str) -> dict:
    actual = GENEROS.get(word)
    scores = _load()
    scores[word] = scores.get(word, 0) - 1
    save_json(PROGRESS_FILE, scores)
    return {
        'correct_answer': actual,
        'gender_label':   GENDER_LABEL.get(actual, actual),
        'note':           _ending_note(word),
        'score':          scores[word],
    }


def get_progress() -> dict:
    return _load()


def get_full_progress() -> list:
    scores = _load()
    return sorted(
        [{'word': w, 'gender': GENEROS[w], 'score': scores.get(w, 0)} for w in WORDS],
        key=lambda x: x['score'],
    )
