import duckdb

DB_PATH = r"C:\Users\maoud\Desktop\EPSI\ETL_VS_ELT\TP_complet_ETL_Adresse\adrea_project\data\adrea.duckdb"

con = duckdb.connect(DB_PATH)

# =========================
# DIMENSIONS
# =========================

con.execute("""
CREATE OR REPLACE TABLE dim_commune AS
SELECT DISTINCT code_postal, commune
FROM biens_location
""")

con.execute("""
CREATE OR REPLACE TABLE dim_bien AS
SELECT DISTINCT type_bien
FROM biens_location
""")

con.execute("""
CREATE OR REPLACE TABLE dim_date AS
SELECT DISTINCT date_flux
FROM biens_location
""")

# =========================
# TABLE DE FAITS
# =========================

con.execute("""
CREATE OR REPLACE TABLE fact_transactions AS
SELECT 
    type_bien,
    prix,
    surface,
    code_postal,
    commune,
    date_flux
FROM biens_location
""")

con.close()

print("✅ Modèle en étoile créé")