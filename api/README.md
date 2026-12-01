## Récupérer le projet

    git clone https://github.com/IKONE-27/HarmonIA_mlflow_dagshub.git
    cd HarmonIA_mlflow_dagshub/api

## Lancer avec Python (Python 3.12 recommandé)

    python -m venv .venv
    .venv\Scripts\activate          (Mac/Linux : source .venv/bin/activate)
    pip install -r requirements.txt
    uvicorn app.main:app

Ouvrir ensuite http://localhost:8000/docs

## Tester les endpoints

    GET /similar?titre=Future choice whatever
    pytest