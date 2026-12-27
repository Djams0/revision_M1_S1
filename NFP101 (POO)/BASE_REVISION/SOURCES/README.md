# Sources et conservation

L'[index](../INDEX_SOURCES.csv) est le registre central. Les trois sujets PDF existaient avant cette mission dans le dossier parent. Ils ont été lus sans modification ; aucune nouvelle copie d'un sujet, support, correction ou forum privé n'est publiée.

| ID | Fichier historique existant | Empreinte Git blob |
|---|---|---|
| ANN-00 | [sujet-0-nfp101.pdf](../../sujet-0-nfp101.pdf) | `5b18c08af15e5e641aed029d5271ae927669c5be` |
| ANN-01 | [exam-nfp101-2026-1.pdf](../../exam-nfp101-2026-1.pdf) | `cd6f596da78bcc3144afa842f4531db00180a15a` |
| ANN-02 | [exam-nfp101-2026-2.pdf](../../exam-nfp101-2026-2.pdf) | `7b34959e6ac92c94127fb6502c700432e3debc3f` |

Les droits de redistribution de ces fichiers déjà présents n'ont pas été établis ; le dépôt est **public**. La présence préalable n'est pas une autorisation de republier. Vérifier les droits avec l'enseignant avant toute duplication ou diffusion ; ne pas effacer de sa propre initiative l'existant. En cas de retrait nécessaire, discuter également de l'historique Git avec le propriétaire.

## Moodle et conservation

Le [cours actuel](https://par.moodle.lecnam.net/course/view.php?id=30578) exige une authentification CNAM. Le 27/12/2026, les 57 originaux (52 PDF, 2 notebooks, 3 ZIP) ont été à nouveau téléchargés et comparés aux empreintes du 26/12 : **57/57 identiques**. L'archive privée `NFP101_SOURCES_PERSONNELLES_2026-12-27.zip` (9 735 092 octets) a été créée, contrôlée et sauvegardée dans l'espace personnel ChatGPT de l'étudiant. Elle contient les 57 fichiers intacts, `MANIFESTE_SOURCES.csv` et `LIRE_AVANT_EXTRACTION.txt`. ZIP et SHA-256 de chaque membre vérifiés. Ne pas publier l'archive, ni un lien privé d'accès, dans GitHub.

### Extraction locale (une fois l'archive téléchargée depuis l'espace personnel)

1. Ouvrir le dossier `NFP101 (POO)/BASE_REVISION` dans la copie locale du dépôt.
2. Créer le dossier `SOURCES/PRIVE_LOCAL/` si absent, puis extraire **le contenu** du ZIP directement dans ce dossier, sans créer un dossier enveloppe supplémentaire. Conserver les sous-dossiers de chapitres et le manifeste.
3. Les chemins `chemin_local` de l'index sont relatifs à `BASE_REVISION` ; ils deviennent utilisables après extraction. En cas de doute, suivre le lien Moodle et contrôler SHA-256 avec le manifeste. Ne pas modifier les originaux.
4. Vérifier `git check-ignore -v SOURCES/PRIVE_LOCAL/MANIFESTE_SOURCES.csv` et `git status --short --untracked-files=all` ; ne jamais utiliser `git add -f` sur ces fichiers. Les trois copies Git historiques sont également signalées ci-dessus ; leur diffusion n'est pas autorisée par le simple fait qu'elles sont déjà présentes.

### Droits et confidentialité

- **26 PDF** : mention explicite CC BY-SA 4.0, François Barthélémy ; page de mention et attribution dans le manifeste. [Licence officielle](https://creativecommons.org/licenses/by-sa/4.0/deed.fr) : attribution appropriée, lien de licence, indication des modifications et partage dans les mêmes conditions des adaptations si redistribuées ; vérifier les éventuels contenus tiers non couverts. Aucun de ces PDF n'est republié ici.
- **31 autres fichiers** : pas de licence ouverte constatée. Conservation pédagogique personnelle des exemplaires rendus téléchargeables par le cours ; pas de redistribution. L'[article L122-5 du CPI](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000006278915) encadre la copie privée et ses exceptions (notamment logiciels et bases de données) : ne pas invoquer la copie privée comme droit général à copier des logiciels. Les fichiers sources d'exercice sont fournis pour l'utilisation pédagogique, avec conservation pour cet usage seulement ; pas de licence de réutilisation publique établie. Respecter toute consigne complémentaire de l'enseignant.
- Vidéos et relectures de QCM : seuls liens, références et synthèses originales sont enregistrés dans Git. Les transcriptions automatiques ne sont pas redistribuées. M1007325 affiche CC BY-NC-ND sur le lecteur ; pas d'extension de cette licence aux autres vidéos par déduction.
- Ne jamais commiter identifiants, cookies, jetons, données nominatives de forum, historique de tentatives ou copies privées. Les synthèses ne sont pas des corrections officielles.

## Documentation complémentaire du cours

Les 27 liens pédagogiques et techniques extraits des annotations de liens PDF et du guide JavaScript sont catalogués sous EXT-03 à EXT-29 (source et page, destination et redirection éventuelle). Les pages d’entrée ont été consultées pour 26 d’entre eux ; isocpp.org inaccessible via la recherche web. Cette consultation établit leur fonction, pas la lecture intégrale des spécifications. La documentation externe ne prime jamais sur les consignes du professeur. Le guide administratif de remise EXT-01 et la page de scolarité EXT-02 ont aussi été ouverts. Les SHA-256 des 57 fichiers récupérés et revérifiés sont consignés dans les observations de l’index pour vérifier ultérieurement les versions, sans publier les originaux.
