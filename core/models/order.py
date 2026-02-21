from core.models.order_item import OrderItem


class Order:
    def __init__(self, id, customer, order_date):
        self.id = id
        self.customer = customer
        self.order_date = order_date
        self.items = []

    def add_item(self, product, quantity):
        item = OrderItem(product, quantity)
        self.items.append(item)

    def calculate_total(self):
        return sum(item.get_subtotal() for item in self.items)