# Architecture du projet Data Lakehouse – Ventes de Vélos

## 1. Objectif du projet
Ce projet vise à mettre en place une architecture Data Lakehouse permettant
l’ingestion, le nettoyage, la transformation et l’analyse des ventes de vélos,
tout en intégrant une couche d’observabilité via Prometheus et Grafana.

## 2. Architecture globale

Le projet repose sur les composants suivants :

- **Sources de données** : fichiers CSV (orders, bikes, customers, bikeshops)
- **Moteur de traitement** : Apache Spark (PySpark)
- **Stockage** :
  - Zone RAW : données brutes (CSV)
  - Zone CLEAN : données nettoyées (Parquet)
  - DataMart : tables dimensionnelles et table de faits (Parquet)
- **Observabilité** :
  - Prometheus pour la collecte des métriques
  - Grafana pour la visualisation

## 3. Flux de données

- **Voir les captures dans `docs/screenshots/`** :

1. Ingestion des fichiers CSV depuis `data/raw` (ingestion de données 1.png)
2. Nettoyage et contrôles de qualité des données (indicateur de qualité.png)
3. Création des tables dimensionnelles
4. Construction de la table de faits `fact_orders` (table de fait.png)
5. Exécution des analyses analytiques (ex : RA- analyse par client.png)
6. Collecte des métriques Spark via Prometheus (prometheus targets / node explorer metrics)
7. Visualisation dans Grafana (ex : Grafana - CPU.png)

## 4. Déploiement

L’observabilité est déployée via Docker Compose, incluant :
- un conteneur Prometheus
- un conteneur Grafana

Spark est exécuté en mode local via PySpark.
