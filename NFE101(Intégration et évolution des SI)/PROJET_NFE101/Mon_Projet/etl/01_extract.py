"""Extraction : lire la source JSON, explorer et exporter un CSV."""
import json
from pathlib import Path
import pandas as pd

DOSSIER = Path(__file__).resolve().parent
SOURCE = DOSSIER.parent / "anime-offline-database-minified.json"

with SOURCE.open(encoding="utf-8") as fichier:
    dataset = json.load(fichier)

df = pd.json_normalize(dataset["data"])
print("Dimensions :", df.shape)
print(df.columns.tolist())
print(df.head())
df.info()
df.to_csv(DOSSIER.parent / "anime_complet.csv", index=False, encoding="utf-8-sig")
print("CSV créé : anime_complet.csv")
