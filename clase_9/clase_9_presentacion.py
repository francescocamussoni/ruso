import random
import os
import time
import difflib
import pygame
from gtts import gTTS

pygame.mixer.init()
_DIR = os.path.dirname(os.path.abspath(__file__))


AUDIO_FOLDER = os.path.join(_os.path.dirname(_DIR), "audio_cache")
if not os.path.exists(AUDIO_FOLDER):
    os.makedirs(AUDIO_FOLDER)

# =========================
# DATOS DEL DIÁLOGO
# =========================

NOMBRES_M = ["Антон", "Иван", "Андрей", "Игорь", "Сергей", "Борис", "Виктор"]
NOMBRES_F = ["Анна", "Ира", "Марина", "Наташа", "Ольга", "Елена", "Татьяна"]

APELLIDOS = ["Петров", "Иванов", "Смирнов", "Попов", "Козлов"]

# (palabra_rusa, género_gramatical, traducción)
PROFESIONES = [
    ("врач",           "m", "médico/a"),
    ("инженер",        "m", "ingeniero/a"),
    ("директор",       "m", "director/a"),
    ("студент",        "m", "estudiante (m)"),
    ("студентка",      "f", "estudiante (f)"),
    ("бизнесмен",      "m", "empresario"),
    ("преподаватель",  "m", "profesor/a"),
]

# (palabra, género_gramatical, traducción)
RELACIONES = [
    ("брат",     "m", "hermano"),
    ("сестра",   "f", "hermana"),
    ("друг",     "m", "amigo"),
    ("подруга",  "f", "amiga"),
    ("папа",     "m", "papá"),
    ("мама",     "f", "mamá"),
    ("дядя",     "m", "tío"),
    ("дедушка",  "m", "abuelo"),
    ("бабушка",  "f", "abuela"),
    ("сын",      "m", "hijo"),
]

def pron_posesivo(gen):
    return {"m": "мой", "f": "моя", "n": "моё"}[gen]

def pron_persona(gen):
    return {"m": "он", "f": "она"}[gen]

def pron_genitivo(gen):
    """его / её para 'Как его/её зовут?'"""
    return {"m": "его", "f": "её"}[gen]

# =========================
# AUDIO
# =========================

def play_audio(text):
    safe = text.replace("?", "").replace(".", "").replace(",", "").replace("!", "").strip()[:60]
    filename = os.path.join(AUDIO_FOLDER, f"pres_{safe}.mp3")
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

def norm(text):
    return text.lower().strip().rstrip(".").rstrip("?").rstrip("!")

def ok(user, correct):
    u, c = norm(user), norm(correct)
    if u == c:
        return True
    return difflib.SequenceMatcher(None, u, c).ratio() > 0.82

def ask(prompt, correct, hint=None):
    """Pregunta al usuario, evalúa y devuelve True/False/'q'."""
    user = input(prompt).strip()
    if user.lower() == "q":
        return "q"
    if ok(user, correct):
        print("  ✅ ¡Correcto!")
        return True
    else:
        msg = f"  ❌ Era: «{correct}»"
        if hint:
            msg += f"  ({hint})"
        print(msg)
        return False

def separador():
    print("-" * 52)

# =========================
# EJERCICIOS
# =========================

def ej_hueco_zonut():
    """Меня/Его/Её ___ [NAME] → зовут"""
    gen = random.choice(["m", "f"])
    name = random.choice(NOMBRES_M if gen == "m" else NOMBRES_F)
    pron = random.choice(["Меня", pron_genitivo(gen).capitalize()])
    print(f'\n📝 Completá:  "{pron} ___ {name}."')
    r = ask("  Respuesta: ", "зовут", "siempre se usa зовут con nombres")
    if r == "q": return "q"
    print(f'  ✔️  "{pron} зовут {name}."')
    play_audio(f"{pron} зовут {name}.")
    return r


