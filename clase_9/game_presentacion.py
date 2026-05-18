# -*- coding: utf-8 -*-
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils import is_correct, load_json, save_json

_DIR = os.path.dirname(os.path.abspath(__file__))
PROGRESS_FILE = os.path.join(_DIR, 'presentacion_progress.json')

HUECOS = [
    {
        'key': 'zonut',
        'pregunta': '"Меня ___ Антон."',
        'correctas': ['зовут'],
        'after': 'Меня зовут Антон.',
        'audio': 'Меня зовут Антон.',
        'note': 'зовут = 3ra persona plural de звать (llamarse)',
    },
    {
        'key': 'ochen',
        'pregunta': '"___ приятно!"',
        'correctas': ['очень'],
        'after': 'Очень приятно!',
        'audio': 'Очень приятно!',
        'note': 'Очень приятно = Mucho gusto',
    },
    {
        'key': 'kak_vas',
        'pregunta': '"___ вас зовут?"',
        'correctas': ['как'],
        'after': 'Как вас зовут?',
        'audio': 'Как вас зовут?',
        'note': 'Как вас зовут = Como se llama usted?',
    },
    {
        'key': 'otkuda',
        'pregunta': '"___ вы?"',
        'correctas': ['откуда'],
        'after': 'Откуда вы?',
        'audio': 'Откуда вы?',
        'note': 'Откуда вы = De donde es usted?',
    },
    {
        'key': 'ya_iz',
        'pregunta': '"Я ___ Аргентины."',
        'correctas': ['из'],
        'after': 'Я из Аргентины.',
        'audio': 'Я из Аргентины.',
        'note': 'из + genitivo = de (origen)',
    },
    {
        'key': 'gde_vy',
        'pregunta': '"___ вы живёте?"',
        'correctas': ['где'],
        'after': 'Где вы живёте?',
        'audio': 'Где вы живёте?',
        'note': 'Где вы живёте = Donde vive usted?',
    },
    {
        'key': 'ya_zhivu',
        'pregunta': '"Я ___ в Буэнос-Айресе."',
        'correctas': ['живу'],
        'after': 'Я живу в Буэнос-Айресе.',
        'audio': 'Я живу в Буэнос-Айресе.',
        'note': 'живу = 1ra persona singular de жить (vivir)',
    },
    {
        'key': 'chem',
        'pregunta': '"___ вы занимаетесь?"',
        'correctas': ['чем'],
        'after': 'Чем вы занимаетесь?',
        'audio': 'Чем вы занимаетесь?',
        'note': 'Чем вы занимаетесь = A que se dedica usted?',
    },
    {
        'key': 'ya_rabotayu',
        'pregunta': '"Я ___ инженером."',
        'correctas': ['работаю'],
        'after': 'Я работаю инженером.',
        'audio': 'Я работаю инженером.',
        'note': 'работаю = 1ra persona singular de работать (trabajar)',
    },
    {
        'key': 'ponyatno',
        'pregunta': '"Ясно, ___ приятно!"',
        'correctas': ['очень'],
        'after': 'Ясно, очень приятно!',
        'audio': 'Ясно, очень приятно!',
        'note': 'Ясно = Entendido / Claro',
    },
]

PROFESSIONS = ['инженером', 'врачом', 'учителем', 'программистом', 'студентом']
CITIES_RU   = ['Буэнос-Айресе', 'Кордобе', 'Росарио', 'Ла-Плате']
NAMES_M     = ['Антон', 'Иван', 'Борис', 'Сергей']
NAMES_F     = ['Анна', 'Мария', 'Ира', 'Наташа']


