import duckdb
import pandas as pd

DB_PATH = "../data/adrea.duckdb"

con = duckdb.connect(DB_PATH)

print("Création DB...")

# Charger CSV exemple (flux)
df = pd.read_csv("../data/source_agences_flux.csv")

# Créer table silver
con.execute("DROP TABLE IF EXISTS silver_adresses_cleaned")

con.execute("""
CREATE TABLE silver_adresses_cleaned AS
SELECT *
FROM df
""")

print("✅ DB créée avec table silver_adresses_cleaned")

con.close()