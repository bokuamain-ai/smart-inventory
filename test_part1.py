from core.models.product import Product
from core.models.customer import Customer
from core.models.order import Order

# Create product
p = Product(1, "Laptop", "Electronics", 1500, 10)

# Create customer
c = Customer(1, "Ali", "ali@gmail.com")

# Create order
order = Order(1, c, "2026-02-20")

# Add product to order
order.add_item(p, 2)

print("Total:", order.calculate_total())
print("Stock restant:", p.quantity_in_stock)