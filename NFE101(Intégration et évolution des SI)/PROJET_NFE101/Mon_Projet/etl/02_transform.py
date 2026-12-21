"""Transformation : créer studio.csv, anime.csv et relation.csv."""
import json
from pathlib import Path
import pandas as pd

DOSSIER = Path(__file__).resolve().parent

# On repart du JSON pour conserver les champs de type liste (studios, sources).
with (DOSSIER.parent / "anime-offline-database-minified.json").open(encoding="utf-8") as fichier:
    df = pd.json_normalize(json.load(fichier)["data"])
print("Animés au départ :", len(df))

# 1 et 2. Renommage et sélection : des noms simples pour SQL, colonnes utiles seulement.
df = df.rename(columns={"title": "titre", "status": "statut", "duration.value": "duree_secondes",
                        "animeSeason.season": "saison", "animeSeason.year": "annee", "score.median": "score"})
df = df[["titre", "type", "statut", "episodes", "duree_secondes", "saison", "annee", "score",
         "studios", "sources", "relatedAnime"]]

# 3. Valeurs manquantes : on garde les animés dont toutes les infos sont connues.
# Dans la source, une valeur inconnue peut aussi s'écrire 0, UNKNOWN ou UNDEFINED.
df = df.replace(["UNKNOWN", "UNDEFINED"], None).dropna()
df = df[df["episodes"] > 0]
df = df.astype({"annee": int, "duree_secondes": int}).round({"score": 2})


# 4. Identifiant : garde les numéros MyAnimeList d'une liste de liens.
# Exemple : "https://myanimelist.net/anime/12345" -> 12345
def trouver_ids(liens):
    return [int(lien.split("/")[-1]) for lien in liens if "myanimelist.net/anime/" in lien]


# On garde les animés avec exactement un identifiant.
df["id_anime"] = df["sources"].apply(trouver_ids)
df = df[df["id_anime"].str.len() == 1]
df["id_anime"] = df["id_anime"].str[0]

# 5. Studios : harmonise les noms.
# Exemple : "toei animation co., ltd." et "toei animation" sont le même studio.
FINS_A_RETIRER = [" co., ltd.", " co.,ltd.", " co. ltd.", " co., ltd", " co.,ltd",
                  ", inc.", " inc.", ", ltd.", " ltd.", " llc", " corp.", " k.k."]

# Même studio écrit de deux façons : ancien nom -> nom gardé.
# "(various)" (plusieurs) et "n/a" (inconnu) ne sont pas de vrais studios : on les vide.
CORRECTIONS = {
    "j.c. staff": "j.c.staff",
    "production i.g.": "production i.g",
    "p.a. works": "p.a.works",
    "liden films": "lidenfilms",
    "studio 4°c": "studio4°c",
    "dōga kōbō": "doga kobo",
    "diomedéa": "diomedea",
    "studio pierrot": "pierrot",
    "studio gallop": "gallop",
    "y.o.u.c": "y.o.u.c.",
    "(various)": "",
    "n/a": "",
}


def nettoyer_studios(liste):
    noms = set()  # un set ne garde pas les doublons
    for nom in liste:
        for fin in FINS_A_RETIRER:
            nom = nom.strip().removesuffix(fin)
        noms.add(CORRECTIONS.get(nom, nom))
    return list(noms - {""})


# 6. Filtre : on garde les animés avec exactement un studio.
# Ainsi, chaque animé a une seule clé étrangère id_studio.
df["studios"] = df["studios"].apply(nettoyer_studios)
df = df[df["studios"].str.len() == 1]
df["nom"] = df["studios"].str[0]

# 7. Crée trois DataFrames.
# studios : une ligne par studio, numérotée à partir de 1.
noms = sorted(df["nom"].unique())
studios = pd.DataFrame({"id_studio": range(1, len(noms) + 1), "nom": noms})

# animes : merge ajoute le bon id_studio à chaque animé grâce au nom.
animes = df.merge(studios, on="nom").sort_values("id_anime")
animes = animes[["id_anime", "titre", "type", "statut", "episodes",
                 "duree_secondes", "saison", "annee", "score", "id_studio"]]

# relations : une ligne par lien entre deux animés (suite, film, spécial...).
# explode transforme une liste de 3 liens en 3 lignes.
df["id_anime_lie"] = df["relatedAnime"].apply(trouver_ids)
relations = df[["id_anime", "id_anime_lie"]].explode("id_anime_lie")
# L'animé lié doit exister dans notre table.
relations = relations[relations["id_anime_lie"].isin(animes["id_anime"])]
relations = relations.drop_duplicates().sort_values(["id_anime", "id_anime_lie"])

# 8. Vérifie : le programme s'arrête ici si un identifiant est en double.
assert animes["id_anime"].is_unique, "id_anime en double"
assert len(animes) == len(df), "le merge a perdu ou ajouté des lignes"

# 9. Exporte les trois DataFrames après validation.
studios.to_csv(DOSSIER / "studio.csv", index=False, encoding="utf-8")
animes.to_csv(DOSSIER / "anime.csv", index=False, encoding="utf-8")
relations.to_csv(DOSSIER / "relation.csv", index=False, encoding="utf-8")
print("Studios :", len(studios), "| Animés :", len(animes), "| Relations :", len(relations))
