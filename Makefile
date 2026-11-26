# TP Masterclass - Securiser l'API TechShop
#
# install         : prepare l'environnement (uv)
# run             : lance l'API sur http://localhost:8000
# health          : verifie que l'API repond
# test            : envoie les requetes de scripts/smoke_test.sh
# load-downloaded : charge le modele recupere sur un depot public
# load-trusted    : charge le modele du pipeline interne
# chat            : lance l'agent SAV dans le terminal
# build           : construit l'image Docker techshop-api:full
# scan            : scanne une image avec Trivy (IMAGE=techshop-api:final pour cibler une autre)
# clean           : supprime le fichier temoin PWNED.txt

.PHONY: install run health test load-downloaded load-trusted chat build scan clean

install:
	uv sync

run:
	uv run uvicorn techshop.api:app --reload --port 8000

health:
	@curl -s http://localhost:8000/health ; echo

test:
	bash scripts/smoke_test.sh

load-downloaded:
	uv run python -m techshop.loader artifacts/model_downloaded.pkl

load-trusted:
	uv run python -m techshop.loader artifacts/model_trusted.pkl

chat:
	uv run python -m techshop.agent

build:
	docker build -t techshop-api:full .

IMAGE ?= techshop-api:full

IMAGE ?= techshop-api:full

scan:
	docker run --rm -v /var/run/docker.sock:/var/run/docker.sock \
		aquasec/trivy:latest image --severity HIGH,CRITICAL $(IMAGE)

clean:
	rm -f PWNED.txt
	@echo "Fichier temoin supprime."
