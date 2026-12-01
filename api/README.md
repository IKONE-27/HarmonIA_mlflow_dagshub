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
