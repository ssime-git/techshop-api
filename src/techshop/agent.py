"""L'agent SAV de TechShop.

La boucle de conversation est fournie : elle lit le message du client
dans le terminal, l'envoie à handle_message et affiche la réponse.

À vous d'écrire handle_message au chapitre 4, après avoir écrit le
SYSTEM_PROMPT dans prompts.py.
"""

from techshop.llm_client import chat


def handle_message(user_message: str) -> str:
    """Traite un message client et renvoie la reponse de l'agent."""
    # TODO : envoyez le message au LLM et renvoyez sa réponse.
    raise NotImplementedError("handle_message n'est pas encore écrite.")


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
