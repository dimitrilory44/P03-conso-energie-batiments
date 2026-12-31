# Prédire la consommation énergétique de bâtiments

> Prédire la consommation annuelle d'énergie de bâtiments non résidentiels de Seattle à partir de leurs caractéristiques (surface, usage, quartier, énergies utilisées), avec des modèles de régression supervisée.

## Contexte

Projet de la formation AI Engineer (OpenClassrooms).

La ville de Seattle vise la neutralité carbone en 2050 et s'intéresse à la consommation de ses bâtiments non résidentiels. Les relevés de consommation coûtent cher : l'objectif est de la prédire à partir de caractéristiques déjà connues. Les données sont les relevés de 2016 publiés par la [ville de Seattle](https://data.seattle.gov/Built-Environment/Building-Energy-Benchmarking-Data-2015-Present/teqw-tu6e/about_data) (3 376 lignes, une par bâtiment ou par site), et la cible est `SiteEnergyUse(kBtu)`.

## Approche

1. **Analyse exploratoire** : 1 511 bâtiments gardés sur 3 376, après avoir retiré les logements, les campus (une ligne peut regrouper plusieurs bâtiments), les relevés non conformes et quelques valeurs incohérentes. La consommation dépend surtout de la surface et de l'usage principal : à surface égale, la médiane va de 15,8 kBtu/sf (garde-meubles) à 238,4 (hôpitaux).
2. **Feature engineering** : création de `groupe_usage` (mono-usage, avec parking ou vraie deuxième activité), `a_un_parking`, `a_le_gaz`, `a_la_vapeur` et `age`. Les quantités d'énergie et les colonnes calculées à partir de la consommation sont écartées pour éviter une fuite de données.
3. **Préparation des données** :
   - 7 features gardées : `PropertyGFATotal`, `PrimaryPropertyType`, `groupe_usage`, `quartier`, `a_un_parking`, `a_le_gaz` et `a_la_vapeur`.
   - `age`, `NumberofFloors` et `NumberofBuildings` écartées : à surface égale, elles ne sont presque pas liées à la consommation (corrélations de Spearman entre -0,09 et 0,09).
   - Cible passée en log10, car quelques bâtiments consomment énormément. Ils sont conservés : la méthode IQR en aurait retiré 164, dont 9 des 10 hôpitaux.
   - Encodage one-hot pour les catégories, qui n'ont pas d'ordre naturel.
   - Surface passée en log10, puis mise à l'échelle.
   - Le tout est regroupé dans un `Pipeline`, appliqué après la séparation train / test (80 % / 20 %) pour éviter une fuite de données.
4. **Comparaison des modèles** : une régression linéaire, une forêt aléatoire et un SVM, comparés à une baseline qui prédit toujours la moyenne. Ils sont notés sur les mêmes bâtiments, en validation croisée sur 5 blocs (R², MAE et RMSE). Passer la surface en log10 fait monter le R² du modèle linéaire de 0,57 à 0,72.
5. **Optimisation et interprétation** : réglage de `Ridge` (`alpha`) et du SVM (`C`, `epsilon`, `gamma`) avec `GridSearchCV`. `Ridge` n'apporte presque rien, alors que le SVM passe de 0,724 à 0,742 de R² et surapprend moins. L'importance des features est mesurée par permutation sur le jeu de test.

**Organisation du code** :

- `notebooks/01_analyse_exploratoire.ipynb` : exploration, nettoyage et choix du périmètre
- `notebooks/02_modelisation.ipynb` : features, préparation, puis modèles
- `src/config.py` : chemins, liste des features et constantes
- `src/donnees.py` : chargement et nettoyage des données
- `src/evaluation.py` : évaluation des modèles (R², MAE, RMSE) et importance des features
- `src/features.py` : création des features
- `src/main.py` : lance le projet de bout en bout : chargement, features, entraînement du modèle final, note sur le jeu de test et graphiques bilan
- `src/modeles.py` : préparation des données et construction des modèles
- `src/visualisation.py` : graphiques bilan (prédictions et importance des features)

## Résultats

![Consommation prédite et réelle des 303 bâtiments de test](docs/predictions.png)

**Comparaison des modèles** (validation croisée, 1 208 bâtiments)

| Modèle | R² | MAE (M kBtu) | RMSE (M kBtu) |
|---|---|---|---|
| Baseline (`DummyRegressor`) | -0,01 | 6,56 | 18,1 |
| Régression linéaire | 0,724 | 3,65 | 11,2 |
| Forêt aléatoire | 0,709 | 3,74 | 12,7 |
| SVM | 0,724 | 3,62 | 12,9 |
| **SVM réglé** | **0,742** | **3,44** | **11,2** |

**Résultat final du SVM réglé** (303 bâtiments jamais vus) : R² de 0,761, MAE de 2,84 M kBtu, RMSE de 8,92 M kBtu.

- **Modèle retenu** : le SVM réglé, qui obtient le meilleur R² et l'erreur moyenne (MAE) la plus basse en validation. La régression linéaire reste une bonne alternative : presque aussi précise, et plus facile à expliquer.
- **Features les plus importantes** : la surface totale, puis l'usage principal. Les autres, prises une par une, pèsent peu.
- **Limites** : le modèle est utile pour les bâtiments courants, mais peu fiable pour les usages rares (10 hôpitaux, 10 laboratoires, 10 restaurants), les petits bâtiments et la catégorie « Other », qui mélange des bâtiments très différents.

![Importance des caractéristiques](docs/importances.png)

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

2. Placer le jeu de données 2016 (non versionné) dans `data/`, sous le nom `2016_Building_Energy_Benchmarking.csv`.

### Utilisation

Lancer JupyterLab :

```powershell
uv run jupyter lab
```

Puis ouvrir `notebooks/01_analyse_exploratoire.ipynb`, ensuite `notebooks/02_modelisation.ipynb`, et exécuter les cellules dans l'ordre.

Entraîner et évaluer le modèle final, et créer les graphiques dans `docs/` :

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
- Préparer une donnée peut compter plus que changer de modèle : avec la surface en log10, le R² du modèle linéaire passe de 0,57 à 0,72.
- Choisir un modèle avec la validation croisée, et garder le jeu de test pour la note finale.
- Repérer un surapprentissage en comparant les scores d'entraînement et de validation (0,96 contre 0,71 pour la forêt aléatoire).
- Lire plusieurs métriques ensemble : la RMSE, bien plus haute que la MAE, révèle quelques très grosses erreurs.
- Chercher d'où viennent les erreurs : 4 des 5 pires prédictions sont des bâtiments classés « Other ».

**Difficultés rencontrées**
- Distinguer le nettoyage (corriger une valeur fausse) du remplissage des valeurs manquantes.
- Passer d'une corrélation à une vraie décision sur une feature.
- Ne pas confondre entraîner un modèle (`fit`) et le régler (recherche d'hyperparamètres).
- Savoir quelles données utiliser à chaque étape : `X` ou `y`, train ou test.
