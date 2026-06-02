from flask import Flask, render_template, request, jsonify
from deep_translator import GoogleTranslator
import re

app = Flask(__name__)

LANGUAGES = {
    'hindi': {
        'code': 'hi',
        'label': 'Hindi',
        'script': 'हिन्दी',
        'emoji': '🇮🇳'
    },
    'marathi': {
        'code': 'mr',
        'label': 'Marathi',
        'script': 'मराठी',
        'emoji': '🟠'
    },
    'sanskrit': {
        'code': 'sa',
        'label': 'Sanskrit',
        'script': 'संस्कृतम्',
        'emoji': '🕉️'
    }
}


def clean_text(text: str) -> str:
    """Remove extra whitespace and clean the input text."""
    return re.sub(r'\s+', ' ', text.strip())


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/translate', methods=['POST'])
def translate():
    data = request.get_json()
    if not data:
        return jsonify({'success': False, 'error': 'No data received'}), 400

    quote = clean_text(data.get('quote', ''))

    if not quote:
        return jsonify({'success': False, 'error': 'Please enter a quote to translate.'}), 400

    if len(quote) > 500:
        return jsonify({'success': False, 'error': 'Quote is too long. Please limit to 500 characters.'}), 400

    # Respect the caller's language selection (default: all three)
    requested = data.get('languages', list(LANGUAGES.keys()))
    if not isinstance(requested, list) or not requested:
        requested = list(LANGUAGES.keys())
    # Only keep valid keys
    requested = [k for k in requested if k in LANGUAGES]
    if not requested:
        return jsonify({'success': False, 'error': 'No valid languages selected.'}), 400

    translations = {}

    for lang_key in requested:
        lang_info = LANGUAGES[lang_key]
        try:
            translator = GoogleTranslator(source='en', target=lang_info['code'])
            translated_text = translator.translate(quote)
            translations[lang_key] = {
                'text': translated_text,
                'label': lang_info['label'],
                'script': lang_info['script'],
                'emoji': lang_info['emoji'],
                'success': True
            }
        except Exception as e:
            translations[lang_key] = {
                'text': None,
                'label': lang_info['label'],
                'script': lang_info['script'],
                'emoji': lang_info['emoji'],
                'success': False,
                'error': str(e)
            }

    return jsonify({
        'success': True,
        'original': quote,
        'translations': translations
    })


@app.errorhandler(404)
def not_found(e):
    return jsonify({'success': False, 'error': 'Route not found'}), 404


@app.errorhandler(500)
def server_error(e):
    return jsonify({'success': False, 'error': 'Internal server error'}), 500


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)