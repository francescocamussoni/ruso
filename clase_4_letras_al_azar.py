import random

# Diccionario con letras, nombre y pronunciación aproximada al español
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

print("Presiona ENTER para avanzar. Escribe 'q' para salir.")

state = 0
current_letter = None

while True:
    user_input = input()

    if user_input.lower() == "q":
        print("Saliendo...")
        break

    if state == 0:
        current_letter = random.choice(list(letters.keys()))
        print("\nLETRA:")
        print(f"{current_letter} {current_letter.lower()}")
        state = 1
    else:
        name, pron = letters[current_letter]
        print(f"Nombre: {name}")
        print(f"Pronunciación aproximada: {pron}")
        print("-" * 20)
        state = 0