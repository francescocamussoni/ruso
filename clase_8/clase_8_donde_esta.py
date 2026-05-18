import random
import os
import time
import json
import difflib
import pygame
from gtts import gTTS
import sys as _sys, os as _os
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
from palabras import palabras as _palabras

pygame.mixer.init()
_DIR = os.path.dirname(os.path.abspath(__file__))


SAVE_FILE = os.path.join(_DIR, "donde_esta_progress.json")
AUDIO_FOLDER = os.path.join(_os.path.dirname(_DIR), "audio_cache")

if not os.path.exists(AUDIO_FOLDER):
    os.makedirs(AUDIO_FOLDER)

# =========================
# PALABRAS USABLES
# =========================

# Palabras gramaticales/adverbios que no sirven para "Где ___?"
_EXCLUIR = {"он", "она", "кто", "что", "да", "и", "это",
            "там", "здесь", "тут", "дома", "справа", "слева", "вот"}

words = {w: v[0] for w, v in _palabras.items() if w not in _EXCLUIR}

# =========================
# GÉNERO
# =========================

# Palabras que terminan en -а/-я pero son gramaticalmente masculinas
_MASCULINOS_EXCEPCION = {"папа", "дядя", "Антон", "Иван", "врач",
                         "преподаватель", "директор", "бизнесмен",
                         "господин", "студент", "друг", "брат", "сын"}

def get_gender(word):
    if word in _MASCULINOS_EXCEPCION:
        return "m"
    last = word[-1]
    if last in ("а", "я"):
        return "f"
    elif last in ("о", "е"):
        return "n"
    else:
        return "m"

def pronoun(word):
    return {"m": "он", "f": "она", "n": "оно"}[get_gender(word)]

def possessive(word):
    return {"m": "мой", "f": "моя", "n": "моё"}[get_gender(word)]

def gender_label(word):
    return {"m": "🟦 Masculino (он)", "f": "🟥 Femenino (она)", "n": "🟨 Neutro (оно)"}[get_gender(word)]

# =========================
# PROGRESO
# =========================

def load_progress():
    if os.path.exists(SAVE_FILE):
        with open(SAVE_FILE, "r", encoding="utf-8") as f:
            saved = json.load(f)
        for w in words:
            if w not in saved:
                saved[w] = 0
        return saved
    return {w: 0 for w in words}

def save_progress():
    with open(SAVE_FILE, "w", encoding="utf-8") as f:
        json.dump(scores, f, ensure_ascii=False, indent=2)

scores = load_progress()

# =========================
# AUDIO
# =========================

def play_audio(text):
    safe_name = text.replace("/", "_").replace("?", "").replace(".", "").strip()
    filename = os.path.join(AUDIO_FOLDER, f"{safe_name}.mp3")
    if not os.path.exists(filename):
        print("🔄 Generando audio...")
        tts = gTTS(text=text, lang='ru')
        tts.save(filename)
    pygame.mixer.music.load(filename)
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        time.sleep(0.1)

# =========================
# UTILS
# =========================

def normalize(text):
    return text.lower().strip().rstrip(".")

def is_correct(user, correct):
    u = normalize(user)
    c = normalize(correct)
    if u == c:
        return True
    return difflib.SequenceMatcher(None, u, c).ratio() > 0.85

