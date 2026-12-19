# Bibliothèques CHOTA Ingénieur 1 – carte LoRa STM8S003F3 + RFM96W

Importées des bibliothèques officielles KiCad 10 (`C:\Program Files\KiCad\10.0\share\kicad`), rangées par bloc de conception.
Les surnoms (CHOTA_ALIM, CHOTA_MCU…) doivent être **identiques dans tous les projets** : un bloc de conception
appelle ses empreintes par `surnom:empreinte`. Pour réutiliser les blocs d'un autre participant, copier tel quel
ce dossier `lib/` **et** les fichiers `sym-lib-table` et `fp-lib-table` à la racine du projet.

| Bloc | Symbole | Valeur | Réf. InspireTech | MPN | Prix TTC (DT) |
|------|---------|--------|------------------|-----|---------------|
| CHOTA_ALIM | USB_C_HC-TYPE-C-16P-01A | HC-TYPE-C-16P-01A | REF481 | HC-TYPE-C-16P-01A | 0.630 |
| CHOTA_ALIM | USB_C_Receptacle_PowerOnly_6P | USB4125-GF-A | NC | USB4125-GF-A | NC |
| CHOTA_ALIM | TVS_SMBJ5.0A | SMBJ5.0A | REF412 | SMBJ5.0A | 0.840 |
| CHOTA_ALIM | PTC_1206L050YR | PTC 0.5A | REF440 | 1206L050YR | 0.756 |
| CHOTA_ALIM | SS14 | SS14 | REF155 | SS14 | 0.378 |
| CHOTA_ALIM | AO3401A | AO3401A | REF461 | AO3401A | 1.008 |
| CHOTA_ALIM | AP2112K-3.3 (conseillé) | AP2112K-3.3 | REF182 | AP2112K-3.3TRG1 | 0.672 |
| CHOTA_ALIM | AMS1117-3.3 (avec AO3401A seulement) | AMS1117-3.3 | REF181 | AMS1117-3.3 | 0.294 |
| CHOTA_MCU | STM8S003F3P6 | STM8S003F3P6 | REF245 | STM8S003F3P6TR | 1.891 |
| CHOTA_MCU | SWIM_01x04 | SWIM | NC | NC | NC |
| CHOTA_RADIO | RFM96W-433S2 | RFM96W-433S2 | NC (kit) | RFM96W-433S2 | NC |
| CHOTA_RADIO | SMA_EdgeMount | SMA | NC | 132289 | NC |
| CHOTA_RADIO | UFL_IPEX1 (+ câble SMA-K/IPEX REF494) | BWU.FL-IPEX1 | REF298 | BWU.FL-IPEX1 | 0.252 |
| CHOTA_IHM | SW_Push_6x6_THT | TS-6645DD6x6x22-250 | REF508 | TS-6645DD6x6x22-250 | 0.588 |
| CHOTA_IHM | SW_Push_SKRK | SKRKAEE020 | REF291 | SKRKAEE020 | 0.924 |
| CHOTA_IHM | LED_Rouge_1206 | Rouge | REF169 | GTG3216SURC | 0.168 |
| CHOTA_IHM | UART_01x03 | UART | NC | NC | NC |
| CHOTA_IHM | I2C_XH_01x04 | I2C | REF455 | B4B-XH-A(LF)(SN) | 0.462 |
| CHOTA_IHM | TestPoint | TestPoint | NC | NC | NC |
| CHOTA_PASSIFS | C_100nF_0805 | 100nF | REF449 | FCC0805B104K500DT | 0.840 |
| CHOTA_PASSIFS | C_1uF_0805 | 1uF | REF336 | CL21B105KBFNNNE | 0.840 |
| CHOTA_PASSIFS | C_22uF_0805 | 22uF | REF363 | CL21A226MAQNNNE | 0.294 |
| CHOTA_PASSIFS | R_5k1_1206 | 5.1k | REF536 | RC1206JR-075K1L | 0.840 |
| CHOTA_PASSIFS | R_4k7_1206 | 4.7k | REF081 | FRC1206J472 TS | 0.840 |
| CHOTA_PASSIFS | R_1k2_1206 | 1.2k | REF089 | FRC1206J122 TS | 0.840 |
| CHOTA_PASSIFS | R_10k_0603 | 10k | REF085 | RC0603FR-0710KL | 0.840 |
| CHOTA_PASSIFS | R, C génériques 0805 | à choisir | NC | NC | NC |

Références et prix relevés sur la boutique InspireTech (inspiretech.tn, catégorie Composants électroniques) le 19/12/2026.
Hors boutique : RFM96W, SMA de bord, barrettes mâles 2,54 mm (SWIM, UART). Antennes en stock : BW868JWX105-10KJ et TX868-JZR-6 sont en 868 MHz, REF543 (BWGMRJWX50-10ZJ) à vérifier : il faut une antenne 433 MHz.

Modèles 3D : `3d_models/*.step`, appelés par `${KIPRJMOD}/lib/3d_models/…`. Pas de modèle KiCad pour le RFM96W
ni pour l'USB-C HRO.

Champs BOM de chaque symbole (jobset) : `Référence_InspireTech` (REFxxx du stock, NC hors stock), `Manufacturer_Part_Number`, `Prix_TTC` (DT, NC hors stock).
