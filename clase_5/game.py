# -*- coding: utf-8 -*-
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils import is_correct, pick_weighted, load_json, save_json

_DIR = os.path.dirname(os.path.abspath(__file__))
PROGRESS_FILE = os.path.join(_DIR, 'fonetica_progress.json')

RULES = [
    {
        'id': 'ji',
        'regla': 'жи, ши → жы, шы (suena como ы)',
        'descripcion': 'Despues de Ж y Ш, la И suena como Ы.',
        'palabras': [
            ('машина',   'auto',      'машына'),
            ('ножи',     'cuchillos', 'нажы'),
            ('лыжи',     'esquis',    'лыжы'),
            ('жизнь',    'vida',      'жызнь'),
        ],
    },
    {
        'id': 'yo',
        'regla': 'о atono → а (reduccion vocalica)',
        'descripcion': 'La O no acentuada suena mas cercana a А.',
        'palabras': [
            ('молоко',   'leche',   'малако'),
            ('хорошо',   'bien',    'харашо'),
            ('говорить', 'hablar',  'гаварить'),
            ('дорого',   'caro',    'дорага'),
        ],
    },
    {
        'id': 'zv',
        'regla': 'consonantes sonoras al final se ensordecen (б→п, в→ф, г→к, д→т, з→с, ж→ш)',
        'descripcion': 'Las consonantes sonoras al final de palabra se ensordecen.',
        'palabras': [
            ('автобус',  'autobus',  'афтобус'),
            ('водка',    'vodka',    'воткa'),
            ('нож',      'cuchillo', 'нош'),
            ('этаж',     'piso',     'эташ'),
            ('ошибка',   'error',    'ашыпка'),
            ('ложка',    'cuchara',  'лошка'),
        ],
    },
]

WORD_INDEX: dict = {}
for rule in RULES:
    for (word, trans, fon) in rule['palabras']:
        WORD_INDEX[word] = {
            'trans': trans,
            'fonetica': fon,
            'rule_id': rule['id'],
            'regla': rule['regla'],
            'descripcion': rule['descripcion'],
        }

WORDS = list(WORD_INDEX.keys())


def _load() -> dict:
    saved = load_json(PROGRESS_FILE, {})
    return {w: saved.get(w, 0) for w in WORDS}


def next_question() -> dict:
    scores = _load()
    word = pick_weighted(scores, WORDS)
    d = WORD_INDEX[word]
    return {
        'word': word,
        'trans': d['trans'],
        'regla': d['regla'],
        'score': scores.get(word, 0),
    }


def check_answer(word: str, answer: str, attempt: int = 1) -> dict:
    d = WORD_INDEX.get(word, {})
    fon = d.get('fonetica', '')
    scores = _load()
    ok = is_correct(answer, fon, threshold=0.8)
    delta = 1 if ok else (-1 if attempt == 1 else 0)
    scores[word] = scores.get(word, 0) + delta
    save_json(PROGRESS_FILE, scores)
    return {
        'correct': ok,
        'fonetica': fon,
        'regla': d.get('regla', ''),
        'descripcion': d.get('descripcion', ''),
        'score': scores[word],
    }


def give_up(word: str) -> dict:
    d = WORD_INDEX.get(word, {})
    scores = _load()
    scores[word] = scores.get(word, 0) - 1
    save_json(PROGRESS_FILE, scores)
    return {
        'fonetica': d.get('fonetica', ''),
        'regla': d.get('regla', ''),
        'descripcion': d.get('descripcion', ''),
        'score': scores[word],
    }


def get_progress() -> dict:
    return _load()
