# Schéma du DataMart

## 1. Présentation générale
Le DataMart est conçu selon un modèle en étoile (Star Schema),
optimisé pour les analyses de ventes.

Il se compose de tables dimensionnelles et d’une table de faits centrale.

---

## 2. Table de faits : fact_orders

### Description
Contient les mesures quantitatives des ventes.

### Colonnes
| Colonne        | Type     | Description |
|---------------|----------|-------------|
| order_id      | INT      | Identifiant de la commande |
| order_line    | INT      | numéro de ligne de la commande |
| order_date    | date     | date de la commande |
| customer_id   | INT      | Client ayant passé la commande |
| bike_id       | INT      | Clé du vélo |
| quantity      | INT      | Quantité vendue |
| price         | DOUBLE   | Prix unitaire |
| total_amount  | DOUBLE   | Montant total |
| year          | INT      | Année de la commande |
| month         | INT      | Mois de la commande |

---

## 3. Dimensions

### dim_bikes
| Colonne    | Description |
|------------|-------------|
| bike_id    | Identifiant du vélo |
| model      | Modèle |
| category1  | Catégorie principale |
| frame      | Type de cadre |
| price      | Prix catalogue |

### dim_customers
| Colonne    | Description |
|------------|-------------|
| customer_id | Identifiant client |
| name        | Nom |
| city        | Ville |
| state       | État |

### dim_bikeshops 
| Colonne     | Description |
|-------------|-------------|
| bikeshop_id | Identifiant du magasin |
| name        | Nom du magasin |
| city        | Ville |
| state       | État |

---

## 4. Règles de transformation

- conversion des dates avec try_to_date
- Suppression des lignes avec dates invalides
- Alignement des types pour les jointures
- Calcul du chiffre d’affaires : `quantity * price`
