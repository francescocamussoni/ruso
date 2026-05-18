import random
import os
import time
import json
import pygame
from gtts import gTTS
import difflib
import sys as _sys, os as _os
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from palabras import palabras as base_words

pygame.mixer.init()
_DIR = os.path.dirname(os.path.abspath(__file__))


SAVE_FILE = os.path.join(_DIR, "progress.json")
AUDIO_FOLDER = os.path.join(_os.path.dirname(_DIR), "audio_cache")

if not os.path.exists(AUDIO_FOLDER):
    os.makedirs(AUDIO_FOLDER)


# =========================
# LOAD / SAVE
# =========================

def _empty_scores():
    return {w: 0 for w in base_words}

def load_progress():
    if not os.path.exists(SAVE_FILE):
        return {"ru-es": _empty_scores(), "es-ru": _empty_scores()}

    with open(SAVE_FILE, "r", encoding="utf-8") as f:
        saved = json.load(f)

    # Migrar formato viejo (dict plano sin modos) al nuevo
    if "ru-es" not in saved and "es-ru" not in saved:
        saved = {"ru-es": saved, "es-ru": _empty_scores()}

    # Asegurar que ambos modos existen y tienen todas las palabras actuales
    for mode_key in ("ru-es", "es-ru"):
        if mode_key not in saved:
            saved[mode_key] = {}
        for w in base_words:
            if w not in saved[mode_key]:
                saved[mode_key][w] = 0

    return saved

def save_progress():
    with open(SAVE_FILE, "w", encoding="utf-8") as f:
        json.dump(all_progress, f, ensure_ascii=False, indent=2)

all_progress = load_progress()

# =========================
# AUDIO (CACHE)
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
# LOGIC
# =========================

def pick_word():
    # Ordenar por score del modo activo y quedarse con el 20% peor (mínimo 5).
    # Dentro de ese grupo, las de menor score tienen más peso.
    words = sorted(base_words.keys(), key=lambda w: scores.get(w, 0))
    pool = words[:max(5, len(words) // 5)]
    weights = [max(1, 3 - scores.get(w, 0)) for w in pool]
    return random.choices(pool, weights=weights, k=1)[0]

def normalize(text):
    return text.lower().strip()

def is_correct(user, correct_list):
    user = normalize(user)

    for correct in correct_list:
        correct = normalize(correct)

        if user == correct:
            return True

        similarity = difflib.SequenceMatcher(None, user, correct).ratio()
        if similarity > 0.8:
            return True

    return False

def get_hint(correct_answers, all_options):
    options = set(correct_answers)

    while len(options) < 3:
        fake = random.choice(all_options)
        options.add(fake)

    options = list(options)
    random.shuffle(options)
    return options

# =========================
# MODE SELECT
# =========================

print("🔥 ENTRENAMIENTO ULTRA PRO 🔥")
print("1. RUSO → ESPAÑOL")
print("2. ESPAÑOL → RUSO")

mode_input = input("Elegí modo (1/2): ")

if mode_input == "1":
    mode = "ru-es"
else:
    mode = "es-ru"

# scores apunta al sub-dict del modo activo;
# las modificaciones se reflejan en all_progress automáticamente
scores = all_progress[mode]

print("q = salir\n")

# =========================
# MAIN LOOP
# =========================

while True:
    word = pick_word()
    translations = base_words[word]
    attempts = 0

    print("\n----------------------")

    if mode == "ru-es":
        print("RUSO → ESPAÑOL")
        print(word)
        play_audio(word)

        correct_answers = translations
        all_options = [t for vals in base_words.values() for t in vals]

    else:
        print("ESPAÑOL → RUSO")
        print(random.choice(translations))

        correct_answers = [word]
        all_options = list(base_words.keys())

    while True:
        user = input("Respuesta: ")

        if user.lower() == "q":
            save_progress()
            print("Progreso guardado 💾")
            exit()

        if not user.strip():
            print("❌ Sin respuesta")
            print("Respuesta correcta:", ", ".join(correct_answers))
            scores[word] -= 1
            if mode == "es-ru":
                print("🔊 Pronunciación:")
                play_audio(word)
            break

        if is_correct(user, correct_answers):
            print("✅ Correcto")

            if mode == "es-ru":
                print(f"✔️ Se escribe: {word}")
                print("🔊 Pronunciación:")
                play_audio(word)

            scores[word] += 1
            break
        else:
            attempts += 1
            scores[word] -= 1
            print("❌ Incorrecto")

            if attempts == 1:
                print("💡 Pista:")
                hint = get_hint(correct_answers, all_options)
                for i, opt in enumerate(hint, 1):
                    print(f"{i}. {opt}")
            else:
                print("Respuesta correcta:", ", ".join(correct_answers))
                if mode == "es-ru":
                    print("🔊 Pronunciación:")
                    play_audio(word)
                break

    print(f"Nivel palabra: {scores[word]}")
    print("----------------------")
    save_progress()