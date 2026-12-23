import pandas as pd

from src.config import ANNEE_RELEVE

def age(batiments, annee_reference):
    """Retourne l'âge du bâtiment"""
    return annee_reference - batiments["YearBuilt"]

def a_un_parking(batiments):
    """Vrai si le bâtiment a un parking."""
    return batiments["PropertyGFAParking"] > 0

def utiliser_energie(conso):
    """Vrai si la consommation est positive, vide si elle est inconnue."""
    return (conso > 0).where(conso.notna())

def groupe_usage(batiments):
    """Classe chaque bâtiment selon son deuxième usage : mono-usage, avec parking ou vraie activité."""
    deuxieme_usage = batiments["SecondLargestPropertyUseType"]

    groupes = pd.Series("mono-usage", index=batiments.index)
    groupes[deuxieme_usage == "Parking"] = "avec parking"
    groupes[deuxieme_usage.notna() & (deuxieme_usage != "Parking")] = "vraie activité"
    return groupes

def ajouter_features(batiments):
    """Renvoie une copie du tableau avec toutes les features ajoutées."""
    avec_features = batiments.copy()

    avec_features["groupe_usage"] = groupe_usage(avec_features)
    avec_features["a_un_parking"] = a_un_parking(avec_features)
    avec_features["age"] = age(avec_features, ANNEE_RELEVE)
    avec_features["a_le_gaz"] = utiliser_energie(avec_features["NaturalGas(kBtu)"])
    avec_features["a_la_vapeur"] = utiliser_energie(avec_features["SteamUse(kBtu)"])

    return avec_features
