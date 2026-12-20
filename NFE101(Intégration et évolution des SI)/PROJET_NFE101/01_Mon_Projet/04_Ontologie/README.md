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
