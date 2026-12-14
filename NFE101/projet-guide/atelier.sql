CREATE SCHEMA IF NOT EXISTS atelier_obda;

CREATE TABLE IF NOT EXISTS atelier_obda.ligne (
    ligne_id INTEGER PRIMARY KEY,
    nom TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS atelier_obda.trajet (
    trajet_id INTEGER PRIMARY KEY,
    ligne_id INTEGER NOT NULL REFERENCES atelier_obda.ligne (ligne_id),
    duree_minutes INTEGER NOT NULL CHECK (duree_minutes > 0)
);

INSERT INTO atelier_obda.ligne (ligne_id, nom)
VALUES (1, 'Campus'), (2, 'Gare')
ON CONFLICT (ligne_id) DO NOTHING;

INSERT INTO atelier_obda.trajet (trajet_id, ligne_id, duree_minutes)
VALUES (101, 1, 25), (102, 1, 45), (103, 2, 60)
ON CONFLICT (trajet_id) DO NOTHING;
