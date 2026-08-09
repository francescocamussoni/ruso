# =========================
# FRASES COTIDIANAS
# =========================
# Formato de cada entrada:
#   ru    — frase en ruso (clave única)
#   trans — traducciones aceptadas al español
#   nota  — contexto breve
#   audio — texto para audio (sin signos si conviene)

FRASES = [
  # --- saludos ---
    {
        'ru':    'Здравствуйте!',
        'trans': ['hola', 'buenos días', 'buen día'],
        'nota':  'Saludo formal',
        'audio': 'Здравствуйте',
    },
    {
        'ru':    'Доброе утро!',
        'trans': ['buenos días', 'buen día'],
        'nota':  'Saludo de la mañana',
        'audio': 'Доброе утро',
    },
    {
        'ru':    'Добрый день!',
        'trans': ['buen día', 'buenos días'],
        'nota':  'Saludo de la tarde',
        'audio': 'Добрый день',
    },
    {
        'ru':    'Добрый вечер!',
        'trans': ['buenas tardes', 'buenas noches', 'buenas'],
        'nota':  'Saludo de la noche',
        'audio': 'Добрый вечер',
    },
    {
        'ru':    'Как дела?',
        'trans': ['cómo estás', 'como estas', 'qué tal', 'que tal', 'cómo te va', 'como te va'],
        'nota':  '¿Cómo estás?',
        'audio': 'Как дела',
    },

  # --- despedidas ---
    {
        'ru':    'До свидания!',
        'trans': ['adiós', 'hasta luego', 'chau', 'chao'],
        'nota':  'Despedida formal',
        'audio': 'До свидания',
    },
    {
        'ru':    'До завтра!',
        'trans': ['hasta mañana'],
        'nota':  'Despedida hasta el día siguiente',
        'audio': 'До завтра',
    },

  # --- cortesía ---
    {
        'ru':    'Спасибо!',
        'trans': ['gracias'],
        'nota':  'Agradecimiento',
        'audio': 'Спасибо',
    },
    {
        'ru':    'Пожалуйста!',
        'trans': ['por favor', 'de nada'],
        'nota':  'Por favor / De nada',
        'audio': 'Пожалуйста',
    },
    {
        'ru':    'Извините!',
        'trans': ['perdón', 'disculpe', 'disculpa', 'perdon'],
        'nota':  'Disculpa formal',
        'audio': 'Извините',
    },
    {
        'ru':    'Не за что',
        'trans': ['de nada', 'no hay de qué', 'no hay de que'],
        'nota':  'Respuesta a "gracias"',
        'audio': 'Не за что',
    },

  # --- estudio / conversación ---
    {
        'ru':    'Как по-русски ... ?',
        'trans': ['cómo se dice en ruso', 'como se dice en ruso', 'cómo es en ruso', 'como es en ruso'],
        'nota':  '¿Cómo se dice ... en ruso?',
        'audio': 'Как по-русски',
    },
    {
        'ru':    'Очень приятно!',
        'trans': ['mucho gusto', 'encantado', 'encantada'],
        'nota':  'Presentación',
        'audio': 'Очень приятно',
    },

  # --- respuestas frecuentes (palabras de palabras.py) ---
    {
        'ru':    'Очень хорошо!',
        'trans': ['muy bien', 'muy bueno'],
        'nota':  'Muy bien',
        'audio': 'Очень хорошо',
    },
    {
        'ru':    'Всё хорошо!',
        'trans': ['todo bien', 'está bien', 'esta bien'],
        'nota':  'Todo bien',
        'audio': 'Всё хорошо',
    },
    {
        'ru':    'Всё правильно!',
        'trans': ['todo correcto', 'todo bien', 'correcto'],
        'nota':  'Todo correcto',
        'audio': 'Всё правильно',
    },
    {
        'ru':    'Всё понятно!',
        'trans': ['todo claro', 'entendido', 'claro'],
        'nota':  'Todo claro / Entendido',
        'audio': 'Всё понятно',
    },
]

# Dict compatible con palabras.py: { "ruso": ["traduccion1", ...] }
frases = {f['ru']: f['trans'] for f in FRASES}
