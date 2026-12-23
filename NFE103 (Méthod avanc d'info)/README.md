# NFE103 · Modéliser un système avec UML

**Objectif.** Transformer une demande métier en diagrammes qu’une équipe peut relire, valider et implémenter. Pour l’écrit, apprends d’abord à distinguer les quatre demandes courantes : qui utilise le système, quelles données il manipule, dans quel ordre les messages circulent et comment un objet change d’état.

Écrit de 3 h le 19 janvier. La fiche du cours fixe la validation à 10/20 et autorise les supports de l’UE, les exercices et les notes personnelles sur papier. Le sujet d’entraînement Moodle accorde 14 points sur 20 à l’étude de cas. [Modalités](https://par.moodle.lecnam.net/mod/resource/view.php?id=1008646) · [Sujet EasyCareer](https://par.moodle.lecnam.net/mod/resource/view.php?id=1008686)

## Les notions à savoir utiliser

| Si l’énoncé te demande… | Fais… | Vérifie… |
|---|---|---|
| « Qui fait quoi ? » | Cas d’utilisation. Acteurs externes, objectifs sous forme de verbes, frontière du système. | « Réserver une salle » est un but. « Table réservation » est un détail de conception. |
| « Quelles informations et relations ? » | Classes. Noms au singulier, attributs utiles, associations, multiplicités. | Pour une salle donnée, combien de réservations ? Pour une réservation donnée, combien de salles ? |
| « Comment se déroule ce scénario ? » | Séquence. Lignes de vie, messages lus de haut en bas, bloc `alt` pour les branches possibles. | Chaque message part de l’objet qui l’envoie. Les gardes distinguent succès et refus. |
| « Qu’arrive-t-il à cet objet ? » | États-transitions. État initial, états stables, événements, gardes éventuelles. | « Confirmée » est un état, « confirmer » un événement. |
| « Quelles étapes, décisions ou tâches parallèles ? » | Activité. Actions, branchements avec conditions, fusion, et barres pour le parallélisme. | Une décision choisit un chemin. Une fourche en ouvre plusieurs. |

Une **association** exprime un lien entre objets. L’**agrégation** (losange blanc côté tout) exprime un lien tout-partie sans propriété exclusive forte. La **composition** (losange plein côté tout) convient si la partie appartient à un seul tout à la fois et dépend de lui pour son cycle de vie dans le modèle. L’**héritage** exprime « est un » et le triangle pointe vers le type général. Justifie chaque lien à partir d’une phrase du cas.

**OCL** exprime une règle compacte attachée à un modèle. `context Reservation inv: self.debut < self.fin` signifie que cette règle doit rester vraie pour chaque réservation. **MDA** organise le passage entre modèles, par exemple d’un modèle indépendant de la plateforme (PIM) vers un modèle adapté à une plateforme (PSM). UML fournit des notations qui peuvent servir à représenter les modèles. Pour l’agilité, retiens au minimum la boucle incrément → retour utilisateur → ajustement des priorités. [OCL](https://par.moodle.lecnam.net/mod/resource/view.php?id=1008664) · [Cours et agilité](https://par.moodle.lecnam.net/course/view.php?id=30540)

## Priorité 1 · Réserver une salle (35 min)

Une association permet à ses membres de demander une salle pour une plage horaire. Une demande désigne un membre et une salle. Le système vérifie la disponibilité avant de l’enregistrer. Si la salle est indisponible, il affiche un refus et aucune réservation n’est créée. Un gestionnaire peut confirmer une demande en attente. Un membre peut annuler une demande en attente ou confirmée. Une réservation confirmée peut être terminée après utilisation.

1. Dessine les acteurs et leurs objectifs.
2. Dessine les classes et multiplicités. Écris une règle sur les horaires en OCL.
3. Dessine la séquence de demande, avec ses deux issues.
4. Dessine le cycle de vie d’une réservation. Fais apparaître l’événement qui déclenche chaque transition.

**Indice après 10 min.** Suis le même scénario dans les quatre dessins. Si le refus empêche la création, demande-toi à quel endroit ce refus doit apparaître.

<details>
<summary>Correction expliquée</summary>

**Cas d’utilisation.** Membre → demander et annuler une réservation. Gestionnaire → confirmer. La vérification fait partie du scénario de demande. La salle physique et la base interne ne sont pas des acteurs.

**Classes.** `Membre "1" — "0..*" Reservation` et `Salle "1" — "0..*" Reservation`. Chaque réservation pointe vers un membre et une salle. Une salle peut exister avant sa première réservation. Place `debut` et `fin` dans `Reservation`. Pas de composition par défaut, puisque l’énoncé ne précise pas qu’une suppression de salle entraîne la suppression de l’historique.

```ocl
context Reservation
inv CreneauValide: self.debut < self.fin
```

Ici, on suppose que les deux horaires sont comparables. L’invariant ne vérifie que l’ordre des dates. Le contrôle des chevauchements est une règle distincte.

**Séquence.**

```mermaid
sequenceDiagram
  actor M as Membre
  participant I as Interface
  participant S as Service de réservation
  M->>I: Demander(salle, début, fin)
  I->>S: Traiter la demande
  S->>S: Vérifier la disponibilité
  alt Créneau disponible
    S->>S: Créer une réservation en attente
    S-->>I: Demande enregistrée
  else Créneau indisponible
    S-->>I: Refus
  end
  I-->>M: Afficher le résultat
```

**États.** À la création, la réservation est *En attente*. `confirmer` mène à *Confirmée*. `annuler` mène à *Annulée* depuis *En attente* ou *Confirmée*. `clôturer [utilisation terminée]` fait passer *Confirmée* à *Terminée*. Le refus initial reste dans la séquence, car à ce stade aucun objet réservation n’existe.

**Auto-correction sur 10.** Acteurs et objectifs (2), classes et multiplicités (3), OCL (1), séquence (2), états (2). Ce barème est un outil d’entraînement. Corrige d’abord les erreurs qui se répercutent dans plusieurs dessins.

</details>

**Variante autonome (20 min).** Dans un atelier, un adhérent fait une demande portant sur un ou plusieurs créneaux. L’atelier accepte ou refuse la demande entière. Ajoute une classe `Créneau` et modifie les quatre dessins. Contrôle différé : une demande a `1..*` créneaux, la décision porte sur la demande et une demande peut exister à l’état *Refusée* si elle est enregistrée avant décision.

## Priorité 1 · Refaire les exercices Moodle

1. **ED1, diagramme de classes.** Dans l’énoncé, souligne les noms. Écarte ceux qui sont de simples attributs et écris une phrase par association dans les deux sens. Compare ensuite les classes puis les multiplicités, une association à la fois. [Énoncé ED1](https://par.moodle.lecnam.net/mod/resource/view.php?id=1008667) · [Corrigé classes](https://par.moodle.lecnam.net/mod/resource/view.php?id=1008668)
2. **ED6, états-transitions.** Fais une colonne « états » et une colonne « événements ». Trace les flèches depuis l’état initial, puis suis à la main un parcours normal et un parcours d’annulation. [Énoncé ED6](https://par.moodle.lecnam.net/mod/resource/view.php?id=1008682) · [Corrigé](https://par.moodle.lecnam.net/mod/resource/view.php?id=1008683)
3. **EasyCareer, sujet blanc.** Fais d’abord les questions de cours en 30 min. Pour le cas, repère l’objet qui relie le candidat et l’offre, puis conserve cet objet dans les classes, la séquence et les états. Pour 3 h, essaie 35 min de théorie, 20 min de lecture et brouillon, 105 min de diagrammes, 20 min de contrôle. [Sujet Moodle](https://par.moodle.lecnam.net/mod/resource/view.php?id=1008686)

## Avant l’épreuve

- [ ] Je lis et je justifie une multiplicité dans les deux sens.
- [ ] Je sais dessiner les quatre diagrammes sur un même récit sans me contredire.
- [ ] Je peux expliquer en deux phrases UML, MDA et une règle OCL.
- [ ] J’ai une fiche papier avec un exemple de chaque notation et j’ai fait un sujet de 3 h.