def ej_hueco_ego_ee():
    """Как ___ зовут? según el género de la persona"""
    gen = random.choice(["m", "f"])
    name = random.choice(NOMBRES_M if gen == "m" else NOMBRES_F)
    pronoun = pron_genitivo(gen)
    trad = "él" if gen == "m" else "ella"
    print(f'\n📝 Preguntás el nombre de {name} ({trad}):')
    print(f'  "Как ___ зовут?"')
    r = ask("  его / её: ", pronoun)
    if r == "q": return "q"
    print(f'  ✔️  "Как {pronoun} зовут? — {pronoun.capitalize()} зовут {name}."')
    play_audio(f"Как {pronoun} зовут? {pronoun.capitalize()} зовут {name}.")
    return r


def ej_hueco_posesivo():
    """Это ___ [relación] → мой / моя"""
    rel, gen, trad = random.choice(RELACIONES)
    pos = pron_posesivo(gen)
    print(f'\n📝 Completá:  "Это ___ {rel}."  [{trad}]')
    r = ask("  мой / моя / моё: ", pos)
    if r == "q": return "q"
    print(f'  ✔️  "Это {pos} {rel}."')
    play_audio(f"Это {pos} {rel}.")
    return r


def ej_hueco_kto():
    """Кто он/она? — Он/Она [profesión]"""
    prof, gen, trad = random.choice(PROFESIONES)
    pron = pron_persona(gen)
    name = random.choice(NOMBRES_M if gen == "m" else NOMBRES_F)
    print(f'\n📝 {name} es {trad}. Completá:')
    print(f'  "Кто {pron}? — {pron.capitalize()} ___."')
    r = ask("  Profesión: ", prof, trad)
    if r == "q": return "q"
    print(f'  ✔️  "Кто {pron}? — {pron.capitalize()} {prof}."')
    play_audio(f"Кто {pron}? {pron.capitalize()} {prof}.")
    return r


def ej_dialogo_conocerse():
    """
    Diálogo completo tipo: Как вас зовут? / Меня зовут X. / Очень приятно.
    El script hace una parte, el estudiante completa la suya.
    """
    name_a = random.choice(NOMBRES_M + NOMBRES_F)
    name_b = random.choice(NOMBRES_M + NOMBRES_F)
    while name_b == name_a:
        name_b = random.choice(NOMBRES_M + NOMBRES_F)

    print(f'\n💬 Diálogo — Conocerse')
    print(f'  (Vos sos {name_a}, la otra persona es {name_b})')
    print()

    # Línea 1: el script pregunta
    linea1 = "Как вас зовут?"
    print(f'  — {linea1}')
    play_audio(linea1)

    # Línea 2: estudiante responde con su nombre
    respuesta2 = f"Меня зовут {name_a}. А вас?"
    r = ask(f'  — (vos, {name_a}): ', respuesta2)
    if r == "q": return "q"
    print(f'  ✔️  "{respuesta2}"')

    # Línea 3: el script da su nombre
    linea3 = f"А меня {name_b}."
    print(f'  — {linea3}')
    play_audio(linea3)

    # Línea 4: estudiante dice "Очень приятно"
    r = ask('  — (vos): ', "Очень приятно.", "frase fija de cortesía")
    if r == "q": return "q"
    print('  ✔️  "Очень приятно."')
    play_audio("Очень приятно.")
    return r


