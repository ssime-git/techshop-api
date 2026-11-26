"""Le faux modèle de TechShop.

Il est factice, mais il se comporte comme un vrai : la température pilote
réellement son calcul. C'est ce qui rendra les mauvaises entrées visibles
au chapitre 2 : une température aberrante produit une réponse vide et un score
de confiance négatif, sans aucune erreur.

Ce fichier est fourni. Vous n'avez pas besoin de le modifier.
"""


class FakeModel:
    def run(self, text: str, temperature: float) -> dict:
        # La température intervient dans le calcul du budget de tokens.
        # Si ce n'est pas un nombre, cette ligne lève un TypeError :
        # le modèle plante APRÈS avoir commencé à traiter la requête.
        budget_tokens = int(120 * (1.0 - temperature / 4))

        # Score de confiance simulé : maximal à temperature 1.0, décroît
        # en s'en éloignant. Avec une température énorme, il plonge dans
        # le négatif : une valeur qui n'a aucun sens métier.
        confidence = round(1.0 - abs(temperature - 1.0) / 2, 3)

        # La réponse est tronquée au budget calculé. Avec une température
        # énorme, le budget devient négatif et la réponse est vide.
        answer = text[:budget_tokens] if budget_tokens > 0 else ""

        return {
            "answer": answer,
            "confidence": confidence,
            "budget_tokens": budget_tokens,
        }
