# -*- coding: utf-8 -*-
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils import (
    is_correct, is_exact_ru, contains_all, pick_weighted, load_json, save_json,
    get_gender, pronoun, possessive, genitive_pron, person_pron, gender_label,
)
from palabras import palabras as BASE_WORDS

_DIR = os.path.dirname(os.path.abspath(__file__))
PROGRESS_FILE = os.path.join(_DIR, 'gender_progress.json')

WORDS = list(BASE_WORDS.keys())


def _load() -> dict:
    saved = load_json(PROGRESS_FILE, {})
    return {w: saved.get(w, 0) for w in WORDS}


def _build_question(word: str, mode: str, scores: dict) -> dict:
    gen = get_gender(word)
    trans = BASE_WORDS[word]
    pron = pronoun(word)
    poss = possessive(word)
    sp_gen = genitive_pron(gen) if gen in ('m', 'f') else 'его'
    lbl = gender_label(word)
    t = random.choice(trans)

    if mode == 'mixto':
        actual_mode = random.choice(['pronombre', 'posesivo', 'traduccion'])
    else:
        actual_mode = mode

    if actual_mode == 'pronombre':
        pregunta = f"{word} [{t}] — el, ella o ello?"
        instruccion = "Escribi el pronombre personal: он, она o оно"
        correctas = [pron]
        respuesta = f"{word} → {pron}  ({lbl})"
        audio = word
    elif actual_mode == 'posesivo':
        pregunta = f"{word} [{t}] — мой, моя o моё?"
        instruccion = "Escribi el pronombre posesivo correspondiente"
        correctas = [poss]
        respuesta = f"{word} → {poss}  ({lbl})"
        audio = word
    else:
        speaker = random.choice(['m', 'f'])
        sp_pron = person_pron(speaker)
        sp_gpron = genitive_pron(speaker)
        sentence = f"— Где {sp_gpron} {word}?\n— Вот {pron}."
        pregunta = f"[{sp_pron}] pregunta por {word} [{t}]. Responde en ruso."
        instruccion = "Responde: — Где ... ? — Вот ..."
        correctas = [f"Где {sp_gpron} {word}?\nВот {pron}.", f"вот {pron}", pron]
        respuesta = sentence
        audio = f"Вот {pron}."

    return {
        'word': word,
        'trans': t,
        'mode': actual_mode,
        'instruccion': instruccion,
        'pregunta': pregunta,
        'correctas': correctas,
        'respuesta': respuesta,
        'audio_respuesta': audio,
        'gender': gen,
        'gender_label': lbl,
        'pronombre': pron,
        'posesivo': poss,
        'score': scores.get(word, 0),
    }


def next_question(mode: str = 'mixto') -> dict:
    scores = _load()
    word = pick_weighted(scores, WORDS)
    return _build_question(word, mode, scores)


def check_answer(word: str, answer: str, mode: str = 'mixto') -> dict:
    scores = _load()
    pron = pronoun(word)
    poss = possessive(word)
    lbl = gender_label(word)
    gen = get_gender(word)

    if mode == 'pronombre':
        ok = is_exact_ru(answer, pron)
    elif mode == 'posesivo':
        ok = is_exact_ru(answer, poss)
    else:
        ok = is_exact_ru(answer, pron) or contains_all(answer, pron)

    scores[word] = scores.get(word, 0) + (1 if ok else -1)
    save_json(PROGRESS_FILE, scores)
    return {
        'correct': ok,
        'gender': gen,
        'gender_label': lbl,
        'pronombre': pron,
        'posesivo': poss,
        'score': scores[word],
    }


def give_up(word: str, mode: str = 'mixto') -> dict:
    scores = _load()
    pron = pronoun(word)
    poss = possessive(word)
    lbl = gender_label(word)
    gen = get_gender(word)

    if mode == 'pronombre':
        correct_answer = pron
    elif mode == 'posesivo':
        correct_answer = poss
    else:
        correct_answer = pron

    scores[word] = scores.get(word, 0) - 1
    save_json(PROGRESS_FILE, scores)
    return {
        'correct_answer': correct_answer,
        'gender': gen,
        'gender_label': lbl,
        'pronombre': pron,
        'posesivo': poss,
        'score': scores[word],
    }


def get_progress() -> dict:
    return _load()
