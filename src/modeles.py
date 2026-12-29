from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import FunctionTransformer, OneHotEncoder, StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.svm import SVR
import numpy as np

from src.config import REGLAGES_SVM

def creer_preparation():
    """Construit la préparation des données (one-hot, vides, log10 et scaling) pour l'entrainement des modèles."""
    prepa_nombre = Pipeline([
        ("log", FunctionTransformer(np.log10)),
        ("echelle", StandardScaler()),
    ])

    return ColumnTransformer([
        ("texte", OneHotEncoder(handle_unknown="ignore", sparse_output=False), ["groupe_usage", "quartier", "PrimaryPropertyType"]),
        ("oui_non", SimpleImputer(strategy="most_frequent"), ["a_un_parking", "a_le_gaz", "a_la_vapeur"]),
        ("nombre", prepa_nombre, ["PropertyGFATotal"]),
    ])

def creer_modele(modele):
    """Assemble la préparation des données et le modèle donné en paramètre."""
    return Pipeline([
        ("preparation", creer_preparation()),
        ("modele", modele),
])

def creer_modele_final():
    """Construit le SVM avec les meilleurs réglages trouvés dans le notebook."""
    return creer_modele(SVR(**REGLAGES_SVM))
