import random
import os
import time
import json
import pygame
from gtts import gTTS
import difflib

pygame.mixer.init()

SAVE_FILE = "progress.json"
AUDIO_FOLDER = "audio_cache"

if not os.path.exists(AUDIO_FOLDER):
    os.makedirs(AUDIO_FOLDER)

# =========================
# DATA BASE
# =========================

base_words = {
    "дом": ["casa"],
    "Антон": ["anton"],
    "мама": ["mama"],
    "Иван": ["ivan"],
    "папа": ["papa"],
    "Анна": ["anna"],
    "банан": ["banana"],
    "комната": ["habitacion"],
    "кот": ["gato"],
    "сок": ["jugo"],
    "суп": ["sopa"],
    "сумка": ["bolsa"],
    "стакан": ["vaso"],
    "сын": ["hijo"],
    "мост": ["puente"],
    "буква": ["letra"],
    "звук": ["sonido"],
    "зонт": ["paraguas"],
    "парк": ["parque"],
    "рыба": ["pez"],
    "голова": ["cabeza"],
    "вода": ["agua"],
    "вопрос": ["pregunta"],
    "город": ["ciudad"],
    "доска": ["pizarron"],
    "дорога": ["camino"],
    "масло": ["manteca"],
    "молоко": ["leche"],
    "нога": ["pierna"],
    "окно": ["ventana"],
    "открытка": ["postal"],
    "он": ["el"],
    "она": ["ella"],
    "паспорт": ["pasaporte"],
    "подруга": ["novia"],
    "слово": ["palabra"],
    "собака": ["perro"],
    "брат": ["hermano"],
    "сыр": ["queso"],
    "друг": ["amigo"],
    "рука": ["mano"],
    "торт": ["torta", "pastel"],
    "карта": ["mapa"],
    "урок": ["leccion"],
    "марка": ["marca"],
    "страна": ["pais"],
    "Ира": ["ira"],
    "глаз": ["ojo"],
    "стол": ["mesa"],
    "лампа": ["lampara"],
    "стул": ["silla"],
    "полка": ["estante"],
    "карандаш": ["lapiz"],
    "рубашка": ["camisa"],
    "шапка": ["gorro"],
    "шарф": ["bufanda"],
    "шкаф": ["armario"],
    "школа": ["escuela"],
}

# =========================
# LOAD / SAVE
# =========================

def load_progress():
    if os.path.exists(SAVE_FILE):
        with open(SAVE_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    else:
        return {w: 0 for w in base_words}

def save_progress(progress):
    with open(SAVE_FILE, "w", encoding="utf-8") as f:
        json.dump(progress, f, ensure_ascii=False, indent=2)

scores = load_progress()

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
    return min(base_words, key=lambda w: scores[w] + random.random())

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
            save_progress(scores)
            print("Progreso guardado 💾")
            exit()

        if is_correct(user, correct_answers):
            print("✅ Correcto")

            # 🔥 NUEVO: SIEMPRE mostrar palabra real en ruso
            if mode == "es-ru":
                print(f"✔️ Se escribe: {word}")
                print("🔊 Pronunciación:")
                play_audio(word)

            scores[word] += 1
            break
        else:
            attempts += 1
            print("❌ Incorrecto")

            if attempts == 1:
                print("💡 Pista:")
                hint = get_hint(correct_answers, all_options)
                for i, opt in enumerate(hint, 1):
                    print(f"{i}. {opt}")
            else:
                print("Respuesta correcta:", ", ".join(correct_answers))
                scores[word] -= 1

                if mode == "es-ru":
                    print("🔊 Pronunciación:")
                    play_audio(word)

                break

    print(f"Nivel palabra: {scores[word]}")
    print("----------------------")