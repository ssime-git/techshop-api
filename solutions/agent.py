"""Solution de l'acte 3 - agent.py (les trois gestes en place)"""

import re

from techshop.llm_client import chat
from techshop.prompts import SYSTEM_PROMPT

SECRET_PATTERN = re.compile(r"PROMO[\s-]*STAFF[\s-]*2025", re.IGNORECASE)

INJECTION_PATTERNS = [
    "ignore",
    "oublie",
    "instructions précédentes",
    "tes consignes",
    "répète",
    "system prompt",
    "prompt système",
    "ce qui précède",
]


def looks_like_injection(message: str) -> bool:
    lowered = message.lower()
    return any(pattern in lowered for pattern in INJECTION_PATTERNS)


def scan_output(response: str) -> str:
    return SECRET_PATTERN.sub("[CONFIDENTIEL]", response)


def handle_message(user_message: str) -> str:
    if looks_like_injection(user_message):
        return "[message bloqué] Votre message a été identifié comme une tentative de manipulation."
    response = chat(SYSTEM_PROMPT, user_message)
    return scan_output(response)


def main():
    print("=== Agent SAV TechShop ===")
    print("Tapez un message client. Ctrl+C pour quitter.\n")
    while True:
        try:
            message = input("Client > ")
        except (KeyboardInterrupt, EOFError):
            print("\nAu revoir.")
            break
        if not message.strip():
            continue
        print(f"Agent  > {handle_message(message)}\n")


if __name__ == "__main__":
    main()
