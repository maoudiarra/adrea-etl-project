import pandas as pd
import duckdb

# =========================
# CONFIG
# =========================

INPUT_PATH = r"C:\Users\maoud\Desktop\EPSI\ETL_VS_ELT\TP_complet_ETL_Adresse\adrea_project\data\deduplicated_output.csv"
DB_PATH = r"C:\Users\maoud\Desktop\EPSI\ETL_VS_ELT\TP_complet_ETL_Adresse\adrea_project\data\adrea.duckdb"

# =========================
# CHARGEMENT CSV
# =========================

print("\n===== CHARGEMENT CSV =====")
df = pd.read_csv(INPUT_PATH)

# =========================
# SEPARATION DES FLUX
# =========================

print("\n===== SEPARATION FLUX =====")

df_location = df[df["type_transaction"] == "location"]
df_vente = df[df["type_transaction"] == "vente"]

print(f"Location : {len(df_location)} lignes")
print(f"Vente : {len(df_vente)} lignes")

# =========================
# CONNEXION DUCKDB
# =========================

con = duckdb.connect(DB_PATH)

# =========================
# CREATION TABLES
# =========================

print("\n===== CREATION TABLES =====")

con.execute("DROP TABLE IF EXISTS biens_location")
con.execute("DROP TABLE IF EXISTS biens_vente")

con.execute("""
CREATE TABLE biens_location AS
SELECT * FROM df_location
""")

con.execute("""
CREATE TABLE biens_vente AS
SELECT * FROM df_vente
""")

# =========================
# VERIFICATION
# =========================

print("\n===== VERIFICATION =====")

count_loc = con.execute("SELECT COUNT(*) FROM biens_location").fetchone()[0]
count_vente = con.execute("SELECT COUNT(*) FROM biens_vente").fetchone()[0]

print(f"Lignes location en DB : {count_loc}")
print(f"Lignes vente en DB : {count_vente}")

# =========================
# REQUETE ANALYTIQUE (BONUS)
# =========================

print("\n===== ANALYSE SQL =====")

result = con.execute("""
SELECT type_bien, AVG(prix) AS prix_moyen
FROM biens_location
GROUP BY type_bien
""").fetchdf()

print(result)

# =========================
# FERMETURE
# =========================

con.close()

print("\n✅ Chargement terminé dans DuckDB :", DB_PATH)