<div align="center">

<img src="images/banner.png" alt="Sales & Profitability Analytics Dashboard — Power BI" width="100%">

# 📊 Sales & Profitability Analytics — Power BI

**From raw data to decisions: data-quality audit, Power Query cleaning, DAX measures and an interactive dashboard built on two datasets.**

![Power BI](https://img.shields.io/badge/Power%20BI-Desktop-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)
![Power Query](https://img.shields.io/badge/Power%20Query-M-7B3FE4?style=for-the-badge)
![DAX](https://img.shields.io/badge/DAX-Measures-0078D4?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-pandas-3776AB?style=for-the-badge&logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-2EA44F?style=for-the-badge)

[🇫🇷 Français](README.md) · 🇬🇧 **English**

[Preview](#-dashboard-preview) · [Skills](#-what-this-project-demonstrates) · [Approach](#-approach) · [Cleaning](#-data-quality-audit--cleaning) · [DAX](#-dax-measures) · [Insights](#-business-insights) · [Issues solved](#-issues-encountered-and-solved) · [Reproduce](#-reproduce-the-project)

</div>

> ℹ️ The detailed documentation in [`docs/`](docs) is written in French (code, DAX and M snippets are language-neutral).

---

## 🎯 Context and goals

An end-to-end "data analyst" project built with **Power BI Desktop** on two heterogeneous sources: an Excel workbook (*Financial Sample*) and a transactional CSV of nearly **10,000 rows** (*Superstore*). Neither dataset was usable as-is, so the project starts with a **data-quality audit** before any visualization.

| # | Goal | Deliverable |
|---|---|---|
| 1 | Audit source data quality | Reproducible Python script + anomaly report |
| 2 | Clean and type the data at the source | Step-by-step documented Power Query queries |
| 3 | Compute business metrics | 3 DAX measures (`DIVIDE`, `CALCULATE`) |
| 4 | Design an interactive report | 3-page dashboard (slicers, KPI cards, matrix, conditional formatting) |
| 5 | Extract actionable insights | Profitability by category, sub-category, region and country |

> 🎓 Built as part of my preparation for an **end-of-studies internship (PFE)** in Data / Business Intelligence.

---

## 👀 Dashboard preview

<table>
  <tr>
    <td align="center" width="33%"><a href="images/dashboard/page-1-sales-and-margin-by-country.png"><img src="images/dashboard/page-1-sales-and-margin-by-country.png" alt="Page 1"></a><br><b>Page 1</b><br>Financial Sample: sales and margin by country</td>
    <td align="center" width="33%"><a href="images/dashboard/page-2-sales-analysis-matrix.png"><img src="images/dashboard/page-2-sales-analysis-matrix.png" alt="Page 2"></a><br><b>Page 2</b><br>Superstore: categories, regions, slicer, matrix</td>
    <td align="center" width="33%"><a href="images/dashboard/page-3-profitability-kpi.png"><img src="images/dashboard/page-3-profitability-kpi.png" alt="Page 3"></a><br><b>Page 3</b><br>KPI cards and profit by sub-category</td>
  </tr>
</table>

<sub>👆 Click an image to enlarge it. The full report is in [`report/`](report).</sub>

### Report features

- 🎛️ **Region slicer** (tile style, multi-select) filtering every visual on the page
- 🔢 **KPI cards**: total sales (2.30M) and total profit (286.40K)
- 🧮 **Matrix** region × category with totals and data bars
- 🔴 **Conditional formatting**: red when profit < 0, accent color otherwise
- 🎨 Consistent **theme** across the whole report

---

## ✨ What this project demonstrates

| Skill | Evidence |
|---|---|
| **Data quality** | Python (`pandas`) audit: trap header, 53 nulls, 449 truncated postal codes, ambiguous dates → [`scripts/`](scripts/data_quality_audit.py) |
| **ETL with Power Query** | 5 + 11 documented steps: types, locales, null handling, `Text.PadStart`, redundant columns → [`docs/power-query-steps.md`](docs/power-query-steps.md) |
| **DAX** | `DIVIDE`, `SUM`, `CALCULATE`, filter context, naming rules → [`docs/dax-measures.md`](docs/dax-measures.md) |
| **Visualization** | Bars, columns, matrix, KPI cards, slicers, theme, conditional formatting |
| **Business analysis** | Profitability vs volume, loss-making sub-categories, regional weight → [`docs/insights.md`](docs/insights.md) |
| **Methodical debugging** | 12 diagnosed issues (locale, types, aggregations, conflicts) → [`docs/lessons-learned.md`](docs/lessons-learned.md) |
| **Rigor** | Every dashboard figure recomputed outside Power BI and cross-checked |
| **Documentation** | Structured repo, bilingual README, annotated screenshots |

---

## 🧭 Approach

```mermaid
flowchart LR
    A[("Financial Sample<br/>.xlsx · 700 rows")] --> C
    B[("Superstore<br/>.csv · 9,994 rows")] --> C
    C["🔎 Quality audit<br/>Python · pandas"] --> D["🧹 Power Query<br/>types · locales · nulls"]
    D --> E["🗃️ Model<br/>2 tables"]
    E --> F["🧮 DAX measures<br/>DIVIDE · CALCULATE"]
    F --> G["📊 Dashboard<br/>3 interactive pages"]
    G --> H["💡 Business insights"]
```

---

## 🗂️ Datasets

| | Financial Sample | Superstore |
|---|---|---|
| **Source** | Microsoft sample for Power BI | [Kaggle — Superstore Dataset](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final) |
| **Format** | Excel (`.xlsx`) | CSV (Windows-1252) |
| **Size** | 700 rows × 16 columns | 9,994 rows × 21 columns |
| **Grain** | Monthly aggregates: country × segment × product | One row per order line item |
| **Period** | 09/2013 → 12/2014 | 2014-01-03 → 2017-12-30 |
| **Content** | 5 countries · 5 segments · 6 products | 5,009 orders · 793 customers · 1,862 products |

Full data dictionary: [`data/README.md`](data/README.md).

<table>
  <tr>
    <td align="center" width="50%"><img src="images/01-setup/01-kaggle-superstore-dataset.png" alt="Superstore dataset on Kaggle"><br><sub>Superstore source (Kaggle)</sub></td>
    <td align="center" width="50%"><img src="images/03-superstore/01-csv-import-preview.png" alt="CSV import preview"><br><sub>CSV import preview in Power BI</sub></td>
  </tr>
</table>

---

## 🧹 Data-quality audit & cleaning

> **Principle:** choose **Transform Data**, not **Load**. *Load* imports defects as-is; *Transform Data* fixes them once, at the source, before they reach the model.

| Dataset | Issue detected | Impact | Power Query fix |
|---|---|---|---|
| Financial | Header `" Sales"` with a **leading space** | Breaks DAX formulas `[Sales]` | Renamed to `Sales` |
| Financial | **53 nulls** in `Discount Band` | Gaps in visuals | Replaced with `"None"` (= no discount) — **no row deleted** |
| Financial | `Month Number`, `Month Name`, `Year` redundant (100% identical to `Date`) | Bloated model | Columns removed |
| Superstore | Dates stored as **text** `MM/DD/YYYY` | No time calculations; misread under a French locale | Converted with **en-US** locale |
| Superstore | `Postal Code` integer → **449 rows** lost their leading zero (CT, ME, MA, NH, NJ, RI, VT) | Broken maps and joins | Text type + `Text.PadStart([Postal Code], 5, "0")` |
| Superstore | `Sales`, `Profit`, `Discount` read as **text** (decimal point vs French locale) | No *Sum* possible, column full of "Error" | Number conversion with en-US locale |
| Superstore | Repeated `Order ID` (**5,009 orders** / 9,994 rows) | Counting rows ≠ counting orders | Documented; `Sum` used instead of `Count` |

### Before / after

<table>
  <tr>
    <th width="50%">❌ Dates read with the wrong locale</th>
    <th width="50%">✅ en-US locale: no more errors</th>
  </tr>
  <tr>
    <td><img src="images/03-superstore/03-dates-errors-locale-mismatch.png" alt="Dates in error"></td>
    <td><img src="images/03-superstore/04-dates-fixed-locale-en-US.png" alt="Fixed dates"></td>
  </tr>
  <tr>
    <th>❌ Postal codes missing the leading zero (7109, 8701, 7601…)</th>
    <th>✅ Text type + <code>Text.PadStart</code></th>
  </tr>
  <tr>
    <td><img src="images/03-superstore/05-postal-code-leading-zeros-lost.png" alt="Truncated postal codes"></td>
    <td><img src="images/03-superstore/06-postal-code-text-padstart.png" alt="Fixed postal codes"></td>
  </tr>
  <tr>
    <th>❌ <code>Sales</code> converted → "Error"</th>
    <th>✅ en-US locale: numeric values</th>
  </tr>
  <tr>
    <td><img src="images/03-superstore/08-sales-error-number-conversion.png" alt="Sales in error"></td>
    <td><img src="images/03-superstore/09-sales-fixed-locale-en-US.png" alt="Fixed Sales"></td>
  </tr>
</table>

> ⚠️ **The most dangerous bug is not the one that shows "Error"**: under a French locale, 4,042 of 9,994 order dates convert *without any error* but with day and month swapped. Details in [`docs/power-query-steps.md`](docs/power-query-steps.md).

<details>
<summary><b>📸 See the Financial Sample cleaning in pictures</b></summary>
<br>

| 1. Pick the sheet | 2. Power Query editor | 3. `Sales` column |
|---|---|---|
| ![](images/02-financial-sample/01-navigator-select-sheet.png) | ![](images/02-financial-sample/02-power-query-editor.png) | ![](images/02-financial-sample/03-sales-column-header.png) |

| 4. Nulls → `"None"` | 5. Clean model loaded | |
|---|---|---|
| ![](images/02-financial-sample/04-discount-band-nulls-replaced.png) | ![](images/02-financial-sample/05-clean-model-loaded.png) | |

</details>

---

## 🧮 DAX measures

```dax
-- Margin (Financial Sample)
Profit Margin % =
DIVIDE( SUM(financials[Profit]), SUM(financials[Sales]) )

-- Margin (Superstore) — prefixed: measure names are unique across the whole model
Superstore Profit Margin % =
DIVIDE( SUM('Sample - Superstore'[Profit]), SUM('Sample - Superstore'[Sales]) )

-- Filter-context override
Technology Sales =
CALCULATE( SUM('Sample - Superstore'[Sales]), 'Sample - Superstore'[Category] = "Technology" )
```

- **`DIVIDE`** instead of `/`: returns *blank* rather than an error when the denominator is 0.
- **Filter context**: the same measure returns a different result per country, category or slicer selection.
- **`CALCULATE`**: forces a filter regardless of how the visual is sliced.

Details and screenshots: [`docs/dax-measures.md`](docs/dax-measures.md).

---

## 📊 Visuals built

| Visual | Business question | Screenshot |
|---|---|---|
| Bars — sales by country | Which markets weigh the most? | [view](images/02-financial-sample/06-sales-by-country-bar-chart.png) |
| Columns — margin by country (`DIVIDE`) | Where is profit best preserved? | [view](images/02-financial-sample/08-profit-margin-by-country.png) |
| Columns — sales by category | Which category sells the most? | [view](images/03-superstore/10-sum-of-sales-by-category.png) |
| Columns — sales by region | Which regions carry revenue? | [view](images/03-superstore/11-sales-by-region.png) |
| Columns — margin by category | Which category is profitable? | [view](images/04-dax/03-profit-margin-by-category.png) |
| Region slicer (list, then multi-select tiles) | Zoom on one or several regions | [view](images/03-superstore/13-slicer-tiles-multi-select.png) |
| Profit by sub-category + conditional format | Who loses money? | [view](images/05-formatting/04-conditional-formatting-result.png) |
| KPI cards | The 2 numbers to remember | [view](images/05-formatting/05-kpi-cards.png) |
| Matrix region × category | Where are the precise gaps? | [view](images/05-formatting/06-matrix-region-by-category.png) |

<table>
  <tr>
    <td align="center" width="50%"><img src="images/05-formatting/03-conditional-formatting-rules.png" alt="Conditional formatting rules"><br><sub>Rules: red if profit &lt; 0</sub></td>
    <td align="center" width="50%"><img src="images/05-formatting/04-conditional-formatting-result.png" alt="Conditional formatting result"><br><sub>Result: losses stand out immediately</sub></td>
  </tr>
</table>

<details>
<summary><b>📸 More screenshots: theme, slicer, import</b></summary>
<br>

| Theme gallery | Purple theme applied | List slicer (checkboxes) |
|---|---|---|
| ![](images/05-formatting/01-theme-gallery.png) | ![](images/05-formatting/02-purple-theme-applied.png) | ![](images/03-superstore/12-slicer-checkbox-style.png) |

| Power BI Desktop home | Superstore in the Power Query editor | |
|---|---|---|
| ![](images/01-setup/02-power-bi-desktop-home.png) | ![](images/03-superstore/02-power-query-superstore.png) | |

</details>

---

## 🔍 Business insights

> Figures recomputed with `pandas` and consistent with Power BI. Full analysis: [`docs/insights.md`](docs/insights.md) (French).

**Superstore** — sales **2,297,200.86** · profit **286,397.02** · overall margin **12.47%**

| Category | Sales | Profit | Margin |
|---|---:|---:|---:|
| **Technology** | 836,154.03 | 145,454.95 | **17.40%** |
| Furniture | 741,999.80 | 18,451.27 | **2.49%** |
| Office Supplies | 719,047.03 | 122,490.80 | 17.04% |

1. 🥇 **Technology** combines the highest sales *and* a high margin (17.40%).
2. ⚠️ **Furniture** sells 742K but yields only a **2.49%** margin: **Tables (−17,725.48)** and **Bookcases (−3,472.56)** wipe out the value created by Chairs and Furnishings.
3. 🔴 Only **3 of 17 sub-categories** lose money (Tables, Bookcases, Supplies) — conditional colors made them visible at a glance.
4. 🧮 **Counting ≠ summing**: the same chart ranks Office Supplies 1st by number of lines but **3rd by revenue**.
5. 🗺️ **West + East = 61.13%** of sales; **South** is the weakest **in all three categories**.

**Financial Sample** — the **United States** ranks 1st in sales (25.03M) but **last in margin (11.97%)**, while **Germany (15.66%)** and **France (15.53%)** retain more profit: *selling more ≠ earning more*.

---

## 🐞 Issues encountered and solved

Real obstacles from this project with their root cause (full 12-case log: [`docs/lessons-learned.md`](docs/lessons-learned.md)).

| Symptom | Cause | Solution |
|---|---|---|
| Dates showing "Error" (and others wrong *without* any error) | `MM/DD/YYYY` text read with a French locale | `Using Locale → en-US` |
| Only "Count" offered in the aggregation menu | Numeric column read as text | Convert with en-US locale |
| Whole `Sales` column turned to "Error" | `261.96` invalid under a French locale | `Decimal Number` + `en-US` (then anticipated for `Profit`, `Discount`) |
| Office Supplies "on top" | `Count` aggregation instead of `Sum` | Switched to `Sum of Sales` |
| Unreadable chart (legend full of values) | `Profit` used both as axis **and** legend | Removed field from the legend |
| *"The name … is already used for a measure"* | Measure names must be unique model-wide | `Superstore …` prefix |
| Only one region displayed | Cross-filter selection left active | Deselected the selection |

---

## 🚀 Next steps

- [ ] **Table relationships** and a star-schema model (date table, dimensions)
- [ ] **Advanced `CALCULATE`**: multiple filters, `ALL`, `FILTER`
- [ ] **Time intelligence**: year-to-date, month-over-month, rolling average
- [ ] **Advanced interactivity**: bookmarks, buttons, drill-through pages
- [ ] **Publish** to Power BI Service and share
- [ ] Analyze **discounts vs profit** to explain the losses on Tables / Bookcases

---

## 📁 Repository structure

```
powerbi-sales-profitability-analysis/
├── README.md                  ← French version
├── README.en.md               ← English version (you are here)
├── LICENSE
├── data/
│   ├── README.md              ← data dictionaries, sources
│   └── raw/                   ← source files (never modified)
├── report/
│   ├── README.md
│   └── Sales_Profitability_Dashboard.pbix
├── scripts/
│   ├── data_quality_audit.py  ← quality audit + key-figure recomputation
│   └── requirements.txt
├── docs/
│   ├── power-query-steps.md   ← cleaning, step by step (+ M code)
│   ├── dax-measures.md        ← DAX measures explained
│   ├── insights.md            ← analyses and verified figures
│   └── lessons-learned.md     ← log of solved issues
└── images/                    ← screenshots organized by project stage
```

---

## 🔁 Reproduce the project

```bash
git clone https://github.com/VOTRE_PSEUDO_GITHUB/powerbi-sales-profitability-analysis.git
cd powerbi-sales-profitability-analysis
```

1. **Data audit (optional)**
   ```bash
   pip install -r scripts/requirements.txt
   python scripts/data_quality_audit.py
   ```
2. **Open the report**: `report/Sales_Profitability_Dashboard.pbix` with [Power BI Desktop](https://powerbi.microsoft.com/desktop/) (Windows, free).
3. **Refresh the data**: `Home → Transform data → Data source settings`, then point to `data/raw/`.

> 💡 On a machine with a French locale, keep the `Using Locale → English (United States)` conversions: they are essential to read dates and decimals correctly.

---

## 👤 Author

**VOTRE_NOM** — student looking for an **end-of-studies internship (PFE) in Data / Business Intelligence**

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Get%20in%20touch-0A66C2?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/VOTRE_LINKEDIN)
[![GitHub](https://img.shields.io/badge/GitHub-My%20profile-181717?style=flat-square&logo=github&logoColor=white)](https://github.com/VOTRE_PSEUDO_GITHUB)

## 📄 License and credits

- Code and documentation: [MIT](LICENSE) license.
- Data: *Financial Sample* (Microsoft) and *Superstore Dataset* (Kaggle) — property of their authors, used for educational purposes.
- Built as a learning project with the support of an AI assistant (Claude, Anthropic) for teaching and result verification.
