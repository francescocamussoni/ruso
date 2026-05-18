import random
import difflib
import json
import os
import time
import pygame
from gtts import gTTS
import sys as _sys, os as _os
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from palabras import palabras as _vocabulario

pygame.mixer.init()
_DIR = os.path.dirname(os.path.abspath(__file__))


SAVE_FILE = os.path.join(_DIR, "fonetica_progress.json")
AUDIO_FOLDER = os.path.join(_os.path.dirname(_DIR), "audio_cache_fonetica")

if not os.path.exists(AUDIO_FOLDER):
    os.makedirs(AUDIO_FOLDER)

# =========================
# EJERCICIOS
# =========================
# Cada entrada: palabra escrita → cómo suena realmente + regla que aplica
# El TTS de gTTS pronuncia la palabra escrita correctamente,
# el ejercicio consiste en que el alumno ESCRIBA la forma fonética.

ejercicios = {
    # Regla: ши → шы
    "машина": {
        "fonética":    "машына",
        "regla":       "ши → шы",
        "descripción": "El grupo ши siempre se pronuncia шы (nunca шиш, sino шышш)",
    },

    # Regla: ши → шы  +  asimilación б → п ante к
    "ошибка": {
        "fonética":    "ошыпка",
        "regla":       "ши → шы  +  б → п (ante к)",
        "descripción": "Doble regla: ши→шы, y б (sonora) se ensordece antes de к (sorda)",
    },

    # Regla: жи → жы
    "живот": {
        "fonética":    "жывот",
        "regla":       "жи → жы",
        "descripción": "El grupo жи siempre se pronuncia жы",
    },

    # Regla: ж → ш al final de palabra
    "нож": {
        "fonética":    "нош",
        "regla":       "ж → ш (final)",
        "descripción": "ж al final de palabra se ensordece y suena ш",
    },
    "этаж": {
        "fonética":    "эташ",
        "regla":       "ж → ш (final)",
        "descripción": "ж al final de palabra se ensordece y suena ш",
    },

    # Regla: consonante sonora ante sorda → se ensordece
    "автобус": {
        "fonética":    "афтобус",
        "regla":       "в → ф (ante т)",
        "descripción": "в (sonora) se ensordece antes de т (sorda): вт → фт",
    },
    "ложка": {
        "fonética":    "лошка",
        "regla":       "ж → ш (ante к)",
        "descripción": "ж (sonora) se ensordece antes de к (sorda): жк → шк",
    },
    "водка": {
        "fonética":    "вотка",
        "regla":       "д → т (ante к)",
        "descripción": "д (sonora) se ensordece antes de к (sorda): дк → тк",
    },
}

# =========================
# LOAD / SAVE
# =========================

def load_progress():
    if os.path.exists(SAVE_FILE):
        with open(SAVE_FILE, "r", encoding="utf-8") as f:
            saved = json.load(f)
        # agrega palabras nuevas que no estaban en el archivo guardado
        for w in ejercicios:
            if w not in saved:
                saved[w] = 0
        return saved
    return {w: 0 for w in ejercicios}

def save_progress(progress):
    with open(SAVE_FILE, "w", encoding="utf-8") as f:
        json.dump(progress, f, ensure_ascii=False, indent=2)

scores = load_progress()

# =========================
# AUDIO
# =========================

def play_audio(word):
    filename = os.path.join(AUDIO_FOLDER, f"{word}.mp3")
    if not os.path.exists(filename):
        print("🔄 Generando audio...")
        tts = gTTS(text=word, lang='ru')
        tts.save(filename)
    pygame.mixer.music.load(filename)
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        time.sleep(0.1)

# =========================
# UTILS
# =========================

def normalize(text):
    return text.lower().strip()

def is_correct(user, correct):
    user_n = normalize(user)
    correct_n = normalize(correct)
    if user_n == correct_n:
        return True
    return difflib.SequenceMatcher(None, user_n, correct_n).ratio() > 0.85

def pick_word():
    return min(ejercicios, key=lambda w: scores[w] + random.random())

def get_translation(word):
    entry = _vocabulario.get(word)
    return entry[0] if entry else None

# =========================
# HEADER
# =========================

print("🔥 FONÉTICA RUSA — CLASE 5 🔥")
print()
print("Reglas:")
print("  ши → шы           машина  →  машына")
print("  жи → жы           живот   →  жывот")
print("  ж → ш (final)     нож     →  нош")
print("  sonora ante sorda → sorda  (ложка → лошка)")
print()
print("Escribí cómo se PRONUNCIA la palabra (en letras rusas).")
print("q = salir\n")

# =========================
# MAIN LOOP
# =========================

while True:
    word = pick_word()
    data = ejercicios[word]
    trans = get_translation(word)
    attempts = 0

    print("\n----------------------")
    line = f"Palabra: {word}"
    if trans:
        line += f"  ({trans})"
    print(line)

    while True:
        user = input("¿Cómo suena? → ")

        if user.lower() == "q":
            save_progress(scores)
            print("Progreso guardado 💾")
            exit()

        if is_correct(user, data["fonética"]):
            print("✅ Correcto")
            scores[word] += 1
            print(f"📖 Regla: {data['regla']}")
            print(f"   {data['descripción']}")
            print("🔊 Pronunciación:")
            play_audio(word)
            break
        else:
            attempts += 1
            print("❌ Incorrecto")

            if attempts == 1:
                print(f"💡 Pista: {data['regla']}")
            else:
                print(f"✔️  Forma correcta: {data['fonética']}")
                print(f"📖 Regla: {data['regla']}")
                print(f"   {data['descripción']}")
                scores[word] -= 1
                print("🔊 Pronunciación:")
                play_audio(word)
                break

    print(f"Nivel palabra: {scores[word]}")
    print("----------------------")
    save_progress(scores)
