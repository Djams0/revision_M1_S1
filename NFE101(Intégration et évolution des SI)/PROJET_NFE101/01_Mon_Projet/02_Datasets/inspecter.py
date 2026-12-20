# Étape 2 — inspecter sans changer les données. Exécuter : python inspecter.py
# La première ligne est l'en-tête. Les valeurs CSV restent des chaînes.
# Correction analogue : ../../02_Exemple_Corrige_Complet/02_Datasets/README.md
from pathlib import Path
import csv
source = Path(__file__).parent / 'originals'
for fichier in sorted(source.glob('v_*_2026.csv')):
    if fichier.name not in {'v_region_2026.csv','v_departement_2026.csv','v_commune_2026.csv'}:
        continue
    with fichier.open(encoding='utf-8-sig', newline='') as f:
        reader = csv.DictReader(f)
        print(fichier.name, reader.fieldnames)
        first = next(reader, None)
        print('Exemple :', first)
        print('Nombre de lignes :', (1 if first else 0) + sum(1 for _ in reader))
# TODO : à toi de décider les colonnes/relations utiles, créer ton extrait
# et documenter les lignes écartées. Contrôler les FK après import.
# Suite : ../03_Base_de_donnees/README.md
