# Glossaire opérationnel
| Notion | Image mentale | Exemple indépendant |
|---|---|---|
| RDF | phrase à trois éléments | livre/101 — publiéPar — éditeur/2 |
| Triplet | sujet, prédicat, objet | un objet peut être une IRI ou un littéral |
| IRI | identité stable d'un objet | `https://example.org/biblio/id/livre/101` ; pas besoin d'un site réel |
| URI | identifiant de ressource | IRI étend URI aux caractères internationaux |
| Turtle | écriture lisible du RDF | `ex:livre101 a ex:Livre .` ; a = rdf:type |
| RDFS | vocabulaire de description | une sous-classe ou domaine/portée permet des inférences |
| OWL | modèle conceptuel plus riche | une classe, une propriété objet, une propriété de données |
| TBox / ABox | plan / faits | la classe Livre / le livre 101 |
| Classe | catégorie | Livre ; un individu est une occurrence |
| Object property | flèche entre deux IRI | publiePar, de Livre vers Editeur |
| Data property | flèche vers valeur | titre (string), pages (integer) |
| Domaine / portée | types des extrémités | ce ne sont pas des contraintes SQL ; peuvent inférer des types |
| Mapping OBDA | recette de traduction | SELECT id, titre ... → IRI et prédicat |
| R2RML | standard W3C de mappings en RDF | rr:logicalTable, rr:subjectMap, rr:predicateObjectMap |
| JDBC | prise entre Java et SQL | URL, classe du driver + JAR, compte local |
| OBDA | accès aux données via une ontologie | poser une question selon le domaine, indépendamment du stockage |
| Ontop / VKG | interprète en temps réel | SPARQL → SQL → résultats RDF virtuels |
| SPARQL | requête par motifs de graphes | SELECT ?livre WHERE { ?livre a ex:Livre } |
| Inférence | conclusion logique | Roman sous-classe de Livre ⇒ un Roman est un Livre |
| OWL 2 QL | profil adapté au raisonnement par requêtes SQL | Ontop ne couvre pas toutes les constructions OWL DL de HermiT |
| Matérialisation | instantané du graphe | fichier de triplets ; se périme si SQL change |

**Vérifie-toi :** dessine trois triplets pour un livre, son éditeur et son nombre de pages. Identifie les deux IRI et le littéral. Explique pourquoi tu ne dois pas remplir manuellement tous les individus dans Protégé. Compare à [l'ontologie](02_Exemple_Corrige_Complet/04_Ontologie/ontologie.ttl).
