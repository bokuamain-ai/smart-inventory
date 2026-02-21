import pymysql
from database.db_connection import get_connection
from core.models.product import Product

class ProductDAO:
    def save(self, product: Product):
        conn = get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO products (name, category, price, quantity_in_stock) VALUES (%s, %s, %s, %s)",
                (product.name, product.category, product.price, product.quantity_in_stock)
            )
            conn.commit()
            print(f"Produit '{product.name}' sauvegardé.")
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()

    def find_by_id(self, product_id: int):
        conn = get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM products WHERE id = %s", (product_id,))
            row = cursor.fetchone()
            if row:
                return Product(row[0], row[1], row[2], row[3], row[4])
            return None
        finally:
            conn.close()

    def update(self, product: Product):
        conn = get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute(
                "UPDATE products SET name=%s, category=%s, price=%s, quantity_in_stock=%s WHERE id=%s",
                (product.name, product.category, product.price, product.quantity_in_stock, product.id)
            )
            conn.commit()
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()

    def delete(self, product_id: int):
        conn = get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM products WHERE id = %s", (product_id,))
            conn.commit()
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()
