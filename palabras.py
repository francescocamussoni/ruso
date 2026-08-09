# =========================
# VOCABULARIO CENTRALIZADO
# =========================
# Formato de cada entrada:
#   ["traduccion1", ...]                              — sin metadata
#   {"trans": [...], "plural": "...", "gender": "m"} — con plural y/o género
#   gender: "m" (masculino), "f" (femenino), "n" (neutro)
#
# Exporta:
#   palabras  — dict ruso → traducciones (compatible con juegos existentes)
#   plurales  — dict singular → plural en ruso
#   generos   — dict ruso → "m" | "f" | "n"

_VOCAB = {
    # --- relaciones y roles ---
    'муж': {"trans": ['esposo', 'marido'], "plural": "мужья", "gender": "m"},
    'жена': {"trans": ['esposa'], "plural": "жены", "gender": "f"},
    'инженер': {"trans": ['ingeniero'], "plural": "инженеры", "gender": "m"},
    'студентка': {"trans": ['estudiante'], "plural": "студентки", "gender": "f"},

    # --- expresiones de presentación ---
    'приятно': ['agradable', 'con gusto'],
    'Очень приятно': ['mucho gusto', 'encantado', 'encantada'],

    # --- frases cotidianas ---
    'Здравствуйте!': ['hola', 'buenos días', 'buen día'],
    'Доброе утро!': ['buenos días', 'buen día'],
    'Добрый день!': ['buen día', 'buenos días'],
    'Добрый вечер!': ['buenas tardes', 'buenas noches', 'buenas'],
    'Как дела?': ['cómo estás', 'como estas', 'qué tal', 'que tal', 'cómo te va', 'como te va'],
    'До свидания!': ['adiós', 'hasta luego', 'chau', 'chao'],
    'До завтра!': ['hasta mañana'],
    'Спасибо!': ['gracias'],
    'Пожалуйста!': ['por favor', 'de nada'],
    'Извините!': ['perdón', 'disculpe', 'disculpa', 'perdon'],
    'Не за что': ['de nada', 'no hay de qué', 'no hay de que'],
    'Как по-русски ... ?': ['cómo se dice en ruso', 'como se dice en ruso', 'cómo es en ruso', 'como es en ruso'],
    'Очень хорошо!': ['muy bien', 'muy bueno'],
    'Всё хорошо!': ['todo bien', 'está bien', 'esta bien'],
    'Всё правильно!': ['todo correcto', 'todo bien', 'correcto'],
    'Всё понятно!': ['todo claro', 'entendido', 'claro'],

    # --- personas y nombres ---
    'Александр': {"trans": ['alexander'], "gender": "m"},
    'Андрей': {"trans": ['andrei'], "gender": "m"},
    'Антон': {"trans": ['anton'], "gender": "m"},
    'Виктор': {"trans": ['victor'], "gender": "m"},
    'Игорь': {"trans": ['igor'], "gender": "m"},
    'Иван': {"trans": ['ivan'], "gender": "m"},
    'Анна': {"trans": ['anna'], "gender": "f"},
    'Ира': {"trans": ['ira'], "gender": "f"},
    'Марина': {"trans": ['marina'], "gender": "f"},
    'Наташа': {"trans": ['natasha'], "gender": "f"},
    'Ольга': {"trans": ['olga'], "gender": "f"},
    'Светлана': {"trans": ['svetlana'], "gender": "f"},
    'Сергей': {"trans": ['sergei'], "gender": "m"},
    'Тамара': {"trans": ['tamara'], "gender": "f"},
    'мать': {"trans": ['madre'], "plural": "матери", "gender": "f"},
    'мама': {"trans": ['mamá', 'mama'], "plural": "мамы", "gender": "f"},
    'папа': {"trans": ['papá', 'papa'], "plural": "папы", "gender": "m"},
    'подруга': {"trans": ['novia'], "plural": "подруги", "gender": "f"},
    'семья': {"trans": ['familia'], "plural": "семьи", "gender": "f"},
    'брат': {"trans": ['hermano'], "plural": "братья", "gender": "m"},
    'сестра': {"trans": ['hermana'], "plural": "сёстры", "gender": "f"},
    'друг': {"trans": ['amigo'], "plural": "друзья", "gender": "m"},
    'сын': {"trans": ['hijo'], "plural": "сыновья", "gender": "m"},
    'дочь': {"trans": ['hija'], "plural": "дочери", "gender": "f"},
    'врач': {"trans": ['médico', 'medico'], "plural": "врачи", "gender": "m"},
    'бабушка': {"trans": ['abuela'], "plural": "бабушки", "gender": "f"},
    'дедушка': {"trans": ['abuelo'], "plural": "дедушки", "gender": "m"},
    'дядя': {"trans": ['tío', 'tio'], "plural": "дяди", "gender": "m"},
    'мальчик': {"trans": ['chico', 'niño', 'nino'], "plural": "мальчики", "gender": "m"},
    'девочка': {"trans": ['chica', 'niña', 'nina'], "plural": "девочки", "gender": "f"},
    'девушка': {"trans": ['chica joven', 'señorita', 'muchacha'], "plural": "девушки", "gender": "f"},
    'студент': {"trans": ['estudiante'], "plural": "студенты", "gender": "m"},
    'преподаватель': {"trans": ['profesor'], "plural": "преподаватели", "gender": "m"},
    'директор': {"trans": ['director'], "plural": "директора", "gender": "m"},
    'бизнесмен': {"trans": ['empresario'], "plural": "бизнесмены", "gender": "m"},
    'господин': {"trans": ['señor', 'senor'], "plural": "господа", "gender": "m"},
    'госпожа': {"trans": ['señora', 'senora'], "plural": "госпожи", "gender": "f"},
    'он': ['él', 'el'],
    'она': ['ella'],
    'они': ['ellos', 'ellas'],
    'оно': ['ello'],
    'вы': ['usted', 'ustedes', 'vos'],
    'мы': ['nosotros', 'nosotras'],
    'я': ['yo'],
    'женщина': {"trans": ['mujer'], "plural": "женщины", "gender": "f"},
    'мужчина': {"trans": ['hombre'], "plural": "мужчины", "gender": "m"},
    'человек': {"trans": ['persona', 'ser humano'], "plural": "люди", "gender": "m"},
    'люди': {"trans": ['gente', 'personas'], "gender": "m"},
    'дети': {"trans": ['niños', 'ninos', 'hijos'], "gender": "m"},
    'ребёнок': {"trans": ['niño', 'nino', 'chico'], "plural": "дети", "gender": "m"},
    'родители': {"trans": ['padres'], "gender": "m"},
    'отец': {"trans": ['padre'], "plural": "отцы", "gender": "m"},
    'иностранец': {"trans": ['extranjero'], "plural": "иностранцы", "gender": "m"},
    'иностранка': {"trans": ['extranjera'], "plural": "иностранки", "gender": "f"},
    'футболист': {"trans": ['futbolista'], "plural": "футболисты", "gender": "m"},
    'школьница': {"trans": ['estudiante', 'alumna'], "plural": "школьницы", "gender": "f"},

    # --- hogar y mobiliario ---
    'дом': {"trans": ['casa'], "plural": "дома", "gender": "m"},
    'комната': {"trans": ['habitación', 'habitacion'], "plural": "комнаты", "gender": "f"},
    'квартира': {"trans": ['departamento', 'apartamento'], "plural": "квартиры", "gender": "f"},
    'окно': {"trans": ['ventana'], "plural": "окна", "gender": "n"},
    'этаж': {"trans": ['piso', 'planta'], "plural": "этажи", "gender": "m"},
    'стол': {"trans": ['mesa'], "plural": "столы", "gender": "m"},
    'стул': {"trans": ['silla'], "plural": "стулья", "gender": "m"},
    'кресло': {"trans": ['sillón', 'sillon'], "plural": "кресла", "gender": "n"},
    'кровать': {"trans": ['cama'], "plural": "кровати", "gender": "f"},
    'полка': {"trans": ['estante'], "plural": "полки", "gender": "f"},
    'лампа': {"trans": ['lámpara', 'lampara'], "plural": "лампы", "gender": "f"},
    'шкаф': {"trans": ['armario'], "plural": "шкафы", "gender": "m"},
    'зеркало': {"trans": ['espejo'], "plural": "зеркала", "gender": "n"},
    'доска': {"trans": ['pizarrón', 'pizarron'], "plural": "доски", "gender": "f"},
    'дверь': {"trans": ['puerta'], "plural": "двери", "gender": "f"},
    'чашка': {"trans": ['taza'], "plural": "чашки", "gender": "f"},
    'тарелка': {"trans": ['plato'], "plural": "тарелки", "gender": "f"},
    'ложка': {"trans": ['cuchara'], "plural": "ложки", "gender": "f"},
    'вилка': {"trans": ['tenedor'], "plural": "вилки", "gender": "f"},
    'нож': {"trans": ['cuchillo'], "plural": "ножи", "gender": "m"},
    'холодильник': {"trans": ['heladera', 'nevera', 'refrigerador'], "plural": "холодильники", "gender": "m"},
    'ключ': {"trans": ['llave'], "plural": "ключи", "gender": "m"},
    'мыло': {"trans": ['jabón', 'jabon'], "plural": "мыла", "gender": "n"},

    # --- locales y sitios ---
    'кафе': {"trans": ['bar', 'cafetería', 'cafeteria'], "gender": "n"},
    'кофе': {"trans": ['café', 'cafe'], "gender": "m"},
    'фирма': {"trans": ['empresa', 'firma'], "plural": "фирмы", "gender": "f"},

    # --- ciudad y lugares ---
    'город': {"trans": ['ciudad'], "plural": "города", "gender": "m"},
    'здание': {"trans": ['edificio'], "plural": "здания", "gender": "n"},
    'парк': {"trans": ['parque'], "plural": "парки", "gender": "m"},
    'школа': {"trans": ['escuela'], "plural": "школы", "gender": "f"},
    'университет': {"trans": ['universidad'], "plural": "университеты", "gender": "m"},
    'музей': {"trans": ['museo'], "plural": "музеи", "gender": "m"},
    'ресторан': {"trans": ['restaurante'], "plural": "рестораны", "gender": "m"},
    'театр': {"trans": ['teatro'], "plural": "театры", "gender": "m"},
    'магазин': {"trans": ['tienda', 'almacén', 'almacen'], "plural": "магазины", "gender": "m"},
    'деревня': {"trans": ['pueblo', 'aldea'], "plural": "деревни", "gender": "f"},
    'мост': {"trans": ['puente'], "plural": "мосты", "gender": "m"},
    'дорога': {"trans": ['camino'], "plural": "дороги", "gender": "f"},
    'страна': {"trans": ['país', 'pais'], "plural": "страны", "gender": "f"},
    'проспект': {"trans": ['avenida'], "plural": "проспекты", "gender": "m"},
    'вход': {"trans": ['entrada'], "plural": "входы", "gender": "m"},
    'выход': {"trans": ['salida'], "plural": "выходы", "gender": "m"},
    'Санкт-Петербург': {"trans": ['San Petersburgo'], "gender": "m"},
    'Россия': {"trans": ['Rusia', 'rusia'], "gender": "f"},
    'Франция': {"trans": ['Francia', 'francia'], "gender": "f"},
    'Аргентина': {"trans": ['Argentina', 'argentina'], "gender": "f"},
    'Москва': {"trans": ['moscú', 'moscu'], "gender": "f"},
    'Новгород': {"trans": ['Novgorod', 'novgorod'], "gender": "m"},
    'Париж': {"trans": ['París', 'paris'], "gender": "m"},
    'Росарио': {"trans": ['Rosario', 'rosario'], "gender": "m"},
    'почта': {"trans": ['correo'], "plural": "почты", "gender": "f"},
    'адрес': {"trans": ['dirección', 'direccion'], "plural": "адреса", "gender": "m"},
    'аптека': {"trans": ['farmacia'], "plural": "аптеки", "gender": "f"},
    'гостиница': {"trans": ['hotel'], "plural": "гостиницы", "gender": "f"},
    'общежитие': {"trans": ['residencia estudiantil', 'albergue'], "plural": "общежития", "gender": "n"},
    'цирк': {"trans": ['circo'], "plural": "цирки", "gender": "m"},
    'центр': {"trans": ['centro'], "plural": "центры", "gender": "m"},
    'площадь': {"trans": ['plaza'], "plural": "площади", "gender": "f"},
    'сад': {"trans": ['jardín', 'jardin', 'guardería', 'guarderia'], "plural": "сады", "gender": "m"},
    'улица': {"trans": ['calle'], "plural": "улицы", "gender": "f"},
    'остановка': {"trans": ['parada'], "plural": "остановки", "gender": "f"},
    'метро': {"trans": ['metro', 'subte'], "gender": "n"},

    # --- adverbios de lugar ---
    'там': ['allá', 'allí', 'alla', 'alli'],
    'здесь': ['acá', 'aquí', 'aca', 'aqui'],
    'тут': ['acá', 'aquí', 'aca', 'aqui'],
    'дома': ['en casa'],
    'справа': ['a la derecha'],
    'слева': ['a la izquierda'],
    'вот': ['acá está', 'aquí está', 'aca esta', 'aqui esta'],

    # --- transporte ---
    'автобус': {"trans": ['autobús', 'autobus'], "plural": "автобусы", "gender": "m"},
    'машина': {"trans": ['auto', 'carro', 'máquina'], "plural": "машины", "gender": "f"},
    'велосипед': {"trans": ['bicicleta'], "plural": "велосипеды", "gender": "m"},

    # --- comida y bebida ---
    'водка': {"trans": ['vodka'], "plural": "водки", "gender": "f"},
    'банан': {"trans": ['banana'], "plural": "бананы", "gender": "m"},
    'мясо': {"trans": ['carne'], "plural": "мяса", "gender": "n"},
    'сок': {"trans": ['jugo'], "plural": "соки", "gender": "m"},
    'суп': {"trans": ['sopa'], "plural": "супы", "gender": "m"},
    'сыр': {"trans": ['queso'], "plural": "сыры", "gender": "m"},
    'масло': {"trans": ['manteca'], "plural": "масла", "gender": "n"},
    'молоко': {"trans": ['leche'], "plural": "молока", "gender": "n"},
    'торт': {"trans": ['torta', 'pastel'], "plural": "торты", "gender": "m"},
    'пиво': {"trans": ['cerveza'], "plural": "пива", "gender": "n"},
    'яблоко': {"trans": ['manzana'], "plural": "яблоки", "gender": "n"},
    'чай': {"trans": ['té', 'te'], "plural": "чаи", "gender": "m"},
    'сахар': {"trans": ['azúcar', 'azucar'], "plural": "сахары", "gender": "m"},
    'хлеб': {"trans": ['pan'], "plural": "хлебы", "gender": "m"},
    'фрукты': {"trans": ['frutas'], "gender": "m"},

    # --- animales ---
    'кот': {"trans": ['gato'], "plural": "коты", "gender": "m"},
    'рыба': {"trans": ['pez'], "plural": "рыбы", "gender": "f"},
    'собака': {"trans": ['perro'], "plural": "собаки", "gender": "f"},
    'кошка': {"trans": ['gata', 'gato'], "plural": "кошки", "gender": "f"},
    'мышь': {"trans": ['ratón', 'raton'], "plural": "мыши", "gender": "f"},

    # --- cuerpo ---
    'живот': {"trans": ['barriga', 'estómago'], "plural": "животы", "gender": "m"},
    'голова': {"trans": ['cabeza'], "plural": "головы", "gender": "f"},
    'нога': {"trans": ['pierna'], "plural": "ноги", "gender": "f"},
    'рука': {"trans": ['mano'], "plural": "руки", "gender": "f"},
    'глаз': {"trans": ['ojo'], "plural": "глаза", "gender": "m"},
    'лицо': {"trans": ['cara', 'rostro'], "plural": "лица", "gender": "n"},

    # --- ropa y accesorios ---
    'рубашка': {"trans": ['camisa'], "plural": "рубашки", "gender": "f"},
    'шапка': {"trans": ['gorro'], "plural": "шапки", "gender": "f"},
    'шарф': {"trans": ['bufanda'], "plural": "шарфы", "gender": "m"},
    'пальто': {"trans": ['abrigo'], "gender": "n"},
    'кепка': {"trans": ['gorra'], "plural": "кепки", "gender": "f"},
    'шляпа': {"trans": ['sombrero'], "plural": "шляпы", "gender": "f"},
    'бейсболка': {"trans": ['gorra de béisbol', 'gorra de beisbol'], "plural": "бейсболки", "gender": "f"},
    'куртка': {"trans": ['campera', 'chaqueta', 'abrigo'], "plural": "куртки", "gender": "f"},
    'очки': {"trans": ['anteojos', 'gafas'], "gender": "m"},

    # --- adverbios y predicativos ---
    'холодно': ['frío', 'frio', 'hace frío'],
    'тепло': ['tibio', 'cálido', 'calorcito', 'calido'],
    'жарко': ['hace calor', 'calor'],
    'правильно': ['correcto', 'bien', 'exacto'],
    'неправильно': ['incorrecto', 'mal'],
    'очень': ['muy', 'mucho'],
    'хорошо': ['bien', 'bueno'],
    'плохо': ['mal', 'malo'],
    'всё': ['todo'],
    'как': ['cómo', 'como'],
    'понятно': ['entendido', 'claro'],
    'трудно': ['difícil', 'dificil'],
    'сегодня': ['hoy'],
    'вечер': ['tarde', 'noche'],
    'утро': ['mañana'],
    'ещё': ['todavía', 'todavia', 'más', 'mas', 'aún', 'aun'],
    'тоже': ['también', 'tambien'],
    'уже': ['ya'],

    # --- profesiones ---
    'шофёр': {"trans": ['chofer'], "plural": "шофёры", "gender": "m"},
    'переводчик': {"trans": ['traductor'], "plural": "переводчики", "gender": "m"},
    'секретарь': {"trans": ['secretario', 'secretaria'], "plural": "секретари", "gender": "m"},
    'домохозяйка': {"trans": ['ama de casa'], "plural": "домохозяйки", "gender": "f"},

    # --- objetos cotidianos ---
    'компьютер': {"trans": ['computadora', 'ordenador'], "plural": "компьютеры", "gender": "m"},
    'мяч': {"trans": ['pelota'], "plural": "мячи", "gender": "m"},
    'сумка': {"trans": ['bolsa'], "plural": "сумки", "gender": "f"},
    'стакан': {"trans": ['vaso'], "plural": "стаканы", "gender": "m"},
    'паспорт': {"trans": ['pasaporte'], "plural": "паспорта", "gender": "m"},
    'виза': {"trans": ['visa'], "plural": "визы", "gender": "f"},
    'конверт': {"trans": ['sobre'], "plural": "конверты", "gender": "m"},
    'письмо': {"trans": ['carta'], "plural": "письма", "gender": "n"},
    'билет': {"trans": ['boleto', 'entrada'], "plural": "билеты", "gender": "m"},
    'газета': {"trans": ['diario', 'periódico', 'periodico'], "plural": "газеты", "gender": "f"},
    'книга': {"trans": ['libro'], "plural": "книги", "gender": "f"},
    'телефон': {"trans": ['teléfono', 'telefono'], "plural": "телефоны", "gender": "m"},
    'телевизор': {"trans": ['televisor'], "plural": "телевизоры", "gender": "m"},
    'фильм': {"trans": ['película', 'pelicula'], "plural": "фильмы", "gender": "m"},
    'карта': {"trans": ['mapa'], "plural": "карты", "gender": "f"},
    'карандаш': {"trans": ['lápiz', 'lapiz'], "plural": "карандаши", "gender": "m"},
    'ручка': {"trans": ['lápicera', 'lapicera', 'bolígrafo'], "plural": "ручки", "gender": "f"},
    'открытка': {"trans": ['postal'], "plural": "открытки", "gender": "f"},
    'зонт': {"trans": ['paraguas'], "plural": "зонты", "gender": "m"},
    'марка': {"trans": ['sello postal', 'estampilla'], "plural": "марки", "gender": "f"},
    'журнал': {"trans": ['revista'], "plural": "журналы", "gender": "m"},
    'бумага': {"trans": ['papel'], "plural": "бумаги", "gender": "f"},
    'фотография': {"trans": ['foto', 'fotografía', 'fotografia'], "plural": "фотографии", "gender": "f"},
    'фотоаппарат': {"trans": ['cámara', 'camara', 'cámara fotográfica'], "plural": "фотоаппараты", "gender": "m"},
    'документ': {"trans": ['documento'], "plural": "документы", "gender": "m"},
    'часы': {"trans": ['reloj'], "gender": "m"},
    'гитара': {"trans": ['guitarra'], "plural": "гитары", "gender": "f"},

    # --- estado civil ---
    'женат': ['casado'],
    'замужем': ['casada'],
    'женаты': ['casados'],

    # --- idioma y estudio ---
    'буква': {"trans": ['letra'], "plural": "буквы", "gender": "f"},
    'звук': {"trans": ['sonido'], "plural": "звуки", "gender": "m"},
    'слово': {"trans": ['palabra'], "plural": "слова", "gender": "n"},
    'вопрос': {"trans": ['pregunta'], "plural": "вопросы", "gender": "m"},
    'урок': {"trans": ['lección', 'leccion'], "plural": "уроки", "gender": "m"},
    'задание': {"trans": ['tarea'], "plural": "задания", "gender": "n"},
    'ошибка': {"trans": ['error'], "plural": "ошибки", "gender": "f"},
    'грамматика': {"trans": ['gramática', 'gramatica'], "plural": "грамматики", "gender": "f"},
    'диктант': {"trans": ['dictado'], "plural": "диктанты", "gender": "m"},
    'упражнение': {"trans": ['ejercicio'], "plural": "упражнения", "gender": "n"},
    'учебник': {"trans": ['libro de texto'], "plural": "учебники", "gender": "m"},
    'тетрадь': {"trans": ['cuaderno'], "plural": "тетради", "gender": "f"},
    'словарь': {"trans": ['diccionario'], "plural": "словари", "gender": "m"},
    'аудитория': {"trans": ['aula', 'auditorio'], "plural": "аудитории", "gender": "f"},
    'глагол': {"trans": ['verbo'], "plural": "глаголы", "gender": "m"},
    'рассказ': {"trans": ['cuento', 'relato'], "plural": "рассказы", "gender": "m"},
    'страница': {"trans": ['página', 'pagina'], "plural": "страницы", "gender": "f"},
    'лист': {"trans": ['hoja', 'página', 'pagina'], "plural": "листы", "gender": "m"},
    'по-русски': ['en ruso'],
    'знать': ['saber', 'conocer'],

    # --- naturaleza y otros ---
    'вода': {"trans": ['agua'], "plural": "воды", "gender": "f"},
    'море': {"trans": ['mar'], "plural": "моря", "gender": "n"},
    'поле': {"trans": ['campo'], "plural": "поля", "gender": "n"},
    'река': {"trans": ['río', 'rio'], "plural": "реки", "gender": "f"},
    'Нева': {"trans": ['Neva'], "gender": "f"},
    'Волга': {"trans": ['Volga'], "gender": "f"},
    'дерево': {"trans": ['árbol', 'arbol'], "plural": "деревья", "gender": "n"},
    'снег': {"trans": ['nieve'], "plural": "снеги", "gender": "m"},

    # --- abstractos ---
    'место': {"trans": ['lugar'], "plural": "места", "gender": "n"},
    'время': {"trans": ['tiempo'], "plural": "времена", "gender": "n"},
    'день': {"trans": ['día', 'dia'], "plural": "дни", "gender": "m"},
    'ночь': {"trans": ['noche'], "plural": "ночи", "gender": "f"},
    'дождь': {"trans": ['lluvia'], "plural": "дожди", "gender": "m"},
    'дело': {"trans": ['asunto'], "plural": "дела", "gender": "n"},
    'перерыв': {"trans": ['descanso', 'pausa'], "plural": "перерывы", "gender": "m"},
    'имя': {"trans": ['nombre'], "plural": "имена", "gender": "n"},
    'фамилия': {"trans": ['apellido'], "plural": "фамилии", "gender": "f"},
    'отчество': {"trans": ['patronímico', 'patronimico'], "plural": "отчества", "gender": "n"},
    'соль': {"trans": ['sal'], "plural": "соли", "gender": "f"},
    'деньги': {"trans": ['dinero'], "gender": "f"},
    'проблема': {"trans": ['problema'], "plural": "проблемы", "gender": "f"},

    # --- pronombres interrogativos ---
    'кто': ['quién', 'quien'],
    'что': ['qué', 'que'],
    'чей': ['de quién', 'de quien'],

    # --- pronombres posesivos ---
    'ваш': ['su', 'vuestra', 'vuestras', 'vuestro', 'vuestros'],
    'твой': ['tu', 'tuya', 'tuyo', 'tuyos', 'tuyas'],
    'его': ['su', 'de él', 'de el'],
    'её': ['su', 'de ella'],
    'их': ['su', 'de ellos', 'de ellas'],

    # --- expresiones ---
    'да': ['sí', 'si'],
    'не': ['no', 'no (negación verbal)'],
    'нет': ['no'],
    'и': ['y'],
    'или': ['o'],
    'где': ['dónde', 'donde'],
    'это': ['esto'],
    'мой': ['mi', 'mío', 'mio'],
    'родной': ['natal', 'propio'],


}


def _unpack_vocab(vocab: dict) -> tuple:
    palabras = {}
    plurales = {}
    generos = {}
    for ru, entry in vocab.items():
        if isinstance(entry, dict):
            palabras[ru] = entry["trans"]
            if "plural" in entry:
                plurales[ru] = entry["plural"]
            if "gender" in entry:
                generos[ru] = entry["gender"]
        else:
            palabras[ru] = entry
    return palabras, plurales, generos


palabras, plurales, generos = _unpack_vocab(_VOCAB)
