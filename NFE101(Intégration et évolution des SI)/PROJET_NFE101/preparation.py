import json
from pathlib import Path
import pandas as pd

# Dossier où se trouve ce script
DOSSIER = Path(__file__).parent

# Charger le fichier JSON
with open(DOSSIER / "anime-offline-database-minified.json", encoding="utf-8") as fichier:
    dataset = json.load(fichier)

# Transformer les données en DataFrame
df = pd.json_normalize(dataset["data"])

# Analyser les données
print(df.shape)
print(df.columns)
print(df.head())
df.info()

# Exporter les données en CSV
df.to_csv(DOSSIER / "anime_complet.csv", index=False, encoding="utf-8-sig")