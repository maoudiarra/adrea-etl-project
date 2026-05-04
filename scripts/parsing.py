import pandas as pd
import re

# =========================
# CONFIG
# =========================

PATH = r"C:\Users\maoud\Desktop\EPSI\ETL_VS_ELT\TP_complet_ETL_Adresse\adrea_project\data\source_agences_flux.csv"

TYPES_VOIE = [
    "rue", "avenue", "boulevard", "impasse",
    "route", "allée", "allee", "chemin",
    "passage", "voie", "sente"
]


# =========================
# CLEAN TEXTE
# =========================

def clean_text(txt):
    txt = str(txt).lower()

    txt = txt.replace(",", " ")
    txt = txt.replace("-", " ")

    txt = re.sub(r'[^a-z0-9\s]', ' ', txt)
    txt = re.sub(r'\s+', ' ', txt)

    return txt.strip()


# =========================
# EXTRACTION CODE POSTAL
# =========================

def extract_cp(txt):
    match = re.findall(r'\b\d{5}\b', txt)
    return match[0] if match else None


# =========================
# EXTRACTION COMMUNE
# =========================

def extract_commune(txt, cp):
    if not cp:
        return None

    parts = txt.split(cp)

    if len(parts) > 1:
        commune = parts[-1].strip()
        commune = re.sub(r'[^a-z\s]', '', commune)

        return commune.strip()

    return None


# =========================
# T06 — EXTRACTION NUMERO
# =========================

def extract_num_voie(txt):
    match = re.search(r'\b(\d{1,4}\s?(?:bis|ter|[a-z])?)\b', txt)

    if match:
        return match.group(1)

    return None


# =========================
# T07 — COMPLEMENT ADRESSE
# =========================

def extract_complement(txt):

    keywords = [
        "bat", "bât", "appt", "appartement",
        "res", "résidence", "esc", "entrée"
    ]

    for k in keywords:
        pattern = r'\b' + k + r'\b.*'
        match = re.search(pattern, txt)

        if match:
            return match.group(0)

    return None


# =========================
# EXTRACTION TYPE + NOM VOIE
# =========================

def extract_voie(txt):

    for t in TYPES_VOIE:

        pattern = r'\b' + t + r'\b'
        match = re.search(pattern, txt)

        if match:
            start = match.end()
            after = txt[start:].strip()

            # couper avant CP
            after = re.split(r'\b\d{5}\b', after)[0]

            # enlever nombres parasites
            after = re.sub(r'\b\d+\b', '', after)

            return t, after.strip()

    return None, None


# =========================
# PARSER GLOBAL
# =========================

def parser_adresse(txt):

    txt_clean = clean_text(txt)

    cp = extract_cp(txt_clean)
    commune = extract_commune(txt_clean, cp)
    num = extract_num_voie(txt_clean)
    complement = extract_complement(txt_clean)
    type_voie, nom_voie = extract_voie(txt_clean)

    return {
        "num_voie": num,
        "type_voie": type_voie,
        "nom_voie": nom_voie,
        "code_postal": cp,
        "commune": commune,
        "complement": complement
    }


# =========================
# TEST
# =========================

if __name__ == "__main__":

    df = pd.read_csv(PATH, encoding="ISO-8859-1", nrows=30)

    print("\n===== TEST PARSING FINAL (T02 + T06 + T07) =====")

    parsed = df["adresse_brute"].apply(parser_adresse)

    df_parsed = pd.json_normalize(parsed)

    print(df_parsed.head(15))