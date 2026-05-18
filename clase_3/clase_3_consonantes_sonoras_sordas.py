import random
import os
import time
import json
import difflib
import pygame
from gtts import gTTS

pygame.mixer.init()

_DIR = os.path.dirname(os.path.abspath(__file__))
SAVE_FILE = os.path.join(_DIR, "consonantes_progress.json")
_AUDIO_TMP = os.path.join(_DIR, "temp.mp3")

words = {
    "хлеб": {"trans": "pan",      "rule": "б → п"},
    "гроб": {"trans": "ataúd",    "rule": "б → п"},
    "зуб":  {"trans": "diente",   "rule": "б → п"},
    "клуб": {"trans": "club",     "rule": "б → п"},
    "столб":{"trans": "poste",    "rule": "б → п"},
    "кров": {"trans": "refugio",  "rule": "в → ф"},
    "лев":  {"trans": "león",     "rule": "в → ф"},
    "зов":  {"trans": "llamado",  "rule": "в → ф"},
    "сад":  {"trans": "jardín",   "rule": "д → т"},
    "мёд":  {"trans": "miel",     "rule": "д → т"},
    "город":{"trans": "ciudad",   "rule": "д → т"},
    "холод":{"trans": "frío",     "rule": "д → т"},
    "плод": {"trans": "fruto",    "rule": "д → т"},
    "глаз": {"trans": "ojo",      "rule": "з → с"},
    "раз":  {"trans": "vez",      "rule": "з → с"},
    "груз": {"trans": "carga",    "rule": "з → с"},
    "мороз":{"trans": "helada",   "rule": "з → с"},
    "друг": {"trans": "amigo",    "rule": "г → к"},
    "снег": {"trans": "nieve",    "rule": "г → к"},
    "берег":{"trans": "orilla",   "rule": "г → к"},
    "враг": {"trans": "enemigo",  "rule": "г → к"},
    "сапог":{"trans": "bota",     "rule": "г → к"},
}


def apply_rule(word, rule):
    m = __import__('re').match(r'^([а-яёА-ЯЁ]+)\s*→\s*([а-яёА-ЯЁ]+)', rule)
    if not m:
        return word
    from_ch, to_ch = m.group(1).lower(), m.group(2)
    idx = word.lower().rfind(from_ch)
    if idx == -1:
        return word
    return word[:idx] + to_ch + word[idx + len(from_ch):]


def load_progress():
    if os.path.exists(SAVE_FILE):
        with open(SAVE_FILE, encoding="utf-8") as f:
            saved = json.load(f)
        for w in words:
            saved.setdefault(w, 0)
        return saved
    return {w: 0 for w in words}


def save_progress(scores):
    with open(SAVE_FILE, "w", encoding="utf-8") as f:
        json.dump(scores, f, ensure_ascii=False, indent=2)


def is_correct(user, correct):
    u, c = user.lower().strip(), correct.lower().strip()
    if u == c:
        return True
    return difflib.SequenceMatcher(None, u, c).ratio() > 0.82


def pick_word(scores):
    return min(words, key=lambda w: scores[w] + random.random() * 0.5)


def play_audio(word):
    tts = gTTS(text=word, lang='ru')
    tts.save(_AUDIO_TMP)
    pygame.mixer.music.load(_AUDIO_TMP)
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        time.sleep(0.1)
    pygame.mixer.music.unload()
    os.remove(_AUDIO_TMP)


scores = load_progress()

print("🔥 CONSONANTES SONORAS Y SORDAS 🔥")
print("Escribí cómo se PRONUNCIA la palabra (aplicá la regla de ensordecimiento).")
print("q = salir\n")

while True:
    word = pick_word(scores)
    data = words[word]
    phonetic = apply_rule(word, data["rule"])

    print(f"\n----------------------")
    print(f"Palabra: {word}  ({data['trans']})")
    user = input("¿Cómo suena? → ").strip()

    if user.lower() == "q":
        save_progress(scores)
        print("Progreso guardado 💾")
        break

    if is_correct(user, phonetic):
        print(f"✅ Correcto — suena como: {phonetic}")
        print(f"📖 Regla: {data['rule']}")
        scores[word] += 1
    else:
        print(f"❌ Incorrecto — era: {phonetic}")
        print(f"📖 Regla: {data['rule']}")
        scores[word] -= 1

    print("🔊 Escuchando...")
    play_audio(word)
    print(f"Nivel {word}: {scores[word]}")
    print("----------------------")
    save_progress(scores)
