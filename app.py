import os
from flask import Flask, jsonify, request, send_from_directory, abort
from gtts import gTTS

# ── Game modules ──────────────────────────────────────────────────────────────
import clase_1.game        as g_letras
import clase_3.game        as g_consonantes
import clase_4.game_vocabulario as g_vocab
import clase_4.game_genero as g_genero
import clase_5.game        as g_fonetica
import clase_8.game        as g_donde
import clase_10.game_pronombres  as g_pron
import clase_11.game_saludos     as g_sal
import clase_17.game_plural      as g_plural
import clase_18.game_soft_sign   as g_soft
import clase_19.game_genero_irregular as g_gen_irr
import clase_20.game_plural_irregular as g_pl_irr

app = Flask(__name__, static_folder='.', static_url_path='')

@app.after_request
def no_cache(r):
    if request.path.startswith('/api/'):
        r.headers['Cache-Control'] = 'no-store, no-cache, must-revalidate'
        r.headers['Pragma'] = 'no-cache'
    return r

ROOT = os.path.dirname(os.path.abspath(__file__))
AUDIO_DIR = os.path.join(ROOT, 'audio_cache')
AUDIO_FON = os.path.join(ROOT, 'audio_cache_fonetica')
os.makedirs(AUDIO_DIR, exist_ok=True)
os.makedirs(AUDIO_FON, exist_ok=True)

# ── Static ────────────────────────────────────────────────────────────────────

@app.route('/')
def index():
    r = send_from_directory('.', 'index.html')
    r.headers['Cache-Control'] = 'no-store, no-cache, must-revalidate'
    r.headers['Pragma'] = 'no-cache'
    return r

@app.route('/audio_cache/<path:fn>')
def audio(fn):
    return send_from_directory(AUDIO_DIR, fn)

@app.route('/audio_cache_fonetica/<path:fn>')
def audio_fon(fn):
    return send_from_directory(AUDIO_FON, fn)

# ── TTS ───────────────────────────────────────────────────────────────────────

@app.route('/api/tts')
def tts():
    text  = request.args.get('text', '')
    cache = request.args.get('cache', 'default')
    if not text:
        abort(400)
    folder = AUDIO_FON if cache == 'fonetica' else AUDIO_DIR
    fname  = text + '.mp3'
    path   = os.path.join(folder, fname)
    if not os.path.exists(path):
        gTTS(text=text, lang='ru').save(path)
    rel = 'audio_cache_fonetica' if cache == 'fonetica' else 'audio_cache'
    return jsonify({'url': f'/{rel}/{fname}'})

# ── Shared answer-check helper ────────────────────────────────────────────────

@app.route('/api/check', methods=['POST'])
def api_check():
    from utils import is_correct
    data = request.json or {}
    user    = data.get('user', '')
    correct = data.get('correct', [])
    thr     = float(data.get('threshold', 0.78))
    return jsonify({'correct': is_correct(user, correct, thr)})

# ── Progress summary (home screen) ───────────────────────────────────────────

@app.route('/api/progress/summary')
def progress_summary():
    def pct(scores):
        if not scores:
            return 0
        vals = list(scores.values())
        mx   = max(3, max(vals)) if vals else 3
        return round(sum(max(0, v) for v in vals) / (len(vals) * mx) * 100)

    return jsonify({
        'letras':      pct(g_letras.get_progress()),
        'consonantes': pct(g_consonantes.get_progress()),
        'vocabulario': pct({**g_vocab.get_progress('ru-es'), **{k+'_es': v for k,v in g_vocab.get_progress('es-ru').items()}}),
        'genero':      pct(g_genero.get_progress()),
        'fonetica':    pct(g_fonetica.get_progress()),
        'donde':       pct(g_donde.get_progress()),
        'pronombres':  pct(g_pron.get_progress()),
        'saludos':     pct(g_sal.get_progress()),
        'plural':      pct(g_plural.get_progress()),
        'soft_sign':   pct({**g_soft.get_progress('ru-es'), **{k+'_es': v for k,v in g_soft.get_progress('es-ru').items()}}),
        'genero_irregular': pct(g_gen_irr.get_progress()),
        'plural_irregular': pct(g_pl_irr.get_progress()),
    })

# ── Letras (clase 1) ──────────────────────────────────────────────────────────

@app.route('/api/game/letras/next')
def letras_next():
    return jsonify(g_letras.next_question())

@app.route('/api/game/letras/answer', methods=['POST'])
def letras_answer():
    d = request.json or {}
    return jsonify(g_letras.check_answer(d['letter'], d['answer']))

@app.route('/api/game/letras/give_up', methods=['POST'])
def letras_give_up():
    d = request.json or {}
    return jsonify(g_letras.give_up(d['letter']))

