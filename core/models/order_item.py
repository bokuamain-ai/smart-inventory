from core.exceptions.exceptions import InvalidQuantityException, OutOfStockException


class OrderItem:
    def __init__(self, product, quantity):
        if quantity <= 0:
            raise InvalidQuantityException("Quantity must be positive")

        if quantity > product.quantity_in_stock:
            raise OutOfStockException(f"Not enough stock for product {product.name}")

        self.product = product
        self.quantity = quantity

        product.remove_stock(quantity)

    def get_subtotal(self):
        return self.quantity * self.product.price