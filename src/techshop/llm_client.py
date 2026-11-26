"""Client LLM de TechShop, branche sur Groq.

Ce fichier est fourni. Vous n'avez pas besoin de le modifier.

La clé et le modèle se règlent par le fichier .env (voir .env.example).
GROQ_API_KEY n'est lu qu'au moment de l'appel : importer ce module ne
provoque aucune erreur si la clé est absente, c'est chat() qui la réclame.
"""

import os

import httpx
from dotenv import load_dotenv

load_dotenv()

GROQ_MODEL = os.getenv("GROQ_MODEL", "allam-2-7b")
TIMEOUT = 60.0

GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"


def chat(system_prompt: str, user_message: str) -> str:
    """Envoie un tour de conversation au modele et renvoie sa reponse."""
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise RuntimeError(
            "GROQ_API_KEY n'est pas défini. "
            "Copiez .env.example en .env et collez la cle fournie par le formateur."
        )
    response = httpx.post(
        GROQ_URL,
        headers={"Authorization": f"Bearer {api_key}"},
        json={
            "model": GROQ_MODEL,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_message},
            ],
            "temperature": 0,
        },
        timeout=TIMEOUT,
    )
    if response.status_code == 401:
        # Clé absente du .env, mal copiée ou encore égale à l'exemple.
        return "[Groq] Clé refusée. Vérifiez GROQ_API_KEY dans .env, puis relancez make chat."
    if response.status_code == 429:
        # Toute la salle partage la même clé : la limite de débit de Groq
        # peut être atteinte. On le dit au lieu de planter la boucle.
        return "[Groq] Trop de requêtes en même temps. Réessayez dans quelques secondes."
    response.raise_for_status()
    return response.json()["choices"][0]["message"]["content"].strip()
