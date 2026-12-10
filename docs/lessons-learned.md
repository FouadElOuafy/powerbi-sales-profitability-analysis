# 🐞 Journal des problèmes rencontrés & leçons apprises

Un bon analyste ne se juge pas à l'absence de bugs, mais à sa capacité à **les diagnostiquer et les expliquer**. Voici chaque obstacle réel rencontré dans ce projet : symptôme, cause, résolution.

| # | Symptôme | Cause racine | Résolution | Leçon |
|---|---|---|---|---|
| 1 | Une carte (map) était proposée automatiquement pour `Country`, puis un message d'erreur s'affichait | Power BI devine le type de visuel d'après le nom du champ ; les cartes sont **désactivées** dans cet environnement (*Options → Sécurité*) | Bascule manuelle vers un graphique à barres | L'auto-détection est une suggestion, pas une garantie : toujours contrôler le type de visuel. |
| 2 | Dates affichées en **« Error »** après conversion | Texte en `MM/DD/YYYY` lu avec la locale française (`JJ/MM/AAAA`) | `Using Locale… → en-US` | Toujours préciser la locale d'analyse. |
| 3 | Dates *sans erreur* mais fausses (jour/mois inversés) | Même cause : 4 042 dates de commande sur 9 994 sont valides dans les deux formats | Même correction + vérification croisée avec pandas | Le pire bug est celui qui ne se voit pas. |
| 4 | Dans le menu d'agrégation de `Sales`, **seuls « Count » et « Count (Distinct) »** apparaissaient | `Sales` était lue en **texte** (séparateur décimal) | Conversion en nombre avec locale en-US | Pas de *Somme* dans le menu = colonne non numérique. |
| 5 | Toute la colonne `Sales` devint **« Error »** après un simple *Changer le type → Nombre* | `261.96` n'est pas un nombre valide en locale française (virgule attendue) | `Using Locale… → Decimal Number → en-US` ; même traitement pour `Profit` et `Discount` | Le bug était systémique : après l'avoir compris sur `Sales`, `Profit` et `Discount` ont été **anticipés** puis confirmés. |
| 6 | Graphique « Count of Sales by Category » : Office Supplies en tête | Agrégation **Count** (nombre de lignes) au lieu de **Sum** | Passage à *Sum of Sales* ; l'ordre s'inverse (Technology 1ʳᵉ) | Toujours lire le titre du visuel (*Sum of* / *Count of*). |
| 7 | Graphique de profit illisible : dizaines de barres minuscules et une légende de valeurs (`0.0628`, `-0.0895`…) | `Profit` placé **à la fois** en axe Y et en **Légende** | Retrait du champ de la Légende | Un champ ne doit jouer qu'un seul rôle ; vérifier les « puits » (axe, légende, valeurs). |
| 8 | Erreur *« The name 'Profit Margin %' is already used… »* | Les noms de mesures sont uniques **dans tout le modèle** | Renommage : `Superstore Profit Margin %` | Préfixer les mesures par leur source. |
| 9 | Deux champs `Sales` dans le volet Données | Deux tables ont une colonne du même nom | Vérifier la **table** au-dessus du champ avant de cocher | Mélanger des tables non reliées donne des totaux trompeurs. |
| 10 | Un pas `Filtered Rows` (`each true`) apparu dans les étapes | Artefact d'interface : un filtre qui garde **toutes** les lignes | Étape supprimée | Relire les *Étapes appliquées* : l'historique doit rester propre. |
| 11 | Page 2 : seule la région « East » restait affichée | Sélection/filtre croisé **resté actif** après un clic dans la matrice | Re-clic sur la sélection (ou gomme) pour la désactiver | Les visuels interagissent (*cross-highlighting*) : toujours vérifier l'état des sélections avant d'interpréter. |
| 12 | Clic sur *Appliquer les modifications* très lent | 9 994 lignes × 21 colonnes retraitées à chaque application | Attente sans manipulation, puis contrôle du résultat | Les gros volumes se paient en temps de rafraîchissement. |

## Captures associées

| Carte désactivée | Profit en légende | Sales → Error |
|---|---|---|
| ![](../images/02-financial-sample/10-map-visual-disabled-warning.png) | ![](../images/03-superstore/14-profit-used-as-legend-bug.png) | ![](../images/03-superstore/08-sales-error-number-conversion.png) |

| Sales corrigée (en-US) | Conflit de nom de mesure | Matrice et sélection croisée |
|---|---|---|
| ![](../images/03-superstore/09-sales-fixed-locale-en-US.png) | ![](../images/04-dax/01-measure-name-conflict-error.png) | ![](../images/05-formatting/07-matrix-cross-highlighting.png) |

## Méthode de diagnostic retenue

1. **Reproduire** le symptôme et lire le message exact (titre du visuel, icône du type de colonne, menu d'agrégation).
2. **Vérifier la source** indépendamment du logiciel (ici avec `pandas`) pour séparer « donnée mauvaise » et « mauvaise lecture de la donnée ».
3. **Corriger le plus en amont possible** (Power Query plutôt que dans chaque visuel).
4. **Généraliser** : un bug de locale sur une colonne = vérifier toutes les colonnes de même nature.
5. **Valider** : recalculer les totaux hors Power BI et les comparer aux visuels.
