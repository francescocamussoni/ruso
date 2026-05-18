# -*- coding: utf-8 -*-
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils import is_correct, pick_weighted, load_json, save_json, contains_all
from palabras import palabras as BASE_WORDS

_DIR = os.path.dirname(os.path.abspath(__file__))
PROGRESS_FILE = os.path.join(_DIR, 'negacion_progress.json')

WORDS = list(BASE_WORDS.keys())


def _load() -> dict:
    saved = load_json(PROGRESS_FILE, {})
    return {w: saved.get(w, 0) for w in WORDS}


def _build(word_a: str, word_b: str, mode: str, scores: dict) -> dict:
    trans_a = random.choice(BASE_WORDS.get(word_a, [word_a]))
    trans_b = random.choice(BASE_WORDS.get(word_b, [word_b]))
    correcta = f'Нет, это не {word_a}, это {word_b}.'

    if mode == 'mixto':
        actual = random.choice(['completo', 'ne', 'vf'])
    else:
        actual = mode

    if actual == 'completo':
        instruccion = f'Responde negativamente con {word_b} en lugar de {word_a}'
        pregunta = f'Это {word_a}? [{trans_a}] — en realidad es: {word_b} [{trans_b}]'
        correctas = [correcta, f'нет, это не {word_a}, это {word_b}']
    elif actual == 'ne':
        instruccion = f'Completa: Нет, это не ___, это {word_b}.'
        pregunta = f'Нет, это не ___, это {word_b}. [{trans_a} → {trans_b}]'
        correctas = [word_a]
    else:
        is_true = random.choice([True, False])
        if is_true:
            stmt = f'Это {word_a}.'
            instruccion = f'Verdadero o Falso? "{stmt}" [{trans_a}]'
            pregunta = stmt
            correctas = ['verdadero', 'v', 'true', 'да']
        else:
            stmt = f'Это {word_b}.'
            instruccion = f'Verdadero o Falso? "{stmt}" [{trans_b}] — la imagen muestra {word_a} [{trans_a}]'
            pregunta = stmt
            correctas = ['falso', 'f', 'false', 'нет']

    return {
        'word_a': word_a,
        'word_b': word_b,
        'trans_a': trans_a,
        'trans_b': trans_b,
        'mode': actual,
        'instruccion': instruccion,
        'pregunta': pregunta,
        'correctas': correctas,
        'correcta_completa': correcta,
        'score_a': scores.get(word_a, 0),
        'score_b': scores.get(word_b, 0),
    }


def next_question(mode: str = 'mixto') -> dict:
    scores = _load()
    word_a = pick_weighted(scores, WORDS)
    remaining = [w for w in WORDS if w != word_a]
    word_b = pick_weighted(scores, remaining)
    return _build(word_a, word_b, mode, scores)


def check_answer(word_a: str, word_b: str, answer: str, mode: str = 'mixto') -> dict:
    scores = _load()
    correcta = f'Нет, это не {word_a}, это {word_b}.'

    if mode == 'ne':
        ok = is_correct(answer, word_a)
    elif mode == 'vf':
        ok = True  # validated by frontend using correctas
    else:
        ok = (
            is_correct(answer, correcta) or
            contains_all(answer, 'не', word_a, word_b) or
            (word_a.lower() in answer.lower() and word_b.lower() in answer.lower()
             and ('не' in answer.lower() or 'нет' in answer.lower()))
        )

    delta = 1 if ok else -1
    scores[word_a] = scores.get(word_a, 0) + delta
    scores[word_b] = scores.get(word_b, 0) + delta
    save_json(PROGRESS_FILE, scores)
    return {
        'correct': ok,
        'correcta': correcta,
        'score_a': scores[word_a],
        'score_b': scores[word_b],
    }


def check_answer_with_correctas(word_a: str, word_b: str, answer: str, correctas: list) -> dict:
    scores = _load()
    ok = is_correct(answer, correctas)
    correcta = f'Нет, это не {word_a}, это {word_b}.'
    delta = 1 if ok else -1
    scores[word_a] = scores.get(word_a, 0) + delta
    scores[word_b] = scores.get(word_b, 0) + delta
    save_json(PROGRESS_FILE, scores)
    return {
        'correct': ok,
        'correcta': correcta,
        'score_a': scores[word_a],
        'score_b': scores[word_b],
    }


def get_progress() -> dict:
    return _load()
