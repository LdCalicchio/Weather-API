import os
import requests
from flask import Flask, jsonify
from dotenv import load_dotenv
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from flask_caching import Cache

load_dotenv()

app = Flask(__name__)

base_vc_url = 'https://weather.visualcrossing.com/VisualCrossingWebServices/rest/services/timeline'
api_key = os.getenv('VC_API_KEY')
redis_url = os.getenv('REDIS_URL')

cache_config = {
    "CACHE_TYPE": "RedisCache",
    "CACHE_REDIS_URL": redis_url,
    "CACHE_DEFAULT_TIMEOUT": 300
}

app.config.from_mapping(cache_config)
cache = Cache(app)


limiter = Limiter(
    get_remote_address,
    app=app,
    default_limits=['2 per minute', '1 per second'],
    storage_uri="memory://",
    strategy="fixed-window"
)

@app.get('/weather_api/<location>', defaults={'date1': None, 'date2': None})
@app.get('/weather_api/<location>/<date1>', defaults={'date2': None})
@app.get('/weather_api/<location>/<date1>/<date2>')
@cache.cached(timeout=43200)
def get_weather(location, date1, date2):
    # Constrói a URL baseada nos parâmetros de rota existentes
    url = f"{base_vc_url}/{location}"
    if date1:
        url += f"/{date1}"
    if date2:
        url += f"/{date2}"

    # Usa um dicionário para os Query Parameters (Melhor prática)
    params = {
        "key": api_key,
        "unitGroup": "metric",
        "lang": "pt"
    }

    response = requests.get(url, params=params)
    
    # Retorna o JSON da resposta ou o erro, serializado corretamente para o Flask
    if response.ok:
        return jsonify(response.json())
    return jsonify({"error": response.text, "status": response.status_code}), response.status_code
