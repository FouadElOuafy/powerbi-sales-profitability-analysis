<div align="center">

<img src="images/banner.png" alt="Sales & Profitability Analytics Dashboard — Power BI" width="100%">

# 📊 Sales & Profitability Analytics — Power BI

**De la donnée brute aux décisions : audit qualité, nettoyage Power Query, mesures DAX et dashboard interactif sur deux jeux de données.**

![Power BI](https://img.shields.io/badge/Power%20BI-Desktop-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)
![Power Query](https://img.shields.io/badge/Power%20Query-M-7B3FE4?style=for-the-badge)
![DAX](https://img.shields.io/badge/DAX-Mesures-0078D4?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-pandas-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Licence](https://img.shields.io/badge/Licence-MIT-2EA44F?style=for-the-badge)

🇫🇷 **Français** · [🇬🇧 English](README.en.md)

[Aperçu](#-aperçu-du-dashboard) · [Compétences](#-ce-que-ce-projet-démontre) · [Démarche](#-démarche) · [Nettoyage](#-audit-qualité--nettoyage) · [DAX](#-mesures-dax) · [Insights](#-insights-métier) · [Problèmes résolus](#-problèmes-rencontrés-et-résolus) · [Reproduire](#-reproduire-le-projet)

</div>

---

## 🎯 Contexte et objectifs

Projet « data analyst » de bout en bout réalisé avec **Power BI Desktop** sur deux sources hétérogènes : un classeur Excel (*Financial Sample*) et un fichier CSV transactionnel de près de **10 000 lignes** (*Superstore*). Aucun jeu de données n'était exploitable tel quel : le projet part donc d'un **audit qualité** avant toute visualisation.

| # | Objectif | Livrable |
|---|---|---|
| 1 | Auditer la qualité des sources | Script Python reproductible + rapport d'anomalies |
| 2 | Nettoyer et typer les données à la source | Requêtes Power Query documentées pas à pas |
| 3 | Calculer des indicateurs métier | 3 mesures DAX (`DIVIDE`, `CALCULATE`) |
| 4 | Concevoir un rapport interactif | Dashboard de 3 pages (slicers, KPI, matrice, mise en forme conditionnelle) |
| 5 | Extraire des enseignements actionnables | Analyse de rentabilité par catégorie, sous-catégorie, région et pays |

> 🎓 Réalisé dans le cadre de ma préparation à un **stage de fin d'études (PFE)** en Data / Business Intelligence.

---

## 👀 Aperçu du dashboard

<table>
  <tr>
    <td align="center" width="33%"><a href="images/dashboard/page-1-sales-and-margin-by-country.png"><img src="images/dashboard/page-1-sales-and-margin-by-country.png" alt="Page 1"></a><br><b>Page 1</b><br>Financial Sample : ventes et marge par pays</td>
    <td align="center" width="33%"><a href="images/dashboard/page-2-sales-analysis-matrix.png"><img src="images/dashboard/page-2-sales-analysis-matrix.png" alt="Page 2"></a><br><b>Page 2</b><br>Superstore : catégories, régions, slicer, matrice</td>
    <td align="center" width="33%"><a href="images/dashboard/page-3-profitability-kpi.png"><img src="images/dashboard/page-3-profitability-kpi.png" alt="Page 3"></a><br><b>Page 3</b><br>Cartes KPI et profit par sous-catégorie</td>
  </tr>
</table>

<sub>👆 Cliquez sur une image pour l'agrandir. Le rapport complet est dans [`report/`](report).</sub>

### Fonctionnalités du rapport

- 🎛️ **Slicer** de région (mode tuiles, sélection multiple) qui filtre tous les visuels de la page
- 🔢 **Cartes KPI** : ventes totales (2,30 M) et profit total (286,40 K)
- 🧮 **Matrice** région × catégorie avec totaux et barres de données
- 🔴 **Mise en forme conditionnelle** : rouge si profit < 0, couleur d'accent sinon
- 🎨 **Thème** cohérent appliqué à l'ensemble du rapport

---

## ✨ Ce que ce projet démontre

| Compétence | Preuve dans le projet |
|---|---|
| **Qualité des données** | Audit Python (`pandas`) : en-tête piégé, 53 nulls, 449 codes postaux amputés, dates ambiguës → [`scripts/`](scripts/data_quality_audit.py) |
| **ETL avec Power Query** | 5 + 11 étapes documentées : types, locales, remplacement de nulls, `Text.PadStart`, colonnes redondantes → [`docs/power-query-steps.md`](docs/power-query-steps.md) |
| **DAX** | `DIVIDE`, `SUM`, `CALCULATE`, contexte de filtre, règles de nommage → [`docs/dax-measures.md`](docs/dax-measures.md) |
| **Visualisation** | Barres, colonnes, matrice, cartes KPI, slicers, thème, mise en forme conditionnelle |
| **Analyse métier** | Rentabilité vs volume, sous-catégories déficitaires, poids des régions → [`docs/insights.md`](docs/insights.md) |
| **Débogage méthodique** | 12 problèmes diagnostiqués (locale, types, agrégations, conflits) → [`docs/lessons-learned.md`](docs/lessons-learned.md) |
| **Rigueur** | Chaque chiffre du dashboard recalculé hors Power BI et comparé |
| **Documentation** | Dépôt structuré, README bilingue, captures commentées |

---

## 🧭 Démarche

```mermaid
flowchart LR
    A[("Financial Sample<br/>.xlsx · 700 lignes")] --> C
    B[("Superstore<br/>.csv · 9 994 lignes")] --> C
    C["🔎 Audit qualité<br/>Python · pandas"] --> D["🧹 Power Query<br/>types · locales · nulls"]
    D --> E["🗃️ Modèle<br/>2 tables"]
    E --> F["🧮 Mesures DAX<br/>DIVIDE · CALCULATE"]
    F --> G["📊 Dashboard<br/>3 pages interactives"]
    G --> H["💡 Insights métier"]
```

---

## 🗂️ Jeux de données

| | Financial Sample | Superstore |
|---|---|---|
| **Source** | Exemple Microsoft pour Power BI | [Kaggle — Superstore Dataset](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final) |
| **Format** | Excel (`.xlsx`) | CSV (Windows-1252) |
| **Taille** | 700 lignes × 16 colonnes | 9 994 lignes × 21 colonnes |
| **Grain** | Agrégats mensuels pays × segment × produit | Une ligne par article de commande |
| **Période** | 09/2013 → 12/2014 | 03/01/2014 → 30/12/2017 |
| **Contenu** | 5 pays · 5 segments · 6 produits | 5 009 commandes · 793 clients · 1 862 produits |

Dictionnaire complet : [`data/README.md`](data/README.md).

<table>
  <tr>
    <td align="center" width="50%"><img src="images/01-setup/01-kaggle-superstore-dataset.png" alt="Dataset Superstore sur Kaggle"><br><sub>Source Superstore (Kaggle)</sub></td>
    <td align="center" width="50%"><img src="images/03-superstore/01-csv-import-preview.png" alt="Aperçu d'import du CSV"><br><sub>Aperçu d'import du CSV dans Power BI</sub></td>
  </tr>
</table>

---

## 🧹 Audit qualité & nettoyage

> **Principe :** on choisit **Transformer les données** et non **Charger**. *Charger* importe les défauts tels quels ; *Transformer* permet de les corriger une fois, à la source, avant le modèle.

| Jeu | Anomalie détectée | Impact | Correction Power Query |
|---|---|---|---|
| Financial | En-tête `" Sales"` avec **espace initial** | Casse les formules DAX `[Sales]` | Renommage en `Sales` |
| Financial | **53 nulls** dans `Discount Band` | Trous dans les visuels | Remplacés par `"None"` (= sans remise) — **aucune ligne supprimée** |
| Financial | `Month Number`, `Month Name`, `Year` redondantes (100 % identiques à `Date`) | Modèle alourdi | Colonnes supprimées |
| Superstore | Dates en **texte** `MM/DD/YYYY` | Aucun calcul temporel ; mauvaise lecture en locale FR | Conversion avec locale **en-US** |
| Superstore | `Postal Code` entier → **449 lignes** sans zéro initial (CT, ME, MA, NH, NJ, RI, VT) | Cartes et jointures faussées | Type texte + `Text.PadStart([Postal Code], 5, "0")` |
| Superstore | `Sales`, `Profit`, `Discount` lues en **texte** (point décimal vs locale FR) | Pas de *Somme* possible, colonne en « Error » | Conversion nombre avec locale en-US |
| Superstore | `Order ID` répété (**5 009 commandes** / 9 994 lignes) | Compter des lignes ≠ compter des commandes | Documenté ; usage de `Sum` plutôt que `Count` |

### Avant / après

<table>
  <tr>
    <th width="50%">❌ Dates lues avec la mauvaise locale</th>
    <th width="50%">✅ Locale en-US : plus aucune erreur</th>
  </tr>
  <tr>
    <td><img src="images/03-superstore/03-dates-errors-locale-mismatch.png" alt="Dates en erreur"></td>
    <td><img src="images/03-superstore/04-dates-fixed-locale-en-US.png" alt="Dates corrigées"></td>
  </tr>
  <tr>
    <th>❌ Codes postaux sans zéro initial (7109, 8701, 7601…)</th>
    <th>✅ Type texte + <code>Text.PadStart</code></th>
  </tr>
  <tr>
    <td><img src="images/03-superstore/05-postal-code-leading-zeros-lost.png" alt="Codes postaux tronqués"></td>
    <td><img src="images/03-superstore/06-postal-code-text-padstart.png" alt="Codes postaux corrigés"></td>
  </tr>
  <tr>
    <th>❌ <code>Sales</code> convertie → « Error »</th>
    <th>✅ Locale en-US : valeurs numériques</th>
  </tr>
  <tr>
    <td><img src="images/03-superstore/08-sales-error-number-conversion.png" alt="Sales en erreur"></td>
    <td><img src="images/03-superstore/09-sales-fixed-locale-en-US.png" alt="Sales corrigée"></td>
  </tr>
</table>

> ⚠️ **Le bug le plus dangereux n'est pas celui qui affiche « Error »** : avec la locale française, 4 042 dates de commande sur 9 994 se convertissent *sans erreur* mais avec jour et mois inversés. Détail et méthode dans [`docs/power-query-steps.md`](docs/power-query-steps.md).

<details>
<summary><b>📸 Voir le nettoyage de Financial Sample en images</b></summary>
<br>

| 1. Choix de la feuille | 2. Éditeur Power Query | 3. Colonne `Sales` |
|---|---|---|
| ![](images/02-financial-sample/01-navigator-select-sheet.png) | ![](images/02-financial-sample/02-power-query-editor.png) | ![](images/02-financial-sample/03-sales-column-header.png) |

| 4. Nulls → `"None"` | 5. Modèle propre chargé | |
|---|---|---|
| ![](images/02-financial-sample/04-discount-band-nulls-replaced.png) | ![](images/02-financial-sample/05-clean-model-loaded.png) | |

</details>

---

## 🧮 Mesures DAX

```dax
-- Marge (Financial Sample)
Profit Margin % =
DIVIDE( SUM(financials[Profit]), SUM(financials[Sales]) )

-- Marge (Superstore) — préfixée : les noms de mesures sont uniques dans tout le modèle
Superstore Profit Margin % =
DIVIDE( SUM('Sample - Superstore'[Profit]), SUM('Sample - Superstore'[Sales]) )

-- Modification du contexte de filtre
Technology Sales =
CALCULATE( SUM('Sample - Superstore'[Sales]), 'Sample - Superstore'[Category] = "Technology" )
```

- **`DIVIDE`** plutôt que `/` : renvoie *vide* au lieu d'une erreur si le dénominateur vaut 0.
- **Contexte de filtre** : une même mesure donne un résultat différent par pays, catégorie ou sélection de slicer.
- **`CALCULATE`** : force un filtre indépendamment du découpage du visuel.

Détails et captures : [`docs/dax-measures.md`](docs/dax-measures.md).

---

## 📊 Visualisations réalisées

| Visuel | Question métier | Capture |
|---|---|---|
| Barres — ventes par pays | Quels marchés pèsent le plus ? | [voir](images/02-financial-sample/06-sales-by-country-bar-chart.png) |
| Colonnes — marge par pays (`DIVIDE`) | Où garde-t-on le mieux son profit ? | [voir](images/02-financial-sample/08-profit-margin-by-country.png) |
| Colonnes — ventes par catégorie | Quelle catégorie vend le plus ? | [voir](images/03-superstore/10-sum-of-sales-by-category.png) |
| Colonnes — ventes par région | Quelles régions portent le CA ? | [voir](images/03-superstore/11-sales-by-region.png) |
| Colonnes — marge par catégorie | Quelle catégorie est rentable ? | [voir](images/04-dax/03-profit-margin-by-category.png) |
| Slicer région (liste, puis tuiles multi-sélection) | Zoomer sur une ou plusieurs régions | [voir](images/03-superstore/13-slicer-tiles-multi-select.png) |
| Profit par sous-catégorie + format conditionnel | Qui perd de l'argent ? | [voir](images/05-formatting/04-conditional-formatting-result.png) |
| Cartes KPI | Les 2 chiffres à retenir | [voir](images/05-formatting/05-kpi-cards.png) |
| Matrice région × catégorie | Où se situent les écarts précis ? | [voir](images/05-formatting/06-matrix-region-by-category.png) |

<table>
  <tr>
    <td align="center" width="50%"><img src="images/05-formatting/03-conditional-formatting-rules.png" alt="Règles de mise en forme conditionnelle"><br><sub>Règles : rouge si profit &lt; 0</sub></td>
    <td align="center" width="50%"><img src="images/05-formatting/04-conditional-formatting-result.png" alt="Résultat de la mise en forme conditionnelle"><br><sub>Résultat : les pertes ressortent immédiatement</sub></td>
  </tr>
</table>

<details>
<summary><b>📸 Autres captures : thème, slicer, import</b></summary>
<br>

| Galerie de thèmes | Thème violet appliqué | Slicer en liste (cases à cocher) |
|---|---|---|
| ![](images/05-formatting/01-theme-gallery.png) | ![](images/05-formatting/02-purple-theme-applied.png) | ![](images/03-superstore/12-slicer-checkbox-style.png) |

| Accueil Power BI Desktop | Superstore dans l'éditeur Power Query | |
|---|---|---|
| ![](images/01-setup/02-power-bi-desktop-home.png) | ![](images/03-superstore/02-power-query-superstore.png) | |

</details>

---

## 🔍 Insights métier

> Chiffres recalculés avec `pandas` et concordants avec Power BI. Analyse complète : [`docs/insights.md`](docs/insights.md).

**Superstore** — ventes **2 297 200,86** · profit **286 397,02** · marge globale **12,47 %**

| Catégorie | Ventes | Profit | Marge |
|---|---:|---:|---:|
| **Technology** | 836 154,03 | 145 454,95 | **17,40 %** |
| Furniture | 741 999,80 | 18 451,27 | **2,49 %** |
| Office Supplies | 719 047,03 | 122 490,80 | 17,04 % |

1. 🥇 **Technology** cumule le plus de ventes *et* une marge élevée (17,40 %).
2. ⚠️ **Furniture** vend 742 K mais ne dégage que **2,49 %** de marge : **Tables (−17 725,48)** et **Bookcases (−3 472,56)** détruisent la valeur créée par Chairs et Furnishings.
3. 🔴 Seules **3 sous-catégories sur 17** sont déficitaires (Tables, Bookcases, Supplies) — la couleur conditionnelle les a rendues visibles d'un coup d'œil.
4. 🧮 **Compter ≠ additionner** : le même graphique place Office Supplies 1ʳᵉ en nombre de lignes mais **3ᵉ en chiffre d'affaires**.
5. 🗺️ **West + East = 61,13 %** des ventes ; **South** est la plus faible **dans les trois catégories**.

**Financial Sample** — les **États-Unis** sont 1ᵉʳ en ventes (25,03 M) mais **dernier en marge (11,97 %)**, tandis que l'**Allemagne (15,66 %)** et la **France (15,53 %)** gardent mieux leur profit : *vendre plus ≠ gagner plus*.

---

## 🐞 Problèmes rencontrés et résolus

Les obstacles réels du projet, avec leur cause racine (journal complet de 12 cas : [`docs/lessons-learned.md`](docs/lessons-learned.md)).

| Symptôme | Cause | Solution |
|---|---|---|
| Dates en « Error » (et d'autres fausses *sans* erreur) | Texte `MM/DD/YYYY` lu avec la locale FR | `Using Locale → en-US` |
| Seul « Count » proposé dans le menu d'agrégation | Colonne numérique lue en texte | Conversion avec locale en-US |
| Colonne `Sales` entière en « Error » | `261.96` invalide en locale FR | `Decimal Number` + `en-US` (puis anticipé pour `Profit`, `Discount`) |
| Office Supplies « en tête » | Agrégation `Count` au lieu de `Sum` | Passage à `Sum of Sales` |
| Graphique illisible (légende de valeurs) | `Profit` placé en axe **et** en légende | Retrait du champ de la légende |
| *« The name … is already used for a measure »* | Noms de mesures uniques dans tout le modèle | Préfixe `Superstore …` |
| Une seule région affichée | Filtre croisé resté actif | Désélection de la sélection |

---

## 🚀 Prochaines étapes

- [ ] **Relations entre tables** et modèle en étoile (table de dates, dimensions)
- [ ] **`CALCULATE` avancé** : filtres multiples, `ALL`, `FILTER`
- [ ] **Time intelligence** : cumul annuel (YTD), variation mensuelle, moyenne glissante
- [ ] **Interactivité avancée** : signets, boutons, pages de drill-through
- [ ] **Publication** sur Power BI Service et partage
- [ ] Analyser **remises vs profit** pour expliquer les pertes sur Tables / Bookcases

---

## 📁 Structure du dépôt

```
powerbi-sales-profitability-analysis/
├── README.md                  ← version française (vous êtes ici)
├── README.en.md               ← English version
├── LICENSE
├── data/
│   ├── README.md              ← dictionnaires de données, sources
│   └── raw/                   ← fichiers sources (jamais modifiés)
├── report/
│   ├── README.md
│   └── Sales_Profitability_Dashboard.pbix
├── scripts/
│   ├── data_quality_audit.py  ← audit qualité + recalcul des chiffres clés
│   └── requirements.txt
├── docs/
│   ├── power-query-steps.md   ← nettoyage, étape par étape (+ code M)
│   ├── dax-measures.md        ← mesures DAX expliquées
│   ├── insights.md            ← analyses et chiffres vérifiés
│   └── lessons-learned.md     ← journal des problèmes résolus
└── images/                    ← captures classées par étape du projet
```

---

## 🔁 Reproduire le projet

```bash
git clone https://github.com/VOTRE_PSEUDO_GITHUB/powerbi-sales-profitability-analysis.git
cd powerbi-sales-profitability-analysis
```

1. **Audit des données (optionnel)**
   ```bash
   pip install -r scripts/requirements.txt
   python scripts/data_quality_audit.py
   ```
2. **Ouvrir le rapport** : `report/Sales_Profitability_Dashboard.pbix` avec [Power BI Desktop](https://powerbi.microsoft.com/desktop/) (Windows, gratuit).
3. **Actualiser les données** : `Accueil → Transformer les données → Paramètres de la source de données`, puis pointer vers `data/raw/`.

> 💡 Sur un poste en locale française, conservez les conversions `Using Locale → English (United States)` : elles sont indispensables pour lire correctement dates et décimales.

---

## 👤 Auteur

**VOTRE_NOM** — étudiant(e) à la recherche d'un **stage PFE en Data / Business Intelligence**

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Me%20contacter-0A66C2?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/VOTRE_LINKEDIN)
[![GitHub](https://img.shields.io/badge/GitHub-Mon%20profil-181717?style=flat-square&logo=github&logoColor=white)](https://github.com/VOTRE_PSEUDO_GITHUB)

## 📄 Licence et crédits

- Code et documentation : licence [MIT](LICENSE).
- Données : *Financial Sample* (Microsoft) et *Superstore Dataset* (Kaggle) — propriété de leurs auteurs, utilisées à des fins pédagogiques.
- Projet réalisé dans un cadre d'apprentissage, avec l'accompagnement d'un assistant IA (Claude, Anthropic) pour la pédagogie et la vérification des résultats.
