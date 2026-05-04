import pandas as pd
from rapidfuzz.distance import JaroWinkler

# =========================
# CONFIG
# =========================

INPUT_PATH = r"C:\Users\maoud\Desktop\EPSI\ETL_VS_ELT\TP_complet_ETL_Adresse\adrea_project\data\geocoded_output.csv"
OUTPUT_PATH = r"C:\Users\maoud\Desktop\EPSI\ETL_VS_ELT\TP_complet_ETL_Adresse\adrea_project\data\deduplicated_output.csv"

THRESHOLD = 0.92


# =========================
# NORMALISATION ADRESSE
# =========================

def normalize_address(row):
    parts = [
        str(row.get("numero_voie", "")),
        str(row.get("libelle_voie", "")),
        str(row.get("code_postal", "")),
        str(row.get("commune", ""))
    ]
    return " ".join(parts).lower().strip()


# =========================
# DEDUPLICATION PAR GROUPE
# =========================

def deduplicate_group(df_group):

    keep_indexes = []
    seen_addresses = []

    for i, row in df_group.iterrows():

        current = row["adresse_norm"]
        is_duplicate = False

        for seen in seen_addresses:
            score = JaroWinkler.similarity(current, seen)

            if score >= THRESHOLD:
                is_duplicate = True
                break

        if not is_duplicate:
            keep_indexes.append(i)
            seen_addresses.append(current)

    return keep_indexes


# =========================
# MAIN
# =========================

if __name__ == "__main__":

    print("\n===== CHARGEMENT =====")
    df = pd.read_csv(INPUT_PATH)

    print("\n===== NORMALISATION =====")
    df["adresse_norm"] = df.apply(normalize_address, axis=1)

    print("\n===== DÉDUPLICATION =====")

    final_indexes = []

    for cp, group in df.groupby("code_postal"):

        print(f"CP {cp} : {len(group)} lignes")

        keep = deduplicate_group(group)
        final_indexes.extend(keep)

    df_final = df.loc[final_indexes]

    print("\n===== RÉSULTATS =====")
    print(f"Avant : {len(df)}")
    print(f"Après : {len(df_final)}")

    df_final.to_csv(OUTPUT_PATH, index=False)

    print("\n✅ Fichier généré :", OUTPUT_PATH)