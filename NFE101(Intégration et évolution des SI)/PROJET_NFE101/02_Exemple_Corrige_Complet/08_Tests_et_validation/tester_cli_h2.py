"""Contrôle indépendant de l'exercice, pas du projet étudiant.
Pré-requis : Java, Ontop CLI extrait, H2 jar copié dans son dossier jdbc/.
Usage : python tester_cli_h2.py --ontop C:/ontop/ontop.bat --h2 C:/h2.jar
Pour Linux : --ontop /chemin/ontop --h2 /chemin/h2.jar
Aucune connexion au SGBD personnel. Base de données temporaire supprimée à la fin.
"""
from pathlib import Path
import argparse
import csv
import subprocess
import tempfile

base = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--ontop", required=True, type=Path)
parser.add_argument("--h2", required=True, type=Path)
args = parser.parse_args()
ontop, h2 = args.ontop.resolve(), args.h2.resolve()
if not h2.is_file() or not ontop.is_file():
    raise SystemExit("Vérifiez les chemins absolus.")
expected = {
    "01_instances": [
        ["101", "Le jardin bleu"], ["102", "Atlas des nuages"],
        ["103", "La route claire"], ["104", "Comprendre les etoiles"]],
    "02_jointure": [
        ["101", "Le jardin bleu", "Roman", "Atelier des livres"],
        ["102", "Atlas des nuages", "Science", "Presses du lac"],
        ["103", "La route claire", "Roman", "Presses du lac"],
        ["104", "Comprendre les etoiles", "Science", "Atelier des livres"]],
    "03_filtre": [["101", "Le jardin bleu", "280"], ["103", "La route claire", "320"]],
    "04_inference": [["101"], ["102"], ["103"], ["104"]]
}
with tempfile.TemporaryDirectory(prefix="nfe101-") as tmp:
    folder = Path(tmp)
    sql = folder / "test.sql"
    sql.write_text("\n".join((base/"03_Base_de_donnees"/name).read_text(encoding="utf-8")
                             for name in ("schema.sql","import.sql","controle.sql")), encoding="utf-8")
    # H2 standard : ne pas forcer DATABASE_TO_LOWER.
    jdbc = f"jdbc:h2:file:{(folder/'biblio').as_posix()};MODE=MySQL"
    subprocess.run(["java", "-cp", str(h2), "org.h2.tools.RunScript", "-url", jdbc,
                    "-user", "sa", "-script", str(sql), "-showResults"], check=True)
    props = folder/"test.properties"
    props.write_text(f"jdbc.url={jdbc}\njdbc.driver=org.h2.Driver\njdbc.user=sa\njdbc.password=\n", encoding="utf-8")
    for name, expected_rows in expected.items():
        out = folder/f"{name}.csv"
        cmd = [str(ontop), "query", "-m", str(base/"06_Mappings/mappings.obda"),
               "-t", str(base/"04_Ontologie/ontologie.ttl"), "-p", str(props),
               "-q", str(base/"07_Requetes_SPARQL"/f"{name}.rq"), "-o", str(out)]
        subprocess.run(cmd, check=True)
        # Ontop peut renvoyer code 0 en cas d'erreur : vérifier sortie et contenu.
        if not out.is_file():
            raise SystemExit(f"Échec : {name} n'a pas produit de CSV.")
        with out.open(encoding="utf-8", newline="") as file:
            rows = list(csv.reader(file))[1:]
        actual = [[row[0].rsplit("/",1)[1], *row[1:]] for row in rows]
        if actual != expected_rows:
            raise SystemExit(f"Échec {name}: {actual!r}")
        print(f"PASS {name} : {len(actual)} lignes")
print("4/4 requêtes Ontop conformes ; GUI Protégé et MySQL non testés ici.")
