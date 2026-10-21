# -*- coding: utf-8 -*-
import os, random, sys
from itertools import groupby
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils import is_correct, is_exact_ru, load_json, save_json
from palabras import palabras as BASE_WORDS, plurales as PLURALES

_DIR = os.path.dirname(os.path.abspath(__file__))
PROGRESS_FILE = os.path.join(_DIR, 'plural_progress.json')

# Solo palabras que tienen plural definido en palabras.py
WORDS = list(PLURALES.keys())
POOL_SIZE = 15


def _load() -> dict:
    saved = load_json(PROGRESS_FILE, {})
    return {w: saved.get(w, 0) for w in WORDS}


def _build_pool(scores: dict) -> list:
    """
    Igual que en game_vocabulario: prioriza las palabras con menos puntaje,
    completando el pool con una muestra aleatoria del último grupo.
    """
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
        'score': scores.get(word, 0),
    }


def check_answer(word: str, answer: str, attempt: int = 1) -> dict:
    correct_plural = PLURALES.get(word)
    scores = _load()
    ok = is_exact_ru(answer, [correct_plural]) if correct_plural else False
    delta = 1 if (ok and attempt == 1) else -1 if not ok else 0
    scores[word] = scores.get(word, 0) + delta
    save_json(PROGRESS_FILE, scores)

    hints = None
    if not ok and attempt == 1:
        others = [w for w in WORDS if w != word]
        sample_other = random.sample(others, min(3, len(others)))
        decoy_plurals = [PLURALES[w] for w in sample_other]
        all_opts = [correct_plural] + decoy_plurals
        random.shuffle(all_opts)
        hints = all_opts

    return {
        'correct':        ok,
        'correct_answer': correct_plural,
        'score':          scores[word],
        'hints':          hints,
    }


def give_up(word: str) -> dict:
    correct_plural = PLURALES.get(word)
    scores = _load()
    scores[word] = scores.get(word, 0) - 1
    save_json(PROGRESS_FILE, scores)
    return {
        'correct_answer': correct_plural,
        'score':          scores[word],
    }


def get_progress() -> dict:
    return _load()


def get_full_progress() -> list:
    scores = _load()
    return sorted(
        [{'word': w, 'plural': PLURALES[w], 'score': scores.get(w, 0)} for w in WORDS],
        key=lambda x: x['score'],
    )
