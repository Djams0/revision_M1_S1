# Corrigé : résultats vérifiés et explications

**Exercice d'apprentissage terminé, distinct du devoir.** Jeu réel : Insee, Code officiel géographique (COG) 2026, [source](https://www.insee.fr/fr/information/8740222), [catalogue](https://www.data.gouv.fr/datasets/code-officiel-geographique-1), Licence Ouverte. Extrait obtenu en sélectionnant les régions 11 et 53 et tous leurs départements ; colonnes REG, DEP, LIBELLE conservées et renommées, valeurs intactes. Les deux CSV fournis correspondent aux INSERT de base.sql.

**Schéma :** Region (code_region PK, nom) ← Departement (code_departement PK, nom, code_region FK).
L'ontologie décrit les classes Region et Departement ; appartientA relie les objets ; les noms sont des littéraux. Dans ontologie.obda, la FK code_region produit la même IRI que le mapping région.

## Résultats réellement exécutés
Ontop CLI 5.5.0, H2 2.3.232 (mode MySQL), Java 21 sous Linux le 20/12/2026. DDL/INSERT et les trois blocs SPARQL de cette version exécutés avec succès. **MySQL Windows et l'interface Protégé Desktop ne sont pas testés ici.** Reproduire les étapes du tutoriel dans Protégé.

- SQL : 2 régions, 12 départements, zéro orphelin.
- Q1 : 12 instances de Departement (mêmes codes et noms que le CSV).
- Q2 : 12 lignes, chacune avec sa région.
- Q3 : 4 départements de Bretagne.

### Q2 — résultat complet (IRI de département abrégée au suffixe)
| Code | Département | Région |
|---|---|---|
| 22 | Côtes-d'Armor | Bretagne |
| 29 | Finistère | Bretagne |
| 35 | Ille-et-Vilaine | Bretagne |
| 56 | Morbihan | Bretagne |
| 75 | Paris | Île-de-France |
| 77 | Seine-et-Marne | Île-de-France |
| 78 | Yvelines | Île-de-France |
| 91 | Essonne | Île-de-France |
| 92 | Hauts-de-Seine | Île-de-France |
| 93 | Seine-Saint-Denis | Île-de-France |
| 94 | Val-de-Marne | Île-de-France |
| 95 | Val-d'Oise | Île-de-France |

### Q3 — filtre Bretagne
| Code | Département |
|---|---|
| 22 | Côtes-d'Armor |
| 29 | Finistère |
| 35 | Ille-et-Vilaine |
| 56 | Morbihan |

Les trois sorties ont été comparées à la source CSV ; la jointure et le filtre SQL ont donné les mêmes lignes. Les IRI réelles sont préfixées par https://example.org/cog/id/departement/. Q2 utilise la même variable ?r dans deux motifs : c'est la jointure implicite, calculée par Ontop. Q3 ajoute un FILTER textuel. Ce n'est pas un rapport à remettre ni une capture graphique.
