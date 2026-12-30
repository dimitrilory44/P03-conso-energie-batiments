import pathlib

RACINE_PROJET = pathlib.Path(__file__).resolve().parent.parent
DATA_DIR = RACINE_PROJET / "data"
DOCUMENTS_DIR = RACINE_PROJET / "docs"
FICHIER_BRUT = DATA_DIR / "2016_Building_Energy_Benchmarking.csv"

ANNEE_RELEVE = 2016
COLONNES_ENERGIE = ["SteamUse(kBtu)", "NaturalGas(kBtu)", "Electricity(kBtu)"]

FEATURES = ["groupe_usage", "a_un_parking", "a_le_gaz", "a_la_vapeur", "quartier", "PrimaryPropertyType", "PropertyGFATotal"]

# Meilleurs réglages trouvés par validation croisée (notebook 02)
REGLAGES_SVM = {"C": 30, "epsilon": 0.1, "gamma": 0.01}