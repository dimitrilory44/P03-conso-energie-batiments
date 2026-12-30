# Prédire la consommation énergétique de bâtiments

> Prédire la consommation annuelle d'énergie de bâtiments non résidentiels de Seattle à partir de leurs caractéristiques (surface, usage, quartier, énergies utilisées), avec des modèles de régression supervisée. _Projet en cours : les features sont choisies, la modélisation reste à faire._

## Contexte

Projet de la formation AI Engineer (OpenClassrooms).

La ville de Seattle vise la neutralité carbone en 2050 et s'intéresse à la consommation de ses bâtiments non résidentiels. Les relevés de consommation coûtent cher : l'objectif est de la prédire à partir de caractéristiques déjà connues. Les données sont les relevés de 2016 (3 376 lignes, une par bâtiment ou par site), et la cible est `SiteEnergyUse(kBtu)`.

## Approche

1. **Analyse exploratoire** : 1 511 bâtiments gardés sur 3 376, après avoir retiré les logements, les campus (une ligne peut regrouper plusieurs bâtiments), les relevés non conformes et quelques valeurs incohérentes. La consommation dépend surtout de la surface et de l'usage principal : à surface égale, la médiane va de 15,8 kBtu/sf (garde-meubles) à 238,4 (hôpitaux).
2. **Feature engineering** : création de `groupe_usage` (mono-usage, avec parking ou vraie deuxième activité), `a_un_parking`, `a_le_gaz`, `a_la_vapeur` et `age`. Les quantités d'énergie et les colonnes calculées à partir de la consommation sont écartées pour éviter une fuite de données.
3. **Préparation des données** :
   - 7 features gardées : `PropertyGFATotal`, `PrimaryPropertyType`, `groupe_usage`, `quartier`, `a_un_parking`, `a_le_gaz` et `a_la_vapeur`.
   - `age`, `NumberofFloors` et `NumberofBuildings` écartées : à surface égale, elles ne sont presque pas liées à la consommation (corrélations de Spearman entre -0,09 et 0,09).
   - Cible passée en log10, car quelques bâtiments consomment énormément. Ils sont conservés : la méthode IQR en aurait retiré 164, dont 9 des 10 hôpitaux.
   - Encodage one-hot pour les catégories, qui n'ont pas d'ordre naturel. _Séparation train / test, encodage et scaling à réaliser dans un `Pipeline`._
4. **Comparaison des modèles** : _à compléter (modèles testés, baseline, validation croisée, métriques)._
5. **Optimisation et interprétation** : _à compléter (hyperparamètres testés, features les plus importantes)._

**Organisation du code** :

- `notebooks/01_analyse_exploratoire.ipynb` : exploration, nettoyage et choix du périmètre
- `notebooks/02_modelisation.ipynb` : features, préparation, puis modèles
- `src/config.py` : chemins, liste des features et constantes
- `src/donnees.py` : chargement et nettoyage des données
- `src/evaluation.py` : evalution des modèles et importance des features dans le critère de notation
- `src/features.py` : création des features
- `src/main.py` : enchaîne le chargement, la création des features, la séparation train / test, la construction du modèle finale, son entrainement, sa notation prédictif sur le test et le bilan graphique de son évolution
- `src/modeles.py` : préparation, entrainement des modèles
- `src/visualisation.py` : graphique sur l'évolution du modèle 

## Résultats

_Graphique principal (à placer dans `docs/`)._

**Comparaison des modèles** (validation croisée, 1 208 bâtiments)

| Modèle | R² | MAE (kBtu) | RMSE (kBtu) |
|---|---|---|---|
| Baseline (`DummyRegressor`) | -0.01| 6.56M| 18.1M|
| Régression linéaire | 0.724| 3.65M| 11.2M|
| Forêt aléatoire | 0.709| 3.74M| 12.7M|
| SVM | 0.724| 3.62M| 12.9M|
| **SVM réglé** | 0.742| 3.44M| 11.2M|

**Résultat final du SVM réglé** (303 bâtiments jamais vus) : R² de 0.761, MAE de 2.84M kBtu, RMSE de 8.92M kBtu.

- _Meilleur modèle et pourquoi.
- **le modèle SVM réglé** est le meilleur modèle. Il est celui qui obtient le meilleur coefficient de détermination durant la phase de validation. Les erreurs moyennes (MAE) sont aussi les plus basses.
- _Features les plus importantes._
- La surface totale et l'usage sont les plus important avant d'estimer la consommation énergétique d'un bâtiment
- _Limites._
- Le modèle est utile pour prédire la consommation des bâtiments courant mais peu fiable pour les cas rares (10 hôpitaux, 10 laboratoires, 10 restaurants) ou les petits bâtiments. 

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

2. Placer le jeu de données (fourni avec l'énoncé, non versionné) dans `data/` : `2016_Building_Energy_Benchmarking.csv`.

### Utilisation

Lancer JupyterLab :

```powershell
uv run jupyter lab
```

Puis ouvrir `notebooks/01_analyse_exploratoire.ipynb`, ensuite `notebooks/02_modelisation.ipynb`, et exécuter les cellules dans l'ordre.

Entraiment et choix du modèle final : 

```powershell
uv run python -m src.main
```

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
- Un 0 peut vouloir dire « non renseigné » (0 étage) ou être une vraie information (0 vapeur : le bâtiment n'en utilise pas).
- Distinguer une valeur fausse, à retirer, d'une valeur extrême mais réelle, à garder.

**Préparation des données et feature engineering**
- Comparer Pearson et Spearman : quelques valeurs extrêmes peuvent gonfler la première.
- Vérifier un lien à surface égale avant de garder une feature : pour le nombre d'étages, la corrélation passe de 0,43 (Pearson, consommation totale) à 0,08 (Spearman, consommation par sf).
- Repérer une fuite de données, et remplir les valeurs manquantes seulement après la séparation train / test.

**Modélisation et évaluation**
- _à compléter_

**Difficultés rencontrées**
- Distinguer le nettoyage (corriger une valeur fausse) du remplissage des valeurs manquantes.
- Passer d'une corrélation à une vraie décision sur une feature.