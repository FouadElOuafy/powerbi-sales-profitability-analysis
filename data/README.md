# 📦 Données

Les fichiers bruts sont dans [`raw/`](raw). Ils ne sont **jamais modifiés** : tout le nettoyage est fait dans Power Query (voir [`docs/power-query-steps.md`](../docs/power-query-steps.md)).

| Fichier | Origine | Lignes × colonnes | Période |
|---|---|---|---|
| `Financial_Sample.xlsx` | Exemple fourni par Microsoft pour Power BI (*Financial Sample*) | 700 × 16 | 09/2013 → 12/2014 (agrégats mensuels) |
| `Sample_-_Superstore.csv` | Kaggle — *Superstore Dataset* ([vivek468/superstore-dataset-final](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final)) | 9 994 × 21 | 03/01/2014 → 30/12/2017 (lignes de commande) |

> Les données appartiennent à leurs auteurs d'origine et sont utilisées ici à des fins pédagogiques. La licence MIT du dépôt ne couvre que le code et la documentation.
> L'encodage du CSV est `Windows-1252` (lecture pandas : `encoding="latin1"`).

## Dictionnaire — `Financial_Sample.xlsx` (feuille `financials`)

| Colonne | Type | Description |
|---|---|---|
| `Segment` | Texte | Segment client (Channel Partners, Enterprise, Government, Midmarket, Small Business) |
| `Country` | Texte | Pays (Canada, France, Germany, Mexico, United States of America) |
| `Product` | Texte | Produit (Amarilla, Carretera, Montana, Paseo, VTT, Velo) |
| `Discount Band` | Texte | Tranche de remise : Low / Medium / High — **53 vides = aucune remise** |
| `Units Sold` | Nombre | Unités vendues |
| `Manufacturing Price` | Nombre | Coût de fabrication unitaire |
| `Sale Price` | Nombre | Prix de vente unitaire |
| `Gross Sales` | Nombre | Ventes brutes |
| `Discounts` | Nombre | Remises accordées |
| ` Sales` ⚠️ | Nombre | Ventes nettes — **l'en-tête contient un espace initial** (corrigé en `Sales`) |
| `COGS` | Nombre | Coût des marchandises vendues |
| `Profit` | Nombre | Profit |
| `Date` | Date | Date (granularité mensuelle) |
| `Month Number` / `Month Name` / `Year` | Nombre / Texte / Nombre | Redondantes avec `Date` — **supprimées** |

## Dictionnaire — `Sample_-_Superstore.csv`

| Colonne | Type source | Description |
|---|---|---|
| `Row ID` | Entier | Identifiant de ligne |
| `Order ID` | Texte | Identifiant de commande (**répété** : 1 commande = n lignes produit) |
| `Order Date`, `Ship Date` | Texte `MM/DD/YYYY` ⚠️ | Dates de commande et d'expédition → converties en **Date** |
| `Ship Mode` | Texte | Mode d'expédition |
| `Customer ID`, `Customer Name` | Texte | Client |
| `Segment` | Texte | Segment client (Consumer, Corporate, Home Office) |
| `Country`, `State`, `City` | Texte | Localisation |
| `Postal Code` ⚠️ | Entier | Code postal US → **texte sur 5 caractères** (zéros initiaux restaurés) |
| `Region` | Texte | Région (West, East, Central, South) |
| `Product ID`, `Product Name` | Texte | Produit |
| `Category`, `Sub-Category` | Texte | Catégorie (3) et sous-catégorie (17) |
| `Sales` ⚠️ | Décimal (lu en texte) | Chiffre d'affaires de la ligne |
| `Quantity` | Entier | Quantité |
| `Discount` ⚠️ | Décimal (lu en texte) | Taux de remise (0 à 0,8) |
| `Profit` ⚠️ | Décimal (lu en texte) | Profit de la ligne (peut être négatif) |

⚠️ = colonne corrigée dans Power Query.