@app.route('/api/game/letras/progress')
def letras_progress():
    return jsonify(g_letras.get_progress())

# ── Consonantes (clase 3) ─────────────────────────────────────────────────────

@app.route('/api/game/consonantes/next')
def consonantes_next():
    return jsonify(g_consonantes.next_question())

@app.route('/api/game/consonantes/answer', methods=['POST'])
def consonantes_answer():
    d = request.json or {}
    return jsonify(g_consonantes.check_answer(d['word'], d['answer']))

@app.route('/api/game/consonantes/give_up', methods=['POST'])
def consonantes_give_up():
    d = request.json or {}
    return jsonify(g_consonantes.give_up(d['word']))

@app.route('/api/game/consonantes/progress')
def consonantes_progress():
    return jsonify(g_consonantes.get_progress())

# ── Vocabulario (clase 4a) ────────────────────────────────────────────────────

@app.route('/api/game/vocabulario/next')
def vocab_next():
    mode = request.args.get('mode', 'ru-es')
    return jsonify(g_vocab.next_question(mode))

@app.route('/api/game/vocabulario/answer', methods=['POST'])
def vocab_answer():
    d       = request.json or {}
    word    = d['word']
    answer  = d['answer']
    mode    = d.get('mode', 'ru-es')
    attempt = int(d.get('attempt', 1))
    if mode == 'ru-es':
        return jsonify(g_vocab.check_answer_ru_es(word, answer, attempt))
    return jsonify(g_vocab.check_answer_es_ru(word, answer, attempt))

@app.route('/api/game/vocabulario/give_up', methods=['POST'])
def vocab_give_up():
    d = request.json or {}
    return jsonify(g_vocab.give_up(d['word'], d.get('mode', 'ru-es')))

@app.route('/api/game/vocabulario/progress')
def vocab_progress():
    mode = request.args.get('mode', 'ru-es')
    return jsonify(g_vocab.get_full_progress(mode))

# ── Género (clase 4b) ─────────────────────────────────────────────────────────

@app.route('/api/game/genero/next')
def genero_next():
    mode = request.args.get('mode', 'mixto')
    return jsonify(g_genero.next_question(mode))

@app.route('/api/game/genero/answer', methods=['POST'])
def genero_answer():
    d = request.json or {}
    return jsonify(g_genero.check_answer(d['word'], d['answer'], d.get('mode', 'mixto')))

@app.route('/api/game/genero/give_up', methods=['POST'])
def genero_give_up():
    d = request.json or {}
    return jsonify(g_genero.give_up(d['word'], d.get('mode', 'mixto')))

@app.route('/api/game/genero/progress')
def genero_progress():
    return jsonify(g_genero.get_progress())

# ── Fonética (clase 5) ────────────────────────────────────────────────────────

@app.route('/api/game/fonetica/next')
def fonetica_next():
    return jsonify(g_fonetica.next_question())

@app.route('/api/game/fonetica/answer', methods=['POST'])
def fonetica_answer():
    d = request.json or {}
    return jsonify(g_fonetica.check_answer(d['word'], d['answer'], int(d.get('attempt', 1))))

@app.route('/api/game/fonetica/give_up', methods=['POST'])
def fonetica_give_up():
    d = request.json or {}
    return jsonify(g_fonetica.give_up(d['word']))

@app.route('/api/game/fonetica/progress')
def fonetica_progress():
    return jsonify(g_fonetica.get_progress())

# ── ¿Dónde está? (clase 8) ────────────────────────────────────────────────────

@app.route('/api/game/donde/next')
def donde_next():
    mode = request.args.get('mode', 'mixto')
    return jsonify(g_donde.next_question(mode))

@app.route('/api/game/donde/answer', methods=['POST'])
def donde_answer():
    d = request.json or {}
    return jsonify(g_donde.check_answer(d['word'], d['answer'], d.get('mode', 'mixto')))

@app.route('/api/game/donde/give_up', methods=['POST'])
def donde_give_up():
    d = request.json or {}
    return jsonify(g_donde.give_up(d['word'], d.get('mode', 'mixto')))

@app.route('/api/game/donde/progress')
def donde_progress():
    return jsonify(g_donde.get_progress())

# ── Pronombres (clase 10) ─────────────────────────────────────────────────────

@app.route('/api/game/pronombres/next')
def pron_next():
    return jsonify(g_pron.next_question())

@app.route('/api/game/pronombres/check_nom', methods=['POST'])
def pron_check_nom():
    d = request.json or {}
    return jsonify(g_pron.check_nom(d['nom'], d['answer']))

@app.route('/api/game/pronombres/check_acus', methods=['POST'])
def pron_check_acus():
    d = request.json or {}
    return jsonify(g_pron.check_acus(d['nom'], d['answer']))

