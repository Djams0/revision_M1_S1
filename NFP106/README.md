# NFP106 · Dérouler les algorithmes d’IA à la main

**Objectif.** Transformer une situation en problème de recherche, puis expliquer quelle méthode choisir et pourquoi. Les exercices sur papier évaluent la trace de ton raisonnement : écris les règles avant de calculer.

Écrit de 3 h le 29 janvier. Priorité aux agents, à l’exploration et aux contraintes des fiches Moodle. L’introduction 2026–2027 annonce une **feuille A4 manuscrite recto-verso** autorisée. Mets-y surtout des traces courtes, les règles de sélection et les erreurs fréquentes. Vérifie les consignes définitives avant l’épreuve. [Introduction du cours](https://par.moodle.lecnam.net/mod/url/view.php?id=1010136) · [Programme de l’UE](https://www.cnam.fr/formation/electronique-informatique-telecommunication/informatique-systemes-dinformation-et-numerique/intelligence-artificielle-2)

## Les notions dans l’ordre

- **Agent et environnement.** Un agent observe par ses capteurs et agit par ses actionneurs. Une mesure de performance définit le succès. Exemple de robot de livraison : livraison à l’heure et sans dommage, entrepôt et personnes, roues et frein, caméra et capteurs de proximité. Si la caméra ignore ce qui se passe derrière un mur, l’environnement est partiellement observable. Si le déplacement peut échouer malgré la même action dans le même état, il est stochastique.
- **Problème de recherche.** Donne l’état initial, les actions légales, le résultat de chaque action, le test de but et le coût. Un nœud de recherche garde aussi son parent et le coût du chemin. La **frontière** contient les nœuds déjà générés qui restent à traiter.
- **Largeur (BFS)** utilise une file, donc traite les profondeurs croissantes. Elle donne un chemin de coût minimal si les actions ont toutes le même coût. **Profondeur (DFS)** suit une branche avant de revenir. Elle peut rester coincée dans l’exploration en arbre sur un chemin infini. Pour un arbre de branchement `b` et de profondeur limite `d`, il peut y avoir `b^d` nœuds au niveau `d`. Le moment du test de but change le nombre exact de nœuds générés.
- **Coût uniforme** choisit le plus petit coût déjà payé `g`. **Glouton** choisit la plus petite estimation restante `h`. **A*** choisit le plus petit `f = g + h`. Une heuristique admissible ne surestime jamais le coût optimal restant. Une heuristique cohérente vérifie `h(n) ≤ coût(n,n') + h(n')` sur chaque arc, avec `h(but) = 0`. Dans les traces, conserve le meilleur `g` connu pour chaque état, et note quand il faut mettre à jour son parent.
- **CSP.** Écris les variables, leurs domaines et les contraintes. Le *backtracking* essaie une affectation, revient en arrière à une contradiction et restaure les domaines. Le *forward checking* filtre les domaines des voisins non affectés après un choix. **MRV** choisit la variable ayant le moins de valeurs restantes.

## Priorité 1 · Largeur, profondeur et A* (35 min)

Graphe orienté de départ `S` et de but `G`. Arcs : `S→A(1), S→B(3), A→C(2), A→G(8), B→C(1), B→G(6), C→G(2)`. Les nombres sont les coûts. Pour BFS et DFS, déroule l’arbre des chemins sans fusionner les états atteints par des chemins différents. Prends les successeurs dans l’ordre alphabétique et teste le but à la génération pour BFS, au retrait pour DFS. Pour A*, teste le but au retrait, départage les égalités sur `f` par ordre alphabétique et garde le meilleur `g` par état. Heuristique : `h(S)=4, h(A)=4, h(B)=2, h(C)=2, h(G)=0`.

1. Dessine les arcs et note les parents à chaque découverte.
2. Fais BFS et DFS. Écris l’ordre d’exploration, le chemin et son coût.
3. Fais A* dans un tableau « nœud choisi / g / h / f / nouvelle frontière ». Explique pourquoi il ne s’arrête pas à la découverte du premier `G`.

**Indice.** Après `S`, A* a `A(1+4)` et `B(3+2)` en frontière. Dessine ensuite une ligne par nœud choisi.

<details>
<summary>Correction expliquée</summary>

- **BFS.** Développe `S` puis `A`. En développant `A`, génère `C` puis `G` et s’arrête. Chemin `S→A→G`, coût `1+8=9`. Il y a seulement deux arcs, mais un trajet de trois arcs peut coûter moins.
- **DFS.** Retire `S, A, C, G` dans cet ordre. Il descend d’abord par `C`. Chemin `S→A→C→G`, coût `1+2+2=5`. Ici DFS trouve un bon trajet par l’ordre des successeurs.

| Retiré | g | h | f | Frontière après traitement, avec f |
|---|---:|---:|---:|---|
| S | 0 | 4 | 4 | A(5), B(5) |
| A | 1 | 4 | 5 | B(5), C(5), G(9) |
| B | 3 | 2 | 5 | C(5), G(9) |
| C | 3 | 2 | 5 | G(5) |
| G | 5 | 0 | 5 | But atteint |

Par `B`, on proposerait `C` à `g=4` alors que son `g` vaut déjà 3. En revanche `C` améliore `G` de 9 à 5. On met à jour le parent de `G`. Le chemin A* est `S→A→C→G`, coût 5. Arrêter A* à la génération de `G` aurait rendu le trajet à 9.

</details>

**Variante autonome (15 min).** Remplace le coût de `A→C` par 5. Rejoue A* et souligne les mises à jour. Contrôle après l’essai : A* améliore `g(C)` de 6 à 4 via `B`, puis trouve le chemin `S→B→C→G` de coût 6.

## Priorité 1 · Contraintes et retour arrière (25 min)

Trois stands A, B et C doivent avoir des créneaux tous différents. Domaines initiaux : `A={1,2}`, `B={1,3}`, `C={1,3}`. Choisis la variable par MRV, départage par ordre alphabétique et teste les valeurs par ordre croissant. Trace chaque affectation et chaque domaine modifié jusqu’à une solution.

<details>
<summary>Correction expliquée</summary>

1. `A=1`. Supprime 1 de B et C, il reste `B={3}, C={3}`.
2. `B=3`. Supprime 3 de C : domaine vide. C’est une contradiction détectée avant d’affecter C. B n’a aucune autre valeur sous `A=1`, donc remonte à A et restaure les domaines.
3. `A=2`. B et C gardent chacun `{1,3}`. MRV départage par ordre alphabétique.
4. `B=1`, donc `C={3}`. `C=3` termine la recherche. Vérifie les trois inégalités.

Le choix MRV porte sur la variable, puis on choisit une valeur. Le *forward checking* peut laisser des conflits entre deux variables non encore affectées, comme B et C après `A=1`.

</details>

**Variante autonome (10 min).** Ajoute `A<C` et refais la trace. Après l’exercice, vérifie que `A=2, B=1, C=3` convient toujours et que tu sais expliquer pourquoi `A=1` échoue.

## Compléments de révision (20 min)

**Recherche locale.** On optimise un score sur un état complet. Le *hill climbing* choisit un meilleur voisin et peut rester bloqué sur un maximum local. Le recuit simulé peut accepter temporairement une dégradation, surtout au début. Exemple : `a(3) → b(5) → c(4) → d(8)` avec ces seules connexions dans les deux sens. La montée gloutonne depuis a s’arrête à b. Pour atteindre d, il faut accepter le passage par c ou repartir ailleurs.

**Minimax.** MAX suppose que MIN répond au mieux contre lui. Remonte depuis les feuilles puis choisis la branche de MAX. Si les deux branches de MIN ont les feuilles `3,5` et `2,9`, elles valent 3 et 2 : MAX prend la première. En alpha-bêta, après avoir trouvé 3 à gauche, tu peux élaguer la feuille 9 si la branche droite a déjà montré une feuille 2. MIN peut garantir une valeur au plus égale à 2 sur cette branche.

Si les derniers chapitres le demandent, révise l’inférence (appliquer une règle à des faits), le supervisé (étiquettes connues), le non supervisé (structures dans les données) et le renforcement (actions et récompenses). Pour chacun, donne un exemple et le type de résultat à produire.

## Refaire les exercices Moodle

1. **Fiche 1, traversées de rivière.** Étudie la correction du premier exercice, puis reprends le second sur feuille. Pour les missionnaires et cannibales, code un état par les deux effectifs sur la rive de départ et la position de la barque. Tu peux déduire les effectifs de la rive d’arrivée. Pour le second exercice, code la rive de chaque personnage ou objet, y compris celle du conducteur. Après chaque traversée, vérifie les contraintes sur **les deux rives**. Commence le diagramme avec toutes les actions légales depuis l’état initial, puis développe jusqu’à épuiser les états atteignables. Relie à un nœud déjà dessiné si tu retombes sur le même état. [Fiche 1](https://par.moodle.lecnam.net/mod/url/view.php?id=1015315) · [Correction du premier exercice](https://par.moodle.lecnam.net/mod/url/view.php?id=1015316)
2. **Fiche 2, taquin.** Dessine la case vide et applique l’ordre haut, bas, gauche, droite prescrit. L’énoncé demande une exploration en arbre. Respecte son moment de test du but, notamment à la génération en largeur, puis compare les nœuds générés au test au retrait. [Fiche 2](https://par.moodle.lecnam.net/mod/url/view.php?id=1017346) · [Correction](https://par.moodle.lecnam.net/mod/url/view.php?id=1018202)
3. **Ensuite**, prends un exercice de chaque famille dans les fiches suivantes. Fais les exercices de révision avec un chronomètre quand tu as déjà refait largeur/profondeur, A* et CSP sans aide. [Exercices dirigés](https://par.moodle.lecnam.net/course/section.php?id=452520) · [Feuille de révision](https://par.moodle.lecnam.net/mod/url/view.php?id=1025154)

**Auto-test.** Tu dois pouvoir produire une trace avec les parents et les coûts, justifier le moment du test de but et revenir en arrière en restaurant les domaines. Si tu peux faire les trois, ajoute les exercices sur les chapitres suivants.
