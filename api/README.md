# HarmonIA — API de classification de genres musicaux

API FastAPI qui sert le modèle Gradient Boosting optimisé (`models/pipeline_final.joblib`).
Entrez un titre : l'API renvoie le genre prédit et les chansons proches du catalogue.

## Lancer avec Python (Python 3.12 recommandé)

    cd api
    pip install -r requirements.txt
    uvicorn app.main:app

Documentation interactive : http://localhost:8000/docs

## Lancer avec Docker

    cd api
    docker build -t harmonia-api .
    docker run -p 8000:8000 harmonia-api

## Endpoints

- GET  /health : le service répond
- GET  /ready : le modèle est chargé
- GET  /similar?titre=... : genre prédit et chansons similaires (options : artiste, n)
- POST /v1/predict : genre prédit à partir des 9 variables audio

## Exemple

Dans /docs, ouvrez GET /similar et entrez le titre `Read site support play`.

## Limites

Données synthétiques ; F1 macro d'environ 0,08 (cible 0,12) ; la variable popularity doit être connue ;
la similarité repose seulement sur les 9 variables audio.