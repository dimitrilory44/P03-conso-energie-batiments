import matplotlib.pyplot as plt
import seaborn as sns

from src.evaluation import calculer_importances
from src.config import DOCUMENTS_DIR

def tracer_predictions(vrai_log, pred_log, scores, chemin):
    """Trace la consommation prédite face à la vraie, et enregistre l'image."""
    mini = vrai_log.min()
    maxi = vrai_log.max()
    sns.scatterplot(x=vrai_log, y=pred_log)
    # Un encadré en haut à gauche, sur le thème des appartements
    plt.text(
        0.05, 0.95,
        f"R² (test) : {scores['R²']:,.3f} \nMAE (test) : {scores['MAE']:,.0f} kBtu",
        transform=plt.gca().transAxes, va="top",
    )
    plt.plot([mini, maxi], [mini, maxi], color="red", label="Prédiction parfaite")
    plt.legend(loc="lower right")
    plt.title("Prediction conso : les points sont alignés")
    plt.xlabel("Consommation réelle (log10)")
    plt.ylabel("Consommation prédite (log10)")
    plt.savefig(DOCUMENTS_DIR / chemin, bbox_inches="tight")
    plt.close()

def tracer_importances(importances, chemin):
    """Trace le diagramme d'importance des features sur la baisse de R², et enregistre l'image."""
    importances.sort_values().plot(kind="barh")
    plt.title("La surface totale et l'usage principal pèsent le plus dans la prédiction")
    plt.xlabel("Baisse du R² quand on mélange la caractéristique")
    plt.tight_layout()
    plt.savefig(DOCUMENTS_DIR / chemin, bbox_inches="tight")
    plt.close()