import random
import difflib
import json
import os
import time
import pygame
from gtts import gTTS

pygame.mixer.init()

SAVE_FILE = "gender_progress.json"
AUDIO_FOLDER = "audio_cache_sentences"

if not os.path.exists(AUDIO_FOLDER):
    os.makedirs(AUDIO_FOLDER)

# =========================
# BASE DE PALABRAS + TRADUCCIÓN
# =========================

words = {
    # masculinas
    "дом": "casa",
    "кот": "gato",
    "сок": "jugo",
    "суп": "sopa",
    "стакан": "vaso",
    "мост": "puente",
    "банан": "banana",
    "город": "ciudad",
    "паспорт": "pasaporte",
    "брат": "hermano",
    "сыр": "queso",
    "друг": "amigo",
    "стол": "mesa",
    "карандаш": "lapiz",
    "шкаф": "armario",

    # femeninas
    "мама": "mamá",
    "Анна": "Anna",
    "комната": "habitación",
    "сумка": "bolsa",
    "вода": "agua",
    "дорога": "camino",
    "нога": "pierna",
    "лампа": "lámpara",
    "школа": "escuela",

    # neutras
    "окно": "ventana",
    "молоко": "leche",
    "море": "mar",
    "поле": "campo",
    "пиво": "cerveza",
    "яблоко": "manzana",
    "слово": "palabra",
    "место": "lugar",
    "время": "tiempo",
    "дело": "asunto",
    "задание": "tarea"
}

# =========================
# LOAD / SAVE
# =========================

def load_progress():
    if os.path.exists(SAVE_FILE):
        with open(SAVE_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    else:
        return {w: 0 for w in words}

def save_progress(progress):
    with open(SAVE_FILE, "w", encoding="utf-8") as f:
        json.dump(progress, f, ensure_ascii=False, indent=2)

scores = load_progress()

# =========================
# AUDIO
# =========================

def play_audio(text):
    filename = os.path.join(AUDIO_FOLDER, f"{text}.mp3")

    if not os.path.exists(filename):
        print("🔄 Generando audio...")
        tts = gTTS(text=text, lang='ru')
        tts.save(filename)

    pygame.mixer.music.load(filename)
    pygame.mixer.music.play()

    while pygame.mixer.music.get_busy():
        time.sleep(0.1)

# =========================
# GÉNERO
# =========================

def get_gender(word):
    last = word[-1]

    if last in ["а", "я"]:
        return "f"
    elif last in ["о", "е"]:
        return "n"
    else:
        return "m"

def build_sentence(word):
    gender = get_gender(word)

    if gender == "m":
        return "он мой " + word, f"él es mi {words[word]}"
    elif gender == "f":
        return "она моя " + word, f"ella es mi {words[word]}"
    else:
        return "оно моё " + word, f"eso es mi {words[word]}"

# =========================
# UTILS
# =========================

def normalize(text):
    return text.lower().strip()

def is_correct(user, correct):
    user = normalize(user)
    correct = normalize(correct)

    if user == correct:
        return True

    similarity = difflib.SequenceMatcher(None, user, correct).ratio()
    return similarity > 0.8

def pick_word():
    return min(words.keys(), key=lambda w: scores[w] + random.random())

# =========================
# GAME
# =========================

print("🔥 JUEGO DE GÉNERO PRO 🔥")
print("Escribí: он/она/оно + мой/моя/моё + palabra")
print("q = salir\n")

while True:
    word = pick_word()
    correct_sentence, translation = build_sentence(word)
    gender = get_gender(word)

    print("\n----------------------")
    print("Palabra:", word)

    user = input("Respuesta: ")

    if user.lower() == "q":
        save_progress(scores)
        print("Progreso guardado 💾")
        break

    if is_correct(user, correct_sentence):
        print("✅ Correcto")
        scores[word] += 1

        print("🔊 Escuchá:")
        play_audio(correct_sentence)

    else:
        print("❌ Incorrecto")
        scores[word] -= 1

    # SIEMPRE mostrar correcta + traducción
    print("✔️ Correcto:", correct_sentence)
    print("🇪🇸 Traducción:", translation)

    if gender == "m":
        print("🟦 Masculino")
    elif gender == "f":
        print("🟥 Femenino")
    else:
        print("🟨 Neutro")

    print(f"Nivel palabra: {scores[word]}")
    print("----------------------")