# -*- coding: utf-8 -*-
import os, random, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils import is_correct, load_json, save_json

_DIR = os.path.dirname(os.path.abspath(__file__))
PROGRESS_FILE = os.path.join(_DIR, 'consonantes_progress.json')

WORDS = {
    "хлеб":  {"trans": "pan",     "rule": "б → п"},
    "гроб":  {"trans": "ataúd",   "rule": "б → п"},
    "зуб":   {"trans": "diente",  "rule": "б → п"},
    "клуб":  {"trans": "club",    "rule": "б → п"},
    "столб": {"trans": "poste",   "rule": "б → п"},
    "кров":  {"trans": "refugio", "rule": "в → ф"},
    "лев":   {"trans": "león",    "rule": "в → ф"},
    "зов":   {"trans": "llamado", "rule": "в → ф"},
    "сад":   {"trans": "jardín",  "rule": "д → т"},
    "мёд":   {"trans": "miel",    "rule": "д → т"},
    "город": {"trans": "ciudad",  "rule": "д → т"},
    "холод": {"trans": "frío",    "rule": "д → т"},
    "плод":  {"trans": "fruto",   "rule": "д → т"},
    "глаз":  {"trans": "ojo",     "rule": "з → с"},
    "раз":   {"trans": "vez",     "rule": "з → с"},
    "груз":  {"trans": "carga",   "rule": "з → с"},
    "мороз": {"trans": "helada",  "rule": "з → с"},
    "друг":  {"trans": "amigo",   "rule": "г → к"},
    "снег":  {"trans": "nieve",   "rule": "г → к"},
    "берег": {"trans": "orilla",  "rule": "г → к"},
    "враг":  {"trans": "enemigo", "rule": "г → к"},
    "сапог": {"trans": "bota",    "rule": "г → к"},
}


def apply_rule(word: str, rule: str) -> str:
    m = re.match(r'^([а-яёА-ЯЁ]+)\s*→\s*([а-яёА-ЯЁ]+)', rule)
    if not m:
        return word
    from_ch, to_ch = m.group(1).lower(), m.group(2)
    idx = word.lower().rfind(from_ch)
    if idx == -1:
        return word
    return word[:idx] + to_ch + word[idx + len(from_ch):]


def _load() -> dict:
    saved = load_json(PROGRESS_FILE, {})
    return {w: saved.get(w, 0) for w in WORDS}


def next_question() -> dict:
    scores = _load()
    word = min(WORDS, key=lambda w: scores.get(w, 0) + random.random() * 0.5)
    d = WORDS[word]
    return {
        'word': word,
        'trans': d['trans'],
        'rule': d['rule'],
        'score': scores.get(word, 0),
    }


def check_answer(word: str, answer: str) -> dict:
    d = WORDS[word]
    phonetic = apply_rule(word, d['rule'])
    scores = _load()
    ok = is_correct(answer, phonetic, threshold=0.82)
    scores[word] = scores.get(word, 0) + (1 if ok else -1)
    save_json(PROGRESS_FILE, scores)
    return {
        'correct': ok,
        'phonetic': phonetic,
        'rule': d['rule'],
        'score': scores[word],
    }


def give_up(word: str) -> dict:
    d = WORDS[word]
    phonetic = apply_rule(word, d['rule'])
    scores = _load()
    scores[word] = scores.get(word, 0) - 1
    save_json(PROGRESS_FILE, scores)
    return {'phonetic': phonetic, 'rule': d['rule'], 'score': scores[word]}


def get_progress() -> dict:
    return _load()
