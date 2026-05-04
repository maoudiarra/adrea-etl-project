# scripts/transformations_v2.py

import duckdb
import re

DB_PATH = "../data/adrea.duckdb"

# ----------------------------
# T11 — Normalisation pays
# ----------------------------
def normaliser_pays(p):
    if p is None or str(p).strip() == "":
        return None

    p = str(p).strip().lower()

    if p in ["fr", "fra", "france"]:
        return "FR"

    return p.upper()


def classifier_zone(cp):
    if cp is None or len(str(cp)) != 5:
        return "INCONNU"

    cp = str(cp)

    if cp.startswith("97"):
        return "DOM"
    if cp.startswith("98"):
        return "TOM"
    if cp.startswith("20"):
        return "CORSE"

    return "METRO"


# ----------------------------
# T12 — Validation numéro voie
# ----------------------------
def valider_num(num):
    if num is None or str(num).strip() == "":
        return None

    num = str(num).strip().lower().replace(" ", "")

    match = re.match(r"^(\d{1,4})(bis|ter|[a-d])?$", num)

    if not match:
        return None

    base = int(match.group(1))
    if base == 0 or base > 9999:
        return None

    suffix = match.group(2) or ""
    return f"{base}{suffix}"


# ----------------------------
# T13 — Nettoyage complément
# ----------------------------
def clean_complement(c):
    if c is None or str(c) == "nan":
        return ""

    c = str(c).lower()

    c = c.replace("appt", "Appartement")
    c = c.replace("bat", "Bâtiment")
    c = c.replace("res", "Résidence")
    c = c.replace("esc", "Escalier")

    return c.capitalize()


# ----------------------------
# T14 — Score qualité
# ----------------------------
def score(row):
    s = 0

    if row.get("code_postal"):
        s += 20

    if row.get("commune"):
        s += 15

    if row.get("numero_voie"):
        s += 15

    if row.get("libelle_voie"):
        s += 15

    if row.get("lat_wgs84") and row.get("lng_wgs84"):
        s += 20

    return s


# ----------------------------
# MAIN
# ----------------------------
def main():

    print("🚀 Démarrage transformations...")

    con = duckdb.connect(DB_PATH)

    df = con.execute("SELECT * FROM silver_adresses_cleaned").df()

    print(f"📊 Lignes chargées : {len(df)}")

    # Sécurisation NaN
    df["complement"] = df["complement"].fillna("")
    df["numero_voie"] = df["numero_voie"].fillna("")
    df["pays"] = df["pays"].fillna("")

    # T11
    df["pays_norm"] = df["pays"].apply(normaliser_pays)
    df["zone"] = df["code_postal"].apply(classifier_zone)

    # T12
    df["numero_voie"] = df["numero_voie"].apply(valider_num)

    # T13
    df["complement"] = df["complement"].apply(clean_complement)

    # T14
    df["score_qualite"] = df.apply(score, axis=1)

    print("💾 Sauvegarde...")

    con.execute("DROP TABLE IF EXISTS silver_adresses_v2")
    con.execute("CREATE TABLE silver_adresses_v2 AS SELECT * FROM df")

    print("✅ Transformation terminée")

    con.close()


if __name__ == "__main__":
    main()