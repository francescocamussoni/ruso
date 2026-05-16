# =========================
# VOCABULARIO CENTRALIZADO
# =========================
# Formato: { "ruso": ["traduccion1", "traduccion2", ...] }
# Agregar palabras nuevas acá para que queden disponibles en todos los ejercicios.

palabras = {
    # --- relaciones y roles ---
    "муж":        ["esposo", "marido"],
    "жена":       ["esposa"],
    "инженер":    ["ingeniero"],
    "студентка":  ["estudiante"],

    # --- expresiones de presentación ---
    "приятно":    ["agradable", "con gusto"],

    # --- personas y nombres ---
    "Антон":          ["anton"],
    "Иван":           ["ivan"],
    "Анна":           ["anna"],
    "Ира":            ["ira"],
    "мама":           ["mamá", "mama"],
    "папа":           ["papá", "papa"],
    "подруга":        ["novia"],
    "брат":           ["hermano"],
    "сестра":         ["hermana"],
    "друг":           ["amigo"],
    "сын":            ["hijo"],
    "врач":           ["médico", "medico"],
    "бабушка":        ["abuela"],
    "дедушка":        ["abuelo"],
    "дядя":           ["tío", "tio"],
    "мальчик":        ["chico", "niño", "nino"],
    "девочка":        ["chica", "niña", "nina"],
    "девушка":        ["chica joven", "señorita", "muchacha"],
    "студент":        ["estudiante"],
    "преподаватель":  ["profesor"],
    "директор":       ["director"],
    "бизнесмен":      ["empresario"],
    "господин":       ["señor", "senor"],
    "госпожа":        ["señora", "senora"],
    "он":             ["él", "el"],
    "она":            ["ella"],

    # --- hogar y mobiliario ---
    "дом":      ["casa"],
    "комната":  ["habitación", "habitacion"],
    "квартира": ["departamento", "apartamento"],
    "окно":     ["ventana"],
    "этаж":     ["piso", "planta"],
    "стол":     ["mesa"],
    "стул":     ["silla"],
    "кресло":   ["sillón", "sillon"],
    "полка":    ["estante"],
    "лампа":    ["lámpara", "lampara"],
    "шкаф":     ["armario"],
    "зеркало":  ["espejo"],
    "доска":    ["pizarrón", "pizarron"],
    "чашка":    ["taza"],
    "тарелка":  ["plato"],
    "ложка":    ["cuchara"],
    "вилка":    ["tenedor"],
    "нож":      ["cuchillo"],

    # --- locales y sitios ---
    "кафе":       ["café", "cafe"],

    # --- ciudad y lugares ---
    "город":          ["ciudad"],
    "здание":         ["edificio"],
    "парк":           ["parque"],
    "школа":          ["escuela"],
    "университет":    ["universidad"],
    "музей":          ["museo"],
    "ресторан":       ["restaurante"],
    "театр":          ["teatro"],
    "магазин":        ["tienda", "almacén", "almacen"],
    "деревня":        ["pueblo", "aldea"],
    "мост":           ["puente"],
    "дорога":         ["camino"],
    "страна":         ["país", "pais"],
    "Россия":         ["Rusia", "rusia"],
    "Франция":        ["Francia", "francia"],
    "Аргентина":      ["Argentina", "argentina"],
    "Москва":         ["moscú", "moscu"],
    "Новгород":       ["Novgorod", "novgorod"],
    "Париж":          ["París", "paris"],
    "Росарио":        ["Rosario", "rosario"],
    "почта":          ["correo"],

    # --- adverbios de lugar ---
    "там":     ["allá", "allí", "alla", "alli"],
    "здесь":   ["acá", "aquí", "aca", "aqui"],
    "тут":     ["acá", "aquí", "aca", "aqui"],
    "дома":    ["en casa"],
    "справа":  ["a la derecha"],
    "слева":   ["a la izquierda"],
    "вот":     ["acá está", "aquí está", "aca esta", "aqui esta"],

    # --- transporte ---
    "автобус":    ["autobús", "autobus"],
    "машина":     ["auto", "carro", "máquina"],
    "велосипед":  ["bicicleta"],

    # --- comida y bebida ---
    "водка":    ["vodka"],
    "банан":    ["banana"],
    "мясо":     ["carne"],
    "сок":      ["jugo"],
    "суп":      ["sopa"],
    "сыр":      ["queso"],
    "масло":    ["manteca"],
    "молоко":   ["leche"],
    "торт":     ["torta", "pastel"],
    "пиво":     ["cerveza"],
    "яблоко":   ["manzana"],

    # --- animales ---
    "кот":      ["gato"],
    "рыба":     ["pez"],
    "собака":   ["perro"],

    # --- cuerpo ---
    "живот":    ["barriga", "estómago"],
    "голова":   ["cabeza"],
    "нога":     ["pierna"],
    "рука":     ["mano"],
    "глаз":     ["ojo"],

    # --- ropa y accesorios ---
    "рубашка":  ["camisa"],
    "шапка":    ["gorro"],
    "шарф":     ["bufanda"],
    "пальто":   ["abrigo"],
    "кепка":    ["gorra"],
    "шляпа":    ["sombrero"],
    "бейсболка":["gorra de béisbol", "gorra de beisbol"],

    # --- objetos cotidianos ---
    "сумка":    ["bolsa"],
    "стакан":   ["vaso"],
    "паспорт":  ["pasaporte"],
    "виза":     ["visa"],
    "конверт":  ["sobre"],
    "письмо":   ["carta"],
    "билет":    ["boleto", "entrada"],
    "газета":   ["diario", "periódico", "periodico"],
    "книга":    ["libro"],
    "телефон":  ["teléfono", "telefono"],
    "телевизор":["televisor"],
    "фильм":    ["película", "pelicula"],
    "карта":    ["mapa"],
    "карандаш": ["lápiz", "lapiz"],
    "ручка":    ["lápicera", "lapicera", "bolígrafo"],
    "открытка": ["postal"],
    "зонт":     ["paraguas"],
    "марка":    ["marca"],
    "журнал":   ["revista"],
    "бумага":   ["papel"],

    # --- idioma y estudio ---
    "буква":        ["letra"],
    "звук":         ["sonido"],
    "слово":        ["palabra"],
    "вопрос":       ["pregunta"],
    "урок":         ["lección", "leccion"],
    "задание":      ["tarea"],
    "ошибка":       ["error"],
    "грамматика":   ["gramática", "gramatica"],
    "диктант":      ["dictado"],
    "упражнение":   ["ejercicio"],
    "учебник":      ["libro de texto"],

    # --- naturaleza y otros ---
    "вода":     ["agua"],
    "море":     ["mar"],
    "поле":     ["campo"],
    "река":     ["río", "rio"],
    "Нева":     ["Neva"],
    "Волга":    ["Volga"],

    # --- abstractos ---
    "место":    ["lugar"],
    "время":    ["tiempo"],
    "дело":     ["asunto"],
    "перерыв":  ["descanso", "pausa"],
    "имя":      ["nombre"],
    "фамилия":  ["apellido"],
    "отчество": ["patronímico", "patronimico"],

    # --- pronombres interrogativos ---
    "кто":      ["quién", "quien"],
    "что":      ["qué", "que"],

    # --- expresiones ---
    "да":       ["sí", "si"],
    "и":        ["y"],
    "это":      ["esto"],
}
