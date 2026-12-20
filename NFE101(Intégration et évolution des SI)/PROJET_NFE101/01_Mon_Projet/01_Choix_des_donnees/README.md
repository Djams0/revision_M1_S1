# 1. Choisir une vraie source ouverte

Source du cours : [Moodle](https://par.moodle.lecnam.net/mod/resource/view.php?id=997033). [Correction analogue](../../02_Exemple_Corrige_Complet/01_Choix_des_donnees/README.md).
**Travaille dans ce dossier.** Les exemples illustrent la méthode, pas la solution de ton projet.


**Choix recommandé : Code officiel géographique (COG) 2026 de l'Insee.** Ce n'est pas une solution : tu choisiras ton périmètre, tes relations et ton vocabulaire. Il comporte plusieurs fichiers clairement reliables, pas de données personnelles, import simple, codes stables. La référence date du 1/01/2026. Licence Ouverte / Open Licence indiquée sur [data.gouv.fr](https://www.data.gouv.fr/datasets/code-officiel-geographique-1). [Documentation des champs Insee](https://www.insee.fr/fr/information/8740222) · [ZIP CSV officiel](https://www.insee.fr/fr/statistiques/fichier/8740222/cog_ensemble_2026_csv.zip). Archive effectivement téléchargée et inspectée le 20/12 : 1 961 824 octets ; trois fichiers utiles font 3 573 256 octets (avant sous-ensemble).
- `v_region_2026.csv`, 1 245 octets, REG et LIBELLE.
- `v_departement_2026.csv`, 6 076 octets, DEP, REG, LIBELLE.
- `v_commune_2026.csv`, 3 565 935 octets, TYPECOM, COM, REG, DEP, LIBELLE.
**Difficulté : faible à modérée.** Les codes sont du texte (zéros initiaux, 2A/2B), ne pas convertir en entiers. TYPECOM permet de distinguer commune/arrondissement/associée/déléguée ; choisis uniquement les communes ordinaires si cela correspond à ton périmètre. Prends quelques départements ou une région réelle pour rester dans les annexes. Une FK ne doit pas référencer une ligne que tu as filtrée. Le cours ne fixe pas de nombre de lignes ; l'extrait doit être expliqué et conserver les relations.
Questions possibles à définir toi-même : lister des objets, relier deux niveaux administratifs, sélectionner selon une condition existante (code, libellé ou périmètre). Ne déduis pas de population si elle n'est pas fournie.
**TODO dans ce fichier :** note ta problématique, pourquoi ce choix, périmètre exact, les colonnes utiles et trois questions en français. Compare les clés dans les fichiers avant de choisir.


## Point de contrôle
- [ ] Source et licence notées.
- [ ] Périmètre utile et réel choisi.
- [ ] Au moins une relation explicite identifiée.

**Suite :** [étape suivante](../02_Datasets/README.md).
