# Mon carnet des mappings
Source officielle : [TP RDB/RDF pages 3 à 5](https://par.moodle.lecnam.net/mod/resource/view.php?id=997033).
Pour chaque règle : écris Mapping ID, SELECT, target, type XSD, une ligne SQL témoin et ses triplets. Les cibles sont des modèles ; `{id}` est remplacé par la valeur de colonne. Le nom de classe est une IRI de vocabulaire, le nom de l'objet une IRI de ressource.
| ID | SELECT (colonnes exactes) | Target | test / résultat |
|---|---|---|---|
| TODO | TODO | TODO | TODO |
| TODO | TODO | TODO | TODO |
| TODO | TODO | TODO | TODO |

Astuce : pour une donnée numérique, utiliser datatype xsd:integer ou xsd:decimal si SQL réellement numérique. Un identifiant source qui n’est pas un nombre calculable reste du texte ; ne pas confondre littéral et modèle d’IRI.
[Correction OBDA](../../02_Exemple_Corrige_Complet/06_Mappings/mappings.obda) · [suite](../07_Requetes_SPARQL/README.md).

## TODO relation plusieurs-à-plusieurs
Écris le SELECT des deux FK ; relève l'IRI exacte de chaque parent pour une ligne réelle, puis le triplet objet que tu obtiendras. Compare au fichier [correction bibliothèque](../../02_Exemple_Corrige_Complet/06_Mappings/mappings.obda). [Exercice de liaison JSON](../../02_Exemple_Corrige_Complet/02_Datasets/JSON_vers_CSV/README.md).
