# Contexte pour Claude

Projet de la formation AI Engineer : **P03 – Prédire la consommation énergétique de bâtiments**.

## Énoncé (résumé)

- À partir d'un jeu de données de bâtiments (CSV, une ligne par bâtiment), prédire leur consommation d'énergie à partir de leurs caractéristiques structurelles (surface, usage, âge, nombre d'étages…), pour éviter des relevés coûteux.
- Il s'agit d'un problème de **régression supervisée**.
- Le livrable principal est un notebook Jupyter construit à partir du template fourni, en 4 parties :
  1. Analyse exploratoire
  2. Feature engineering et préparation des features
  3. Comparaison de plusieurs modèles supervisés
  4. Optimisation du meilleur modèle et interprétation

## Compétences travaillées

- Analyse exploratoire avec pandas : valeurs manquantes, colonnes constantes, outliers, statistiques descriptives
- Visualisations avec Matplotlib et Seaborn (distributions, boxplots, pairplots, heatmap de corrélation)
- Feature engineering : créer de nouvelles variables à partir de celles qui existent
- Préparation des données : encodage des variables catégorielles, scaling, séparation X / y
- Comparaison de modèles avec scikit-learn (baseline, modèle linéaire, modèle à arbres, SVM) en validation croisée
- Métriques de régression : R², MAE, RMSE, sur train et test
- Optimisation des hyperparamètres (GridSearch) et importance des features

## Façon de travailler

- Je suis en formation et il me manque encore des bases en Python : explique-moi tes choix avant de coder, et propose plutôt que d'imposer.
- **Ne fais pas le projet à ma place.** Pas de solution directe : donne-moi plutôt un exemple concret sur un sujet voisin (par exemple des prix d'appartements), que je transpose ensuite à mon cas. Relis mon code et challenge mes choix.
- Si je délègue trop ou si je valide sans comprendre, recadre-moi.
- Reformuler une consigne m'aide à la comprendre : n'hésite pas à le faire.
- J'apprends beaucoup par le visuel : privilégie les schémas et les exemples concrets.
- Python 3.12, environnement géré avec `uv` (`uv add <paquet>`, `uv run ...`).
- L'exploration va dans `notebooks/`, le code réutilisable dans `src/` (seulement une fois qu'il fonctionne et qu'il est réutilisé), les données dans `data/` (non versionnées).
- Les documents à déposer sur OpenClassrooms vont dans `livrables/` (non versionnés).

## Points d'attention

- **Fuite de données** : ne pas utiliser comme features des colonnes qui découlent directement de la cible (relevés de consommation par source d'énergie, par exemple). Une feature doit être connue *avant* la mesure de consommation.
- Vérifier le périmètre des bâtiments à garder (usage, type de bâtiment) avant de modéliser.
- La cible est probablement très asymétrique : regarder sa distribution et envisager une transformation (logarithme).
- Le scaling et l'encodage se font après la séparation train / test (idéalement dans un `Pipeline`), pour ne pas faire fuiter d'information du jeu de test.
- Toujours comparer les modèles à une baseline (`DummyRegressor`).
- Le contenu propre à OpenClassrooms (consignes du template, énoncé) ne doit pas être publié sur GitHub : dans le notebook versionné, les consignes sont réécrites avec mes mots sous forme de titres de sections.