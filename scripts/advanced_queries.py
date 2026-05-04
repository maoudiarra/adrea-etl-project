import duckdb

DB_PATH = r"C:\Users\maoud\Desktop\EPSI\ETL_VS_ELT\TP_complet_ETL_Adresse\adrea_project\data\adrea.duckdb"

con = duckdb.connect(DB_PATH)

print("\n===== PRIX MOYEN PAR COMMUNE =====")
print(con.execute("""
SELECT commune, AVG(prix) as prix_moyen
FROM biens_location
GROUP BY commune
""").fetchdf())

print("\n===== PRIX AU M2 =====")
print(con.execute("""
SELECT 
    type_bien,
    AVG(prix/surface) as prix_m2
FROM biens_location
GROUP BY type_bien
""").fetchdf())

print("\n===== TOP COMMUNES =====")
print(con.execute("""
SELECT commune, COUNT(*) as nb_biens
FROM biens_location
GROUP BY commune
ORDER BY nb_biens DESC
LIMIT 5
""").fetchdf())

con.close()