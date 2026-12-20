-- Import des CSV synthétiques fournis ; mêmes lignes et identifiants.
-- Parents avant enfants, car les références doivent exister.
INSERT INTO genre (id,nom) VALUES (1,'Science'),(2,'Roman');
INSERT INTO editeur (id,nom) VALUES (1,'Atelier des livres'),(2,'Presses du lac');
INSERT INTO livre (id,titre,pages,genre_id,editeur_id) VALUES
(101,'Le jardin bleu',280,2,1),
(102,'Atlas des nuages',180,1,2),
(103,'La route claire',320,2,2),
(104,'Comprendre les etoiles',250,1,1);
-- Vérifier controle.sql. Si on tente de modifier une FK vers 999, SQL refuse.
