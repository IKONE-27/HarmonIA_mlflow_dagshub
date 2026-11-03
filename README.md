# HarmonIA — Configuration MLflow et DagsHub

Projet : classification de chansons par genre musical et suggestion
de genres similaires pour le client fictif Musical Stream.

Ce dépôt individuel appartient à IKONE-27 et s'inscrit dans le
projet HarmonIA de l'équipe 5.

## Liens du projet

- GitHub :
  https://github.com/IKONE-27/HarmonIA_mlflow_dagshub
- DagsHub :
  https://dagshub.com/IKONE-27/HarmonIA_mlflow_dagshub
- Interface publique MLflow :
  https://dagshub.com/IKONE-27/HarmonIA_mlflow_dagshub.mlflow/

## Configuration vérifiée le 3 novembre 2026

- Notebook exécuté dans Google Colab.
- Dépôt GitHub public connecté à DagsHub.
- Connexion du client MLflow au serveur de suivi DagsHub.
- Enregistrement d'une exécution de test.
- Consultation de cette exécution en navigation privée,
  sans connexion à DagsHub.

Versions observées lors du test :
- Python : 3.13.18
- MLflow, client Python : 3.17.2
- DagsHub, client Python : 0.7.3

## Preuve de fonctionnement

Dans l'interface MLflow, ouvrir :

- Expérience : HarmonIA_Test_Configuration
- Exécution : verification_colab_dagshub
- Statut : Finished
- Métrique technique : test_connexion = 1

Cette métrique vérifie l'enregistrement d'une valeur de test.
Elle ne représente ni une accuracy ni un F1-score.

## Notebook

Le fichier HarmonIA_MLflow_DagsHub.ipynb contient :
1. L'installation des bibliothèques MLflow et DagsHub.
2. La vérification des imports et des versions.
3. La configuration de la connexion à DagsHub.
4. Une exécution de test sans entraînement.
5. Les cellules et les anciennes sorties du notebook de modélisation
   HarmonIA, conservées comme base de travail.

Les entraînements n'ont pas été réexécutés dans le cadre du test
de configuration. Leur suivi MLflow reste à intégrer.

## Refaire uniquement le test de configuration dans Colab

1. Télécharger le notebook et l'importer dans Google Colab.
2. Enregistrer une copie dans Google Drive.
3. Exécuter les cellules d'installation et de vérification des versions.
4. Exécuter la cellule de connexion et s'authentifier avec un compte
   disposant des droits d'écriture sur ce dépôt DagsHub.
5. Exécuter la cellule du test de configuration.

Une nouvelle exécution sera créée à chaque lancement de la cellule
de test. Il n'est pas nécessaire d'exécuter tout le notebook pour
vérifier la connexion.

## Données de modélisation

Les cellules de modélisation nécessitent le fichier :
spotify_2015_2025_85k-selected-columns.csv

Ce CSV n'est pas inclus dans ce dépôt à cette étape.
Il n'est pas nécessaire pour le test de connexion MLflow.

## Sécurité

Aucun token ni mot de passe ne doit être écrit dans le notebook
ou publié dans le dépôt.

Les sorties contenant un lien temporaire d'autorisation doivent
être effacées avant de publier une nouvelle version du notebook.
