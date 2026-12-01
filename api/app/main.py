import pandas as pd
from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel

from app.model_loader import load_model
from app.utils import FEATURES, chercher, similaires

app = FastAPI(title="HarmonIA API", version="1.0")
model = load_model()


class Chanson(BaseModel):
    duration_ms: float
    popularity: float
    danceability: float
    energy: float
    loudness: float
    mode: int
    instrumentalness: float
    tempo: float
    release_year: int


def top_genres(X, n_alt=3):
    proba = model.predict_proba(X)[0]
    ordre = proba.argsort()[::-1]
    classes = model.classes_
    return {
        "genre_principal": str(classes[ordre[0]]),
        "probabilite_estimee": round(float(proba[ordre[0]]), 4),
        "genres_alternatifs": [str(classes[i]) for i in ordre[1:1 + n_alt]],
    }


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/ready")
def ready():
    return {"model_loaded": model is not None}


@app.get("/similar")
def similar(titre: str, artiste: str | None = None, n: int = Query(5, ge=1, le=20)):
    trouves = chercher(titre)
    if artiste:
        trouves = trouves[trouves["artist_name"].str.lower().str.contains(
            artiste.strip().lower(), regex=False)]
    if trouves.empty:
        raise HTTPException(status_code=404, detail=f"Aucune chanson trouvée pour « {titre} »")
    idx = trouves.index[0]
    ligne = trouves.loc[idx]
    return {
        "chanson": {"titre": ligne.track_name, "artiste": ligne.artist_name,
                    "genre_catalogue": ligne.genre},
        "prediction_modele": top_genres(trouves.loc[[idx], FEATURES]),
        "chansons_similaires": similaires(idx, n),
        "autres_correspondances": [
            {"titre": r.track_name, "artiste": r.artist_name}
            for r in trouves.iloc[1:6].itertuples()],
    }


@app.post("/v1/predict")
def predict(chanson: Chanson):
    X = pd.DataFrame([chanson.model_dump()])[FEATURES]
    return top_genres(X)