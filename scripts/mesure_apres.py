import duckdb

DB_PATH = "../data/adrea.duckdb"

def main():

    con = duckdb.connect(DB_PATH)

    print("=" * 60)
    print("COMPARAISON AVANT / APRES")
    print("=" * 60)

    # AVANT
    df_avant = con.execute("""
        SELECT * FROM silver_adresses_cleaned
    """).df()

    # APRES
    df_apres = con.execute("""
        SELECT * FROM silver_adresses_v2
    """).df()

    total = len(df_avant)

    print(f"\nNombre de lignes : {total}")

    # ------------------------
    # CP
    # ------------------------
    cp_avant = (df_avant["code_postal"].notna() & (df_avant["code_postal"] != "")).mean() * 100
    cp_apres = (df_apres["code_postal"].notna() & (df_apres["code_postal"] != "")).mean() * 100

    print(f"\nCode postal : {cp_avant:.2f}% → {cp_apres:.2f}%")

    # ------------------------
    # Num voie
    # ------------------------
    num_avant = (df_avant["numero_voie"].notna() & (df_avant["numero_voie"] != "")).mean() * 100
    num_apres = (df_apres["numero_voie"].notna() & (df_apres["numero_voie"] != "")).mean() * 100

    print(f"Num voie : {num_avant:.2f}% → {num_apres:.2f}%")

    # ------------------------
    # Complément
    # ------------------------
    comp_avant = (df_avant["complement"].notna() & (df_avant["complement"] != "")).mean() * 100
    comp_apres = (df_apres["complement"].notna() & (df_apres["complement"] != "")).mean() * 100

    print(f"Complément : {comp_avant:.2f}% → {comp_apres:.2f}%")

    # ------------------------
    # Score qualité
    # ------------------------
    score_moyen = df_apres["score_qualite"].mean()

    print(f"\nScore qualité moyen : {score_moyen:.2f}")

    # ------------------------
    # Zone
    # ------------------------
    print("\nRépartition zones :")
    print(df_apres["zone"].value_counts())

    con.close()


if __name__ == "__main__":
    main()