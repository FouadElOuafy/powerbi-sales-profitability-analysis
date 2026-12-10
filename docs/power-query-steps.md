# 🧹 Étapes Power Query (nettoyage & typage)

> Toutes les transformations ont été faites dans l'**éditeur Power Query** (`Accueil → Transformer les données`), jamais en modifiant les fichiers sources.
> Chaque action est enregistrée dans le panneau **Étapes appliquées** : le nettoyage est donc **traçable, reproductible et réversible**.

**Règle appliquée :** les deux sources ayant des défauts connus (audit préalable), on clique sur **Transformer les données** et non sur **Charger**. *Charger* importerait les défauts tels quels ; *Transformer* permet de les corriger une seule fois, à la source, avant qu'ils n'atteignent le modèle.

---

## 1. Requête `financials` (Excel → feuille `financials`)

| # | Étape appliquée | Action | Pourquoi |
|---|---|---|---|
| 1 | Source / Navigation | Fichier `Financial_Sample.xlsx`, feuille **`financials`** (pas `Sheet1`) | `Sheet1` est une feuille par défaut, sans les données. |
| 2 | Changed Type | Typage automatique | Base de départ. |
| 3 | Renamed Columns | `" Sales"` → `"Sales"` | Un espace invisible dans l'en-tête casse les formules DAX (`[Sales]`). On corrige l'en-tête **en premier**, car tout le reste du modèle s'appuie dessus. |
| 4 | Replaced Value | `Discount Band` : `null` → `"None"` | Les 53 nulls = transactions **sans remise**, pas des erreurs. On crée une vraie catégorie plutôt que de supprimer 53 ventes légitimes. |
| 5 | Removed Columns | Suppression de `Month Number`, `Month Name`, `Year` | Redondantes avec `Date` (vérifié : 100 % identiques). Power BI génère la hiérarchie de dates automatiquement. |

**Résultat : 700 lignes × 13 colonnes.**

<details>
<summary>Équivalent M (simplifié)</summary>

```m
let
    Source = Excel.Workbook(File.Contents("...\Financial_Sample.xlsx"), null, true),
    financials_Table = Source{[Item = "financials", Kind = "Table"]}[Data],
    #"Changed Type" = Table.TransformColumnTypes(financials_Table, { /* types auto */ }),
    #"Renamed Columns" = Table.RenameColumns(#"Changed Type", {{" Sales", "Sales"}}),
    #"Replaced Value" = Table.ReplaceValue(#"Renamed Columns", "", "None", Replacer.ReplaceValue, {"Discount Band"}),
    #"Removed Columns" = Table.RemoveColumns(#"Replaced Value", {"Month Number", "Month Name", "Year"})
in
    #"Removed Columns"
```
</details>

---

## 2. Requête `Sample - Superstore` (CSV)

Import : origine `1252: Western European (Windows)`, délimiteur **virgule**.

| # | Étape appliquée | Action | Pourquoi |
|---|---|---|---|
| 1 | Promoted Headers | 1ʳᵉ ligne en en-têtes | — |
| 2 | Changed Type | Typage automatique | Base de départ (les dates restent en texte). |
| 3 | Changed Type **with Locale** | `Order Date` → **Date**, locale **English (United States)** | Le texte est en `MM/DD/YYYY`. Sans locale, la machine (locale française) lit `JJ/MM/AAAA` → erreurs **et** dates silencieusement fausses. |
| 4 | Changed Type **with Locale** (1) | `Ship Date` → **Date**, locale en-US | Idem. |
| 5 | Changed Type (1) | `Postal Code` → **Texte** | Un code postal est un **identifiant**, pas un nombre. Un nombre ne peut pas porter de zéro initial. |
| 6 | Added Custom | Colonne `Postal Code Fixed` = `Text.PadStart([Postal Code], 5, "0")` | Restaure le zéro perdu à l'import (`7109` → `07109`). Les codes déjà à 5 chiffres ne changent pas. |
| 7 | Removed Columns | Suppression de l'ancien `Postal Code` | Évite d'utiliser par erreur la colonne fausse (ex. dans une carte). |
| 8 | Renamed Columns | `Postal Code Fixed` → `Postal Code` | Le reste du modèle référence un seul nom, le bon. |
| 9 | Changed Type **with Locale** (2) | `Sales` → **Nombre**, locale en-US | Le point décimal (`261.96`) n'est pas reconnu par la locale FR → colonne lue en texte, puis **« Error »** sur toutes les lignes. |
| 10 | Changed Type **with Locale** (3) | `Profit` → **Nombre**, locale en-US | Même cause. |
| 11 | Changed Type **with Locale** (4) | `Discount` → **Nombre décimal**, locale en-US | Même cause. |

