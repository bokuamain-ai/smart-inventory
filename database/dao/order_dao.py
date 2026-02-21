import pymysql
from database.db_connection import get_connection

class OrderDAO:
    def save(self, order):
        conn = get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO orders (customer_id, order_date) VALUES (%s, %s)",
                (order.customer.id, order.order_date)
            )
            order_id = cursor.lastrowid
            for item in order.items:
                cursor.execute(
                    "INSERT INTO order_items (order_id, product_id, quantity) VALUES (%s, %s, %s)",
                    (order_id, item.product.id, item.quantity)
                )
            conn.commit()
            print(f"Commande sauvegardée avec ID {order_id}.")
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()