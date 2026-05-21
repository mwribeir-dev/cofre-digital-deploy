from flask import Flask, jsonify
import os

app = Flask(__name__)

# ── Página inicial ────────────────────────────────────────────
@app.route('/')
def home():
    return jsonify({
        "status": "🔐 Cofre Digital Online!",
        "ambiente": os.getenv('ENVIRONMENT', 'desconhecido')
    })

# ── Info do banco (sem expor a senha!) ────────────────────────
@app.route('/banco')
def banco():
    senha = os.getenv('DB_PASSWORD', 'NAO_CONFIGURADA')
    # Mascara a senha — mostra só que ela existe, não o valor
    return jsonify({
        "host": os.getenv('DB_HOST', 'localhost'),
        "usuario": os.getenv('DB_USER', 'user'),
        "senha_configurada": senha != 'NAO_CONFIGURADA'
    })

# ── Info da API Key (mascarada) ───────────────────────────────
@app.route('/api-key')
def api_key():
    chave = os.getenv('API_KEY', 'NAO_CONFIGURADA')
    # Mostra só o começo e o fim: "abcd1234efgh5678" → "abcd****5678"
    mascarada = chave[:4] + "****" + chave[-4:] if len(chave) > 8 else "****"
    return jsonify({
        "chave_configurada": chave != 'NAO_CONFIGURADA',
        "preview": mascarada
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

    # ── Teste para commit ────────────────────────────────────────────