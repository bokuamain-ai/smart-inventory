import pandas as pd
import numpy as np
from sqlalchemy import create_engine

engine = create_engine("mysql+pymysql://root:#dbsb3272globeabb#@localhost:3306/smart_inventory_db")

products_df = pd.read_sql("SELECT * FROM inventory_product", engine)
orders_df = pd.read_sql("SELECT * FROM inventory_order", engine)
order_items_df = pd.read_sql("SELECT * FROM inventory_orderitem", engine)

products_df['stock_value'] = products_df['price'] * products_df['quantity_in_stock']
print("=== VALEUR DU STOCK ===")
print(products_df[['name', 'price', 'quantity_in_stock', 'stock_value']])
print("\nValeur totale:", np.sum(products_df['stock_value']))

print("\n=== PRODUITS PAR CATEGORIE ===")
print(products_df.groupby('category')['name'].count())

print("\n=== COMMANDES ===")
if not order_items_df.empty:
    print("Quantité moyenne par commande:", np.mean(order_items_df['quantity']))
else:
    print("Pas encore de commandes.")
