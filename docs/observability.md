# Observabilité - Prometheus, Node Exporter et Grafana

## 1. Objectif
L’objectif de l’observabilité est de surveiller l’état du système exécutant Spark, afin de :

- détecter les problèmes de ressources (CPU, RAM, disque),

- analyser l’impact des jobs Spark sur la machine,

- garantir la stabilité du pipeline ETL.

. Dans ce projet, l’observabilité est réalisée au niveau système à l’aide de :

- Node Exporter pour collecter les métriques de la machine,

- Prometheus pour stocker les métriques,

- Grafana pour la visualisation.


## 2. Outils utilisés

- **Node Exporter** : 
   - expose les métriques système (CPU, mémoire, disque, réseau)
    - fonctionne comme un agent léger sur la machine
- **Prometheus** :
    -interroge périodiquement Node Exporter
    -stocke les séries temporelles
- **Grafana** : 
    -visualisation des métriques

## 3. Métriques observées

## Voir les captures dans `docs/screenshots/` :

## Interprétation des dashboards

### CPU Usage (Node Exporter)

L’utilisation du CPU reste globalement stable avec quelques pics ponctuels.
Ces pics correspondent à l’exécution des traitements Spark (jointures, agrégations),
ce qui indique que le moteur Spark sollicite efficacement les ressources de calcul
sans saturation prolongée du processeur.

### Memory Usage (Node Exporter)

La consommation mémoire augmente pendant l’exécution des jobs Spark,
reflétant le chargement des données et des DataFrames en mémoire.
L’absence de pics extrêmes indique une gestion correcte de la mémoire
et un dimensionnement adapté pour le volume de données traité.

### Disk I/O (Disk IOPS)

Les opérations disque restent faibles avec quelques pics ponctuels en lecture et écriture.
Ces pics correspondent aux phases d’écriture des fichiers Parquet et aux accès intermédiaires
de Spark, montrant une activité disque normale sans goulot d’étranglement majeur.

## Disk I/O Utilization

Le taux d’utilisation du disque reste faible et stable pendant la majorité du temps.
Cela indique que les performances du stockage ne constituent pas un facteur limitant
pour l’exécution du pipeline Spark.

## Network Traffic

Le trafic réseau entrant et sortant reste modéré et relativement constant.
Les légères variations observées correspondent aux échanges internes
entre les services (Spark, Prometheus, Grafana) et à la collecte des métriques,
sans surcharge réseau significative.

## 5. Conclusion

L’observabilité permet d’identifier les phases les plus coûteuses
du pipeline ETL et constitue un outil essentiel pour le diagnostic
et l’optimisation des performances.
