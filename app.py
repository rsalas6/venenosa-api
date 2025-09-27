from flask import Flask, jsonify
from datetime import datetime
import os



app = Flask(__name__)


@app.route('/', methods=['GET'])
def index():
    """Return the contents of `respuesta.txt` as JSON { text: ... }.

    If `respuesta.txt` is missing or empty, return a sensible fallback
    message so the renderer can display something useful.
    """
    base_dir = os.path.dirname(__file__)
    path = os.path.join(base_dir, 'respuesta.txt')
    try:
        with open(path, 'r', encoding='utf-8') as f:
            content = f.read().strip()
    except FileNotFoundError:
        content = ''

    if not content:
        now = datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S UTC')
        content = f"**API:** no hay contenido en `respuesta.txt` — {now}"

    return jsonify(text=content)


if __name__ == '__main__':
    # listen on all interfaces for container friendliness
    app.run(host='0.0.0.0', port=5000, debug=True)
