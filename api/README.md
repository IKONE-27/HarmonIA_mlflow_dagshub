# HarmonIA API

API FastAPI qui prédit le genre musical d'une chanson (12 genres) à partir de
neuf caractéristiques audio, propose trois genres alternatifs et retrouve des
chansons proches dans un catalogue de démonstration. Le modèle (Gradient Boosting
optimisé, fichier `models/pipeline_final.joblib`) est un prototype expérimental :
sur le test, F1 macro 0,0811 et accuracy 0,0822, soit un niveau proche du hasard.
Il ne doit pas être utilisé pour classer un catalogue sans vérification humaine.

## Endpoints

- `GET /health` : vérifie que le service répond (`{"status": "ok"}`).
- `GET /ready` : indique si le modèle est chargé.
- `GET /similar` : paramètres `titre`, `artiste` (facultatif) et `n` (1 à 20, 5 par
  défaut). La recherche essaie d'abord le titre exact, puis un titre partiel, et
  retient la première chanson trouvée. Elle renvoie cette chanson, la prédiction du
  modèle et les chansons proches avec leur distance. Un titre introuvable donne une
  erreur 404.
- `POST /v1/predict` : reçoit les neuf variables (`duration_ms`, `popularity`,
  `danceability`, `energy`, `loudness`, `mode`, `instrumentalness`, `tempo`,
  `release_year`) et renvoie `genre_principal`, `probabilite_estimee` et
  `genres_alternatifs`. Une entrée invalide donne une erreur 422.

Les versions de scikit-learn (1.6.1), pandas et numpy sont épinglées dans
`requirements.txt` pour que le modèle se recharge correctement. Les commandes
doivent être lancées depuis le dossier `api/`, car le catalogue est lu dans
`data/catalogue.csv`. Retour au [README du dépôt](../README.md).

## Récupérer le projet

    git clone https://github.com/IKONE-27/HarmonIA_mlflow_dagshub.git
    cd HarmonIA_mlflow_dagshub/api

## Lancer avec Python (Python 3.12 recommandé)

    python -m venv .venv
    .venv\Scripts\activate          (Mac/Linux : source .venv/bin/activate)
    pip install -r requirements.txt
    uvicorn app.main:app

## Lancer avec Docker
 
Prérequis : Docker Desktop installé et **lancé** (attendre « Engine running »).
Les commandes se font depuis le dossier `api/` (là où se trouve le `Dockerfile`).
 
    cd api
    docker build -t harmonia-api .
    docker run -p 8000:8000 harmonia-api
 
Le point final de `docker build` est obligatoire.
 
Pour arrêter le conteneur : `Ctrl+C` dans le terminal.
 
### Erreurs fréquentes
 
- `failed to connect to the docker API` : Docker Desktop n'est pas démarré.
- `requires 1 argument` : le point final manque, ou la commande est lancée hors du dossier `api/`.
- `port is already allocated` : un autre programme utilise le port 8000. Arrêtez-le ou utilisez `-p 8001:8000` puis ouvrez http://localhost:8001/docs.

Ouvrir ensuite http://localhost:8000/docs et tester `GET /similar` avec un titre, par exemple `Future choice whatever`.

## Tester les endpoints

Avec l'API lancée (`uvicorn app.main:app` ou Docker), ouvrez http://localhost:8000/docs et testez `GET /similar` avec le titre `Future choice whatever`.

Ou directement dans le navigateur :

    http://localhost:8000/similar?titre=Future%20choice%20whatever

Tests automatiques (depuis le dossier `api/`, environnement virtuel actif) :

    python -m pytest
