# NFE101 · Faire communiquer des systèmes et leurs données

**Objectif.** Réunir des données qui viennent de systèmes différents, garder le sens des informations et les faire circuler sans perdre les règles métier. Le projet applique une partie de cette démarche au Web sémantique. Le jour de l’écrit, tu dois aussi savoir traiter un schéma, une contrainte et un échange applicatif.

Écrit de 2 h le 27 janvier, en complément du projet. Si tu as peu de temps avant le 22 décembre, commence par le [nouvel environnement de projet](PROJET_NFE101/README.md) — échéance confirmée : 22 décembre 2026 à 23 h 59. L'[ancien atelier](projet-guide/README.md) reste disponible. [Cours Moodle](https://par.moodle.lecnam.net/course/view.php?id=30530)

## Les notions dans l’ordre

| Bloc | L’essentiel pour l’écrit |
|---|---|
| Intégration de schémas | Identifier les entités équivalentes, les synonymes (même sens), les homonymes (sens différents), les écarts de type, d’unité et de cardinalité. Proposer un schéma cible et des transformations. |
| Intégration de données | Une clé primaire identifie une ligne. Une clé étrangère vérifie qu’une référence existe. Un appariement associe deux lignes représentant le même objet. Conserver la provenance permet de vérifier et corriger une fusion. |
| Contraintes, PL/SQL, triggers | Mettre les règles simples dans `NOT NULL`, `CHECK`, `UNIQUE` et des clés étrangères. PL/SQL sert à écrire des traitements procéduraux Oracle. Un trigger s’exécute lors d’un événement défini. Dans un trigger Oracle ligne à ligne, `:NEW` et `:OLD` représentent les valeurs nouvelle et ancienne selon l’opération. |
| RDF, RDFS, OWL, SPARQL | RDF représente des faits par triplets sujet–propriété–objet. RDFS permet notamment classes, sous-classes, domaines et portées. OWL décrit des axiomes plus riches. SPARQL interroge le graphe en associant des variables à des motifs de triplets. |
| Ontop et mappings | Associer les résultats d’un `SELECT` à des triplets virtuels, en produisant des IRI stables depuis les clés. Ontop traduit les requêtes SPARQL en SQL et s’appuie sur les tables existantes. |
| ERP, API, messages | Un ERP vise à intégrer plusieurs fonctions autour de processus et de référentiels communs. Une API HTTP convient à une lecture immédiate. Un événement asynchrone convient à la propagation vers plusieurs services. Prévoir qui possède la donnée, comment traiter les échecs et comment gérer les répétitions. |

## Priorité 1 · Fusionner deux schémas (25 min)

Un système de réservation connaît `Client(no_local, email, nom)` et `Reservation(numero, no_local, debut)`. Un système de facturation connaît `Acheteur(code, email, nom_facture)` et `Facture(numero, code, total_centimes)`. Les identifiants locaux sont indépendants. Une entreprise peut partager une adresse de contact entre plusieurs personnes.

1. Dessine les deux liens source et propose des entités cibles, clés et références.
2. Dis comment traiter deux numéros différents qui pourraient représenter la même personne.
3. Explique comment contrôler le montant et conserver la trace des sources.

<details>
<summary>Correction expliquée</summary>

Les deux systèmes portent un concept de personne cliente, mais leur clé et certains attributs diffèrent. On peut créer `ClientGlobal(id, nom, …)` et une correspondance `IdentiteSource(systeme, id_local, client_global_id)`, avec une clé composée `(systeme, id_local)`. Chaque réservation pointe vers un client global et chaque facture fait de même. Les numéros des réservations et des factures restent dans deux ensembles distincts. Un nom de facturation peut être gardé sur la facture si c’est une valeur historique.

Une adresse identique est un indice. Si elle appartient à plusieurs personnes, conserve les liens séparés jusqu’à une vérification métier. Exemple : `Client 17` et `Acheteur 381` sont des candidats au rapprochement, à valider avec un identifiant fiable ou une règle de rapprochement documentée. Garde la valeur originale et l’identifiant source dans ton mapping pour expliquer toute décision.

Si tu converges vers un montant en euros, convertis 1299 centimes en 12,99 avec un type décimal exact et conserve la devise. Pour un système limité à des factures positives, ajoute `NOT NULL` et `CHECK (montant >= 0)`. Si le système gère les avoirs, documente la règle spécifique qui autorise les signes.

</details>

**Variante autonome (15 min).** Fusionne deux catalogues où `code=10` désigne deux objets différents et où l’un encode la masse en grammes et l’autre en kilogrammes. Compare ensuite avec ta réponse précédente : clé attribuée par source, règle d’identification, conversion, contrôle de cohérence et provenance doivent apparaître.

## Priorité 1 · Choisir la contrainte ou le trigger (20 min)

Une table Oracle `reservation(id, salle_id, places, statut)` référence `salle(id)`. Les places doivent être positives et une annulation doit produire une ligne dans `audit_annulation(reservation_id, date_evenement)`. Propose les contraintes et la logique du trigger, puis teste à la main quatre transitions : attente→annulée, confirmée→annulée, annulée→annulée, attente→confirmée.

<details>
<summary>Correction expliquée</summary>

`id` est primaire, `salle_id` obligatoire et référence `salle(id)`. Pour `places`, combine `NOT NULL` avec `CHECK (places > 0)`. Pour `statut`, on suppose `NOT NULL` et une liste de valeurs contrôlée. Le trigger ci-dessous écrit dans la même transaction que le changement de statut.

