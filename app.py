from flask import Flask, jsonify, redirect
from googleapiclient.discovery import build
import os

app = Flask(__name__)

# ID da pasta onde estão os jogos no seu Drive
ID_PASTA_JOGOS = '1ca7877YRo8fxSmmjIBvV05yxoVWS-AAM'

# A API Key é lida do ambiente para maior segurança
API_KEY = os.environ.get('GOOGLE_API_KEY', 'SUA_API_KEY_AQUI')

def listar_jogos_drive():
    # Construir o serviço usando a API Key
    service = build('drive', 'v3', developerKey=API_KEY)
    
    # Query para buscar arquivos dentro da pasta
    query = f"'{ID_PASTA_JOGOS}' in parents and trashed = false"
    results = service.files().list(q=query, fields="files(id, name)").execute()
    
    jogos = []
    for item in results.get('files', []):
        jogos.append({
            "titulo": item['name'].replace('.zip', '').replace('.rar', ''),
            "drive_id": item['id'],
            "plataforma": "PS2"
        })
    return jogos

@app.route('/')
def index():
    # Redireciona a raiz para a nossa API, evitando o erro 404
    return redirect('/api/jogos')

@app.route('/api/jogos', methods=['GET'])
def listar_jogos():
    try:
        return jsonify(listar_jogos_drive())
    except Exception as e:
        return jsonify({"erro": str(e)}), 500

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)