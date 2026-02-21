import pymysql

def get_connection():
    return pymysql.connect(
        host="localhost",
        port=3306,
        user="root",
        password="#dbsb3272globeabb#",
        database="smart_inventory_db"
    )