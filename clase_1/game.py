# -*- coding: utf-8 -*-
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils import is_correct, load_json, save_json

_DIR = os.path.dirname(os.path.abspath(__file__))
PROGRESS_FILE = os.path.join(_DIR, 'letras_progress.json')

LETTERS = {
    "А": ("A",                           "a"),
    "Б": ("Be",                          "b, como la b"),
    "В": ("Ve",                          "v"),
    "Г": ("Gue",                         "g, guerra, gato"),
    "Д": ("De",                          "d"),
    "Е": ("Ie",                          "ye, como hiena"),
    "Ё": ("Io",                          "yo, como yodo"),
    "Ж": ("Zhe",                         "zh, como j francesa"),
    "З": ("Ze",                          "z, como zoo"),
    "И": ("I",                           "i"),
    "Й": ("I corta",                     "y breve, como hoy"),
    "К": ("Ka",                          "k"),
    "Л": ("El",                          "l"),
    "М": ("Em",                          "m"),
    "Н": ("En",                          "n"),
    "О": ("O",                           "o"),
    "П": ("Pe",                          "p"),
    "Р": ("Er",                          "r como aro"),
    "С": ("Es",                          "s"),
    "Т": ("Te",                          "t"),
    "У": ("U",                           "u"),
    "Ф": ("Ef",                          "f"),
    "Х": ("Ja",                          "j fuerte"),
    "Ц": ("Tse",                         "ts"),
    "Ч": ("Cha",                         "ch"),
    "Ш": ("Sha",                         "sh"),
    "Щ": ("Shcha",                       "shch"),
    "Ъ": ("Signo duro",                  "sin sonido"),
    "Ы": ("I gutural",                   "i gutural"),
    "Ь": ("Signo blando",                "suaviza consonante"),
    "Э": ("E",                           "e"),
    "Ю": ("Yu",                          "yu"),
    "Я": ("Ya",                          "ya"),
}


def _load() -> dict:
    saved = load_json(PROGRESS_FILE, {})
    return {k: saved.get(k, 0) for k in LETTERS}


def next_question() -> dict:
    scores = _load()
    letter = min(LETTERS, key=lambda k: scores.get(k, 0) + random.random() * 0.5)
    return {'letter': letter, 'lower': letter.lower(), 'score': scores.get(letter, 0)}


def check_answer(letter: str, answer: str) -> dict:
    name, pron = LETTERS[letter]
    scores = _load()
    ok = is_correct(answer, name, threshold=0.75)
    scores[letter] = scores.get(letter, 0) + (1 if ok else -1)
    save_json(PROGRESS_FILE, scores)
    return {'correct': ok, 'name': name, 'pron': pron, 'score': scores[letter]}


def give_up(letter: str) -> dict:
    name, pron = LETTERS[letter]
    scores = _load()
    scores[letter] = scores.get(letter, 0) - 1
    save_json(PROGRESS_FILE, scores)
    return {'name': name, 'pron': pron, 'score': scores[letter]}


def get_progress() -> dict:
    return _load()
