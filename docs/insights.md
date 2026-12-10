# 🔍 Insights métier

> Tous les chiffres ci-dessous sont **recalculés indépendamment** avec `scripts/data_quality_audit.py` (pandas) et concordent avec les visuels Power BI.

## Superstore — vue d'ensemble

| Indicateur | Valeur |
|---|---:|
| Ventes totales | **2 297 200,86** |
| Profit total | **286 397,02** |
| Marge globale | **12,47 %** |
| Commandes (Order ID uniques) | 5 009 |
| Clients / Produits | 793 / 1 862 |
| Période | 03/01/2014 → 30/12/2017 |

## 1. Technology : le meilleur couple volume / rentabilité

| Catégorie | Ventes | Profit | Marge |
|---|---:|---:|---:|
| **Technology** | 836 154,03 | 145 454,95 | **17,40 %** |
| Furniture | 741 999,80 | 18 451,27 | **2,49 %** |
| Office Supplies | 719 047,03 | 122 490,80 | 17,04 % |

![Ventes par catégorie](../images/03-superstore/10-sum-of-sales-by-category.png)

## 2. Furniture : un volume correct, une rentabilité quasi nulle

Furniture est 2ᵉ en ventes mais sa marge n'est que de **2,49 %**. Le détail par sous-catégorie explique pourquoi :

| Sous-catégorie | Profit | Lecture |
|---|---:|---|
| Chairs | +26 590,17 | Rentable |
| Furnishings | +13 059,14 | Rentable |
| **Bookcases** | **−3 472,56** | Perd de l'argent |
| **Tables** | **−17 725,48** | Perd de l'argent (le pire du catalogue) |

Seules **3 sous-catégories sur 17** sont déficitaires — *Tables*, *Bookcases* (Furniture) et *Supplies* (−1 189,10, Office Supplies) — pour un déficit cumulé de **−22 387,14**. Les plus rentables : **Copiers** (+55 617,82), **Phones** (+44 515,73), **Accessories** (+41 936,64).

![Profit par sous-catégorie avec mise en forme conditionnelle](../images/05-formatting/04-conditional-formatting-result.png)

> 💡 La **mise en forme conditionnelle** (rouge si profit < 0) a fait apparaître *Supplies* et *Bookcases*, quasi invisibles sur un graphique à barres classique : la couleur est ici un outil d'analyse, pas de la décoration.

## 3. Compter n'est pas additionner

| `Count of Sales` (nombre de lignes) | `Sum of Sales` (chiffre d'affaires) |
|---|---|
| Office Supplies paraît **1ʳᵉ** : beaucoup de petites lignes (stylos, papier…) | Office Supplies est en réalité **3ᵉ** ; **Technology** est 1ʳᵉ |

![Count au lieu de Sum](../images/03-superstore/07-count-instead-of-sum-text-type.png)

Un même graphique, deux agrégations, **deux histoires opposées**. C'est aussi la conséquence directe du grain des données (1 commande = plusieurs lignes produit : 5 009 commandes pour 9 994 lignes).

## 4. Géographie : l'Ouest et l'Est portent le chiffre d'affaires

| Région | Ventes |
|---|---:|
| West | 725 457,82 |
| East | 678 781,24 |
| Central | 501 239,89 |
| South | 391 721,91 |

- **West + East = 61,13 %** des ventes.
- **South** est la région la plus faible **dans les trois catégories** (Furniture 117 298,68 ; Office Supplies 125 651,31 ; Technology 148 771,91) : son retard est général, pas dû à une catégorie particulière — ce que seule la **matrice** montre clairement.
- Plus grosse cellule de la matrice : **East × Technology = 264 973,98**, devant West × Furniture (252 612,74) et West × Technology (251 991,83).

![Matrice Région × Catégorie](../images/05-formatting/06-matrix-region-by-category.png)

## Financial Sample — marge par pays

| Pays | Ventes | Profit | Marge |
|---|---:|---:|---:|
| United States of America | 25 029 830,16 | 2 995 540,67 | **11,97 %** (la plus faible) |
| Canada | 24 887 654,89 | 3 529 228,88 | 14,18 % |
| France | 24 354 172,28 | 3 781 020,78 | 15,53 % |
| Germany | 23 505 340,82 | 3 680 388,82 | **15,66 %** (la plus élevée) |
| Mexico | 20 949 352,11 | 2 907 523,11 | 13,88 % |

Les **États-Unis sont 1ᵉʳ en ventes mais dernier en marge** ; l'Allemagne et la France vendent moins mais gardent mieux leur profit : *vendre plus ≠ gagner plus*.

![Marge par pays](../images/02-financial-sample/08-profit-margin-by-country.png)

## Pistes à explorer (non réalisées)

- Relier **remises** (`Discount`) et **profit** par sous-catégorie pour comprendre *pourquoi* Tables / Bookcases perdent de l'argent (hypothèse à tester, non démontrée ici).
- Analyse temporelle (évolution mensuelle, cumul annuel) avec une table de dates et la *time intelligence* DAX.
- Segmentation clients (`Segment`, `Customer ID`).
