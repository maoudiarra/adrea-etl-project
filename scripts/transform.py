import pandas as pd
import re

# =========================
# CONFIG
# =========================

PATH = r"C:\Users\maoud\Desktop\EPSI\ETL_VS_ELT\TP_complet_ETL_Adresse\adrea_project\data\source_crm_contacts.csv"


# =========================
# T03 — Remplacement abréviations
# =========================

abbrev = {
    r'\br\.?\b': 'Rue',
    r'\bav\.?\b': 'Avenue',
    r'\bave\b': 'Avenue',
    r'\bbd\b': 'Boulevard',
    r'\bbld\b': 'Boulevard',
    r'\bimp\.?\b': 'Impasse',
    r'\bpass\.?\b': 'Passage',
    r'\brte\b': 'Route',
    r'\ball\.?\b': 'Allée',
    r'\bchem\.?\b': 'Chemin'
}

def replace_abbrev(texte):
    texte = str(texte).lower()

    for pattern, replacement in abbrev.items():
        texte = re.sub(pattern, replacement.lower(), texte)

    # enlever les points résiduels
    texte = texte.replace(".", "")

    return texte


# =========================
# T01 — Normalisation casse
# =========================

def normaliser_casse(texte):
    mots_min = ['de','du','des','le','la','les','sur','sous','en','par','au','aux','l']

    mots = str(texte).split()
    resultat = []

    for mot in mots:
        mot_clean = mot.lower()

        # gestion apostrophe
        if "'" in mot_clean:
            parts = mot_clean.split("'")
            if len(parts) == 2:
                mot_final = parts[0].lower() + "'" + parts[1].capitalize()
                resultat.append(mot_final)
                continue

        # gestion tirets
        if "-" in mot_clean:
            parts = mot_clean.split("-")
            parts = [p.capitalize() for p in parts]
            resultat.append("-".join(parts))
            continue

        if mot_clean in mots_min:
            resultat.append(mot_clean)
        else:
            resultat.append(mot_clean.capitalize())

    return " ".join(resultat)


# =========================
# T04 — Nettoyage code postal
# =========================

def clean_cp(cp):
    cp = re.sub(r'\D', '', str(cp))
    cp = cp[:5].zfill(5)

    if re.match(r'^\d{5}$', cp):
        return cp
    return None


# =========================
# FIX ENCODAGE
# =========================

def fix_encoding(df):
    for col in df.select_dtypes(include=['object', 'string']).columns:
        df[col] = df[col].apply(
            lambda x: x.encode('latin1').decode('utf-8') if isinstance(x, str) else x
        )
    return df


# =========================
# MAIN
# =========================

if __name__ == "__main__":

    print("\n===== CHARGEMENT =====")

    df = pd.read_csv(PATH, encoding="ISO-8859-1")

    # correction encodage
    df = fix_encoding(df)

    print("\n===== AVANT =====")

    invalid_before = df["postal_code"].apply(
        lambda x: not bool(re.match(r'^\d{5}$', str(x)))
    ).sum()

    print("CP invalides :", invalid_before)

    print("\nExemples bruts :")
    print(df["addr_line_1"].head(5))


    # =========================
    # TRANSFORMATIONS
    # =========================

    df["addr_line_1"] = df["addr_line_1"].apply(replace_abbrev)
    df["addr_line_1"] = df["addr_line_1"].apply(normaliser_casse)

    df["postal_code"] = df["postal_code"].apply(clean_cp)


    # =========================
    # RESULTATS
    # =========================

    print("\n===== APRES =====")

    invalid_after = df["postal_code"].isnull().sum()

    print("CP invalides restants :", invalid_after)

    print("\nAdresses nettoyées :")
    print(df["addr_line_1"].head(10))


    print("\n===== STATISTIQUES =====")
    print("Amélioration CP :", invalid_before - invalid_after)