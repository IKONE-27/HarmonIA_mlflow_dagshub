# HarmonIA — Classification de genres musicaux

Projet de classification de chansons par genre musical, avec suggestion de genres
alternatifs et de chansons proches, pour le client fictif Musical Stream.

Dépôt du projet HarmonIA de l'équipe 5 (Koné Kolo Kagniaidjou Nel-Anthony et
Dagnogo Yaqoub), cours « Projet IA : Méthodologie et déploiement », session
Automne 2026.

## Résultat en bref

- Modèle retenu : Gradient Boosting optimisé (scikit-learn 1.6.1), 12 genres,
  9 variables audio en entrée.
- Test : F1 macro 0,0811 et accuracy 0,0822. Les cibles du contrat (F1 macro
  ≥ 0,12 et accuracy > 0,12) ne sont pas atteintes : le modèle se situe au niveau
  du hasard (1/12 ≈ 0,083).
- Latence médiane : 0,0024 s pour le pipeline et 0,0063 s pour l'API (mesure
  locale). La cible de 0,1 s est atteinte.
- Solution : API FastAPI testée (6 tests pytest) et image Docker. Aucune mise en
  ligne infonuagique.
- Usage : prototype expérimental. Les prédictions doivent être vérifiées par un
  humain.

## Contenu du dépôt

- `api/` : API FastAPI, modèle sérialisé, catalogue de démonstration, tests et
  Dockerfile. Voir [api/README.md](api/README.md).
- `HarmonIA_Jalon2_Optimisation.ipynb` : préparation des données, comparaison des
  modèles, optimisation et évaluation (Jalon 2).
- `HarmonIA_MLflow_DagsHub.ipynb` : configuration du suivi MLflow et DagsHub.
- `.gitignore`.

## Démarrage rapide

Depuis le dossier `api/` (Docker Desktop lancé) :

    docker build -t harmonia-api .
    docker run -p 8000:8000 harmonia-api

Ouvrir ensuite http://localhost:8000/docs et tester `GET /similar` avec le titre
`Future choice whatever`. L'installation sans Docker, les erreurs fréquentes et
les tests sont décrits dans [api/README.md](api/README.md).

## Liens du projet

- GitHub : https://github.com/IKONE-27/HarmonIA_mlflow_dagshub
- DagsHub : https://dagshub.com/IKONE-27/HarmonIA_mlflow_dagshub
- Interface MLflow : https://dagshub.com/IKONE-27/HarmonIA_mlflow_dagshub.mlflow/

## Suivi des expériences

- Campagne MLflow : `HarmonIA_Jalon2_20261112_225027_b52cc2`, soit 8 exécutions
  (cinq références, deux recherches d'hyperparamètres et une exécution finale).
- Exécution finale : `0ec322b618d545c3a85a32d6687808f9`.
- Le modèle est conservé en fichier joblib (`api/models/pipeline_final.joblib`),
  sans Model Registry. Le commit Git n'était pas enregistré lors des calculs.

## Données et attribution

Jeu de données : *Spotify Music Analytics Dataset (2015–2025)* de Rohit Kumar,
Kaggle, 85 000 chansons synthétiques, licence CC BY 4.0.
https://www.kaggle.com/datasets/rohiteng/spotify-music-analytics-dataset-20152025

Le CSV d'origine n'est pas inclus. Le fichier `api/data/catalogue.csv` (84 979
chansons) en est une version modifiée : les 21 chansons sans titre ont été exclues
et seules les colonnes utiles à l'API ont été conservées.

## Limites

- Données synthétiques : aucune garantie sur de vraies chansons.
- Performance au niveau du hasard ; probabilités non calibrées.
- Séparation par chanson et non par artiste ; jeu de test déjà consulté dans
  l'historique du projet.
- La variable `popularity` doit être connue au moment de la prédiction.
- La similarité repose sur neuf variables audio et n'est pas validée musicalement.
- Latence mesurée en local seulement ; pas d'authentification ni de journalisation.
- Réduction de la curation (−50 %) et satisfaction (≥ 4/5) non mesurées.

## Sécurité

Aucun token ni mot de passe ne doit figurer dans un notebook ou dans le dépôt.
Effacer les sorties contenant un lien temporaire d'autorisation avant de publier
un notebook.
