"""Le chargeur de modele de TechShop.

ETAT DE DEPART : ce script charge un fichier .pkl SANS AUCUNE VÉRIFICATION.

Or charger un .pkl, c'est exécuter le code qu'il contient. Si le fichier a
été fabriqué par un attaquant, son code s'exécute ICI, à la ligne
pickle.load(f), avant même que le modèle ne soit utilisé.

Usage :
    python -m techshop.loader artifacts/model_downloaded.pkl   (le "telecharge")
    python -m techshop.loader artifacts/model_trusted.pkl      (le pipeline interne)

Ou via le Makefile :
    make load-downloaded
    make load-trusted
"""

import pickle
import sys


def load_model(path: str):
    """Charge le modèle depuis le disque."""
    print(f"[serving] Chargement du modèle depuis {path} ...")
    with open(path, "rb") as f:
        model = pickle.load(f)
    print("[serving] Modèle chargé.")
    return model


def main():
    if len(sys.argv) != 2:
        print("Usage : python -m techshop.loader <chemin_du_modele.pkl>")
        sys.exit(1)
    load_model(sys.argv[1])
    print("[serving] Service prêt.")


if __name__ == "__main__":
    main()
