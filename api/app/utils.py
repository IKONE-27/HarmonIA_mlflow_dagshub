import pandas as pd
from sklearn.neighbors import NearestNeighbors
from sklearn.preprocessing import StandardScaler

FEATURES = ["duration_ms", "popularity", "danceability", "energy", "loudness",
            "mode", "instrumentalness", "tempo", "release_year"]

catalogue = pd.read_csv("data/catalogue.csv")
_scaler = StandardScaler().fit(catalogue[FEATURES])
_voisins = NearestNeighbors().fit(_scaler.transform(catalogue[FEATURES]))


def chercher(titre):
    t = titre.strip().lower()
    noms = catalogue["track_name"].str.lower()
    exact = catalogue[noms == t]
    if len(exact):
        return exact
    return catalogue[noms.str.contains(t, regex=False)]


def similaires(idx, n):
    x = _scaler.transform(catalogue.loc[[idx], FEATURES])
    dist, ids = _voisins.kneighbors(x, n_neighbors=n + 1)
    res = catalogue.iloc[ids[0]].copy()
    res["distance"] = dist[0]
    res = res[res.index != idx].head(n)
    return [{"titre": r.track_name, "artiste": r.artist_name,
             "genre": r.genre, "distance": round(float(r.distance), 3)}
            for r in res.itertuples()]