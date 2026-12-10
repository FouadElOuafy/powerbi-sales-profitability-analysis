#!/usr/bin/env python3
"""
Audit de qualité des données (avant Power Query) / Data-quality audit (before Power Query).

Reproduit les contrôles qui ont motivé les étapes de nettoyage du projet Power BI
et recalcule les chiffres clés du dashboard (pour vérifier les visuels).

Usage :
    pip install -r requirements.txt
    python scripts/data_quality_audit.py
"""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
pd.set_option("display.width", 140)
pd.set_option("display.float_format", lambda v: f"{v:,.2f}")


def title(text: str) -> None:
    print("\n" + "=" * 78 + f"\n{text}\n" + "=" * 78)


# --------------------------------------------------------------------------- #
# 1) Financial Sample (Excel)
# --------------------------------------------------------------------------- #
def audit_financial() -> pd.DataFrame:
    title("1) FINANCIAL SAMPLE (Excel)")
    df = pd.read_excel(RAW / "Financial_Sample.xlsx", sheet_name=0)
    print(f"Dimensions                 : {df.shape[0]} lignes x {df.shape[1]} colonnes")

    spaced = [repr(c) for c in df.columns if c != c.strip()]
    print(f"En-têtes avec espaces      : {spaced if spaced else 'aucun'}")

    nulls = df.isnull().sum()
    print(f"Valeurs manquantes         : {nulls[nulls > 0].to_dict()}")
    print(f"Lignes dupliquées          : {df.duplicated().sum()}")
    print(f"Discount Band (valeurs)    : {df['Discount Band'].value_counts(dropna=False).to_dict()}")

    col_sales = [c for c in df.columns if c.strip() == "Sales"][0]
    redundant = {
        "Month Number": bool((df["Date"].dt.month == df["Month Number"]).all()),
        "Month Name": bool((df["Date"].dt.month_name() == df["Month Name"].str.strip()).all()),
        "Year": bool((df["Date"].dt.year == df["Year"]).all()),
    }
    print(f"Colonnes redondantes avec Date (identiques ?) : {redundant}")

    title("   Chiffres clés — Financial Sample")
    g = df.groupby("Country").agg(sales=(col_sales, "sum"), profit=("Profit", "sum"))
    g["margin_%"] = g["profit"] / g["sales"] * 100
    print(g.sort_values("sales", ascending=False))
    return df


# --------------------------------------------------------------------------- #
# 2) Sample - Superstore (CSV)
# --------------------------------------------------------------------------- #
def audit_superstore() -> pd.DataFrame:
    title("2) SAMPLE - SUPERSTORE (CSV)")
    df = pd.read_csv(RAW / "Sample_-_Superstore.csv", encoding="latin1")
    print(f"Dimensions                 : {df.shape[0]} lignes x {df.shape[1]} colonnes")
    print(f"Lignes dupliquées          : {df.duplicated().sum()}")
    print(f"Valeurs manquantes (total) : {int(df.isnull().sum().sum())}")

    # Dates stockées en texte, format MM/DD/YYYY ?
    for col in ("Order Date", "Ship Date"):
        parsed_us = pd.to_datetime(df[col], format="%m/%d/%Y", errors="coerce")
        parsed_eu = pd.to_datetime(df[col], format="%d/%m/%Y", errors="coerce")
        print(f"{col:<11} type={df[col].dtype} | parse MM/DD/YYYY : {parsed_us.notna().sum()}/{len(df)} OK"
              f" | parse DD/MM/YYYY : {parsed_eu.notna().sum()}/{len(df)} OK")

    # Code postal numérique -> perte du zéro initial
    lost = df[df["Postal Code"] < 10000]
    print(f"Postal Code dtype          : {df['Postal Code'].dtype}")
    print(f"Lignes avec zéro initial perdu (code < 10000) : {len(lost)}")
    print(f"Exemples                   : {sorted(lost['Postal Code'].unique())[:6]} ...")
    print(f"États concernés            : {sorted(lost['State'].unique())}")

    print(f"Order ID uniques / lignes  : {df['Order ID'].nunique()} / {len(df)}  (1 commande = plusieurs lignes produit)")
    for col in ("Sales", "Profit", "Discount"):
        print(f"{col:<9} dtype             : {df[col].dtype}  (ex. {df[col].iloc[0]})")

    title("   Chiffres clés — Superstore")
    sales, profit = df["Sales"].sum(), df["Profit"].sum()
    print(f"Ventes totales   : {sales:,.2f}")
    print(f"Profit total     : {profit:,.2f}")
    print(f"Marge globale    : {profit / sales * 100:.2f} %")

    print("\n-- Par catégorie --")
    c = df.groupby("Category").agg(sales=("Sales", "sum"), profit=("Profit", "sum"))
    c["margin_%"] = c["profit"] / c["sales"] * 100
    print(c.sort_values("sales", ascending=False))

    print("\n-- Profit par sous-catégorie --")
    print(df.groupby("Sub-Category")["Profit"].sum().sort_values(ascending=False).to_frame("profit"))

    print("\n-- Ventes par région --")
    print(df.groupby("Region")["Sales"].sum().sort_values(ascending=False).to_frame("sales"))

    print("\n-- Matrice Région x Catégorie (ventes) --")
    print(df.pivot_table(index="Region", columns="Category", values="Sales", aggfunc="sum", margins=True))
    return df


if __name__ == "__main__":
    audit_financial()
    audit_superstore()
