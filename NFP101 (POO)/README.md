# NFP101 · Programmer avec des objets

**Objectif.** Écrire et lire du code où chaque objet a une responsabilité. Au bout de ce guide, tu dois pouvoir écrire une classe, protéger son état et faire travailler ensemble plusieurs implémentations d’une même interface.

Écrit de 2 h le 30 janvier. L’annale de session 1 2025–2026 comporte un QCM, un exercice de polymorphisme d’interface et un exercice de réduction du couplage par composition. L’exercice d’interface offrait Java ou Python. Choisis pour les essais sur feuille le langage que tu écris le plus vite et travaille la lecture de l’autre. Le devoir annoncé en novembre est facultatif et hors évaluation. [Annale](https://par.moodle.lecnam.net/mod/resource/view.php?id=1007398) · [Devoir facultatif](https://par.moodle.lecnam.net/mod/forum/discuss.php?d=84568)

## Les notions dans l’ordre

| Notion | Ce que tu dois savoir faire sur papier |
|---|---|
| Classe, instance, constructeur | Initialiser tous les champs. Distinguer une valeur par instance d’un champ `static` partagé. |
| Références, identité, égalité | Si `b = a`, dessiner deux flèches vers le même objet. En Java, distinguer `==` entre références de `equals`. En Python, distinguer `is` de `==`. |
| Encapsulation | Garder les champs derrière des méthodes qui respectent une règle. Un getter qui renvoie directement une collection mutable permet parfois de contourner cette règle. |
| Héritage | Identifier un vrai « est un », appeler le constructeur parent et reconnaître une méthode redéfinie. |
| Polymorphisme | Pour `Canal canal = new CanalConsole(); canal.envoyer("x");`, le compilateur vérifie le contrat `Canal` et l’objet concret décide quelle implémentation est appelée. |
| Contrat, interface, classe abstraite | Expliquer les méthodes attendues, leurs conditions et leurs effets. Une interface décrit un rôle. Une classe abstraite peut aussi porter un état et du code commun. |
| Composition et couplage | Donner une responsabilité à un collaborateur et le recevoir via le constructeur. Un changement du collaborateur peut alors laisser le code appelant intact. |

Retiens aussi le vocabulaire du QCM : espace de noms, package Java, module Python, types mutables, portée, type déclaré et type réel. Côté Python, le *duck typing* permet de passer un objet qui fournit le comportement attendu même sans interface déclarée explicitement. Les QCM d’anciennes sessions abordent parfois d’autres langages. Travaille d’abord le socle Java/Python et vérifie le périmètre actuel dans Moodle. [Cours](https://par.moodle.lecnam.net/course/view.php?id=30578)

## Mise en route · Références et encapsulation (10 min)

En Python, on exécute `a = ["A"]`, `b = a`, `c = a.copy()`, puis `b.append("B")`. Que contiennent `a`, `b` et `c` ? Si un objet rend sa liste interne directement, quelle règle risque-t-on de contourner ?

<details>
<summary>Correction expliquée</summary>

`a` et `b` sont deux noms pour la même liste `["A", "B"]`. `c` désigne une autre liste qui contient `["A"]`. Trace les flèches avant et après l’ajout. Une copie superficielle protège ici la structure extérieure. Avec des objets mutables imbriqués, les éléments peuvent encore être partagés. Une classe qui limite le nombre d’inscriptions peut être contournée si l’appelant ajoute lui-même une inscription à la liste interne. Expose plutôt une vue adaptée et une méthode d’ajout qui vérifie la limite.

</details>

## Priorité 1 · Notifier sans connaître le canal (25 min)

Une application de réservation doit envoyer les mêmes messages vers la console et les conserver dans un journal. Écris sur papier :

1. Une interface `Canal` avec `envoyer(message)`.
2. Deux implémentations, `CanalConsole` et `CanalJournal`. Le journal stocke les messages dans l’ordre.
3. Une classe `Diffuseur` qui reçoit plusieurs canaux dans son constructeur. Sa méthode `diffuser` appelle chaque canal sans tester son type. Trace ce qui se passe pour les messages « Réservé » puis « Annulé ».

**Indice.** Écris les signatures de l’interface et de la méthode `diffuser` avant les corps. La liste du diffuseur contient des objets vus comme des `Canal`.

<details>
<summary>Correction Java, puis équivalent Python</summary>

```java
import java.util.ArrayList;
import java.util.List;

interface Canal {
    void envoyer(String message);
}

class CanalConsole implements Canal {
    @Override
    public void envoyer(String message) {
        System.out.println(message);
    }
}

class CanalJournal implements Canal {
    private final List<String> messages = new ArrayList<>();

    @Override
    public void envoyer(String message) {
        messages.add(message);
    }

    public List<String> historique() {
        return new ArrayList<>(messages);
    }
}

class Diffuseur {
    private final List<Canal> canaux;

    Diffuseur(List<Canal> canaux) {
        this.canaux = new ArrayList<>(canaux);
    }

    void diffuser(String message) {
        for (Canal canal : canaux) {
            canal.envoyer(message);
        }
    }
}
```

Sur feuille, imagine `CanalJournal journal = new CanalJournal()` puis `new Diffuseur(List.of(new CanalConsole(), journal))`. Pour chaque message, la première implémentation affiche, la seconde enregistre. Après deux appels, le journal contient `["Réservé", "Annulé"]`. Ajouter un troisième canal n’exige aucun nouveau `if`. La copie du constructeur fixe la liste des canaux du diffuseur tout en conservant les instances de chaque canal.

```python
class CanalConsole:
    def envoyer(self, message):
        print(message)

class CanalJournal:
    def __init__(self):
        self._messages = []

    def envoyer(self, message):
        self._messages.append(message)

    def historique(self):
        return tuple(self._messages)

class Diffuseur:
    def __init__(self, canaux):
        self._canaux = list(canaux)

    def diffuser(self, message):
        for canal in self._canaux:
            canal.envoyer(message)
```

En Python, les objets sont utilisables ici dès lors qu’ils offrent `envoyer` avec le comportement prévu. En Java, la relation est déclarée avec `implements`.

</details>

**Variante autonome (20 min).** Remplace les canaux par des modes de calcul de livraison : retrait gratuit et livraison facturée selon le poids. Écris un panier qui reçoit un mode et délègue à `prixLivraison(poids)`. Donne deux résultats chiffrés. Vérifie que le panier ne connaît aucune classe concrète de livraison.

## Priorité 1 · Réparer un mauvais héritage (15 min)

`RapportPDF extends FichierLocal`. Pour créer un rapport en mémoire, une méthode héritée `chemin()` lance une exception là où le contrat de `FichierLocal` promet un chemin valide. Propose un modèle utilisable avec un stockage disque ou mémoire.

<details>
<summary>Correction expliquée</summary>

Le rapport en mémoire ne respecte pas le contrat attendu d’un `FichierLocal`. Un appelant qui utilisait correctement `chemin()` reçoit désormais une exception. C’est une violation de la substituabilité. Modélise `RapportPDF` avec un collaborateur `Stockage` qui promet seulement `enregistrer(contenu)`, puis implémente `StockageDisque` et `StockageMemoire`. Si le chemin est réellement nécessaire, garde cette capacité dans le stockage disque. Explique sur ta copie quelle dépendance a disparu et quel contrat reste stable.

</details>

## Refaire Moodle dans l’ordre

1. **Polymorphisme et interfaces.** Pour chaque appel, note le type de la variable, le type créé et le corps de méthode exécuté. Ensuite écris un exemple sans notes. [Exercices polymorphisme](https://par.moodle.lecnam.net/mod/resource/view.php?id=1007363) · [Exercices contrats](https://par.moodle.lecnam.net/mod/resource/view.php?id=1007370)
2. **Annale session 1.** Fais le QCM en 25 min, l’interface et ses classes en 45 min, la composition en 35 min, puis relis 15 min. Dans l’exercice de programmation, commence par les signatures et une version simple de chaque méthode. Compare ensuite avec le corrigé, et réécris au propre les deux méthodes les plus difficiles. [Annale](https://par.moodle.lecnam.net/mod/resource/view.php?id=1007398) · [Corrigé](https://par.moodle.lecnam.net/mod/resource/view.php?id=1007399)
3. **Deuxième essai.** Fais le sujet blanc sans ordinateur. Une réponse de QCM est solide si tu peux donner un exemple ou un contre-exemple. [Sujet blanc](https://par.moodle.lecnam.net/mod/resource/view.php?id=1007396) · [Corrigé](https://par.moodle.lecnam.net/mod/resource/view.php?id=1007285)

**Prêt pour la prochaine étape** si tu peux expliquer `b = a`, écrire de mémoire constructeur/interface/implémentation, et justifier un choix de composition avec le contrat que tu veux préserver.
