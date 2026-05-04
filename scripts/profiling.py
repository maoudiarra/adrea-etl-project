import pandas as pd
import re
from config import FILES

def is_valid_cp(cp):
    return bool(re.match(r'^\d{5}$', str(cp)))

def profile_file(name, path):
    print(f"\n===== {name.upper()} =====")

    df = pd.read_csv(path, encoding="latin1", low_memory=False)

    print("Nombre de lignes :", len(df))
    print("Nombre de colonnes :", len(df.columns))

    print("\n% valeurs nulles :")
    print((df.isnull().mean() * 100).round(2))

    # Villes
    if "city" in df.columns:
        print("\nTop 10 villes :")
        print(df["city"].value_counts().head(10))

    # Codes postaux
    if "postal_code" in df.columns:
        invalid_cp = df["postal_code"].apply(lambda x: not is_valid_cp(x)).sum()
        print(f"\nCodes postaux invalides : {invalid_cp}")

    return df


def run_profiling():
    results = {}

    for name, path in FILES.items():
        df = profile_file(name, path)
        results[name] = df

    return results


if __name__ == "__main__":
    run_profiling()