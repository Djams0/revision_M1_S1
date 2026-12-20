-- Exemple d'apprentissage : COG Insee 2026, extrait Île-de-France + Bretagne.
-- Créer et sélectionner d'abord une base vide nommée nfe101_exemple.
-- Les codes sont des chaînes de caractères, les zéros initiaux sont significatifs.
CREATE TABLE region (
    code_region VARCHAR(2) PRIMARY KEY,
    nom VARCHAR(100) NOT NULL
);
CREATE TABLE departement (
    code_departement VARCHAR(3) PRIMARY KEY,
    nom VARCHAR(100) NOT NULL,
    code_region VARCHAR(2) NOT NULL,
    FOREIGN KEY (code_region) REFERENCES region(code_region)
);
-- Import des deux CSV fournis : d'abord le parent, puis l'enfant.
INSERT INTO region (code_region, nom) VALUES
('11', 'Île-de-France'),
('53', 'Bretagne');
INSERT INTO departement (code_departement, nom, code_region) VALUES
('22', 'Côtes-d''Armor', '53'),
('29', 'Finistère', '53'),
('35', 'Ille-et-Vilaine', '53'),
('56', 'Morbihan', '53'),
('75', 'Paris', '11'),
('77', 'Seine-et-Marne', '11'),
('78', 'Yvelines', '11'),
('91', 'Essonne', '11'),
('92', 'Hauts-de-Seine', '11'),
('93', 'Seine-Saint-Denis', '11'),
('94', 'Val-de-Marne', '11'),
('95', 'Val-d''Oise', '11');
-- Contrôles : 2 régions, 12 départements, 0 orphelin.
SELECT COUNT(*) AS nb_regions FROM region;
SELECT COUNT(*) AS nb_departements FROM departement;
SELECT COUNT(*) AS nb_orphelins FROM departement d LEFT JOIN region r
ON d.code_region=r.code_region WHERE r.code_region IS NULL;
-- Vérification SQL de la relation et du filtre SPARQL :
SELECT d.code_departement, d.nom AS departement, r.nom AS region
FROM departement d JOIN region r ON d.code_region=r.code_region
ORDER BY d.code_departement;
SELECT d.code_departement, d.nom FROM departement d JOIN region r
ON d.code_region=r.code_region WHERE r.nom='Bretagne'
ORDER BY d.code_departement;
