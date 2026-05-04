

### 📊 Résultats :

* Nombre de lignes : **820 000**
* Code postal renseigné : **98.35 %**
* Commune renseignée : **100 %**
* Numéro de voie : **71.98 %**
* Adresse ≥ 3 mots : **100 %**
* Codes postaux distincts : **130**

### ⚠️ Anomalies détectées :

* 171 507 libellés avec des **points** (abréviations)
* 32 028 libellés avec des **chiffres**
* Forte hétérogénéité des types de voie :

  * `Bld`, `BLVD`, `bld`, `av.`, `chem.`

---

# ⚠️ 2. Problèmes identifiés

## 🔴 Normalisation insuffisante

* Variations de casse
* Multiples abréviations
* Présence de ponctuation

## 🟡 Numéro de voie incomplet

* Seulement 72 % renseigné
* Impact sur géocodage et déduplication

## 🟠 Anomalies sémantiques

* Chiffres dans les noms de voie
* Données bruitées

## 🔵 Données hétérogènes

* Sources multiples
* Formats incohérents

---

# ⚙️ 3. Transformations (T11 → T14)

## ✔ T11 — Normalisation pays + zone

* FR standardisé
* Classification : METRO / DOM / TOM / CORSE

## ✔ T12 — Validation numéro voie

* Regex stricte
* Suppression valeurs invalides

## ✔ T13 — Standardisation complément

* Harmonisation :

  * `appt → Appartement`
  * `bat → Bâtiment`

## ✔ T14 — Score qualité

* Score sur 100 basé sur complétude

---

# 📊 4. Mesure d’impact APRÈS

### Résultats :

* Code postal : **98.35 % → 98.35 %**
* Numéro voie : **71.98 % → 71.98 %**
* Complément : **71.49 % → 71.49 %**
* Score qualité moyen : **85 / 100**

### Répartition géographique :

* METRO : **98 %**
* INCONNU : **2 %**

---

# 🧠 Analyse

Les transformations n’améliorent pas la complétude brute, mais :

✔ améliorent la validation des données
✔ réduisent les incohérences
✔ standardisent les formats
✔ permettent un scoring qualité

👉 La qualité des données repose sur la **cohérence**, pas seulement le remplissage.

---

# 🔁 5. Déduplication (T15)

* Méthode : **Jaro-Winkler (seuil 0.92)**
* Comparaison : code postal + numéro + libellé voie

⚠️ Limite :

* Absence de vraie colonne "source"

👉 Solution simulée (groupement par CP)

---

# 🧠 Conclusion T15

La logique est correcte, mais serait améliorée avec :

* données multi-sources réelles (CRM / Portail)

---

# 🔧 6. Recommandations

## 1. Normalisation des voies

* Implémenter T03 (abréviations)

## 2. Amélioration parsing

* Gérer cas complexes (bis, ter)

## 3. Validation externe

* BAN / INSEE

## 4. Déduplication inter-sources

* Ajouter colonne `_source`

## 5. Industrialisation

* Airflow / pipeline automatisé

---

# 🚀 Bonus — ELT avec dbt

## Principe

* Charger les données brutes
* Transformer en SQL via dbt

## Avantages

* Versionning
* Tests
* Scalabilité
* Maintenance

---

# 🏁 Conclusion finale

Le pipeline permet :

✔ nettoyage
✔ standardisation
✔ enrichissement
✔ scoring qualité

👉 Approche proche d’un **pipeline data en entreprise**

---

# 💀 Auteur

Projet réalisé dans le cadre de la formation Data Engineering (EPSI)
=======
# 📊 Projet ETL ADRÉA — Pipeline complet

## 🎯 Objectif

Ce projet implémente un pipeline ETL complet pour le traitement et l’enrichissement de données d’adresses immobilières.

---

## ⚙️ Pipeline

1. Profiling des données
2. Nettoyage et normalisation
3. Parsing des adresses
4. Géocodage (API BAN)
5. Déduplication (fuzzy matching)
6. Enrichissement FANTOIR (RIVOLI)
7. Stockage DuckDB
8. Modélisation en étoile
9. Analyse SQL

---

## 📁 Structure

* `data/` : données brutes et transformées
* `scripts/` : pipeline ETL
* `docs/` : livrables PDF
* `config/` : paramètres

---

## 🚀 Exécution

```bash
python scripts/01_profiling.py
python scripts/02_transform.py
python scripts/03_parsing.py
python scripts/04_geocode.py
python scripts/05_deduplication.py
python scripts/06_fantoir.py
python scripts/07_load_duckdb.py
python scripts/08_star_schema.py
python scripts/09_analytics.py
```

---

## 📊 Résultats

* Données nettoyées et structurées
* Géolocalisation enrichie
* Déduplication efficace
* Analyse SQL métier

---

## 🧠 Technologies

* Python (Pandas, Requests, RapidFuzz)
* DuckDB
* API BAN (adresse.data.gouv.fr)

---

## 🎓 Auteur

Projet réalisé dans le cadre du TP ETL — EPSI par DIARRA MAOU

>>>>>>> 9bad46fca5213cd5e377e286a7ae89a37492e6e5
