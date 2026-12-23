import logging

from src.donnees import charger_batiments_conso

from src.features import ajouter_features

def main():
    logging.basicConfig(level=logging.INFO)

    # 1. Charger et nettoyer les données
    building_tri = charger_batiments_conso()

    # 2. Ajouter les features
    batiments_features = ajouter_features(building_tri)
    assert len(batiments_features) == len(building_tri), "ajouter_features a changé le nombre de lignes"
    nouvelles_features = [c for c in batiments_features.columns if c not in building_tri.columns]
    print("Features ajoutées :", nouvelles_features)

if __name__ == "__main__":
    main()