def ej_dialogo_presentar_tercero():
    """
    Кто это? — Это моя сестра. / Как её зовут? / Она студентка.
    """
    rel, gen_rel, trad_rel = random.choice(RELACIONES)
    name = random.choice(NOMBRES_M if gen_rel == "m" else NOMBRES_F)
    prof, gen_prof, trad_prof = random.choice(PROFESIONES)
    # Forzar que la profesión coincida con el género de la relación
    profs_gen = [p for p in PROFESIONES if p[1] == gen_rel]
    if profs_gen:
        prof, gen_prof, trad_prof = random.choice(profs_gen)

    pos     = pron_posesivo(gen_rel)
    pron_g  = pron_genitivo(gen_rel)
    pron_p  = pron_persona(gen_rel)

    print(f'\n💬 Diálogo — Presentar a alguien')
    print(f'  (Presentás a {name}, tu {trad_rel})')
    print()

    # 1: el script pregunta
    linea1 = "Кто это?"
    print(f'  — {linea1}')
    play_audio(linea1)

    # 2: estudiante responde "Это мой/моя [rel]."
    resp2 = f"Это {pos} {rel}."
    r = ask(f'  — (vos): ', resp2)
    if r == "q": return "q"
    print(f'  ✔️  "{resp2}"')

    # 3: el script pregunta el nombre
    linea3 = f"Как {pron_g} зовут?"
    print(f'  — {linea3}')
    play_audio(linea3)

    # 4: estudiante da el nombre
    resp4 = f"{pron_g.capitalize()} зовут {name}."
    r = ask(f'  — (vos): ', resp4)
    if r == "q": return "q"
    print(f'  ✔️  "{resp4}"')

    # 5: el script pregunta la profesión
    linea5 = f"Кто {pron_p}?"
    print(f'  — {linea5}')
    play_audio(linea5)

    # 6: estudiante da la profesión
    resp6 = f"{pron_p.capitalize()} {prof}."
    r = ask(f'  — (vos): ', resp6, trad_prof)
    if r == "q": return "q"
    print(f'  ✔️  "{resp6}"')

    full = f"{resp2} {resp4} {pron_p.capitalize()} {prof}."
    play_audio(full)
    return r


def ej_dialogo_formal():
    """
    Как вас зовут? — Меня зовут X. Моя фамилия Y. — Кто вы? — Я [profesión].
    """
    gen   = random.choice(["m", "f"])
    name  = random.choice(NOMBRES_M if gen == "m" else NOMBRES_F)
    apell = random.choice(APELLIDOS)
    prof, gen_prof, trad_prof = random.choice(
        [p for p in PROFESIONES if p[1] == gen] or PROFESIONES
    )

    print(f'\n💬 Diálogo — Presentación formal')
    print(f'  (Vos sos {name} {apell}, {trad_prof})')
    print()

    linea1 = "Как вас зовут?"
    print(f'  — {linea1}')
    play_audio(linea1)

    resp2 = f"Меня зовут {name}. Моя фамилия {apell}."
    r = ask(f'  — (vos): ', resp2)
    if r == "q": return "q"
    print(f'  ✔️  "{resp2}"')

    linea3 = "Кто вы?"
    print(f'  — {linea3}')
    play_audio(linea3)

    resp4 = f"Я {prof}."
    r = ask(f'  — (vos): ', resp4, trad_prof)
    if r == "q": return "q"
    print(f'  ✔️  "{resp4}"')
    play_audio(resp4)
    return r

# =========================
# MAIN
# =========================

HUECOS = [
    ej_hueco_zonut,
    ej_hueco_ego_ee,
    ej_hueco_posesivo,
    ej_hueco_kto,
]

DIALOGOS = [
    ej_dialogo_conocerse,
    ej_dialogo_presentar_tercero,
    ej_dialogo_formal,
]

print("=" * 52)
print("  🤝  КАК ВАС ЗОВУТ?  —  PRESENTACIONES  🤝")
print("=" * 52)
print()
print("Diálogos del libro:")
print("  1)  Как вас зовут? / Меня зовут X. А вас? / Очень приятно.")
print("  2)  Кто это? / Это моя сестра. / Как её зовут?")
print("  3)  Меня зовут X. Моя фамилия Y. / Я бизнесмен.")
print()
print("Modos:")
print("  1. Huecos rápidos  → completá una palabra clave")
print("  2. Diálogos        → jugás un rol en un diálogo completo")
print("  3. Alternado       → mezcla de ambos")
print()
print("  q = salir en cualquier momento")
print()

mode_input = input("Elegí modo (1/2/3): ").strip()
if mode_input not in ("1", "2", "3"):
    mode_input = "3"

while True:
    separador()

    if mode_input == "1":
        result = random.choice(HUECOS)()
    elif mode_input == "2":
        result = random.choice(DIALOGOS)()
    else:
        pool = HUECOS + DIALOGOS
        result = random.choice(pool)()

    if result == "q":
        print("\n¡Hasta pronto! До свидания! 👋")
        break

    separador()
