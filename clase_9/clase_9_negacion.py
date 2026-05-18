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


SAVE_FILE = os.path.join(_DIR, "negacion_progress.json")
AUDIO_FOLDER = os.path.join(_os.path.dirname(_DIR), "audio_cache")

if not os.path.exists(AUDIO_FOLDER):
    os.makedirs(AUDIO_FOLDER)

# =========================
# PALABRAS
# =========================

# Excluimos adverbios, pronombres y palabras sueltas que no encajan en "Это X?"
_EXCLUIR = {
    "он", "она", "кто", "что", "да", "и", "это",
    "там", "здесь", "тут", "дома", "справа", "слева", "вот",
    # nombres propios de personas (no aplican para "Это X?")
    "Антон", "Иван", "Анна", "Ира",
}

words = {w: v[0] for w, v in _palabras.items() if w not in _EXCLUIR}
word_list = list(words.keys())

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
    safe = text.replace("?", "").replace(".", "").replace(",", "").strip()
    filename = os.path.join(AUDIO_FOLDER, f"neg_{safe}.mp3")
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

def similarity(a, b):
    return difflib.SequenceMatcher(None, normalize(a), normalize(b)).ratio()

def contains_all(user, *parts):
    u = normalize(user)
    return all(normalize(p) in u for p in parts)

def pick_word():
    ws = sorted(words.keys(), key=lambda w: scores.get(w, 0))
    pool = ws[:max(6, len(ws) // 5)]
    weights = [max(1, 3 - scores.get(w, 0)) for w in pool]
    return random.choices(pool, weights=weights, k=1)[0]

def pick_other(word):
    others = [w for w in word_list if w != word]
    return random.choice(others)

# =========================
# EJERCICIOS
# =========================

def ejercicio_negar_esto(word_a, word_b):
    """
    Modelo: Это карандаш? (ручка) → Нет, это не карандаш, это ручка.
    El estudiante escribe la oración negativa completa.
    """
    correcta = f"Нет, это не {word_a}, это {word_b}."
    trad_a = words[word_a]
    trad_b = words[word_b]

    print(f"\n❓ Это {word_a}? ({word_b})")
    print(f"   [{trad_a}] → [{trad_b}]")
    play_audio(f"Это {word_a}?")
    print(f'   Respondé negativamente con "{word_b}"')

    user = input("   Respuesta: ").strip()
    if user.lower() == "q":
        return "q"

    # Evaluar: debe contener "нет", "не", word_a y word_b
    ok = (
        contains_all(user, "нет", "не", word_a, word_b)
        or similarity(user, correcta) > 0.80
    )

    if ok:
        print("✅ ¡Correcto!")
        scores[word_a] += 1
        scores[word_b] += 1
    else:
        print("❌ Incorrecto")
        scores[word_a] -= 1

    print(f"   ✔️  {correcta}")
    play_audio(correcta)
    return ok


def ejercicio_completar_ne(word_a, word_b):
    """
    Se muestra "Нет, это ___ карандаш, это ручка." → студент escribe "не"
    Foco en la posición de «не» dentro de la oración.
    """
    correcta = f"Нет, это не {word_a}, это {word_b}."
    trad_a = words[word_a]
    trad_b = words[word_b]

    print(f"\n✏️  Completá el hueco:")
    print(f"   Это {word_a}? ({word_b})   [{trad_a}] → [{trad_b}]")
    print(f'   "Нет, это ___ {word_a}, это {word_b}."')

    user = input("   Completá con una palabra: ").strip()
    if user.lower() == "q":
        return "q"

    ok = normalize(user) == "не"
    if ok:
        print("✅ ¡Correcto! La negación va justo antes del sustantivo.")
        scores[word_a] += 1
        scores[word_b] += 1
    else:
        print('❌ Era: "не"  — en ruso la negación va antes de lo que negás.')
        scores[word_a] -= 1

    print(f"   ✔️  {correcta}")
    play_audio(correcta)
    return ok


def ejercicio_verdadero_falso(word_a, word_b):
    """
    Muestra una afirmación y el estudiante decide si es correcta o no.
    Si no, debe dar la negación.
    """
    # Mitad de las veces la afirmación ES correcta (para no volverlo mecánico)
    es_correcto = random.random() < 0.4
    if es_correcto:
        afirmacion = f"Это {word_a}."
        respuesta_esperada = "да"
        trad = words[word_a]
    else:
        afirmacion = f"Это {word_a}."   # en realidad es word_b
        respuesta_esperada = f"Нет, это не {word_a}, это {word_b}."
        trad = words[word_b]

    trad_a = words[word_a]
    trad_b = words[word_b]
    print(f"\n🔎 ¿Es correcto?")
    print(f"   {afirmacion}  [{trad_a}]")
    if not es_correcto:
        print(f"   (en realidad es: {word_b} [{trad_b}])")
    play_audio(afirmacion)
    print("   Respondé: «да» o «Нет, это не X, это Y.»")

    user = input("   Respuesta: ").strip()
    if user.lower() == "q":
        return "q"

    if es_correcto:
        ok = normalize(user) in ("да", "да.")
    else:
        ok = (
            contains_all(user, "нет", "не", word_a, word_b)
            or similarity(user, respuesta_esperada) > 0.80
        )

    if ok:
        print("✅ ¡Correcto!")
        scores[word_a] += 1
        scores[word_b] += 1
    else:
        print(f"❌ Era: {respuesta_esperada}")
        scores[word_a] -= 1

    if not es_correcto:
        play_audio(respuesta_esperada)
        print(f"   ✔️  {respuesta_esperada}")
    return ok

# =========================
# MAIN
# =========================

print("=" * 50)
print("  ❌  НЕТ, ЭТО НЕ...  —  NEGACIÓN  ❌")
print("=" * 50)
print()
print("Modelo del libro:")
print("  Это ресторан? (кафе)")
print("  → Нет, это не ресторан, это кафе.")
print()
print("Modos:")
print("  1. Oración completa  → escribís toda la negación")
print("  2. Completá «не»     → completás solo el hueco")
print("  3. ¿Correcto o no?   → decidís y corregís si es falso")
print("  4. Alternado         → mezcla de los 3")
print()
print("  q = salir")
print()

mode_input = input("Elegí modo (1/2/3/4): ").strip()
if mode_input not in ("1", "2", "3", "4"):
    mode_input = "4"

EJERCICIOS = [ejercicio_negar_esto, ejercicio_completar_ne, ejercicio_verdadero_falso]

while True:
    word_a = pick_word()
    word_b = pick_other(word_a)

    if mode_input == "1":
        result = ejercicio_negar_esto(word_a, word_b)
    elif mode_input == "2":
        result = ejercicio_completar_ne(word_a, word_b)
    elif mode_input == "3":
        result = ejercicio_verdadero_falso(word_a, word_b)
    else:
        result = random.choice(EJERCICIOS)(word_a, word_b)

    if result == "q":
        save_progress()
        print("\nProgreso guardado 💾")
        break

    print(f"   Nivel {word_a}: {scores[word_a]}")
    print("-" * 50)
    save_progress()
