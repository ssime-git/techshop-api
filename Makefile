# TP Masterclass - Securiser l'API TechShop
#
# install         : prepare l'environnement (uv)
# run             : lance l'API sur http://localhost:8000
# health          : verifie que l'API repond
# test            : envoie les requetes de scripts/smoke_test.sh
# load-v1        : charge artifacts/model_v1.pkl (le pipeline TechShop)
# load-v2        : charge artifacts/model_v2.pkl (celui ajoute par Karim)
# chat            : lance l'agent SAV dans le terminal
# build           : construit l'image Docker techshop-api:full
# scan            : scanne une image avec Trivy (IMAGE=techshop-api:final pour cibler une autre)
# clean           : supprime le fichier temoin PWNED.txt

.PHONY: install run health test load-v1 load-v2 chat build scan clean

install:
	uv sync

run:
	uv run uvicorn techshop.api:app --reload --port 8000

health:
	@curl -s http://localhost:8000/health ; echo

test:
	bash scripts/smoke_test.sh

load-v1:
	uv run python -m techshop.loader artifacts/model_v1.pkl

load-v2:
	uv run python -m techshop.loader artifacts/model_v2.pkl

chat:
	uv run python -m techshop.agent

build:
	docker build -t techshop-api:full .

IMAGE ?= techshop-api:full

scan:
	docker run --rm -v /var/run/docker.sock:/var/run/docker.sock -v trivy-cache:/root/.cache/ \
		aquasec/trivy:latest image --severity HIGH,CRITICAL $(IMAGE)

clean:
	rm -f PWNED.txt
	@echo "Fichier temoin supprime."