def _make_dialogue() -> dict:
    you_gen = random.choice(['m', 'f'])
    other_gen = random.choice(['m', 'f'])
    you_name   = random.choice(NAMES_M if you_gen == 'm' else NAMES_F)
    other_name = random.choice(NAMES_M if other_gen == 'm' else NAMES_F)
    while other_name == you_name:
        other_name = random.choice(NAMES_M if other_gen == 'm' else NAMES_F)
    your_prof  = random.choice(PROFESSIONS)
    other_prof = random.choice(PROFESSIONS)
    your_city  = random.choice(CITIES_RU)
    other_city = random.choice(CITIES_RU)

    steps = [
        {'isPrompt': False, 'speaker': other_name, 'text': 'Здравствуйте! Как вас зовут?', 'audio': 'Здравствуйте! Как вас зовут?'},
        {'isPrompt': True,  'speaker': f'Vos ({you_name})', 'correct': f'Меня зовут {you_name}. А вас?', 'audio': f'Меня зовут {you_name}. А вас?'},
        {'isPrompt': False, 'speaker': other_name, 'text': f'Меня зовут {other_name}. Очень приятно!', 'audio': f'Меня зовут {other_name}. Очень приятно!'},
        {'isPrompt': True,  'speaker': f'Vos ({you_name})', 'correct': 'Очень приятно!', 'audio': 'Очень приятно!', 'note': 'frase fija'},
        {'isPrompt': False, 'speaker': other_name, 'text': 'Откуда вы?', 'audio': 'Откуда вы?'},
        {'isPrompt': True,  'speaker': f'Vos ({you_name})', 'correct': 'Я из Аргентины. А вы?', 'audio': 'Я из Аргентины. А вы?'},
        {'isPrompt': False, 'speaker': other_name, 'text': f'Я тоже из Аргентины. Я живу в {other_city}. А вы?', 'audio': f'Я тоже из Аргентины. Я живу в {other_city}. А вы?'},
        {'isPrompt': True,  'speaker': f'Vos ({you_name})', 'correct': f'Я живу в {your_city}.', 'audio': f'Я живу в {your_city}.'},
        {'isPrompt': False, 'speaker': other_name, 'text': 'Чем вы занимаетесь?', 'audio': 'Чем вы занимаетесь?'},
        {'isPrompt': True,  'speaker': f'Vos ({you_name})', 'correct': f'Я работаю {your_prof}. А вы?', 'audio': f'Я работаю {your_prof}. А вы?'},
        {'isPrompt': False, 'speaker': other_name, 'text': f'Я работаю {other_prof}. Ясно, очень приятно!', 'audio': f'Я работаю {other_prof}. Ясно, очень приятно!'},
        {'isPrompt': True,  'speaker': f'Vos ({you_name})', 'correct': 'До свидания!', 'audio': 'До свидания!', 'note': 'despedida'},
    ]
    return {
        'key': 'dialogo',
        'titulo': 'Dialogo — Conocerse',
        'subtitulo': f'Vos sos {you_name}, la otra persona es {other_name}',
        'steps': steps,
    }


def _load() -> dict:
    saved = load_json(PROGRESS_FILE, {})
    keys = [h['key'] for h in HUECOS] + ['dialogo']
    return {k: saved.get(k, 0) for k in keys}


def next_question(mode: str = 'mixto') -> dict:
    scores = _load()

    if mode == 'huecos':
        h = min(HUECOS, key=lambda x: scores.get(x['key'], 0) + random.random() * 0.5)
        return {'tipo': 'hueco', **h, 'score': scores.get(h['key'], 0)}

    if mode == 'dialogos':
        d = _make_dialogue()
        d['score'] = scores.get('dialogo', 0)
        d['tipo'] = 'dialogo'
        return d

    if random.random() < 0.5:
        h = min(HUECOS, key=lambda x: scores.get(x['key'], 0) + random.random() * 0.5)
        return {'tipo': 'hueco', **h, 'score': scores.get(h['key'], 0)}
    else:
        d = _make_dialogue()
        d['score'] = scores.get('dialogo', 0)
        d['tipo'] = 'dialogo'
        return d


def check_answer(key: str, tipo: str, answer: str = '', results: list = None) -> dict:
    scores = _load()
    if tipo == 'hueco':
        hueco = next((h for h in HUECOS if h['key'] == key), None)
        if not hueco:
            return {'correct': False, 'score': 0}
        ok = is_correct(answer, hueco['correctas'])
        scores[key] = scores.get(key, 0) + (1 if ok else -1)
        save_json(PROGRESS_FILE, scores)
        return {'correct': ok, 'correct_answers': hueco['correctas'], 'score': scores[key]}

    total = len(results or [])
    correct_count = sum(1 for r in (results or []) if r)
    pct = correct_count / total if total else 0
    delta = 1 if pct >= 0.8 else (-1 if pct < 0.5 else 0)
    scores['dialogo'] = scores.get('dialogo', 0) + delta
    save_json(PROGRESS_FILE, scores)
    return {
        'correct': pct >= 0.8,
        'correct_count': correct_count,
        'total': total,
        'score': scores['dialogo'],
    }


def check_step(step_correct, user_answer: str) -> dict:
    correctas = [step_correct] if isinstance(step_correct, str) else step_correct
    ok = is_correct(user_answer, correctas)
    return {'correct': ok}


def get_progress() -> dict:
    return _load()