@app.route('/api/game/pronombres/give_up_nom', methods=['POST'])
def pron_give_up_nom():
    d = request.json or {}
    return jsonify(g_pron.give_up_nom(d['nom']))

@app.route('/api/game/pronombres/give_up_acus', methods=['POST'])
def pron_give_up_acus():
    d = request.json or {}
    return jsonify(g_pron.give_up_acus(d['nom']))

@app.route('/api/game/pronombres/progress')
def pron_progress():
    return jsonify(g_pron.get_progress())

# ── Saludos (clase 11) ────────────────────────────────────────────────────────

@app.route('/api/game/saludos/next')
def sal_next():
    mode = request.args.get('mode', 'ru-es')
    return jsonify(g_sal.next_question(mode))

@app.route('/api/game/saludos/answer', methods=['POST'])
def sal_answer():
    d = request.json or {}
    return jsonify(g_sal.check_answer(d['key'], d['answer'], d.get('mode', 'ru-es')))

@app.route('/api/game/saludos/give_up', methods=['POST'])
def sal_give_up():
    d = request.json or {}
    return jsonify(g_sal.give_up(d['key'], d.get('mode', 'ru-es')))

@app.route('/api/game/saludos/progress')
def sal_progress():
    return jsonify(g_sal.get_progress())

# ── Plural (clase 17) ─────────────────────────────────────────────────────────

@app.route('/api/game/plural/next')
def plural_next():
    return jsonify(g_plural.next_question())

@app.route('/api/game/plural/answer', methods=['POST'])
def plural_answer():
    d       = request.json or {}
    attempt = int(d.get('attempt', 1))
    return jsonify(g_plural.check_answer(d['word'], d['answer'], attempt))

@app.route('/api/game/plural/give_up', methods=['POST'])
def plural_give_up():
    d = request.json or {}
    return jsonify(g_plural.give_up(d['word']))

@app.route('/api/game/plural/progress')
def plural_progress():
    return jsonify(g_plural.get_full_progress())

# ── Palabras en ь (clase 18) ──────────────────────────────────────────────────

@app.route('/api/game/soft_sign/next')
def soft_sign_next():
    mode = request.args.get('mode', 'ru-es')
    return jsonify(g_soft.next_question(mode))

@app.route('/api/game/soft_sign/answer', methods=['POST'])
def soft_sign_answer():
    d       = request.json or {}
    word    = d['word']
    answer  = d['answer']
    mode    = d.get('mode', 'ru-es')
    attempt = int(d.get('attempt', 1))
    if mode == 'ru-es':
        return jsonify(g_soft.check_answer_ru_es(word, answer, attempt))
    return jsonify(g_soft.check_answer_es_ru(word, answer, attempt))

@app.route('/api/game/soft_sign/give_up', methods=['POST'])
def soft_sign_give_up():
    d = request.json or {}
    return jsonify(g_soft.give_up(d['word'], d.get('mode', 'ru-es')))

@app.route('/api/game/soft_sign/progress')
def soft_sign_progress():
    mode = request.args.get('mode', 'ru-es')
    return jsonify(g_soft.get_full_progress(mode))

# ── Género irregular (clase 19) ───────────────────────────────────────────────

@app.route('/api/game/genero_irregular/next')
def gen_irr_next():
    return jsonify(g_gen_irr.next_question())

@app.route('/api/game/genero_irregular/answer', methods=['POST'])
def gen_irr_answer():
    d = request.json or {}
    return jsonify(g_gen_irr.check_answer(d['word'], d['answer']))

@app.route('/api/game/genero_irregular/give_up', methods=['POST'])
def gen_irr_give_up():
    d = request.json or {}
    return jsonify(g_gen_irr.give_up(d['word']))

@app.route('/api/game/genero_irregular/progress')
def gen_irr_progress():
    return jsonify(g_gen_irr.get_full_progress())

# ── Plural irregular (clase 20) ───────────────────────────────────────────────

@app.route('/api/game/plural_irregular/next')
def pl_irr_next():
    return jsonify(g_pl_irr.next_question())

@app.route('/api/game/plural_irregular/answer', methods=['POST'])
def pl_irr_answer():
    d = request.json or {}
    attempt = int(d.get('attempt', 1))
    return jsonify(g_pl_irr.check_answer(d['word'], d['answer'], attempt))

@app.route('/api/game/plural_irregular/give_up', methods=['POST'])
def pl_irr_give_up():
    d = request.json or {}
    return jsonify(g_pl_irr.give_up(d['word']))

@app.route('/api/game/plural_irregular/progress')
def pl_irr_progress():
    return jsonify(g_pl_irr.get_full_progress())

# ─────────────────────────────────────────────────────────────────────────────

if __name__ == '__main__':
    app.run(debug=True, port=8080)
