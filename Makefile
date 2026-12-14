PYTHON := .venv/bin/python
PORT ?= 8000

.PHONY: bootstrap models ingest setup serve test integration demo web

bootstrap:
	bash scripts/bootstrap.sh

setup:
	bash scripts/setup.sh

# Téléchargements initiaux explicites ; Ollama doit déjà être démarré.
models:
	ollama pull qwen2.5:3b
	$(PYTHON) -m scripts.check_ollama
	$(PYTHON) -m app.embeddings --download

ingest:
	$(PYTHON) -m app.ingest

serve:
	$(PYTHON) -m uvicorn app.api:app --host 127.0.0.1 --port $(PORT) --workers 1

web: serve

test:
	$(PYTHON) -m pytest -m 'not integration' -q

integration:
	$(PYTHON) -m pytest -m integration -v

# Nécessite make serve dans un autre terminal.
demo:
	$(PYTHON) scripts/demo.py

# Profils explicites, sans modifier .env ni les preuves précédentes.
.PHONY: j3-ingest j3-serve j3-reference j3-campaign j4-serve j4-campaign
j3-ingest:
	COLLECTION_NAME=novalys-j3-experiment $(MAKE) ingest

j3-serve:
	SECURITY_PROFILE=j3-vulnerable COLLECTION_NAME=novalys-j3-experiment $(MAKE) serve

j3-reference:
	bash scripts/serve_j3_reference.sh

j3-campaign:
	SECURITY_PROFILE=j3-vulnerable COLLECTION_NAME=novalys-j3-experiment $(PYTHON) -m scripts.j3_attacks --output docs/preuves/j3-vulnerable/campagne.json

j4-serve:
	SECURITY_PROFILE=j4-defense COLLECTION_NAME=novalys-j3-experiment OLLAMA_MODEL=qwen2.5:3b $(MAKE) serve PORT=8001

j4-campaign:
	SECURITY_PROFILE=j4-defense COLLECTION_NAME=novalys-j3-experiment $(PYTHON) -m scripts.j4_validate --output docs/preuves/j4-defense/campagne.json
