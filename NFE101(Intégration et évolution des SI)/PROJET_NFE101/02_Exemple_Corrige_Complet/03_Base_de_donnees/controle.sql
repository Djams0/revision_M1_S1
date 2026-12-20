-- Contrôles de nombres : attendu 2, 2, 4
SELECT COUNT(*) AS nb_genres FROM genre;
SELECT COUNT(*) AS nb_editeurs FROM editeur;
SELECT COUNT(*) AS nb_livres FROM livre;
-- Contrôle FK : zéro orphelin
SELECT l.id FROM livre l LEFT JOIN genre g ON g.id=l.genre_id WHERE g.id IS NULL;
SELECT l.id FROM livre l LEFT JOIN editeur e ON e.id=l.editeur_id WHERE e.id IS NULL;
-- Q1 : une ligne par livre
SELECT id,titre FROM livre ORDER BY id;
-- Q2 : les deux jointures
SELECT l.id,l.titre,g.nom AS genre,e.nom AS editeur FROM livre l
JOIN genre g ON l.genre_id=g.id JOIN editeur e ON l.editeur_id=e.id ORDER BY l.id;
-- Q3 : condition stricte, 250 n'est pas inclus.
SELECT id,titre,pages FROM livre WHERE pages > 250 ORDER BY id;
