-- Étape 3 : lancer dans une base de TEST neuve (bibliotheque_obda).
-- Chaque parent peut être associé à plusieurs livres ; id reste stable.
CREATE TABLE genre (
    id INTEGER PRIMARY KEY,
    nom VARCHAR(100) NOT NULL
);
CREATE TABLE editeur (
    id INTEGER PRIMARY KEY,
    nom VARCHAR(100) NOT NULL
);
-- Un livre possède exactement un genre et un éditeur dans notre modèle simplifié.
-- Les FOREIGN KEY assurent l'intégrité, indépendamment de l'ontologie.
CREATE TABLE livre (
    id INTEGER PRIMARY KEY,
    titre VARCHAR(150) NOT NULL,
    pages INTEGER NOT NULL CHECK (pages > 0),
    genre_id INTEGER NOT NULL,
    editeur_id INTEGER NOT NULL,
    FOREIGN KEY (genre_id) REFERENCES genre(id),
    FOREIGN KEY (editeur_id) REFERENCES editeur(id)
);
-- Suite : import.sql ; ne pas relancer sur une base déjà créée.
