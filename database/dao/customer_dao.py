import pymysql
from database.db_connection import get_connection
from core.models.customer import Customer

class CustomerDAO:
    def save(self, customer: Customer):
        conn = get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO customers (name, email) VALUES (%s, %s)",
                (customer.name, customer.email)
            )
            conn.commit()
            print(f"Client '{customer.name}' sauvegardé.")
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()

    def find_by_id(self, customer_id: int):
        conn = get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM customers WHERE id = %s", (customer_id,))
            row = cursor.fetchone()
            if row:
                return Customer(row[0], row[1], row[2])
            return None
        finally:
            conn.close()

    def delete(self, customer_id: int):
        conn = get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM customers WHERE id = %s", (customer_id,))
            conn.commit()
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()