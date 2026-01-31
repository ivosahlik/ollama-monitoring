from flask import Flask, Response
import requests
from prometheus_client import Gauge, generate_latest

app = Flask(__name__)

models_running = Gauge('ollama_models_running', 'Number of running Ollama models')
model_loaded = Gauge('ollama_model_loaded', 'Model loaded state', ['model'])

OLLAMA_URL = "http://localhost:11434"

@app.route("/metrics")
def metrics():
    try:
        ps = requests.get(f"{OLLAMA_URL}/api/ps").json()
        running = len(ps.get("models", []))
        models_running.set(running)

        for m in ps.get("models", []):
            model_loaded.labels(model=m["name"]).set(1)

    except Exception:
        pass

    return Response(generate_latest(), mimetype="text/plain")

app.run(host="0.0.0.0", port=9108)
