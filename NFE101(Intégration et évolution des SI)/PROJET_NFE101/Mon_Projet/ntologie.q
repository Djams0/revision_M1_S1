[QueryItem="Test_Global"]
PREFIX : <http://example.org/nfe101/anime#>

SELECT (COUNT(DISTINCT ?anime) AS ?total)
WHERE {
    ?anime a :anime .
}
[QueryItem="Q1_Catalogue"]
PREFIX : <http://example.org/nfe101/anime#>
SELECT ?titre ?episodes ?annee
WHERE {
    ?anime a :anime .
    ?anime :titre ?titre .
    ?anime :episodes ?episodes .
    ?anime :annee ?annee .
}
ORDER BY ?titre
LIMIT 20
[QueryItem="Q2_Production"]
PREFIX : <http://example.org/nfe101/anime#>

SELECT ?titre ?nomStudio
WHERE {
    ?anime a :anime .
    ?anime :titre ?titre .
    ?anime :produitPar ?studio .
    ?studio :nomStudio ?nomStudio .
}
ORDER BY ?titre
LIMIT 20
[QueryItem="Q3_Classement_Anime"]
PREFIX : <http://example.org/nfe101/anime#>

SELECT ?titre ?score ?episodes ?statut
WHERE {
    ?anime a :anime .
    ?anime :titre ?titre .
    ?anime :score ?score .
    ?anime :episodes ?episodes .
    ?anime :statut ?statut .

    FILTER(
        ?score >= 8.5 &&
        ?episodes >= 24 &&
        ?statut = "FINISHED"
    )
}
ORDER BY DESC(?score) ?titre
LIMIT 20
[QueryItem="Q4_Statistiques_Studios"]
PREFIX : <http://example.org/nfe101/anime#>

SELECT ?nomStudio
       (COUNT(DISTINCT ?anime) AS ?totalAnimes)
WHERE {
    ?studio a :studio .
    ?studio :nomStudio ?nomStudio .
    ?anime :produitPar ?studio .
}
GROUP BY ?studio ?nomStudio
HAVING (COUNT(DISTINCT ?anime) >= 20)
ORDER BY DESC(?totalAnimes) ?nomStudio
LIMIT 10
[QueryItem="Q5_Anime_Associes"]
PREFIX : <http://example.org/nfe101/anime#>

SELECT DISTINCT ?titre ?annee ?titreLie ?anneeLie
WHERE {
    ?anime a :anime .
    ?anime :titre ?titre .
    ?anime :annee ?annee .
    ?anime :estLieA ?animeLie .

    ?animeLie :titre ?titreLie .
    ?animeLie :annee ?anneeLie .

    FILTER(?anneeLie > ?annee)
}
ORDER BY ?titre ?anneeLie ?titreLie
LIMIT 20
[QueryItem="Q6_recherhe_fiche_detail_anime"]
PREFIX : <http://example.org/nfe101/anime#>

SELECT ?titre ?type ?statut ?episodes
       ?duree ?saison ?annee ?score ?studio
WHERE {
    ?anime a :anime ;
           :titre ?titre ;
           :type ?type ;
           :statut ?statut ;
           :episodes ?episodes ;
           :dureeSecondes ?duree ;
           :saison ?saison ;
           :annee ?annee ;
           :score ?score ;
           :produitPar ?s .

    ?s :nomStudio ?studio .

    FILTER(CONTAINS(LCASE(STR(?titre)), "death note"))
}
ORDER BY DESC(?score)
[QueryItem="Q7_comparaison_anime_pref"]
PREFIX : <http://example.org/nfe101/anime#>

SELECT ?titre ?score ?episodes ?annee ?studio
WHERE {
    ?anime a :anime ;
           :titre ?titre ;
           :score ?score ;
           :episodes ?episodes ;
           :annee ?annee ;
           :produitPar ?s .

    ?s :nomStudio ?studio .

    FILTER(LCASE(STR(?titre)) IN (
        "death note",
        "naruto",
        "hunter x hunter",
        "code geass: hangyaku no lelouch",
        "sword art online"
    ))
}
ORDER BY DESC(?score)
[QueryItem="Q8_top5_studio"]
PREFIX : <http://example.org/nfe101/anime#>

SELECT DISTINCT ?nomStudio ?titre ?score
                ?annee ?episodes
WHERE {
    ?reference :titre ?titreReference ;
               :produitPar ?studio .

    ?studio :nomStudio ?nomStudio .

    ?anime a :anime ;
           :produitPar ?studio ;
           :titre ?titre ;
           :score ?score ;
           :annee ?annee ;
           :episodes ?episodes .

    FILTER(LCASE(STR(?titreReference)) = "naruto")
    FILTER(?anime != ?reference)
}
ORDER BY DESC(?score)
LIMIT 5