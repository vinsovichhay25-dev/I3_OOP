import math

class Product:
    """Track a product's price and how many units are in stock."""

    def __init__(self, name, price, quantity):
        if isinstance(price, bool) or not isinstance(price, (int, float)):
            raise TypeError("Price must be an integer or a float.")
        if price < 0 or (isinstance(price, float) and not math.isfinite(price)):
            raise ValueError("Price must be finite and non-negative.")
        self._validate_quantity(quantity)

        self.__name = name
        self.__price = price
        self.__quantity = quantity

    def get_name(self):
        return self.__name

    def get_price(self):
        return self.__price

    def get_quantity(self):
        return self.__quantity

    @staticmethod
    def _validate_quantity(quantity):
        if isinstance(quantity, bool) or not isinstance(quantity, int):
            raise TypeError("Quantity must be a whole number.")
        if quantity < 0:
            raise ValueError("Quantity cannot be negative.")

    def add_stock(self, quantity):
        self._validate_quantity(quantity)
        self.__quantity += quantity

    def remove_stock(self, quantity):
        """Remove units only when enough stock is available."""
        self._validate_quantity(quantity)
        if quantity > self.__quantity:
            raise ValueError("There is not enough stock.")
        self.__quantity -= quantity

    def total_value(self):
        return self.__price * self.__quantity


if __name__ == "__main__":
    laptop = Product("Laptop", 800, 4)
    keyboard = Product("Keyboard", 40, 8)
    monitor = Product("Monitor", 150, 3)

    laptop.add_stock(2)
    laptop.remove_stock(1)

    for product in (laptop, keyboard, monitor):
        print(f"Product: {product.get_name()}")
        print(f"Price: {product.get_price()}")
        print(f"Quantity: {product.get_quantity()}")
        print(f"Total Inventory Value: {product.total_value()}")
        print()
