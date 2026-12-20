# Inspection NON destructive (aucune création de CSV, de schéma ni de mapping).
# Lance python inspecter.py dans ce dossier. --path permet un fichier de test.
# Correction de la transformation : ../../02_Exemple_Corrige_Complet/02_Datasets/JSON_vers_CSV/README.md
from collections import Counter
import argparse
import hashlib
import json
from pathlib import Path
import re

SOURCE = Path(__file__).parent / "originals" / "anime-offline-database-minified.json"
DIGEST = "395be786fb2f98f1fca9e963911b9332110098a080e7e2569902bbc5641d1a41"
MAL = re.compile(r"https?://(?:www\.)?myanimelist\.net/anime/(\d+)(?:[/?#].*)?$")

def inspect(path):
    if not path.is_file():
        raise SystemExit(f"Fichier manquant : {path}. Suis README.md.")
    digest = hashlib.sha256()
    with path.open("rb") as file:
        for chunk in iter(lambda: file.read(1024 * 1024), b""):
            digest.update(chunk)
    print("Octets :", path.stat().st_size, "SHA256 :", digest.hexdigest())
    # Ne pas confondre un exemple local et l'asset réel.
    if path.name == SOURCE.name and digest.hexdigest() != DIGEST:
        raise SystemExit("Empreinte inattendue : vérifie la release avant de continuer.")
    with path.open(encoding="utf-8-sig") as file:
        dossier = json.load(file)
    data = dossier.get("data") if isinstance(dossier, dict) else None
    if not isinstance(data, list):
        raise SystemExit("JSON inattendu : la racine doit contenir une liste data.")
    print("Licence :", dossier.get("license"), "Date :", dossier.get("lastUpdate"))
    print("Nombre d'objets :", len(data))
    counts = Counter()
    seen = Counter()
    for entry in data:
        if not isinstance(entry, dict):
            counts["objet_invalide"] += 1
            continue
        links = entry.get("sources")
        links = links if isinstance(links, list) else []
        ids = {m.group(1) for url in links if isinstance(url, str) and (m := MAL.fullmatch(url))}
        studios = entry.get("studios")
        studios = [v for v in studios if isinstance(v, str) and v.strip()] if isinstance(studios, list) else []
        counts["sans_studio"] += not studios
        counts["plusieurs_studios"] += len(set(studios)) > 1
        counts["studio_duplicat_exact"] += len(studios) != len(set(studios))
        counts["sans_id_MAL"] += not ids
        counts["plusieurs_id_MAL"] += len(ids) > 1
        if len(ids) == 1:
            seen.update(ids)
            counts["un_id_MAL_et_studio"] += bool(studios)
        if counts["exemples_affiches"] < 5 and studios:
            print("Observation :", entry.get("title"), "MAL", sorted(ids), "studios", studios[:4])
            counts["exemples_affiches"] += 1
    counts["id_MAL_partages_par_plusieurs_objets"] = sum(n > 1 for n in seen.values())
    for cle, val in sorted(counts.items()):
        print(cle, ":", val)
    print("Aucun CSV écrit. TODO : décider des relations et des règles dans PROVENANCE.md.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Inspection du JSON source, sans modification")
    parser.add_argument("--path", type=Path, default=SOURCE)
    inspect(parser.parse_args().path)
