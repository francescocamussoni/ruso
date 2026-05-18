# -*- coding: utf-8 -*-
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils import is_correct, load_json, save_json

_DIR = os.path.dirname(os.path.abspath(__file__))
PROGRESS_FILE = os.path.join(_DIR, 'letras_progress.json')

LETTERS = {
    "А": ("A",                           "a"),
    "Б": ("Bé",                          "b, como la b"),
    "В": ("Vé",                          "v"),
    "Г": ("Gué",                         "g, guerra, gato"),
    "Д": ("Dé",                          "d"),
    "Е": ("Ié",                          "ye, como hiena"),
    "Ё": ("Ió",                          "yo, como yodo"),
    "Ж": ("Zhé",                         "zh, como j francesa"),
    "З": ("Ze",                          "z, como zoo"),
    "И": ("I",                           "i"),
    "Й": ("I corta",                     "y breve, como hoy"),
    "К": ("Ká",                          "k"),
    "Л": ("Él",                          "l"),
    "М": ("Ém",                          "m"),
    "Н": ("Én",                          "n"),
    "О": ("O",                           "o"),
    "П": ("Pé",                          "p"),
    "Р": ("Ér",                          "r como aro"),
    "С": ("És",                          "s"),
    "Т": ("Té",                          "t"),
    "У": ("U",                           "u"),
    "Ф": ("Éf",                          "f"),
    "Х": ("Já",                          "j fuerte"),
    "Ц": ("Tsé",                         "ts"),
    "Ч": ("Chá",                         "ch"),
    "Ш": ("Shá",                         "sh"),
    "Щ": ("Shchá",                       "shch"),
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


def get_progress() -> dict:
    return _load()
