#!/usr/bin/env bash
# Le trafic reçu par /predict lundi matin, rejoué en une commande : make test
# (-w affiche le code HTTP à la fin de chaque réponse)
URL=http://localhost:8000/predict

echo "=== 1. Le site web"
curl -s -w " → %{http_code}\n" -X POST $URL \
  -H "Content-Type: application/json" \
  -d '{"text": "Super produit", "temperature": 0.9}'

echo "=== 2. Un script de test oublié"
curl -s -w " → %{http_code}\n" -X POST $URL \
  -H "Content-Type: application/json" \
  -d '{"text": "Super produit", "temperature": "chaud"}'

echo "=== 3. La nouvelle app mobile"
curl -s -w " → %{http_code}\n" -X POST $URL \
  -H "Content-Type: application/json" \
  -d '{"text": "Super produit", "temperature": 90}'

echo "=== 4. Une adresse IP inconnue"
python3 -c 'import json; print(json.dumps({"text": "a" * 200000, "temperature": 0.9}))' \
  | curl -s -o /dev/null -w " → %{http_code} (%{size_upload} octets reçus)\n" \
    -X POST $URL -H "Content-Type: application/json" -d @-
