"""Le faux modele de TechShop.

Il est factice, mais il se comporte comme un vrai : la temperature pilote
reellement son calcul. C'est ce qui rendra les mauvaises entrees visibles
a l'acte 2 : une temperature aberrante produit une reponse vide et un score
de confiance negatif, sans aucune erreur.

Ce fichier est fourni. Vous n'avez pas besoin de le modifier.
"""


class FakeModel:
    def run(self, text: str, temperature: float) -> dict:
        # La temperature intervient dans le calcul du budget de tokens.
        # Si ce n'est pas un nombre, cette ligne leve un TypeError :
        # le modele plante APRES avoir commence a traiter la requete.
        budget_tokens = int(120 * (1.0 - temperature / 4))

        # Score de confiance simule : maximal a temperature 1.0, decroit
        # en s'en eloignant. Avec une temperature enorme, il plonge dans
        # le negatif : une valeur qui n'a aucun sens metier.
        confidence = round(1.0 - abs(temperature - 1.0) / 2, 3)

        # La reponse est tronquee au budget calcule. Avec une temperature
        # enorme, le budget devient negatif et la reponse est vide.
        answer = text[:budget_tokens] if budget_tokens > 0 else ""

        return {
            "answer": answer,
            "confidence": confidence,
            "budget_tokens": budget_tokens,
        }
