# Smart Inventory & Sales Management System

## Description
Système complet de gestion d'inventaire et de ventes développé en Python.

## Technologies utilisées
- Python 3.14
- Django (Web Interface)
- MySQL (Base de données)
- Pandas & NumPy (Analyse de données)
- PyMySQL (Connecteur MySQL)

## Structure du projet
- `core/` : Modèles OOP + Exceptions personnalisées
- `database/` : Couche DAO + Schéma MySQL
- `web/` : Application Django
- `analytics/` : Analyse de données Pandas + NumPy

## Installation
1. Installer les dépendances :
```
pip install django pymysql sqlalchemy pandas numpy
```
2. Configurer MySQL avec `smart_inventory_db`
3. Lancer les migrations :
```
cd web
python manage.py migrate
```
4. Lancer le serveur :
```
python manage.py runserver
```

## Fonctionnalités
- Gestion des produits (CRUD)
- Gestion des clients
- Gestion des commandes
- Analyse du stock et des ventes
- Interface web Django
- Panel d'administration