def pick_word():
    ws = sorted(words.keys(), key=lambda w: scores.get(w, 0))
    pool = ws[:max(5, len(ws) // 5)]
    weights = [max(1, 3 - scores.get(w, 0)) for w in pool]
    return random.choices(pool, weights=weights, k=1)[0]

# =========================
# EJERCICIOS
# =========================

def ejercicio_pronombre(word):
    """Dado el sustantivo, escribí el pronombre que lo reemplaza: он / она / оно"""
    pron = pronoun(word)
    traduccion = words[word]

    print(f"\n📍 Palabra: {word}  [{traduccion}]")
    print(f'   Completá: "Где {word}? — Вот ___."')
    play_audio(word)

    user = input("   он / она / оно: ").strip()
    if user.lower() == "q":
        return "q"

    ok = is_correct(user, pron)
    if ok:
        print("✅ ¡Correcto!")
        scores[word] += 1
    else:
        print(f"❌ Era: {pron}")
        scores[word] -= 1

    print(f'   ✔️  — Где {word}?')
    print(f'      — Вот {pron}.')
    play_audio(f"Где {word}? Вот {pron}.")
    print(f"   {gender_label(word)}")
    return ok


def ejercicio_dialogo_posesivo(word):
    """Диалог completo con posesivo: Где мой/моя/моё [word]? — Вот он/она/оно."""
    pos = possessive(word)
    pron = pronoun(word)
    traduccion = words[word]
    pregunta = f"Где {pos} {word}?"
    respuesta = f"Вот {pron}."

    print(f"\n💬 Diálogo  [{traduccion}]:")
    print(f"   — {pregunta}")
    play_audio(pregunta)
    print(f'   Respondé con "Вот ___."  (podés escribir solo el pronombre)')

    user = input("   Respuesta: ").strip()
    if user.lower() == "q":
        return "q"

    ok = is_correct(user, pron) or is_correct(user, respuesta)
    if ok:
        print("✅ ¡Correcto!")
        scores[word] += 1
    else:
        print(f"❌ Era: {respuesta}")
        scores[word] -= 1

    print(f"   ✔️  — {pregunta}")
    print(f"      — {respuesta}")
    play_audio(respuesta)
    print(f"   {gender_label(word)}")
    return ok


def ejercicio_traducir_dialogo(word):
    """Traducí el diálogo del español al ruso."""
    pron = pronoun(word)
    traduccion = words[word]
    respuesta = f"Вот {pron}."

    print(f"\n🇷🇺 Traducción:")
    print(f"   — ¿Dónde está {traduccion}? [Где {word}?]")
    print(f'   Traducí: "Acá está." → ___')

    user = input("   Respuesta: ").strip()
    if user.lower() == "q":
        return "q"

    ok = is_correct(user, pron) or is_correct(user, respuesta)
    if ok:
        print("✅ ¡Correcto!")
        scores[word] += 1
    else:
        print(f"❌ Era: {respuesta}")
        scores[word] -= 1

    print(f"   ✔️  — Где {word}?")
    print(f"      — {respuesta}")
    play_audio(f"Где {word}? Вот {pron}.")
    print(f"   {gender_label(word)}")
    return ok

# =========================
# MAIN
# =========================

print("=" * 45)
print("  📍  ГДЕ...? — DÓNDE ESTÁ  📍")
print("=" * 45)
print()
print("Modos de ejercicio:")
print("  1. Pronombre     → Где [word]? — Вот ___")
print("  2. Con posesivo  → Где мой/моя/моё [word]? — Вот ___")
print("  3. Traducción    → dado 'acá está [word]', escribís en ruso")
print("  4. Alternado     → mezcla de los 3 modos")
print()
print("  q = salir en cualquier momento")
print()

mode_input = input("Elegí modo (1/2/3/4): ").strip()
if mode_input not in ("1", "2", "3", "4"):
    mode_input = "4"

EJERCICIOS = [ejercicio_pronombre, ejercicio_dialogo_posesivo, ejercicio_traducir_dialogo]

while True:
    word = pick_word()

    if mode_input == "1":
        result = ejercicio_pronombre(word)
    elif mode_input == "2":
        result = ejercicio_dialogo_posesivo(word)
    elif mode_input == "3":
        result = ejercicio_traducir_dialogo(word)
    else:
        result = random.choice(EJERCICIOS)(word)

    if result == "q":
        save_progress()
        print("\nProgreso guardado 💾")
        break

    print(f"   Nivel: {scores[word]}")
    print("-" * 45)
    save_progress()
