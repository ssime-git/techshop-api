"""Solution de l'acte 1 - loader.py"""

import pickle
import sys

from techshop.integrity import verify

EXPECTED_HASH = "artifacts/model_trusted.pkl.sha256"


def load_model(path: str):
    verify(path, EXPECTED_HASH)
    print(f"[serving] Intégrité vérifiée. Chargement de {path} ...")
    with open(path, "rb") as f:
        return pickle.load(f)


def main():
    if len(sys.argv) != 2:
        print("Usage : python -m techshop.loader <chemin_du_modele.pkl>")
        sys.exit(1)
    try:
        model = load_model(sys.argv[1])
    except ValueError as e:
        print(f"[serving] REFUSE : {e}")
        print("[serving] Le service ne démarre pas. Le payload n'a jamais été exécuté.")
        sys.exit(1)
    print(f"[serving] Modèle chargé : {model.get('name', '?')}")


if __name__ == "__main__":
    main()
