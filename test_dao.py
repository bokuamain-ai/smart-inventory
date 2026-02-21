from core.models.product import Product
from database.dao.product_dao import ProductDAO

p = Product(None, "Laptop", "Electronics", 1500, 10)
dao = ProductDAO()
dao.save(p)
print("DAO fonctionne !")
