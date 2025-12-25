# Projet Data Lakehouse – Analyse des Ventes de Vélos

Projet réalisé par :

* Riabi Ghada 
* Cherif Chayma
* Abidi Wiem

Module : Écosystème Distribué
Année universitaire : 2025–2026

## 1. Contexte

Notre client est un grand distributeur de vélos. Depuis la pandémie, les ventes ont fortement augmenté. Pour piloter l’activité, l’entreprise souhaite mettre en place une plateforme analytique moderne basée sur un Data Lakehouse.

L’objectif est de concevoir une plateforme analytique moderne de type **Data Lakehouse** afin d’analyser les ventes de vélos d’un grand distributeur.

Les données sources sont fournies sous forme de fichiers CSV et traitées via **Apache Spark**. Les résultats sont stockés en **Parquet** selon un modèle **DataMart en étoile**, avec mise en place d’une **observabilité des jobs Spark** à l’aide de **Prometheus et Grafana**.

---

## 2. Objectifs du projet

* Mettre en place un pipeline **ETL avec Apache Spark**
* Transformer des données CSV en tables **Parquet**
* Construire un **DataMart (Star Schema)**
* Réaliser des **analyses analytiques via Spark SQL**
* Implémenter une **observabilité des traitements Spark**

---

## 3. Architecture globale

**Stack technologique :**

* OS : Windows + WSL2 (Ubuntu)
* Containerisation : Docker & Docker Compose
* Processing : Apache Spark (PySpark)
* Stockage : Système de fichiers local (Data Lake)
* Format de stockage : Parquet
* Observabilité : Prometheus + Grafana

**Architecture logique :**

Raw CSV → Spark ETL → Parquet (Clean) → DataMart (Star Schema) → Analyses SQL → Monitoring Grafana

---

## 4. Organisation du projet

```
velos-lakehouse/
│
├── data/
│   ├── raw/            # CSV sources
│   ├── clean        # données nettoyées
│   └── datamart/       # tables analytiques
│
├── spark/
│   ├── 00_spark_session.py
│   ├── 01_ingest_raw.py
│   ├── 02_quality_checks.py
│   ├── 03_dimensions.py
│   ├── 04_fact_orders.py
│   └── 05_analytics.py
│
├── docker/
│   └── grafana/
│        └── datasource.yml
│   └── prometheus/
│        └── prometheus.yml
│   └── docker-compose.yml
│
│
└── README.md
```

---

## 5. Pipeline ETL

### 5.1 Ingestion des données

* Chargement des fichiers CSV depuis la zone **Raw**
* Définition des schémas
* Écriture en **Parquet** dans la zone **Clean**

### 5.2 Contrôles de qualité

* Suppression des doublons
* Gestion des valeurs manquantes
* Vérification de la cohérence entre orders, bikes et bikeshops
* Production d’indicateurs de qualité (lignes rejetées, taux de nulls)

### 5.3 Construction du DataMart

**Dimensions :**

* `dim_bikes`
* `dim_bikeshops`
* `dim_customers`
* `dim_date`

**Table de faits :**

* `fact_orders`

  * mesures : quantité, prix unitaire, remise, montant total
  * partitionnement par **année et mois**

---

## 6. Analyses réalisées

* Analyse des Ventes par produit 
* Analyse des Ventes par région
* Analyse des Ventes par client (montant total, panier moyen)
* Analyse temporelle (mois, trimestre, année)
* Impact des promotions sur les ventes

Ces analyses sont réalisées à l’aide de **Spark SQL**.

---

## 7. Observabilité et monitoring

L’observabilité de la plateforme est assurée à l’aide de Node Exporter, Prometheus et Grafana.

* Exposition des métriques Spark (jobs, durée, volumes)
* Exposition des métriques système via Node Exporter (CPU, mémoire, disque, réseau)
* Collecte des métriques via **Prometheus**
* Visualisation via **Grafana**

Les dashboards Grafana permettent de suivre :

  * L’état et la charge de la machine exécutant les jobs Spark

  * L’utilisation du CPU et de la mémoire

  * Les entrées/sorties disque et l’activité réseau

  * La stabilité globale de l’environnement d’exécution

---

## 8. Exécution du projet

```bash
# Activer l'environnement virtuel Python
source venv/bin/activate

# Lancer l’infrastructure
cd docker
docker compose up -d

# Lancer les jobs Spark
cd spark
python3 01_ingest_raw.py
```

---

## 9. Conclusion

Ce projet démontre la mise en œuvre complète d’une architecture **Data Lakehouse**, intégrant ingestion, transformation, modélisation analytique et observabilité, en s’appuyant sur des outils standards du Big Data.