```sql
CREATE OR REPLACE TRIGGER tracer_annulation
AFTER UPDATE OF statut ON reservation
FOR EACH ROW
BEGIN
    IF :OLD.statut <> 'ANNULEE' AND :NEW.statut = 'ANNULEE' THEN
        INSERT INTO audit_annulation (reservation_id, date_evenement)
        VALUES (:NEW.id, SYSTIMESTAMP);
    END IF;
END;
/
```

Les deux premières transitions écrivent un événement. Les deux dernières n’en écrivent aucun. Si la mise à jour est annulée par un rollback, l’écriture d’audit l’est aussi. Une règle de disponibilité globale entre plusieurs réservations demanderait un traitement distinct et une attention aux mises à jour concurrentes.

</details>

## Priorité 1 · Lire un graphe RDF et écrire une requête (20 min)

Une activité `ex:atelier` est de type `ex:Activite`. Elle est organisée par `ex:club1`, qui a pour nom « Robotique ». L’activité dure 90 min et `ex:Activite` est une sous-classe de `ex:Evenement`. Écris les triplets et une requête qui trouve les noms des clubs dont une activité dure au moins 60 minutes. Quel fait peut être inféré grâce à la sous-classe ?

<details>
<summary>Correction expliquée</summary>

```turtle
@prefix ex: <https://example.org/activites#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .

ex:Activite rdfs:subClassOf ex:Evenement .
ex:atelier a ex:Activite ;
    ex:organisePar ex:club1 ;
    ex:dureeMinutes 90 .
ex:club1 ex:nom "Robotique" .
```

```sparql
PREFIX ex: <https://example.org/activites#>
SELECT DISTINCT ?nom WHERE {
  ?activite a ex:Activite ;
            ex:organisePar ?club ;
            ex:dureeMinutes ?minutes .
  ?club ex:nom ?nom .
  FILTER (?minutes >= 60)
}
```

La variable `?club` relie les faits sur l’activité au nom du club. Le filtre compare des nombres. Dans un régime d’inférence RDFS qui applique la sous-classe, `ex:atelier` est aussi un `ex:Evenement`. RDFS `domain` et `range` peuvent inférer des types. Pour contrôler rigoureusement des données qui arrivent dans une application, il faut une règle de validation adaptée.

</details>

**Variante.** Ajoute un second club avec une activité de 45 minutes et un premier club avec deux activités de plus de 60 minutes. Vérifie que le second ne sort pas et que `DISTINCT` supprime le doublon de nom dans ce cas. Essaie ensuite d’afficher le club et le nom ensemble si deux clubs peuvent porter le même nom.

## Priorité 2 · Choisir un échange de données (10 min)

Un site doit afficher immédiatement le prix d’une commande. Après validation, la comptabilité et la logistique doivent recevoir la confirmation. Quelle architecture proposes-tu ?

<details>
<summary>Correction expliquée</summary>

Pour le prix, le site interroge une API, par exemple `GET /commandes/{id}`, puis traite les réponses « introuvable » ou « service indisponible ». Pour la validation, le système de référence publie un événement `CommandeValidee` identifié de manière stable. Comptabilité et logistique peuvent chacun le traiter. Une répétition du même événement doit produire le même effet final, par exemple grâce à une contrainte d’unicité sur l’identifiant déjà traité. En cas de migration ERP, commence par désigner la source de vérité, cartographier les champs et vérifier des totaux avant et après reprise.

</details>

## Refaire Moodle dans l’ordre

1. **TD1, intégration de schémas.** Dessine les vues séparées, surligne les objets communs, puis justifie chaque fusion. Ouvre la correction pour comparer une vue à la fois. [TD1 et corrections](https://par.moodle.lecnam.net/course/section.php?id=446857)
2. **TD2 et TD3.** Dans le TD2, note les entrées, la règle par ligne et le résultat attendu avant d’écrire le PL/SQL. Dans le TD3, fais un tableau « opération / condition / anciennes valeurs / nouvelles valeurs / effet ». Compare alors avec les corrigés. [TD2 et correction](https://par.moodle.lecnam.net/course/section.php?id=446860) · [TD3 et correction](https://par.moodle.lecnam.net/course/section.php?id=446861)
3. **TP SPARQL et RDB to RDF.** Avant chaque exécution, écris les lignes que tu attends et l’origine de leurs valeurs. Changer de seuil ou de jointure doit modifier les résultats comme prévu. [SPARQL et correction](https://par.moodle.lecnam.net/course/section.php?id=446865) · [TP RDB to RDF](https://par.moodle.lecnam.net/mod/resource/view.php?id=997033)
4. **Après le socle**, fais le cas ERP et les exercices d’échange. Open Data et Cloud sont indiqués comme optionnels dans le cours. [Cas ERP](https://par.moodle.lecnam.net/mod/resource/view.php?id=997045) · [TP API](https://par.moodle.lecnam.net/mod/resource/view.php?id=997053) · [Messagerie](https://par.moodle.lecnam.net/mod/resource/view.php?id=997071)

**Simulation sur 2 h.** Prends 30 min pour une fusion de schémas, 30 min pour contraintes et trigger, 30 min pour RDF/SPARQL et 20 min pour ERP/API/messages. Relis tes hypothèses, les cardinalités et les cas limites pendant les 10 minutes restantes. Ce découpage sert à t’entraîner.
