# Prédire la consommation énergétique de bâtiments

> _En une ou deux phrases : ce que fait le projet et avec quel type de modèle._

## Contexte

Projet de la formation AI Engineer (OpenClassrooms) : _à compléter (objectif du projet, d'où viennent les données, pourquoi prédire plutôt que mesurer)._

## Approche

1. **Analyse exploratoire** : _à compléter (colonnes gardées ou supprimées et pourquoi, périmètre des bâtiments retenus, outliers)._
2. **Feature engineering** : _à compléter (nouvelles variables créées et leur intérêt)._
3. **Préparation des données** : _à compléter (traitement de la cible, encodage, scaling, séparation train / test)._
4. **Comparaison des modèles** : _à compléter (modèles testés, baseline, validation croisée, métriques)._
5. **Optimisation et interprétation** : _à compléter (hyperparamètres testés, features les plus importantes)._

**Organisation du code** : _à compléter (rôle du notebook et des modules de `src/`)._

## Résultats

_Graphique principal (à placer dans `docs/`)._

| Modèle | R² (test) | MAE (test) | RMSE (test) |
|---|---|---|---|
| Baseline (`DummyRegressor`) | | | |
| | | | |
| | | | |

- _Meilleur modèle et pourquoi._
- _Features les plus importantes._
- _Limites._

## Stack technique

Python 3.12 · uv · Jupyter · pandas · NumPy · Matplotlib · Seaborn · scikit-learn

## Lancer le projet

### Prérequis

- Python 3.12
- [uv](https://docs.astral.sh/uv/) pour gérer l'environnement

### Installation (une seule fois)

Toutes les commandes se lancent depuis la racine du projet (le dossier qui contient `pyproject.toml`).

1. Installer les dépendances :
```powershell
uv sync
```

2. Placer le jeu de données (fourni avec l'énoncé, non versionné) dans `data/` : _nom du fichier à préciser._

### Utilisation

Lancer JupyterLab :

```powershell
uv run jupyter lab
```

Puis ouvrir `notebooks/_nom_du_notebook_.ipynb` et exécuter les cellules dans l'ordre.

## Structure

```
docs/         graphiques utilisés dans le README
data/         jeu de données (non versionné)
livrables/    documents à déposer sur OpenClassrooms (non versionnés)
notebooks/    analyse pas à pas
src/          code réutilisable
```

## Ce que j'ai appris

**Analyse exploratoire**
- _à compléter_

**Préparation des données et feature engineering**
- _à compléter_

**Modélisation et évaluation**
- _à compléter_

**Difficultés rencontrées**
- _à compléter_