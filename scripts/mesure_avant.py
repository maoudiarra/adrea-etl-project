# scripts/mesure_avant.py

import duckdb

DB_PATH = "../data/adrea.duckdb"

def main():
    con = duckdb.connect(DB_PATH)

    print("=" * 60)
    print("MESURE QUALITÉ AVANT")
    print("=" * 60)

    # Charger table
    df = con.execute("""
        SELECT * FROM silver_adresses_cleaned
    """).df()

    # 🔍 DEBUG COLONNES
    print("\nColonnes disponibles :")
    print(df.columns.tolist())

    total = len(df)
    print(f"\nNombre total de lignes : {total}")

    # =========================
    # ADAPTATION AUX COLONNES
    # =========================

    # Code postal
    if "code_postal" in df.columns:
        pct_cp = (df["code_postal"].notna() & (df["code_postal"] != "")).mean() * 100
        print(f"% code_postal renseigné : {pct_cp:.2f}%")

    # Commune
    if "commune" in df.columns:
        pct_commune = (df["commune"].notna() & (df["commune"] != "")).mean() * 100
        print(f"% commune renseignée : {pct_commune:.2f}%")

    # Num voie
    if "numero_voie" in df.columns:
        pct_num = (df["numero_voie"].notna() & (df["numero_voie"] != "")).mean() * 100
        print(f"% numero_voie renseigné : {pct_num:.2f}%")

    # Adresse longueur
    if "adresse_brute" in df.columns:
        pct_long = df["adresse_brute"].apply(lambda x: len(str(x).split()) >= 3).mean() * 100
        print(f"% adresse >= 3 mots : {pct_long:.2f}%")

    # CP distincts
    if "code_postal" in df.columns:
        cp_distinct = df["code_postal"].nunique()
        print(f"Nombre CP distincts : {cp_distinct}")

    # Type voie
    if "libelle_voie" in df.columns:
        print("\nTop 10 libelle_voie :")
        print(df["libelle_voie"].value_counts().head(10))

    # =========================
    # ANOMALIES
    # =========================

    if "libelle_voie" in df.columns:
        nb_chiffre = df["libelle_voie"].str.contains(r"\d", na=False).sum()
        print(f"\nVoie avec chiffre : {nb_chiffre}")

        nb_point = df["libelle_voie"].str.contains(r"\.", na=False).sum()
        print(f"Voie avec point : {nb_point}")

    # =========================
    # EXEMPLES
    # =========================

    print("\nExemples de données :")
    print(df.sample(10))

    con.close()


if __name__ == "__main__":
    main()