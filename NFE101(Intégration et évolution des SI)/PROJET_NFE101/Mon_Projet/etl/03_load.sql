-- Chargement MySQL : à compléter après création des trois CSV.
-- À exécuter dans phpMyAdmin, uniquement sur ta base du projet.

-- 1. http://localhost/phpmyadmin/index.php?route=/database/structure&db=nfe101_mini+projet
-- 2. Crée la table studio : clé primaire id_studio, nom unique.
create table studio (
  id_studio int primary key,
  nom varchar(255) not null unique
) engine=InnoDB default charset=utf8mb4;

-- 3. Crée la table anime : clé primaire id_anime,
--    clé étrangère id_studio vers studio(id_studio).
create table anime (
  id_anime int primary key,
  titre varchar(255) not null,
  type varchar(20),
  statut varchar(20),
  episodes int,
  duree_secondes int,
  saison varchar(20),
  annee int,
  score decimal(4,2),
  id_studio int not null,
  foreign key (id_studio) references studio(id_studio)
) engine=InnoDB default charset=utf8mb4;

--    Crée la table relation : relie un animé à un autre animé.
create table relation (
  id_anime int,
  id_anime_lie int,
  primary key (id_anime, id_anime_lie),
  foreign key (id_anime) references anime(id_anime),
  foreign key (id_anime_lie) references anime(id_anime)
) engine=InnoDB default charset=utf8mb4;

-- 4. Importe studio.csv, puis anime.csv, puis relation.csv (UTF-8, séparateur virgule,
--    première ligne = noms des colonnes ; vérifier les réglages d'import).
--    Dans phpMyAdmin : clique sur la table, onglet Importer, choisis le CSV,
--    ignore 1 ligne au début (les noms des colonnes), puis Importer.

-- 5. Vérifie les volumes, les clés étrangères et une jointure SQL.
-- Exemple de contrôle générique : SELECT COUNT(*) FROM nom_table;

-- Volumes attendus : 1181 studios, 13028 animés, 13841 relations.
select count(*) from studio;
select count(*) from anime;
select count(*) from relation;

-- Animés sans studio existant : attendu 0.
select count(*)
from anime
left join studio on anime.id_studio = studio.id_studio
where studio.id_studio is null;

-- Jointure : les animés avec le nom de leur studio.
select anime.titre, anime.annee, anime.score, studio.nom
from anime
join studio on anime.id_studio = studio.id_studio
order by anime.score desc
limit 10;

-- Jointure : les animés liés à Cowboy Bebop (id 1) : attendu 2 lignes.
select a.titre, b.titre as titre_lie
from relation
join anime a on relation.id_anime = a.id_anime
join anime b on relation.id_anime_lie = b.id_anime
where a.id_anime = 1;

-- 6. Exporte le schéma ET les données depuis phpMyAdmin pour ton annexe SQL.
-- Attention : ne mets aucun mot de passe dans le dépôt.
