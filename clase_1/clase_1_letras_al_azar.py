import random
import json
import os
import difflib

_DIR = os.path.dirname(os.path.abspath(__file__))
SAVE_FILE = os.path.join(_DIR, "letras_progress.json")

letters = {
    "А": ("A", "a"),
    "Б": ("Bé", "b, como la b"),
    "В": ("Vé", "v, como se deberia pronunciar la v"),
    "Г": ("Gé", "g, guerra, gato"),
    "Д": ("Dé", "d"),
    "Е": ("Ié", "ye, como hiena"),
    "Ё": ("Ió", "y, como yodo, iodo"),
    "Ж": ("Zhé", "zh, como j francesa, o lluvia en cordobés"),
    "З": ("Ze", "z, como zoo"),
    "И": ("I", "i"),
    "Й": ("Ii corta (krátkoie)", "y breve, como hoy"),
    "К": ("Ká", "k"),
    "Л": ("Él", "l"),
    "М": ("Ém", "m"),
    "Н": ("Én", "n"),
    "О": ("O", "o"),
    "П": ("Pé", "p"),
    "Р": ("Ér", "r como aro, una sola r"),
    "С": ("És", "s"),
    "Т": ("Té", "t"),
    "У": ("U", "u"),
    "Ф": ("Éf", "f"),
    "Х": ("Já", "j fuerte"),
    "Ц": ("Tsé", "ts"),
    "Ч": ("Chá", "ch, chico pero mas suave"),
    "Ш": ("Shá", "sh, mas suave que nuestro sh"),
    "Щ": ("Shchá", "shch, sh, como nuestro sh"),
    "Ъ": ("Signo duro (tviórdyi znak)", "sin sonido"),
    "Ы": ("I*", "i gutural"),
    "Ь": ("Signo blando (miájkij znak)", "suaviza consonante"),
    "Э": ("E", "e"),
    "Ю": ("iiú", "yu"),
    "Я": ("iiá", "ya"),
}


def load_progress():
    if os.path.exists(SAVE_FILE):
        with open(SAVE_FILE, encoding="utf-8") as f:
            saved = json.load(f)
        for k in letters:
            saved.setdefault(k, 0)
        return saved
    return {k: 0 for k in letters}


def save_progress(scores):
    with open(SAVE_FILE, "w", encoding="utf-8") as f:
        json.dump(scores, f, ensure_ascii=False, indent=2)


def is_correct(user, correct):
    user = user.lower().strip()
    correct = correct.lower().strip()
    if user == correct:
        return True
    return difflib.SequenceMatcher(None, user, correct).ratio() > 0.75


def pick_letter(scores):
    return min(letters, key=lambda k: scores[k] + random.random() * 0.5)


scores = load_progress()

print("Escribí el NOMBRE de la letra. 'q' para salir.\n")

while True:
    letter = pick_letter(scores)
    name, pron = letters[letter]

    print(f"\nLETRA:  {letter} {letter.lower()}")
    user = input("Nombre: ").strip()

    if user.lower() == "q":
        save_progress(scores)
        print("Progreso guardado 💾")
        break

    if is_correct(user, name):
        print(f"✅ Correcto — {name}")
        scores[letter] += 1
    else:
        print(f"❌ Incorrecto — era: {name}")
        scores[letter] -= 1

    print(f"   Pronunciación: {pron}")
    print(f"   Nivel {letter}: {scores[letter]}")
    print("-" * 30)
    save_progress(scores)
