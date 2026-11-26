"""Le chargeur de modele de TechShop.

ETAT DE DEPART : ce script charge un fichier .pkl SANS AUCUNE VERIFICATION.

Or charger un .pkl, c'est executer le code qu'il contient. Si le fichier a
ete fabrique par un attaquant, son code s'execute ICI, a la ligne
pickle.load(f), avant meme que le modele ne soit utilise.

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
    """Charge le modele depuis le disque."""
    print(f"[serving] Chargement du modele depuis {path} ...")
    with open(path, "rb") as f:
        model = pickle.load(f)
    print("[serving] Modele charge.")
    return model


def main():
    if len(sys.argv) != 2:
        print("Usage : python -m techshop.loader <chemin_du_modele.pkl>")
        sys.exit(1)
    load_model(sys.argv[1])
    print("[serving] Service pret.")


if __name__ == "__main__":
    main()
