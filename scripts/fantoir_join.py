import pandas as pd

INPUT_PATH = r"C:\Users\maoud\Desktop\EPSI\ETL_VS_ELT\TP_complet_ETL_Adresse\adrea_project\data\deduplicated_output.csv"
OUTPUT_PATH = r"C:\Users\maoud\Desktop\EPSI\ETL_VS_ELT\TP_complet_ETL_Adresse\adrea_project\data\fantoir_output.csv"

# Simulation référentiel FANTOIR
FANTOIR_REF = {
    ("94300", "avenue clemenceau"): "940800123A",
    ("75001", "rue de rivoli"): "750560001B",
    ("13008", "avenue de mazargues"): "130550045C"
}

def get_rivoli(row):
    key = (str(row["code_postal"]), str(row["libelle_voie"]).lower())
    return FANTOIR_REF.get(key, None)

df = pd.read_csv(INPUT_PATH)

df["code_rivoli"] = df.apply(get_rivoli, axis=1)

df.to_csv(OUTPUT_PATH, index=False)

print("✅ FANTOIR enrichi")