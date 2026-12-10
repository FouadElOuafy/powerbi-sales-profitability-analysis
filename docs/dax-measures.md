# 🧮 Mesures DAX

Les mesures sont créées par clic droit sur la table → **Nouvelle mesure**. Contrairement à une colonne, une mesure **se recalcule dynamiquement** selon le contexte du visuel (pays, catégorie, filtre actif…).

## 1. `Profit Margin %` — table `financials`

```dax
Profit Margin % =
DIVIDE(
    SUM(financials[Profit]),
    SUM(financials[Sales])
)
```

![Mesure Profit Margin %](../images/02-financial-sample/07-dax-profit-margin-measure.png)

| Élément | Rôle |
|---|---|
| `SUM(...)` | Somme **dans le contexte de filtre courant** (si le visuel affiche le Canada, seules les lignes du Canada sont additionnées). |
| `DIVIDE(a, b)` | Division **sécurisée** : renvoie *vide* si `b = 0`, au lieu d'une erreur de division par zéro qui casserait le visuel. |
| Format `%` | Défini une fois sur la mesure (onglet *Outils de mesure*) : tous les visuels l'héritent (`0,157` → `15,7 %`). |

Utilisée dans : **Marge par pays** (page 1).

## 2. `Superstore Profit Margin %` — table `Sample - Superstore`

```dax
Superstore Profit Margin % =
DIVIDE(
    SUM('Sample - Superstore'[Profit]),
    SUM('Sample - Superstore'[Sales])
)
```

![Mesure Superstore Profit Margin %](../images/04-dax/02-superstore-profit-margin-measure.png)

Deux points appris au passage :

1. **Les noms de mesures doivent être uniques dans tout le modèle**, pas seulement dans une table. Réutiliser `Profit Margin %` provoque l'erreur *« The name 'Profit Margin %' is already used for a measure on table 'financials' »* → d'où le préfixe `Superstore`.
   ![Conflit de nom](../images/04-dax/01-measure-name-conflict-error.png)
2. **Les noms de table contenant espaces ou tirets exigent des apostrophes** : `'Sample - Superstore'[Profit]` (alors que `financials[Profit]` n'en a pas besoin).

Utilisée dans : **Marge par catégorie** (page 2).

## 3. `Technology Sales` — table `Sample - Superstore`

```dax
Technology Sales =
CALCULATE(
    SUM('Sample - Superstore'[Sales]),
    'Sample - Superstore'[Category] = "Technology"
)
```

![Mesure CALCULATE](../images/04-dax/04-calculate-technology-sales.png)

`CALCULATE` est la fonction centrale de DAX : elle **modifie le contexte de filtre** dans lequel l'expression est évaluée. Ici, quel que soit le découpage du visuel (région, segment…), la mesure force `Category = "Technology"`.

> 🔜 **Prochaine étape :** visuel de démonstration (colonnes par `Region`) pour montrer qu'une mesure `CALCULATE` ignore le découpage et répète le même total Technology.

## Mesures implicites vs explicites

Quand on glisse `Sales` dans un visuel, Power BI crée une agrégation implicite (`Sum of Sales`). Le menu de l'agrégation (Somme, Moyenne, Min, Max, Nombre…) n'apparaît **que si la colonne est numérique**. Voir [`lessons-learned.md`](lessons-learned.md) : quand seul *Count* était proposé, c'était le symptôme d'une colonne restée en texte.
