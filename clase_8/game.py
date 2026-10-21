# -*- coding: utf-8 -*-
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils import (
    is_correct, pick_weighted, load_json, save_json,
    get_gender, pronoun, possessive, genitive_pron, person_pron, gender_label,
)
from palabras import palabras as BASE_WORDS

_DIR = os.path.dirname(os.path.abspath(__file__))
PROGRESS_FILE = os.path.join(_DIR, 'donde_esta_progress.json')

WORDS = list(BASE_WORDS.keys())


def _load() -> dict:
    saved = load_json(PROGRESS_FILE, {})
    return {w: saved.get(w, 0) for w in WORDS}


def _build(word: str, mode: str, scores: dict) -> dict:
    gen = get_gender(word)
    pron = pronoun(word)
    poss = possessive(word)
    lbl = gender_label(word)
    trans = BASE_WORDS.get(word, [word])
    t = random.choice(trans)
    speaker_gen = random.choice(['m', 'f'])
    sp_pron = person_pron(speaker_gen)
    sp_gen_pron = genitive_pron(speaker_gen)

    if mode == 'mixto':
        actual = random.choice(['pronombre', 'posesivo', 'traduccion'])
    else:
        actual = mode

    if actual == 'pronombre':
        instruccion = f"Responde: Donde esta su {word}? [{t}] — con pronombre personal"
        pregunta = f"Где {sp_gen_pron} {word}?"
        correctas = [pron, f"Вот {pron}.", f"вот {pron}"]
        respuesta = f"— Где {sp_gen_pron} {word}?\n— Вот {pron}."
        audio_r = f"Вот {pron}."
    elif actual == 'posesivo':
        instruccion = f"Cual es el posesivo de {word} [{t}]?"
        pregunta = f"{word} — мой, моя o моё?"
        correctas = [poss]
        respuesta = f"{word} es {lbl} → {poss}"
        audio_r = poss
    else:
        instruccion = f"[{sp_pron}] pregunta por {word} [{t}]. Responde en ruso."
        pregunta = f"Где {sp_gen_pron} {word}? [{t}]"
        correctas = [f"Вот {pron}.", f"вот {pron}", pron]
        respuesta = f"— Где {sp_gen_pron} {word}?\n— Вот {pron}."
        audio_r = f"Вот {pron}."

    return {
        'word': word,
        'trans': t,
        'mode': actual,
        'instruccion': instruccion,
        'pregunta': pregunta,
        'correctas': correctas,
        'respuesta_completa': respuesta,
        'audio_respuesta': audio_r,
        'gender': gen,
        'gender_label': lbl,
        'pronombre': pron,
        'posesivo': poss,
        'score': scores.get(word, 0),
    }


def next_question(mode: str = 'mixto') -> dict:
    scores = _load()
    word = pick_weighted(scores, WORDS)
    return _build(word, mode, scores)


def check_answer(word: str, answer: str, mode: str = 'mixto') -> dict:
    scores = _load()
    pron = pronoun(word)
    poss = possessive(word)
    lbl = gender_label(word)

    if mode == 'posesivo':
        ok = is_correct(answer, poss)
    else:
        ok = (
            is_correct(answer, pron) or
            is_correct(answer, f"Вот {pron}.") or
            pron.lower() in answer.lower()
        )

    scores[word] = scores.get(word, 0) + (1 if ok else -1)
    save_json(PROGRESS_FILE, scores)
    return {
        'correct': ok,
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
    trans = BASE_WORDS.get(word, [word])
    speaker_gen = random.choice(['m', 'f'])
    sp_gen_pron = genitive_pron(speaker_gen)
    respuesta = f"— Где {sp_gen_pron} {word}?\n— Вот {pron}."

    if mode == 'posesivo':
        correct_answer = poss
    else:
        correct_answer = f"Вот {pron}."

    scores[word] = scores.get(word, 0) - 1
    save_json(PROGRESS_FILE, scores)
    return {
        'correct_answer': correct_answer,
        'respuesta_completa': respuesta,
        'gender_label': lbl,
        'pronombre': pron,
        'posesivo': poss,
        'score': scores[word],
    }


def get_progress() -> dict:
    return _load()
