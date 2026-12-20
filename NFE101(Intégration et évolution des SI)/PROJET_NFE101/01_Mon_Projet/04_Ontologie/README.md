# 4. Créer MA TBox OWL dans Protégé

Source du cours : [Moodle](https://par.moodle.lecnam.net/mod/resource/view.php?id=997023). [Correction analogue](../../02_Exemple_Corrige_Complet/04_Ontologie/ontologie.ttl).
**Travaille dans ce dossier.** Les exemples illustrent la méthode, pas la solution de ton projet.


Une ontologie est le vocabulaire du domaine, indépendant du nom des tables. RDF = fait (sujet, prédicat, objet). RDFS = structure et inférence ; OWL = plus d'axiomes. Exemple fictif : un soin est un événement ; `<https://example.org/soin/1> a ex:Soin` ; `ex:soin1 ex:concerne ex:animal1`. Une data property mène à une valeur comme `"Chat"`, une object property à une IRI d'objet.
1. Ouvre Protégé Desktop, File → New (OWL). Choisis IRI de ton ontologie (exemple fictif : https://example.org/clinique), pas un chemin local.
2. Classes : sélectionne owl:Thing, bouton Add subclass ; nomme les concepts décidés, pas des lignes individuelles.
3. Object properties : Add subproperty ; renseigne Domain et Range (classes). Data properties : domaine et type XSD (string, integer, decimal, date selon donnée). Domaine/portée donnent une sémantique, pas une validation des lignes.
4. Prends une capture de tes classes et propriétés (plein écran). File → Save as → Turtle : `ontologie.ttl` dans ce dossier. Le [gabarit](ontologie.ttl) est une aide à la lecture, tu peux l'ouvrir mais construis toi-même la TBox.
5. Conserve une nomenclature et un préfixe cohérents. Les objets arriveront de SQL, ne saisis pas toutes les instances à la main. Ontop s'appuie sur le profil OWL 2 QL ; reste sur des axiomes simples.
6. Dans [correspondance.md](correspondance.md), explique quelles colonnes deviendront des propriétés. Test de compréhension : quel fait serait inféré pour une sous-classe ? Pourquoi un code SQL ne suffit-il pas comme IRI globale ?


## Point de contrôle
- [ ] Classes principales.
- [ ] Propriété objet (relation) + propriété de données typée.
- [ ] TTL ouvert et sauvegardé.
- [ ] Diagramme / capture personnelle.

**Suite :** [étape suivante](../05_Configuration_Ontop/README.md).

## Mini-leçon anime fictif — ne pas copier comme modèle final
Une classe représente un ensemble : « FilmImaginaire » ; un individu est une ressource précise, par exemple `<https://example.org/demo/film/42>`. Le titre « La lune de verre » est un littéral (pas une IRI). Une propriété de données donne un titre ou un nombre ; une propriété objet relie un film à un atelier fictif. La classe n'est pas la table : une table de liaison n'implique pas obligatoirement une classe OWL ; si le lien n'a aucun attribut propre, une propriété objet suffit souvent. Une FK n'est pas le fait RDF ; **le mapping** traduit sa valeur en IRI du parent.
```mermaid
flowchart LR
 I["film/42 (individu)"] -->|rdf:type| C["FilmImaginaire (classe)"]
 I -->|titre| V["La lune de verre (littéral)"]
 I -->|fabriquePar| S["atelier/7 (individu)"]
 S -->|rdf:type| A["Atelier (classe)"]
```
- RDF : sujet, prédicat, objet. IRI identifie une ressource ; les littéraux n'identifient pas un objet. RDFS déclare classe, domaine, portée et sous-classe ; si FilmImaginaire sous-classe de Oeuvre, son instance est aussi une Oeuvre. OWL ajoute des axiomes ; le projet ne nécessite ni restrictions complexes ni toutes les fonctions OWL2.
- Préparation : ouvre d'abord [correspondance.md](correspondance.md). Écris classes, attributs, relation et le sens des valeurs. Envisage une propriété objet directe pour un lien studio si association sans attribut. Ne génère pas toutes les instances à la main.
- Dans Protégé : File → New ontology, saisis ton IRI de vocabulaire (sans espaces, ne choisis pas un exemple définitif). Si l'onglet n'est pas visible : Window → Tabs → Entities. Dans Entities → Classes, sélectionner owl:Thing puis bouton Add subclass (icône + dans hiérarchie) ; écrire nom local choisi, Enter. Répéter pour ton deuxième concept. Sélectionner la classe : vérifier IRI en haut, hiérarchie affichée.
- Dans Entities → Object properties : sélectionner owl:topObjectProperty, Add subproperty ; dans description, ajouter Domains et Ranges via + et choisir les classes. Ne pas renseigner range avec xsd:string. Dans Data properties : topDataProperty, + ; domaine classe, range type XSD approprié (string/integer). **Domaine et portée sont des axiomes d'inférence, pas des contraintes SQL.**
- File → Save as → Turtle ; choisir dossier 04_Ontologie et fichier ontologie.ttl. Ferme et rouvre le fichier pour vérifier le préfixe et les entités ; ne crée pas un nouveau projet par accident. Dans Active Ontology, relève l'IRI.
- Ce sont des instructions et schémas, pas des captures GUI. Les captures officielles à comparer sont dans [TP OWL](https://par.moodle.lecnam.net/mod/resource/view.php?id=997023) et [TP RDB/RDF](https://par.moodle.lecnam.net/mod/resource/view.php?id=997033). Ne pas copier une capture de cours dans ton PDF.
**Questions** : une IRI est-elle forcément une page accessible ? Quelle différence entre une instance et une classe ? Pourquoi deux lignes d'association peuvent devenir deux triplets avec le même sujet ? 
**Suite :** [connexion](../05_Configuration_Ontop/README.md).
