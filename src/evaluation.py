from sklearn.model_selection import cross_val_predict, cross_validate
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
from sklearn.inspection import permutation_importance
import numpy as np
import pandas as pd

def evaluer_sur_test(modele, X_test, y_test):
    """Renvoie le R², la MAE et la RMSE du modèle entraîné, mesurés sur le jeu de test."""
    pred_log = modele.predict(X_test)

    pred_conso = 10 ** pred_log
    vrai_conso = 10 ** y_test

    return {
        "R²": r2_score(y_test, pred_log),
        "MAE": mean_absolute_error(vrai_conso, pred_conso),
        "RMSE": np.sqrt(mean_squared_error(vrai_conso, pred_conso))
    }

def calculer_erreurs(modele, X, y):
    """Renvoie le MAE, la RMSE et l'erreur médiane du modele."""
    # Validation
    pred_log = cross_val_predict(modele, X, y, cv=5)
    pred_conso = 10 ** pred_log
    vrai_conso = 10 ** y
    ecarts = (vrai_conso - pred_conso).abs()

    # Entraînement
    modele.fit(X, y)
    pred_log_train = modele.predict(X)
    pred_conso_train = 10 ** pred_log_train

    return {
        "MAE": mean_absolute_error(vrai_conso, pred_conso),
        "RMSE": np.sqrt(mean_squared_error(vrai_conso, pred_conso)),
        "Erreur médiane": ecarts.median(),
        "MAE entraînement": mean_absolute_error(vrai_conso, pred_conso_train),
        "RMSE entraînement": np.sqrt(mean_squared_error(vrai_conso, pred_conso_train)),
    }

def noter_r2(modele, X, y):
    """Renvoie le R² moyen d'entrainement et de validation."""
    resultat = cross_validate(modele, X, y, cv=5, scoring="r2", return_train_score=True,)
    return {
        "Entraînement": resultat["train_score"].mean(),
        "Validation": resultat["test_score"].mean()
    }

def calculer_importances(modele, X_test, y_test):
    """Renvoie la baisse moyenne du R² quand on mélange chaque feature, de la plus importante à la moins importante."""
    importance = permutation_importance(
        modele, X_test, y_test,
        n_repeats=10, random_state=42, scoring="r2",
    )
    return pd.Series(importance.importances_mean, index=X_test.columns).sort_values(ascending=False)