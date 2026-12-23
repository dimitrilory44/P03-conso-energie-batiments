import pandas as pd
import numpy as np
import logging

logger = logging.getLogger(__name__)

from src.config import FICHIER_BRUT, COLONNES_ENERGIE

def charger_batiments_conso():
    """Lit le CSV brut et renvoie les bâtiments non résidentiels nettoyés."""
    building_consumption = pd.read_csv(FICHIER_BRUT)
    logger.info("Lignes : %d brutes → %d après nettoyage", len(building_consumption), len(nettoyer(building_consumption)))
    return nettoyer(building_consumption)

def nettoyer(building_consumption):
    """Applique les filtres et corrections de l'analyse exploratoire.

        Reçoit le DataFrame brut et renvoie un nouveau DataFrame nettoyé,
        sans modifier celui reçu.
        """
    # Colonnes vides ou constantes : aucune information pour distinguer les bâtiments
    building_consumption_tri = building_consumption.drop(columns=["Comments", "DataYear", "City", "State"])

    # Filtre 1 : garder les bâtiments non destinés à l'habitation
    # (les campus sont aussi retirés : une ligne peut regrouper plusieurs bâtiments)
    est_residentiel = building_consumption_tri["BuildingType"].str.startswith("Multifamily")
    building_consumption_tri = building_consumption_tri[~est_residentiel]
    building_consumption_tri = building_consumption_tri[building_consumption_tri["BuildingType"] != "Campus"]

    # Filtre 2 : garder seulement les relevés conformes
    building_consumption_tri = building_consumption_tri[building_consumption_tri["ComplianceStatus"] == "Compliant"]

    # Filtre 3 : retirer l'erreur de saisie des 99 étages
    building_consumption_tri = building_consumption_tri[building_consumption_tri["NumberofFloors"] != 99]

    # Correction 1 : 0 étage veut dire « non renseigné » → valeur manquante
    building_consumption_tri["NumberofFloors"] = building_consumption_tri["NumberofFloors"].replace(0, np.nan)

    # Filtre 4 : retirer les logements cachés (classés non résidentiels,
    # mais dont l'usage principal est le logement)
    est_logement_cache = building_consumption_tri["LargestPropertyUseType"] == "Multifamily Housing"
    building_consumption_tri = building_consumption_tri[~est_logement_cache]

    # Correction 2 : 0 bâtiment sur la propriété veut dire « non renseigné » → valeur manquante
    building_consumption_tri["NumberofBuildings"] = building_consumption_tri["NumberofBuildings"].replace(0, np.nan)

    # Filtre 5 : retirer les bâtiments dont le relevé de consommation n'est pas cohérent
    # - Pier 57 : électricité à 0 pour un restaurant, total probablement sous-estimé
    # - Bullitt Center : électricité négative (production solaire déduite)
    a_retirer = ["Pier 57", "Bullitt Center"]
    conso_incoherente = building_consumption_tri["PropertyName"].isin(a_retirer)
    building_consumption_tri = building_consumption_tri[~conso_incoherente]

    # Correction 3 : total crédible mais détail par énergie non renseigné
    # → les trois énergies passent en valeurs manquantes
    a_corriger = building_consumption_tri["PropertyName"] == "IUC- Whole Foods Interbay"
    building_consumption_tri.loc[a_corriger, COLONNES_ENERGIE] = np.nan

    # Correction 4 : noms de quartiers en majuscules, DELRIDGE NEIGHBORHOODS fusionné avec DELRIDGE
    building_consumption_tri["Neighborhood"] = building_consumption_tri["Neighborhood"].str.upper()
    building_consumption_tri["Neighborhood"] = building_consumption_tri["Neighborhood"].replace(
        {"DELRIDGE NEIGHBORHOODS": "DELRIDGE"})
    building_consumption_tri = building_consumption_tri.rename(columns={"Neighborhood": "quartier"})

    return building_consumption_tri