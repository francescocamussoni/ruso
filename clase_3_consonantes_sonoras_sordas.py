import random
import os
import time
import pygame
from gtts import gTTS

# Inicializar audio
pygame.mixer.init()

# Base de datos de palabras
words = {
    "хлеб": {"trans": "pan", "rule": "б → п", "score": 0},
    "гроб": {"trans": "ataúd", "rule": "б → п", "score": 0},
    "зуб": {"trans": "diente", "rule": "б → п", "score": 0},
    "клуб": {"trans": "club", "rule": "б → п", "score": 0},
    "столб": {"trans": "poste", "rule": "б → п", "score": 0},

    "кров": {"trans": "refugio", "rule": "в → ф", "score": 0},
    "лев": {"trans": "león", "rule": "в → ф", "score": 0},
    "зов": {"trans": "llamado", "rule": "в → ф", "score": 0},

    "сад": {"trans": "jardín", "rule": "д → т", "score": 0},
    "мёд": {"trans": "miel", "rule": "д → т", "score": 0},
    "город": {"trans": "ciudad", "rule": "д → т", "score": 0},
    "холод": {"trans": "frío", "rule": "д → т", "score": 0},
    "плод": {"trans": "fruto", "rule": "д → т", "score": 0},

    "глаз": {"trans": "ojo", "rule": "з → с", "score": 0},
    "раз": {"trans": "vez", "rule": "з → с", "score": 0},
    "груз": {"trans": "carga", "rule": "з → с", "score": 0},
    "мороз": {"trans": "helada", "rule": "з → с", "score": 0},

    "друг": {"trans": "amigo", "rule": "г → к", "score": 0},
    "снег": {"trans": "nieve", "rule": "г → к", "score": 0},
    "берег": {"trans": "orilla", "rule": "г → к", "score": 0},
    "враг": {"trans": "enemigo", "rule": "г → к", "score": 0},
    "сапог": {"trans": "bota", "rule": "г → к", "score": 0},
}

# Elegir palabra (prioriza las menos vistas)
def pick_word():
    return min(words, key=lambda w: words[w]["score"] + random.random())

# Audio
def play_audio(word):
    filename = "temp.mp3"

    tts = gTTS(text=word, lang='ru')
    tts.save(filename)

    pygame.mixer.music.load(filename)
    pygame.mixer.music.play()

    while pygame.mixer.music.get_busy():
        time.sleep(0.1)

    pygame.mixer.music.unload()
    os.remove(filename)

# =======================
# MAIN LOOP
# =======================

print("🔥 ENTRENAMIENTO DE PRONUNCIACIÓN RUSA 🔥")
print("Decí la palabra en voz alta antes de escucharla.")
print("ENTER = revelar audio | q = salir")

state = 0
current_word = None

while True:
    cmd = input()

    if cmd.lower() == "q":
        break

    if state == 0:
        current_word = pick_word()
        data = words[current_word]

        print("\nPALABRA:")
        print(f"{current_word} → {data['trans']}")
        print("👉 Decila en voz alta")

        state = 1

    else:
        data = words[current_word]

        print("🔊 Escuchando pronunciación correcta...")
        play_audio(current_word)

        print(f"Regla: {data['rule']}")
        print("-" * 40)

        # aumenta score (ya la viste)
        data["score"] += 1

        state = 0