#!/usr/bin/env bash
# Solution de l'acte 2 : les requetes de test.
# Lancez : make test
echo "=== 1. Requete VALIDE ============================="
curl -s -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d '{"text": "Bonjour le monde", "temperature": 0.5}'
echo
echo "=== 2. Champ MANQUANT (temperature absente) ======="
curl -s -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d '{"text": "Bonjour le monde"}'
echo
echo "=== 3. MAUVAIS TYPE (temperature = texte) ========="
curl -s -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d '{"text": "Bonjour", "temperature": "chaud"}'
echo
echo "=== 4. HORS BORNES (temperature = 9999) ==========="
curl -s -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d '{"text": "Bonjour", "temperature": 9999}'
echo
echo "=== 5. HORS PALIER (temperature = 0.3) ============"
curl -s -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d '{"text": "Bonjour", "temperature": 0.3}'
echo