Un pas parasite `Filtered Rows` (`each true`, qui ne filtre rien) a été **supprimé** pour garder un historique propre.

**Résultat : 9 994 lignes × 21 colonnes** (aucune ligne perdue).

<details>
<summary>Équivalent M (simplifié)</summary>

```m
#"Changed Type with Locale"  = Table.TransformColumnTypes(#"Changed Type", {{"Order Date", type date}}, "en-US"),
#"Changed Type with Locale1" = Table.TransformColumnTypes(#"Changed Type with Locale", {{"Ship Date", type date}}, "en-US"),
#"Changed Type1"             = Table.TransformColumnTypes(#"Changed Type with Locale1", {{"Postal Code", type text}}),
#"Added Custom"              = Table.AddColumn(#"Changed Type1", "Postal Code Fixed", each Text.PadStart([Postal Code], 5, "0")),
#"Removed Columns"           = Table.RemoveColumns(#"Added Custom", {"Postal Code"}),
#"Renamed Columns"           = Table.RenameColumns(#"Removed Columns", {{"Postal Code Fixed", "Postal Code"}}),
#"Changed Type with Locale2" = Table.TransformColumnTypes(#"Renamed Columns", {{"Sales", type number}}, "en-US"),
#"Changed Type with Locale3" = Table.TransformColumnTypes(#"Changed Type with Locale2", {{"Profit", type number}}, "en-US"),
#"Changed Type with Locale4" = Table.TransformColumnTypes(#"Changed Type with Locale3", {{"Discount", type number}}, "en-US")
```
</details>

---

## 3. Parsing vs affichage : deux locales, deux rôles

C'est le point le plus subtil du projet.

| Locale | Rôle | Réglage |
|---|---|---|
| **Locale d'analyse** (*parsing*) | Dit à Power Query **comment lire** le texte source | `Using Locale… → English (United States)` |
| **Locale d'affichage** | Dit à Power BI **comment montrer** la valeur ensuite | Réglage régional de Windows (ici : français) |

Conséquence : après une conversion correcte, `4/15/2017` s'affiche `15/04/2017` et `261.96` s'affiche `261,96`. **La valeur sous-jacente est identique** ; seule la présentation change.

> ⚠️ Le piège le plus dangereux : en lisant `MM/DD/YYYY` avec la locale `JJ/MM/AAAA`, **4 042 dates de commande sur 9 994** se convertissent *sans erreur* mais avec jour et mois inversés (ex. `11/8/2016` devient le 11 août au lieu du 8 novembre ; seules les dates où jour = mois échappent au problème). Les « Error » visibles ne sont que la partie émergée : le vrai risque est la donnée **fausse mais d'apparence valide**. (Chiffre issu de `scripts/data_quality_audit.py`.)

| ❌ Avant (locale non précisée) | ✅ Après (`en-US`) |
|---|---|
| ![Dates en erreur](../images/03-superstore/03-dates-errors-locale-mismatch.png) | ![Dates corrigées](../images/03-superstore/04-dates-fixed-locale-en-US.png) |
