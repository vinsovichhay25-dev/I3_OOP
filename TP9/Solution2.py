class Product:
    def __init__(self, name, price, product_id):
        self.name = name
        self.price = price
        self.product_id = product_id

    def __str__(self):
        return f"{self.name} (ID: {self.product_id}) - ${self.price:.2f}"


class Customer:
    def __init__(self, name, email):
        self.name = name
        self.email = email
        # Object relationship: saves this customer's Order objects
        self.orders = []


class ShoppingCart:
    def __init__(self, customer):
        # Object relationship: connects to an existing Customer object
        self.customer = customer
        # Aggregation: holds existing Product objects
        self.products = []

    def add_product(self, product):
        # Aggregation: adds an existing Product to the cart
        self.products.append(product)

    def remove_product(self, product):
        if product not in self.products:
            print(f"{product.name} is not in the cart.")
            return

        # Aggregation: removes Product from cart, Product still exists
        self.products.remove(product)

    def calculate_total(self):
        if not self.products:
            return 0

        return sum(product.price for product in self.products)


class Order:
    # Object relationship: uses ShoppingCart to make the order
    def __init__(self, shopping_cart):
        # Object relationship: connects to the existing Customer object
        self.customer = shopping_cart.customer
        # Aggregation: copies existing Product objects from the cart
        self.products = list(shopping_cart.products)
        self.total_price = shopping_cart.calculate_total()
        # Object relationship: saves this Order inside Customer
        self.customer.orders.append(self)

    def display_order(self):
        print("===== Order Details ======")
        print(f"{self.customer.name} - {self.customer.email}")
        print("Total items:", len(self.products))
        print("Items detail:")

        if not self.products:
            print("  No order items.")
        else:
            for product in self.products:
                print(f"  - {product}")

        print(f"Total price: ${self.total_price:.2f}")


laptop = Product("Laptop", 950.00, "P101")
mouse = Product("Wireless Mouse", 29.99, "P102")

customer = Customer("Jane Doe", "jane@example.com")

# Object relationship: connects Customer to ShoppingCart
cart = ShoppingCart(customer)

# Aggregation: puts existing Product into ShoppingCart
cart.add_product(laptop)

# Aggregation: puts existing Product into ShoppingCart
cart.add_product(mouse)

# Object relationship: uses ShoppingCart to make an Order
order = Order(cart)
order.display_order()
