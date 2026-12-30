import logging
import numpy as np
from sklearn.model_selection import train_test_split

from src.modeles import creer_modele_final
from src.donnees import charger_batiments_conso
from src.features import ajouter_features
from src.evaluation import evaluer_sur_test, calculer_importances
from src.config import FEATURES
from src.visualisation import tracer_predictions, tracer_importances

logger = logging.getLogger(__name__)

def main():
    logging.basicConfig(level=logging.INFO)

    # 1. Charger et nettoyer les données
    building_tri = charger_batiments_conso()

    # 2. Ajouter les features
    batiments_features = ajouter_features(building_tri)
    assert len(batiments_features) == len(building_tri), "ajouter_features a changé le nombre de lignes"
    nouvelles_features = [c for c in batiments_features.columns if c not in building_tri.columns]
    print("Features ajoutées :", nouvelles_features)

    # 3. Séparer les caractéristiques et la consommation (en log10)
    X = batiments_features[FEATURES]
    y = np.log10(batiments_features["SiteEnergyUse(kBtu)"])

    # 4. Séparer train et test
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42,)

    # 5. Construire et entraîner le modèle final
    logger.info("Entraînement sur %d bâtiments", len(X_train))
    modele = creer_modele_final()
    modele.fit(X_train, y_train)

    # 6. Noter sur le test
    scores = evaluer_sur_test(modele, X_test, y_test)
    print(f"R² (test)   : {scores['R²']:.3f}")
    print(f"MAE (test)  : {scores['MAE']:,.0f} kBtu")
    print(f"RMSE (test) : {scores['RMSE']:,.0f} kBtu")

    # 7. Enregistrer les graphiques bilan
    pred_log = modele.predict(X_test)
    tracer_predictions(y_test, pred_log, scores, "predictions.png")
    logger.info("Graphique enregistré dans docs/predictions.png")

    importances = calculer_importances(modele, X_test, y_test)
    tracer_importances(importances, "importances.png")
    logger.info("Graphique enregistré dans docs/importances.png")

if __name__ == "__main__":
    main()