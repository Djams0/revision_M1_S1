# Contrôle de provenance sur deux originaux Insee, pas de transformation ni projet évalué.
from pathlib import Path
import csv
import hashlib

source = Path(__file__).resolve().parents[2] / "04_Alternatives" / "COG_2026"
def lire(nom):
    path = source / nom
    with path.open(encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        rows = list(reader)
    print(nom, "lignes", len(rows), "octets", path.stat().st_size,
          "SHA256", hashlib.sha256(path.read_bytes()).hexdigest())
    return rows

regions = lire("v_region_2026.csv")
departements = lire("v_departement_2026.csv")
reg = {row["REG"] for row in regions}
dep = {row["DEP"] for row in departements}
orphans = [row["DEP"] for row in departements if row["REG"] not in reg]
assert len(reg) == len(regions) == 18 and len(dep) == len(departements) == 101
assert not orphans, orphans
print("PASS : 18 régions distinctes, 101 départements distincts, 0 REG orphelin.")
