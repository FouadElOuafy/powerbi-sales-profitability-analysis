# 📊 Rapport Power BI

Placez ici le fichier du rapport :

```
report/Sales_Profitability_Dashboard.pbix
```

**Ouvrir le rapport** : Power BI Desktop (Windows, gratuit) → `Fichier → Ouvrir`.

> ℹ️ Les requêtes Power Query pointent vers les fichiers du poste où le rapport a été créé. Sur une autre machine, les visuels s'affichent (données mises en cache dans le `.pbix`), mais pour **actualiser** les données : `Accueil → Transformer les données → Paramètres de la source de données → Changer la source`, puis choisir les fichiers de [`../data/raw`](../data/raw).

## Contenu du rapport

| Page | Contenu |
|---|---|
| **Page 1** | Financial Sample — ventes par pays (barres) et marge `Profit Margin %` par pays |
| **Page 2** | Superstore — ventes par catégorie, ventes par région, marge par catégorie, **slicer** région, **matrice** région × catégorie |
| **Page 3** | Superstore — **cartes KPI** (ventes, profit) et profit par sous-catégorie avec **mise en forme conditionnelle** |

Thème : palette violette intégrée à Power BI.
