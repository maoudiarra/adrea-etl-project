# scripts/dedup_inter.py

import pandas as pd
from rapidfuzz.distance import JaroWinkler


def t15_dedup_inter_sources(df):

    df = df.copy()

    result = []
    doublons = []

    grouped = df.groupby("code_postal")

    for cp, group in grouped:

        crm = group[group["_source"] == "CRM"]
        portail = group[group["_source"] == "PORTAIL"]

        for _, r1 in crm.iterrows():
            for _, r2 in portail.iterrows():

                if r1["num_voie"] != r2["num_voie"]:
                    continue

                score = JaroWinkler.similarity(
                    str(r1["nom_voie"]),
                    str(r2["nom_voie"])
                )

                if score >= 0.92:
                    doublons.append((r1, r2, score))

    print(f"Nombre doublons détectés : {len(doublons)}")

    # affichage top 5
    print("\nTop 5 doublons :")
    for d in sorted(doublons, key=lambda x: -x[2])[:5]:
        print(d[2], d[0]["nom_voie"], "|", d[1]["nom_voie"])

    return df