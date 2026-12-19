# Template KiCad InspireTech – 2 couches

Template KiCad 10 pour les projets de l'équipe électronique InspireTech Studio.
Il reprend la structure de dossier de conception mise au point sur le projet ZAKARIA_NODE_UNIVERSEL
(page de garde, architecture, schéma principal, historique, jobset de livrables), en version vierge,
avec une carte 2 couches pré-réglée pour la fabrication InspireTech
([capacités de fabrication](https://www.inspiretech.tn/pcb-manufacturing)).

## Démarrer un projet

1. KiCad : Fichier > Nouveau projet depuis un modèle > Modèles utilisateur > InspireTech.
   Les fichiers `InspireTech_Template.*` (projet, schéma racine, PCB, règles, jobset) prennent le nom du
   nouveau projet ; les sous-feuilles (`BLOCK_DIAGRAM`, `SCHEMA_PRINCIPAL`, `HISTORIQUE`) gardent le leur.
2. Renseigner les variables : Fichier > Paramètres du schéma > Projet > Variables de texte (voir le tableau
   plus bas). Cartouches, page de garde et historique se mettent à jour seuls.
3. Page de garde : compléter la ligne de fonction, DESCRIPTION et CARACTÉRISTIQUES.
   Après la première exécution du jobset, placer le rendu `Images/<projet>_Rev<X>_3D_iso.png` dans le
   cadre « RENDU 3D » (Placer > Image).
4. Dessiner le schéma dans `SCHEMA_PRINCIPAL`. Chaque bloc fonctionnel (alimentation, contrôleur,
   capteurs, notes de calcul...) devient une sous-feuille de `SCHEMA_PRINCIPAL`.
5. Après chaque ajout de feuille : ajouter sa ligne dans le SOMMAIRE de la page de garde et garder
   `HISTORIQUE` en dernière page (clic droit sur la feuille HISTORIQUE > Modifier le numéro de page).
6. Mettre à jour le synoptique `ARCHITECTURE` (blocs, signaux, numéros de page, spécifications cibles).
7. Dessiner le contour sur `Edge.Cuts` (350 x 250 mm max.) et lancer le jobset avant toute commande.

## Ordre de lecture du schéma

| Page      | Feuille           | Fichier                                      | Contenu                                                         |
|-----------|-------------------|----------------------------------------------|-----------------------------------------------------------------|
| 1         | Page de garde     | `<projet>.kicad_sch` (racine)                 | Titre, révision, description, caractéristiques, sommaire, livrables, navigation, cartouche |
| 2         | ARCHITECTURE      | `BLOCK_DIAGRAM.kicad_sch`                    | Synoptique fonctionnel, rails, affectation des GPIO, spécifications cibles |
| 3         | SCHEMA_PRINCIPAL  | `SCHEMA_PRINCIPAL.kicad_sch`                 | Schéma principal ; notes, BOM stock InspireTech, rails, net classes, fabrication |
| 4 à n-1   | (à créer)         | sous-feuilles de `SCHEMA_PRINCIPAL`          | Feuilles de conception                                          |
| n         | HISTORIQUE        | `HISTORIQUE.kicad_sch`                       | Historique des révisions, règles de révision                    |

La racine sert de page de garde : KiCad imprime une feuille avant ses sous-feuilles, la page de garde
sort donc toujours en premier dans le PDF. Les titres de feuille utilisent `[${#}] ${TITLE}`.

## Variables de texte

| Variable       | Rôle                                                   | Valeur par défaut      |
|----------------|--------------------------------------------------------|------------------------|
| `PROJECT_NAME` | Nom du projet (page de garde, cartouches)              | Nom du projet          |
| `BOARD_NAME`   | Nom de la carte                                        | NOM_DE_LA_CARTE        |
| `CLIENT`       | Client (bandeau et cartouche de la page de garde)      | Nom du client          |
| `COMPANY`      | Société                                                | InspireTech            |
| `DESIGNER`     | Concepteur                                             | Nom du concepteur      |
| `REVIEWER`     | Vérificateur                                           | Nom du verificateur    |
| `REVISION`     | Révision courante (A, B, C...) ; sert aussi aux chemins du jobset | A           |
| `RELEASE_DATE` | Date de la révision                                    | AAAA-MM-JJ             |
| `VARIANT`      | Variante (Prototype, Série...)                         | Prototype              |
| `DOC_TYPE`     | Type de document du cartouche PCB (le jobset le force à Fabrication / Assembly) | Fabrication |

Éviter les espaces dans `REVISION` : la valeur entre dans les noms de dossiers et de fichiers.

## Livrables : jobset `<projet>.kicad_jobset`

KiCad : Fichier > Jobsets > `<projet>.kicad_jobset` > Générer toutes les destinations.
Ligne de commande : `kicad-cli jobset run --file <projet>.kicad_jobset <projet>.kicad_pro`

| Sortie | Destination                                             | Contenu                                                        |
|--------|---------------------------------------------------------|----------------------------------------------------------------|
| 01     | `Documentation/Rev_${REVISION}`                         | ERC, DRC + parité schéma/PCB, schéma PDF, netliste, dossiers PDF fabrication et assemblage |
| 02     | `Manufacturing/Fabrication` (+ `Gerbers/`)              | Gerber X2 + job file, perçage Excellon + plan, dossier PDF fabrication |
| 03     | `Manufacturing/Fabrication/<projet>_Rev<X>_Gerbers.zip` | Archive à envoyer au fabricant                                 |
| 04     | `Manufacturing/Assembly`                                | BOM CSV (stock InspireTech), placement CSV, dossier PDF assemblage |
| 05     | `STEP_BLENDER`                                          | Modèle STEP carte + composants                                 |
| 06     | `Images`                                                | Rendus 3D dessus / dessous / perspective (PNG 2400 x 1600, fond transparent) |
| 07     | `Release/<projet>_Rev<X>_<date>.zip`                    | Archive complète datée                                         |

Chaque révision crée son propre dossier `Documentation/Rev_<X>` : les révisions précédentes restent intactes.

### Dossiers PDF Board2Pdf (jobs 05 et 06)

- Prérequis : plugin **Board2Pdf** installé via le Gestionnaire de plugins (version 1.9.x).
- Les jobs appellent `C:/PROGRA~1/KiCad/10.0/bin/python.exe` (KiCad installé dans
  `C:\Program Files\KiCad\10.0`). Adapter la commande des jobs 05 et 06 si KiCad est installé ailleurs.
- Script : `Templates/Board2Pdf/run_board2pdf.py`. Pages : `fabrication.ini` (fabrication dessus/dessous,
  plan de perçage, points de test dessus/dessous, cuivre L1/L2) et `assemblage.ini` (assemblage dessus/dessous).
  Désactiver dans le `.ini` les pages inutiles (par ex. une face sans composant).
- Journal de la dernière génération : `Templates/Board2Pdf/derniere_generation_<type>.log`.
- `board2pdf.config.ini` (racine) sert à l'usage interactif du plugin depuis l'éditeur de PCB.

## Règles de révision

1. Chaque modification du schéma ou du PCB ajoute une ligne dans `HISTORIQUE` : lettre suivante, date,
   auteur, description, pages touchées. La ligne verte marque la révision courante.
2. Mettre à jour `REVISION` et `RELEASE_DATE` : cartouches et page de garde suivent.
3. Relancer le jobset : nouveau dossier `Documentation/Rev_<X>` et nouvelle archive dans `Release/`.
4. BOM : toute nouvelle référence est d'abord cherchée dans le stock InspireTech (Notion) ;
   sinon `Référence_InspireTech` = NC.

Champs de symbole utilisés par la BOM du jobset : `Référence_InspireTech`, `Manufacturer_Part_Number`, `Prix_TTC`.

## Capacités de fabrication InspireTech

| Paramètre               | Valeur                                    |
|-------------------------|-------------------------------------------|
| Couches                 | 1 ou 2 (double face)                      |
| Matériau / épaisseur    | FR4 / 1,6 mm                              |
| Cuivre                  | 35/35 µm (défaut) ou 18/18 µm             |
| Finition                | Étain chimique (Immersion Tin)            |
| Vernis épargne          | Vert brillant                             |
| Sérigraphie             | Blanche (annoncée « bientôt »)            |
| Piste min.              | 0,20 mm                                   |
| Isolement min.          | 0,20 mm                                   |
| Perçage min.            | 0,20 mm                                   |
| Couronne min.           | 0,20 mm (via min. 0,60 / 0,20 mm)         |
| Trou à trou min.        | 0,50 mm                                   |
| Dimension max.          | 350 x 250 mm                              |
| Fichiers acceptés       | Gerber, KiCad, Altium                     |

Valeurs **non publiées** par InspireTech, réglées de façon prudente (à confirmer avec l'atelier avant de
les assouplir) : trou-cuivre 0,25 mm, cuivre-bord 0,30 mm, texte de sérigraphie 0,8 mm / trait 0,15 mm,
expansion du vernis 0,05 mm.

## Préréglages de la carte

- Empilage : 2 couches, FR4 1,51 mm, cuivre 35 µm, vernis vert, sérigraphie blanche, Immersion Tin, 1,60 mm au total.
- Contraintes : piste 0,20, isolement 0,20, perçage 0,20, couronne 0,20, via 0,60, trou à trou 0,50,
  trou-cuivre 0,25, cuivre-bord 0,30 mm. Règles DRC personnalisées : `InspireTech_Template.kicad_dru`.
- Largeurs prédéfinies 0,20 à 1,50 mm ; vias 0,60/0,20, 0,70/0,30, 0,80/0,40, 1,00/0,50 mm.
- Net classes attribuées automatiquement par nom :

  | Net class | Piste   | Isolement | Via Ø / perçage | Motif       |
  |-----------|---------|-----------|-----------------|-------------|
  | Default   | 0,25 mm | 0,20 mm   | 0,70 / 0,30 mm  | tous les autres |
  | Power     | 0,50 mm | 0,25 mm   | 0,80 / 0,40 mm  | `+*`        |
  | GND       | 0,40 mm | 0,20 mm   | 0,80 / 0,40 mm  | `*GND*`     |

- Plan de fabrication sur les couches User de la carte (empilage et notes InspireTech).
  Cartouches : `Templates/KDT_Template.kicad_wks` (schéma) et `Templates/KDT_Template_Fab.kicad_wks` (PCB).

## Bibliothèques du projet

`sym-lib-table` et `fp-lib-table` sont fournies vides. Y déclarer les bibliothèques propres au projet avec
des chemins relatifs :

- symboles : `${KIPRJMOD}/lib/lib_sym/<nom>.kicad_sym`
- empreintes : `${KIPRJMOD}/lib/lib_fp/<nom>.pretty`
- modèles 3D : `${KIPRJMOD}/lib/3d_models/<fichier>.step`

## Arborescence

```
<projet>.kicad_pro / .kicad_sch / .kicad_pcb / .kicad_dru / .kicad_jobset
BLOCK_DIAGRAM.kicad_sch          page 2 - ARCHITECTURE (synoptique)
SCHEMA_PRINCIPAL.kicad_sch       page 3 - schéma principal + tableaux
HISTORIQUE.kicad_sch             dernière page - historique des révisions
Computations/                    notes de calcul, simulations
Documentation/Rev_<X>/           dossier de documentation par révision (jobset, sortie 01)
DXF_SVG/                         contours mécaniques, logos
Images/                          photos, rendus 3D (jobset, sortie 06)
lib/lib_sym, lib_fp, 3d_models   bibliothèques du projet
Manufacturing/Fabrication/       Gerber, perçage, archive fabricant (sorties 02 et 03)
Manufacturing/Assembly/          BOM, placement, dossier d'assemblage (sortie 04), ibom/
Mecanique/                       boîtier, gabarits, marquage
Release/                         archives complètes datées (sortie 07)
STEP_BLENDER/                    modèle STEP (sortie 05)
Templates/                       cartouches + Board2Pdf (script et configurations)
```
