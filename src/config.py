import pathlib

RACINE_PROJET = pathlib.Path(__file__).resolve().parent.parent
DATA_DIR = RACINE_PROJET / "data"
FICHIER_BRUT = DATA_DIR / "2016_Building_Energy_Benchmarking.csv"
COLONNES_ENERGIE = ["SteamUse(kBtu)", "NaturalGas(kBtu)", "Electricity(kBtu)"]

FEATURES = ["groupe_usage", "a_un_parking", "a_le_gaz", "a_la_vapeur", "quartier", "PrimaryPropertyType", "PropertyGFATotal"]

ANNEE_RELEVE = 2016