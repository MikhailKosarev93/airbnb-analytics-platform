# Airbnb Analytics Platform

## 1. Présentation du projet
Ce projet consiste à construire une plateforme analytique pour l’analyse de données Airbnb en utilisant :

- DuckDB comme base analytique
- dbt pour les transformations de données
- Streamlit pour la visualisation
- GitHub pour le versioning et la collaboration

La plateforme permet de :
- analyser les logements
- analyser les hôtes
- analyser les avis clients
- étudier l’impact des nuits de pleine lune sur les avis
- mettre à disposition des indicateurs via une application Streamlit interactive

---

## 2. Architecture du projet

Fichiers sources :
- `hosts.csv`
- `reviews.csv`
- `listings.csv`
- `seed_full_moon_dates.csv`

Flux de transformation :

`Fichiers bruts -> Bronze -> Silver -> Gold -> Streamlit`

Couches :
- **Bronze** : ingestion brute des données
- **Silver** : nettoyage, typage et enrichissement
- **Gold** : indicateurs métier et tables analytiques prêtes à l’usage

---

## 3. Stack technique
- Python
- DuckDB
- dbt
- Streamlit
- Git / GitHub

---

## 4. Structure du projet

```
airbnb-analytics-platform/
├── data/
├── dbt_airbnb/
│   └── airbnb_dbt/
│       ├── models/
│       │   ├── bronze/
│       │   ├── silver/
│       │   └── gold/
│       ├── tests/
│       ├── dbt_project.yml
│       └── airbnb.duckdb
├── streamlit_app.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 5. Fonctionnalités principales

### Pipeline de données

- ingestion des fichiers sources Airbnb
- transformation des données selon une architecture Bronze / Silver / Gold
- tests de qualité des données avec dbt
- génération automatique de la documentation dbt

### Analyses

- analyse des logements
- analyse des hôtes
- analyse des avis
- analyse de l’impact des nuits de pleine lune

### Dashboard

Le dashboard Streamlit comprend :

- des cartes KPI
- le prix moyen par type de logement
- l’analyse des sentiments des avis
- la répartition des hôtes superhosts / non-superhosts
- l’impact des nuits de pleine lune sur les avis

---

## 6. Installation

### Cloner le dépôt

git clone https://github.com/MikhailKosarev93/airbnb-analytics-platform.git

cd airbnb-analytics-platform

### Créer et activer un environnement virtuel

python3 -m venv venv
source venv/bin/activate

### Installer les dépendances

pip install -r requirements.txt

---

## 7. Exécution de dbt

Se placer dans le dossier du projet dbt :
cd dbt_airbnb/airbnb_dbt

### Exécuter les modèles

dbt run

### Lancer les tests

dbt test

### Générer la documentation

dbt docs generate
dbt docs serve

---

## 8. Exécution de Streamlit

Depuis la racine du projet :
streamlit run streamlit_app.py

---

## 9. Remarques sur les données brutes

Les fichiers de données brutes ne sont pas versionnés dans le dépôt en raison des limitations de taille de GitHub.  
Ils doivent être ajoutés manuellement dans le dossier `data/` avant l’exécution du projet.

Fichiers attendus :

- `hosts.csv`
- `reviews.csv`
- `listings.csv`
- `seed_full_moon_dates.csv`

---

## 10. Critères d’évaluation couverts

Ce projet couvre les éléments suivants :
- pipeline analytique fonctionnel
- modélisation claire des données
- transformations et tests avec dbt
- visualisation interactive avec Streamlit
- utilisation de GitHub pour le versioning
- documentation du projet
