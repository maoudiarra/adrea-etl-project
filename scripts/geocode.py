import pandas as pd
import requests
import time

# =========================
# CONFIG
# =========================

INPUT_PATH = r"C:\Users\maoud\Desktop\EPSI\ETL_VS_ELT\TP_complet_ETL_Adresse\adrea_project\data\source_agences_flux.csv"
OUTPUT_PATH = r"C:\Users\maoud\Desktop\EPSI\ETL_VS_ELT\TP_complet_ETL_Adresse\adrea_project\data\geocoded_output.csv"

API_URL = "https://api-adresse.data.gouv.fr/search/"

# =========================
# CONSTRUCTION ADRESSE
# =========================

def build_adresse(row):
    parts = [
        str(row.get("numero_voie", "")),
        str(row.get("libelle_voie", "")),
        str(row.get("code_postal", "")),
        str(row.get("commune", ""))
    ]
    return " ".join(parts).strip()


# =========================
# APPEL API BAN
# =========================

def geocode(adresse):

    try:
        params = {
            "q": adresse,
            "limit": 1
        }

        response = requests.get(API_URL, params=params)
        data = response.json()

        if data["features"]:
            result = data["features"][0]

            return {
                "lat": result["geometry"]["coordinates"][1],
                "lon": result["geometry"]["coordinates"][0],
                "score": result["properties"]["score"]
            }

    except Exception as e:
        print("Erreur API :", e)

    return {
        "lat": None,
        "lon": None,
        "score": None
    }


# =========================
# MAIN
# =========================

if __name__ == "__main__":

    df = pd.read_csv(INPUT_PATH, encoding="ISO-8859-1", nrows=100)

    print("\n===== GEOCODAGE =====")

    df["adresse_full"] = df.apply(build_adresse, axis=1)

    results = []

    for i, row in df.iterrows():

        geo = geocode(row["adresse_full"])
        results.append(geo)

        time.sleep(0.1)

        if i % 10 == 0:
            print(f"{i} lignes traitées")

    df_geo = pd.DataFrame(results)

    df_final = pd.concat([df, df_geo], axis=1)

    # FILTRE QUALITÉ
    df_final = df_final[df_final["score"] >= 0.7]

    df_final.to_csv(OUTPUT_PATH, index=False)

    print("\n✅ Fichier généré :", OUTPUT_PATH)