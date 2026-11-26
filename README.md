# techshop-api — TP Masterclass « Sécurisation des APIs »

Le service de scoring d'avis clients de TechShop. Vous le reprenez en
l'état, tel qu'il a été livré.

## Démarrage

```bash
uv sync
cp .env.example .env   # puis collez la clé Groq fournie par le formateur
```

Dans un premier terminal :

```bash
make run
```

Dans un second :

```bash
make health
```

## Structure

```
src/techshop/
├── model.py        le faux modèle (fourni)
├── api.py          l'API FastAPI (fournie, vulnérable)
├── loader.py       le chargeur de modèle (fourni, vulnérable)
├── llm_client.py   le client Groq (fourni)
├── schemas.py      À VOUS
├── integrity.py    À VOUS
├── prompts.py      À VOUS
└── agent.py        À VOUS (la boucle de chat est en place)
scripts/
├── build_models.py fabrique les artefacts (fourni, déjà lancé)
└── smoke_test.sh   À VOUS
solutions/
└── ...             les fichiers finaux, pour comparer quand vous hésitez
artifacts/
├── model_trusted.pkl          le modèle du pipeline interne
├── model_trusted.pkl.sha256   son empreinte de confiance
└── model_downloaded.pkl       le modèle "récupéré sur un dépôt public"
```

## Commandes

| Commande | Effet |
|---|---|
| `make run` | lance l'API sur le port 8000 |
| `make health` | vérifie que l'API répond |
| `make test` | envoie les requêtes de `scripts/smoke_test.sh` |
| `make load-downloaded` | charge le modèle récupéré sur un dépôt public |
| `make load-trusted` | charge le modèle du pipeline interne |
| `make chat` | lance l'agent SAV dans le terminal |
| `make build` | construit l'image Docker |
| `make scan` | scanne l'image avec Trivy |
| `make clean` | supprime `PWNED.txt` |

## Les fichiers à remplir

Quatre fichiers de `src/techshop/` sont vides à votre arrivée.
C'est là que se joue le TP : vous les remplissez, vous testez après
chaque ajout, et vous comparez au fichier final quand vous hésitez.

Les versions finales sont dans `solutions/`. Elles sont là pour
comparer, pas pour copier : le TP n'apprend rien au copier-coller.
