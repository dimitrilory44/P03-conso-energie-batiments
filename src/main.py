from src.donnees import charger_batiments_conso

def main():
    # 1. Effectuer un nettoyage sur le benchmarking
    building_tri = charger_batiments_conso()
    print("Nombre de lignes :", len(building_tri))

if __name__ == "__main__":
    main()