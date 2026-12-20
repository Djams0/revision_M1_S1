# Démonstration indépendante (fiction). Données réelles anime : à toi de faire.
from pathlib import Path
import csv
import json
import sqlite3
import tempfile

base = Path(__file__).parent
records = json.loads((base / "livres.json").read_text(encoding="utf-8"))
# Dictionnaire : un ID local par thème exact (pas de fusion floue de noms).
themes = {}
books = []
links = set()
for record in records:
    ref = record["ref"]
    books.append((ref, record["titre"]))
    for label in record["themes"]:
        if label not in themes:
            themes[label] = f"T{len(themes) + 1}"
        links.add((ref, themes[label]))  # set empêche paires dupliquées.
theme_rows = [(ref, label) for label, ref in themes.items()]
with tempfile.TemporaryDirectory() as tmp:
    folder = Path(tmp)
    # csv.writer gère virgule, guillemets, encodage et caractères spéciaux.
    for name, headers, rows in (
        ("livres", ("id", "titre"), books),
        ("themes", ("id", "nom"), theme_rows),
        ("liaisons", ("livre_id", "theme_id"), sorted(links)),
    ):
        with (folder / f"{name}.csv").open("w", encoding="utf-8", newline="") as output:
            writer = csv.writer(output)
            writer.writerow(headers)
            writer.writerows(rows)
        print(name, ":", (folder / f"{name}.csv").read_text(encoding="utf-8"))
    # Test relationnel séparé, uniquement sur l'exercice indépendant.
    db = sqlite3.connect(":memory:")
    db.execute("PRAGMA foreign_keys=ON")
    db.executescript('''
    CREATE TABLE livre(id TEXT PRIMARY KEY, titre TEXT NOT NULL);
    CREATE TABLE theme(id TEXT PRIMARY KEY, nom TEXT NOT NULL);
    CREATE TABLE lien(livre_id TEXT REFERENCES livre(id), theme_id TEXT REFERENCES theme(id),
      PRIMARY KEY(livre_id, theme_id));
    ''')
    for file, query in (
        ("livres", "INSERT INTO livre VALUES (?,?)"),
        ("themes", "INSERT INTO theme VALUES (?,?)"),
        ("liaisons", "INSERT INTO lien VALUES (?,?)"),
    ):
        with (folder / f"{file}.csv").open(encoding="utf-8", newline="") as inp:
            reader = csv.reader(inp)
            next(reader)
            db.executemany(query, reader)
    result = db.execute("SELECT l.titre,t.nom FROM livre l JOIN lien a ON l.id=a.livre_id JOIN theme t ON a.theme_id=t.id ORDER BY l.id,t.id").fetchall()
    assert len(books) == 2 and len(themes) == 2 and len(links) == 3
    assert len(result) == 3 and not db.execute("PRAGMA foreign_key_check").fetchall()
    print("Jointure :", result)
    print("PASS : 2 livres, 2 thèmes, 3 liens, 0 orphelin.")
