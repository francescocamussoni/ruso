# -*- coding: utf-8 -*-
"""Ejercicio aislado: palabras que terminan en ь + vocabulario de familia/estado civil."""
import os, random, sys
from itertools import groupby
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils import is_correct, is_exact_ru, load_json, save_json
from palabras import palabras as BASE_WORDS

_DIR = os.path.dirname(os.path.abspath(__file__))
PROGRESS_RU_ES = os.path.join(_DIR, 'soft_sign_progress_ru_es.json')
PROGRESS_ES_RU = os.path.join(_DIR, 'soft_sign_progress_es_ru.json')

# Palabras extra (familia / estado civil), además de las que terminan en ь
_EXTRA = [
    'женщина', 'мужчина', 'женат', 'замужем', 'женаты', 'муж', 'жена',
]

WORDS = sorted({
    w for w in BASE_WORDS
    if w.endswith('ь') or w.endswith('Ь')
} | set(_EXTRA))

POOL_SIZE = min(15, len(WORDS))


def _progress_file(mode: str) -> str:
    return PROGRESS_RU_ES if mode == 'ru-es' else PROGRESS_ES_RU


def _load(mode: str) -> dict:
    saved = load_json(_progress_file(mode), {})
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


def next_question(mode: str = 'ru-es') -> dict:
    scores = _load(mode)
    pool = _build_pool(scores)
    pool_scores = [scores.get(w, 0) for w in pool]
    max_sc = max(pool_scores)
    weights = [max_sc - sc + 1 for sc in pool_scores]
    word = random.choices(pool, weights=weights, k=1)[0]
    trans = BASE_WORDS[word]
    display = word if mode == 'ru-es' else random.choice(trans)
    return {
        'word': word,
        'display': display,
        'mode': mode,
        'score': scores.get(word, 0),
    }


def check_answer_ru_es(word: str, answer: str, attempt: int = 1) -> dict:
    trans = BASE_WORDS.get(word, [])
    scores = _load('ru-es')
    ok = is_correct(answer, trans)
    delta = 1 if (ok and attempt == 1) else -1 if not ok else 0
    scores[word] = scores.get(word, 0) + delta
    save_json(PROGRESS_RU_ES, scores)

    hints = None
    if not ok and attempt == 1:
        others = [w for w in WORDS if w != word]
        sample_other = random.sample(others, min(3, len(others)))
        decoy_trans = [random.choice(BASE_WORDS[w]) for w in sample_other]
        all_opts = list(trans) + decoy_trans
        random.shuffle(all_opts)
        hints = all_opts[:4]

    return {
        'correct': ok,
        'correct_answers': trans,
        'score': scores[word],
        'hints': hints,
    }


def check_answer_es_ru(word: str, answer: str, attempt: int = 1) -> dict:
    scores = _load('es-ru')
    ok = is_exact_ru(answer, [word])
    delta = 1 if (ok and attempt == 1) else -1 if not ok else 0
    scores[word] = scores.get(word, 0) + delta
    save_json(PROGRESS_ES_RU, scores)

    hints = None
    if not ok and attempt == 1:
        others = [w for w in WORDS if w != word]
        decoys = random.sample(others, min(3, len(others)))
        all_opts = [word] + decoys
        random.shuffle(all_opts)
        hints = all_opts

    return {
        'correct': ok,
        'correct_answers': [word],
        'score': scores[word],
        'hints': hints,
    }


def give_up(word: str, mode: str = 'ru-es') -> dict:
    trans = BASE_WORDS.get(word, [])
    scores = _load(mode)
    scores[word] = scores.get(word, 0) - 1
    save_json(_progress_file(mode), scores)
    return {
        'correct_answers': trans if mode == 'ru-es' else [word],
        'score': scores[word],
    }


def get_progress(mode: str = 'ru-es') -> dict:
    return _load(mode)


def get_full_progress(mode: str = 'ru-es') -> list:
    scores = _load(mode)
    return sorted(
        [{'word': w, 'trans': BASE_WORDS[w], 'score': scores.get(w, 0)} for w in WORDS],
        key=lambda x: x['score'],
    )
