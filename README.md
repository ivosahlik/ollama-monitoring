# Python

## 2️⃣ Nainstaluj dependencies z pyproject.toml
uv sync

# MCP Mastery with Claude and LangChain

## Ollama download

https://docs.ollama.com/quickstart#cli

```bash
brew install ollama
```

### Run model

#### deepseek-r1
https://ollama.com/library/deepseek-r1

```bash
ollama list
ollama ps

ollama pull codestral
ollama run codestral
ollama stop codestral

ollama rm codestral
```






##### Docker
pkill -f Docker


▶️ Spuštění
docker compose up

📊 Grafana

Otevři:

http://localhost:3000


login:

admin / admin


Přidej datasource:

http://localhost:9090

🔥 PromQL příklady

Počet běžících modelů:

ollama_models_running


Model loaded:

ollama_model_loaded
